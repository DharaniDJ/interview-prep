# 20. Working across teams

Index: [00-index](00-index.md) · Related: [17-helping-or-mentoring-others](17-helping-or-mentoring-others.md), [10-conflict-with-a-teammate](10-conflict-with-a-teammate.md)

## 1. The question

- "Tell me about a time you worked with people outside your team."
- "How do you get others to do something when you are not their manager?"
- "Tell me about a dependency on another team."

## 2. What the interviewer listens for

- You respect the other team's time and limits.
- You make a small, clear ask, and show what they get back.
- You make the change safe to adopt: one team at a time, a way back.
- You say who owned what.

## 3. Best story and source

**One standard test pipeline for three teams (Rheem).**
Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/03-regression-pipelines.md` (Safe STAR and safe answers) and `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/00-overview.md` section 0.6. Numbers are the Rheem safe numbers. The weakest one is the 4-to-1.5-day figure, which is early data.

## 4. STAR-style answer (about 2 minutes)

**Situation.** "At Rheem, regression was the slowest part of each release. People booked shared lab hardware by hand, loaded firmware and started each run themselves. Three teams, firmware, cloud and app, each had Jenkins jobs built differently. Reports, timeouts and names did not match. So results were hard to compare and hard to send to our test record in Jama."

**Task.** "I had to make every team run tests the same way in Jenkins. I did not manage any of these teams. Each team owned its own jobs. The QA lead chose which tests to automate first."

**Action.** "I built one standard pipeline in a Jenkins shared library. A team's Jenkinsfile became a few lines: the product, the suite, and the hardware it needs. Every job got the same stages, reports, timeouts and retry rule.

I kept each ask small: a test ID, or a few lines in a Jenkinsfile. I showed each team what they would get back: no manual booking, and results that reach the test record by themselves.

I moved one team at a time. Before a team switched, we compared old and new results on the same build. We switched only when they matched. Each team approved its own switch. Jobs used a fixed version of the library, so a change to the library could not break everyone at once."

**Result.** "About 45 different jobs became about 12 on one library. Automated regression grew from about 210 cases to about 420, and QA wrote most of the new ones. Nobody booked hardware by hand anymore. On early data from the first releases, the firmware regression phase went from about 4 days to about 1.5."

**Lessons learned.** "Standardize the boring parts, so teams differ only where they must. Shared hardware needs a queue, not manual booking. Move one team at a time and compare before you switch. And a small ask with a clear payoff gets a yes."

## 5. 30-second version

"At Rheem, three teams had different Jenkins jobs. I built one shared pipeline library and moved the teams one at a time, comparing old and new results first. About 45 jobs became about 12, and automated cases grew from about 210 to about 420."

## 6. Follow-ups

**"How did you get adoption without authority?"**
"I kept each ask small and showed what each team would get back. I let each team approve its own switch. I did not push anyone."

**"Did you move every job yourself?"**
"No. I built the pipeline and helped each team move. Each team approved its own switch."

**"What if a team said no?"**
"I would ask what they need that the library does not give, and add it if it is general. If it is not, they can keep a small custom step in their Jenkinsfile."

**"How did you share the lab hardware?"**
"Jenkins kept a queue for the shared devices. A job waits until its devices are free. When it ends, even if it failed, they are released."

**"What did you not control?"**
"Whether the cloud deploy waited for our results. The cloud team used our results before releasing. Blocking a release was their call."

## 7. Backup story

**Teams adding content to a shared knowledge base (Amazon).** The AI quality gate checks changes that other teams make. When the gate stayed red because many teams had added content, I worked with the owners on updated ground-truth answers and the evaluation path. See [05-most-difficult-task](05-most-difficult-task.md). Also: Infor ERP APIs, where a tech lead and an integration architect agreed the contract, DevOps owned Jenkins servers and I owned the code and pipeline stages (`/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/03-erp-rest-apis-jenkins.md`).

## 8. [CONFIRM] in this file

1. The 4-to-1.5-day figure is early data. Say so.
2. The count of devices. Do not give one. "I don't remember the exact device count."
3. Which exact teams: firmware, cloud and app.
