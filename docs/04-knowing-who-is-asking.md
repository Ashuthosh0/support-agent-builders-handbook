# 4. Knowing who is asking: identity, memory and privacy

A warm "welcome back" is pleasant. Hearing that the shop told your flatmate about your order is not. What separates the two is how certain you are of the person at the other end.

General information, not legal advice. Sources checked December 2026.

## What each clue is worth

- **A phone number you know.** It points to a line or device, unless it was faked. You cannot tell who has the phone in their hand.
- **An email address you know.** Somebody typed or used it. They may have lost control of the account since.
- **A signed-in session.** Your sign-in was passed. In an old session, that is all you can say.
- **An order number plus postcode.** This person has seen the email or the parcel. The buyer may be someone else.
- **A one-time code sent to a contact on file.** They have control of that contact at this moment. Others may share it.

Numbers get recycled by phone companies, passed round a family or shared across an office switchboard. A yes-or-no idea of identity does not fit that, so use steps.

## A ladder of trust

| Step | What gets you there | What the agent can then do |
|---|---|---|
| 0 | No match at all | General questions only |
| 1 | A known email or number | Welcome them back and ask how it can help |
| 2 | One or two correct details from your records | Talk about that booking or order |
| 3 | A new sign-in, or a one-time code | Edit details, and approve refunds inside the limits |

At step 1 the agent gives nothing away, not even that there is an order. Asking whether the chat concerns "your order of 2 December" has already told a flatmate too much.

In the [action guard](../examples/action-guard.py), the step is held in the session and compared with what each tool requires. Fields beyond the current step are never shown to the model, and nobody can sweet-talk it into revealing what it does not have. For phone calls, our piece on [recognising people who ring again](https://hexpilotai.com/blog/ai-voice-agent-memory-returning-callers) applies the same principle and includes an example tool contract.

When you check someone:

- Cap the tries. Three an hour per account is one option.
- If a detail is wrong, do not reveal which.
- Use only contacts that were on file before today. Where the number was changed this morning, a colleague takes over.

## One format for each number

`020 7946 0018`, `00442079460018` and `+442079460018` are the same line. Store every number in [E.164 format](https://www.twilio.com/docs/glossary/what-e164), which is a plus sign, the country code, then the number, with a maximum of 15 digits. Let a maintained library do the work, for example [libphonenumber](https://github.com/google/libphonenumber). Home-made patterns miss cases. Email addresses need only be lower-cased for comparison. Make no other change to them.

## A short memory is a good memory

Being able to store something is no reason to. Whatever you do keep should have a source, a date and an end.

**Worth keeping, with suggested expiry**

- The link to their record in your main system, for as long as the account lives
- Their chosen language, until 12 months after the last contact
- A promise still open, with its owner and deadline, until it is fulfilled
- When you last spoke and an outcome code, for 12 months
- A need they told you to note, such as "I can't manage phone calls, please write", until they say otherwise

**Better not kept**

- *Codes, passwords and card numbers.* You have no use for them and a leak would do real harm.
- *Guesses at mood or character.* They are unproven, and nobody enjoys finding them.
- *Passing mentions of politics, religion or health.* [Article 9 of the GDPR gives these special protection](https://gdpr-info.eu/art-9-gdpr/), as do similar laws.
- *Duplicates of orders.* They fall out of date. Fetch the original.
- *A summary the model wrote, reused later as fact.* A single mistake then lasts for ever.

That final item catches many teams out. Summaries are for staff to read. What the agent needs is live data and outcome codes.

## Expect memory to be wrong

- Put it as a question: "Are you writing about the return that's open, or something else?"
- After a no, leave the subject alone until the conversation ends.
- Fetch the live record afresh ahead of any change.
- If "that isn't me" comes from the same number a second time, treat the number as unknown until someone has checked it.

## When people ask about their data

There is no set wording for these requests, and a chat with your agent is as valid a place as any.

- **GDPR, in the EU and the UK:** you have one month, which can be extended by two for complex cases. Source: [Article 12](https://gdpr-info.eu/art-12-gdpr/).
- **CCPA, in California:** you have 45 calendar days, and another 45 if you give notice. Source: [the Attorney General's page](https://oag.ca.gov/privacy/ccpa).
- **DPDP Act, in India:** Section 12 covers correction and erasure, and the main duties apply from May 2027. Source: [text of the Act](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf). Our [explainer on DPDP and TRAI rules](https://hexpilotai.com/blog/trai-dlt-dpdp-compliance-ai-calls-sms-whatsapp) lays out the dates.

The agent's part is to **record** what was asked. Checking identity and doing the work is for a person. Otherwise a borrowed phone would be enough to wipe out somebody's history.

Know where your conversations end up before you open. Copies may sit in transcripts, the helpdesk, analytics, a search index, backups and with the model supplier. Removing one copy leaves the rest. Voice platforms have their own settings. In Retell, for instance, [each agent's retention can run from one day to two years](https://docs.retellai.com/general/compliance.md).

## Be open about it

A single line in the chat window will do, linked to the detail: "You're chatting with an automated assistant. Chats are stored for 90 days so that we can improve our support." Check that this is what really happens and that the privacy notice agrees. Clinics in the US carry extra duties, which our article on [AI receptionists under HIPAA](https://hexpilotai.com/blog/hipaa-compliant-ai-receptionist-clinics) describes.

Next: [proving it works](05-proving-it-works.md).
