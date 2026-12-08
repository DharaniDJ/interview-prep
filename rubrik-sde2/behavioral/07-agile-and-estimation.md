# 07. Agile process and how you estimate difficulty

Index: [00-index](00-index.md) · Related: [09-tight-deadline](09-tight-deadline.md), [14-ambiguous-requirements](14-ambiguous-requirements.md)

## 1. The question

- "Tell me about your Agile process."
- "How do you estimate the difficulty of a task?" (The pack lists story points and grooming as a reported topic.)
- "Tell me about an estimate that was wrong."

## 2. What the interviewer listens for

- Do you know the real mechanics: sprints, planning, review, retro?
- Do you break work into parts and state assumptions?
- Do you say "I was wrong once", and what you changed?
- Do you tell people early when an estimate moves?

## 3. Best story and source

**The wrong estimate: the quality gate launch (Amazon).** I planned to have the gate ready for the assistant's launch date. I missed it by about four weeks. Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/ragas-evaluation-gate.md` (Task and J2).

**The good estimate: the 19-day log pipeline plan (SuperPe).** Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/03-account-verification-log-pipeline.md` (section 13). The numbers there are practice values [CONFIRM].

## 4. STAR-style answer (about 2 minutes)

**Situation.** "My teams used sprints. We plan the sprint, build in small changes, review each other's code, and look back at the end. [CONFIRM: your team's sprint length and ceremonies. Story points: say so only if your team used them.] I am best at estimating when I break a task into pieces."

**Task.** "The estimate that taught me most was a launch date. The team wanted an automatic quality gate for our AI assistant before launch."

**Action.** "My first estimate was only for the code. I counted the two Lambdas and the pipeline step. I did not count three things. First, the judge was noisy, so I had to measure it and change it. Second, the ground-truth answers needed work from other teams. Third, the pipeline step needed a retry rule. The Data Lambda was ready the day before launch. We launched using the earlier notebook results. The scoring Lambda shipped a week later. The gate's first real run was about four weeks after launch.

I told the stakeholders the day I saw the gap, not the day it was due. I cut scope to the ingestion pipeline only."

**Result.** "I missed by about four weeks. No one was surprised, because I updated them early. And I changed how I estimate."

**Lessons learned.** "Now I estimate in three lines. Build time. Test and measure time, for anything with noise or other teams. And a risk buffer, with the risk named. For the log pipeline at SuperPe, I planned by day ranges: first requirements and a prototype, then the build, then security and a load test, then the full rollout. I added a dual-run check before cutover. [CONFIRM: practice values: days 1 to 4, 5 to 10, 11 to 14, 15 to 19, finished on day 19.] The PDF says only that it took under three weeks."

## 5. 30-second version

"We work in sprints with planning, reviews and a retro. For estimates, I split the task into build, test, and risk. I once missed a launch by four weeks because I only counted code, not noise and other teams. Now I name the risks, update people early, and plan in day ranges, like the log pipeline I finished in under three weeks."

## 6. Follow-ups

**"How do you estimate difficulty? Story points?"**
"[CONFIRM if your team used points.] My method: I list the parts. For each, I ask three questions. Have I done this before? Does it depend on someone else? Can I measure when it is done? The more 'no' answers, the bigger the estimate. I compare with a past task of the same shape."

**"What is grooming for you?"**
"A short review of the next tasks. We check each one has a clear 'done', a rough size, and a named risk. A task with no clear 'done' goes back for questions. See file 14."

**"What do you do when a task grows?"**
"I tell my manager the same day, with what changed and two options: cut scope, or move the date. For Rheem, a two-week ask was too small for the full design. I offered a two-week first version and a second phase. See [11-disagree-with-your-manager](11-disagree-with-your-manager.md)."

**"What is your definition of done?"**
"Code, tests, docs and a way to watch it. I once skipped docs and tests under a deadline on an internal service, and my teammates lost time. After that I wrote an API reference and pushed for docs and tests in the same sprint. [CONFIRM: this story is from your behavioral notes PDF, not the prep files.]"

**"How do you handle changing requirements mid-sprint?"**
"I ask what the new need replaces. If it can wait a sprint, it waits. If not, we drop something of equal size, and say so in the sprint notes."

## 7. Backup story

Bank statement work at SuperPe: I asked for two sprints and owned four defect groups. That was a time-boxed ask: [15-ownership-beyond-your-role](15-ownership-beyond-your-role.md).

## 8. [CONFIRM] in this file

1. Your team's sprint length, ceremonies and whether you use story points.
2. The log pipeline day plan is a practice plan from the prep pack.
3. The docs-and-tests story is from the behavioral notes PDF only.
4. The "four weeks" miss: the prep doc says launch was about September 30. The Data Lambda was ready September 29. The scoring Lambda shipped October 7. The first gate run was October 27. Quote "about four weeks".
