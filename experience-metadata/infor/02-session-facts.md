# Infor: Session facts

Sources: session infor.md (2026-11-05 to 2026-11-08), session portfolio.md (2026-11-09), memory history notes 2026-11-05, prep files in interview-prep/infor/. Labels: [you said], [prep], [public].

## 1. Confirmed by the user

The user never answered any of the prep's [CONFIRM] questions in a chat. The session text shows two user messages for Infor and none that confirm story details. The only [you said] facts are these:

| Date and session | Fact | Label |
|---|---|---|
| 2026-11-05, infor.md | Company: Infor (India) Pvt. Ltd, Hyderabad, India | [you said] |
| 2026-11-05, infor.md | Title: Associate Software Engineer | [you said] |
| 2026-11-05, infor.md | Dates: Jun 2021 - May 2022 | [you said] |
| 2026-11-05, infor.md | Bullet 1 text (Spring Boot microservices, Eureka, Spring Cloud Config, API gateway routing, Kafka transactional outbox, 5 distributed services, outages) | [you said] |
| 2026-11-05, infor.md | Bullet 2 text (LFSO module, 6 critical scheduling/forecasting defects, WFM, Fortune 500 client, JUnit coverage +30%, regression failures -40%) | [you said] |
| 2026-11-05, infor.md | Bullet 3 text (RESTful APIs for ERP integration, Spring Boot, Jenkins CI/CD, manual release effort -50% per sprint, automated regression on every merge) | [you said] |
| 2026-11-05, infor.md | Bullet 4 text (frontend performance, web workers for concurrent API calls, eliminating UI blocking, data-heavy dashboard views) | [you said] |
| 2026-11-05, infor.md | Product context you pasted: Infor is a multinational enterprise software company (cloud and on-premises, industry-specific); Infor WFM is AI-powered, with demand-driven scheduling, time and attendance, labor forecasting and planning, compliance management, employee self-service (Infor Go). Link: Infor WFM product page. | [you said] |
| 2026-11-05, infor.md | Your instructions: speak in simple intermediate English as an interview speech; use STAR plus lesson learned; cover all question types (technical, team, requirements, data, deadline); another agent reviews recursively; add an extra section for technical notes, architecture decisions and trade-offs; use the best possible metrics to quantify the work; you gave freedom to update the bullet points and build the story around the new ones; make one MD file per bullet. | [you said] |
| 2026-11-08, infor.md | You asked for a short summary for an SDE 2 / mid-level full-stack role (4+ years, event-driven, scalable, AI) and whether to mention Amazon in the summary. The assistant answered: yes, name Amazon; "4 years" is fair rounding but "4+" is not true yet. | [you said] (the question) + [prep] (the answer) |
| 2026-11-09, portfolio.md | You asked to update your GitHub portfolio site using the pinned chats, and later gave a one-page resume PDF with "simpler SuperPe/Infor wording and new numbers"; the site was updated to that wording. The Infor text in the PDF is not in the session. | [you said] (request) + [prep] (summary) |

Memory: the 2026-11-05 history note repeats the request and says "All numbers are still a made-up model until confirmed." [prep] projects.md has no Infor section. Not found.

## 2. Corrections made during prep (wrong, then right)

All from the assistant and reviewer agents, not from you. [prep]

| Topic | Was | Became | Why |
|---|---|---|---|
| Bullet 1 verb | "Architected" | "Engineered" | An associate rarely architects; interviewer will ask to defend the whole system |
| Bullet 1 claim | "guaranteeing reliable event delivery" | "losing 0 of ~45K events in a 15-minute Kafka outage drill" | Absolutes are hard to defend; the pattern is at-least-once |
| Bullet 1 count | "5 microservices with outbox" | "a 5-service event flow"; only 3 publish, so only 3 have an outbox | Accuracy |
| Bullet 1 retry design | Per-row retry time; `SKIP LOCKED`; Postgres advisory lock | Relay-wide pause from the oldest row; ShedLock + fenced SENT update | Per-row retry lets newer rows overtake; SKIP LOCKED breaks order; session advisory lock leaks on a pooled connection |
| Bullet 1 relay | Producer defaults and open transaction during send | Relay-only producer with short timeouts, probe first record, no open transaction | A batch could stall for hours |
| Bullet 1 push timeouts | Not retryable and sent to DLT | Handled in the listener as UNKNOWN, not retried, no DLT | A DLT replay could push again |
| Bullet 1 Eureka timing | 3-4 minutes | 245 s to about 335 s, "up to about 5-6 min" | Wrong arithmetic |
| Bullet 1 count check | "Each consumer saw all ~45K" | Count per consumer, only the event types it reads | Subscriptions differ; payroll-sync reads none of the billboard types |
| Bullet 2 coverage | "coverage by 30%" | "from 42% to 72%" (percentage points) | "By 30%" is unclear (points or relative) |
| Bullet 2 metric | "regression failures" | "regression defects" | "Failures" could mean failed test runs |
| Bullet 2 label | "LFSO Module:" | dropped | Repeats the bullet |
| Bullet 2 LFSO name | "labor staffing and schedule optimization" (one Infor brief) | "Labor Forecasting and Schedule Optimization" | Infor docs name |
| Bullet 2 D1 cause | DST bug would break every day | Breaks only on change days: offset read once at midnight, applied to 96 steps | Reviewer found the logic broke every day |
| Bullet 2 D5 query | Stopped at "ends before week start" | Start < week start and end >= week start - min rest | Missed a Saturday 6 p.m.-2 a.m. shift |
| Bullet 2 deadline | D1 chain with a 4 a.m. business day start | Midnight day start for the 24-hour stores (model); 4 a.m. case explained separately | Deadline story broke |
| Bullet 2 Chicago notice | single value | 10 days from July 2020, 14 days from July 1, 2022 | Checked against two law-firm sources |
| Bullet 3 wording | "deployed via Jenkins CI/CD" | dropped; "automated 180 API regression tests on every merge" | Jenkins deployed to QA; production was DevOps |
| Bullet 3 release split | manual Postman 8 h | 7 h; both sides have the 1-hour DevOps handoff; 16 to 8 h | Totals must match |
| Bullet 3 authorship | You designed the async jobs and wrote all tests | Tech lead designed job, lease and export flow; you implemented; you wrote about 130 of 180 tests | Ownership honesty |
| Bullet 3 Jenkinsfile | Build output lost between stages; one jar not built | Maven `app` + `api-tests` modules; stash the jar; git-commit-id plugin with `abbrevLength` 12 | Round 1 and 2 reviews |
| Bullet 3 import | One bad row fails the whole batch | Two-pass worker: check pass, then write pass; `FAILED` means nothing saved | Review |
| Bullet 3 export | First GET creates the export | `POST /v1/timecard-exports` creates it; GET only reads | GET must be safe |
| Bullet 3 corrections | Could not move hours to another pay code | Day-level `timecardId` with `version`, CORRECTION and VOID | Review |
| Bullet 4 wording | "web workers for concurrent API calls" | "moving fetch, parse and aggregation ... into a Web Worker pool" | API calls are already asynchronous; CPU work blocks |
| Bullet 4 wording | "eliminating UI blocking" | "cutting main-thread blocking from ~3 s to ~150 ms" | Absolute word replaced by a number |
| Bullet 4 row math | about 215K rows | about 215K slots, about 430K JSON rows, 8 calls of about 54K rows each | Slots and rows are different |
| Bullet 4 measurement | 6.5 s to 2.8 s measured with DevTools throttling | Measured unthrottled on a 4-core office laptop | DevTools throttling does not slow worker threads |
| Bullet 4 claim | "Page Unresponsive" at about 2 s | Removed | Hang dialog needs a longer freeze |
| Bullet 4 cancel | Cancel never acknowledged | `AbortController` + `cancelled` ack; queued groups dropped | Review |
| Cross-file | Release time split and numbers disagreed | One numbers model in overview section 5 | Auditor |
| Cross-file | "0 lost" per all consumers | Per consumer by event types it reads | Auditor |

Review rounds [prep]: round 1 found 48 serious issues, round 2 found 17, round 3 found 0; all four files ended READY (01: 109 questions, 02: 151, 03: 128, 04: 144, after cuts). "Ready" means the reviewers found no more errors in the model; it does not mean you confirmed the facts.

## 3. Ownership facts (from prep; none confirmed by you)

| Bullet | You owned | Others owned | Label |
|---|---|---|---|
| 1 | Outbox starter (table, relay, publish logic), consumer helper, notification consumer, gateway routes and config for the billboard and notification services, outage drills and count check, runbook; you proposed backlog-age and DLT alerts | Senior engineer: overall design and topics; teammates: other services; platform team: Kafka, Eureka, Config Server, Gateway | [prep] |
| 2 | Reproduce, root cause, fix and tests for all 6; test-data builders; coverage work; first draft of the review checklist; short time-handling page | Senior engineer reviewed; QA verified; Support talked to the client; release team shipped | [prep] |
| 3 | Code for 5 resources; job service and import worker for your resources (to the tech lead's design); error format; OpenAPI docs; about 130 of 180 API tests; API test project; Jenkinsfile stages | Tech lead + integration architect: API contract and async-job/export design; DevOps: Jenkins servers and production; QA: about 50 tests | [prep] |
| 4 | Profiling, worker pool, transforms, typed-array transfer, cancel logic, tests | UX: design; API team: APIs; QA: performance checks; senior engineer reviewed | [prep] |

Safe line [prep]: "A senior engineer led the design, and I owned the ___ part." Never "I architected it."

## 4. Numbers (all from the prep's numbers model; none confirmed)

| Number | Value | Label |
|---|---|---|
| Bullet 1 | 5 services (3 publish, 4 consume); 8 event types; peak about 10 events/s; drill load about 50 events/s; 0 of about 45K lost in a 15-minute drill; first version lost about 39K (87%); consumer down 60 min: about 180K waited, about 8 min catch-up; relay killed: about 300 duplicates skipped; about 1.2 s p95 delay; 7-day cleanup | [prep] |
| Bullet 2 | 6 defects (2 Sev 1, 4 Sev 2); about 6 working days median; about 140 tests; line coverage 42% to 72%; regression defects about 10 to about 6 per release (-40%); about 1,100 stores; 96 / 92 / 100 intervals; 672 / 668 / 676 per week | [prep]; the 6 and the 40% appear in your bullet [you said] |
| Bullet 3 | 5 resources, 12 endpoints; batch cap 10,000 rows; about 450 unit + about 180 API tests (about 130 you, about 50 QA); about 15 min per run; about 25 merges per sprint; 16 to 8 person-hours (-50%); about 50K employees; about 1.5M volume rows per week; about 700K timecard-day rows per period | [prep]; "50%" appears in your bullet [you said] |
| Bullet 4 | about 215K slots; about 645K (about 650K) values; 8 calls; about 54K rows per call; about 430K rows; about 18 MB JSON; about 2 MB gzipped; blocking about 3 s to about 150 ms (-95%); longest task about 1.9 s to about 80 ms; usable about 6.5 s to about 2.8 s; pool min(cores - 1, 4) | [prep] |
| Total experience | Infor 12 months of about 44 months total across Infor, SuperPe, Rheem, Amazon (Amazon start about Apr 2025 was a guess) | [prep] |

Numbers marked "safe to say" in the prep (overview section 0.3): 0 of about 45K in the drill; 3 drills; about a second delay; 5 services (3 publish); 6 defects; 96 blocks a day (92 or 100 on time-change days); 42% to 72%; -40% (team number); 5 resources (12 endpoints if pushed); 180 tests; -50% (16 to 8 hours if pushed); about 650K values; about 3 s to about 150 ms.

## 5. Open questions still unanswered

No later session answered any of these. The 2026-11-08 and 2026-11-09 sessions did not touch them. They are the "[CONFIRM]" items in the prep files.

### General (overview)

| # | Question |
|---|---|
| G1 | Who was the client, how many stores, and was it retail? (Prep models a Fortune 500 US retailer, about 1,100 stores. Safe default: "a large US retail client".) |
| G2 | Which Infor office did you sit in, or were you remote? |
| G3 | Why did you leave in May 2022 (for example a master's degree)? |
| G4 | Team size, roles, tools (JIRA, Confluence, SonarQube), sprint length (model: 2 weeks) |
| G5 | Did the stack really use Eureka, Config Server, Kafka, Gateway, Jenkins, Angular? If different (Consul, RabbitMQ), swap the words. |
| G6 | What was in the resume PDF's Infor bullets (2026-11-09)? |

### Bullet 1 (outbox)

| # | Question |
|---|---|
| 1.1 | Versions: Spring Boot 2.5 or 2.6, Spring Cloud 2020.0 or 2021.0, Spring Kafka 2.7 or 2.8, Kafka broker and client |
| 1.2 | Database: PostgreSQL (model) or other |
| 1.3 | Relay lock: ShedLock? Fenced SENT update? Own producer with short timeouts? |
| 1.4 | Kafka setup: brokers, replication factor, min.insync.replicas, partitions (model 12), retention, TLS/SASL, ACLs |
| 1.5 | Where services ran (Docker on EC2?), why Eureka, secret store, Spring Cloud Bus, company API gateway in front? |
| 1.6 | Did the first version (send after save) exist, and was its loss found in a drill? If not, drop the 39K story |
| 1.7 | How drills ran (network block or stopped brokers; push provider stub; Testcontainers pause or Toxiproxy); real drill numbers; peak and pilot size |
| 1.8 | How schedule sync handled a core API outage; which external systems took idempotency keys; push provider |
| 1.9 | Contract tests: v1 or later? Alert thresholds; did you propose the alerts? |
| 1.10 | DB replication sync or async; Kafka retention vs `processed_event` retention |
| 1.11 | Pilot date; did it reach production after you left? |
| 1.12 | Did the "two relays out of order" lesson really happen? How a late premium-pay line reached payroll |

### Bullet 2 (LFSO)

| # | Question |
|---|---|
| 2.1 | Your real six defects (if different, swap them in and keep symptom/root cause/fix/test/proof) |
| 2.2 | Real severity split (2 Sev 1, 4 Sev 2?) |
| 2.3 | Client size (about 1,100 stores? 8 departments? 2 drivers?) |
| 2.4 | Did the client move to a newer WFM release in mid-2021? |
| 2.5 | D1 in the new builder for 24-hour stores? day start midnight? |
| 2.6 | D2: first year of the automatic holiday lift? |
| 2.7 | D5: why it showed in 2021; rest config per org unit |
| 2.8 | Real ticket order and months; deadline chain dates; maintenance window; freeze dates |
| 2.9 | How you proved other clients were unaffected |
| 2.10 | Real coverage numbers, packages, line vs branch; real test count; how legacy statics were handled |
| 2.11 | Real regression numbers and releases |
| 2.12 | Build tool (Maven, Gradle, Ant); SonarQube gate |
| 2.13 | How client data reached you (masked snapshot); did you talk to the client directly |
| 2.14 | Week start (Sunday?), rounding threshold, mistake story, disagreement story |
| 2.15 | Did you write the time-handling page and checklist? Did any of the six come back? |

### Bullet 3 (ERP APIs and Jenkins)

| # | Question |
|---|---|
| 3.1 | Was the client ERP or payroll an Infor product? Which gateway (ION API Gateway or other)? Who checked the JWT? Scopes vs roles? Rate limits? |
| 3.2 | Real resources and endpoint count; was there a timecard acknowledgement; POST or GET to create export |
| 3.3 | Database (Oracle, SQL Server, PostgreSQL); batch cap; idempotency key lifetime; failure cap; lease length |
| 3.4 | QA deploy method (script, Helm, Ansible); image registry; failure channel; staging approval step |
| 3.5 | Real release-checklist lines and hours; real test counts and run time; merges per sprint |
| 3.6 | PII in employee data; client payroll cutoff; overnight rule; how late corrections were handled |
| 3.7 | Was the old file path kept as a pilot fallback? Pilot date; holiday freeze dates |
| 3.8 | Tools: JIRA, Confluence, SonarQube edition, monitoring; JaCoCo threshold |
| 3.9 | How many of the 180 tests you wrote (model 130); who designed the job and export flow |
| 3.10 | Was one RUNNING job per tenant and type enforced in the database? One open export per tenant? Premium-pay approval |
| 3.11 | When the build started (late August?) and when the first by-hand release went out |

### Bullet 4 (Web Workers)

| # | Question |
|---|---|
| 4.1 | Was it Angular at all? Which version? Infor Design System? Which grid and `virtualized`? |
| 4.2 | Real dashboard name and users; what a grid row was; SVG or canvas charts |
| 4.3 | How many API calls, what they returned, row shape, timestamp format |
| 4.4 | Who fetched: the worker, or HttpClient with ArrayBuffer transfer? (The SAFE wording "got its data" works for both.) |
| 4.5 | Auth: HttpOnly cookie or bearer token; 401 and refresh handling |
| 4.6 | Where each store's time zone and week start came from; how the grid showed 23 or 25 hour days |
| 4.7 | Real measured numbers; was the 6.5 s to 2.8 s run unthrottled on a 4-core laptop? |
| 4.8 | Pool size rule and group size; partial results on failure; settings flag; who added accessibility parts |
| 4.9 | Supported browsers, CSP, employee-level data, test tools and tolerance |
| 4.10 | Who raised the problem; how long it took (about six weeks?); did it ship to production; was it your first frontend task |

## 6. Session log

| Date | Asked | Produced |
|---|---|---|
| 2026-11-05 18:18 | You pasted four Infor resume bullets and the company context; asked for STAR speech with lesson learned, all question types, recursive agent review, one MD file per bullet, and freedom to reword the bullets | Assistant researched Infor (Workbrain roots, LFSO, ION, Concierge, Infor Design System, Hyderabad office, Fair Workweek laws), wrote 00-overview.md as the single source of numbers, wrote a brief per bullet, started four writer agents |
| 2026-11-05 19:07-19:26 | (no new user message) | File 01 (82 KB, 109 questions), 02 (77 KB, 109), 03 (81 KB, 107) written; overview patched after each writer's flags (drill counts, 8-minute catch-up, services named, LFSO name, Chicago rule, API size, release-hours split) |
| 2026-11-05 19:30-19:45 | | File 04 written (70 KB, 100). Round 1 review: 4 interviewers + 1 cross-file auditor; overview fixed (DST release story, deadline, API test authorship, load time) |
| 2026-11-05 19:46-19:58 | | Fresh fixer agents applied round 1 (writers could not be resumed); each file got group P; sizes 111, 102, 112, 94 KB |
| 2026-11-05 20:06-20:27 | | Round 2 reviews; overview fixed (ownership, numbers you can say, new safe answers, timeline, data counts) |
| 2026-11-05 20:34-20:38 | | Round 2 fixes; each file got group R |
| 2026-11-05 20:37-20:51 | | Round 3 final verifiers; all four files READY |
| 2026-11-05 22:09 | (turn interrupted by network errors) | Final summary re-sent: file table, four new bullets, before/after table, review rounds (48, 17, 0 serious issues), big guesses to check, next steps |
| 2026-11-08 03:18 | Short summary for SDE 2 / mid-level, full ownership, event-driven, scalable, AI; whether to mention Amazon | 4-line and 2-line summaries; years table (Infor 12 months; total 44 months); advice to name Amazon |
| 2026-11-09 | (portfolio.md) update GitHub portfolio from pinned chats; later a resume PDF | Portfolio redesign; Rheem, SuperPe, Infor bullets set to the resume PDF wording; no Amazon-internal names. Infor text not in the session. |
