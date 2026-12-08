# 25. Strengths and weaknesses

Index: [00-index](00-index.md) · Related: [12-a-mistake-or-failure](12-a-mistake-or-failure.md), [16-critical-feedback](16-critical-feedback.md)

## 1. The question

- "What are your strengths?"
- "What is your biggest weakness?"
- "What would your last manager say you should improve?"

## 2. What the interviewer listens for

- Strengths that match the job, with proof.
- A real weakness, not a fake one ("I work too hard").
- A weakness you are actively working on, with a habit that shows it.
- Self-awareness. No excuses.

## 3. Best story and source

Strengths each point to a story already in this folder. Weaknesses come from real events in the prep files.

| Strength | Proof | File |
|---|---|---|
| Measure first, then build | Timed the manual Jama work before building the sync service. Profiled the dashboard before fixing it. | [26-proudest-work](26-proudest-work.md), [21-performance-or-scale-win](21-performance-or-scale-win.md) |
| Design for failure and prove it | Outage drills with row counts. Replay of ten incidents before a log cutover. | [04-walk-me-through-your-project](04-walk-me-through-your-project.md), [09-tight-deadline](09-tight-deadline.md) |
| Clear writing and handoff | Runbooks, handoff docs, safe-numbers notes, honest "I" and "we". | [17-helping-or-mentoring-others](17-helping-or-mentoring-others.md) |

| Weakness (true) | Proof | Habit now |
|---|---|---|
| I under-count the work in an estimate | Missed the AI quality gate launch by about four weeks. I counted code, not noise or other teams. | Estimate build, test and risk separately. Name the risk. |
| I can move too fast on "low risk" changes | Shipped a PDF change to everyone without a second reviewer. | Second reviewer and staged release for anything users see. |
| I add alarms and checks late | The quality gate was red for 100 days and no one was paged. | Alarm and owner on day one. |

## 4. STAR-style answer (about 2 minutes)

**Situation.** "I will give you two strengths and one weakness, each with proof."

**Task.** "The question is whether my strengths fit this role and whether I know my gaps."

**Action. Strength one: I measure first.** "Before I built a Jenkins-to-Jama sync service, I timed the manual Jama work with QA. That gave me a baseline. After, we timed three weeks before and three weeks after. The result was about 85% less manual reporting time.

**Strength two: I design for failure and prove it.** At Infor, I cut Kafka off for 15 minutes in staging and counted every event. Zero of about 45,000 were lost.

**Weakness: I under-count the work in an estimate.** On an AI quality gate, I counted only the code. I did not count a noisy judge, ground-truth work with other teams, or a retry rule. I missed the launch by about four weeks. I told people early, and I cut scope. Now I estimate three lines: build, test and measure, and a named risk buffer. I also ask 'who else do I depend on?' before I give a date."

**Result.** "My next estimate, the log pipeline at SuperPe, was planned in day ranges with a dual-run check, and it finished in under three weeks."

**Lessons learned.** "A strength without a check turns into a blind spot. My speed helps me ship, and it also made me skip a review once. So I add one habit for each weakness, and I keep it."

## 5. 30-second version

"My strengths are measuring before I build, and designing for failure and proving it with counts. My weakness is under-counting work in estimates. I missed a launch by four weeks once. Now I estimate build, test and risk separately, and name who I depend on."

## 6. Follow-ups

**"Is that really your biggest weakness?"**
"It is the one that has cost me most. Another: I added alarms late on a quality gate. That is the same root: I plan the build, not the operation after."

**"What would your manager say?"**
"[CONFIRM: use real feedback.] A true safe version: 'Dharini ships careful work and writes things down. She should say sooner when a date is at risk.'"

**"How do you know you are improving?"**
"The log pipeline plan matched the result. And I now ask for a second reviewer on user-visible changes."

**"What is a strength others may not see?"**
"Honesty about numbers. I say the real pass rate of my own gate, about 40%."

**"A weakness you have not fixed yet?"**
"Depth below the cloud layer: concurrency and storage internals. I am practicing it now for this role."

## 7. Backup

If you want a different weakness, use the "I defended the static fallback twice before I listened" story: [16-critical-feedback](16-critical-feedback.md).

## 8. [CONFIRM] in this file

1. Real feedback from a manager.
2. The 85% is the safe Rheem number. "Under three weeks" comes from the PDF. The 19-day figure is a SuperPe practice value, so I did not use it.
