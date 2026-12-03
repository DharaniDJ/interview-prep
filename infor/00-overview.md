# Infor (Jun 2021 – May 2022): Overview for All Four Bullets

Speaker: Dharani Chinta, Associate Software Engineer, Infor (India) Pvt. Ltd, Hyderabad, India.

Files:

| File | Bullet |
|---|---|
| `01-spring-cloud-kafka-outbox.md` | Spring Cloud microservices and the Kafka transactional outbox |
| `02-lfso-defects.md` | Six critical forecasting and scheduling defects in the WFM LFSO module |
| `03-erp-rest-apis-jenkins.md` | REST APIs for ERP and payroll integration, with Jenkins CI/CD |
| `04-web-workers-dashboard.md` | Web Workers for the data-heavy labor dashboard |

**Important.** I have no access to Infor's internal systems. So:

- Product facts (Infor WFM, LFSO, ION, Infor Concierge, the Infor Design System) come from public pages. They are listed in section 8.
- Tool facts (Spring Cloud, Kafka, Jenkins, JaCoCo, Web Workers) come from the tools' official docs. Each bullet file lists its own.
- Service and class names marked *(made up)* are examples. Use your real names if you remember them.
- Every number is a **model**: one consistent set of numbers that fit together. Until you confirm them, say only the numbers in section 0.3. When you have real numbers, change them in section 5 first, so all files stay the same.
- Items marked **[CONFIRM]** need your answer. Each file has its own list in section 8.
- Never name the client. Never share Infor-confidential details in an interview.

---

## 0. SAFE MODE: what to say before you confirm anything

You have not confirmed the [CONFIRM] items yet. So in the room, use only the SAFE MODE parts:
this section, and the "SAFE MODE" section at the top of files 01–04.
Everything else is background, to help you understand and answer follow-ups at the design level.

### 0.1 Rules for the room

1. Say the resume number, then how it was measured. Then stop.
2. Give before and after only as rough words ("the page froze for a few seconds", "most of a day every sprint").
3. Give only the numbers in section 0.3. For any other count, say:
   "I don't want to give you a number I can't back up. Here is how we measured it, and what changed."
4. No names (people or client), no exact dates you don't remember, no incident stories you don't remember.
   Use a design reason instead of an event.
5. Say "I" for your part and "we" for the team's part (see section 0.5).
6. You were an associate. Never say "I architected the system". Say "a senior engineer led the design, and I owned the ___ part".
7. Don't know? Say: "I don't remember that detail exactly. What I do know is ___." It beats a guess.
8. Go one level deeper than the question, not three.

### 0.2 Resume bullets with numbers (use these)

Each fits in about two resume lines. Verbs come from your action-verbs list.

1. *Engineered a Kafka transactional outbox for a 5-service Spring Boot event flow (Eureka discovery, Spring Cloud Config, Gateway routing), losing 0 of ~45K events in a 15-minute Kafka outage drill.*
2. *Resolved 6 critical forecasting and scheduling defects in Infor WFM's LFSO module for a Fortune 500 retailer, raising JUnit line coverage from 42% to 72% and cutting regression defects by 40%.*
3. *Developed Spring Boot REST APIs linking Infor WFM to client ERP and payroll systems, and automated 180 API regression tests on every merge in Jenkins, halving manual release effort per sprint.*
4. *Overhauled dashboard data loading by moving fetch, parse and aggregation of ~650K labor values into a Web Worker pool, cutting main-thread blocking from ~3 s to ~150 ms.*

Why each one changed from your original: section 6.

**Weightage (how much each bullet counts):**

| Bullet | Share of the year | Interview weight | Your ownership | Lead with it? |
|---|---|---|---|---|
| 1. Outbox + Spring Cloud | ~30% (Feb–May 2022) | **High** for backend and distributed-systems roles | The outbox starter, the relay, the consumer helper, the notification consumer, gateway routes and config for the billboard and notification services, the outage drills and the outbox runbook were yours. The services were a team effort. | Lead for backend roles |
| 2. LFSO defects | ~30% (Jul–Nov 2021) | **High** for general software roles | Root cause, fix and tests for all 6, the test-data builders, the coverage work and the first draft of the review checklist were yours, with senior review | Lead for general roles |
| 3. ERP APIs + Jenkins | ~25% (late Aug–Dec 2021) | Medium | The code for the 5 resources, the job service and import worker for your resources (built to the tech lead's design), the error format, the docs, most of the API tests, the API test project and the Jenkinsfile stages were yours. Jenkins servers and prod deploys belonged to DevOps. | Mention as follow-on |
| 4. Web Workers | ~15% (Dec 2021–Jan 2022) | Medium (high for frontend roles) | Profiling, the worker pool, data transforms, typed-array transfer, cancel logic and tests were yours; a senior engineer reviewed | Mention; lead for frontend roles |

Shares are effort, not calendar months. Bullets 2 and 3 overlapped in Sep–Nov.

**Weightage of each number (how hard it is to defend):**

| Number | Bullet | Strength | Why |
|---|---|---|---|
| 0 of ~45K events lost in a 15-min drill | 1 | **Strong** | Counted rows: events written to the outbox vs. each consumer's processed events of the types it reads, same drill |
| 5 services | 1 | **Strong** | The design diagram; easy to recall |
| 6 critical defects | 2 | **Strong** | Tickets assigned to you |
| 42% → 72% line coverage | 2 | Medium | JaCoCo report on the same LFSO packages, before and after |
| −40% regression defects | 2 | **Weakest** | Team number across releases; many causes |
| 180 API tests on every merge | 3 | **Strong** | The Jenkins test report |
| −50% manual release effort | 3 | Medium | Release-checklist time log, 3 sprints before and 3 after; a small sample |
| ~650K values | 4 | Medium | Simple arithmetic (section 5, N20) |
| ~3 s → ~150 ms blocking | 4 | **Strong** | Chrome DevTools and the Long Tasks API, same test data, median of 5 runs |

If you must cut a number to shorten a bullet, cut the weakest one first.

**No-number fallback** (if you decide you can't defend a number):

1. *...adding a Kafka transactional outbox so no events were lost when Kafka went down in our outage tests.*
2. *...and expanded JUnit coverage of the forecast and schedule-rule code, which reduced regression defects.*
3. *...with Jenkins running API regression tests on every merge, which cut manual release work.*
4. *...so data-heavy dashboards no longer froze while loading.*

### 0.3 The numbers to say

Say "about" before each one. Then say how it was measured. Then stop.

| Claim | Say it like this | If they push |
|---|---|---|
| 0 lost (bullet 1) | "In a 15-minute Kafka outage drill, we lost zero of about 45,000 events." | "We counted rows. Events written to the outbox, and for each consumer, the events of the types it reads. They matched. The notification service reads all billboard events, so it saw all of them. The design is at-least-once, so a few duplicates can arrive. The consumers skip them." |
| 3 drills (bullet 1) | "We ran three drills in staging: Kafka down for 15 minutes, a consumer down for an hour, and the relay killed in the middle of a batch." | "Each drill ran under load, at about 5 times our expected peak. Then we compared the counts. During the Kafka drill, the billboard kept taking requests." |
| About a second (bullet 1) | "The cost is a small delay, about a second from save to Kafka." | "The relay checks every half second. At the 95th percentile it was about 1.2 seconds. Notifications and compliance records only need seconds." |
| 5 services (bullet 1) | "Five services passed events through Kafka. Three of them publish events, so those three use the outbox." | "The shift billboard, schedule sync, notifications, compliance and payroll sync. Eureka, the Config Server and the Gateway are platform parts. I don't count them." |
| 6 defects (bullet 2) | "Six critical defects from a large US retail client." | "For example, a daylight-saving bug, a holiday bug and a rest-between-shifts bug. They were in the client's top two severity levels." **[CONFIRM these three types. If yours differ, change them here first.]** |
| 96 blocks a day (bullet 2) | "A normal day has 96 fifteen-minute blocks." | "A spring time-change day has 92, and a fall one has 100. A normal week has 672. That is public arithmetic, not an Infor detail." |
| 42% → 72% (bullet 2) | "Line coverage of the forecast and rule code went from about 42% to about 72%." | "JaCoCo, on the same packages, before and after. I added about 140 JUnit tests." |
| −40% (bullet 2) | "Regression defects in LFSO dropped about 40% over the next two releases." | "About 10 per release, down to about 6. It is a team number. My tests were one reason." |
| 5 resources (bullet 3) | "Five resources: employees, org units, volume drivers, timecards and import jobs." | "Twelve endpoints in total. Big uploads were async: the caller gets a job ID back and checks it later." |
| 180 tests (bullet 3) | "About 180 API tests ran on every merge." | "REST Assured tests, against a fresh deploy in the QA environment. About 15 minutes per run. I wrote most of them, and QA wrote the rest." |
| −50% (bullet 3) | "Manual release work per sprint dropped by about half." | "About 16 person-hours, down to about 8. We logged the release checklist time for 3 sprints before and 3 after." |
| ~650K values (bullet 4) | "The district view processed about 650,000 numbers." | "40 stores, 8 departments, 7 days of 15-minute intervals, and 3 series: forecast, scheduled and actual." |
| ~3 s → ~150 ms (bullet 4) | "Main-thread blocking dropped from about 3 seconds to about 150 milliseconds." | "Chrome DevTools and the Long Tasks API. Same 40-store test data, CPU slowed 4 times, median of 5 runs. A long task is main-thread work of 50 ms or more. We added up the part over 50 ms." |

Other numbers in files 01–04 (drill B and C counts, latency in milliseconds, row counts, megabytes, hour breakdowns) are background. Don't say them unless you have confirmed them.

### 0.4 Safe default for each open [CONFIRM] item

| Open item | Safe default to say |
|---|---|
| Did the outbox reach production? | "It passed outage drills in staging and ran in the pilot. The wider rollout was after I left." |
| Did your team really use Eureka, Config Server and Kafka? | Say the tools you used. If they were different (for example Consul or RabbitMQ), swap the words. The design answers stay the same. |
| Who was the client? | "A large US retail client. I can't name them." |
| How many stores? | "A large retail chain." Say "over a thousand stores" only if you confirm it. |
| A production event loss before the outbox? | Don't tell one. Give the design reason: "Saving to the database and sending to Kafka are two separate writes. If one fails, they disagree." |
| Exact release dates | "About two releases before, and two after." |
| Who designed the services? | "A senior engineer led the overall design. I owned the outbox, the consumer helper, the notification consumer, some gateway routes and config, and the drills." |
| Why not change data capture (bullet 1)? | "It needs Kafka Connect and database log access, which we didn't have set up for this. Polling was simple and fast enough." |
| Which six defects (bullet 2)? | "Mostly time and calendar edge cases in forecasting and scheduling rules." Name specific ones only from the 0.3 row, after you confirm it. |
| Did you use the client's data (bullet 2)? | "I reproduced each problem with the client's setup, locally or in QA." Don't describe how the data was copied or masked unless you remember. |
| How did you protect other clients (bullet 2)? | "The fixes were in shared code, so the new tests protect every client." Add "Each patch went through QA's regression testing" only if you confirm it. |
| Which code-quality tool (bullet 3)? | "A code-quality check ran in the pipeline. If it failed, the build stopped." Say "SonarQube" only if you remember it. |
| Did the worker call the APIs itself (bullet 4)? | "Each worker took a group of stores, got its data, parsed it and did the math." Say who made the HTTP call only if you remember. |
| Which ERP or payroll? | "The client's ERP and payroll systems." Don't name a vendor. |
| How were the APIs exposed? | "Through the company's API gateway, with OAuth 2.0 tokens." Say "ION API Gateway" only if you remember it. |
| Browser support for Web Workers | "We supported current Chrome and Edge. Workers run in both." |
| Was it remote? | "Most of my first months were remote." Only if true. |
| Why not change the dashboard API (bullet 4)? | "The API belonged to another team, and their release was already planned. A server-side summary is the right long-term fix, so I wrote it up as a follow-up." |
| Why did the regression defects drop (bullet 2)? | "More tests, and a review checklist for time zones, holidays and edge cases. It is a team number, so I don't claim all of it." Don't say "we started running tests on every pull request" unless you confirm it. |

### 0.5 Who did what (safe split)

| Part | You | Others |
|---|---|---|
| 1. Outbox + services | The outbox starter (table, relay, publish logic), the idempotent consumer helper, the notification consumer, gateway routes and config for the billboard and notification services, the outage drill scripts and the count check, and the outbox runbook. You proposed the backlog-age and dead-letter alerts **[CONFIRM]**. | A senior engineer: overall design and topics. Teammates: the other services. Platform team: Kafka, Eureka, Config Server |
| 2. LFSO defects | Reproduce, find the root cause, fix and test all 6; test-data builders; coverage work; the first draft of the review checklist for time zones, holidays and edge cases **[CONFIRM]**; a short time-handling page for the team **[CONFIRM]** | Senior engineer reviewed; QA verified; Infor Support talked to the client; the release team shipped the patches |
| 3. ERP APIs + Jenkins | Code for the 5 API resources, validation, OpenAPI docs, the job service and the import worker for your resources (built to the tech lead's design), the error format, the API test project setup and most of the REST Assured tests, the Jenkinsfile stages (build, test, deploy to QA, regression) | Tech lead and an integration architect agreed the API contract and the async-job design; DevOps owned Jenkins and prod deploys; QA wrote the rest of the API tests |
| 4. Web Workers | Profiling, the worker pool, data transforms, typed-array transfer, cancel logic, tests | UX owned the design; another team owned the APIs; QA ran the performance checks; a senior engineer reviewed the design and code |

### 0.6 Safe behavioral answers (decisions, not incidents)

| Question | Safe answer |
|---|---|
| Dive deep / data | "Before I changed the dashboard, I profiled it. The network was fine. The time went to parsing and math on the main thread. So I knew what to fix." |
| A trade-off you defended | "For the outbox, I chose polling over reading the database log. The log way is faster, but it needs Kafka Connect and database log access. Polling was simple and fast enough, about a second." |
| Deadline | "The daylight-saving fix had to ship before the schedules for that week were built. So we planned backward from that date." |
| Influence without authority | "Merge checks only help if they are fast. So I kept the merge suite to about 15 minutes, and moved slow tests to a nightly run. That made it easy for the team to keep it on." |
| What you'd do differently | "I'd push the dashboard math to the server, so less data travels. And I'd add contract tests between services earlier." |
| Ownership | "I wrote a runbook for the outbox: how to check the backlog, how to replay from the dead-letter topic, and how old rows are cleaned." |
| Learning fast | "I had not used Kafka before. I read the producer settings docs, built a small demo, and tested outages before writing the real code." |

### 0.7 Never say (until you confirm it)

- The client's name, the store count, or the client's ERP vendor.
- Stories: an outage that lost events in production, a client escalation call, penalties paid, "my manager told me".
- People's names.
- Host names, cluster sizes, internal URLs, ticket numbers.
- Absolutes: "guaranteed", "exactly-once", "zero bugs", "eliminated", "100%". The "0 lost" is a drill result, so always say "in the drill".
- "I architected it."
- Dollar savings.
- Numbers that are not in section 0.3.

---

## 1. One story, four parts

"In one sentence: I worked on Infor Workforce Management, the product that forecasts how busy each store will be, builds staff schedules from that, and sends worked hours to payroll. I fixed forecasting and scheduling bugs, built the APIs that move data between WFM and the client's ERP and payroll, made the labor dashboard fast, and made events between new cloud services reliable."

In time order: bullet 2, then 3, then 4, then 1.

| Part | Bullet | Problem | What I built |
|---|---|---|---|
| 2 | LFSO defects | For a big retail client, forecasts and schedules were wrong in edge cases: time changes, moving holidays, rounding, rest rules | Fixes for 6 critical defects, plus about 140 JUnit tests |
| 3 | ERP APIs + Jenkins | Data moved by nightly files, and every release was built, deployed and tested by hand | `wfm-erp-integration-service` *(made up)* plus a Jenkins pipeline with API tests on every merge |
| 4 | Web Workers | The district dashboard froze for about 3 seconds after loading | A Web Worker pool that does the parsing and math off the main thread |
| 1 | Outbox | In new cloud services, an event could be lost if Kafka was down when the database write succeeded | `wfm-outbox-starter` *(made up)*: outbox table, relay and duplicate-safe consumers |

How the parts connect:

```
ERP / POS sales ──(03 REST APIs)──> LFSO forecast ──(02 fixes)──> staff requirements ──> schedules
                                         │                                                  │
                                         └────────> labor dashboard (04 Web Workers) <──────┘
(Sales reached the forecast by nightly files in 2021. The 03 APIs took over for the pilot from Jan 2022.)

schedules ──> shift billboard (pick up / swap shifts) ──(01 outbox + Kafka)──> schedule sync,
              notifications, compliance, payroll sync
payroll sync ──> premium-pay line on the WFM timecard (internal API) ──(03 timecards export)──> payroll
```

---

## 2. Company and product context (public facts)

- **Infor** makes industry-specific business software (ERP, HR, supply chain and more), sold mostly as cloud suites called CloudSuites. Its headquarters is in New York. Koch Industries finished buying all of Infor in April 2020, so in 2021 Infor was a Koch subsidiary.
- **Infor's cloud** runs on AWS. Its platform was called **Infor OS** (now "Infor Industry Cloud Platform"). It is multi-tenant: many customers share one deployment.
- **Infor ION** is Infor's integration layer. Systems exchange standard business messages called **BODs** (Business Object Documents). The **ION API Gateway** puts Infor's REST APIs behind one gateway, with OAuth 2.0 bearer tokens.
- **Infor in Hyderabad** is one of Infor's biggest engineering sites. In October 2022, after you left, Infor opened a new 3,500-seat campus in Hitec City. In 2025 news, Hyderabad held about 35% of Infor's roughly 10,000 engineers. **[CONFIRM: which office you sat in, or if you were remote.]**
- **Infor WFM** comes from **Workbrain**, a Toronto company that Infor bought in 2007 for about $227 million. WFM covers labor forecasting and scheduling, time and attendance, leave, compliance and employee self-service (for example through the Infor Go mobile app). Infor sells it alone or with Infor HCM.
- **LFSO** means **Labor Forecasting and Schedule Optimization**. That is the name in Infor's WFM release docs (the page is listed by search engines but now redirects). One Infor solution brief spells it "labor staffing and schedule optimization". Say "Labor Forecasting and Schedule Optimization". From Infor's public solution summary:
  - LFSO forecasts **volume drivers** (like sales or transactions) for each store from history.
  - Older forecast methods: linear regression, multiple regression, and **trend of historical averages (ToHA)**. A newer machine-learning model (a multilayer perceptron) trains one model per store driver and forecasts one day at a time, usually for 7 days.
  - Forecast inputs include the calendar, holidays, events, marketing events, remodels and weather.
  - The forecast becomes **staff requirements per time interval**. A schedule must respect those interval requirements, labor cost, company and union rules, and employee preferences.
  - Scheduling uses **staff groups** and a library of rules, such as honor availability, minimum and maximum hours per shift, **minimum hours between shifts**, schedule to budget, and minimum or maximum weekend shifts. Infor's newer Auto Assignment Engine grew out of the LFSO staff groups.
- **Infor Concierge** is Infor's support portal. Clients log incidents there, each with a severity.
- **Infor Design System (IDS)**: the "IDS Enterprise" component library (once called SoHo) with Angular wrappers ("enterprise-ng"). Both are open source on GitHub.
- **Shift billboard** is the term Infor uses for letting employees see and pick up open shifts, and for automated shift swapping.
- **Why schedule changes are legal events (US "Fair Workweek" laws):** Chicago, Seattle, Philadelphia, New York City and the state of Oregon have predictive-scheduling laws. Most require schedules to be posted days ahead (often 10–14 days; New York City retail: 72 hours). Chicago required 10 days from July 2020 and 14 days from July 1, 2022. Late changes made by the employer can cost "predictability pay". Chicago also pays 1.25 times the base rate for a shift that starts less than 10 hours after the previous day's shift ended. Changes the employee asks for (like a swap) are usually exempt, but written consent should be kept. Chicago's law took effect in July 2020, and private lawsuits became possible from January 2021, right before your time at Infor. So retail clients cared a lot about scheduling rules and schedule-change records.

**In the room:** talk about the product at this level. Do not say client names, internal service names you don't remember, or internal URLs.

---

## 3. Timeline (model; adjust to yours) [CONFIRM]

| When | Work |
|---|---|
| Jun 2021 | Joined as an Associate Software Engineer (remote at first **[CONFIRM]**). Onboarding: WFM product training, Java and Spring refresh, local setup. First small LFSO bug. |
| Jul–Oct 2021 | **Bullet 2.** Six critical LFSO defects for the retail client. The client had moved to a newer WFM release in mid-2021, so new code paths met real store data for the first time **[CONFIRM]**. The daylight-saving fix shipped by about Oct 20, before schedules for the week of the Nov 7 time change were built. The holiday fix also had to ship before the client's holiday change freeze (mid-November to early January, normal for retailers) **[CONFIRM]**. |
| Jul–Nov 2021 | Coverage work on the LFSO forecast and rule code continued next to the fixes (42% → 72%). |
| Late Aug–Dec 2021 | **Bullet 3.** ERP and payroll REST APIs, and the Jenkins pipeline with API regression on every merge. Late Aug–Sep: first version built. Mid-Sep to late Oct: about 3 sprints released by hand (the "before" window) **[CONFIRM]**. Late Oct: pipeline live. Nov to mid-Dec: 3 sprints measured with the pipeline (the "after" window). The pipeline deployed only to our test environments (QA, and staging through a release job **[CONFIRM]**), so the client's holiday freeze did not stop it. The client pilot of the APIs started in January 2022, after the freeze **[CONFIRM]**. |
| Dec 2021–Jan 2022 | **Bullet 4.** Profiled the labor dashboard and built the Web Worker pool. |
| Feb–May 2022 | **Bullet 1.** Shift billboard services: outbox starter, relay, duplicate-safe consumers, gateway routes and config. Outage drills in April **[CONFIRM]**. Handoff and runbook in May. |
| End of May 2022 | Left Infor **[CONFIRM the reason, for example to start a master's degree]**. |

**If they ask "Did you really do all four in one year?":** "They mostly came one after another, and each was a slice of a team project. In the fall, the coverage work and the new API service ran side by side. My first months were bug fixing in LFSO. Then I moved to integration APIs, then a short frontend performance task, and then the outbox work on the new services. Seniors led the big designs. My parts were the ones I describe."

---

## 4. Team and people (roles only) [CONFIRM]

| Role | What they did with you |
|---|---|
| Engineering manager (Hyderabad) | Set goals and priorities |
| Senior engineer / tech lead (your mentor) | Design and code reviews; led the design of the new services (bullet 1) |
| Product owner and architects (WFM product team, North America **[CONFIRM]**) | Requirements and API contracts |
| Developers (about 6, Java and Angular) | Teammates on the same features |
| QA engineers (about 2) | Regression testing and verifying fixes |
| DevOps / platform team | Jenkins, Kafka, Eureka and Config Server, environments |
| Infor Support | Logged and tracked the client's incidents in Infor Concierge |
| Client IT and store operations | Reported the defects; tested fixes before go-live (UAT) |

How the team worked **[CONFIRM tools]**: two-week Scrum sprints, JIRA for tickets, Confluence for docs, Git with pull requests and code review, Jenkins for builds, SonarQube for code quality.

---

## 5. Numbers model (single source of truth for all four files)

Use the same numbers in every answer. Each needs your real value. **[CONFIRM all]**

### Shared

| # | Metric | Value | Used in |
|---|---|---|---|
| N0 | Retail client size | Fortune 500 US retailer, ~1,100 stores, ~8 departments per store, ~2 volume drivers per store (sales, transactions), forecasts in 15-minute intervals (96 a day; 92 on the spring time-change day, 100 on the fall one). A week has 672 intervals; 668 in the spring DST week and 676 in the fall one (the week of Nov 7, 2021). Arizona stores stay at 672. | 02, 03, 04 |

### Bullet 1: outbox and services

| # | Metric | Before | After | Change | How it was measured |
|---|---|---|---|---|---|
| N1 | Services on the event flow | — | 5: `shift-billboard-service`, `schedule-sync-service`, `notification-service`, `compliance-service`, `payroll-sync-service` *(made up)*. 3 publish (billboard, schedule sync, compliance); 4 consume (all but billboard). `payroll-sync-service` adds a premium-pay line to the WFM timecard through an internal WFM API; payroll then picks it up through the bullet 3 timecards export, as its own pay code. Platform parts not counted: Eureka, Config Server, Spring Cloud Gateway. | — | Design doc |
| N2 | Event types | — | 8 | — | Event schema list |
| N3 | Expected peak load | — | ~10 events/s (weekly schedule-posting day) | — | Pilot estimate |
| N4 | Drill load | — | ~50 billboard events/s (5× the expected peak), replayed from anonymized test events. Drill counts below are billboard events; the downstream events they trigger (ScheduleSynced, PremiumPayFlagged) are counted separately. | — | Load script |
| N5 | Drill A: Kafka unavailable for 15 min | First version (save, then send to Kafka): ~39K of ~45K events lost (~87%). Sends during the first 13 minutes timed out after the producer's 2-minute delivery timeout. | Outbox: 0 of ~45K lost; backlog drained ~3 min after Kafka came back; billboard API writes kept working | 0 lost | Row counts: outbox vs. each consumer's processed-events table, filtered to the event types that consumer reads (notification reads all billboard types, so it saw all ~45K; payroll sync is checked on its own PremiumPayFlagged counts) |
| N6 | Drill B: `notification-service` down for 60 min | — | ~180K events waited in Kafka; caught up in ~8 min (~425 events/s, possible because the push and email provider was a stub in staging **[CONFIRM]**); 0 lost | — | Consumer lag and row counts |
| N7 | Drill C: relay killed mid-batch, plus a database failover | — | ~300 events sent twice; consumers skipped all ~300; 0 duplicate notifications or double premium-pay flags | — | Duplicate-skip counter in the consumer helper |
| N8 | Commit → event in Kafka (p95) | ~50 ms (direct send, but unsafe) | ~1.2 s (outbox, polled every 500 ms) | slower, on purpose | Relay metrics |
| N9 | Outbox cleanup | — | Sent rows deleted after 7 days | — | Cleanup job |

### Bullet 2: LFSO defects

| # | Metric | Before | After | Change | How it was measured |
|---|---|---|---|---|---|
| N10 | Critical defects resolved | — | 6 (2 Severity 1, 4 Severity 2) | — | Tickets |
| N11 | Median time to fix | — | ~6 working days per defect (assigned → fix merged) | — | JIRA dates |
| N12 | JaCoCo line coverage, LFSO forecast and schedule-rule packages | ~42% (Jul 2021) | ~72% (Nov 2021) | +30 points | JaCoCo reports, same packages |
| N13 | New JUnit tests | — | ~140 | — | Git history |
| N14 | LFSO regression defects per quarterly release (a change broke something that worked before; found in QA regression or client testing) | ~10 (2 releases before) | ~6 (2 releases after) | −40% | JIRA "regression" label. A small sample and a team number. Causes: more tests, and a review checklist for time zones, holidays and edge cases. |

Note: your original bullet said "coverage by 30%". The model reads it as **30 percentage points** (42% → 72%). That is clearer than a relative 30%. Say "from about 42 to about 72 percent".

### Bullet 3: ERP APIs and Jenkins

| # | Metric | Before | After | Change | How it was measured |
|---|---|---|---|---|---|
| N15 | API size | — | 5 resources, 12 endpoints | — | OpenAPI spec |
| N16 | Manual release work per two-week sprint | ~16 person-hours = build and package 2 + deploy to QA 2 + manual Postman regression 7 + fix and redeploy 2 + release notes and sign-off 2 + prod handoff to DevOps 1 | ~8 person-hours = review pipeline results 1 + exploratory tests on new endpoints 4 + release notes and sign-off 2 + prod handoff to DevOps 1 | −50% | Release-checklist time log, 3 sprints before vs. 3 after. Feature work and code review are not counted on either side. |
| N17 | Tests on every merge to the main development branch | manual Postman checks before each release | ~450 unit tests + ~180 REST Assured API tests (~130 by you, ~50 by QA **[CONFIRM]**), ~15 min per pipeline run. If merges came close together, Jenkins folded them into the next run, so every merge was tested by some run. | — | Jenkins reports |
| N18 | Merges per sprint | — | ~25 | — | Git history |
| N19 | Test data sizes (largest test tenant, sized like the retail client) | — | ~50K employees; ~1.5M volume-driver rows a week (1,100 stores × 2 drivers × 96 intervals × 7 days); ~700K timecard-day rows per two-week pay period (50K × 14) | — | Arithmetic |

### Bullet 4: Web Workers

| # | Metric | Before | After | Change | How it was measured |
|---|---|---|---|---|---|
| N20 | Data in the district view | — | 40 stores × 8 departments × 672 intervals (7 days × 96) = ~215K store-department-interval slots; × 3 series (forecast, scheduled, actual) = ~645K values. Delivered by 2 endpoints (plan rows carry forecast + scheduled; actual rows carry actual) for 4 store groups = 8 calls of ~54K rows each, ~430K JSON rows in total; ~18 MB of JSON (~42 bytes per row on average; ~2 MB gzipped) | — | Arithmetic and the Network panel |
| N21 | Main-thread blocking after data arrives (sum of long tasks, the part over 50 ms) | ~3,000 ms | ~150 ms | −95% | Chrome DevTools Performance and the Long Tasks API; same 40-store data; CPU slowed 4×; median of 5 runs. The claim is about the main thread only. DevTools CPU throttling does not slow worker threads (a known Chromium issue), so throttled runs are used only for main-thread numbers (N21, N22). |
| N22 | Longest single main-thread task | ~1,900 ms | ~80 ms | — | Same |
| N23 | Time from opening the view until it responds to clicks | ~6.5 s | ~2.8 s | — | Measured without DevTools throttling on a mid-range 4-core office laptop, same 40-store data, median of 5 runs, so the workers ran at real speed **[CONFIRM]** |
| N24 | Worker pool size | — | min(CPU cores − 1, 4) | — | Code |

Rules for numbers:

- Say "about" for every model number.
- If you do not have a real number, say how you would measure it. Do not make one up in the room.
- Never stack baselines. The "0 lost" is from a drill, not from a year of production.
- Check the arithmetic in section 6 of each file before you say a derived number.

---

## 6. Suggested bullets and why each changed

| # | Your original | Suggested | Why it changed |
|---|---|---|---|
| 1 | *Architected resilient Spring Boot microservices with Eureka service registry, Spring Cloud Config, and API gateway routing; implemented Kafka-based transactional outbox pattern guaranteeing reliable event delivery across 5 distributed services during outages.* | *Engineered a Kafka transactional outbox for a 5-service Spring Boot event flow (Eureka discovery, Spring Cloud Config, Gateway routing), losing 0 of ~45K events in a 15-minute Kafka outage drill.* | "Architected" is a senior word; an interviewer will ask you to defend the whole system. You owned the outbox, so lead with it. "Guaranteeing" is an absolute; a drill result is a fact you can defend. The tools stay in the bullet. |
| 2 | *LFSO Module: Diagnosed and resolved 6 critical scheduling/forecasting defects in the WFM LFSO module for a Fortune 500 client, expanding JUnit test coverage by 30% and reducing regression failures by 40%.* | *Resolved 6 critical forecasting and scheduling defects in Infor WFM's LFSO module for a Fortune 500 retailer, raising JUnit line coverage from 42% to 72% and cutting regression defects by 40%.* | "By 30%" is unclear (points or relative?); a before → after is clear. "Regression failures" could mean failed test runs; "regression defects" is what you can count per release. The label "LFSO Module:" repeats the bullet, so it is dropped. |
| 3 | *Developed RESTful APIs for ERP system integration with Spring Boot, deployed via Jenkins CI/CD -- reducing manual release effort by 50% per sprint with automated regression on every merge.* | *Developed Spring Boot REST APIs linking Infor WFM to client ERP and payroll systems, and automated 180 API regression tests on every merge in Jenkins, halving manual release effort per sprint.* | Adds what the APIs connect and how big the regression suite is. Same claim, more concrete. |
| 4 | *Optimized frontend performance by implementing web workers for concurrent API calls, eliminating UI blocking on data-heavy dashboard views.* | *Overhauled dashboard data loading by moving fetch, parse and aggregation of ~650K labor values into a Web Worker pool, cutting main-thread blocking from ~3 s to ~150 ms.* | **Technical fix.** API calls (`fetch` or XHR) do not block the UI while they wait; they are already asynchronous. What blocks the UI is parsing big JSON and doing math on the main thread. Workers fix that. A sharp interviewer will catch "workers for concurrent API calls". "Eliminating" becomes a measured number. |

---

## 7. Glossary in simple words

| Term | Meaning |
|---|---|
| WFM | Workforce management: forecasting work, scheduling staff, tracking time, paying correctly. |
| LFSO | Labor Forecasting and Schedule Optimization, the WFM module that forecasts demand and builds schedules. |
| Volume driver | The thing that creates work in a store, like sales, transactions or items scanned. |
| Interval | A small block of time, here 15 minutes. A day has 96 of them. |
| Labor standard | A rule that turns volume into staff, like "one cashier for every 25 transactions in 15 minutes". |
| Staff requirement | How many people each department needs in each interval. |
| ToHA | Trend of historical averages: a forecast from averages of past weeks, adjusted by the recent trend. |
| Schedule optimization | Assigning shifts to employees so requirements are covered, rules are kept and cost stays low. |
| DST | Daylight saving time. A spring day has 23 hours (92 intervals); a fall day has 25 (100 intervals). |
| Fair Workweek | US city and state laws on schedule notice, rest between shifts and pay for late changes. |
| Microservice | A small service that owns one job and its own data, and is deployed on its own. |
| Eureka | A service registry. Services register their address; others look them up by name. |
| Spring Cloud Config | A server that gives each service its settings, usually from a Git repo. |
| API gateway | One front door that routes each request to the right service and checks tokens. |
| Kafka | A durable, distributed event log. Producers write events to topics; consumers read them. |
| Topic, partition, offset | A topic is a named stream. It is split into partitions. An offset is a message's position in a partition. |
| Dual write | Writing to two systems (database and Kafka) separately. If one fails, they disagree. |
| Transactional outbox | Save the business change and the event in the same database transaction. A relay sends the event to Kafka later. |
| At-least-once | Every event is delivered, but some may arrive twice. |
| Idempotent | Doing it twice has the same effect as doing it once. |
| Dead-letter topic (DLT) | A side topic for messages that keep failing, so they don't block the others. |
| ION, BOD | Infor's integration layer, and its standard business messages. |
| OAuth 2.0 | A standard way to get an access token and send it with each API call. |
| Jenkinsfile | The build pipeline, written as code and kept in the repo. |
| JaCoCo | A Java tool that measures which lines and branches the tests run. |
| REST Assured | A Java library for writing API tests. |
| Web Worker | A browser feature that runs JavaScript on a background thread. |
| Main thread | The one browser thread that runs page scripts, layout and painting. If it is busy, the page freezes. |
| Long task | Main-thread work that takes 50 ms or more. Chrome flags it. |
| Transferable | Data (like an `ArrayBuffer`) that moves between threads without being copied. |

---

## 8. Sources (read for this prep)

- Infor WFM product page: [infor.com/solutions/human-capital-management/workforce-management](https://www.infor.com/solutions/human-capital-management/workforce-management)
- Infor solution summary, "Machine learning forecasting and optimized workforce scheduling" (forecast methods, ToHA, MLP model, LFSO staff groups, rule library): [dam.infor.com PDF](https://dam.infor.com/api/public/content/972a59982e45485b9d5b8264b47a56cd?v=d92ddc75)
- Infor docs listing "Labor Forecasting and Schedule Optimization (LFSO)" as a WFM module (seen in the search-engine listing; the page now redirects to the docs home): [docs.infor.com WFM](https://docs.infor.com/wfm/2024/en-us/wfmopolh/summary_of_releases_on-premise/jwn1556811937195.html)
- Chicago notice rule, 10 days from July 2020 and 14 days from July 1, 2022: [Fox Rothschild](https://www.foxrothschild.com/labor-employment/publications/new-year-brings-end-to-moratorium-on-private-actions-for-violations-of-chicagos-fair-workweek-ordinance), [Jackson Lewis](https://www.jacksonlewis.com/insights/final-part-chicagos-predictive-scheduling-law-go-effect-2021)
- Infor WFM healthcare brief (shift billboard, shift swapping): [dam.infor.com PDF](https://dam.infor.com/api/public/content/500170ba7a2947ee8d512412e77e59cb?v=11503bbd)
- Infor buys Workbrain for about $227 million (2007): [CBC News](https://www.cbc.ca/news/business/workbrain-agrees-to-227m-takeover-1.635810), [InfoWorld](https://www.infoworld.com/article/2204295/infor-buys-workbrain-for-227m.html)
- Koch Industries completes the Infor acquisition (April 2020): [infor.com news](https://www.infor.com/en-gb/news/koch-industries-completes-infor-acquisition)
- Infor's platform runs on AWS: [infor.com/technology](https://www.infor.com/en-ca/technology)
- ION API Gateway and calling ION APIs with OAuth 2.0: [Infor Developer Portal](https://developer.infor.com/tutorials/enterprise-integration/how-to-call-an-ion-api/)
- Infor Hyderabad campus (Oct 2022): [infor.com news](https://www.infor.com/news/infor-development-campus-hyderabad-india); Hyderabad share of engineers: [ETHRWorld](https://hr.economictimes.indiatimes.com/news/industry/infor-to-double-its-hyderabad-tech-talent-to-7000-in-3-years/117738446)
- Infor Concierge (support incidents): [infor.com/support](https://www.infor.com/support)
- Infor Design System, Angular wrappers: [github.com/infor-design/enterprise-ng](https://github.com/infor-design/enterprise-ng)
- Chicago Fair Workweek FAQ (predictability pay, right to rest at 10 hours and 1.25×): [chicago.gov PDF](https://www.chicago.gov/content/dam/city/depts/bacp/OSL/faqfairworkweekv2final.pdf); private actions from Jan 2021: [Fox Rothschild](https://www.foxrothschild.com/labor-employment/publications/new-year-brings-end-to-moratorium-on-private-actions-for-violations-of-chicagos-fair-workweek-ordinance)
- Oregon predictive scheduling (14 days, extra pay for late changes): [oregon.gov BOLI PDF](https://www.oregon.gov/boli/employers/Documents/BOLI_Printable_Predictive_Scheduling.pdf)
- New York City retail Fair Workweek (72 hours' notice): [nyc.gov PDF](https://home3.nyc.gov/assets/dca/downloads/pdf/workers/FAQs-FairWorkweek-Retail.pdf)

Each bullet file lists its own tool and doc sources.

Content from these sources was rephrased for compliance with licensing restrictions.

---

## 9. Review log (all files)

Details are in section 7 of each bullet file.

| Round | Reviewers | Found | Result |
|---|---|---|---|
| 1 | 4 tough interviewers who also checked facts against official docs (one per file), plus 1 auditor for numbers, consistency and plain English across all files | Serious / minor: 01 10/15, 02 9/16, 03 13/19, 04 9/18, cross 7/16. About 95 new questions. | All fixed. Each file got group P (answers to every new question). Overview fixed: per-consumer count, ownership, bullet 3 time windows, N16 split, N21/N23 measurement. |
| 2 | 4 fresh interviewers who also verified round 1 (one per file), plus 1 auditor for SAFE MODE and cross-bullet links | Serious: 01 4, 02 3, 03 4, 04 2, cross 4 (and 35 minor). About 45 new questions, plus 8 questions that jump across two bullets. | All fixed. Each file got group R. Overview fixed: 0.2–0.6 rows, timeline, N0 week lengths, N20 slots vs rows. |
| 3 | 4 final verifiers (one per file; small direct fixes allowed) | Small leftovers only: 01 7, 02 4, 03 6, 04 9 direct fixes | **All four files READY.** |

Final size: 01 about 124 KB (109 questions), 02 about 114 KB (151), 03 about 123 KB (128), 04 about 107 KB (144). Each also has 14–17 safe answers to risky questions at the top.
