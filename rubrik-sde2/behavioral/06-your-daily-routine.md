# 06. Your daily routine

Index: [00-index](00-index.md) · Related: [07-agile-and-estimation](07-agile-and-estimation.md)

## 1. The question

- "Walk me through a normal day."
- "What does your week look like?" (The pack lists "your daily routine" as a reported question.)

## 2. What the interviewer listens for

- Do you plan, or react all day?
- How do you split time between building, reviewing, and keeping things running?
- Do you check on what you shipped?
- Are you a person others can rely on?

## 3. Best story and source

**No prep file describes a normal day.** I will not make up your calendar. Below is a draft built from things your prep files do show you do. Anything else is marked.

| Habit | Where it comes from | Status |
|---|---|---|
| Check alarms and pipeline results for services you own | You rebuilt a service's alarms; you run a release gate | Supported by the prep files |
| Write code and tests, in small changes | Prep files show many small, reviewed changes | Supported |
| Review teammates' changes | [GUESS] normal for the job | [CONFIRM] |
| Write and update design docs and runbooks | You wrote runbooks at Rheem and Infor | Supported |
| Daily standup, sprint planning | The PDF mentions sprints and sprint boards | [CONFIRM] the real cadence |
| Time for learning | You learned Kafka, Athena, Firehose on the job | Supported |

## 4. STAR-style answer (about 2 minutes)

For this question, use "Morning, Middle, End of day". Keep it real. Replace the [CONFIRM] parts with your true routine.

**Morning.** "I start by checking what I own. Are the alarms quiet? Did last night's pipeline run pass? If my quality gate is red, I look at which query failed before I do anything else. [CONFIRM: your real morning.] Then I read my messages and review requests. I answer the ones that block someone first."

**Middle.** "Most of the day is focused work. I pick one task. I write a failing test first when I can. I keep changes small, so reviews are fast. I take a break from code to write a short note when a decision is not obvious. [CONFIRM]"

**End of day.** "I update the task, write what I learned, and leave a note on anything half done. If I shipped something, I check the dashboard before I log off. I do not like surprises in the morning."

**Weekly.** "Once a week I clean up. I read the alarms that fired, I update runbooks, and I plan what to ship next. [CONFIRM]"

**Result.** "This routine keeps small problems small. I find out about a failing check from my own dashboard, not from a user."

**Lessons learned.** "After the PDF rollback at SuperPe (file 12), I started to watch the numbers for a few days after a release. [CONFIRM: your real habit.] Now checking is part of the day."

## 5. 30-second version

"I start by checking my alarms and pipelines. Then I do focused work in small changes, with tests, and I handle reviews early so I do not block others. I end by noting what is half done and checking dashboards for what I shipped. Once a week I clean up runbooks and plan."

## 6. Follow-ups

**"How do you decide what to do first?"**
"Things that block others, then things that are live and risky, then planned work. See [19-prioritizing-competing-work](19-prioritizing-competing-work.md)."

**"How much of your day is coding?"**
"[CONFIRM your real ratio.] Say a range, such as 'about half, the rest is review, design and operations.'"

**"What do you do when you are blocked?"**
"I write down what I tried and what I think the cause is, then ask one precise question. I work on a second task while I wait."

**"How do you stay up to date?"**
"I learn from the task. I read the official docs first. For Kafka at Infor, I read the producer settings, built a demo, and tested outages before writing real code."

**"Do you work on-call?"**
"[CONFIRM.] If yes: say how often and one lesson. If you are not sure, say 'My team had alarms and a rotation.' Only say it if true."

## 7. Backup

If they want a "week" and not a "day", use the story of a release: plan, small changes, check numbers after. Example: the staged release (10%, 50%, everyone) after the bank statement rollback: [12-a-mistake-or-failure](12-a-mistake-or-failure.md).

## 8. [CONFIRM] in this file

1. Your real daily schedule and meeting cadence.
2. On-call or not.
3. Coding versus review ratio.
4. All Morning/Middle/End statements above are drafts. Edit them to match your life.
