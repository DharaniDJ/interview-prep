# 33. Quality: testing, code review and release habits

Index: [00-index](00-index.md) · Related: [12-a-mistake-or-failure](12-a-mistake-or-failure.md), [13-production-incident-rca](13-production-incident-rca.md), [19-prioritizing-competing-work](19-prioritizing-competing-work.md), [04-walk-me-through-your-project](04-walk-me-through-your-project.md)

## 1. The question

- "How do you make sure your code is correct?"
- "What is your testing approach?"
- "How do you do code review?"
- "How do you release safely?"
- The Rubrik doc says to "validate your solution with test cases" in the coding rounds, and a hiring manager will ask the same about real work.

## 2. What the interviewer listens for

- A habit, not a slogan. Something I do the same way each time.
- Tests that match real data shapes, not only easy cases.
- A second pair of eyes on changes users can see.
- Release steps that let me undo a change.
- Honesty about what tests cannot prove (coverage is not correctness).

## 3. Best story and source

**Tests that guard the fix, then tests on every merge (Infor).** I fixed six critical defects, and I wrote a failing test before each fix. I added tests around the area. Later I wrote the stages for a merge pipeline that ran about 180 API tests in about 15 minutes.
Sources: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/02-lfso-defects.md` (SAFE MODE) and `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/03-erp-rest-apis-jenkins.md` (SAFE MODE). Habits from other projects come from files 12, 13 and 05, and from the Rheem retry rule in `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/00-overview.md` (section 0.6).

## 4. STAR-style answer (about 2 minutes)

**Situation.** "At Infor, I fixed critical defects in a large, older Java module that forecasts store traffic and builds schedules. It had few tests. A fix in that code could break something else, and the bugs only showed on rare days, like a clock change."

**Task.** "Fix six defects, and make sure each one stays fixed. Also, later, make the checks run on their own, so release checks did not depend on a person."

**Action.** "For each defect, I used the same steps. First I reproduced the problem. Then I wrote a JUnit test that failed for the same reason. Only then I changed the code. A senior engineer reviewed each fix, and QA checked it.

Because the code had few tests, I added tests around the area before I touched it. I wrote small helpers that set up a store and a week in a few lines. I used parameterized tests, which run one test over many dates and time zones.

Later, on a REST API service, I wrote the Jenkins stages. On every merge, Jenkins built the code, ran unit tests, ran a code-quality check, deployed to QA and ran about 180 API tests. It took about 15 minutes. I kept it fast on purpose, because a slow check gets turned off. Slower tests ran every night."

**Result.** "Line coverage of the forecast and rule code went from about 42% to about 72%, measured with JaCoCo on the same packages. I added about 140 tests. Manual release work per sprint dropped by about half, from about 16 person-hours to about 8. We logged it for 3 sprints before and 3 after. Regression defects in the module dropped about 40% over two releases, but that is a team number."

**Lessons learned.** "A failing test is proof I found the real cause. Coverage shows which lines ran, not that the test checks the right thing. So I aim tests at the risky cases. And a quick check that runs every time beats a perfect check that nobody runs."

## 5. 30-second version

"My habit is a failing test first, then the fix, then a review. At Infor, I did that for six critical defects. Line coverage of that area went from about 42% to about 72%. I also wrote the pipeline stages that ran about 180 API tests on every merge in about 15 minutes."

## 6. Follow-ups

**"How do you do code review?"**
"I ask for a review on anything users can see, and anything that touches money or data. As a reviewer, I read the tests first. I look for the case that is missing. I keep comments about the code, and I say what I would change and why. [CONFIRM: your real review habits at Amazon. The prep files show only the second-reviewer rule from the SuperPe mistake, in [12](12-a-mistake-or-failure.md).]"

**"What do you do when you ship a change users can see?"**
"A second reviewer, test data with real shapes, and a staged release with the old path kept for rollback. That rule came from my own mistake. See [12](12-a-mistake-or-failure.md). I say that story if asked for a mistake, not here."

**"How do you test a distributed or async system?"**
"I break it on purpose and count. At Infor, three drills for the outbox: Kafka down, a consumer down, the relay killed. We counted rows on both sides. See [29](29-your-distributed-systems-experience.md)."

**"How do you check that an alarm or a gate works?"**
"I make sure it can fire. For a set of service alarms at Amazon, I found they watched metrics that were never published, so they could never go off. I moved them to real metrics and replayed 27 days of past data with zero false alarms. See [13](13-production-incident-rca.md)."

**"Do you retry flaky tests?"**
"I argued for one retry, only for setup errors, and every retry is logged. Retrying every failure makes runs green but hides real bugs. That was at Rheem, on a test framework."

**"Is coverage a good measure?"**
"It is a start. It tells me which lines ran. It does not tell me the test checks the right thing. So I aim tests at risky cases, like boundaries and rare days, and I would add mutation testing to see if tests catch real changes."

**"How do you test code you write for an interview?"**
"I say my test cases aloud before and after I code. I try an empty input, one item, a repeat and the largest case. The Rubrik doc asks to validate the solution with test cases and not to rush."

## 7. Backup story

**The quality gate before release (Amazon).** I built an automatic check that scores 15 golden questions for an AI assistant and blocks a release if answers get worse. The gate had a real pass rate of only about 40%, and I say that out loud. Full story in [05](05-most-difficult-task.md).

## 8. [CONFIRM] in this file

1. That the defect types and the coverage numbers are mine to say. The safe numbers are in the prep file. The three defect types are marked [CONFIRM] there.
2. That I wrote most of the 180 API tests (the safe layer says I wrote most, QA wrote the rest).
3. My real code-review habits at Amazon (follow-up 1).
4. The sample is small for the 50% claim (3 sprints before, 3 after). Say "about half".
5. Whether the review-checklist for time zones and holidays is mine. The prep file marks it [CONFIRM].
