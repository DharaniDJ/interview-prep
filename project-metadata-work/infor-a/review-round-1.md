# Review round 1 (infor-a)

Files reviewed: README.md, 00-context.md, 01-spring-cloud-kafka-outbox.md, glossary.md in project-metadata/infor. Prep files read fully: infor/00-overview.md and infor/01-spring-cloud-kafka-outbox.md (safe mode, sections 0 to 9, question groups A to R). Also read: coverage-map.md, term-map.md, handover-v1.md.

Overall: the metadata is deep. Every prep section and question group A to R has a home, and the lint prints 0 violations. The problems are (1) section 16 turns the prep's own critic-review history into project incidents, (2) several unsourced dates and one unconfirmed "mistake" story stated as fact, (3) ownership and coaching text that survived, (4) hedge words and source notes, (5) a few flows and facts a new engineer would ask for.

## Counts

| Item | Count |
|---|---|
| Open questions: must | 3 |
| Open questions: should | 13 |
| Rule violations | 17 |
| Coverage-map rows spot-checked | 34 (all 34 matched the DELIV text, except the notes in R1-01, R1-02, R1-07) |
| Lint | 0 violations |
| number_coverage.py | 37 of 570 figures missing; only R1-13 matters (the rest are section numbers, other projects' figures, or prep-doc housekeeping) |
| Earlier questions | not applicable (round 1) |

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R1-01 | must | 01 section 16 (rows 2 to 10) | 01 prep section 7 (review log of the prep document), section 3.6, 3.9, 3.14, 3.10 | Rows "Design review", "Test design" and "Eureka timing review" present findings of the prep document's critics as events in the project, with a date column of "Design review". The prep records these as pitfalls found while writing the study document, not as project incidents. Which of them really happened in the project? A reader will think the team hit each one. | Keep in section 16 only what the prep states as an event (the first staging drill and its loss). Move the other rows to section 18 or section 10 as "pitfalls the design avoids" with the reason, or state the date and source for each as a real event. Remove the "early estimate of 3 to 4 minutes" row (it is a prep-document revision, not a project fact). |
| R1-02 | must | 01 sections 16 (last paragraph), 20 (rows Feb, "Feb to Mar 2022"), 21 (lesson 6); 00-context section 8 | 01 prep N5, section 3.11, "Things only you can answer" 9 and 16; overview section 3 | (a) The paragraph "an early design assumption was that ordering was solved by the key alone... two relays could send out of order" and lesson 6 "Plan ordering first" are stated as fact. The prep marks this story as unconfirmed and gives an alternative. Is it a project event or a design reason? (b) The timeline puts "first drill finds the dual-write loss" in "Feb to Mar 2022" and the outbox "built over a few weeks". The prep dates only "outage drills in April" and "Feb to May" for the whole project. Is the first dual-write drill the same run as drill A, or an earlier run? (c) Section 16 says "early 2022" for the first drill, the timeline says Feb to Mar, section 13 and 17 say April. | Rewrite (a) as a design reason ("two relays at once could send rows out of order, so there is one active relay") with no story. For (b) and (c) use only prep dates: Feb to May 2022 project, drills April 2022, handoff May 2022; say the first drill ran before the outbox in the same staging setup, with no month. Remove "a few weeks" or tie it to the prep line "weeks, not days". |
| R1-03 | must | 01 sections 10 (table "Config" row) and 13 (Contract tests), 7.2, 19 | 01 prep 3.14, Q9, P1, N4, "Things only you can answer" 14 | The text contradicts itself on contract tests. Section 7.2 says there is a JSON Schema per event type with publisher and consumer tests. Section 13 says the first version "may have added these later than ideal". Section 19 lists "add contract tests from day one" as future work and says there is no enforced schema. Did contract tests exist in project 1, and did they run in the CI pipeline? | State one position: what existed (a JSON Schema file per event type; tests in publisher and consumer builds; whether CI ran them) and what was missing. Add the Q9 failure path: a renamed field breaks consumer parsing, the events go to the dead-letter topic, and the dead-letter alert fires. |
| R1-04 | should | 01 section 7.3, 9.6 last paragraph | 01 prep 3.8 (which APIs had keys), Q4, "Things only you can answer" 13, 21 | Section 7.3 says the payroll-sync call uses an idempotency key (the event ID), and that schedule sync uses a conditional update on the shift's version. The prep says only that the WFM APIs and the email provider were the main ones with keys, and the conditional update is marked as a question. Which calls had keys, exactly? What does the conditional update compare, and what does the core API return on conflict (the text uses 409 in section 9.4)? | Say which of the four calls had a key, and for each key who generated it and where it was stored. For the conditional update give the condition and the response codes, or list it as "not recorded". |
| R1-05 | should | 01 sections 4, 9 (no flow), 5 | 01 prep 3.2 (consumer table), K1, K2, R8, R13 | There are no flows for the other four billboard actions: post an open shift, pick up, request a swap, cancel. Each needs its trigger, who is told, and which table changes. Also missing: how compliance decides a change is "late" (what notice time it compares, against which posted schedule), how consent for a swap is captured, how the premium-pay amount or pay code is chosen, and what the consent log row holds. | Add one short flow per action (trigger, steps, events published, consumers that react, failure path). Add a compliance-rules subsection with what the prep records (1.25 times pay within 10 hours; predictability pay for late employer changes; swaps need written consent) and list the rest as "not recorded". |
| R1-06 | should | 01 section 6.2, 9.2 | 01 prep 3.4 (attempts column), 3.6, 3.13 | The outbox table has an attempts column "used only for metrics and the stuck-row alert". When is it incremented? The relay steps in 9.2 never update it, and the stuck-row alert depends on it. Also: does the relay query skip PARKED rows (the partial index covers only PENDING), and how does a person set a row to PARKED or back? | Add the step where attempts is changed (or say the relay does not change it and the alert uses another signal). Add one line on PARKED handling in the runbook. |
| R1-07 | should | 01 section 10 (retry arithmetic), 9.4 | 01 prep E4, E6, G3, O6, O7 | The prep answers "why not retry forever" (it blocks the partition, other shift changes wait) and "why not a bigger buffer or retry in the API". The buffer answer is in section 18, but the retry-forever reason for ordinary errors is only implied. A new reader cannot see why the default is 6 retries and not unlimited. | Add the reason to section 10: unlimited retry is used only for "core is down" errors; for bad data or permanent errors it would block the partition and delay every other change on it. |
| R1-08 | should | README.md (Resume bullets) | 00-overview section 6 (originals of bullets 2, 3 and 4) | Rule 5 asks for the bullets word for word. The README gives the earlier wording only for bullet 1. The overview lists the original wording of bullets 2, 3 and 4 as well, including the label "LFSO Module:" and the "30%" coverage figure (the model reads it as 30 percentage points, 42% to 72%). | Add the earlier wording of bullets 2 to 4 under the current wording, and one line on what "30%" means. |
| R1-09 | should | 01 section 22 | 01 prep N5 (13 minutes), N8, section 6 | Section 22 lists figures that do not really conflict (a prep-document estimate that was revised; "none" for drill B; "5 microservices" wording). Real differences in the sources are missing: the 87% loss figure against "most events" wording; the 13-minute loss window against the 15-minute drill; the 600 per second ceiling against the 300 per second drain; Kafka retention "7 days, I believe"; the 50 ms and 1.2 s figures against "about a second". | Keep only genuine differences, neutral wording. Delete the Eureka early-estimate row and the "None" row. |
| R1-10 | should | handover-v1.md; 01 sections 2, 4, 14; 00-context sections 6, 7 | RULES 3.4 and 8.7 | The handover says no design details were added. These are not in the prep: "the core WFM product was a large, older system" (01 section 2); "Compliance and payroll staff" as users (section 4); "Maven" as the build tool (00-context 7; prep 02 marks the build tool as unconfirmed); "Docker containers on EC2" stated as fact in 00-context and 01 section 14 (prep has it as a question); "mostly remote" and "to start a master's degree" (00-context 6; prep marks both as questions); the Feb to Mar dates. | Either cite the prep line for each, or remove it, or list it in the handover as an added detail. |
| R1-11 | should | glossary.md; 01 Glossary | 00-overview section 7, 01 prep section 3 | Terms used in the text with no definition: ACL, TLS and SASL, JWT, p95, min in-sync replicas, replication factor, rebalance, consumer lag, circuit breaker, vacuum and HOT update, Flyway, Testcontainers, Toxiproxy, Micrometer, Resilience4j, Debezium, Kafka Connect, FCM and APNs, predictability pay, staff group, severity, Workbrain, Infor Design System, JSONB, aggregate. The glossary has no public link for ShedLock, Flyway, Testcontainers or Resilience4j, which the text relies on. | Add these terms to glossary.md and public links for the tools the prep names (the prep lists some under "not fetched directly"; add the official project pages). |
| R1-12 | should | 01 section 14 (Build, CI/CD) | 01 prep 3.16, overview 03 (Jenkinsfile stages) | Section 14 says "the same pipeline-as-code pattern as project 3" and nothing else. A new engineer cannot say which stages built a service image, ran Testcontainers tests, and deployed to dev, QA and staging, or who ran the production pilot deploy. | Add the stage list for a service build from the prep or from file 03's stages, or state "not recorded". |
| R1-13 | should | 00-context section 10 | 00-overview N19 | The section is called "Shared numbers model" but omits the figure ~700,000 timecard-day rows per two-week pay period (50,000 times 14), which number_coverage.py lists. It also omits the bullet 2 to 4 figures that the context file claims are one shared set (for example 5 resources, 12 endpoints). | Add the 700K row with its math, or limit the heading to the figures it holds. |
| R1-14 | should | 01 section 8 (Configuration, flags, environments) and section 5 (Environments) | 01 prep 3.12, 3.16, overview 5 N4 | There is no table of what differs by environment: dev, QA, staging, pilot. The text mentions a stub push and email provider and anonymized events only in staging, and the config server profiles (dev, qa, staging, prod) without per-profile differences. | Add a short environment table (what runs there, which provider, which data, who deploys, whether drills ran). |
| R1-15 | should | 01 section 12 (cost) | RULES template section 12 | The section has no cost line. Storage growth and polling load are covered, but nothing says whether the pilot's infrastructure cost, broker count cost, or the outbox's storage cost was recorded. | Add "cost: not recorded in the sources" or a derived estimate with the math (events per day times about 1 KB times 7 days), clearly derived. |
| R1-16 | should | 01 section 15 and 10 | 01 prep 3.13, G2, D6 | Alert thresholds are "model" values, but section 15 does not say what each signal protects (which failure it catches) or who is paged. A new operator cannot tell which alert fires for which drill. | Add a column "failure it catches" mapped to drills A, B and C and the stuck-row case. |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| 01:13 | "The wider rollout came after the engineer left in May 2022." | 3.1 and 3.3 (one person's part; "the engineer") |
| 01:668 | "...walked through with the team before the engineer left in May 2022." | 3.1, 3.3 |
| 01:682 | "The backlog-age and dead-letter alerts were proposed by the engineer and run by the platform's monitoring." | 3.3 (credit) |
| 01:803 | "The engineer had not used Kafka before, so read the producer settings documents and built a small demo..." | 3.3 (learning story of one person) |
| 01:804 | "...reviewed by the senior engineer" and "The engineer leaves at the end of May" (row "May 2022") | 3.3 |
| 01:813 | Lesson 3 and lesson 7 ("Learning fast: read the producer settings documents, build a small demo") describe one person's learning | 3.3 |
| 01:736 | "Claims to avoid: ..." paragraph (what not to say) | 3.3 (interview-room advice) |
| 01:277 | "(the platform default, as recalled)" | 3.7 source note and 3.4 facts only |
| 01:287 | "The company's API gateway may have sat in front of this one." | 3.4 facts only; hedge |
| 01:631 | "The first version may have added these later than ideal; earlier contract tests would have been better." | 3.4; hedge; contradicts 7.2 (see R1-03) |
| 01:637 | "A security-group rule blocked the services from all brokers (or the brokers were stopped)" | 3.4; hedge |
| 01:667, 00-context:87 | "(for example on EC2)" | 3.4; hedge |
| 01:180, 01:548, 00-context:83 | "the model value is 12", "(model values)", "(the model value for the new services)" | 3.7 (a label that works as a tag); use one rule for model figures (state once in 00-context and in section 17) |
| 00-context:75 | "The person left at the end of May 2022 (for example to start a master's degree)." and "The first months were mostly remote." | 3.1 ("the person"), 3.4 (unsourced reason and unconfirmed fact) |
| 01:234, 268 to 270, 405, 418, 478 to 482, 535, 540 to 541, 674 to 680, 758 | Upper-case status values PENDING, SENT, PARKED, DONE, UNKNOWN, FAILED used as names | 4.2 (constant names); write "the pending status", "the sent status" in plain words |
| 01:829 | A "## Glossary" section after section 22 | 5 (infor-a owns glossary.md, so project files do not end with their own Glossary; the template has 22 sections) |
| 00-context:3 | "Numbers are one consistent model: every figure in every Infor file comes from the same set" | 3.7 (source note about the prep's model) |

Checked and clean: no names, aliases, ticket IDs, internal URLs, class or package names, or Amazon terms found beyond the lint. Example record values in section 6.1 (tenant, shift, store and employee example IDs) read as sample data and are not real identifiers; keep or generalize at the writer's choice.

## Coverage spot-check (34 rows)

Checked against the DELIV text: Title and speaker; 0.2 bullets; 0.3 numbers; 0.4 defaults; 1 One story; 2 Company context; 3 Timeline; 4 Team; 5 N0; N1 to N9; 6 Suggested bullets; 7 Glossary; 8 Sources; prep 01 SAFE MODE; 3.1; 3.2; 3.3; 3.4; 3.5; 3.6; 3.7; 3.8; 3.9; 3.10; 3.11; 3.12; 3.13; 3.14; 3.15; 3.16; question groups B, C, D, E, G, J, K, O, Q, R; Components; Decisions; Known gaps; Metrics. All have matching text. Exceptions: question N5 (R1-02), Q9 (R1-03), E6 (R1-07), K1 and K2 compliance depth (R1-05), M2 handover (covered in 14), and Q12 "weeks, not days" (covered but dated in R1-02). The coverage map marks section 6 of the overview "covered" while the originals of bullets 2 to 4 are missing (R1-08).

## Completeness against template

| Template section | Verdict |
|---|---|
| 1 Summary | Good (the summary is 3 paragraphs, longer than 5 to 8 sentences but fine) |
| 5 Architecture | Good. Environments thin (R1-14) |
| 6 Data model | Good. attempts and PARKED gap (R1-06) |
| 7 Interfaces | Good. Key ownership gap (R1-04) |
| 9 Flows | Flow A to G are detailed. Missing the four other billboard actions (R1-05) |
| 12 Performance and cost | Cost missing (R1-15) |
| 14 CI/CD | Thin (R1-12) |
| 16 Incidents | Wrong content (R1-01) |
| 22 Different figures | Weak (R1-09) |

## Consistency

- Contract tests: 7.2 and 13 against 19 (R1-03).
- First-drill timing: 16 "early 2022", 20 "Feb to Mar", 13 and 17 "April" (R1-02).
- Drill A is described as the first drill in section 2 and as the repeat run in sections 1 and 17. State once that the first (dual-write) run and the outbox run used the same setup (R1-02).
- Section 1 and 12 give throughput 300 per second; section 17 also gives 600 per second as a ceiling. Consistent, but see R1-09.

## Design details added beyond the prep files

Non-Amazon line. These are not listed in handover-v1.md (see R1-10). None contradicts the prep, but each is unsourced: "large, older system"; compliance and payroll staff as users; Maven; Docker on EC2 as fact; "mostly remote"; the reason for leaving; "Feb to Mar" first drill and "a few weeks" build; the "Design review" incident rows. Details that fit the prep and public docs and are acceptable: Spring Cloud and Kafka behaviors from the official docs, Eureka timing arithmetic, the partial-index and vacuum notes.
