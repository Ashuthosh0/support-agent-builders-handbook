# The Support Agent Builder's Handbook: AI Agents for Customer Support

Most support bots send people to a help page and stop there. This handbook is about the other kind: an AI agent that looks up the order, makes the permitted change and closes the ticket. Support leads can use it to pick the right work to automate. Developers can use it to connect a language model to live orders and accounts without handing over the keys. You also get a sheet for auditing tickets, Python code that enforces approval limits, 28 test cases and a script to mark them.

[HexPilot AI](https://hexpilotai.com) maintains it. Our own work includes [customer support agents on WhatsApp, email and web chat](https://hexpilotai.com/solutions/ai-customer-support-agent).

## What is inside

Read these in order the first time:

1. [Count what you answer](docs/01-count-what-you-answer.md): find the tickets an agent should begin with.
2. [What it may touch](docs/02-what-it-may-touch.md): set what can be read, what can be changed, and whose approval is needed.
3. [Passing to a person](docs/03-passing-to-a-person.md): fix the moment staff step in and the information they get.
4. [Knowing who is asking](docs/04-knowing-who-is-asking.md): greet returning customers without giving away their data.
5. [Proving it works](docs/05-proving-it-works.md): test before release, then keep testing in later months.
6. [Release in stages](docs/06-release-in-stages.md): open up gradually and report figures you can stand behind.

**Files to take away**

- [Ticket sample sheet](templates/ticket-sample-sheet.csv): rate each kind of ticket. A few rows are filled in to show how.
- [Handover note](templates/handover-note.md): everything staff need when a conversation reaches them.
- [Test conversations](templates/test-conversations.csv): 28 cases, each with the right action and a flag if it must never fail.
- [Go-live checks](templates/go-live-checks.md): finish the whole list before opening to customers.
- [Action guard](examples/action-guard.py): Python that checks identity, applies limits and makes retries safe.
- [Run grader](examples/grade-runs.py): works out pass rates with their intervals, and blocks a bad release.

## Is an agent the right answer?

Say yes only if all of this holds:

- **The queue is repetitive.** A handful of ticket types fill much of it. Get this from a count, not from memory.
- **The answers can be looked up.** The agent can reach a system holding the facts, and the rules for using them fit on paper.
- **A named reader exists.** Someone goes through the agent's conversations each week.

With few tickets, or mostly judgement calls, spend less and gain more by improving help articles and saved replies. And where late parcels cause the tickets, the cure is in the warehouse.

## Seven habits of a safe agent

1. **Write limits as code.** Clever wording can sway a model's reply, but an `if` statement does not listen. The prompt is the wrong place for a limit.
2. **Separate looking from changing.** They need their own permissions, and only looking is switched on at launch.
3. **Treat contact details as hints.** An email address or phone number suggests who is writing. It proves nothing.
4. **Wait for confirmation.** The agent reports success once the system has reported it, never before.
5. **Pass on findings and promises.** Both travel with the ticket each time staff take over.
6. **Keep a list of unforgivable errors.** Report it separately, so that a good average cannot hide one.
7. **Measure needs met.** Keeping customers away from your staff is not the goal.

## The route a message takes

```mermaid
flowchart TD
  M[Message arrives] --> P{Staff only?}
  P -->|Danger, legal threat or wants a human| S[Send to staff with a note]
  P -->|Agent can try| T[Choose a policy or a tool]
  T --> W[Action guard]
  W -->|Identity too weak| V[Request proof]
  V --> W
  W -->|Lookup permitted| L[Reply using current records]
  W -->|Change inside the limit| O[Act a single time, then report it]
  W -->|Over the limit| S
  L --> Q{Need met?}
  O --> Q
  Q -->|It is| R[Record the result]
  Q -->|It is not| S
```

Notice that the action guard is plain software, not AI. The model puts in a request and the guard rules on it. Most of the scary outcomes disappear with that single design decision.

## Where teams go wrong

- **They begin with the most painful tickets.** Those are the difficult ones, so customers get wrong answers in a confident voice. *Begin with dull tickets that come in all day.*
- **They give the model one `run_query` tool.** Nothing is then off limits for reading or changing. *Build small tools that each do one thing.*
- **They treat silence as success.** The customer may have given up or gone to a competitor. *Look for a second contact within seven days.*
- **They bury the route to a human.** People get angry, then write a public review. *Mention it early, and say who will help.*
- **They test with neat, courteous questions.** Then "wheres my stuff" arrives and the agent is lost. *Take the wording from past tickets.*

## Sources and wider reading

From our site:

- [Why solving a ticket beats deflecting it](https://hexpilotai.com/blog/ai-customer-support-agent-resolve-tickets)
- [Caller memory for voice agents](https://hexpilotai.com/blog/ai-voice-agent-memory-returning-callers)
- [Using approved documents to answer repeat questions](https://hexpilotai.com/blog/rag-knowledge-assistant-repeat-customer-questions)
- [What a phone agent must pass before release](https://hexpilotai.com/blog/ai-receptionist-production-checklist)
- [Preventing refused deliveries, and the tickets they cause](https://hexpilotai.com/blog/cod-confirmation-rto-reduction-d2c)
- [Glossary, including idempotency, grounding and handoff](https://hexpilotai.com/glossary)

From elsewhere:

- The two OWASP risks with most bearing on this work: [prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) and [excessive agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)
- On customers asking to view or erase their data: [California's privacy law summary](https://oag.ca.gov/privacy/ccpa) and [Article 12 of the GDPR](https://gdpr-info.eu/art-12-gdpr/)

**Pages for your sector:** [home services](https://hexpilotai.com/industries/hvac), [education](https://hexpilotai.com/industries/education-coaching), [property](https://hexpilotai.com/industries/real-estate) and [ecommerce](https://hexpilotai.com/industries/ecommerce-d2c).

**Close relatives of this agent:** [a helpdesk agent for employees](https://hexpilotai.com/solutions/employee-helpdesk-agent) and [a knowledge assistant that answers but never acts](https://hexpilotai.com/solutions/business-knowledge-assistant).

## Who we are

HexPilot AI is based in India and builds automation for clients around the world. You do not need us to follow any of this. For a second pair of eyes on your mix of tickets, [send us a message](https://hexpilotai.com/contact).

## Helping to improve it

Two things are especially useful: failures you have witnessed, and test cases from sectors missing here. Strip out order numbers and real names before you share. We last checked the sources in December 2026.

## Licence

Code is under MIT. Templates and text are under CC BY 4.0. The full terms are in [LICENSE.md](LICENSE.md).
