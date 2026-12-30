# 3. Passing to a person: escalation and handover

Nobody minds being told that a colleague has to help. What they mind is starting the story again from the beginning. The poorest handover you make is therefore the fairest measure of your agent.

## Write triggers you can detect

"Escalate when appropriate" gives you nothing to test. Every trigger needs a signal and a deadline.

**Straight away**

- Fire, injury, electric shock or danger to life, at any hour. Signal: a word list, backed by a flag from the model.
- The customer wants a human, in whatever words, the first time they say so. If the team is off, use the next staffed time.
- Two replies in a row have not helped. Signal: a counter in code.
- There is no fact to give, because the search or tool came back empty.

**Before the agent replies**

- The same customer is back with the same problem. Signal: a search of their earlier tickets.

**Inside the hour**

- An account has been taken over, or a payment was taken twice. Signal: what the customer says, or a tool result.

**Before the day ends**

- A journalist, a regulator or a legal threat. These go to a named person. Signal: word list and model flag.
- A request to see, correct or delete data. Log it today. Signal: model flag.

**By the time you promised**

- An action over the limit. Signal: the guard answers `needs_person`.

Three of these run in code ahead of the model: danger, asking for a human, and legal or press contact. Someone with a burnt hand must not be sent a sunny paragraph on the warranty.

Unnecessary handovers cost a little. A missed one costs far more. Make the word lists broad and live with some false alarms.

## Give staff five things

The [handover note](../templates/handover-note.md) is kept brief deliberately.

| Staff need to know | Useful | Useless |
|---|---|---|
| What is wanted | "Needs the replacement by Saturday" | "Unhappy customer" |
| What is known | "A1009 was delivered 2 Dec, as of 14:02" | "It was delivered" |
| What has been tried | "Return offered, refused because Saturday is the deadline" | "Did troubleshooting" |
| What we said we would do | "Answer by 16:00 today" | An empty field |
| What you must decide | "Can the new one go out before the old one is back?" | "Please look into this" |

Protect the note in two ways. First, **let code copy the facts** out of tool results, and leave the model to write just the want and the decision. It then has no chance to make up a delivery date. Second, **link the whole conversation**, one click away. A summary is a time-saver and should not be treated as evidence.

## Tell the customer what is coming

They need a who, a when and a what:

> "I'm passing this to our returns team. They have your order number and your photo, so there is nothing to send again. You'll get a reply in this chat by 4pm today."

Outside opening hours, try: "The team is back at 9 tomorrow. Your message is waiting for them, and you'll have an answer by 10." The word "shortly" has no place here.

Those times must come from the staff rota, calculated in code. Left to itself, a model will offer whatever sounds pleasant.

## Five ways handovers break

1. **No one watches the queue.** Give each trigger an owner, by name, and somebody to cover for them.
2. **The deadline slips by.** Raise an alert when 75% of the time has gone, then escalate a second time.
3. **The agent talks over a colleague.** Store one flag for who is speaking, and read it ahead of every reply.
4. **The customer rings after chatting.** Look for their open tickets before the conversation begins.
5. **Somebody closes the ticket unanswered.** Show the customer why, and let a reply open it again.

Track the deadlines from the first day. If customers could pick one figure for you to report, it would be **promises kept**.

Phone handovers have an extra gap to cover: the colleague may not pick up. Our article on [sorting out-of-hours calls](https://hexpilotai.com/blog/after-hours-ai-dispatch-hvac-plumbing-roofing) works through it for the trades, and [this look at human and AI answering](https://hexpilotai.com/blog/ai-vs-human-answering-service) explains how to combine them.

## When someone is upset

Fine-grained emotion detection is not reliable, and customers can tell when they are being handled. A few fixed habits work better:

- Suggest a human early. Do not wait for the request.
- If the fault is real, apologise one time and say what will be done. Repeating it in later messages adds nothing.
- After bad news, drop the cheerful tone.
- Leave arguments about blame alone. Note what was said and pass it over.

**Hypothetical example.** The courier has lost a birthday present.

> Poor: "Oh no, that sounds so frustrating! I'd love to help you sort this out!"
>
> Good: "I'm sorry, the courier has lost it, so it will not be there for the birthday. Leena on our team can send another or refund you. Tell us which you prefer, and she will answer by 3pm."

The good version uses plain facts, admits the birthday is missed and says who is dealing with it.

## A weekly sort

Put the week's handovers into groups and act on each:

- **Handed over too late.** Sharpen the trigger and write a new test case.
- **A tool or permission was lacking.** Weigh it up with the [guide to tools and limits](02-what-it-may-touch.md).
- **A fact was lacking.** Put it in the knowledge source.
- **Correctly handed over.** Leave it. The system did its job.

The late group teaches you most, and it hides well because the tickets look ordinary. Search for it among conversations that ran past six messages.

What must go to staff varies by trade. For a [medical clinic](https://hexpilotai.com/industries/medical-clinics) it is symptoms. For a [law firm](https://hexpilotai.com/industries/law-firms) it is anything near to advice. Sit down with the people taking those calls now and draw up your own list.

Next: [knowing who is asking](04-knowing-who-is-asking.md).
