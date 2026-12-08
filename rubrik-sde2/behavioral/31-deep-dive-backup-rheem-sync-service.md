# 31. Backup deep dive: the Jenkins-to-Jama sync service (Rheem)

Index: [00-index](00-index.md) · Related: [04-walk-me-through-your-project](04-walk-me-through-your-project.md) (main deep dive), [26-proudest-work](26-proudest-work.md), [15-ownership-beyond-your-role](15-ownership-beyond-your-role.md)

This file is a deep dive, not a single STAR answer. Use it if the interviewer picks a second project, or if the main deep dive in file 04 runs short. The full prep doc is linked below. I do not copy it here.

## 1. The question

- "Tell me about another project you owned. Go deep."
- "Pick the system you are most proud of and walk me through it."
- The research pack reports 40+ minutes of cross-questions on one project, and says shallow depth is a reason for rejection.

## 2. What the interviewer listens for

- A clear line between what I built and what others did.
- Failure thinking: retries, duplicates, a downstream system that is down.
- Trade-offs with a reason, not a list of tools.
- Honest numbers, with how they were measured.
- Known gaps, said without being asked.

## 3. Source files

- Safe layer (say this): `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/01-jenkins-jama-sync-service.md`, section "SAFE MODE", lines 13 to 98.
- Numbers I may say: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/00-overview.md`, section 0.3.
- Model layer (design detail, not confirmed): the same file from section 3 on. Every answer below that comes from it is marked **[CONFIRM: model]**. Say it as "the design was", and only after I confirm it.
- Related: [04 main deep dive](04-walk-me-through-your-project.md), [26 proudest work](26-proudest-work.md).

## 4. The opening (about 2 minutes, spoken)

"At Rheem, our tests ran in Jenkins. But the official test record was a tool called Jama Connect. Nothing connected the two. So QA typed the results into Jama by hand. It took most of a day each week, and Jama was often a day behind.

I built a small Spring Boot service to connect them. When a build ends, Jenkins sends my service a short message. The service answers right away. Then it reads the test report from Jenkins. It finds the Jama ID in each test name, and it updates the matching test runs in Jama. It retries on errors, ignores repeats, and never breaks a build.

It covered about 45 test jobs from three teams: firmware, cloud and app. QA's manual reporting time dropped by about 85%, from about 6 hours a week to under 1. We timed it for 3 weeks before and 3 weeks after, with the QA lead. Results reached Jama in about 3 minutes, not the next day.

The design, the code, the tests and the rollout were mine. My mentor reviewed my design and my code."

## 5. Numbers I may say

| Claim | Say it like this | Source |
|---|---|---|
| 85% | "About 85% less time typing results into Jama. About 6 hours a week, down to under 1." | Rheem overview 0.3 |
| How measured | "We timed it for 3 weeks before and 3 weeks after, with the QA lead." | Rheem overview 0.3 |
| About 3 minutes | "Results reached Jama in about 3 minutes, not the next day." | Rheem overview 0.3 |
| 45 jobs, 3 teams | "About 45 test jobs. About 30 were older freestyle jobs, mostly firmware. About 15 were pipelines." | Rheem overview 0.3 |

For any other number, I say: "I don't want to give you a number I can't back up. Here is how we measured it, and what changed." I do not give an API-call count, an exact minute count or a rate limit.

## 6. Questions with spoken answers

Each answer is 2 to 5 sentences. A tag **[CONFIRM: model]** means the answer comes from the prep doc's design layer.

**Q1. Draw the flow for me.**
"A build ends in Jenkins. A shared step sends my service a small message with the job name and the build number. The service checks it, saves it, and replies right away. A background worker then reads the test report from Jenkins, finds the Jama ID in each test name, creates a test cycle in Jama, and updates each test run. Failed tests get a comment with the error and a link to the build."

**Q2. Why event-driven and not polling?**
"Polling adds a wait. Results sit until the next check. It also makes many calls that find nothing. An event starts the work the moment a build ends. A nightly check covers anything an event missed."

**Q3. Why does the service answer right away and work later?**
"So a build never waits for Jama. If Jama is slow or down, the build still finishes. The work is saved first, and the worker does it after."

**Q4. What if the same message arrives twice?**
"Each build has a unique key. A repeat message does nothing."

**Q5. What if Jama is busy or down?**
"The service waits and tries again. Results are saved first, so nothing is lost while Jama is down. A nightly check catches any build the service missed."
**[CONFIRM: model]** The design adds longer gaps between retries and an alert if an event keeps failing for a day. Say this only after I confirm it.

**Q6. What if my service is down when a build ends?**
"The build still passes, because a problem in my service must never break a build. Later, the nightly check finds builds that have tests but no result in Jama, and syncs them."

**Q7. How do you know which Jama test a result belongs to?**
"Every automated test needs its Jama ID in its test name. The service reads the ID and finds the Jama item. A test without an ID goes to an 'unmapped' list, so no result is lost quietly."

**Q8. What was hard about the Jama API?**
"One rule shaped the design. You cannot create a test run directly. You create a test cycle in a test plan, and Jama creates the runs. Then you update each run. That is why the service makes one cycle per build and then updates runs."

**Q9. What if the service writes wrong results to Jama?**
"Each build has its own Jama cycle, so a bad sync stays in one cycle. First, I would stop the worker and mark that cycle invalid. Then I would re-run the sync from the saved Jenkins report. And I would add a test for the bug."

**Q10. How did you keep it secure?**
"It ran only on the internal network. It used a service account that could only write test results. Secrets stayed in the credential store, never in code or logs."
**[CONFIRM: model]** The design signs each message and rejects old ones. Say it only after I confirm it.

**Q11. How did you measure the 85%?**
"With a simple time check. We timed the Jama work with the QA lead for a few weeks before and a few weeks after. It is 85% of the time typing automated results, not 85% of all QA work. What was left was linking bugs to failed tests, which needs a person."

**Q12. Where did the 3 minutes go?**
"Most of it is Jenkins saving the test report, then my service writing to Jama. No time is spent waiting for a person or a timer."

**Q13. Is there any concurrency in the worker?**
"The safe answer: a background worker takes saved events one at a time and does the work. I do not want to claim more than that yet."
**[CONFIRM: model]** The design has four workers that claim rows from a database table, each with a lease, so two workers do not take the same event. It also shares one limit on calls to Jama. This is the part that links to [22](22-your-multithreading-experience.md). Confirm it before I say it.

**Q14. How did you test it?**
"I tested the key parsing, the status mapping and the retry rules with unit tests. I used a fake server for Jama and Jenkins to test slow answers, errors and a missing report. I also did a real end-to-end run in a test project before each release. [CONFIRM: model: the tool names, WireMock and Testcontainers.]"

**Q15. What is mine and what is the team's?**
"The design, the code, the tests and the rollout were mine. My mentor reviewed my design and my code. The QA lead owned the Jama record, so we set it up with them. Admins gave me access."

**Q16. What would you do differently?**
"Report the slow cases, not just the typical time. And check existing tools for longer before building. I don't remember a ready-made option that fit. The deciding factor was our custom mapping across three teams."

**Q17. What are the known gaps?**
"The service is one instance, so it has no failover. The mapping is a config file, so a change needs a pull request. Logs live in Jenkins and Jama only links to them. I would fix those first." **[CONFIRM: model: these are the prep doc's 'known gaps'.]**

**Q18. What did you learn?**
"Measure before you build. A helper tool must never break the main pipeline. Integrations fail, so design for it."

## 7. Not to say (until confirmed)

From the prep doc's "never say" list: exact API-call counts, exact minute counts, a first polling version, a "60% faster" claim, a missed-build bug story, a library change that broke every job, people's names, host names and port numbers.

## 8. Backup if this project runs dry

Switch to the Kafka outbox in [04](04-walk-me-through-your-project.md), or the test framework and pipeline work in [17](17-helping-or-mentoring-others.md) and [20](20-working-across-teams.md).

## 9. [CONFIRM] in this file

1. Model design: retry gap and the one-day alert (Q5).
2. Model design: signed messages and old-message check (Q10).
3. Model design: four workers, row claims with a lease, one shared call limit (Q13). Link to file 22.
4. Test tools and how I used them (Q14).
5. Known gaps list (Q17).
6. Whether the three-teams split (about 30 freestyle, about 15 pipelines) is how I say it. It is in the safe layer.
7. The language and the hosting of the service. The prep doc says Spring Boot on an internal machine, and marks the host [CONFIRM].
