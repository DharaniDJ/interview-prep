# 17. Helping or mentoring others

Index: [00-index](00-index.md) · Related: [15-ownership-beyond-your-role](15-ownership-beyond-your-role.md), [20-working-across-teams](20-working-across-teams.md)

## 1. The question

- "Tell me about a time you helped a teammate grow."
- "Have you mentored anyone?"
- "How do you make other people more effective?"

## 2. What the interviewer listens for

- You teach, not only do. Others can work without you after.
- You made it easy: tools, examples, short sessions.
- You checked the first results of the person you helped.
- You have a result that is not only your own output.

## 3. Best story and source

**A step library so QA could write tests on their own (Rheem).** I built an end-to-end test framework. To scale it, I built a step library, ran a short workshop, and reviewed QA's first tests.
Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/02-e2e-test-framework.md` (Safe STAR, "Action" and "Result"). Numbers there are the safe ones: about 35 tests written by me, about 175 by QA, team of 5.

## 4. STAR-style answer (about 2 minutes)

**Situation.** "At Rheem, our connected water heaters have three layers: the heater, the cloud and the mobile app. Tests checked one layer at a time, and many red results were false alarms. QA had five people. Writing a new end-to-end test took about a day and a half with the old tools."

**Task.** "I built one framework that tests the whole chain. But a framework only helps if other people can use it. My task was to make it easy for QA to add tests without new hires."

**Action.** "I built a step library. A new test reuses steps like 'set the temperature' and 'wait for the heater to report'. A QA engineer does not need to know the app driver or the cloud protocol to use them.

I wrote the first tests myself, about 35, while I built the library, so the examples were real. I ran a short workshop for QA. Then I reviewed their first tests, and asked what was hard. I changed the steps that people found confusing."

**Result.** "A new test that reuses steps took about 3 hours, not a day and a half. We timed ten of them, and the old number was QA's estimate. The same five-person QA team wrote about 175 new tests with no new hires. I wrote about 35 of the total."

**Lessons learned.** "Build for the people who will write the next hundred tests. The best help is a tool that works when I am not in the room. I also learned to review early, when it is cheap to change."

## 5. 30-second version

"At Rheem, I built an end-to-end test framework and a step library, ran a workshop and reviewed QA's first tests. A new test went from a day and a half to about three hours. The same five QA engineers wrote about 175 tests, and I wrote about 35."

## 6. Follow-ups

**"What was the hardest part to teach?"**
"The difference between a test failing and a setup being broken. A broken setup shows as BLOCKED, not FAILED, so the right person gets the alert. [CONFIRM: that you taught this.]"

**"Did anyone resist?"**
"[CONFIRM.] If yes: say how you listened. For the sync tool at Rheem, the PDF notes say the team was unsure about automation. I added clearer logs and a short guide. I sat with them for the first runs. That story's numbers conflict with the prep files, so I skip the numbers."

**"How do you give code review?"**
"I ask questions first. I comment on what could break. I praise a good idea in the same review. [CONFIRM: your real style.]"

**"Mentoring a junior engineer?"**
"At SuperPe, I paired with a newer teammate on a penny-drop duplicate issue. I did the design, they did log checks and tests. They learned the logs and the fix. See [08-productive-under-pressure](08-productive-under-pressure.md)."

**"How do you know it worked?"**
"Two numbers: time to write a test, and number of tests QA wrote on their own. Both moved."

## 7. Backup story

The penny-drop pairing: [08-productive-under-pressure](08-productive-under-pressure.md). Or the Rheem handoff: a runbook and a handoff doc. [CONFIRM: the replay command and training the owner are model details, so leave them out until you confirm.]

## 8. [CONFIRM] in this file

1. 35 and 175 test counts, 3 hours versus 1.5 days: these are the Rheem safe numbers, not yet confirmed by you.
2. Whether you ran a workshop. The safe STAR says yes.
3. What you taught, in your own words.
