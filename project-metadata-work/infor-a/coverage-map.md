# Coverage map (infor-a)

## ROOT/infor/00-overview.md

| Prep file | Section or question | Topic | Where covered | Status |
|---|---|---|---|---|
| 00-overview | Title and speaker line | Company, role, dates, location | 00-context.md sections 1, 6 | covered |
| 00-overview | Files table | The four project files | README.md Files; 00-context.md section 9 | covered |
| 00-overview | Important (no access to internal systems) | Source and model-number notes | 00-context.md intro | covered |
| 00-overview | 0. SAFE MODE | What to say before confirming | | skipped: ownership or coaching |
| 00-overview | 0.1 Rules for the room | Interview advice | | skipped: ownership or coaching |
| 00-overview | 0.2 Resume bullets with numbers | The four bullets (weights and number-strength columns skipped: ownership or coaching) | README.md Resume bullets | covered |
| 00-overview | 0.2 No-number fallback | Alternative bullet wording | | skipped: ownership or coaching |
| 00-overview | 0.3 The numbers to say | Claims and how measured (0 lost, 3 drills, 1 s, 5 services, 6 defects, 96 blocks, 42 to 72, 40%, 5 resources, 180 tests, 50%, 650K, 3 s to 150 ms) | 01 sections 1, 12, 13, 17; 00-context.md sections 4, 10 | covered |
| 00-overview | 0.4 Safe default for each open item | Facts: pilot, tools, client size, Kafka Connect, ION, remote, release windows | 01 sections 1, 3, 14, 20; 00-context.md sections 4, 6, 8 | covered |
| 00-overview | 0.5 Who did what | Ownership split | | skipped: ownership or coaching |
| 00-overview | 0.6 Safe behavioral answers | Decisions and design reasons | 01 sections 18, 21; 00-context.md section 8 | covered |
| 00-overview | 0.7 Never say | Coaching list; absolutes | 01 section 17 (claims to avoid) | covered |
| 00-overview | 1. One story, four parts | Four parts, diagram | 00-context.md section 9; README.md | covered |
| 00-overview | 2. Company and product context | Infor, AWS, ION, Hyderabad, WFM, LFSO, Concierge, IDS, billboard, Fair Workweek | 00-context.md sections 1 to 3 | covered |
| 00-overview | 3. Timeline | Year timeline | 00-context.md section 8; 01 section 20 | covered |
| 00-overview | 4. Team and people | Roles and ways of working | 00-context.md section 5 | covered |
| 00-overview | 5. Numbers model: Shared N0 | Client size and interval arithmetic | 00-context.md sections 4, 10 | covered |
| 00-overview | 5. Bullet 1 N1 to N9 | Services, event types, load, drills, latency, cleanup | 01 sections 5, 12, 13, 17 | covered |
| 00-overview | 5. Bullet 2 N10 to N14 | Defects, coverage, tests, regression defects | 02-lfso-defects.md (infor-b); summary in README.md and 00-context.md section 9 | covered |
| 00-overview | 5. Bullet 3 N15 to N19 | API size, release effort, tests, merges, test data | 03 file (infor-c); N19 incl. 700K timecard-day rows in 00-context.md section 10 | covered |
| 00-overview | 5. Bullet 4 N20 to N24 | Dashboard data, blocking, pool size | 04 file (infor-d); summary in README.md | covered |
| 00-overview | 6. Suggested bullets and why each changed | Bullet wording | README.md (current and earlier wording of bullets 1 to 4, meaning of 30%); verdicts skipped | covered |
| 00-overview | 7. Glossary in simple words | Terms | glossary.md (all terms, merged) | covered |
| 00-overview | 8. Sources | Public sources | glossary.md Public references | covered |
| 00-overview | 9. Review log | Prep review history | | skipped: ownership or coaching |

## ROOT/infor/01-spring-cloud-kafka-outbox-part-1.md and -part-2.md

| Prep file | Section or question | Topic | Where covered | Status |
|---|---|---|---|---|
| 01 | Title and resume bullet | Bullet 1 and its earlier wording | README.md | covered |
| 01 | SAFE MODE (bullet, numbers, words) | Safe numbers and plain definitions | 01 sections 1, 17; glossary.md | covered |
| 01 | Safe 60-second version | Short summary | 01 section 1 | covered |
| 01 | Safe STAR speech | Situation, task, action, result, lessons | 01 sections 1, 2, 9, 17, 21 | covered |
| 01 | Safe answers for the risky questions | Facts behind did-you-architect, promise, counting, at-least-once, pilot, outages, five services, CDC, order, push | 01 sections 3, 9, 10, 13, 17, 18 | covered |
| 01 | 0. Read this first | Does the bullet make sense; bullet-check table | 01 section 5 (stack versions); verdicts skipped | covered |
| 01 | 0. Facts from the docs that shape the design | Dual write, relay may send twice, polling vs CDC, producer settings, Kafka 3.0 defaults, Spring Kafka 2.8 handling | 01 sections 2, 7.4, 10 | covered |
| 01 | 0. Suggested bullet | Bullet wording | README.md | covered |
| 01 | 1. The 60-second version | Model summary with 39K loss and 1.2 s | 01 sections 1, 2 | covered |
| 01 | 2. Main STAR speech: Situation | Billboard, four destinations, five services | 01 sections 1, 2, 4, 5 | covered |
| 01 | 2. Main STAR speech: Task | Reliable events, shared piece | 01 section 3 | covered |
| 01 | 2. Main STAR speech: Action | First version, first drill, outbox, relay, consumers, drills | 01 sections 2, 9, 13 | covered |
| 01 | 2. Main STAR speech: Result | Drill results, trade-off, rollout | 01 sections 1, 13, 17 | covered |
| 01 | 2. Main STAR speech: Lessons learned | Four lessons | 01 section 21 | covered |
| 01 | 3.1 The flow, step by step | Diagram and flow | 01 sections 5, 9.1 | covered |
| 01 | 3.2 The five services and eight event types | Table, payroll, premium-pay flag, keys, why compliance cares | 01 sections 4, 5 | covered |
| 01 | 3.3 The event envelope | Fields and rules | 01 section 6.1 | covered |
| 01 | 3.4 The outbox table | Columns, indexes, Debezium mapping | 01 section 6.2 | covered |
| 01 | 3.5 The publisher side | Row lock, same transaction | 01 section 9.1 | covered |
| 01 | 3.6 The relay | Rules, code behavior, points to know, producer config, timeouts | 01 sections 7.4, 8.2, 9.2 | covered |
| 01 | 3.7 Cleanup and table growth | Cleanup, vacuum, partitioning, 7 days | 01 sections 6.6, 12 | covered |
| 01 | 3.8 The consumer helper | Processed-events, on conflict, offset, late events, side effects, push states | 01 sections 6.3, 6.5, 9.3, 9.5, 9.6 | covered |
| 01 | 3.9 Consumer errors and the dead-letter topic | Backoff, classification, poll budget, DLT sharing, outage handling | 01 sections 9.4, 10 | covered |
| 01 | 3.10 The platform parts | Eureka, config server, gateway, why Eureka | 01 sections 7.1, 8.1, 9.7, 14, 18 | covered |
| 01 | 3.11 The first version and why it lost events | Four breaks and arithmetic | 01 section 2 | covered |
| 01 | 3.12 The drills | Drills A, B, C and count check | 01 section 13 | covered |
| 01 | 3.13 Monitoring | Signals, alerts, failure each catches | 01 section 15 | covered |
| 01 | 3.14 How I tested it | Unit, integration, outage, contract | 01 section 13 | covered |
| 01 | 3.15 Security | Kafka, ACLs, tenant, secrets | 01 section 11 | covered |
| 01 | 3.16 Deploy | Image, Flyway, library, stages, rollout | 01 sections 8.5, 14 | covered |
| 01 | 4. Question bank (intro) | Safe-mode note | | skipped: ownership or coaching |
| 01 | A1 to A3 | What is an outbox, problem, gateway | 01 sections 2, 7.1 | covered |
| 01 | B1 to B11 | Design walk, five services, events vs REST, CDC, Kafka transactions, 2PC, after-commit listener, listen to yourself, library, one topic, full state | 01 sections 5, 6.1, 9, 18 | covered |
| 01 | C1 to C7 | Producer settings, defaults, min in-sync replicas, order, why order, retention, max block | 01 sections 7.4, 8.4, 9.6, 9.2, 18 | covered |
| 01 | D1 to D6 | Relay loop, single relay, throughput, mark after ack, database load, stuck row | 01 sections 9.2, 12, 15, 18 | covered |
| 01 | E1 to E9 | Duplicates, sources, side effects, poison message, DLT replay, retries, core API down, manual ack, out-of-order | 01 sections 8.3, 9.3 to 9.6, 10 | covered |
| 01 | F1 to F4 | Event data, format, schema evolution, multi-tenancy | 01 section 6.1 | covered |
| 01 | G1 to G6 | Outages covered, Kafka a day, consumer beyond retention, stale Eureka, config down, refresh | 01 sections 3, 8.1, 9.7, 10 | covered |
| 01 | H1 to H2 | Load tested, throughput limits | 01 section 12 | covered |
| 01 | I1 to I2 | Kafka security, gateway checks | 01 sections 7.1, 11 | covered |
| 01 | J1 to J4 | Outbox tests, duplicate tests, counting zero, realistic drill | 01 section 13 | covered |
| 01 | K1 to K4 | Requirement source, Fair Workweek, stakeholders, latency trade-off | 01 sections 3, 4, 9.8 to 9.12 | covered |
| 01 | L1 to L2 | Deadline, scoping | 01 sections 3, 20 | covered |
| 01 | M1 to M2 | Who did what, handover | 01 section 14 (runbook handover); who-did-what skipped | skipped: ownership or coaching |
| 01 | N1 to N6 | Behavioral: trade-off, learning, convincing, ownership, mistake, ambiguity | 01 sections 3, 16, 18, 21 | covered |
| 01 | O1 to O9 | Hard follow-ups: architected, guarantee, size, fair drill, 87%, retry, buffer, what breaks, platform | 01 sections 3, 10, 12, 13, 16, 17, 18, 19 | covered |
| 01 | P1 to P2 | Improvements and 100 times scale | 01 sections 12, 19 | covered |
| 01 | Q1 to Q14 | Row backoff, new relay, approved after cancelled, two pickups, core down, push timeout, rebalance, ShedLock, schema rename, 10 events/s, latency decision, learning time, two brokers, peak source | 01 sections 3, 9, 10, 12, 18, 20 | covered |
| 01 | R1 to R16 | Lock type, 409, push dead-letter, per-instance pause, slow API, request timeout, sequence vs commit, reversal, pay-code mapping, shared DLT, probe rate, missing topic, late premium pay, REST vs events, idempotency compared, duplicate rule | 01 sections 9, 10, 13, 18 | covered |
| 01 | 5. Technical notes: Components | Component table and ownership | 01 section 5 (ownership column skipped) | covered |
| 01 | 5. Decisions and trade-offs | Decision table | 01 section 18 | covered |
| 01 | 5. Known gaps | Nine gaps | 01 section 19 | covered |
| 01 | 6. Metrics with justification | N1 to N9 | 01 section 17 | covered |
| 01 | 6. Arithmetic checks | Checks and derived numbers | 01 sections 10, 17 | covered |
| 01 | 6. Do not claim | Claims to avoid | 01 section 17 | covered |
| 01 | 7. Review log | Prep review history | | skipped: ownership or coaching |
| 01 | 8. Things only you can answer | Questions to the person | | skipped: ownership or coaching |
| 01 | 9. Sources | Public sources | glossary.md Public references | covered |
| 01 | 3.2 other billboard actions (open shift, pickup, swap, cancel) | Flows and compliance rules | 01 sections 9.8 to 9.12 | covered |
| 01 | 7 Review log, section 6 of 00-overview review notes | Critic history (pitfalls kept as design reasons) | 01 section 10 (Pitfalls the design avoids) | covered |
