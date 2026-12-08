# RV-9 review: behavioral 00-28 and 00-start-here

Reviewer: RV-9. Reviewed on 2026-12-07. Report only: no prep file or index was edited.
Root R = `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2`. Paths below are relative to R.
Prep sources are under `/Users/nvchinta/.kiro/crew/workspace/interview-prep/` and are written as `infor/`, `rheem/`, `superpe-mewt/`, `ragas-evaluation-gate.md`, `dynamic-brd.md`, `federated-kb-pipeline-portal.md`, `project-metadata/`.
PDF line numbers refer to a text dump of `Amazon_behavioural_dj.pdf` made with PDFKit (cited as "PDF:n").

## 1. Verdict

1. The set is solid. Shape, safety, style and links are clean: every file has the 8 sections, no teammate names, no IDs, no em-dashes, 240 of 243 links resolve. Facts for the Infor, Rheem, Amazon and PDF-backed numbers match the sources.
2. Four things must change before Dharini uses it: one false story claim (02:34), the multithreading claim that rests on non-safe design details (22:25, 22:40), the 40-minute deep dive (04) is too thin and has one number outside the safe layer (04:121), and the SuperPe answers speak practice numbers as fact with no safe layer.
3. Coverage is good for the pack's hiring-manager list (all 11 items covered). Add 6 files: distributed-systems experience, hardest bug, a backup deep dive, recruiter-screen logistics, quality and code review habits, AI tools and integrity. 8 STAR answers run past 2 minutes.

## 2. Findings per file

Severity: high = wrong or risky to say in the room; medium = unsupported, thin or inconsistent; low = polish.

### 2.1 High

| ID | File:line | Finding and evidence | Exact fix |
|---|---|---|---|
| H1 | `behavioral/02-why-rubrik.md:34` | The Integrity proof says "I told my manager when I shipped a change without a second reviewer, rolled it back, and fixed it." The source says the opposite: the manager and a senior engineer found the broken statements a few days later (`superpe-mewt/01-bank-statements-microservice.md:97`, `:133`). File 12 (`12-a-mistake-or-failure.md:32`) says it correctly. An interviewer who hears both will catch it. | Replace with: "When my change broke complex statements, I did not defend it. I rolled it back, asked for the broken cases and fixed them. I also say plainly which part of a project was mine." Keep the link to 12. |
| H2 | `behavioral/22-your-multithreading-experience.md:25`, `:40`, `:75`; also `behavioral/04-walk-me-through-your-project.md:33` and `:97` | The multithreading and deep-dive proof says "one active relay per service, using a scheduler lock." That is not in the SAFE layer. `infor/01-spring-cloud-kafka-outbox.md` lines 13-131 (SAFE MODE) have no lock. ShedLock first appears at `:377` and `:392` (model design). File 04:97 tags it [CONFIRM], but 22:25, 22:40 and the 04:33 table row state it as fact. The Rubrik doc warns of deep follow-ups on any threading claim. | In 22:25 and 22:40 add "[CONFIRM: the prep doc names a scheduler lock]". Say in the room only the safe parts: ordering by key (safe `:46`), idempotent consumers with a processed-ID table (safe `:48`), relay pauses and restarts from the oldest row (safe `:44`). Add the same tag to 04:33 (the "touches concurrency" row) and to 22 section 8. |
| H3 | `behavioral/04-walk-me-through-your-project.md:121` (Q14) | "Three staging drills under load, about five times our expected peak." The SAFE answer says not to give this number: `infor/01-spring-cloud-kafka-outbox.md:104` ("I don't want to give you a number I can't back up. The drill ran well above our expected peak"). "Five times" and "50 a second" come from the model section (`:187`, `:745`; expected peak 10 events/s is a "pilot estimate" at `infor/00-overview.md:268`). | Change to "The drills ran well above our expected peak." Remove "five times". |
| H4 | `behavioral/08-productive-under-pressure.md:37`; `09-tight-deadline.md:26,28,38`; `10-conflict-with-a-teammate.md:29,35`; `12-a-mistake-or-failure.md:34,36`; `15-ownership-beyond-your-role.md:36,42`; `07-agile-and-estimation.md:36`; `21-performance-or-scale-win.md:65`; `25-strengths-and-weaknesses.md:78`; `00-start-here.md:129` | The SuperPe STAR speeches say practice values as first-person fact: 900 to under 60 duplicates a week, ₹8,000 a month, 600 GB, ₹125,000 to ₹46,250, day 11 and day 15, 12 queries, P99 180 to 24 s, 100 ms of 200 ms, P99 900 to 450 ms, 10/50/everyone, P99 8.0 to 4.8 s, 18 to 5 tickets, 32 files, six formats, two sprints. `superpe-mewt/00-read-me-first.md:95-97` says these "are realistic examples, not proof." The [CONFIRM] tag sits after the number, not before. `00-start-here.md:129` tells her to "use only the numbers in the safe sections", and SuperPe has no safe section. Her own rule (learned correction) is to give a SAFE layer when numbers are modeled. Only these are in the PDF: 63% less log spend; "under three weeks"; PDF 40% faster (100 to 60 ms, PDF:603, :1824); avg API 200 to 100 ms and onboarding 10 to 6 min (PDF:1441-1443); 40% onboarding gain. | In each listed file add a "Safe version" block of 2-3 lines under the STAR answer: PDF-backed numbers only, then "I don't remember the exact number. What I know is ___." Keep the practice values in the STAR, but put "[CONFIRM: practice value]" before each number, not after the paragraph. Change `00-start-here.md:129` to: "Use the safe numbers of your prep files. SuperPe numbers are practice values. Say only the PDF-backed ones (63%, under three weeks, 200 to 100 ms, 10 to 6 minutes, 40% faster PDF) until you confirm." |
| H5 | `behavioral/04-walk-me-through-your-project.md:67-124` | The project deep dive has 15 questions. The pack says 40+ minutes of cross-questioning and calls shallow depth a rejection reason. Missing hard questions, all answerable from `infor/01-spring-cloud-kafka-outbox.md`: (1) why not Kafka transactions (`:852`, B5); (2) why not XA/2PC, with the right wording (`:856`, B6); (3) Q2 says "Kafka does not support it", which is loose, because Kafka transactions exist but do not include the database write; (4) the first version lost events: 39K of 45K, 87%, with arithmetic (`:745`, `infor/00-overview.md:270` N5); (5) drill B, 180K events waited, caught up in about 8 min (`:205`, N6); (6) drill C, relay killed mid-batch, duplicates and how they were handled (`:205`); (7) a poison row at the head of the queue blocks later rows on purpose (`:914`); (8) consumer group rebalance, offset commit, what happens on rebalance; (9) why this partition key and what a hot key does; (10) push notification duplicate window (safe `:110`); (11) processed-event table growth; (12) event JSON versioning; (13) why Kafka and not a queue service; (14) the gateway routes you wrote; (15) producer settings (`acks`, idempotence, delivery timeout; also covered in 18). Also `:128` the "backup deep dive" is one paragraph. | Add Q16-Q30 to 04 or split them into new file `behavioral/35-deep-dive-outbox-extra-questions.md` (see add list). Fix Q2 to: "Kafka transactions only make Kafka writes atomic. They do not include the database write. Kafka cannot join a database XA transaction." Mark (4)-(6) [CONFIRM] because the first-version story is model-only in the prep file (04:135 already says so). Q9 (04:106): source says "we also checked the dead-letter topic" (safe `:68`), not "was empty": drop "was empty". |

### 2.2 Medium

| ID | File:line | Finding and evidence | Exact fix |
|---|---|---|---|
| M1 | `behavioral/01-tell-me-about-yourself.md:64` | "Two were planned: an internship, and a full-time job before my master's." No source says this. Sources show Infor Jun 2021-May 2022 and SuperPe May-Nov 2022 (both full-time, `superpe-mewt/00-read-me-first.md:3-7`, `infor/01...:7`), then a master's degree, then the Rheem internship Jun-Dec 2024 (`rheem/00-overview.md:1`). Two full-time jobs came before the master's. | Replace with: "[GUESS] My first two jobs were Infor and SuperPe. Then I did my master's, and Rheem was my internship. [CONFIRM: your real reasons.]" Remove "planned". |
| M2 | `behavioral/11-disagree-with-your-manager.md:26,30,32` | The PDF story is an MVP that links requirements to verifications and lets teams update test runs **via Excel** (PDF:251-265, :1238). Phase 2 is logging, error handling and documentation (PDF:270-272) or "improved UI" (PDF:1241). File 11 calls it Jenkins-to-Jama "tools that connect Jenkins test runs to Jama" and "the core path: link requirements to verifications and update test runs." The Rheem prep describes an event-driven Spring Boot service, no Excel step (`rheem/01-jenkins-jama-sync-service.md:28`). Already tagged [CONFIRM] at :22 and :65, but the spoken Situation (:26) states a mix as fact. "About four weeks" is settled by PDF:255 ("at least four weeks"). | In 11:26 say "an automation feature for the Jama test process" (PDF wording), not "tools that connect Jenkins". Add a line: "If this was the sync service, phase 1 = results from one team, phase 2 = other teams, retries and the nightly check. [CONFIRM first.]" Drop "improved UI". |
| M3 | `behavioral/15-ownership-beyond-your-role.md:59` and `17-helping-or-mentoring-others.md:60` | Rheem handoff is spoken as "runbook, a replay command for dead events, a handoff doc, trained the QA tools owner." Safe layer says only "I wrote a runbook and a handoff doc" (`rheem/00-overview.md:138`). The replay command and the training are in the model section (`rheem/01-jenkins-jama-sync-service.md:673`, `:767`). Both are tagged [CONFIRM] but spoken as fact. | Say only "a runbook and a handoff doc" in 15:59. In 17:60 write "runbook and handoff doc" and move "replay command" and "trained the owner" to the [CONFIRM] list. |
| M4 | `behavioral/12-a-mistake-or-failure.md:21` and `15-ownership-beyond-your-role.md:21` | The same SuperPe PDF story is the lead for "a mistake" (12) and for "ownership" (15), and a follow-up in 06, 16 and 25. If the interviewer asks both questions, Dharini tells the same story twice. | Lead 15 with a different story: Rheem sync service owned end to end (`rheem/00-overview.md:126`) or the Amazon shared-engine rule (`dynamic-brd.md` Q70, S5, already the backup at 15:63). Keep the PDF story as 15's backup. Update the index story map (see section 6). |
| M5 | STAR length: `01:30-49` (382 words), `04:45-61` (395), `05:26-40` (372), `09:24-40` (380), `14:24-38` (367), `19:24-38` (362), `21:24-40` (391), `26:23-39` (380) | Section 4 says "about 2 spoken minutes." At about 140 words a minute, these run 2.6 to 2.8 minutes. The others are 186 to 342 words. | Trim each to 330 words or fewer. Cut the second example sentence in Action first. Do not cut Lessons learned. |
| M6 | `behavioral/10-conflict-with-a-teammate.md:21` vs `:29` | The header says only 200 to 100 ms and 10 to 6 min are PDF-backed. The Action also says "about 100 ms of a 200 ms request" and "At P99 about 900 ms." Both are practice values (`superpe-mewt/02-onboarding-pub-sub.md:143`). Lines :35 use "Average API time" before P99. | Covered by H4. Also lead with P99 (rule: P99 for latency): "P99 fell from about 900 to about 450 ms [CONFIRM]. The PDF average went from 200 to 100 ms." |
| M7 | `behavioral/13-production-incident-rca.md:32` and `:55`; `14-ambiguous-requirements.md:36` | Internal terms: "Sev-3" (severity tier name) and "weblab flag". Rule 3: generic terms only. | 13:32 "raise a low-priority ticket"; 13:55 "a false alarm costs a ticket, not a page"; 14:36 "It will go out behind a feature flag." |
| M8 | `behavioral/06-your-daily-routine.md:44` | "I used to shut the laptop when my change merged. After my first rollback at SuperPe, I learned to watch the numbers" is a personal habit with no source. The whole answer is a draft, but this line is stated as a past fact. | Add "[CONFIRM]" after the sentence, or use "After the PDF rollback (file 12) I started to watch the numbers after a release." |
| M9 | `00-start-here.md:29` and `:109` | Row says the loop "does not include" System Design. The pack's G6 track shape is "5-6 rounds: 1-2 System Coding, DSA, HLD, HM" (pack section 10, line 372), and pack week 3 is "HLD + DSA" and week 4 has "an HLD mock". The Rubrik doc says HLD is "for senior engineers only". Start-here follows the doc and hides the pack's G6 line. | Reword :29: "The Rubrik doc marks it senior only. The pack lists HLD in the G6 shape (section 10) and in weeks 3 and 4. Ask the recruiter in the first call. Until then, do one light pass of the pack's section 6 prompts." Keep :109 as is. |
| M10 | `behavioral/02-why-rubrik.md:27` and `00-index.md:112` | "I did not open the About Rubrik PDF; the host did not return it." The "About Rubrik" text is page 1 of Dharini's own Rubrik interview doc (starts "About Rubrik ... mission is to secure the world's data") and 02:25 already cites it. The linked pages in that doc (An introduction to Rubrik, Architecture Blog, Medium, Latest news) were not opened. | Rewrite: "'About Rubrik' is the first page of the interview doc (cited above). The doc also links an introduction, an architecture blog, a Medium page and news. I did not open them." |

### 2.3 Low

| ID | File:line | Finding | Exact fix |
|---|---|---|---|
| L1 | `behavioral/02-why-rubrik.md:22,29-37`; `00-index.md:112` | Naming: manifesto and careers page say "Relentless"; the Code of Conduct (`coc` page 1) says "Relentlessness". The careers page lists "Inclusion & Belonging" first under RIVET, the manifesto and Code of Conduct have Integrity. 02:27 covers the I-value split but not Relentless/Relentlessness. | Add one clause to 02:27: "The Code of Conduct says 'Relentlessness'; the manifesto says 'Relentless'." |
| L2 | `behavioral/01-tell-me-about-yourself.md:34` | "[CONFIRM: 3 to 4]" years. Computable from the sources: Infor 11 months, SuperPe 6, Rheem 6 (internship), Amazon from Aug 2025 or earlier (`ragas-evaluation-gate.md:99`, first CR Aug 27 2025). About 3 years with the internship. | Say "about 3 years, counting my internship [CONFIRM]". |
| L3 | `behavioral/01:34,73-78`, `00-index.md:95` | Name spelling: sources use "Dharani" (`infor/01...:7`, `rheem/00-overview.md:3`); files use "Dharini"; PDF says "Naga". Already flagged. | Keep the flag. Confirm one spelling in `00-ai-rules.md`. |
| L4 | `behavioral/00-index.md:55-71` story map | Several "Also used in" cells are incomplete (Kafka outbox is also in 25; log pipeline also in 24 and 26; credit check also in 02 and 24; bank statements also in 06, 07 and 25). | See section 6. |
| L5 | `behavioral/28-questions-to-ask-the-interviewer.md` | No "Lessons learned" in section 4. Fine for this file. | Add a note in 00-index shape list: "28 has no STAR." |
| L6 | `behavioral/03-why-are-you-leaving.md:41,66` | Safe frame is fine. "I did not leave because of a problem" (41) reads as a fact claim. | Prefix with "[CONFIRM]" or reword "I am not leaving because of a problem [CONFIRM]". |
| L7 | `behavioral/16-critical-feedback.md:48` | The "automated review comment wanted me to skip failed batches" example: source is `ragas-evaluation-gate.md:240` ("I did not want to skip batches with missing data"). The prep file does not say the comment was automated. Tagged [CONFIRM] at :48 and :63. | Reword: "A review comment suggested ..." until confirmed. |

## 3. Check-by-check results

### 3.1 Facts (check 1)

| Claim in file (file:line) | Source line | Result |
|---|---|---|
| Outbox: 0 of ~45K lost, 15-minute drill, three drills, half-second poll, ~1.2 s P95, five services, three publish (04:59-77, 01:43) | `infor/00-overview.md:95-98`; `infor/01...:24-25` | Match |
| "Ran in the pilot, wider rollout after I left" (04:59) | `infor/01...:86`; `infor/00-overview.md:115` | Match |
| Six defects, ~140 tests, 42% to 72% (JaCoCo), 40% team number (19:36) | `infor/02-lfso-defects.md:37,55,57`; `infor/00-overview.md:101-102` | Match |
| Dashboard 650K values, 3 s to ~150 ms, CPU 4x, 40 stores, median of 5 (21:26-38) | `infor/04-web-workers-dashboard.md:31,47,57,73` | Match |
| Sync service: 45 jobs, 85% (6 h to under 1 h), 3 weeks before and after, ~3 min (26:37) | `rheem/00-overview.md:95-96` | Match |
| E2E: ~35 and ~175 tests, 3 h vs 1.5 days, 10 timed, 5-person QA, BLOCKED vs FAILED, workshop (17:25-33, :44) | `rheem/00-overview.md:99-100`; `rheem/02-e2e-test-framework.md:46,48` | Match |
| Pipelines: 45 to 12 jobs, 210 to 420, 4 to 1.5 days early data (20:35) | `rheem/00-overview.md:101-103` | Match |
| "One retry, setup errors only, logged" (11:56) | `rheem/00-overview.md:135` | Match |
| Gate: 15 queries, 0.75, ~40% passed, 100 days red, ~500 runs, $1-2, Oct 2 pass, three fixes (05:24-38) | `ragas-evaluation-gate.md:34,70-76`; `:20` | Match |
| Judge story: Nova Micro, 10 runs, Claude, 14 of 15 at 0.79 or higher (05:52) | `ragas-evaluation-gate.md:62`; `:589` | Match |
| Launch dates Sep 30, Sep 29, Oct 7, Oct 27 (07:68) | `ragas-evaluation-gate.md:54,415` | Match |
| Cuts: std dev, pipeline gate, metrics, cost estimate (05:58) | `ragas-evaluation-gate.md:418` | Match |
| Alarms: P90 > 300 ms (2.5x), faults > 0.2%, 27 days, zero false alarms, blocked requests (13:30-38) | `federated-kb-pipeline-portal.md:245-250`; metadata `01-ingestion-pipeline-part-2.md:128` (early October, merged Oct 6) | Match |
| February move to continuous deployment (13:38) | `project-metadata/federated-kb/01-ingestion-pipeline-part-2.md:86,129` | Match |
| Forms: ~28 planned, 16 features in 21 configs, beta only, two ACS tables, static fallback dropped, only version 1.0 (14:21-36) | `dynamic-brd.md:109,115,143,151,158`; `:26` | Match |
| Static fallback "defended twice" (16:32) | `dynamic-brd.md:698` | Match |
| Marketplace-ID bug July to Sept; pinning change failed in a region (12:63) | `dynamic-brd.md:60,559,48,159` | Match |
| Eight CRs in nine days (19:63) | `dynamic-brd.md:690` (Sep 10-18, about eight) | Match |
| Log pipeline: 12 investigations, Firehose, day 11 and 15, 5-day dual run, under 0.1%, 10 incidents, alarms added after (09:30-49) | `superpe-mewt/03-...:94,122,144-152,585` | Match to the practice pack (see H4) |
| Penny drop: conditional record, merchant and account hash, expiresAt, failed check releases, paired with a newer teammate (08:33) | `superpe-mewt/03-...:440-456` | Match. The "24-hour TTL" (08:33) is at `:338`/`:440` (truncated line); not re-checked. |
| PDF: Rheem two-week ask, "at least four weeks", status note three times a week (11:30,34) | PDF:251-259, :374 | Match. See M2 for Excel mismatch. |
| PDF: 200 to 100 ms, 10 to 6 minutes (10:21) | PDF:1441-1443 | Match |
| Outside the safe layer, spoken as fact | see H2, H3, H4, M3 | Findings |

### 3.2 Shape (check 2)

All 28 files hold sections 1-8 in the same order: question, listens for, best story and source, STAR, 30-second version, follow-ups, backup, [CONFIRM]. Each has Lessons learned in section 4 except 28 (not a STAR). 30-second versions are 29 to 70 words: right size. Follow-ups: 5 each (04 has 15 questions in section 6.2, 28 has 5). Backup story present in all. Voice: simple, "we" for team work, no teammate names. Exceptions: STAR length (M5), 27 is 641 words because it holds 8 scenarios, which is fine for a framework file. Long sentences over 30 words in spoken text: `07:36` (42 words), `17:47` (33), `27:76` (34). Split them.

### 3.3 Safety (check 3)

Grep over all 29 behavioral files and the start-here file found: no teammate names; no ticket or CR IDs; no account IDs; no internal URLs; no Hydra, Parker, LADMS, ORCA, Quip, Digital Central, Launch Acceleration, Feature Hub, EcoNet. Findings: "Sev-3", "weblab" (M7). The file paths inside the files point to prep files named `superpe-mewt` and `project-metadata`. Those are for Dharini's study only; do not say them in the room. Inclusive terms: only "master's" (degree), fine. No em-dashes. P99 used for SuperPe latency; the average 200 to 100 ms from the PDF stays but is flagged (M6). 13:51 explains P90 and says P99 is preferred for high volume: good.

### 3.4 Depth claims (check 4)

| Claim | What the prep shows | Verdict |
|---|---|---|
| 22:24 Web Worker pool, no locks | `infor/04-web-workers-dashboard.md` safe layer | Honest |
| 22:25 One active relay, scheduler lock | Model-only (see H2) | Fix |
| 22:26 Rheem four workers, SKIP LOCKED, lease | Tagged model; spoken line at 22:71 says "background worker" only | Honest |
| 22:28 Conditional write picks one winner | `superpe-mewt/03-...:440` | Honest |
| 22:30,42 "I have not written a lock, bounded queue or pool from scratch in a job" | Matches the prep files (no Java thread primitives anywhere). | Honest, and it matches the doc's warning |
| 04 holds up for 40 minutes | 15 questions, thin on Kafka internals, first-version failure story, drills B and C, rebalance | Not yet (H5) |
| Distributed-systems claim | There is no file for it. The Rubrik doc says "multithreading **or** distributed systems". | Add file 29 |

### 3.5 Public Rubrik pages (check 6)

I opened all three cited pages on 2026-12-07.

| Claim | Page | Result |
|---|---|---|
| Mission, RIVET = Relentless, Integrity, Velocity, Excellence, Transparency; CEO says data is the most critical asset; "RIVET encourages debate and constructive conflict"; combines data and metadata | Manifesto | Match |
| Three beliefs; 6,100+ organizations; 27 offices in 17 countries, Bangalore listed; "no finish line"; "strong opinions are welcome, healthy debate, best idea wins"; ownership through equity; trust and autonomy; "Unleash your potential"; "Create lasting impact" | Careers | Match |
| One-line meaning of each value (Relentless: unyielding will and curiosity; Integrity: do what you say; Velocity: drive clarity, decide quickly; Excellence: set a high standard; Transparency: build trust through transparent communication) | Code of Conduct (PDF, May 2025), page 1 | Match. Page says "Relentlessness" (L1). |
| Careers page lists "Inclusion & Belonging" as the first RIVET heading | Careers | Match (02:27 is right) |

02 uses only these pages plus the interview doc. 28:68 "I read Rubrik's careers page, manifesto and code of conduct" is true. 28 says no public on-call page was found: not checked by me.

### 3.6 Start-here (check 7)

| Item | Result |
|---|---|
| Rubrik doc rounds (system coding, algo, culture, resume, design) | Match the doc. Culture row correctly says the doc has no culture text. |
| Loop facts: 5-6 interviews (4-7 reported), 2-8 weeks, 50% System Coding, "concurrency loop", reasons for rejection | Match the pack (pages 1, 8, 9). |
| Dos (7) and Don'ts (5) | All present and correct, including the AI-tools disqualification line. |
| Tier 1 (8 items), Tier 2, Tier 3 mapping | Match the pack. HLD rows marked "not in this pack": see M9. |
| Four-week plan | Matches pack weeks 1, 2, 4. Week 3 drops HLD on purpose (M9). Pack week 4 "HLD mock" is not in it. |
| Links | 243 checked. 3 unresolved at review time: `system-coding/example-questions/M01-os-and-threading-mcqs.md`, `E01-debug-barber-shop.md`, `E02-debug-buggy-concurrent-code.md` (not written yet by SQ owners). Recheck before sign-off. |
| Doc's reading list | OSTEP is named in the table (:25) but not in the plan. Add to week 2: "Read the OSTEP chapters on concurrency." |
| Section 8 rule | Contradicts the SuperPe numbers (H4). |
| "28 question files" (:13) | Update to the new count when the add list is accepted. |

### 3.7 Style (check 8)

Simple English, short sentences, no banned buzzwords, no em-dashes, inclusive terms OK. Only the three long sentences in 3.2 and the STAR length (M5).

## 4. Coverage matrix

| Question (source) | File | Status |
|---|---|---|
| Deep dive on one project, 40+ minutes (pack s7, doc) | 04 | Merged: thin, see H5 |
| Most difficult task (pack) | 05 | Full |
| Your daily routine (pack) | 06 | Full (draft, all [CONFIRM]) |
| Agile process, estimate difficulty, story points, grooming (pack) | 07 | Full |
| Reasons for switching (pack) | 03 | Full (no real reason in sources) |
| Detailed past experience, resume discussion (pack) | 01, 04 | Full |
| Situational questions (pack) | 27 | Full (8 scenarios) |
| Why this company (pack) | 02 | Full |
| Productive under pressure (pack) | 08 | Full |
| Walk through a past project (pack) | 04 | Full |
| Doc: architecture, trade-offs, challenges, RCA, data, learning | 04, 13, 21 | Full |
| Doc: multithreading claim, deep follow-ups | 22 | Full |
| Doc: distributed systems claim, deep follow-ups | none | Missing: add 29 |
| Doc: scalability and performance in past work | 21 | Full |
| Doc: problem-solving approach, contribution to team projects | 05, 15, 20 | Full |
| Doc Dos: "It is okay to make mistakes; how you handle them" | 12 | Full |
| Doc Dos: "Tell the interviewer if you have seen the problem" | 00-start-here:46 | Merged (not behavioral; add one line to a new 34) |
| Doc: strict no-AI-tools policy; integrity | start-here:54 only | Missing: add 34 |
| Recruiter screen: background, motivation, logistics, level, "worked with multithreading?" (pack s1) | 01, 03, 22 | Merged: logistics missing, add 32 |
| Conflict with a teammate | 10 | Full |
| Disagree with manager | 11 | Full |
| Mistake or failure | 12 | Full |
| Production incident / RCA | 13 | Full |
| Ambiguity | 14 | Full |
| Ownership | 15 | Full (same story as 12, M4) |
| Feedback received and given | 16 | Full |
| Mentoring | 17 | Full |
| Learning fast | 18 | Full |
| Prioritizing | 19 | Full |
| Working across teams, influence without authority | 20 | Full |
| Performance win | 21 | Full |
| Career goals, 5 years | 23 | Full |
| Ideal team and culture, manager style | 24 | Full |
| Strengths and weaknesses | 25 | Full |
| Proudest work | 26 | Full |
| Questions for the interviewer | 28 | Full |
| Hardest bug you debugged, how you debug (the loop has a debugging round) | 13 (partly) | Missing: add 30 |
| Backup deep dive (a second 40-minute project) | 04:128 (one paragraph) | Missing: add 31 |
| Code review, testing, quality habits, on-call | 24:59, 16:56 (follow-ups only) | Merged: add 33 |
| Biggest technical trade-off or decision | 04, 10, 14 | Merged: no new file; add a "decision" row to 00-index |
| Customer focus, "went above and beyond" | 15, 26 | Merged |
| Initiative: a process you improved or proposed | PDF Q1 (Spring Cloud Config) deliberately dropped (00-index:84) | Missing by choice. Keep dropped unless she confirms. |

## 5. CONFIRM and GUESS table

"Settled by" names a source I opened. "No" means only Dharini can settle it. Counting every tag in `behavioral/[0-2]*.md` (about 115 tags), grouped by line:

| File:line | Claim | Settled? |
|---|---|---|
| 01:34 | Years of experience (3 to 4) | Partly. About 3 with internship, derived from `infor/01:7`, `superpe-mewt/00:3-7`, `rheem/00-overview.md:1`, `ragas-evaluation-gate.md:99` (L2) |
| 01:64, 03:60 | Reasons for leaving Infor and SuperPe | No. Dates only: Infor Jun 2021-May 2022, SuperPe May-Nov 2022 |
| 01:73-78 (name) | Dharini or Naga | No. Sources split (L3) |
| 02:27, 02:78 | Careers page vs manifesto wording of the I value | Yes. Careers lists Inclusion & Belonging; manifesto and Code of Conduct list Integrity (opened pages) |
| 02:63 | Which value is hardest | No |
| 02:66 [GUESS] | Team's onboarding plan | No. Ask the interviewer |
| 02:69 | What to say about other offers | No |
| 03:37,54,57,66,72 | Time at Amazon, dislikes, internal moves, compensation, true reason | No |
| 03:41 | A push reason | No |
| 04:69,130 | Which numbers are model values | Yes. `infor/01...:377` ShedLock, `:392`; batch/12 partitions/retention are model |
| 04:97 | ShedLock name | Yes, model only (H2) |
| 04:112 | Alerts you proposed | Partly. `infor/00-overview.md:139` says "[CONFIRM]" |
| 04:115 | Retention period and job | No. Model only |
| 04:130 item 4 | First version lost events | No. Model only (`infor/01...:187,745`) |
| 05:67 | Date gate passed again (Oct 2), 100-day streak, $1-2 | Yes. `ragas-evaluation-gate.md:70-76` |
| 06:25-71 [GUESS]/[CONFIRM] | Whole routine | No |
| 07:22 | Log pipeline day plan | No. Practice values (`superpe-mewt/00:95-120`) |
| 07:26,45,63 | Sprint length, story points | No |
| 07:54 | Docs-and-tests story | Yes, as a PDF-only story (PDF; not in prep files) |
| 08:37,66 | 900 to under 60, ₹8,000, late August | No. Practice values. "Late August" is in `03-...:440` (plan) |
| 09:22,69 | Dates, 600 GB, ₹, day counts, P99 query, tool name | No. Practice values (`superpe-mewt/00:95-120`) |
| 10:21,64 | P99 900 to 450, 10/50/everyone | No. Practice values (`02-onboarding:66,163`) |
| 10:62 | Feature-interaction story (Infor) | Partly. PDF only, not in the six-defect prep |
| 11:22,65 | Milestone story is the same project | No (M2). "Four weeks" is settled by PDF:255 |
| 11:53,59 | What data you showed; a real "committed" example | No |
| 12:36,67 | PDF numbers | No. Practice values |
| 12:50 | Customers saw broken PDFs | No. Source: manager and a senior engineer found it (`01-bank-statements:97`) |
| 12:63,65 | Backup stories | Yes. `dynamic-brd.md:48,60,159,559` |
| 13:52 | Why P90 | Partly. Source gives P90 and "2.5 times normal" (`federated...:248`); the reason is not given |
| 13:58 | Full cause of empty menu | No. Source: blocked requests only |
| 13:67 items 1,3 | Early October; "also serves the KB APIs" | Yes. `project-metadata/federated-kb/01-ingestion-pipeline-part-2.md:128`; `federated...:250` |
| 14:65 | Feature owners asked those questions | No |
| 15:22,36,65 | SuperPe numbers, what you handed over | No (H4) |
| 15:47 | Trade-off you made | No |
| 15:59 | Rheem runbook, replay, trained owner | Partly. Runbook and handoff doc: yes (`rheem/00-overview.md:138`). Replay and training: model only (M3) |
| 16:48,57,63 | Stronger "did not accept" example; example of giving feedback | No |
| 17:44,47,50,60 | What you taught; resistance; review style; handoff | No. Workshop: yes (`rheem/02...:48`) |
| 18:38 | Set producer settings explicitly | Partly. `infor/01...:493,879` (model) |
| 18:61,65,67 | What you learn now; MediStreamPACS numbers | No |
| 19:28,56,65 | Three defect types; QA regression; severity levels | Partly. `infor/00-overview.md:125-134` marks them [CONFIRM] |
| 20:64 | 4 to 1.5 day figure early data; device count; teams | Yes for the first. `rheem/00-overview.md:103` |
| 21:61,65,67 | Pool-size rule; Angular; who made HTTP call | No. `infor/04...:39,67` tags Angular [CONFIRM] |
| 22:26,71,73 | Rheem four workers and lease; Java thread tools | No. Model only |
| 23:20,38,49,61,67 | Career path, stay length | No |
| 24:48,51,66 | Manager style; a team you did not enjoy | No |
| 25:60,75 | Real manager feedback; 85% and 19 days | 85% yes (`rheem/00-overview.md:95`); 19 days no (practice) |
| 26:66 | Rheem numbers; handoff | Numbers yes (safe layer). Handoff partly (M3) |
| 27:99 | Proofs true; scenario 7 PDF-only | Partly. Proof stories match their files; scenario 7 is PDF-only |
| 28:38 [GUESS], :80 | Rubrik has a concurrency test practice; which interviewer | No |

Untagged claims that should be tagged: 22:25, 22:40, 04:33 (lock), 04:121 (five times), 06:44, 01:64 ("planned"), 11:26 (Excel mismatch).

## 6. Add list (manifest-style names, owner BEH)

| File | Why | Build from |
|---|---|---|
| `behavioral/29-your-distributed-systems-experience.md` | The doc warns about "multithreading or distributed systems". Only threads have a file. Be honest: no consensus or replication written; real work is Kafka outbox, idempotent consumers, SNS/SQS async, DLQs, log pipeline. | `infor/01-...`, `superpe-mewt/02`, `03`, `00-index` story map; pack s6 vocabulary |
| `behavioral/30-hardest-bug-you-debugged.md` | The loop has a debugging round; HM asks "hardest bug". | Duplicate penny drops (08), alarms that never fired (13), red gate (05), DST defect (19), plus a 5-step method for concurrent code |
| `behavioral/31-deep-dive-backup-rheem-sync-service.md` | 04:128 gives the backup deep dive one paragraph. A second project for 40 minutes needs about 15 questions. | `rheem/01-jenkins-jama-sync-service.md` SAFE MODE (lines 13-131); mark model questions [CONFIRM] |
| `behavioral/32-recruiter-screen-and-logistics.md` | Pack s1 stage 0: background, motivation, logistics, level, "have you worked with multithreading?", loop preview. | 01, 03, 22; notice period, location (Bangalore), start date, compensation, other offers: all [CONFIRM] |
| `behavioral/33-quality-testing-and-code-review-habits.md` | Only follow-ups today. Common HM question: "How do you make sure your code is correct?" | 04 Q14, 19 (failing test first), 12 (second reviewer), 13 (alarms), `ragas-evaluation-gate.md:443` |
| `behavioral/34-ai-tools-and-integrity.md` | Rubrik doc: strict AI policy, "tell the interviewer if you have seen the problem", permanent disqualification. Modern HM question: "How do you use AI tools?" She built an LLM-judge gate, so she will be asked. | Doc Dos 4 and Don'ts 3; 05; `ragas-evaluation-gate.md`; all [CONFIRM] for personal usage |
| `behavioral/35-deep-dive-outbox-extra-questions.md` (or add Q16-Q30 to 04) | H5. | `infor/01-spring-cloud-kafka-outbox.md` B5, B6, N5, N6, `:205`, `:914`, `:879` |

Build order if time is short: 35 (or the 04 fix), 29, 31, 30, 32, 33, 34.

## 7. Index rows the index owner must add or change

`behavioral/00-index.md`:

1. Line 5 and the title: "These 28 files" becomes the new count. Update the shape list to note that 28 has no STAR (L5).
2. Section 1 table (after row 28): add rows for 29 to 35 as above. If the add list is accepted: `29 your-distributed-systems-experience`, `30 hardest-bug-you-debugged`, `31 deep-dive-backup-rheem-sync-service`, `32 recruiter-screen-and-logistics`, `33 quality-testing-and-code-review-habits`, `34 ai-tools-and-integrity`, `35 deep-dive-outbox-extra-questions`.
3. Section 1 row 04: "The 40-minute project deep dive (Kafka outbox, 15 questions)" becomes "(Kafka outbox, 30 questions; extra in 35)" after the fix.
4. Section 2 story map: change row "Bank statement PDFs": Lead 12, "Also used in" 06, 07, 16, 21, 25 (15 moves to backup). Change row "Jenkins-to-Jama sync service": Lead 26 and **15**, also 04 (backup), 25, 31. Row "Kafka outbox": also 03? no; add 25 and 35. Row "Log pipeline": add 24, 26. Row "Credit check": add 02, 24. Row "Two-phase plan": add note "PDF mentions Excel MVP (M2)".
5. Section 3 conflicts table: add row "Rheem two-week story: PDF says MVP with Excel and phase 2 'improved UI'; prep files say Spring Boot service, event-driven | used PDF wording, tagged CONFIRM".
6. Section 4 [CONFIRM] list: add under Infor 04: "the scheduler lock (also in 22)"; under Infor 04: "the 'five times peak' was removed"; under Rheem 15 and 17: "replay command and training the owner". Replace the 02 line "I could not open the 'About Rubrik' PDF" with the M10 wording. Add to "About you": "01: years are about 3 with the internship [CONFIRM]".
7. Section 5 Safety notes: add "Terms removed: Sev-3, weblab (M7)". Public links list: add "Careers, Manifesto and Code of Conduct were re-opened by RV-9 on 2026-12-07: all quoted claims match."

`00-start-here.md` (owner BEH):

1. Line 13: "28 question files" becomes the new count.
2. Line 29 (System design row): M9 wording.
3. Line 129 (honesty rule 2): H4 wording.
4. Section 7 week 2: add "Read the OSTEP concurrency chapters" (doc says Read OSTEP).
5. Section 7 week 4: change "read 01 to 04, 22, 26 first" to "read 01 to 04, 22, 26, 29 first".
6. Recheck links to `M01`, `E01`, `E02` after the SQ owners finish.

## 8. What I did not check

I did not re-verify numbers against live systems. I did not read all 90 KB of `rheem/01` or all 124 KB of `infor/01`; I read the SAFE layers and grepped the model layers for each claim in these files. `08:33` "24-hour TTL" sits in a truncated source line (`superpe-mewt/03-...:440`); only the nearby line at `:338` (Firehose 24 hours) was seen. I did not open the Rubrik pages linked from the interview doc. No second pass was done.
