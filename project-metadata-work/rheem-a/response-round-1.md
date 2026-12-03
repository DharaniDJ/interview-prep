# Response to review round 1: rheem-a

Files changed in DELIV/rheem: README.md, 00-context.md, 01-jenkins-jama-sync-service.md, glossary.md. Work files updated: coverage-map.md (new rows at the end), term-map.md and extra-terms.txt (no new internal terms), this file.

Section numbers below are for 01-jenkins-jama-sync-service.md ("01") unless noted. "Added" means a design detail added beyond the prep files (rule 3.4); it fits the prep and is listed again at the end.

## Open questions

| ID | What changed | Where | Status |
|---|---|---|---|
| R1-01 | Gave the version 1 worst case 10 + 1.5 + 1.9 = about 13.4 min and said the 12.5 is the measured 90th percentile just below it. Gave the window (each 2-week window, up to about 210 builds = 15 x 14) and said the exact count is not recorded. Said the median parts are rounded and add up to about 3.5 min. Listed the other figures in section 22 | 01 s12, s17, s22 | resolved |
| R1-02 | Added the split of about 520 calls (about 500 updates, 10 pages, 1 create, about 9 for checks and comments) and the time math: 1.5 + 0.1 + 1.3 + 1.7 + 0.1 = about 4.7 min. States the 5 minutes include the 1.5 min of Jenkins archiving; the time without it is about 3.2 min (listed in s22) | 01 s12, s22 | resolved |
| R1-03 | Said the group list comes from config next to the plan id (automated groups only). Said what happens with no automated group (event failed, chat alert) and with a group added later (QA adds the id). Added | 01 s8, s9.3 | resolved |
| R1-04 | Said the expected count is the case count of the included groups, read from Jama after the create call; the interval and limit stay "every few seconds, with a time limit" because the sources give no numbers; the retry reuses the saved cycle id and continues at the readiness check. Added | 01 s9.3 step 5, s10, s22 | resolved |
| R1-05 | One wording everywhere: the cloud tests also used a simulated heater; who built it is not recorded | 00-context s4, s6, s12 | resolved |
| R1-06 | Added a numbered flow for the poller: state (the events table and its unique key), the per-job call, the plan guess from the job name against the mapping patterns, the first poller, the fixed poller with build-number tracking, and the freestyle polling (30 x 6 x 24 = 4,320 calls). Added | 01 s9.5 | resolved |
| R1-07 | Removed every inline uncertainty note. The three incidents are told as part of the project story in s16 and s21. All gaps are in one "Not recorded in any source" table | 01 s7.5, s9.5, s10, s16, s21, s22 | resolved |
| R1-08 | Added example records: an event, an events-table row, a results-table row and a key-cache row, using the prep's example values and describing names in words | 01 s6.2 | resolved |
| R1-09 | Added keys and constraints, what "counts" holds, the daily purge and cache invalidation. Added | 01 s6.2 | resolved |
| R1-10 | Added a reply table: saved 202, duplicate 202, bad signature 401, stale event 401, malformed body 400, unmapped job 202. The prep gives only "rejected" for the stale case and nothing for the malformed body and the unmapped job; those replies are added | 01 s7.1 | resolved |
| R1-11 | Added flows G (replay), H (new job or plan), I (QA after a sync) and J (a manager reads a cycle during a sync), each with trigger and numbered steps, and a text diagram for G. Added | 01 s9.7 to s9.10 | resolved |
| R1-12 | Said where product and version come from (build environment and pipeline arguments), the product value for each team, that nightly builds have no version, and what happens with an empty version on a release-candidate build. Added | 01 s9.1 | resolved |
| R1-13 | Said how the throttle, threads, lease and retention were chosen: the sources record no derivation for the 5 calls a second, the 4 threads and the 90 days, and Jama's real limit is not recorded. Added reasons for the lease, window, timeout, poll and dead limit in s18 | 01 s8, s18, s22 | not recorded in any source: how 5 calls a second and 4 threads were chosen, and Jama's real limit |
| R1-14 | Added a retry table (failure, retryable, where, schedule, limit) and how call-level backoff relates to the event schedule and the 24-hour dead limit | 01 s10 | resolved |
| R1-15 | Said INPROGRESS is never used, and gave the status for all-skipped, mixed and no-report cases | 01 s7.4 | resolved |
| R1-16 | Added storage math: 15 x 35 = about 525 rows a day; x 90 = about 47,000 rows. VM and database size listed as not recorded | 01 s12, s22 | resolved |
| R1-17 | Said the split is not recorded and derived it: about 1 release-candidate build a week against about 105 synced events a week (15 x 7); December about 10 a day from about 12 jobs | 01 s12 | resolved |
| R1-18 | Added sample sizes as derived math (about 210 builds per latency window; about 750 results in the "before" study) and listed the exact counts as not recorded | 01 s17, s22 | resolved |
| R1-19 | Added the stages, image tag with the build number, rollback by starting the earlier image, the sandbox run before each release, and that the approver is not recorded. Added | 01 s14 | resolved |
| R1-20 | Added a signal table (signal, meaning, alert condition, who reads it) and the content of the unmapped summary (s9.9). Conditions without a source are marked as not alerting. Added | 01 s15, s9.9 | resolved |
| R1-21 | Added one table with every timing and size setting; unknown values marked not recorded | 01 s8 | resolved |
| R1-22 | Added a table for the deployment of Jama, Jenkins and the host, with plan sizes from the numbers model (40/120/50 and 140/200/80) and "not recorded" for the rest | 01 s5 | resolved |
| R1-23 | Said the engineering group size, the number of engineers and interns and the number of release teams are not recorded; kept the three teams and the 35 framework-written cases | 00-context s4, 01 s22 | not recorded in any source: engineering team size, number of interns, number of release teams |
| R1-24 | Listed the named negative cases per level. Counts, coverage and sandbox size are marked not recorded | 01 s13, s22 | resolved |
| R1-25 | Added an example comment, the difference between a step note and a comment, the cycle description examples, and that the cut length is not recorded | 01 s7.3 | resolved |
| R1-26 | Added the grouping rule (key read from the start of the name), the comment order (worst first), and why the same key cannot come from two jobs in one build. Added | 01 s7.4 | resolved |
| R1-27 | Added decision rows for signing helper, workers, throttle, lease, time window, notify timeout, poll interval, retention and dead limit, each with options and why; where the sources give no reason the row says so | 01 s18 | resolved |
| R1-28 | Added the full-model bullet wording, the N16 two-source difference and the 3.4 / 8.4 / 12.5 rounding differences | 00-context s11, 01 s22 | resolved |
| R1-29 | Added the missing terms (WireMock, Testcontainers, Mockito, Micrometer, Actuator, JSON Patch, triage, evidence bundle, shard, bench health check, sweeper, dead event, unmapped list, reconcile, dispatcher) and four public links | glossary.md | resolved |
| R1-30 | Added a requirements table: requirement, value, result (measured or design limit). No availability target was set | 01 s3 | resolved |

## Rule violations

| ID | What changed | Where | Status |
|---|---|---|---|
| V-01 | Removed the sentence | 01 s7.5 | resolved |
| V-02 | Removed the sentence | 01 s9.5 | resolved |
| V-03 | Removed the qualifier | 01 s10 | resolved |
| V-04 | Removed the sentence; s16 now lists the incidents as project history. The two design-review rows moved to s18 | 01 s16, s18 | resolved |
| V-05 | Removed "(if it happened)" | 01 s21 | resolved |
| V-06 | Replaced the "claims" list with plain statements of what each figure covers | 01 s17 | resolved |
| V-07 | Removed the sentence | 00-context s1 | resolved |
| V-08 | Kept the evidence column, dropped the strength ranking | 00-context s9 | resolved |
| V-09 | Kept both bullet versions word for word; replaced the verdict table with plain facts behind the figures | README.md | resolved |
| V-10 | Removed "(written by the rheem-b line)" | README.md | resolved |
| V-11 | Resource-style names replaced by words | 01 s5, s7.3 | resolved |
| V-12 | Removed the note about the source material; the figures are described as one consistent set | 00-context s10 | resolved |

## Design details added beyond the prep files

- Endpoint replies: 400 for a malformed body, 202 for an unmapped job, 401 for a stale event.
- Group ids live in config next to the plan id; failure when a plan has no automated group.
- How the expected run count is obtained, and that the retry reuses the cycle id.
- The poller: what state it kept, the plan guess against the mapping patterns, the fixed poller's per-job build-number call.
- Flows G, H, I and J (replay, new job or plan, QA after a sync, manager during a sync).
- Source of product and version in the pipeline, and the empty-version case.
- Keys, constraints, daily purge and cache invalidation in the data model.
- INPROGRESS never used; statuses for all-skipped and no-report builds.
- Image tag with the pipeline build number and rollback by the earlier image.
- Alert table (queue age, claimed count, 429 counter as signals without a recorded threshold).
- Comment ordering, example comment and cycle description text.
- Reasons for the lease, window, timeout, poll interval, dead limit and worker count in s18 (derived from prep numbers; no new numbers).
- Derived figures: 13.4 min worst case, 4.7 min big build, 525 rows a day, 47,000 rows, 210 builds, 750 results, 4,320 calls.
