# Chat extract: infor (chat-32-1793902351)

### USER · 2026-11-05T18:18
I will be give you a resume bullet point and i want you to give me whole explanation of the point. use the context like company or team name and come up with names for those services or use online to get the names of any tools/microservices...etc. i want you to give me in simple intermediate english and as a speech like how would would talk or explain it in an interview or to a person. use STAR and followed by lesson learned.

your response should include all possibles questions starting from technical to team/requirments or about type of data, deadline...etc etc based on the response you generated

i want another agent to review and ask questions and do this recursively and give me a final answers. you can add additional information in a new section and can include any technical notes or architectural decisions or tradeoffs that were accounted for and finalized

here are the bullet points"
Infor(India) Pvt. Ltd Hyderabad, India
Associate Software Engineer Jun 2021 - May 2022
• Architected resilient Spring Boot microservices with Eureka service registry, Spring Cloud Config, and API gateway routing; implemented Kafka-based
transactional outbox pattern guaranteeing reliable event delivery across 5 distributed services during outages.
• LFSO Module: Diagnosed and resolved 6 critical scheduling/forecasting defects in the WFM LFSO module for a Fortune 500 client, expanding JUnit test
coverage by 30% and reducing regression failures by 40%.
• Developed RESTful APIs for ERP system integration with Spring Boot, deployed via Jenkins CI/CD — reducing manual release effort by 50% per
sprint with automated regression on every merge.
• Optimized frontend performance by implementing web workers for concurrent API calls, eliminating UI blocking on data-heavy dashboard views.
"

Use the below references and read the developer documents and company context to understand the information. 

DO YOU HAVE THE ABILITY TO GOOGLE THE NAMES AND FETCH THE CONTEXT ON THE COMPANY TO UNDERSTAND. I WANT YOU TO ANSWER/JUSTIFY WITH EXPLAINING EACH POINT. MAKE A MD FILE FOR EACH ONE TO EXPLAIN IN SIMPLE ENGLISH AS SPEECH. USE THE BEST POSSIBLE METRICS/NUMBERS TO JUSTIFY AND QUANTIFY THE WORK. YOU HAVE THE FREEDOM TO UPDATE THE BULLET POINTS AND MAKE THE STORY AND EXPLANATION AROUND THAT NEW ONE.

CONTEXT"""
Infor is a multinational enterprise software company that provides cloud-based and on-premises software tailored to specific industries.

https://www.infor.com/solutions/human-capital-management/workforce-management

Infor Workforce Management (WFM) is an AI-powered enterprise software solution designed to streamline labor planning, scheduling, time tracking, and compliance on a single cloud platform.

Core Features

• Demand-Driven Scheduling: Automatically creates and edits shifts based on real-time business volume, skill sets, employee availability, and preferences.
• Time & Attendance Tracking: Captures real-time labor data from anywhere, validates punches, and integrates directly with payroll to minimize errors.
• Labor Forecasting & Planning: Uses mathematical forecasting algorithms and machine learning to project future business volumes, budgets, and staffing needs.
• Compliance Management: Helps organizations track and adhere to labor laws, union rules, and local paid leave mandates.
• Employee Self-Service: Provides mobile and desktop access via tools like Infor Go so staff can view schedules, request time off, and check leave balances.
"""

### ASSISTANT · 2026-11-05T18:23
Yes, I can search the web and read pages. I'll start with research.

### ASSISTANT · 2026-11-05T18:25
Good. I have the earlier Rheem format to copy. Next, research Infor and its WFM tech.

### ASSISTANT · 2026-11-05T18:31
Research is enough to set the shared facts. Now I'll write the shared overview (one source of truth for names, timeline and numbers).

### ASSISTANT · 2026-11-05T18:47
Overview written. Now I'll stage a shared writer brief, then start four writer agents in parallel (one per bullet).

### ASSISTANT · 2026-11-05T18:49
The task text is too long. I'll move each bullet's story model into its own brief file and keep the task short.

### ASSISTANT · 2026-11-05T18:51
Yes. I can search the web and read pages, and I used that to research Infor and the tools.

**Done so far**
- I researched Infor: Workbrain roots, what LFSO is, ION and its API gateway, Infor Concierge, the Infor Design System, the Hyderabad office, and the Fair Workweek laws.
- I wrote the shared overview: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/00-overview.md`. It holds the new bullets, the safe things to say, the timeline, team roles and one set of numbers for all four files.

**Bullet changes**

| # | Change | Why |
|---|---|---|
| 1 | "Architected" → "Engineered"; "guaranteeing" → "0 of ~45K events lost in a drill" | An associate rarely architects. A drill result can be defended. |
| 2 | "coverage by 30%" → "42% → 72%" | A before and after number is clear. |
| 3 | Adds "180 API tests on every merge" | More concrete. |
| 4 | Workers do parsing and math, not API calls | API calls never block the page. An interviewer will catch it. |

**Still running**
- One writer agent per bullet makes the files `01`–`04`. One has started. Three are waiting for memory to free up.
- Next, reviewer agents will check facts, ask hard interview questions, and send fixes back to the writers. This repeats until a final reviewer marks the files ready.

I'll report when the files are reviewed and final.

### ASSISTANT · 2026-11-05T19:07
Writer 01 finished: 82 KB, 109 questions. It flagged three overview gaps that only affect bullet 1, so I'll fix them now.

### ASSISTANT · 2026-11-05T19:08
The bullet 1 file is written: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/01-spring-cloud-kafka-outbox.md`.

It is 82 KB, with 109 interview questions and their answers. The safe-mode part at the top reads well.

The writer found three gaps in the overview, and I fixed them:
- The drill counts are billboard events only.
- The 8-minute catch-up assumes the push and email provider was a stub in staging. This is marked [CONFIRM].
- The "two services" you did gateway routes and config for are now named: the billboard and notification services.

I also added the "about a second" delay to the overview's list of numbers that are safe to say.

The writers for bullets 2, 3 and 4 are still running. Review rounds start once all four files are in.

### ASSISTANT · 2026-11-05T19:17
Writer 02 finished: 77 KB, 109 questions. It flagged two overview source issues. I'll check them now.

### ASSISTANT · 2026-11-05T19:17
The bullet 2 file is written: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/02-lfso-defects.md`. It is 77 KB, with 109 interview questions and their answers.

It covers six defects: daylight saving, moving holidays, rounding, overnight shifts, rest between shifts, and split availability.

I made two fixes to the overview:
- **LFSO name:** Infor's docs say "Labor Forecasting and Schedule Optimization". One Infor brief says "labor staffing" instead. Use the docs name.
- **Chicago notice rule:** 10 days' notice from July 2020, 14 days from July 2022. I checked this against two law-firm sources.

The writers for bullets 3 and 4 are still running.

### ASSISTANT · 2026-11-05T19:26
Writer 03 finished: 81 KB, 107 questions. It flagged two overview gaps. I'll fix them in the overview and send the file change to the review round.

### ASSISTANT · 2026-11-05T19:26
The bullet 3 file is written: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/03-erp-rest-apis-jenkins.md`. It is 81 KB and has 107 interview questions with answers.

I made two fixes in the overview:
- **API size:** "5 resources, 12 endpoints" is now on the list of numbers that are safe to say.
- **Release-hours split:** both sides now have the same 1-hour handoff to DevOps, so the totals still match. The manual Postman testing went from 8 hours to 7. File 03 still has the old split, so the review round will fix it.

The bullet 4 writer is still running, and its file is part done. The review rounds start when it finishes.

### ASSISTANT · 2026-11-05T19:30
All four files are in. One last overview fix, then round 1 of the review starts.

### ASSISTANT · 2026-11-05T19:31
All four bullet files are written:

| File | Size | Questions |
|---|---|---|
| `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/01-spring-cloud-kafka-outbox.md` | 82 KB | 109 |
| `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/02-lfso-defects.md` | 77 KB | 109 |
| `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/03-erp-rest-apis-jenkins.md` | 81 KB | 107 |
| `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/04-web-workers-dashboard.md` | 70 KB | 100 |

Review round 1 has started. Four reviewers are running, one per file. Each acts as a tough interviewer and checks the facts against the tools' official docs.

A fifth reviewer is waiting for free memory. It will check that the numbers and the story match across all files, and that the speeches use simple English.

Next, the writers will fix what the reviewers find and add answers to the reviewers' new questions. A second round will then check those fixes.

### ASSISTANT · 2026-11-05T19:39
Four of the five round-1 reviews are in. The reviewers found real gaps, and a few of them touch the shared overview, so I'll fix those now.

### ASSISTANT · 2026-11-05T19:40
Four of the five round-1 reviews are back. Each file has 9 to 13 serious issues and about 23 to 24 new hard interview questions.

| File | Biggest problems found |
|---|---|
| 01 Outbox | Retry logic can send events for one shift change out of order. The "skip locked" guard is described backwards. The duplicate-message window is wider than claimed. |
| 02 LFSO | The daylight-saving bug would break every day, not just DST days. Nothing explains why old bugs only showed up now. The deadline dates conflict. |
| 03 ERP APIs | The Jenkinsfile loses build output between stages. One bad row fails the whole batch. Too much of the team's design is claimed as yours. |
| 04 Web Workers | The row counts don't add up. DevTools slows only the main thread, not the workers. "Page Unresponsive" can't happen with these numbers. |

I fixed what these meant for the shared overview:
- **DST bugs:** the client moved to a newer WFM release in mid-2021. That explains why the bugs appeared at once.
- **Freeze deadline:** the holiday fix had to ship before the client's holiday change freeze. The API pilot moved to January 2022, after the freeze.
- **API tests:** you wrote most of the 180, and QA wrote the rest. The tech lead and an integration architect designed the async jobs.
- **Load time:** the 6.5 s → 2.8 s number is now measured on a real office laptop, not with DevTools throttling.

The fifth reviewer is still running. It checks numbers and simple English across all files. When it finishes, the writers will fix their files and answer the new questions.

### ASSISTANT · 2026-11-05T19:43
All five round-1 reviews are in. First I'll fix the shared overview items, then send each writer its fix list.

### ASSISTANT · 2026-11-05T19:45
The writer conversations can't be resumed: their working folders are gone. I'll start fresh fixer agents with the same inputs.

### ASSISTANT · 2026-11-05T19:46
Round 1 review is done. The fix step has started.

**Cross-file review (numbers and English).** It found 7 serious and 16 minor issues. Plain English scored well: no filler words and no long dash chains. Some long list sentences got shorter rewrites.

**Overview fixes I made from it:**
- **"0 lost":** it is now counted per consumer, by the event types each one reads. Payroll sync reads none of the billboard events.
- **Bullet 1:** it now says "a 5-service event flow". Only 3 of the 5 services publish events.
- **Payroll link:** payroll sync adds a premium-pay line to the timecard. Payroll then gets it through the bullet 3 timecard export.
- **Bullet 3 timeline:** about 3 sprints of hand releases first, then 3 sprints with the pipeline. These are the "before" and "after" windows.
- **Safe answers:** I added safe lines for "why not change the API" and "why did regression bugs drop". The answers no longer use incident stories or the severity counts.

The original writers couldn't be resumed, so I started fresh fixer agents. Fixers 01 and 02 are running, and 03 and 04 are waiting for memory. Each fixer applies its reviews and answers every new reviewer question in a new group P. Round 2 follows.

### ASSISTANT · 2026-11-05T19:57
All four round-1 fixes are in. Quick checks before round 2:

### ASSISTANT · 2026-11-05T19:57
The round-1 fixes are confirmed. The old phrases remain only in the "do not claim" lists and the review logs. Starting round 2 with fresh reviewers.

### ASSISTANT · 2026-11-05T19:58
Round 1 fixes are done and checked. Each file now answers every new question from its reviewer.

| File | Size | Main round 1 changes |
|---|---|---|
| 01 Outbox | 111 KB | The relay keeps events in order. No open database transaction while it waits for Kafka. Each consumer is counted by the event types it reads. |
| 02 LFSO | 102 KB | The DST bug cause now breaks only on change days. New sections: "why these bugs appeared in 2021", a deadline table, other-client impact. |
| 03 ERP APIs | 112 KB | The Jenkinsfile now carries the build output between stages. The import job saves all rows or none. The export is created with POST. |
| 04 Web Workers | 94 KB | Row math fixed (about 54K rows per call). Cancel now frees the worker. The "Page Unresponsive" claim is removed. |

Round 2 has started with fresh reviewers. Each one checks that the round 1 fixes really landed. They also look for new mistakes in the changed code and math, and ask new hard questions. A fifth reviewer checks the safe-mode lines and the links between the bullets.

Only one reviewer is running now. The other four are waiting for free memory.

### ASSISTANT · 2026-11-05T20:06
Round 2 for file 01 (outbox) is back. Its verdict is not ready yet, but each remaining issue is a short fix.

- **Round 1 fixes:** 13 of 14 held. The last one is only partly fixed.
- **4 new serious issues:**
  - The database lock can leak through the connection pool. The relay would then stop silently.
  - Schedule sync can retry forever on a bad response, which blocks the queue.
  - A push timeout ends up in the dead-letter topic, which goes against the file's own rule.
  - The Eureka timing math is wrong: it adds up to about 5.6 minutes, not 3–4.
- **Also:** 14 minor issues and 12 new interview questions.

The other four round 2 reviewers are still running. When they finish, fixers will handle all files together.

### ASSISTANT · 2026-11-05T20:11
Round 2 for file 02 (LFSO defects) is back. Verdict: not ready yet. The 3 remaining serious issues are all small fixes to the text or code.

- **Round 1 fixes:** all 13 held. All 2021 dates and days of the week in the deadline table are correct.
- **New serious issues:**
  1. The rest-rule query stops at the start of the week, so it misses the Saturday 6 p.m.–2 a.m. shift.
  2. If a 24-hour store's business day starts at 4 a.m., the DST day falls a week earlier. That week's schedule was posted before the fix shipped, so the deadline story falls apart.
  3. The safe-mode part still states model details as fact.
- **Also:** 10 minor issues and 10 new interview questions.

Three reviewers are still running: files 03 and 04, and the safe-mode and cross-link check.

### ASSISTANT · 2026-11-05T20:17
The round 2 review of file 03 (ERP APIs) is back. It is not ready yet. All 18 round 1 fixes held, and the safe mode part scored 5 out of 5.

It found 4 new serious issues. Each one is small and the fix stays in one place:
1. **Maven layout.** The Jenkinsfile copies a jar the build never makes. The 180 API tests would also run before anything is deployed.
2. **Commit check.** The deploy check reads the commit from the wrong plugin, and the commit ID lengths don't match.
3. **Job rule.** The file says only one job runs per tenant and type, but nothing enforces it.
4. **Payroll corrections.** A fix that moves hours to another pay code, or removes a day, leaves the old line in payroll.

Two reviews are still running: file 04 and the check of the safe mode parts and the links between files.

### ASSISTANT · 2026-11-05T20:21
The round 2 review of file 04 (Web Workers) is back. It is not ready yet. Two serious issues remain, and both are wording fixes.

1. **Row count.** The overview said "~215K rows", but file 04 says 215K slots and 430K rows. I fixed the overview's N20 line. It now says two endpoints, 8 calls of about 54K rows, and about 430K rows in total.
2. **Fetch and auth answers.** The safe speech states as fact that the worker made its own API calls. Elsewhere the file marks that as unconfirmed. The fixer will make the speech, M4 and the auth answer match.

The reviewer also found 12 minor issues and asked 11 new questions. It confirmed that the core math and the Angular 12 claims are correct.

One reviewer is still running. It checks the safe mode parts and the links between files. Then the round 2 fixes start for all four files.

### ASSISTANT · 2026-11-05T20:24
The cross-file review found 4 serious and 35 minor issues. Most are small edits to the overview itself, so I'll make those now. First I'll reread the current overview.

### ASSISTANT · 2026-11-05T20:24
Now the overview edits from the cross-file review.

### ASSISTANT · 2026-11-05T20:26
The overview is updated. Now the round-2 fix brief, then four fresh fixers.

### ASSISTANT · 2026-11-05T20:27
All five round 2 reviews are done. The cross-file review found 4 serious and 35 minor issues. Most of them were in the overview, so I fixed those myself:

- **Ownership:** each bullet now lists all of your parts. Bullet 3 adds the job service and import worker, built to the tech lead's design. Bullet 4 adds that a senior engineer reviewed your work.
- **Numbers you can say:** I added "96 blocks a day" (92 or 100 on time-change days) and what a "long task" means. The three defect examples are now marked [CONFIRM].
- **New safe answers:** why we did not use change data capture, which defects you fixed, how you used the client's data, how you protected other clients, which code-quality tool ran, and who made the API calls in the worker.
- **Timeline:** bullet 3 now starts in late August. The overview also says that in 2021 sales data reached the forecast through nightly files. The APIs only took over in January 2022.
- **Data counts:** the overview now says about 215K slots, about 430K JSON rows, and 8 calls of about 54K rows each.

Four fixers are now running, one per file. Each fixes its round 2 issues and adds group R, which answers every new reviewer question and the questions that link two bullets. Then one final check marks each file ready or not ready.

### ASSISTANT · 2026-11-05T20:34
Files 02 and 04 have their round 2 fixes.

| File | Now | What changed |
|---|---|---|
| 02 LFSO | 113 KB | The rest-rule query now catches the Saturday 6 p.m.–2 a.m. shift. The safe mode part no longer states model details as fact. It has 14 new answers in group R. |
| 04 Web Workers | 107 KB | It now counts slots and rows separately, and the average row works out to 42 bytes. The fetch and login answers agree with each other. Cancel and DST edge cases are fixed. It has 14 new answers in group R. |

Fixers for 01 and 03 are still running. After that, a final check marks each file ready or not ready.

### ASSISTANT · 2026-11-05T20:37
All round-2 fixes are in. Starting the final round: one verifier per file. Each may make small direct fixes and must give a READY or NOT READY verdict.

### ASSISTANT · 2026-11-05T20:38
Round 2 fixes are done for all four files. Each file now has a group R that answers the round 2 questions.

| File | Size | Key round 2 fixes |
|---|---|---|
| 01 Outbox | 123 KB | The relay now uses one lock (ShedLock). Errors are sorted into "service down" and "real error", and only real errors go to the dead-letter topic. A push that times out is marked UNKNOWN and is not retried. The Eureka timing math is fixed. |
| 02 LFSO | 113 KB | The rest-rule query now catches the overnight shift. Safe mode no longer states model details as facts. |
| 03 ERP APIs | 122 KB | The Maven build is split into two modules, so the jar is built before the API tests run. The commit check uses the right plugin. Only one job can run per client and data type. A timecard correction can now move hours to another pay code or remove a day. |
| 04 Web Workers | 107 KB | Slots and rows are counted the same way everywhere. Login and fetch answers agree. Cancel and DST gaps are fixed. |

Round 3 is the final check. One verifier per file can make small fixes directly, then marks the file ready or not ready. One verifier is running, and three are waiting for free memory.

### ASSISTANT · 2026-11-05T20:44
File 01 (the Kafka outbox) passed the final check and is **ready**.

The verifier made 7 small fixes directly. The most important ones:
- **Safe mode wording:** one safe-mode question heading still said "guaranteeing". It is reworded.
- **Dead-letter rule:** one line said bad data reaches the dead-letter topic "after a few tries". Bad data now goes there straight away.
- **Push retry:** the retry code could send a second push after a crash. That gap is closed.

It also checked the Spring Kafka 2.8 error-handler methods against the 2.8 source code. They work as the file says. Two small notes are left, and they don't block the ready verdict.

Files 02, 03 and 04 are still being checked.

### ASSISTANT · 2026-11-05T20:48
File 02 (LFSO defects) passed the final check and is **ready**. That makes two of four.

The verifier made 4 small fixes:
- **Defect types:** the safe 60-second version now reminds you that the three defect types need [CONFIRM]. If you're unsure, say: "Mostly time and calendar edge cases in forecasting and scheduling rules."
- **Working with the client:** the answer no longer claims Support shared your notes as fact.
- **D5 code sketch:** the helper method now sits clearly outside the other statements.
- **Review log:** added the round 3 row.

It found no technical errors. The rest-rule query is correct, the DST math checks out, and every 2021 date and weekday in the deadline table is right. Two small notes are left, and they don't block "ready".

Files 03 and 04 are still being checked.

### ASSISTANT · 2026-11-05T20:51
All four files passed the final check. A few last checks of my own, then I'll close out.

### ASSISTANT · 2026-11-05T22:09
Goal: interview prep for your four Infor bullets, checked by agents in rounds.

Start here: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/00-overview.md`. It has the rules, the numbers to say and the company facts.

| File | Questions | Safe answers | To check | Status |
|---|---|---|---|---|
| `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/01-spring-cloud-kafka-outbox.md` | 109 | 15 | 25 | Ready |
| `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/02-lfso-defects.md` | 151 | 17 | 23 | Ready |
| `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/03-erp-rest-apis-jenkins.md` | 128 | 17 | 30 | Ready |
| `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/04-web-workers-dashboard.md` | 144 | 14 | 22 | Ready |

Each file has a safe speech and a STAR speech with lessons. It also has a deep dive, trade-offs, metrics and sources. The reviewers' hardest questions are at the end of section 4.

**New bullets**

1. *Engineered a Kafka transactional outbox for a 5-service Spring Boot event flow (Eureka discovery, Spring Cloud Config, Gateway routing), losing 0 of ~45K events in a 15-minute Kafka outage drill.*
2. *Resolved 6 critical forecasting and scheduling defects in Infor WFM's LFSO module for a Fortune 500 retailer, raising JUnit line coverage from 42% to 72% and cutting regression defects by 40%.*
3. *Developed Spring Boot REST APIs linking Infor WFM to client ERP and payroll systems, and automated 180 API regression tests on every merge in Jenkins, halving manual release effort per sprint.*
4. *Overhauled dashboard data loading by moving fetch, parse and aggregation of ~650K labor values into a Web Worker pool, cutting main-thread blocking from ~3 s to ~150 ms.*

The verbs come from your action-verbs list.

| Bullet | Before | After |
|---|---|---|
| 1 | "Architected", "guaranteeing" | "Engineered", drill result |
| 2 | "coverage by 30%" | 42% → 72% |
| 3 | "automated regression" | 180 API tests |
| 4 | workers for API calls | workers for parsing + math |

Waiting for API calls doesn't freeze a page. Parsing (turning text into data) and math do.

**Review rounds**

| Round | Serious issues | Result |
|---|---|---|
| 1 | 48 | All fixed |
| 2 | 17 | All fixed |
| 3 | 0 | All ready |

**Big guesses to check first**

| Guess | Bullets |
|---|---|
| Retail client | 2, 3, 4 |
| Shift billboard services | 1 |
| Outage drills | 1 |
| Payroll in the APIs | 3 |
| Worker made the API calls | 4 |
| Angular front end | 4 |
| Timeline | All |

If a guess is wrong, that story changes.

**Next steps**

1. Read section 0 of the overview first.
2. In interviews, say only the SAFE MODE part at the top of each file.
3. Check the big guesses above.
4. Answer the "to check" list in section 8 of each file.
5. To change a number, edit overview section 5 first, then each file.

All numbers are a model: made up, but they fit together. Don't say one as fact until you confirm it. Made-up names are marked *(made up)*.

### USER · 2026-11-08T03:18
using the interview-prep, knowledge and memory. i want a short impactful summary for full ownership and for SDE 2 or mid level engineer position with 4+ years of experience as fullstack software building event-driven services, scalable and AI applications

do we need to mention current experience at amazon in resume summary section

### ASSISTANT · 2026-11-08T03:25
**Full version (4 lines). Use this one.**

> Full-stack Software Engineer with 4 years of experience, currently at Amazon. Owns features end to end, from design doc to production. Builds scalable, event-driven services (Java, Spring Boot, Python, AWS, Kafka), React/TypeScript front ends and LLM apps on Amazon Bedrock. Designed a config-driven platform that onboarded 16 features with zero per-feature UI code at sub-500 ms P99, and an LLM-as-judge release gate for a RAG assistant.

**Short version (2 lines)**

> Full-stack Software Engineer with 4 years of experience, currently at Amazon, owning scalable event-driven services, React apps and LLM features end to end. Designed a config-driven platform that onboarded 16 features with zero per-feature UI code at sub-500 ms P99.

**Your years**

| Job | Months |
|---|---|
| Infor | 12 |
| SuperPe | 6 |
| Rheem | 7 |
| Amazon (~Apr 2025 start) | 19 |
| **Total** | **44 (~3.7 years)** |

"4 years" is fair rounding, but "4+" isn't true yet. I guessed your Amazon start from your first commit, so fix it if it's wrong.

**If they ask, tell this story**

| Phrase | Story |
|---|---|
| End to end | RAGAS gate |
| Event-driven | Kafka outbox, SNS/SQS |
| 16 features, P99 | Feature Hub forms (beta) |
| LLM apps | RAGAS gate |

Both numbers are real, not practice numbers.

**Should the summary name Amazon?**

You don't have to, but yes, name it.

1. Amazon is your strongest signal, and recruiters read the top first.
2. "Currently" shows you build at scale today.
3. Amazon is already in your Experience section, so this shares nothing new.

Keep internal names out: Hydra, ACS, ORCA, Parker, Digital Central.
