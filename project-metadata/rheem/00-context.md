# Rheem: company, team, product and shared numbers

## 1. The company and the site

- Rheem Manufacturing makes water heaters (tank, tankless and hybrid heat pump) and heating and cooling systems.
- The work took place at the Montgomery, Alabama site, in the Systems Software Engineering group.
- Role: Systems Software Engineering Intern. Dates: June 2024 to December 2024.
- Rheem is a manufacturer, so this is a hardware-plus-software setting: firmware on control boards, a cloud service and a mobile app all ship together.

## 2. The product: EcoNet

EcoNet is Rheem's connected-home platform. The public EcoNet page lists these app features: temperature control, hot water availability, one-touch Away mode, weekly, monthly and yearly energy reports, alerts for service needs and leaks, and contractor information.

One release can change three layers:

| Layer | What it is |
|---|---|
| Water heater firmware | Software on the heater's control board. Tested on lab benches (a real control board wired to a PC) and, for some cases, on a simulated heater |
| EcoNet cloud | The cloud service that connects heaters and apps, with staging test accounts |
| Mobile app | The EcoNet phone app (Android and iOS) |

### How EcoNet talks (public facts from an open-source client library)

The facts below come from the public client library of EcoNet.

| Topic | Fact |
|---|---|
| Cloud platform | A vendor IoT platform (ClearBlade) with a REST API under a versioned path |
| Login | A REST call that returns a user token |
| Live updates | MQTT over TLS on port 1884 |
| Commands | The app publishes the wanted state to a per-account "desired" topic: the per-user topic, then the account id, then device, then desired |
| Reports | Devices publish their state to the matching per-account "reported" topic |
| Message fields | A transaction id, a device name and a serial number, plus fields such as setpoint (with lower and upper limits), mode (the allowed modes are listed in an enum-text field), enabled, away, running, hot water, alert count, signal (Wi-Fi strength, only on MQTT), leak installed and valve status |
| Water heater modes | Off, Energy Saver, Heat Pump, High Demand, Electric, Gas, Performance, Vacation |
| Transaction id | The client sets it on desired messages. Public code does not show the heater echoing it back on reported messages, so a test must not rely on an echo. The end-to-end framework joins evidence by serial number and value instead |

The protocol is described at the level of "desired and reported state over MQTT".

## 3. The tools around the product

| Tool | What it is |
|---|---|
| Jama Connect | A requirements and test management tool. Its Test Center has test cases, test plans, test groups, test cycles and test runs. Engineers link test cases to requirements (traceability). It is the official test record; managers use it to decide whether a release is ready |
| Jenkins | The CI/CD server. Pipelines are code in a Jenkinsfile. Shared code lives in a shared library |
| Appium | Drives a real phone app like a robot user |
| MQTT | A light messaging protocol for IoT devices |
| Lockable Resources plugin | A Jenkins plugin that locks named resources (such as a test bench) so two jobs never use one at the same time |

## 4. The team

| Role | What the role did |
|---|---|
| Manager, Systems Software Engineering | Set goals and approved scope |
| Mentor (senior engineer) | Reviewed designs and code |
| QA lead | Main customer of the work. Gave the requirements, owned the Jama record, approved the before and after numbers |
| QA engineers (about 5) | Users of the tools. Wrote most of the new automated tests with the framework (about 175 of about 210 new cases) |
| Firmware, EcoNet cloud and mobile app engineers | Changed their Jenkinsfiles and added test hooks (for example accessibility ids in the app). The app team moved its own jobs to the standard pipeline |
| EcoNet cloud team | Provided staging test accounts, and built and provided the simulated heater that the cloud tests also used |
| Jenkins admin (DevOps or IT) | Approved the shared-library change and the plugins |
| Jama admin | Created the service account and advised on API limits |
| Lab technicians | Kept the test benches running |

The QA team had 5 people before and after the work: no new hires. The company had three release teams (firmware, EcoNet cloud and mobile app), and each ran release candidates. The internship was one intern role, and the engineers of the three teams worked with it. Of the about 210 new test cases, QA wrote about 175 (about one day a week each, October to December), and the first about 35 were written while the step library was built.

## 5. Three teams, one test estate

Before the work, about 45 Jenkins test jobs from three teams (firmware, EcoNet cloud, mobile app) existed. About 30 were older freestyle jobs, mostly firmware. About 15 were pipelines, mostly cloud and app. Each was built a different way. After the work, about 12 pipeline jobs ran on one shared library.

## 6. How the three projects fit together

One sentence: tests ran in Jenkins, the official test record lived in Jama, and the product had three layers (water heater, cloud and app); the team connected the tools, made the tests cover all three layers, and made every team run tests the same way.

| Part | Project | Problem | What was built |
|---|---|---|---|
| 1 | Sync service | QA typed Jenkins results into Jama by hand, about 6 hours a week | A Spring Boot service. Jenkins sends an event, and the service updates Jama |
| 2 | End-to-end framework | Tests checked one layer at a time. On the nightly cloud tests about 2.5 of every 100 results were false alarms | One test drives the app and checks the cloud and the device |
| 3 | Regression pipelines | Manual bench booking and flashing; every team's jobs differed; firmware regression took about 4 days | One Jenkins shared library, bench pools, nightly runs |

```
Project 2: E2E framework         Project 3: standard pipelines          Project 1: sync service
(tests app + cloud + device) --> (Jenkins runs them the same way) -->   (results go to Jama on their own)
   JUnit XML + evidence             junit step + notify event             Jama test cycle + test runs
```

Time share: about 40% of the internship went to project 1 (June to August, and December), about 35% to project 2 (September and October), and about 25% to project 3 (October to December). The three parts were about two months each. Each part was kept small on purpose and leaned on what already existed: Jenkins plugins, Appium, an MQTT client, the lab's benches and the simulated heater used by the cloud tests. QA wrote most of the new tests.

## 7. Tech environment

Java, Spring Boot, JUnit 5, PostgreSQL, Docker (Docker Compose), Jenkins (declarative pipelines, shared library, Lockable Resources, HTTP Request plugin), Jama Connect REST API, Appium (UiAutomator2 for Android, XCUITest for iOS), MQTT and REST clients, WireMock, Testcontainers, JenkinsPipelineUnit. The end-to-end framework is written in Java with JUnit 5 (project 2).

## 8. Timeline of the internship

| When | Milestone |
|---|---|
| June 2024 (weeks 1 to 4) | Onboarding. The team shadowed QA for 3 weeks and timed the manual Jama work. The Jama and Jenkins APIs were read. A one-page design was written |
| July (weeks 5 to 8) | Sync service version 1 (polls Jenkins every 10 minutes). Pilot with firmware QA; the two-week hand comparison of every cycle runs inside July, and the pilot is ready by the end of July. Late July: QA's triage sheet got a required "cause" pick list (Product bug, Test problem, Environment), so Jama comments could say why a run was red and QA could stop arguing "test problem or real bug". It later gave a clean August baseline for false alarms, which was not planned |
| Late July to early August | Cloud and app jobs joined version 1 (polling) for about 2 weeks. From here all three teams' results reached Jama |
| Mid-August | Sync service version 2 (event-driven). The Jenkins admin approved the shared-library step. The about 15 pipeline jobs (mostly cloud and app) switched to events. The about 30 freestyle jobs (mostly firmware) stayed on polling |
| Late August to mid-September | The "after" time study of QA's Jama work (3 weeks) |
| September and October | End-to-end framework: app, cloud and device adapters, evidence timeline, a small device pool of its own, a QA workshop. The nightly cloud tests moved onto the framework |
| October to December | Standard pipeline and bench pools (Lockable Resources) took over device locking. Suites grew. Firmware and cloud jobs were moved with their owners; the app team moved its own jobs with a guide. As freestyle jobs moved, they switched to events |
| December | Polling turned off (except the nightly safety check), a 1-week spot check of QA's Jama time, handoff documents, final demo |

## 9. Shared numbers (used by all three projects)

Unit: a "result" is one test case executed once (one JUnit case). A Jama "run" is one test run for one Jama case in one cycle. A test can run on more than one heater model, so results can be more than runs: the nightly lanes give about 380 results from about 330 cases, and a big release-candidate build gives about 500 results for at most about 420 runs. The figures fit together, and every project file uses the same ones.

| # | Metric | Before | After | Change | How it was measured | Project |
|---|---|---|---|---|---|---|
| N1 | QA time per week to record automated results in Jama (set statuses, paste errors, create cycles, link bugs) | about 6.0 h (about 250 results x about 1.2 min = about 5 h, plus about 1 h to create cycles and write summaries) | about 0.9 h (link bugs to about 20 failed runs a week in release-candidate cycles, about 8% of about 250 results, fix a few unmapped tests, read the summary) | -85% | Time study with the QA lead: 3 weeks in June, 3 weeks late August to mid-September. Triage itself (deciding why a test failed) is not counted on either side | 1 |
| N2 | Test end to last Jama update (median) | about 8.5 min (version 1 polling: about 1.5 min Jenkins archiving + about 5 min average poll wait + about 1.9 min sync work) | about 3.4 min (version 2 events: the same 1.5 + 1.9, no poll wait) | -60% | Service timer on the cloud and app jobs: 2 weeks on version 1 (late July to early August) vs 2 weeks on version 2 (mid to late August) | 1 |
| N3 | Test end to Jama updated, versus the old manual way | next business day | about 3.4 min | not stated | Jama last-activity date vs Jenkins build end | 1 |
| N4 | Runs recorded in Jama | release-candidate runs only (about 250 results a week at June suite sizes, about one release-candidate build a week across the three teams); nightlies never | every nightly and release-candidate run. Merge smoke builds are not sent to Jama, by design | not stated | Service logs | 1 |
| N5 | QA hours saved per week | not stated | about 5 h (6 - 0.9). A 1-week spot check in December, after tests doubled, still showed about 1 h | not stated | Derived from N1; December spot check | 1 |
| N6 | Jenkins API calls per day for syncing | about 6,500 (early August: version 1 polled all about 45 jobs; 45 x 6 polls per hour x 24) | about 30 (December, with about 12 jobs: about 10 report fetches + about 10 steps-file checks for synced runs + about 12 nightly safety checks) | -99% | Version 1 logs (early August); service logs (December). From mid-August to December the about 30 freestyle jobs were still polled (about 4,300 a day) | 1 |
| N7 | False alarms per 100 results: red results (FAILED or BLOCKED) that were not product bugs, whether QA or the lab handles them. Like for like: the same about 120 cloud test cases that ran every night in both months, once each, on one simulated model | about 2.5 (August, old tooling: shared accounts, fixed sleeps) | about 0.75 (November, rewritten on the framework) | -70% | Required cause label plus a free-text note in QA's triage sheet (from late July). 20 nights each, about 2,400 results each: about 60 vs about 18 false alarms | 2 |
| N8 | False alarms per night from those about 120 tests | about 3 | about 1 | not stated | N7 x 120 | 2 |
| N8b | All nightly results in November (about 380 a night: about 330 cases in the nightly lanes, some on more than one model) | not stated | about the same low rate, about 0.8 per 100 | not stated | Same labels | 2 |
| N9 | Time to automate one new test that reuses existing steps | about 1.5 working days (about 12 h): QA's estimate for the same 10 tests with the old tooling | about 3 h: timed on those 10 tests (median) | -75% | Estimate (before) vs timing (after) | 2 |
| N10 | New automated cases by December | not stated | about 210 new: about 175 written by QA (about one day a week each for automation, October to December), and the first about 35 written while the step library was built | not stated | Jama "automated" field and git history | 2, 3 |
| N11 | QA team size | 5 | 5 | no new hires | not stated | 2 |
| N12 | Automated regression cases (total). The about 210 new ones are the same as in N10: written on the framework (project 2), run by the standard pipelines (project 3) | about 210 (firmware 40, cloud 120, app 50) | about 420 (firmware 140, cloud 200, app 80) | 2x | Jama filter on the "automated" field | 3 |
| N13 | Firmware regression phase per release (working days) | about 4 (about 0.5 booking and flashing + about 2.5 attended bench runs + about 1 hardware-only manual tests) | about 1.5 (one unattended about 10 h overnight bench run + about 0.5 reviewing results + about 1 manual) | about -60% | Release calendar and QA's plan | 3 |
| N14 | App and cross-layer regression (the cloud API suite already ran nightly) | about 2 days, watched | overnight (about 5 h, unattended) | not stated | Jenkins run times | 3 |
| N15 | Test jobs | about 45 jobs (about 30 freestyle, mostly firmware; about 15 pipelines, mostly cloud and app), each built differently | about 12 pipeline jobs on one library | not stated | Jenkins | 3 |
| N16 | Bench time reserved (share of 24 hours, averaged over the day: about 8 h before, about 16.8 h after) | about a third (booked office hours, from the booking spreadsheet) | about 70% (lock start and end times from build logs; nights too) | about 2x | Two different sources | 3 |
| N17 | Time to set up a test job for a new suite | about 1 day | about 1 h (a short Jenkinsfile) | not stated | An estimate | 3 |

Facts behind the numbers:

- Every model number is approximate ("about").
- The 60% in N2 is measured against the team's own polling version of the service. Against the manual process the change is from the next business day to about 3.4 minutes (N3).
- The time saved in N1 and N5 is time spent recording results, which is a share of QA work and not all of it.

### Evidence behind each figure

| Figure | Project | Evidence |
|---|---|---|
| 85% (6 h to under 1 h) | 1 | Timed before and after with the QA lead |
| Next day to about 3 minutes | 1 | Service timer against the Jama last-update date |
| 45 jobs, 3 teams | 1, 3 | Jenkins job list |
| 70% (2.5 to 0.75 per 100) | 2 | Same 120 tests, QA triage labels, 20 nights each |
| 75% (1.5 days to 3 h) | 2 | Before is QA's estimate; after was timed |
| 175 tests, 5-person team | 2 | Git history and Jama's "automated" field |
| 210 to 420 cases | 3 | Jama filter on the "automated" field |
| 45 to 12 jobs | 3 | Jenkins |
| 60% (4 to 1.5 days) | 3 | Early data from the first releases only |

Other figures in the project files (API calls, exact minutes, bench use) are supporting detail.

## 10. Where the numbers came from

Public facts about Jama, Jenkins and EcoNet come from the public documentation listed in glossary.md.

## 11. Where sources give different figures

| Topic | Figure used here | Other figure in the sources |
|---|---|---|
| Latency of status updates | next business day to about 3.4 minutes (N3) | One statement gives next day to about 3 minutes; the other gives 60% lower latency. The 60% is against the polling version (about 8.5 to about 3.4 minutes) |
| Latency, rounded | about 3.4 minutes (service timer) | "about 3 minutes" in the two-line bullet |
| Job title | Systems Software Engineering Intern | A later profile page lists "Systems Software Engineer" |
| Test accuracy | false alarms per 100 results, about 2.5 to about 0.75 | The original bullet says "test accuracy by 70%" |
| Time to automate a test | about 3 h (timed) vs about 1.5 days (QA estimate) | The 1.5 days is an estimate, not a measurement |
| Bench time reserved (N16) | about a third to about 70% | The two figures come from two different sources: the booking spreadsheet (before) and the lock start and end times in build logs (after), so the comparison is not like for like |
| Latency in another description | next day to about 3 minutes | Another description says "status-update latency by 60%"; the 60% is against the polling version only |

## 12. Other facts shared across the projects

- Each part was kept small on purpose; the three parts reuse the same library and rules.
- The cloud team read the framework's results before it released. Blocking a release was the cloud team's decision; the test results did not block deployments by themselves.
- The 4 to 1.5 days figure is early data from the first releases that ran on the new pipeline.
- The deciding factor for building a small service was the custom mapping across three teams' tests.
- The framework's main value was trust: people acted on red results again. It was built for hand-off bugs, such as the app showing a change the heater never applied.
- The cloud team built the simulated heater that the cloud tests used, and the framework has an adapter for it (project 2).
