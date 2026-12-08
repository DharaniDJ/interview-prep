# Behavioral and culture answers: index

Root: [00-start-here](../00-start-here.md)

These 34 files (28 core and 6 extra, files 29 to 34) answer the Rubrik hiring-manager, culture and "resume and project" questions. Every file has the same shape:

1. The question (and similar wordings)
2. What the interviewer listens for
3. Best story and its source file
4. STAR-style answer (about 2 spoken minutes), then Lessons learned
5. 30-second version
6. Follow-ups with spoken answers
7. Backup story
8. [CONFIRM] items for that file

File 28 has no STAR answer, because it is a list of questions to ask. Files 29 to 34 follow the same shape, and a few have a longer [CONFIRM] section at the end.

## How to read the marks

- **[CONFIRM]**: only you can say if it is true. Do not say it in the room until you confirm it.
- **[GUESS]**: my guess. Not a fact.
- "Practice value": a number made up as a realistic example in the SuperPe prep pack. The pack says to confirm before use.
- "Safe number": a number from a prep file's SAFE MODE section (Rheem, Infor). Use only these.
- Voice: first person, simple English. "I" is only for what Dharini did. "We" is for the team. No teammate names. No internal tool names, account IDs, ticket or CR IDs. P99 for latency.

## 1. Question list

| # | File | Question |
|---|---|---|
| 01 | [tell-me-about-yourself](01-tell-me-about-yourself.md) | Tell me about yourself |
| 02 | [why-rubrik](02-why-rubrik.md) | Why Rubrik? (RIVET values mapped to stories) |
| 03 | [why-are-you-leaving](03-why-are-you-leaving.md) | Why are you switching? |
| 04 | [walk-me-through-your-project](04-walk-me-through-your-project.md) | The 40-minute project deep dive (Kafka outbox, 30 questions) |
| 05 | [most-difficult-task](05-most-difficult-task.md) | The most difficult task |
| 06 | [your-daily-routine](06-your-daily-routine.md) | Your daily routine |
| 07 | [agile-and-estimation](07-agile-and-estimation.md) | Agile process and how you estimate |
| 08 | [productive-under-pressure](08-productive-under-pressure.md) | Staying productive under pressure |
| 09 | [tight-deadline](09-tight-deadline.md) | A tight deadline |
| 10 | [conflict-with-a-teammate](10-conflict-with-a-teammate.md) | Conflict with a teammate |
| 11 | [disagree-with-your-manager](11-disagree-with-your-manager.md) | Disagree with your manager |
| 12 | [a-mistake-or-failure](12-a-mistake-or-failure.md) | A mistake or failure |
| 13 | [production-incident-rca](13-production-incident-rca.md) | A production incident and RCA |
| 14 | [ambiguous-requirements](14-ambiguous-requirements.md) | Ambiguous requirements |
| 15 | [ownership-beyond-your-role](15-ownership-beyond-your-role.md) | Ownership beyond your role |
| 16 | [critical-feedback](16-critical-feedback.md) | Critical feedback |
| 17 | [helping-or-mentoring-others](17-helping-or-mentoring-others.md) | Helping or mentoring others |
| 18 | [learning-something-new-fast](18-learning-something-new-fast.md) | Learning something new fast |
| 19 | [prioritizing-competing-work](19-prioritizing-competing-work.md) | Prioritizing competing work |
| 20 | [working-across-teams](20-working-across-teams.md) | Working across teams |
| 21 | [performance-or-scale-win](21-performance-or-scale-win.md) | A performance or scale win |
| 22 | [your-multithreading-experience](22-your-multithreading-experience.md) | Your multithreading experience (honest) |
| 23 | [career-goals](23-career-goals.md) | Career goals |
| 24 | [team-and-culture-you-thrive-in](24-team-and-culture-you-thrive-in.md) | Team and culture you thrive in |
| 25 | [strengths-and-weaknesses](25-strengths-and-weaknesses.md) | Strengths and weaknesses |
| 26 | [proudest-work](26-proudest-work.md) | Your proudest work |
| 27 | [situational-questions](27-situational-questions.md) | Situational "what would you do" |
| 28 | [questions-to-ask-the-interviewer](28-questions-to-ask-the-interviewer.md) | Questions to ask the interviewer |
| 29 | [your-distributed-systems-experience](29-your-distributed-systems-experience.md) | Your distributed-systems experience (honest) |
| 30 | [hardest-bug-you-debugged](30-hardest-bug-you-debugged.md) | The hardest bug you debugged, and how you debug |
| 31 | [deep-dive-backup-rheem-sync-service](31-deep-dive-backup-rheem-sync-service.md) | Backup deep dive: the Jenkins-to-Jama sync service |
| 32 | [recruiter-screen-and-logistics](32-recruiter-screen-and-logistics.md) | Recruiter screen and logistics |
| 33 | [quality-testing-and-code-review-habits](33-quality-testing-and-code-review-habits.md) | Quality: testing, code review and release habits |
| 34 | [ai-tools-and-integrity](34-ai-tools-and-integrity.md) | AI tools and integrity |

Biggest technical trade-off or decision: use the "decisions" in 04 (outbox vs change data capture, Q7 and Q16), 10 (async vs sync) and 14 (two config tables).

## 2. Story map (story to the questions it answers)

Each story has one lead file. It is also a backup or proof in the other files listed. Prep files are under `/Users/nvchinta/.kiro/crew/workspace/interview-prep/`.

| Story | Job | Prep file | Lead | Also used in |
|---|---|---|---|---|
| Kafka transactional outbox (0 of ~45K events lost in a drill) | Infor | `infor/01-spring-cloud-kafka-outbox.md` | 04 | 01, 02, 18, 22, 25, 28, 29, 33 |
| Six critical defects (coverage ~42% to ~72%) | Infor | `infor/02-lfso-defects.md` | 19 | 27 |
| ERP REST APIs and Jenkins (180 tests per merge) | Infor | `infor/03-erp-rest-apis-jenkins.md` | none (backup in 20) | 20 |
| Web Worker pool (3 s to 150 ms blocking) | Infor | `infor/04-web-workers-dashboard.md` | 21 | 22 |
| Bank statement PDFs (about 40% faster; P99 figures are practice values) | SuperPe | `superpe-mewt/01-bank-statements-microservice.md` | 12 | 06, 07, 15 (backup), 16, 21, 25 |
| Credit check, sync vs async (average API 200 to 100 ms from the PDF) | SuperPe | `superpe-mewt/02-onboarding-pub-sub.md` | 10 | 02, 24, 27, 29 |
| Log pipeline in under three weeks (63% less spend) | SuperPe | `superpe-mewt/03-account-verification-log-pipeline.md` | 09 | 02, 07, 14, 18, 21, 24, 25, 26, 29 |
| Duplicate penny drops (conditional record) | SuperPe | `superpe-mewt/03-...md` section 15 | 08 | 13, 17, 22, 27 |
| SAM standardization (75 to 30 min setup) | SuperPe | `superpe-mewt/04-backend-monorepo-aws-sam.md` | none (spare) | none |
| Jenkins-to-Jama sync service (about 85% less manual time) | Rheem | `rheem/01-jenkins-jama-sync-service.md` | 26 and 15 | 04 (backup), 25, 29, 31 |
| End-to-end test framework (about 70% fewer false alarms) | Rheem | `rheem/02-e2e-test-framework.md` | 17 | 11 (retry), 25 |
| Standard regression pipelines (45 jobs to about 12) | Rheem | `rheem/03-regression-pipelines.md` | 20 | 24 |
| Two-phase plan for a two-week ask (the PDF says an Excel MVP) | Rheem (PDF only) | behavioral notes PDF, Questions 2 and 9 | 11 | 07, 09, 27 |
| AI quality gate, red for about 100 days | Amazon | `ragas-evaluation-gate.md` | 05 | 02, 07, 16, 20, 25 |
| Service alarms that could never fire | Amazon | `federated-kb-pipeline-portal.md` section 3.9 | 13 | 01, 24, 27 |
| Config-driven requirement forms | Amazon | `dynamic-brd.md` | 14 | 16 (lead), 15, 19 |
| Federated KB pipeline (team work) | Amazon | `federated-kb-pipeline-portal.md` | none | none. Your part was the bug bash and the backend service. I did not use it as a lead story. |
| Feature interaction bug (PDF only) | Infor | behavioral notes PDF, Question 5 | backup in 10 | none |
| MediStreamPACS (academic, PDF only) | School | behavioral notes PDF, Questions 8, 10, 18, 19 | backup in 18 | none |
| Spring Cloud Config proposal (PDF only) | Infor | behavioral notes PDF, Question 1 | not used | not used, see below |

Why the Spring Cloud Config story is not used: the Infor prep files say the platform team owned the Config Server. The PDF says you proposed it. These disagree. Fix it with the prep file's version, or confirm and tell me. [CONFIRM]

## 3. Conflicts between the behavioral PDF and the prep files (what I did)

| Topic | PDF says | Prep file says | I used |
|---|---|---|---|
| PDF library | XHTML2PDF in one answer, PyPDF2 in another | XHTML2PDF | Prep file |
| PDF speed | 100 ms to 60 ms | P99 8.0 to 4.8 s, P95 5.0 to 3.0 s (practice values) | Prep file |
| Duplicate penny drop control | Leaky bucket with rate limit | Conditional record with `expiresAt` (idempotency) | Prep file |
| Penny drop savings | "Thousands of dollars" | About ₹8,000 a month (practice value) | Prep file, marked [CONFIRM] |
| Athena timing | "Real time" | Interactive after a short Firehose buffer | Prep file |
| Name | "Call me Naga" | The rules file says Dharini | Dharini [CONFIRM] |
| Rheem 85% and numbers | Adoption 80%, time saved 60%, accuracy 70%, errors 20 to 30% | Safe numbers: about 85% less reporting time; about 70% fewer false alarms (different project) | Safe numbers only |
| Rheem story | MVP that links requirements to verifications and lets teams update test runs via Excel; phase 2 is logging, error handling, docs (and "improved UI" in another answer) | Event-driven Spring Boot service, no Excel step | PDF wording only in file 11 ("an automation feature for the Jama test process"), marked [CONFIRM] |
| Compression and retrieval numbers | 40 to 60% (one answer), 20% (another), 3 times and 30% | None | No numbers |

## 4. All [CONFIRM] items (one list)

Items are grouped by file. Numbers are short names. "Practice value" means a SuperPe-pack value that you must confirm.

**About you and the job**
- 01: Years of experience: about 3 with the internship, from the prep dates [CONFIRM]. Preferred name (Dharini or Naga). Reasons for leaving Infor and SuperPe.
- 03: True reason for leaving Amazon. How long you have been there. Whether you tried internal moves.
- 23: Management or technical path. How long you plan to stay.
- 24: A true "team I did not enjoy" example. Your own words about managers.
- 25: Real feedback from a manager.

**Rubrik facts**
- 02: Value wording: the careers page lists "Inclusion & Belonging" first; the manifesto and Code of Conduct list "Integrity". "About Rubrik" is page 1 of the interview doc. The doc also links an introduction, an architecture blog, a Medium page and news. I did not open those. The Code of Conduct says "Relentlessness", the manifesto "Relentless". Which value you find hardest. What you say about other offers.
- 28: Which interviewer you meet in each round. I found no public page on Rubrik's on-call process.

**Infor** (safe numbers, not yet confirmed by you)
- 04: Outbox reached production or only the pilot. The scheduler lock (ShedLock, also in 22), batch size 300, 12 partitions and retention are model values. The alerts you proposed. Whether the first version lost events in a drill (Q18), the 180,000 backlog (Q19) and the 300 repeats (Q20): do not tell until confirmed. The "five times our peak" number was removed. Q25 (processed-ID cleanup) is a [GUESS]; Q28 (gateway route details) and Q29 (producer settings) are model.
- 18: Which Kafka settings you read and set.
- 19: The three defect types (daylight saving, holiday, rest between shifts). The 40% is a team number.
- 21: Whether the UI was Angular. Who made the HTTP call. Pool-size rule.
- 10 (backup): The feature-interaction story is from the PDF only.

**SuperPe** (practice values: confirm before use)
- 09: 600 GB, ₹125,000, ₹46,250, day counts 11, 15 and 19 (and the day ranges in 07), twelve investigations, 0.1%, ten replayed incidents, P99 query 180 to 24 s, September 2022, which third-party tool. Only 63% and "under three weeks" are PDF-backed. File 09 now has a safe version.
- 08: Duplicates 900 to under 60 a week, ₹8,000 a month, the 24-hour TTL, late August. File 08 now has a safe version.
- 10: P99 900 to 450 ms and the 10%/50%/everyone rollout. Only the 200 to 100 ms average and 10 to 6 minutes are PDF-backed. File 10 now has a safe version.
- 12 (and the backup in 15 and 21): 8.0 to 4.8 s P99, 18 to 5 tickets, 32 files, six bank formats, four weeks, two sprints, the 10%/50%/everyone stages. Only "about 40% faster" is PDF-backed. File 12 now has a safe version. Whether customers saw broken PDFs.

**Rheem** (safe numbers, not yet confirmed by you)
- 11: Whether the two-week milestone story is true and part of the Jama work. The PDF says an Excel MVP and phase 2 "improved UI", while the prep files describe an event-driven service. A real "I disagreed and committed" example.
- 15 and 17: the Rheem handoff. "A runbook and a handoff doc" is safe. The replay command and training the owner are model details [CONFIRM].
- 15: Whether the sync service was a task you asked for or were given.
- 17: 35 and 175 tests, 3 hours versus 1.5 days, workshop. What you taught.
- 20: The 4-to-1.5-day figure is early data. No device count.
- 22: Worker threads and lease design (model). The scheduler lock for one active relay (model). Whether you used Java thread tools at Infor or Rheem.
- 26: All safe numbers. The handoff and runbook. Do not say "60% faster updates".

**Amazon** (from code and logs in the prep files; re-check before quoting)
- 05: Date the gate passed (October 2, year 2026), the 100-day streak, the cost of one to two dollars.
- 07: Sprint length, story points. The exact launch and gate dates.
- 13: The cause of the empty menu beyond "blocked requests". Whether the service also serves the knowledge-base APIs.
- 14: That you asked feature owners the listed questions. The page is in beta only.
- 16: A stronger example of feedback you did not accept. A real example of giving feedback.

**Other**
- 06: Your real daily routine, on-call, coding versus review time (the draft is a guess built from your files). The habit of watching numbers after a release.
- 18: Academic project numbers (do not quote).
- 27: Each proof is a true story. Scenario 7 comes from the PDF only.

**Files 29 to 34** (written by another author; I list their [CONFIRM] items here as read)
- 29: Whether the credit-check queue story is yours to tell and which parts you built. Any service with several instances writing to one store. The pilot scale (say "a limited rollout"). That you used no `synchronized`, executors or lock service.
- 30: The daylight-saving bug is one of your six defects. The checklist and time-handling page are yours. Arizona as an edge case. Whether you ever debugged a deadlock or race in a job.
- 31: Model design: retry gap, one-day alert, signed messages, four workers with a lease, test tools, known gaps list, the three-team split, the language and hosting of the service.
- 32: Years of experience, your real reason for looking, current city, other offers, pay answer. Notice period and dates, if the file asks.
- 33: The defect types and coverage numbers, that you wrote most of the 180 API tests, your real code-review habits at Amazon, "about half" for the 50% claim, the review checklist.
- 34: Which AI tools you use and how, that you may describe the gate generically, the first judge model, the 40% pass rate and two-person overrides, the prompt-injection answer, that you never used AI in a past interview or test.

## 5. Safety notes

- Terms removed in the review fix: "Sev-3" and "weblab".
- No account IDs, ticket or CR IDs, internal URLs or internal tool names are in these files. The metadata folder was used for clean facts. The experience-metadata folder was not used.
- Public links used (all opened by me): Rubrik [Careers](https://www.rubrik.com/company/careers), [Manifesto](https://www.rubrik.com/blog/company/24/4/rubrik-manifesto), [Global Code of Conduct](https://s203.q4cdn.com/667520861/files/doc_downloads/Rubrik-Global-Code-of-Conduct-05-08-2025.pdf). The reviewer re-opened them on 2026-12-07 and found every quoted claim matches.
