# Rheem Manufacturing: Experience Overview

Folder: rheem. Files: 00-overview.md, 01-flows.md, 02-session-facts.md, 03-sources.md.

## Legend: how to read the labels

| Label | Meaning |
|---|---|
| [you said] | You stated or confirmed it in a chat (resume text, title, dates, instructions). |
| [prep] | Written in the prep docs without your confirmation. Service names, numbers, stories and team details here are a consistent model the assistant wrote. They may be invented or inferred. Treat as unverified. |
| [public] | Taken from a public doc. Title and link are in 03-sources.md. |

Important: the prep docs say the assistant had no access to Rheem's internal systems [prep]. In the chat you said you could not answer the open CONFIRM items [you said]. So almost every detail below beyond the resume bullets, title, dates and location is [prep].

## Header table

| Field | Value | Basis |
|---|---|---|
| Company | Rheem Manufacturing | [you said] |
| Location | Montgomery, AL | [you said] |
| Title | Systems Software Engineering Intern | [you said] (resume text). Open: your portfolio site says "Systems Software Engineer"; the title question was left unanswered in the portfolio session. |
| Dates | Jun 2024 to Dec 2024 | [you said] |
| Team | "Systems Software Engineering". "Advanced Technology Integration" appeared as a label in front of bullet 1; whether it is a team name is unconfirmed. | [you said] (label text); team meaning is open |
| Domain | Water heaters (tank, tankless, hybrid heat pump) and the connected EcoNet platform; QA and test automation | [public] (Rheem product lines, EcoNet page); [prep] for the QA-team framing |
| Tech environment | Spring Boot (Java), Jenkins (pipelines, shared library, Lockable Resources, HTTP Request plugin), Jama Connect REST API, Appium, REST and MQTT clients, JUnit 5, PostgreSQL, Docker | Spring Boot, Jenkins, Jama, Appium, REST, MQTT, Jenkins CI/CD named in resume bullets: [you said]. Java, JUnit 5, PostgreSQL, Docker, WireMock, Testcontainers and the other tools: [prep] |

## What the company and team do

- Rheem makes water heaters and heating and cooling systems [public]. The Montgomery site is where you worked [you said]. The prep doc asks you to confirm whether to describe the team as "Rheem's water heating engineering in Montgomery" [prep].
- EcoNet is Rheem's connected-home platform: app control of temperature, hot water availability, Away mode, energy reports, and alerts for service and leaks [public].
- One release can touch three layers: the water heater firmware, the EcoNet cloud, and the mobile app [prep].
- Test automation ran in Jenkins. The official test record was Jama Connect, a requirements and test management tool [prep, built on public Jama docs].

## Your role

| Statement | Basis |
|---|---|
| Systems Software Engineering Intern, Jun to Dec 2024 | [you said] |
| Designed and implemented a Spring Boot service connecting Jenkins to Jama through event-driven REST callbacks | [you said] (resume bullet 1) |
| Built a test automation framework for mobile apps, cloud integrations and IoT water heaters | [you said] (resume bullet 2) |
| Expanded automated regression suites across hardware and cloud release pipelines, standardized through Jenkins CI/CD | [you said] (resume bullet 3) |
| Ownership split (service: all yours; framework: core yours, QA wrote most tests; pipelines: library yours, teams moved their own jobs) | [prep] |
| Time share (about 40% / 35% / 25%) | [prep] |
| Mentor, QA lead, Jenkins admin, Jama admin, lab technicians, cloud team, app team roles | [prep] (roles only, no names) |

## One row per project / resume bullet

| Project | What it did | Stack | Key numbers | Basis |
|---|---|---|---|---|
| 1. Jenkins to Jama sync service (`jama-sync-service`, made-up name) | When a Jenkins build ends, a shared pipeline step sends a small signed event. The service replies 202, then a background worker reads the JUnit report from Jenkins, finds the Jama key in each test name, creates one Jama test cycle per build and updates each test run. | Spring Boot, PostgreSQL queue, Jenkins `httpRequest` and Remote Access API, Jama REST API, HMAC-SHA256, WireMock, Testcontainers | 85% less manual reporting (about 6 h to under 1 h a week); next day to about 3 min; about 45 jobs, 3 teams; 60% against own polling v1 (about 8.5 to 3.4 min) | Idea and bullet: [you said]. Numbers, names, design details: [prep] |
| 2. End-to-end test framework (`econet-e2e`, made-up name) | One test drives the app (Appium), watches cloud messages (REST and MQTT) and checks the device (bench or simulator adapter). It puts evidence on one timeline and passes only if all three agree in time. | Java, JUnit 5, Appium (UiAutomator2, XCUITest), Eclipse Paho MQTT, REST client, YAML model matrix | False alarms down 70% (about 2.5 to 0.75 per 100 results, same 120 cloud tests, 20 nights each); test-writing time about 1.5 days to about 3 h (75%); about 175 tests by QA, about 35 by you; team stayed at 5 | Bullet: [you said]. Numbers, language, simulator: [prep]. Language is flagged CONFIRM in the prep doc |
| 3. Regression suites and standard Jenkins pipelines (`qa-pipeline-lib`, made-up name) | One shared library with a `standardTestPipeline`: same stages, reports, timeouts and retry rule for every team; bench and phone pools locked through Lockable Resources; firmware flash and health check steps; nightly and release-candidate runs; results sent to Jama. | Jenkins declarative pipeline, shared library, Lockable Resources, JenkinsPipelineUnit | Cases about 210 to about 420; about 45 jobs to about 12; firmware regression phase about 4 to 1.5 working days (early data, weakest number) | Bullet: [you said]. Numbers and design: [prep] |

## Final resume bullets

You asked for numbers and weightage, then for two lines each [you said]. The assistant wrote the numbers [prep]; they are not confirmed by you. The two-line bullets (about 193 characters each) in 00-overview of the prep folder, section 0.2:

1. Engineered a Spring Boot service linking 45 Jenkins jobs to Jama Connect via event-driven REST callbacks, cutting QA's manual reporting time by 85% and status delay from next day to ~3 minutes. [prep wording and numbers]
2. Architected an Appium/REST/MQTT end-to-end framework testing the EcoNet app, cloud and water heaters in one flow, cutting false alarms by 70% and test-writing time by 75% with no new QA hires. [prep wording and numbers]
3. Doubled automated regression coverage (210 to 420 cases) and consolidated 45 Jenkins jobs into 12 on one shared library with automatic test-bench locking, cutting firmware regression time by 60%. [prep wording and numbers]

Original resume bullets, verbatim in substance [you said]:

1. Advanced Technology Integration: Designed and implemented a Spring Boot CI/CD integration service connecting Jenkins pipelines to Jama test management via event-driven REST callbacks, cutting manual QA workflow time by 85% and reducing test status update latency by 60%.
2. Built end-to-end test automation framework processing multi-source test data for mobile apps, cloud integrations, and IoT water heaters, improving test accuracy by 70% and enabling QA teams to scale coverage without additional headcount.
3. Expanded automated regression test suites across hardware and cloud release pipelines, eliminating manual bottlenecks and accelerating release cycles by standardizing test execution through Jenkins CI/CD.

Changes the prep made to the original wording [prep]:

| Original | Prep change | Reason given in prep |
|---|---|---|
| "reducing status update latency by 60%" | "status delay from next day to ~3 minutes" | 60% only holds against an earlier polling version; next day to minutes is over 99% |
| "test accuracy by 70%" | "false alarms by 70%" (2.5 to 0.75 per 100 runs) | "Accuracy" was undefined |
| "eliminating manual bottlenecks", "accelerating release cycles" | "cutting firmware regression time by 60%" | Original claimed more than can be shown |
| "Advanced Technology Integration:" | Dropped | Reads like a heading; unconfirmed team name |

Weight of each bullet [prep]: bullet 1 high (lead story), bullet 2 medium-high, bullet 3 medium (follow-on). Weakest number: 4 to 1.5 days (early data).

Fallback with no numbers [prep]: results visible in Jama within minutes instead of the next day; about 70% fewer false alarms on migrated tests; regression with most hands-on work removed.

## Timeline [prep]

| When | Work |
|---|---|
| Jun 2024 | Onboarding; shadowed QA for 3 weeks and timed manual Jama work; read Jama and Jenkins APIs; one-page design |
| Jul | Sync service v1 (polls Jenkins every 10 min); pilot with firmware QA; late July: QA triage sheet "cause" column made a required pick list (Product bug, Test problem, Environment) |
| Late Jul to early Aug | Cloud and app jobs join v1 for about 2 weeks |
| Mid-Aug | v2 event-driven; about 15 pipeline jobs switch to events; about 30 freestyle jobs stay on polling |
| Late Aug to mid-Sep | "After" time study of QA's Jama work (3 weeks) |
| Sep to Oct | E2E framework; QA workshop; nightly cloud tests move to it |
| Oct to Dec | Standard pipeline and bench pools; firmware and cloud jobs moved; December polling off except nightly safety check, 1-week spot check, handoff docs, final demo |

Dates Jun 2024 to Dec 2024 are [you said]; month-level steps are [prep] and flagged CONFIRM.
