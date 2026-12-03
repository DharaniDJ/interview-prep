# Rheem Internship (Jun–Dec 2024): Overview for All Three Bullets

Speaker: Dharani Chinta, Systems Software Engineering Intern, Rheem Manufacturing, Montgomery, AL.

Files:

| File | Bullet |
|---|---|
| `01-jenkins-jama-sync-service.md` | Spring Boot service that sends Jenkins results to Jama |
| `02-e2e-test-framework.md` | End-to-end test framework for app, cloud and water heater |
| `03-regression-pipelines.md` | Regression suites and standard Jenkins pipelines |

**Important.** I have no access to Rheem's internal systems. So:

- Product facts (Jama, Jenkins, EcoNet) come from public docs. They are listed in section 8.
- Service names marked *(made up)* are examples. Use your real names if you remember them.
- Every number is a **model**: a consistent set of numbers that fit together. Until you confirm them, say only the numbers in section 0.3. Once you have real numbers, put them in section 5, so you change them in one place.
- Items marked **[CONFIRM]** need your answer. Each file has its own list in section 8.
- Talk only about public or general details. Do not share Rheem-confidential details in an interview.

---

## 0. SAFE MODE: what to say before you confirm anything

You have not confirmed the [CONFIRM] items yet. So in the room, use only the SAFE MODE parts:
this section, and the "SAFE MODE" section at the top of files 01, 02 and 03.
Everything else is background. The full model version is saved in `full-model/`.

### 0.1 Rules for the room

1. Say the resume number, then how it was measured. Then stop.
2. Give before and after only as rough words: "most of a day a week", "a few every morning".
3. Give only the numbers in section 0.3. For any other count, say:
   "I don't want to give you a number I can't back up. Here is how we measured it, and what changed."
4. No names, no exact dates, no incident stories you don't remember.
   Use a design reason instead of an event.
5. Say "I" for your part and "we" for team parts (see the table below).
6. A hardware detail you don't remember? Answer with the design:
   "The framework talks to devices through one adapter, so the test doesn't care which device it is."
7. Don't know? Say: "I don't remember that detail exactly. What I do know is ___." It beats a guess.
8. Go one level deeper than the question, not three.

### 0.2 Resume bullets with numbers (use these)

Ordered by weight. Put them on the resume in this order.

Each fits in two resume lines (about 195 characters).

1. *Engineered a Spring Boot service linking 45 Jenkins jobs to Jama Connect via event-driven REST callbacks, cutting QA's manual reporting time by 85% and status delay from next day to ~3 minutes.*
2. *Architected an Appium/REST/MQTT end-to-end framework testing the EcoNet app, cloud and water heaters in one flow, cutting false alarms by 70% and test-writing time by 75% with no new QA hires.*
3. *Doubled automated regression coverage (210 → 420 cases) and consolidated 45 Jenkins jobs into 12 on one shared library with automatic test-bench locking, cutting firmware regression time by 60%.*

The details cut from the bullets (6 h → under 1 h, 2.5 → 0.75 per 100, 1.5 days → 3 h, 175 tests, 4 → 1.5 days) are your spoken follow-ups. See section 0.3.

Changes from your original bullets: "60%" became "next day to ~3 minutes" (true with or without a polling v1).
"Test accuracy" became "false alarms per 100 runs". "Accelerating release cycles" became "regression phase 4 → 1.5 days".
"Advanced Technology Integration:" is dropped.

**Weightage (how much each bullet counts):**

| Bullet | Share of internship | Interview weight | Your ownership | Lead with it? |
|---|---|---|---|---|
| 1. Sync service | ~40% (Jun–Aug, Dec) | **High** | ~100% yours | Yes, tell it in depth |
| 2. E2E framework | ~35% (Sep–Oct) | **Medium-high** | Core yours; QA wrote most tests | Second |
| 3. Regression pipelines | ~25% (Oct–Dec) | **Medium** | Library yours; teams moved jobs | Mention as follow-on |

**Weightage of each number (how hard it is to defend):**

| Number | Bullet | Strength | Why |
|---|---|---|---|
| 85% (6 h → under 1 h) | 1 | **Strong** | Timed before and after with the QA lead |
| Next day → ~3 min | 1 | **Strong** | Service timer vs. Jama's last-update date |
| 45 jobs, 3 teams | 1, 3 | Medium | Jenkins job list; easy to recall roughly |
| 70% (2.5 → 0.75 per 100) | 2 | **Strong** | Same 120 tests, QA triage labels, 20 nights each |
| 75% (1.5 days → 3 h) | 2 | Medium | "Before" is QA's estimate; "after" was timed |
| 175 tests, 5-person team | 2 | Medium | Git history and Jama's "automated" field |
| 210 → 420 cases | 3 | Medium | Jama filter on the "automated" field |
| 45 → 12 jobs | 3 | Medium | Jenkins |
| 60% (4 → 1.5 days) | 3 | **Weakest** | Early data from the first releases only |

If you must cut a number to shorten a bullet, cut the weakest one first.

**No-number fallback** (if you decide you can't defend a number):

1. *...cut QA's manual results-reporting time by ~85% and made test status visible in Jama within minutes instead of the next day.*
2. *...cut false test alarms by ~70% on migrated tests and let QA add coverage without new hires.*
3. *...removing most hands-on work from regression.*

### 0.3 The numbers to say

Say "about" before each one. Then say how it was measured. Then stop.

| Claim | Say it like this | If they push |
|---|---|---|
| 85% (bullet 1) | "About 85% less time typing results into Jama." | "About 6 hours a week, down to under 1. We timed it for 3 weeks before and 3 weeks after, with the QA lead." |
| ~3 minutes (bullet 1) | "Results reached Jama in about 3 minutes, not the next day." | "The build sends an event the moment it ends. Most of the 3 minutes is Jenkins saving the report and my service writing to Jama." |
| 45 jobs, 3 teams (bullet 1) | "About 45 test jobs, from firmware, cloud and app." | "About 30 were older freestyle jobs, mostly firmware. About 15 were pipelines." |
| 70% (bullet 2) | "About 70% fewer false alarms on the tests we moved." | "On the same 120 cloud tests: about 2.5 false alarms per 100 runs in August, about 0.75 in November. That is about 3 a night down to 1." |
| 75% (bullet 2) | "A new test took about 3 hours, not 1.5 days." | "We timed 10 tests on the framework. The 1.5 days was QA's estimate for the same 10 with the old tools." |
| 175 tests, no new hires (bullet 2) | "QA wrote about 175 of the new tests. The team stayed at 5." | "I wrote about 35, mostly the first ones while building the step library." |
| 210 → 420 (bullet 3) | "Automated regression went from about 210 cases to about 420." | "Firmware grew the most, about 40 to 140. The new cases are the same ones from the framework, not extra ones." |
| 45 → 12 jobs (bullet 3) | "About 45 different jobs became about 12 on one library." | "Each team's Jenkinsfile became a few lines: product, suite and the hardware it needs." |
| 60% (bullet 3) | "The firmware regression phase went from about 4 days to 1.5." | "That is early data, from the first releases on the new pipeline. Most of it was runs moving overnight and unattended." |

Other numbers in files 01–03 (API calls, exact minutes, bench use) are background. Don't say them.

### 0.4 Safe default for each open [CONFIRM] item

| Open item | Safe default to say |
|---|---|
| A first, polling version? | Don't tell a v1 story. If asked "why events, not polling?", give the design reason: polling adds a wait and many wasted calls. |
| Your resume says 60% | Use the bullet in 0.2, which has no 60% for bullet 1. If an old resume says 60%: "The real change was next day to minutes. 60% was a narrower comparison. I'd rather talk about the big change." |
| Exact numbers | Use 0.3 only. |
| A real bug the framework found | Don't claim one. Say: "Its main value was trust. People acted on red results again. It was built for hand-off bugs, like the app showing a change the heater never applied." |
| A simulated heater? | Don't mention simulators. Say "lab test heaters". If asked, use rule 6. |
| Did cloud deploys wait for your tests? | "The cloud team used our results before they released. Blocking a release was their call." |
| How many firmware releases on the new pipeline? | Call 4 → 1.5 days "early data, from the first releases". Don't give a release count. |
| Tools checked first? | "I don't remember a ready-made option that fit. The deciding factor was our custom mapping across three teams. Next time I'd spend more time on that check." |
| "Advanced Technology Integration" | Dropped from the bullet. If asked: "That was the theme of the work: connecting our test tools." |
| Language of the framework | Say the one you used. If it wasn't Java, swap the word. The design answers stay the same. |

### 0.5 Who did what (safe split)

| Part | You | Others |
|---|---|---|
| Sync service | All of it: design, code, tests, rollout | Mentor reviewed; admins gave access |
| Test framework | The core, the step library, the device adapters, the first tests | QA wrote most of the tests; lab kept devices running |
| Pipelines | The standard pipeline and the hardware steps | Each team moved its own jobs with you; QA lead chose what to automate |

### 0.6 Safe behavioral answers (decisions, not incidents)

| Question | Safe answer |
|---|---|
| Dive deep / data | "Before building the sync service, I timed the manual Jama work with QA. That gave me a baseline. It also showed where the hours went." |
| A trade-off you defended | "Retries. Retrying every failure makes runs green, but it hides real bugs. I argued for one retry, only for setup errors, and every retry is logged." |
| Influence without authority | "I needed small changes from other teams, like test IDs or Jenkinsfile lines. I kept each ask small. And I showed what they would get back." |
| What you'd do differently | "Report the slow cases, not just the typical time. And check existing tools longer before building." |
| Ownership | "I wrote a runbook and a handoff doc, so the team could run it after I left." |

### 0.7 Never say (until you confirm it)

- Numbers not in section 0.3: 6,500 or 30 API calls a day, 3.4 or 8.5 minutes, bench use a third → 70%, 1 day → 1 hour job setup, 60% faster than polling.
- Stories: a missed-build bug, a library change that broke every job, a clock mistake, a no-deploy window, "a QA engineer told me", "they added it next sprint".
- People's names, a booking spreadsheet, a simulator built by another team.
- Host names, port numbers, vendor names.
- Absolutes: "eliminated", "all", "every bug", "gate", "saved a hire".

---

## 1. One story, three parts

"In one sentence: our tests ran in Jenkins, the official test record lived in Jama, and the product had three layers (water heater, cloud and app). I connected the tools, made the tests cover all three layers, and made every team run tests the same way."

| Part | Bullet | Problem | What I built |
|---|---|---|---|
| 1 | Sync service | QA typed Jenkins results into Jama by hand, about 6 hours a week | `jama-sync-service` *(made up)*: Spring Boot. Jenkins sends an event, and the service updates Jama |
| 2 | E2E framework | Tests checked one layer at a time, and on the nightly cloud tests about 2.5 of every 100 results were false alarms | `econet-e2e` *(made up)*: one test drives the app and checks the cloud and the device |
| 3 | Regression pipelines | Manual bench booking and flashing; every team's Jenkins jobs were different; firmware regression took about 4 days | `qa-pipeline-lib` *(made up)*: one Jenkins shared library, bench pools, nightly runs |

How the parts connect:

```
02 E2E framework            03 Standard pipelines             01 Sync service
(tests app+cloud+device) -> (Jenkins runs them the same way) -> (results go to Jama on their own)
     JUnit XML + evidence       junit step + notify event         Jama test cycle + test runs
```

---

## 2. Company and product context (public facts)

- **Rheem** makes water heaters (tank, tankless, hybrid heat pump) and heating and cooling systems. You worked at the Montgomery, Alabama site. **[CONFIRM: say "Rheem's water heating engineering in Montgomery" only if that matches your team.]**
- **EcoNet** is Rheem's connected-home platform. Rheem's EcoNet page lists these app features: temperature control, hot water availability, one-touch Away mode, weekly, monthly and yearly energy reports, alerts for service needs and leaks, and contractor info.
- **How EcoNet talks (public, from the open-source `pyeconet` client library):**
  - The cloud host is `rheem.rheemconnect.com`. It is built on the ClearBlade IoT platform (REST under `/api/v/1`).
  - Login is a REST call that returns a user token.
  - Live updates use **MQTT over TLS on port 1884**.
  - The app sends commands on `user/<account_id>/device/desired`. Devices report state on `user/<account_id>/device/reported`.
  - Messages carry a `transactionId`, a `device_name`, a `serial_number` and fields such as `@SETPOINT` (with lower and upper limits), `@MODE` (allowed modes are listed in `enumText`), `@ENABLED`, `@AWAY`, `@RUNNING`, `@HOTWATER`, `@ALERTCOUNT`, `@SIGNAL` (Wi-Fi strength, only on MQTT), `@LEAKINSTALLED` and `@VALVESTATUS`.
  - Water heater modes in that library: Off, Energy Saver, Heat Pump, High Demand, Electric, Gas, Performance, Vacation.
  - **[CONFIRM: this is how EcoNet looked to outside clients. Use your inside knowledge. If the 2024 internals were different, follow what you saw.]**
  - The `transactionId` is set by the client on desired messages. Public code does not show the heater echoing it on reported messages. So never say "the device echoes it" unless you saw it.
  - **In the room:** talk at the level of "desired and reported state over MQTT". Do not say host names, port numbers or the platform vendor's name. Those details sound like a protocol leak, or like you studied a public project instead of doing the job.
- **Jama Connect** is a requirements and test management tool. Its "Test Center" has test cases, test plans, test groups, test cycles and test runs. Engineers link test cases to requirements (traceability).
- **Jenkins** is the CI/CD server. Pipelines live in a `Jenkinsfile`. Shared code lives in a "shared library".

---

## 3. Timeline (model; adjust to yours) [CONFIRM]

| When | Work |
|---|---|
| Jun 2024 (weeks 1–4) | Onboarding. Shadowed QA for 3 weeks and timed the manual Jama work. Read the Jama and Jenkins APIs. Wrote a one-page design. |
| Jul (weeks 5–8) | Sync service v1 (polls Jenkins every 10 min). Pilot with firmware QA. Late July: with the QA lead, made the "cause" column in QA's triage sheet a required pick list (Product bug, Test problem, Environment). The reason at the time: the pilot's Jama comments needed to say why a run was red, and QA wanted to stop arguing "test problem or real bug?". It later gave a clean August baseline, which was not planned. **[CONFIRM the real reason.]** |
| Late Jul – early Aug | Cloud and app jobs joined v1 (polling) for about 2 weeks. From here, all three teams' results reached Jama. |
| Mid-Aug | Sync service v2 (event-driven). The Jenkins admin approved the shared-library step. The ~15 pipeline jobs (mostly cloud and app) switched to events. The ~30 freestyle jobs (mostly firmware) stayed on polling. |
| Late Aug – mid-Sep | The "after" time study of QA's Jama work (3 weeks). |
| Sep–Oct | E2E framework: app, cloud and device adapters; evidence timeline; a small device pool of its own; QA workshop. The nightly cloud tests moved onto the framework. |
| Oct–Dec | Standard pipeline and bench pools (Lockable Resources) took over device locking. Suites grew. I moved the firmware and cloud jobs with their owners; the app team moved their own jobs with my guide. As freestyle jobs moved, they switched to events. December: polling off (except the nightly safety check), a 1-week spot check of QA's Jama time, handoff docs, final demo. |

**If they ask "Did you really do all three?":** "It was one project in three steps, about two months each, and each part was small on purpose. I leaned on what existed: Jenkins plugins, Appium, an MQTT client, the lab's benches and the cloud team's simulated heater. And QA wrote most of the new tests. My parts were the sync service, the framework core and the shared library."

**How to tell it in the room:** lead with one project in depth. File 01 is the best one, because it was fully yours. Then mention the other two as follow-on work that reused the same library and rules: "Once results flowed to Jama, the next problems were trust in the tests and how jobs ran. So I built the framework core and the standard pipeline, and QA and other teams did a lot of the rest." Open each story with your slice in one sentence.

**My part vs. others' part (say it the same way in every answer) [CONFIRM]:**

| File | Mine | Others' |
|---|---|---|
| 01 Sync service | All of it: design, code, tests, rollout, runbook | Mentor reviewed; Jenkins admin approved the library step; Jama admin made the service account |
| 02 E2E framework | Framework core, step library, device adapters (bench and simulator), evidence timeline, verdict rules, ~35 tests, the workshop | QA wrote ~175 tests; cloud team built the simulated heater; app team added accessibility IDs; lab owned the benches |
| 03 Pipelines | Standard pipeline in the library, bench locking, flashing and health-check steps, firmware and cloud job moves | App team moved their own jobs with my guide; lab set up bench resources; QA lead picked which tests to automate |

---

## 4. Team and people (roles only) [CONFIRM]

| Role | What they did with you |
|---|---|
| Manager, Systems Software Engineering | Set goals, approved scope |
| Mentor (senior engineer) | Design and code reviews |
| QA lead | Main customer; gave the requirements; approved the numbers |
| QA engineers (about 5) | Users; wrote most of the new tests with the framework (~175 of ~210) |
| Firmware, EcoNet cloud and mobile app engineers | Changed their Jenkinsfiles; added test hooks (for example accessibility IDs in the app). The app team moved their own jobs to the standard pipeline. |
| EcoNet cloud team | Gave staging test accounts and their simulated heater; I wrote the framework's adapter for it **[CONFIRM who built the simulator]** |
| Jenkins admin (DevOps or IT) | Approved the shared library change and the plugins |
| Jama admin | Created the service account; advised on API limits |
| Lab technicians | Kept test benches running |

---

## 5. Numbers model (single source of truth for all three files)

Use the same numbers in every answer. Each needs your real value. **[CONFIRM all]**

Unit: a **result** (or **test run**) is one test case executed once.

| # | Metric | Before | After | Change | How it was measured | File |
|---|---|---|---|---|---|---|
| N1 | QA time per week to record automated results in Jama (set statuses, paste errors, create cycles, link bugs) | ~6.0 h (~250 results × ~1.2 min = ~5 h, plus ~1 h to create cycles and write summaries) | ~0.9 h (link bugs to ~20 failed runs, fix a few unmapped tests, read the summary) | **−85%** | Time study with the QA lead: 3 weeks in June, 3 weeks late Aug–mid-Sep. Triage itself (deciding why a test failed) is not counted on either side. | 01 |
| N2 | Test end → last Jama update (median) | ~8.5 min (v1 polling: ~1.5 min Jenkins archiving + ~5 min average poll wait + ~1.9 min sync work) | ~3.4 min (v2 events: the same 1.5 + 1.9, no poll wait) | **−60%** | Service timer on the cloud and app jobs: 2 weeks on v1 (late Jul–early Aug) vs. 2 weeks on v2 (mid–late Aug) | 01 |
| N3 | Test end → Jama updated, vs. the old manual way | next business day | ~3.4 min | — | Jama last-activity date vs. Jenkins build end | 01 |
| N4 | Runs recorded in Jama | release-candidate runs only (~250 results a week at June suite sizes, about one RC build a week across the three teams); nightlies never | every nightly and release-candidate run. Merge smoke builds are not sent to Jama, by design. | — | Service logs | 01 |
| N5 | QA hours saved per week | — | ~5 h (6 − 0.9). A 1-week spot check in December, after tests doubled, still showed ~1 h. | — | Derived from N1; Dec spot check **[CONFIRM]** | 01 |
| N6 | Jenkins API calls per day for syncing | ~6,500 (early Aug: v1 polled all ~45 jobs; 45 × 6 polls per hour × 24) | ~30 (Dec, with ~12 jobs: ~10 report fetches + ~10 steps-file checks for synced runs + ~12 nightly safety checks) | −99% | v1 logs (early Aug); service logs (Dec). From mid-Aug to Dec, the ~30 freestyle jobs were still polled (~4,300 a day). | 01 |
| N7 | False alarms per 100 results: red results (FAILED or BLOCKED) that were not product bugs, whether QA or the lab handles them. Like for like: the same ~120 cloud test cases that ran every night in both months, once each, on one simulated model. | ~2.5 (Aug, old tooling: shared accounts, fixed sleeps) | ~0.75 (Nov, rewritten on the framework) | **−70%** | Required cause label plus a free-text note in QA's triage sheet (from late July). 20 nights each, ~2,400 results each: ~60 vs. ~18 false alarms | 02 |
| N8 | False alarms per night from those ~120 tests | ~3 | ~1 | — | N7 × 120 | 02 |
| N8b | All nightly results in Nov (~380 a night: ~330 cases in the nightly lanes, some on more than one model) | — | about the same low rate, ~0.8 per 100 | — | Same labels **[CONFIRM]** | 02 |
| N9 | Time to automate one new test that reuses existing steps | ~1.5 working days (~12 h): QA's estimate for the same 10 tests with the old tooling | ~3 h: timed on those 10 tests (median) | −75% | Estimate (before) vs. timing (after). Say it that way. | 02 |
| N10 | New automated cases by Dec, and who wrote them | — | ~210 new: ~175 by QA (about one day a week each for automation, Oct–Dec), ~35 by you (mostly the first ones, written while building the step library) | — | Jama "automated" field and git history | 02, 03 |
| N11 | QA team size | 5 | 5 | no new hires | — | 02 |
| N12 | Automated regression cases (total). The ~210 new ones are the same as N10: written on the framework (02), run by the standard pipelines (03). | ~210 (firmware 40, cloud 120, app 50) | ~420 (firmware 140, cloud 200, app 80) | 2x | Jama filter on the "automated" field | 03 |
| N13 | Firmware regression phase per release (working days) | ~4 (~0.5 booking and flashing + ~2.5 attended bench runs + ~1 hardware-only manual tests) | ~1.5 (one unattended ~10 h overnight bench run + ~0.5 reviewing results + ~1 manual) | about −60% | Release calendar and QA's plan | 03 |
| N14 | App and cross-layer regression (the cloud API suite already ran nightly) | ~2 days, watched | overnight (~5 h, unattended) | — | Jenkins run times | 03 |
| N15 | Test jobs | ~45 jobs (~30 freestyle, mostly firmware; ~15 pipelines, mostly cloud and app), each built differently | ~12 pipeline jobs on one library | — | Jenkins | 03 |
| N16 | Bench time reserved (share of 24 hours) | about a third (booked office hours, from the booking spreadsheet) | ~70% (lock start and end times from build logs; nights too) | about 2x | Two different sources; say so | 03 |
| N17 | Time to set up a test job for a new suite | ~1 day | ~1 h (a short Jenkinsfile) | — | Your own estimate; say "about" and "by my estimate" | 03 |

Rules for numbers:

- Say "about" for every model number.
- If you do not have a real number, say how you would measure it. Do not make one up in the room.
- Never stack baselines. The 60% in N2 is against your own polling version, not against the manual process.

---

## 6. Suggested updated bullets (model version: use section 0.2 until you confirm)

Each one fits in about two resume lines. Change the numbers to your real ones.

1. *Designed a Spring Boot service linking Jenkins pipelines to Jama Connect through event-driven REST callbacks, so every automated result reaches Jama on its own; cut QA's manual Jama reporting time by 85% (~6 h → under 1 h a week) and status-update latency by 60%.*
   - If you never had a polling version, use: *"...and made results visible in Jama within minutes instead of the next day."*
2. *Built an end-to-end test framework (Appium, REST, MQTT) that checks the EcoNet app, cloud and connected water heaters in one test by joining evidence from all three; cut false alarms on migrated tests by 70% and the time to automate a test from ~1.5 days to ~3 hours, so QA wrote most new tests with no new hires.*
3. *Expanded automated regression for water heater firmware and EcoNet cloud releases (~210 → ~420 cases) and standardized them on one Jenkins shared library with automatic test-bench booking; cut the firmware regression phase from ~4 days to ~1.5 days.*

About the label "Advanced Technology Integration:" on bullet 1: it reads like a heading. If it is your team's name, put it on the job line: *Systems Software Engineering Intern, Advanced Technology Integration*. If not, drop it. **[CONFIRM]**

---

## 7. Glossary in simple words

| Term | Meaning |
|---|---|
| CI/CD | Build and test every change automatically (CI), then ship it automatically (CD). |
| Jenkins pipeline, Jenkinsfile | The steps of a build, written as code in a file named `Jenkinsfile`. |
| Shared library | Pipeline code kept in one git repo. Many Jenkinsfiles use it, so a fix happens in one place. |
| Agent, label | A machine that runs pipeline steps. A label (like `hil-lab`) picks the right machine. |
| Webhook, callback | One system sends an HTTP message to another when something happens. "Callback" here means my service then calls Jenkins back for details. |
| REST | Talking to a service with HTTP methods (GET, POST, PUT, PATCH) and JSON. |
| Spring Boot | A Java framework for building small web services quickly. |
| Jama test case | The written test: steps and expected results. |
| Jama test plan | The set of test cases for a release. |
| Jama test cycle | One execution of a plan, for example one release-candidate build. Creating it creates the test runs. |
| Jama test run | One test case inside one cycle, with a status: PASSED, FAILED, BLOCKED, NOT_RUN or INPROGRESS. |
| HIL bench | Hardware-in-the-loop: a real control board on a desk, wired to a PC that can power-cycle it, flash it and read its data. |
| MQTT | A light messaging protocol for IoT. Devices and apps publish and subscribe to "topics". |
| Desired / reported state | The app writes what it wants (desired). The device answers with what it is doing (reported). |
| Appium | A tool that drives a real phone app, like a robot user. |
| Flaky test | A test that passes and fails on the same code. |
| Regression suite | Tests that check that old features still work after a change. |
| Idempotent | Doing it twice has the same result as doing it once. |
| Backoff | Waiting longer after each failed try, so you do not overload a service. |
| Rate limit, HTTP 429 | A service saying "too many requests, slow down". |
| HMAC signature | A code made from the message and a shared secret. It proves who sent the message and that nobody changed it. |

---

## 8. Sources (read for this prep)

- Jama REST API Cookbook. Test Center objects, the test-run flow, PATCH/PUT examples and valid status values: [dev.jamasoftware.com/cookbook](https://dev.jamasoftware.com/cookbook/)
- Jama REST API reference. Endpoint list, including `PATCH /testruns/{id}`, attachments and the `maxResults` cap of 50: [rest.jamasoftware.com](https://rest.jamasoftware.com/)
- Jama's official Python client. OAuth `client_credentials` at `/rest/oauth/token`, token refresh, 429 handling, test-cycle creation: [py-jama-rest-client](https://github.com/jamasoftware-ps/py-jama-rest-client)
- Jenkins HTTP Request plugin step (`httpRequest`): [jenkins.io/doc/pipeline/steps/http_request](https://www.jenkins.io/doc/pipeline/steps/http_request/)
- Jenkins Remote Access API (`/api/json`, `tree`, `depth`, API tokens): [jenkins.io/doc/book/using/remote-access-api](https://www.jenkins.io/doc/book/using/remote-access-api/)
- Jenkins Lockable Resources plugin (`lock` with labels, quantity, variable and resource properties): [lockable-resources-plugin](https://github.com/jenkinsci/lockable-resources-plugin)
- Rheem EcoNet feature page: [rheem.com/econet](https://www.rheem.com/econet/)
- Open-source EcoNet client (REST, MQTT topics, fields, modes): [pyeconet](https://github.com/w1ll1am23/pyeconet)

Content from these sources was rephrased for licensing compliance.
