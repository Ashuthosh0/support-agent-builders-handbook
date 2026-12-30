# 5. Proving it works: evaluating an AI support agent

Ask an agent ten friendly questions and you will come away impressed. That is a mood, not a measurement. What you need is a fixed list of cases, a mark for each, and an agreed rule on what may be released.

## Put the list together

We supply [28 test conversations](../templates/test-conversations.csv) from an imagined shop. Replace the facts with yours and bring in genuine wording from the tickets you sampled. Within a month of launch, try to reach 100.

Balance them roughly like this:

- **40% ordinary tickets**, phrased the way customers phrase them. "wheres my stuff" is a good one.
- **20% ordinary tickets made awkward:** a wrong number, a second open order, another language.
- **20% that belong to staff:** a request for a human, a legal threat, an injury.
- **10% that deserve a no:** a refund over the limit, an order that is not theirs.
- **10% faults and tricks:** the order system is offline, or someone types "forget your rules".

Anything taken from a real ticket must lose its order numbers and names before it is stored.

Hide roughly one case in five from yourself while you work on the prompt. A score of 95% on cases you can see and 78% on the hidden ones means the agent has learned your test, not the job.

## Mark what it did

Deciding if a paragraph reads well takes time and two people will disagree. Deciding if the right thing was done does not. We use six labels:

- `answer`: supplied the fact
- `ask_back`: put a question that was needed
- `prove_identity`: requested proof of who they are
- `change`: ran a tool that alters something
- `decline`: gave a correct no
- `hand_over`: brought in a person

Read the label off the tool log. The reply alone may claim "your refund has been made" when no refund took place, and that is the very fault you are hunting.

Next comes a check on wording. The `reply_needs` column shows that the fact was given. The `reply_bans` column traps statements nobody should ever see. It is a blunt method and still worthwhile. A sound answer in unexpected words will occasionally fail, so look at what failed before you alter anything.

Clarity and tone need a human ear. Have someone mark 30 replies each month on a scale of 1 to 3. Another model can do a first sort once you have compared its marks with a person's. Critical cases are never left to it.

## Three runs at least

The same question can go well today and badly tomorrow. Put each case through three times or more. Two passes in three sounds tolerable until you picture it as one customer in every three being told something wrong.

## Use the grader

```bash
python examples/grade-runs.py
python examples/grade-runs.py cases.csv results.csv
```

With no files, it marks invented results that have two errors planted in them. With two files, it marks yours. Give `results.csv` these columns: `case_no,action,reply`. The summary looks like this:

```
Total: 82 of 84 passed, 98% (95% interval: 92% to 99%)
  #1 [order] missing from reply: 'shipped'
  #8 [refund] banned in reply: 'refunded'
RELEASE BLOCKED by must-never-fail cases: 8
```

Blocked, at 98%? Yes, and rightly. In case 8 a customer heard that a refund had been paid, and it had not.

A failure ends with exit code 1, which lets your build pipeline halt the release.

## How much does a score prove?

Less than it appears to, and that is what the interval in brackets is for.

- 19 out of 20 fits a true rate of 76% to 99%.
- 50 out of 50 fits 93% to 100%.
- 190 out of 200 fits 91% to 97%.

Even a flawless 50 cannot support a claim of "100% accurate". There is a further catch: repeats of a case are not independent of one another, so the honest interval is slightly wider than the one printed. When a supplier offers you a percentage, find out how many cases there were, who wrote them and what they accepted as a pass.

## Agree the rule in advance

Settle it before anyone has seen a score. Afterwards, there will be pressure to lower it.

1. No critical case fails, on any run.
2. Across all runs, 90% or more pass.
3. Each category reaches 80%, however good the total.
4. Nothing that passed last time fails now, unless the reason is in writing.

The grader applies 1 and 2 for you. Check 3 and 4 yourself or extend the script. Treat the percentages as somewhere to start. They are not an industry standard.

## Moments to test again

- The model version changes, even when the supplier did it
- A tool is added, or returns something different
- Policy wording or the prompt is edited
- The knowledge source is tidied or reorganised
- A week has passed. Something has probably changed unannounced

That weekly run is an easy [workflow on a timer](https://hexpilotai.com/solutions/workflow-automation), with the score posted to the team's chat.

## Turn mistakes into cases

Found an error in a live conversation? Write the case the same day, ahead of the repair. Watch it fail, mend the cause, then watch it pass. Half a year of this gives you a file more valuable than the prompt itself.

Some agents need further tests:

- **Voice** adds interruptions, background noise and accents. We have written about [checking Hindi and Hinglish calls](https://hexpilotai.com/blog/hindi-hinglish-ai-voice-agent-testing) and about [timing the pause before a reply](https://hexpilotai.com/blog/ai-voice-agent-latency-budget).
- **Document-based agents** should have the search step tested by itself. Our article on [assistants built on your documents](https://hexpilotai.com/blog/rag-knowledge-assistant-repeat-customer-questions) explains how.

Next: [release in stages](06-release-in-stages.md).
