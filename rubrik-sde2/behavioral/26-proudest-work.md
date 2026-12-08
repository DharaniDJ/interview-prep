# 26. Your proudest work

Index: [00-index](00-index.md) · Related: [04-walk-me-through-your-project](04-walk-me-through-your-project.md), [05-most-difficult-task](05-most-difficult-task.md)

## 1. The question

- "What are you most proud of?"
- "What is the best thing you have built?"
- "Tell me about a project you would show a friend."

## 2. What the interviewer listens for

- Real impact, with a number and a method.
- Your own part is clear.
- You care about users, not only code.
- You can say what you would do differently.

## 3. Best story and source

**The Jenkins-to-Jama sync service (Rheem).** Fully my design, code, tests and rollout. My mentor reviewed the design and the code.
Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/01-jenkins-jama-sync-service.md` (SAFE MODE section only) and `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/00-overview.md` section 0.3. I say only the numbers in 0.3.

## 4. STAR-style answer (about 2 minutes)

**Situation.** "At Rheem, in 2024, our automated tests ran in Jenkins. But the official test record was Jama Connect, where managers decide whether a release is ready. Nothing connected the two tools. QA opened each Jenkins report and typed the results into Jama by hand. It took most of a day every week, and Jama was often a day behind."

**Task.** "Connect Jenkins and Jama so results reach Jama on their own, in the right place, within minutes. It had to work for three teams: firmware, cloud and app. And it could never slow down or break a build."

**Action.** "First, I timed the manual Jama work with QA, for a baseline. Then I studied the Jama API. One rule shaped the design: you cannot create a test run directly. You create a test cycle, and Jama creates the runs.

I built a Spring Boot service. When a build ends, a shared Jenkins step sends a small message. The service checks it, saves it, and replies right away. A background worker reads the test report, finds the Jama ID in each test name, creates the cycle and updates the runs.

I designed for failure. Each build has a unique key, so a repeat message does nothing. If Jama is busy, the service waits and retries. A nightly check catches any build it missed. A test with no Jama ID goes to an 'unmapped' list. If my service has a problem, the build still passes."

**Result.** "About 45 test jobs from three teams used it. QA's manual reporting time fell about 85%, from about 6 hours a week to under 1. We timed it for 3 weeks before and 3 weeks after, with the QA lead. Results reached Jama in about 3 minutes, not the next day."

**Lessons learned.** "Measure before you build. The baseline made the result clear. Integrations fail, so design for it. And a helper tool must never break the main pipeline. That is why teams trusted it."

## 5. 30-second version

"At Rheem, QA typed Jenkins results into Jama by hand. I built a Spring Boot service that does it on its own, with retries, unique keys and a nightly check. About 45 jobs from three teams used it. Manual time fell about 85%, and results reached Jama in about 3 minutes, not the next day."

## 6. Follow-ups

**"85% of what? How did you measure it?"**
"Of the time QA spent typing automated results into Jama. About 6 hours a week, down to under 1. A simple time check, three weeks before and three after, with the QA lead. It is not 85% of all QA work."

**"Why event-driven, not polling?"**
"Polling adds a wait and many calls that find nothing. An event starts the work the moment a build ends. A nightly check covers anything an event missed."

**"What if it writes wrong results?"**
"Each build has its own Jama cycle, so a bad sync stays in one cycle. I would stop the worker, mark that cycle invalid, re-run from the saved Jenkins report, and add a test for the bug."

**"Who approved a tool writing to the official record?"**
"The QA lead owned the record, so we set it up with them. Every change shows the service account as the editor, and each result links to its Jenkins build, so it is easy to audit."

**"What would you do differently?"**
"Report the slow cases, not only the typical time. And check existing tools longer before building. I do not remember a ready-made option that fit. The deciding factor was our custom mapping across three teams."

## 7. Backup story

**The 19-day log pipeline (SuperPe)**: about 63% less logging spend and a faster query path. See [09-tight-deadline](09-tight-deadline.md). Or the Kafka outbox: [04-walk-me-through-your-project](04-walk-me-through-your-project.md).

## 8. [CONFIRM] in this file

1. All Rheem numbers are the safe numbers from the prep file. You have not confirmed them yet.
2. Do not say "60% faster status updates" (an old resume claim). Say "next day to about 3 minutes".
3. The handoff: "a runbook and a handoff doc" is in the safe layer. Leave out a replay command and owner training until you confirm.
4. Do not give names, host names or ports.
