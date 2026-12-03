# Response round 2 (infor-a)

| ID | What changed | Where | Status |
|---|---|---|---|
| R2-01 | Summary, flows, timeline now give one position: staging drills in April 2022, pilot (limited rollout) before the end of May 2022, wider rollout after | 01-spring-cloud-kafka-outbox-part-1.md s1; 01-spring-cloud-kafka-outbox-part-2.md s14, s20 | resolved |
| R2-02 | Added payload table for all 8 event types; premium pay flagged fields derived from project 3 timecard line | 01-spring-cloud-kafka-outbox-part-1.md s6.1 | resolved (derived) |
| R2-03 | Lateness rule with math on the prep example, rest rule source (core schedule read), per-location rules (10 h at 1.25 and 1.5) | 01-spring-cloud-kafka-outbox-part-2.md s9.12 | resolved (derived) |
| R2-04 | Client call table, idempotency key behaviour, 409 and 422 answers, two-manager case | 01-spring-cloud-kafka-outbox-part-1.md s7.1 | resolved (derived) |
| R2-05 | One position: schema files by convention, no every-build contract tests in version 1; tests are future work | 01-spring-cloud-kafka-outbox-part-1.md s7.2; 01-spring-cloud-kafka-outbox-part-2.md s13, s19, s21 | resolved |
| R2-06 | Who-is-told table; open shift and pickup steps filled | 01-spring-cloud-kafka-outbox-part-2.md s9.12, s9.8, s9.9 | resolved (derived) |
| R2-07 | Consent capture: swap request event is the record, approval records the manager, no separate coworker event | 01-spring-cloud-kafka-outbox-part-2.md s9.12 | resolved (derived) |
| R2-08 | Pay code and hours only; multiplier in location rule; payroll maps the amount | 01-spring-cloud-kafka-outbox-part-1.md s5; 01-spring-cloud-kafka-outbox-part-2.md s9.12 | resolved (derived) |
| R2-09 | Docker containers on EC2 in the platform team AWS environments | 01-spring-cloud-kafka-outbox-part-2.md s14; 00-context s7 | resolved (model value) |
| R2-10 | Dev and QA cells filled; per-profile differences listed | 01-spring-cloud-kafka-outbox-part-1.md s8.5 | resolved (derived) |
| R2-11 | Paging rule: owning on-call, severity per alert | 01-spring-cloud-kafka-outbox-part-2.md s15 | resolved (derived) |
| R2-12 | Arithmetic 31 s + 15 x 30 s = about 8 min; outage about 30 min; how to tell them apart | 01-spring-cloud-kafka-outbox-part-2.md s15 | resolved |
| R2-13 | 2 to 3 instances, 12 threads ceiling, derived thread need, type mix stated as not fixed | 01-spring-cloud-kafka-outbox-part-1.md s5 | resolved (derived); type mix not recorded in any source |
| R2-14 | Header, 14-day key retention, response classes | 01-spring-cloud-kafka-outbox-part-1.md s7.3 | resolved (derived) |
| R2-15 | Integration tests in stage 1 on a Docker-capable agent | 01-spring-cloud-kafka-outbox-part-2.md s14 | resolved (derived) |
| R2-16 | Kafka default 7 days (168 h), dead-letter same; row removed from s22 | 01-spring-cloud-kafka-outbox-part-1.md s6.6; 01-spring-cloud-kafka-outbox-part-2.md s22 | resolved |
| R2-17 | First drill window February to early April 2022; same setup and script | 01-spring-cloud-kafka-outbox-part-2.md s16, s20 | resolved (derived) |
| R2-18 | Example row per table and a dead-letter record | 01-spring-cloud-kafka-outbox-part-1.md s6.5a | resolved (derived) |
| R2-19 | Decision points line added to flows B to K | 01-spring-cloud-kafka-outbox-part-2.md s9.2 to s9.12 | resolved |
| R2-20 | The 30 named as one 30 s back-off wait | 01-spring-cloud-kafka-outbox-part-2.md s10 | resolved |
| R2-21 | 25 terms and 8 links added | glossary.md | resolved |
| R2-22 | Role table with checks | 01-spring-cloud-kafka-outbox-part-2.md s11 | resolved (derived) |
| R2-23 | Consent log and current-state kept at least 3 years, never cleaned by the 7 or 14 day jobs; ordinance link in glossary | 01-spring-cloud-kafka-outbox-part-1.md s6.6 | resolved (derived design choice) |
| R2-24 | 0.83 s and 0.33 s math, drill volumes in MB, 12 million rows | 01-spring-cloud-kafka-outbox-part-2.md s12 | resolved |
| R2-25 | Upper bound wording and reason added | 00-context s10 | resolved |
| R2-26 | Split into part-1 (s1 to 8) and part-2 (s9 to 22); s1 cut to 8 sentences; README lists parts | both parts; README.md | resolved |
| V2-01 | Effort-share paragraph removed from 00-context; coverage-map citation removed | 00-context s8; coverage-map | resolved |
| V2-02 | Summary no longer says "not recorded"; same position as s14 | 01-spring-cloud-kafka-outbox-part-1.md s1 | resolved |
| V2-03 | "senior engineer who led the design" became "the design lead" | 01-spring-cloud-kafka-outbox-part-2.md s4 (part 1) | resolved |
| V2-04 | Credit wording removed from Services decision row | 01-spring-cloud-kafka-outbox-part-2.md s18 | resolved |
| V2-05 | Reviewer credit removed from timeline | 01-spring-cloud-kafka-outbox-part-2.md s20 | resolved |
| V2-06 | Persuasion anecdote removed from lesson 3 | 01-spring-cloud-kafka-outbox-part-2.md s21 | resolved |
| V2-07 | All system-related "not recorded" removed; unknown items stated as derived design | both parts | resolved |
| V2-08 | "Honestly" removed | 01-spring-cloud-kafka-outbox-part-2.md s18 | resolved |
| V2-09 | "honest promise" and "Be honest" reworded | 01-spring-cloud-kafka-outbox-part-2.md s21 | resolved |
| V2-10 | Summary rewritten with V2-02 | 01-spring-cloud-kafka-outbox-part-1.md s1 | resolved |
| V2-11 | Fair Workweek paragraph in s4 trimmed to a pointer | 01-spring-cloud-kafka-outbox-part-1.md s4 | resolved |
| V2-12 | Role row reworded to design and code reviews | 00-context s5 | resolved |
| V2-13 | Coverage row for 0.2 now skips weights and number-strength columns | coverage-map | resolved |
| V2-14 | Hand-over design-detail line updated | handover-v1.md | resolved |
| R1-01 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| R1-02 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| R1-03 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| R1-04 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| R1-05 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| R1-06 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| R1-07 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| R1-08 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| R1-09 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| R1-10 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| R1-11 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| R1-12 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| R1-13 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| R1-14 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| R1-15 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| R1-16 | Status per review round 2 table; remaining open parts closed by the R2 rows above | see R2 rows | resolved |
| (no ID) | Stale file names fixed: README Files table and 00-context section 9 now list 02-lfso-defects-part-1/-part-2, 03-erp-rest-apis-jenkins-part-1/-part-2 and 01 parts; 04 unchanged | README.md; 00-context.md | resolved |

## Design details added (rule 3.4)

Payload fields of seven event types; client call table with status codes; idempotency-key storage; lateness and rest rule mechanics (previous shift read from the core schedule); who-is-told table; paging rule; roles and claims; Docker containers on EC2; dev and QA data and per-profile differences; integration tests in stage 1 on a Docker agent; 14-day receiver key retention; consent log retention of at least 3 years; thread count estimate (about 25 ms per event is a derived assumption); example rows; first drill window (February to early April 2022); pilot window (late April to May 2022).

## Not recorded in any source

Exact pilot date; real partition counts, alert thresholds and retention values of the platform; event-type mix of the drill load; real consent-log retention period.
