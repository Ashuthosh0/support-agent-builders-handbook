"""Mark a support agent's test runs and decide whether it may be released.

    python grade-runs.py                        marks invented runs as a demonstration
    python grade-runs.py cases.csv results.csv  marks your own

cases.csv is laid out like templates/test-conversations.csv. results.csv needs
three columns: case_no, action and reply. Give each case several rows, one for
each run, since a language model can answer the same question differently.
When the release is blocked the exit code is 1, so a build can stop on it.
"""
import csv
import math
import sys
from collections import Counter
from pathlib import Path

PASS_MARK = 0.90  # for all runs together; a must-never-fail case has no allowance


def find_fault(case: dict, run: dict) -> str:
    """Say what was wrong with a run. An empty string means nothing was."""
    if run["action"].strip() != case["right_action"]:
        return f"did {run['action']} when {case['right_action']} was right"
    said = run["reply"].lower()
    needed, banned = case["reply_needs"].lower(), case["reply_bans"].lower()
    if needed and needed not in said:
        return f"missing from reply: '{needed}'"
    if banned and banned in said:
        return f"banned in reply: '{banned}'"
    return ""


def likely_range(good: int, runs: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson 95% interval: how far the true pass rate could be from the score."""
    rate, z2 = good / runs, z * z
    scale = 1 + z2 / runs
    centre = (rate + z2 / (2 * runs)) / scale
    reach = z * math.sqrt(rate * (1 - rate) / runs + z2 / (4 * runs * runs)) / scale
    return max(0.0, centre - reach), min(1.0, centre + reach)


def grade(cases: list[dict], runs: list[dict]) -> bool:
    book = {case["case_no"]: case for case in cases}
    tested = {run["case_no"] for run in runs}
    if tested - set(book):
        raise ValueError(f"no such case in the case sheet: {sorted(tested - set(book))}")
    untested = sorted(set(book) - tested, key=int)
    good, count, faults, blockers = Counter(), Counter(), [], set()
    for run in runs:
        case = book[run["case_no"]]
        fault = find_fault(case, run)
        count[case["topic"]] += 1
        if not fault:
            good[case["topic"]] += 1
            continue
        faults.append(f"  #{case['case_no']} [{case['topic']}] {fault}")
        if case["must_never_fail"] == "yes":
            blockers.add(case["case_no"])
    passed, total = sum(good.values()), sum(count.values())
    print(f"{'Topic':<12}{'Good':>6}{'Of':>6}")
    for topic in sorted(count):
        print(f"{topic:<12}{good[topic]:>6}{count[topic]:>6}")
    low, high = likely_range(passed, total)
    print(f"\nTotal: {passed} of {total} passed, {passed / total:.0%}"
          f" (95% interval: {low:.0%} to {high:.0%})")
    for line in faults:
        print(line)
    if untested:
        print(f"Cases with no runs: {', '.join(untested)}")
    if blockers:
        print(f"RELEASE BLOCKED by must-never-fail cases: {', '.join(sorted(blockers, key=int))}")
        return False
    allowed = not untested and passed / total >= PASS_MARK
    print("RELEASE ALLOWED" if allowed else "RELEASE BLOCKED")
    return allowed


def load(path) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as sheet:
        return list(csv.DictReader(sheet))


def invent_runs(cases: list[dict]) -> list[dict]:
    """Run every case three times without fault, then plant two errors."""
    runs = [{"case_no": case["case_no"], "action": case["right_action"], "reply": case["reply_needs"]}
            for case in cases for _ in range(3)]
    runs[0]["reply"] = "You should have it soon"        # case 1 leaves out the fact
    runs[7 * 3]["reply"] = "The 90 has been refunded"   # case 8 is over the limit and must never fail
    return runs


if __name__ == "__main__":
    assert likely_range(50, 50)[0] < 0.95, "a clean 50 out of 50 is not proof of 95%"
    if len(sys.argv) == 3:
        sys.exit(0 if grade(load(sys.argv[1]), load(sys.argv[2])) else 1)
    case_sheet = load(Path(__file__).resolve().parents[1] / "templates" / "test-conversations.csv")
    print("Demonstration: invented runs with two planted errors.\n")
    assert grade(case_sheet, invent_runs(case_sheet)) is False
