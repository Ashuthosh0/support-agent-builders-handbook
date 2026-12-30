# 1. Count what you answer: a support ticket audit

Leave the software demos until this is done. One person can finish it in roughly a day. Quite often it turns up a cheaper remedy than an agent for half of the queue.

## Collect 200 tickets fairly

Take three months of tickets out of your helpdesk and draw 200 by chance. The newest 200 would be the wrong choice, because they mostly show whatever broke last week.

Does your trade have a busy season? Draw a second set from that period. The mix is often different then, and it is the time you most need relief.

Tidy the set before you start:

- Delete duplicates, spam and automatic replies.
- Where one customer wrote several times about a single problem, count it once.

## Name the fix, not the subject

Helpdesk tags tend to record a subject, and a subject such as "Delivery" says very little. What you want is **the thing somebody did that settled it**.

- Tagged *Delivery*, settled by finding the tracking and sending it: call it **status lookup**.
- Tagged *Delivery*, settled by ringing the courier and shipping again: call it **courier investigation**.
- Tagged *Billing*, settled by explaining that a charge was pending: call it **charge explanation**.
- Tagged *Billing*, settled by returning a double payment: call it **refund**.
- Tagged *Account*, settled by sending a reset link: call it **sign-in help**.

So one delivery tag was hiding two separate jobs. The first takes an agent a single lookup. The second should stay with staff.

Read each thread to the end as you go. Customers often reach their true question in message three.

## Rate every kind of ticket

The [ticket sample sheet](../templates/ticket-sample-sheet.csv) has a column for each of these:

| What to record | How |
|---|---|
| Frequency | Times it appears in your sample |
| Effort | Minutes a member of staff spends. Time ten tickets with a stopwatch |
| Home of the answer | A document, a person's memory, or a system that has an API |
| Written rule | Would a new starter manage with instructions alone? |
| Damage from an error | Low, medium or high |

The ratings lead to a verdict:

- **High damage, whatever else is true:** staff decide. The agent may collect details for them.
- **The answer is only in somebody's memory:** get it into a document first.
- **No clear rule:** write one, then rate the ticket again.
- **Clear rule, answer in a document or system, medium damage:** automate it, with approval.
- **Clear rule, answer in a document or system, low damage:** this is where to begin.

## Could the ticket not exist at all?

Take your top five and look for the reason people had to contact you.

| They write to ask | You could |
|---|---|
| Where their order is | Put the tracking link in the message sent at dispatch |
| How returns work | Keep one clear page and link to it in the order email |
| Whether something is in stock | Show stock levels beside the product |
| If they paid twice | Explain pending charges in one line at checkout |
| To move a booking | Include a link for changes when you confirm it |

A quick answer is good. No need to ask is better. Some of these belong with your [checkout and online store repairs](https://hexpilotai.com/blog/ecommerce-store-cart-abandonment-checkout-fixes). Others need only an [automatic message when an order changes](https://hexpilotai.com/solutions/workflow-automation).

## Put hours against it

**Hypothetical example.** Imagine a shop with 900 tickets a month, and this result from its sample of 200:

| Kind | In sample | Percentage | Per month | Minutes | Hours a month |
|---|---|---|---|---|---|
| Status lookup | 62 | 31% | 279 | 6 | 27.9 |
| Return policy | 28 | 14% | 126 | 5 | 10.5 |
| Address change | 14 | 7% | 63 | 7 | 7.4 |
| All other kinds | 96 | 48% | 432 | 14 | 100.8 |

Look at the top three rows together. They hold 52% of the tickets, yet they use 46 hours out of 147, or about 31%. Boring tickets are fast tickets. That is why automating "half the tickets" never frees half the team.

Suppose the agent completely settles 7 in 10 of them. The saving is 32 hours each month. Take off perhaps six for the weekly review and 26 remain. Set those against what the agent costs to build and run.

Hours may not be your main gain. It could be answering at midnight, or getting through a peak without temps. Put the benefit you are buying in writing now, and you will be able to check for it later.

Remember too that 200 tickets give only an approximate picture. Something seen 14 times might truly be anywhere between about 4% and 11% of the total. Something seen three times cannot carry a business case.

## Start small

Two or three kinds of ticket on a single channel is plenty.

- **Web chat** is gentler than email. People are still there, so they fill in missing details straight away.
- **[WhatsApp](https://hexpilotai.com/solutions/whatsapp-business-automation)** suits you if customers are using it to reach you today.
- **Phone** is another project, since speed and identity behave differently on a call. See our page on [voice agents for incoming calls](https://hexpilotai.com/solutions/ai-receptionist-inbound-voice-agent).

## Reasons to stop here

- Your biggest kind of ticket is below 10%, which leaves nothing repetitive to hand over.
- The rule depends on the customer, or on which colleague is working.
- The system with the answers offers neither an export nor an API.
- You handle fewer than about 150 tickets a month. We have no study behind that figure. It is a rule of thumb, and under it saved replies usually come out ahead.

If volume is the obstacle, use the day to write [help content an assistant could draw on in future](https://hexpilotai.com/blog/rag-knowledge-assistant-repeat-customer-questions). You will benefit whether or not an agent ever follows.

Next: [what it may touch](02-what-it-may-touch.md).
