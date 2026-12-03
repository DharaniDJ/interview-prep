# Response round 1: line rheem-b

D2 = rheem/02-e2e-test-framework.md, D3 = rheem/03-regression-pipelines.md. Lint: 0 violations.

## Open questions

| ID | What changed | Where | Status |
|---|---|---|---|
| R1-01 | Added why overnight hours count as 0 working days (nobody attends); stated that the 2.5-day figure is QA's plan figure and is not broken into runs, minutes, benches, waits or reruns; showed the 40 x 5 min = about 3.3 bench-hours check; added a row in section 22 | D3 sections 17, 22 | not recorded in any source |
| R1-02 | Said the 70% is lock time, not itemised; 10 of 24 hours is about 42%; other lock users named (release-candidate and hand-started runs); per-bench or per-pool and which runs counted not recorded | D3 sections 12, 22 | not recorded in any source |
| R1-03 | Removed the "replaced about 2 days of manual checks" claim from the flow; stated that the cloud API suite already ran nightly and that the manual checks replaced by a staging-deploy run are not named; section 22 row added | D3 sections 9.6, 22 | not recorded in any source |
| R1-04 | Flow now says: report first, gate as the plan, blocking is the cloud team's call, December state not recorded; section 22 row updated | D3 sections 9.6, 22 (3.4, 5.6 and 18 already say the same) | not recorded in any source |
| R1-05 | Added a "How new tests were picked" column to the suite size table | D3 section 6 | resolved |
| R1-06 | Stated what is recorded (bench heaters locked per job from October; the like-for-like cloud tests ran on simulated heaters and never used benches; simulator lane takes no bench lock) and that per-test allocation of simulated heaters and accounts is not recorded | D2 sections 6.1, 9.8, 10 | not recorded in any source |
| R1-07 | Added a reconciliation note: 330 and 380 are nightly; 420 is all automated cases; cases tagged extended run only on release candidates; per-lane per-trigger counts not recorded; whether 380 includes bench runs not recorded; section 22 row added | D2 sections 12, 22 | not recorded in any source |
| R1-08 | Added the math: 1.5 days x 8 hours = 12 hours; (12 - 3) / 12 = 75%; 8-hour day is implied | D2 section 17 | resolved |
| R1-09 | Added the list of BLOCKED reasons the sources record and where the reason is stored; complete fixed list stated as not recorded | D2 section 9.2 | resolved |
| R1-10 | Added an example model matrix record (placeholders for limits) | D2 section 6.1 | resolved |
| R1-11 | Added lease record fields (serial, account, device kind) and release rule (end of test, also on failure); pool file layout not recorded | D2 section 6.1 | resolved |
| R1-12 | Added a table of four checks with limits, verdicts and disagreement rule; start point of each timer stated as the tap in the example timeline, exact start per limit not recorded | D2 section 9.1 | resolved |
| R1-13 | Added reset mismatch rule (BLOCKED) and the link to the one retry; wait limit not recorded | D2 section 9.1 | not recorded in any source |
| R1-14 | One statement: phone count, models, bench count and install path not recorded | D2 section 5.4 | not recorded in any source |
| R1-15 | Kept the three rows as facts with the same wording as section 10; removed the "model stories" wording; dates not recorded | D2 section 16 | resolved |
| R1-16 | Added section 22 rows: device kind (lab test heaters only versus bench plus simulator) and "a few" versus about 3 a morning | D2 section 22 | resolved |
| R1-17 | Added that spot-check size and dispute settlement are not recorded | D2 section 9.7 | not recorded in any source |
| R1-18 | Added parallelism derived from figures: 380 x 2 min = about 760 min; 760 / 300 = 2.5, so at least about 3 in parallel; real count not recorded | D2 section 9.8 | not recorded in any source |
| R1-19 | Rewrote sharding as version 1 (by tag, split by count) and version 2 (by past run time, average for new tests, durations from the Jenkins report) | D3 section 9.12 | resolved |
| R1-20 | Stated that bench jobs set the inner timeout above the 8-hour default (example about 12); exact value not recorded | D3 section 8 | resolved |
| R1-21 | Added an example bench resource record | D3 section 6 | resolved |
| R1-22 | Stated that flash retry has the same shape as the setup retry, whether one rule is not recorded; tool name not recorded | D3 section 9.3 | not recorded in any source |
| R1-23 | Added "date not recorded" for the firmware release candidate | D3 section 3.3 | not recorded in any source |
| R1-24 | Added "count not recorded" for escaped bugs | D3 section 9.8 | not recorded in any source |
| R1-25 | Added the bottleneck sentence; marked flashing and check share and lab layout not recorded | D3 section 12 | not recorded in any source |
| R1-26 | Added an end-to-end trace of one result, test to Jama, with seven numbered steps | D3 section 9.13 | resolved |

## Rule violations

| ID | What changed | Where | Status |
|---|---|---|---|
| V1-01 | Real-world check column and verdicts removed; table now lists terms and meanings | D2 section 2.4 | resolved |
| V1-02 | Wording-advice paragraph removed | D2 section 2.4 | resolved |
| V1-03 | Rephrased as "The figure is a trend; labels are human" | D2 section 9.7 | resolved |
| V1-04 | Replaced with "Limits of each figure" facts | D2 section 17 | resolved |
| V1-05 | Now "No source records that a hire was planned" | D2 section 17 | resolved |
| V1-06 | Now "Run counts depend on the simulator" | D2 section 5.3 | resolved |
| V1-07 | Now "An example: about 2 minutes ..." | D2 section 12 | resolved |
| V1-08 | Removed the "prep material" and "model stories" sentence | D2 section 16 | resolved |
| V1-09 | Incident rows 1 to 3 kept as facts with dates not recorded; same wording as section 10 | D2 sections 10, 16 | resolved |
| V1-10 | Wording-advice paragraph removed | D3 section 2.2 | resolved |
| V1-11 | "In a model story" removed | D3 section 9.9 | resolved |
| V1-12 | "The first row is a model story" removed | D3 section 16 | resolved |
| V1-13 | Replaced with "Limits of each figure" facts | D3 section 17 | resolved |
| V1-14 | Resume reference and fallback text rewritten as plain figures | D3 section 22 | resolved |
| V1-15 | Real-world check column and verdicts removed | D3 section 2.2 | resolved |

## Design details added

Example model matrix record, lease record fields and release rule (derived from the prep code sketch), example bench resource record, check table limits (examples from the prep), parallelism arithmetic (derived from prep numbers), 40 x 5 min check, 8-hour working day (implied by 1.5 days = 12 hours), 380 x 2 min arithmetic, reset-mismatch rule (derived from the prep: reset that never reports is BLOCKED), BLOCKED reason list (from prep), end-to-end result trace (assembled from the prep and the sections of both files). No new figure beyond derived math.
