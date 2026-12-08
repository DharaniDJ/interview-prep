# 30. The hardest bug you debugged

Index: [00-index](00-index.md) · Related: [13-production-incident-rca](13-production-incident-rca.md), [19-prioritizing-competing-work](19-prioritizing-competing-work.md), [05-most-difficult-task](05-most-difficult-task.md)

## 1. The question

- "What is the hardest bug you have debugged?"
- "How do you debug something you did not write?"
- The research pack says some loops have a debugging round: fix a long, buggy multithreaded program until it compiles and runs, on a timer. This file has a spoken story and a method for that round.

## 2. What the interviewer listens for

- You start from a symptom and narrow with evidence, not with guesses.
- You reproduce the bug before you fix it.
- You find the root cause, then check for the same mistake elsewhere.
- You prove the fix, and you leave a test behind.
- You are honest about which kind of bug it was (not every hard bug is a thread bug).

## 3. Best story and source

**The daylight-saving bug in scheduling (Infor).** On the day clocks go back, a day has 25 hours. Code that assumed every day has the same length gave wrong schedules for real stores.
Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/02-lfso-defects.md` (SAFE MODE, "What was the hardest one?"). Numbers: a normal day has 96 fifteen-minute blocks, a clock-back day has 100, a clock-forward day has 92. This is public arithmetic. It is also the same set of six defects as [19](19-prioritizing-competing-work.md). Here I tell it as a debugging story.
[CONFIRM] That the daylight-saving bug is one of my six real defects. The prep file says to confirm the three defect types first. If it is not real, use the backup.

## 4. STAR-style answer (about 2 minutes)

**Situation.** "At Infor, a large US retail client reported six critical defects in our forecasting and scheduling module. The hardest one was about daylight saving. Schedules for some stores were wrong around the time change. And the schedules for that week would be built soon, so there was a date."

**Task.** "Find the real cause, fix it, and prove it. The fix could not break other clients. That code had few tests."

**Action.** "I did not start with the code. I reproduced the problem first, with the client's setup, in QA. I saw that the wrong results showed up only on the clock-change day. That told me where to look.

The module works in 15-minute blocks. A normal day has 96. The day clocks go back has 100. The day they go forward has 92. I wrote a JUnit test for the 100-block day, and it failed for the same reason as the client's problem. Now I had a clear target.

The cause was an assumption. Code in several places assumed every day has the same length, in a fixed number of blocks. I searched for every place with that assumption, not only the one that failed. I moved the time code to Java's time API with the store's own time zone. Then I added parameterized tests, one test run over many dates and zones. I also included odd zones like Arizona, which does not change its clocks [CONFIRM]."

**Result.** "The fix was reviewed by a senior engineer and checked by QA. The client tested it before it went live. It shipped before the schedules for that week were built. The tests stay in the build, so the bug cannot come back quietly."

**Lessons learned.** "A failing test is the proof that I found the real cause. When one place has a wrong assumption, I look for the same assumption in other places. And for time bugs, I list the strange days first: a clock change, a week edge, midnight."

## 5. 30-second version

"The hardest bug was a daylight-saving defect for a retail client. I reproduced it first, then wrote a failing test for the 100-block day when clocks go back. The cause was code that assumed every day has the same length. I fixed every place with that assumption and added tests over many dates and zones."

## 6. Follow-ups

**"How do you debug code you did not write?"**
"I run it first and watch the symptom. I read the path from the input to the wrong output. I change one thing at a time and re-run the test. I do not rewrite what I do not understand yet."

**"Have you debugged a multithreaded bug?"**
"Not a deadlock in a job, and I do not want to claim it. The closest was ordering and repeats in the Kafka outbox. There, I tested a killed relay and checked that consumers skip repeats. For thread bugs, I practice with a method (section 7)."

**"How did you know it was fixed?"**
"The test I wrote first failed before the fix and passed after. QA ran their regression tests. The client tested it before release."

**"Could the same bug be somewhere else?"**
"Yes, that is why I searched for the assumption, not only the failing line. I also added a short time-handling checklist for review. [CONFIRM: the checklist and the page are in the prep file as items you proposed.]"

**"What would you do differently?"**
"Build one shared time and calendar helper earlier, so every module uses the same rules. And add mutation testing, to check that the tests catch real changes."

## 7. My method for a buggy concurrent program (for the debugging round)

This is a method, not a story from a job. I say that out loud if asked.

1. **Run it and read the symptom.** Does it hang, crash, or print wrong results? A hang points to a deadlock or a missed wake-up. Wrong counts point to a race.
2. **Keep it compiling.** The pack says one reported failure was a fix that stopped the code from compiling. After every change, compile and run again.
3. **List the shared data.** For each shared variable, write which lock guards it. A variable with no lock, or two different locks, is a suspect.
4. **Check the waits.** Is every wait in a `while` loop, not an `if`? Does every state change call notify? Are locks always taken in the same order?
5. **Check shutdown.** Does every thread get a way to stop? The pack reports a barber shop program where 3 of 21 customers stayed stuck at shutdown.
6. **Fix one thing, re-run, repeat.** Say each finding aloud, so the interviewer can follow and help.

See [concurrency lessons](../system-coding/lessons/2-concurrency/00-index.md) for the code practice.

## 8. Backup stories

1. **The red quality gate (Amazon).** The same two queries failed in almost every run. I compared the test path with production and found the prompt and a retrieval setting were different. Use only if asked for a second story. Full story in [05](05-most-difficult-task.md).
2. **Alarms that could never fire (Amazon).** A user told us a menu was empty, and no alarm had fired. I found the alarms watched metrics that were never published. Full story in [13](13-production-incident-rca.md).

## 9. [CONFIRM] in this file

1. The daylight-saving bug is one of my real six defects (section 3).
2. The checklist and the time-handling page (follow-up 4) are mine. The prep file marks them [CONFIRM].
3. I did not name the client, the store count or the tool names. Keep it that way.
4. Arizona in the test set (the prep file names it only as an edge case I list now).
5. Whether I ever debugged a deadlock or a race in a job. The prep files do not show one. Do not claim it.
