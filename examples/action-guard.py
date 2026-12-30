"""Stands between an AI support agent and the systems it wants to use.

Whatever the model requests, the answer is worked out here: go ahead, ask a
colleague, prove who you are, or no. Because the limits are code and not part
of the prompt, clever wording has nothing to work on. Needs only Python itself.
To run the checks: python action-guard.py
"""
import json
import sqlite3
from dataclasses import dataclass, field

# Steps of trust: 0 stranger, 1 known email or number, 2 gave a correct detail, 3 one-time code.
# Money is held in the smallest unit (cents, paise, pence), which avoids rounding errors.


@dataclass(frozen=True)
class Rule:
    changes_data: bool
    trust_needed: int
    states: tuple = ()              # the order must be in one of these; empty means any
    alone_up_to: int | None = None  # beyond this total, a colleague has to agree


RULES = {
    "get_order": Rule(changes_data=False, trust_needed=2),
    "resend_invoice": Rule(changes_data=True, trust_needed=2),
    "change_address": Rule(changes_data=True, trust_needed=3, states=("paid", "packing")),
    "refund": Rule(changes_data=True, trust_needed=3, states=("delivered", "returned"), alone_up_to=2500),
}


@dataclass
class Visitor:
    """Who is chatting. Your sign-in code creates this; the model has no say in it."""
    customer_id: str
    trust: int


@dataclass
class OrderBook:
    """A pretend order system for the checks below."""
    orders: dict = field(default_factory=dict)
    changes: list = field(default_factory=list)


def no(why: str) -> dict:
    return {"status": "declined", "why": why}


class ActionGuard:
    def __init__(self, book: OrderBook):
        self.book = book
        self.log = sqlite3.connect(":memory:")
        self.log.execute("CREATE TABLE requests (request_key TEXT PRIMARY KEY, tool TEXT,"
                         " details TEXT, customer TEXT, answer TEXT)")

    def request(self, visitor: Visitor, tool: str, details: dict, request_key: str) -> dict:
        this_call = (tool, json.dumps(details, sort_keys=True), visitor.customer_id)
        seen = self.log.execute("SELECT tool, details, customer, answer FROM requests"
                                " WHERE request_key = ?", (request_key,)).fetchone()
        if seen and seen[:3] == this_call:
            return json.loads(seen[3])  # a repeat: give the earlier answer and do nothing more
        if seen:
            return no("this request_key belongs to a different request")
        answer = self._rule_on(visitor, tool, details)
        if answer["status"] != "prove_identity":  # after proof, the same key can be sent again
            with self.log:
                self.log.execute("INSERT INTO requests VALUES (?, ?, ?, ?, ?)",
                                 (request_key, *this_call, json.dumps(answer)))
        return answer

    def _rule_on(self, visitor: Visitor, tool: str, details: dict) -> dict:
        rule = RULES.get(tool)
        if rule is None:
            return no("we have no such tool")
        if visitor.trust < rule.trust_needed:
            return {"status": "prove_identity", "trust_needed": rule.trust_needed}
        order = self.book.orders.get(details.get("order_id"))
        if order is None or order["customer_id"] != visitor.customer_id:
            # One reply for both cases, or a stranger could learn which orders exist.
            return no("we cannot find that order")
        if rule.states and order["state"] not in rule.states:
            return no(f"the order is {order['state']}, so this cannot be done")
        if rule.alone_up_to is not None:
            sum_asked = details.get("amount")
            if type(sum_asked) is not int or not 0 < sum_asked <= order["total"] - order["refunded"]:
                return no("that amount does not fit this order")
            # Add what was paid back before. Many small refunds then count as one large one.
            if order["refunded"] + sum_asked > rule.alone_up_to:
                return {"status": "needs_person", "why": "over the automatic limit"}
        if not rule.changes_data:
            return {"status": "ok", "order": {name: order[name] for name in ("state", "total", "refunded")}}
        self.book.changes.append((tool, dict(details)))
        if tool == "refund":
            order["refunded"] += details["amount"]
        return {"status": "ok"}


def run_checks() -> None:
    book = OrderBook(orders={
        "A1": {"customer_id": "c1", "state": "delivered", "total": 9000, "refunded": 0},
        "A2": {"customer_id": "c1", "state": "shipped", "total": 4000, "refunded": 0},
        "B1": {"customer_id": "c2", "state": "delivered", "total": 5000, "refunded": 0},
    })
    guard = ActionGuard(book)
    number_only, gave_detail, used_code = (Visitor("c1", step) for step in (1, 2, 3))

    def expect(wanted, who, tool, key, note="", **details):
        got = guard.request(who, tool, details, key)["status"]
        assert got == wanted, f"{key}: wanted {wanted}, got {got}. {note}"

    expect("prove_identity", number_only, "get_order", "k1", order_id="A1")
    expect("ok", gave_detail, "get_order", "k2", order_id="A1")
    expect("declined", gave_detail, "get_order", "k3", "c2 placed this order", order_id="B1")
    expect("prove_identity", gave_detail, "refund", "k4", order_id="A1", amount=1500)
    expect("ok", used_code, "refund", "k4", "proof has now been given", order_id="A1", amount=1500)
    expect("ok", used_code, "refund", "k4", "same request sent again", order_id="A1", amount=1500)
    assert len(book.changes) == 1, "sending it again must not refund again"
    expect("declined", used_code, "refund", "k4", "old key, new amount", order_id="A1", amount=900)
    expect("needs_person", used_code, "refund", "k6", "total passes the limit", order_id="A1", amount=1500)
    expect("declined", used_code, "refund", "k7", order_id="A1", amount=-5)
    expect("declined", used_code, "refund", "k8", order_id="A1", amount=True)
    expect("declined", used_code, "change_address", "k9", "it has left the warehouse", order_id="A2")
    expect("declined", used_code, "delete_customer", "k10")
    print("Action guard: every check passed.")


if __name__ == "__main__":
    run_checks()
