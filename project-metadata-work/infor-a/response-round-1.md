# Response round 1 (infor-a)

Files: README.md, 00-context.md, 01-spring-cloud-kafka-outbox.md, glossary.md in project-metadata/infor. Lint: 0 violations.

## Open questions

| ID | What changed | Where | Status |
|---|---|---|---|
| R1-01 | Section 16 now holds only the first staging drill (dual-write loss, month not recorded). The seven design-review rows, the test-design row and the Eureka estimate row moved into a new "Pitfalls the design avoids" table, worded as design reasons, not events. The "early estimate" row is gone. | 01 sections 10, 16 | resolved |
| R1-02 | The first-version ordering story became a design reason (one active relay per service; key alone does not order two relays). Timeline now uses only the sourced dates: Feb to May 2022 project, drills April 2022, handoff May 2022. The first drill is placed "before April 2022, same staging setup, month not recorded". "A few weeks" is now "weeks, not days". Lesson 6 rewritten. | 01 sections 10, 16, 20, 21; 00-context 8 | resolved |
| R1-03 | One position: JSON Schema per event type, publisher and consumer tests in the builds; whether v1 had them is not recorded. Added the Q9 failure path (renamed field, dead-letter topic, alert). Future-work and lesson 7 reworded to match. | 01 sections 7.2, 13, 19, 21 | resolved |
| R1-04 | Section 7.3 says which calls take a key (WFM core schedule and timecard APIs, email provider; push none), where the key comes from (event ID created with the outbox row) and where it is stored. The conditional update's condition is stated; response codes other than the conflict are not recorded. | 01 section 7.3 | resolved |
| R1-05 | Added flows H (open shift), I (pickup), J (swap), K (cancel) and a compliance-rules table. Who exactly is told, the lateness threshold, consent form, and pay-amount selection are listed as not recorded. | 01 sections 9.8 to 9.12 | not recorded in any source |
| R1-06 | The relay step 6 now adds one to attempts on the head row at each failed run. Added: the relay query skips parked rows; a person sets parked and back to pending by hand. | 01 sections 6.2, 9.2 | resolved |
| R1-07 | Added "Why not retry forever" ahead of the retry arithmetic. | 01 section 10 | resolved |
| R1-08 | README now gives the earlier wording of bullets 2 to 4 and what "30%" means. | README.md | resolved |
| R1-09 | Section 22 rewritten with real differences only (87% against "most events"; 13 of 15 minutes; 300 against 600 and 360 per second; retention 7 days; 50 ms and 1.2 s against "about a second"). Eureka and "None" rows removed. | 01 section 22 | resolved |
| R1-10 | Removed or sourced each unsourced detail: "large, older system", compliance and payroll staff as a user row, "mostly remote", the reason for leaving, "for example on EC2", the Feb to Mar dates. Maven kept with its source (the project 3 pipeline) in 00-context. Added details are listed below. | 01 sections 2, 4, 14, 20; 00-context 6, 7, 8 | resolved |
| R1-11 | Added 28 glossary terms (all terms listed in the review, plus idempotency key, outbox library, starter, ShedLock) and 13 public links (ShedLock, Flyway, Testcontainers, Toxiproxy, Resilience4j, Micrometer, Kafka docs, PostgreSQL partial index and HOT, JWT, FCM, APNs, Spring Security). The project file's own glossary was merged into glossary.md. | glossary.md | resolved |
| R1-12 | Section 14 lists the pipeline stages (build and tests and quality gate; image; QA deploy and API tests; release job to staging; production by the platform team after a change request). Service-specific stages are not recorded. | 01 section 14 | not recorded in any source |
| R1-13 | Added the 700K timecard-day rows (50,000 times 14) and one row each for the other projects' headline figures. Heading shortened to "Shared numbers". | 00-context section 10 | resolved |
| R1-14 | Added an environment table: dev, QA, staging, pilot, with provider, data, deployer and drills. Per-profile setting values are not recorded. | 01 section 8.5 | not recorded in any source |
| R1-15 | Added a cost paragraph: no cost was recorded; a derived upper bound for outbox storage with the math (10 per second times 86,400 times about 1 KB, 7 days, about 6 GB). | 01 section 12 | not recorded in any source |
| R1-16 | The alert table has two new columns: failure it catches (mapped to drills A, B, C and the stuck row) and who is paged (not recorded). | 01 section 15 | resolved |

## Rule violations

| ID | What changed | Where | Status |
|---|---|---|---|
| V-01 to V-06 | "the engineer left", "proposed by the engineer", the learning story, "the senior engineer" credit rows, lessons 3 and 7 (one person's learning) removed or made neutral | 01 sections 1, 14, 15, 20, 21 | resolved |
| V-07 | "Claims to avoid" paragraph replaced by a neutral "Limits of the claims" paragraph | 01 section 17 | resolved |
| V-08 to V-12 | Hedges removed: "as recalled", "may have sat in front", "may have added later", "or the brokers were stopped", "for example on EC2" | 01 sections 6.6, 7.1, 13, 14; 00-context 7 | resolved |
| V-13 | "model value" labels removed; one note in 00-context says "about" marks an estimate or drill figure | 01 sections 5, 6.3, 10, 15, 17; 00-context | resolved |
| V-14 | "the person left" and "mostly remote" removed | 00-context section 6 | resolved |
| V-15 | Upper-case status values written as lowercase words | 01 throughout | resolved |
| V-16 | Project-file Glossary section removed; terms merged into glossary.md | 01, glossary.md | resolved |
| V-17 | "Numbers are one consistent model" sentence replaced | 00-context intro | resolved |

## Design details added beyond the prep files

- The relay adds one to attempts on a failed head row (R1-06). The prep only says the column is for metrics and the stuck-row alert.
- A person sets a row to parked, and back to pending, by a hand-run update (R1-06). The prep says "by hand".
- The idempotency key's origin (a UUID created with the outbox row) and storage (R1-04), from the envelope design.
- The conditional update's condition (R1-04), from how a conditional update on a version works.
- A derived storage upper bound (R1-15), with the math shown.
- The pipeline stage list (R1-12), copied from the project 3 file's pipeline, applied by the prep line "same Jenkinsfile pattern".
- Flows H to K (R1-05): steps follow from the prep's event and consumer tables; no new numbers.
- Glossary definitions and public links (R1-11), from public documentation.

## Not recorded in any source

Exact pilot date and whether it reached wider production; who is told for each billboard action; the lateness threshold and consent form in compliance; the pay-amount rule; real per-environment setting values; who is paged by each alert; whether the first version had contract tests; the first drill's month; platform's real Kafka retention; hosting platform; infrastructure cost.
