Note (round 2): DELIV file is split. "D n" means section n of 03-erp-rest-apis-jenkins-part-1.md (sections 1 to 9) or part-2.md (sections 10 to 22 and Glossary).

# Coverage map (infor-c). Prep file: infor/03-erp-rest-apis-jenkins.md. DELIV file: infor/03-erp-rest-apis-jenkins.md ("D").

| Prep file | Section heading or question | Topic in plain words | Where covered | Status |
|---|---|---|---|---|
| 03 | Title, resume bullet, speaker, team | Bullet text, team | D top, 4 | covered |
| 03 | SAFE MODE: say this part | What to say or avoid in the room | n/a | skipped: ownership or coaching |
| 03 | SAFE MODE: Bullet (weight, numbers you may say) | Short bullet and safe numbers | D top, 1, 17 | covered |
| 03 | SAFE MODE: Safe 60-second version | Summary of the project | D 1, 2 | covered |
| 03 | SAFE MODE: Safe STAR speech (Situation, Task, Action, Result, Lessons) | Facts behind the story | D 2, 3, 9, 17, 21 | covered |
| 03 | SAFE MODE: Safe answers for the risky questions (50% of what, measured, regression on every merge, Jenkins to prod, endpoints, test authorship, vendor, gateway, data size, why REST, hardest part, failed export, correction, huge file, holidays, design ownership, differently) | Facts behind each answer | D 7, 9, 12, 13, 14, 17, 18, 19, 21 | covered |
| 03 | 0. Read this first: does the bullet make sense? (table of bullet parts, verdicts) | Realism check of bullet wording | D 17 (Scope of the numbers), 14 (release ownership) | covered |
| 03 | 0. Facts from the docs that shape the design (1 to 8: ION and BODs, API gateway, problem details, idempotency header, Jenkins declarative, quality gate, springdoc, REST Assured) | Public platform facts | D 5 | covered |
| 03 | 0. Suggested bullet | Short bullet and why | D top | covered (why-it-changed is coaching: skipped: ownership or coaching) |
| 03 | 1. The 60-second version (model) | Summary with model numbers | D 1 | covered |
| 03 | 2. Main STAR speech: Situation | Client, data sources, nightly files, slow releases | D 2 | covered |
| 03 | 2. Task | Contract, design roles | D 4, 14 | covered (ownership wording: skipped: ownership or coaching) |
| 03 | 2. Action | Design choices, pipeline | D 7, 9 | covered |
| 03 | 2. Result | Numbers, remaining hours | D 17 | covered |
| 03 | 2. Lessons learned | Lessons | D 21 | covered |
| 03 | 3.1 The flow, step by step | Architecture diagram | D 5 | covered |
| 03 | 3.2 The 12 endpoints and design notes | Endpoint table and rules | D 7 | covered |
| 03 | 3.3 A batch request and its errors; split of checks; very large inputs | Request, errors, 413, chunks | D 7, 9.2 | covered |
| 03 | 3.4 Service code (controller, envelope, row checks, problem handler, idempotency, JDBC upsert) | Behavior of the code | D 6, 7, 9.2, 9.3 | covered |
| 03 | 3.5 Async jobs and partial failures (statuses, two passes, claim SQL, heartbeat, fencing, ordering, error rows) | Job lifecycle | D 9.3, 10 | covered |
| 03 | 3.6 Mapping problems (ERP to WFM) | Mapping table and time rules | D 9.6 | covered |
| 03 | 3.7 Timecards and the payroll export (snapshot, cursor, corrections, one open export, check numbers, premium pay) | Export flow | D 9.4, 9.5 | covered |
| 03 | 3.8 The Jenkins pipeline (Jenkinsfile sketch, notes, time table) | Pipeline stages and rules | D 9.7 to 9.10, 14 | covered |
| 03 | 3.9 The API tests (REST Assured sketch, split, who wrote them, test data rules) | Test design | D 13 | covered (who wrote them: covered as team facts, no names) |
| 03 | 3.10 Security | Auth, tenant, PII | D 7, 11 | covered |
| 03 | 3.11 Deploy and run | Deploy, timeline, pilot, client testing | D 8, 14, 15, 20 | covered |
| 03 | 4. Intro (safe mode note) | Coaching note | n/a | skipped: ownership or coaching |
| 03 | 4A: A1 to A5 | WFM, ERP data, volume driver, timecard, RESTful | D 2, 6, Glossary | covered |
| 03 | 4B: B1 to B9 | PUT, status codes, 202, 207, pagination, errors, docs, no DELETE, compatibility | D 7, 10 | covered |
| 03 | 4C: C1 to C7 | REST vs files, ION, Kafka, async job, crash, partial success, idempotency key | D 9.2, 9.3, 10, 18 | covered |
| 03 | 4D: D1 to D8 | Data types, format, decimals, pay codes, time zones, DST, PII, unknown store | D 6, 9.2, 9.6 | covered |
| 03 | 4E: E1 to E9 | Multibranch, fail causes, quality gate, credentials, two merges, parallel, Jenkins ownership, staging, same image | D 5, 9.7 to 9.10, 14 | covered |
| 03 | 4F: F1 to F8 | Pyramid, REST Assured, merge speed, flaky, data, async tests, contract tests, unit vs API | D 12, 13 | covered |
| 03 | 4G: G1 to G6 | Cutoff, failed export, snapshot, corrections, overload, monitoring | D 9.4, 9.5, 10, 15 | covered |
| 03 | 4H: H1 to H5 | Import speed, JDBC vs JPA, indexes, offset cost, scaling | D 12 | covered |
| 03 | 4I: I1 to I4 | Auth, scopes, tenants, PII in logs | D 7, 11 | covered |
| 03 | 4J: J1 to J4 | Stakeholders, requirements, hardest requirement, out of scope | D 3, 4, 7, 21 | covered |
| 03 | 4K: K1 to K3 | Deadline, planning, what was cut | D 14, 20 | covered |
| 03 | 4L: L1 to L3 | Team, code review, QA | D 4, 13 | covered |
| 03 | 4M: M1 to M6 | Trade-off, influence, learning, ownership runbook, disagreement, differently | D 18 (working decisions), 19, 21 | covered |
| 03 | 4N: N1 to N10 | 50% detail, not counted, sample size, shifting work, 8 hours left, prod hand-off, tests, bug catching, 15 minutes, merge cost | D 12, 13, 17, 21 | covered |
| 03 | 4O: O1 to O3 | Future work, events or ION, faster pipeline | D 12, 19 | covered |
| 03 | 4P: P1 to P22 | Export side effect, double pay, worker crash, 2 GB file, ordering, REST vs BODs, folded runs, jar between agents, nightly switch, live build check, flaky rate, design ownership, pilot timing, coverage rule, PUT, idempotency race, Sonar scope, acknowledgement twice, lease length, 16 to 8 lines, volume vs dashboard numbers, DST week | D 9, 10, 12, 13, 17 | covered (P12 ownership part: skipped: ownership or coaching) |
| 03 | 4R: R1 to R16 | Module layout, commit source, claim race, correction example, open export, lease takeover, nightly image, agent use, premium approval, lock wait, 200 vs 409, premium after export, REST vs Kafka, idempotency compare, repeated hour, rollup vs Web Workers | D 9, 10, 18 | covered |
| 03 | 5. Technical notes: Components | Components table | D 5 | covered |
| 03 | 5. Decisions and trade-offs | Decision table | D 18 | covered |
| 03 | 5. Known gaps | Improvements | D 19 | covered |
| 03 | 6. Metrics with justification (table) | Metrics | D 12, 17 | covered |
| 03 | 6. Arithmetic checks | Math | D 17 | covered |
| 03 | 6. Do not claim | Claims to avoid | D 17 (Scope of the numbers) | covered |
| 03 | 7. Review log | History of prep reviews | D 16 (design problems found) | covered |
| 03 | 8. Things only you can answer [CONFIRM] (items 1 to 30) | Unconfirmed facts | D 7, 8, 9, 11, 14, 15, 17 (settled as plain facts); unknowns listed in response-round-3.md | covered |
| 03 | 9. Sources | Public references | D Glossary (Public references) | covered |
| 00 | Overview (context only): numbers N0, N15 to N19, timeline, team | Context | D 2, 4, 12, 20 | covered |

## Round 1 updates (no prep rows removed)

| Prep file | Section heading or question | Topic in plain words | Where covered | Status |
|---|---|---|---|---|
| 03 | 7 Review log: design pitfalls | Pitfalls the final design avoids | D 10 (Failure modes the design avoids); D 16 is Not applicable | covered |
| 03 | P21 and overview N20 | 645,000 vs 650,000 dashboard figure | D 17, D 22 | differs: see section 22 |
| 03 | 3.7 acknowledgement example | 699,812 records, 4,861,233.25 hours | D 9.4 rules | covered |
| 03 | 3.3 error list and response shapes | Response fields | D 7 (Response fields) | covered |
| 03 | A3, A1, 3.1 labor standards | Forecast to staff chain | D 2, glossary | covered |
| 03 | 9 Sources | ION API SDK and springdoc features links | D glossary public references | covered |
| 03 | 3.9 who wrote the tests, M2 to M5, P12 | Authorship and personal stories | D 13, 18 (team facts only) | skipped: ownership or coaching |
