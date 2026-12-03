# Response round 2: line rheem-b

D2 = rheem/02-e2e-test-framework.md, D3 = rheem/03-regression-pipelines.md. Lint: 0 violations. Non-Amazon line: rule 3.4 used, with the math shown in the text.

## Open questions

| ID | What changed | Where | Status |
|---|---|---|---|
| R2-01 | Derived math added: 40 x 1.29 = about 51 runs x 5 min = about 4.3 bench-hours; 2.5 days x 8 h = 20 attended hours; 20 h / 51 = about 23 min per run, about 18 min not test time. Example split (flash 5, setup 3, watching and logs 5, waiting for a bench 5) labelled as an illustration. Replaced the 3.3 bench-hours check. | D3 sections 17, 22 | resolved |
| R2-02 | Showed 42% nightly + about 6% release-candidate (10 h / 7 days = 1.4 h a day) = about 48%; other about 22% (about 5.3 h a day) from hand-started and rerun jobs. Defined the 70% as the average over benches of lock hours / 24, reserved benches not counted. Only the split inside the 22% stays unrecorded. | D3 sections 12, 17, 22 | resolved |
| R2-03 | Said the "2 days" in the deploy answer is the same figure as the app and cross-layer 2 watched days (about 16 h at 8 h a day, now about 5 h unattended). Added 200 x 2 min = 400 min = about 6.7 serial hours; about 2.2 h at 3 heaters; 1 to 2 hours implies about 3 to 4 heaters or a subset. | D3 sections 9.6, 22 | resolved |
| R2-04 | One sentence for the cloud result state (report first, gate was the plan, December state not recorded) used in 5.6, 9.6, 18 and as a plain statement in 22. Conditional removed from 9.6 step 3. | D3 sections 5.6, 9.6, 18, 22 | not recorded in any source |
| R2-05 | Added design: pool file of simulated heaters with serial number and owning staging account, Java lease with an always-closing block, pool size = parallelism, same pool file in the simulator lane, bench lock from October only in the bench lane; shared accounts were the August cause. Removed "not recorded" in 6.1, 9.8 and 10. | D2 sections 6.1, 9.8, 10 | resolved |
| R2-06 | Added reconciliation (assumes all 140 firmware cases are in the nightly tag): 380 - 330 = 50 extra runs (40 firmware, about 10 cloud and app); 420 - 330 = 90 extended-only; 330 - 140 = about 190 of 280 cloud and app cases nightly; smoke 15 x 3 / 2 = about 22, so about 20 cases at most. | D2 section 12; D3 section 12; D2 section 22 | resolved |
| R2-07 | Rewrote: each limit counts from the end of the previous check. Gave 0.9 s, 6.4 - 0.9 = 5.5 s and 11.2 - 6.6 = 4.6 s, plus the from-the-tap times. Removed the "not recorded" sentence. | D2 section 9.1 | resolved |
| R2-08 | Replaced the all-in-5-hours math: 380 - 180 = 200 results x 2 min = 400 min; 400 / 300 = 1.3, so at least 2 side by side; bench lane 180 x 5 / 2 = 7.5 h on about 2 benches; smoke and deploy estimates use about 3 heaters. | D2 section 9.8 | resolved |
| R2-09 | Derived reset time: 5 - 0.2 = about 4.8 min on a bench, 2 - 0.2 = about 1.8 min on the simulator. Wait limit is above these (value not recorded). Order: wait, one setup retry, BLOCKED. | D2 section 9.1 | resolved |
| R2-10 | The six reasons of the 9.2 table are the closed list. Removed "complete fixed list is not recorded" and fixed section 10 wording. | D2 sections 9.2, 10 | resolved |
| R2-11 | Added the working rule: the QA lead decides a dispute; a Product bug label needs a linked bug ticket and a free-text note. Spot-check row count stays unrecorded (owner-only). | D2 section 9.7 | resolved |
| R2-12 | A flash failure is a setup error: first try plus one retry, then BLOCKED. Vendor tool name stays unrecorded. | D3 section 9.3 | resolved |
| R2-13 | Q4 2024 release candidate (October to December, after the October pools); exact date not recorded. Timeline row updated. | D3 sections 3.3, 20 | resolved |
| R2-14 | Bound added: at most 140 - 40 = 100 escaped-bug tests for firmware, at most 420 - 210 = 210 for the project. Exact count unrecorded. | D3 section 9.8 | resolved |
| R2-15 | Added 7.5 h test time in 10 h = 25% overhead; 16.8 x 0.75 = about 12.6 h = about 52% of 24 h. Reworded so the reset inside the 5 minutes is not counted twice (the 2.5 h is flashing, health checks and reset time beyond the per-test reset). | D3 section 12; D2 section 12 | resolved |
| R2-16 | Count rule: 3 teams x 3 triggers = 9 + about 3 special = 12; counts job definitions, a bench pool is a setting (pool runs share one definition); 1 - 12 / 45 = about 73%. | D3 sections 5.6, 17, 18 | resolved |
| R2-17 | Added before 8 of 24 h, after 16.8 of 24 h, ratio 16.8 / 8 = about 2.1. | D3 sections 2.1, 12, 17 | resolved |
| R2-18 | Added versioning design: published Java library with major.minor version, pinned in each job's build file, fix reaches a job when its version is raised. | D2 sections 8, 9.10 | resolved |
| R2-19 | Added test account design: created by the cloud team, one heater per account, reused and never deleted; cleanup is the per-test reset plus before and after reads. | D2 section 9.12 | resolved |
| R2-20 | Added 175 x 12 = 2,100 h at the old speed versus about 525 h; saving about 1,575 h; 495 / 12 = about 41 tests at the old speed. | D2 section 17 | resolved |
| R2-21 | Defined a match (same status on both jobs on the same build, every difference has a cause, flaky tests in quarantine not counted); 7 nights means about 3 or 4 per job, a test is compared only if it ran in both, a missed night is run again. | D3 section 9.7 | resolved |
| R2-22 | Stated that the pipeline retry covers fetch, health check and flash and the framework retry covers lease and reset; neither wraps a failed check; at most one retry at each level. | D3 sections 8, 10; D2 section 8 | resolved |
| R2-23 | Added the plugin mechanism: state kept in the controller's configuration, a resumed build keeps its lock, a failed build is re-run per shard and takes a new lock. | D3 sections 5.4, 9.10 | resolved |
| R2-24 | Weekly suite is the set of cases that run on both device kinds; bench-only tests are not in it; a difference is a differing verdict; case count not recorded. | D2 section 9.6 | resolved |
| R2-25 | The cloud deploy pipeline calls the Jenkins remote build trigger (REST) after a successful deploy and passes the build version. | D3 sections 5.6, 9.6 | resolved |
| R2-26 | Added headroom math: doubled firmware suite 7.5 x 2 = 15 h + 2.5 h = about 17.5 h on 2 benches; on 4 benches 15 / 2 + 2.5 = about 10 h. Ties to the more-benches item. | D3 section 19 | resolved |

## Earlier questions

| ID | What changed | Where | Status |
|---|---|---|---|
| R1-01 | See R2-01 | D3 sections 17, 22 | resolved |
| R1-02 | See R2-02 | D3 sections 12, 17, 22 | resolved |
| R1-03 | See R2-03 | D3 sections 9.6, 22 | resolved |
| R1-04 | See R2-04. The December state is known only to the owner. | D3 sections 5.6, 9.6, 18, 22 | not recorded in any source |
| R1-05 | Already resolved in round 1; unchanged | D3 section 6 | resolved |
| R1-06 | See R2-05 | D2 sections 6.1, 9.8, 10 | resolved |
| R1-07 | See R2-06 | D2 sections 12, 22; D3 section 12 | resolved |
| R1-08 | Already resolved; unchanged | D2 section 17 | resolved |
| R1-09 | See R2-10 | D2 sections 9.2, 10 | resolved |
| R1-10 | Already resolved; unchanged | D2 section 6.1 | resolved |
| R1-11 | Already resolved; allocation per test added in R2-05 | D2 section 6.1 | resolved |
| R1-12 | See R2-07 | D2 section 9.1 | resolved |
| R1-13 | See R2-09 | D2 section 9.1 | resolved |
| R1-14 | Already one statement; phone, bench and pool counts stay with the owner | D2 section 5.4 | not recorded in any source |
| R1-15 | Already resolved; unchanged | D2 section 16 | resolved |
| R1-16 | Already resolved; unchanged | D2 section 22 | resolved |
| R1-17 | See R2-11 | D2 section 9.7 | resolved |
| R1-18 | See R2-08 | D2 section 9.8 | resolved |
| R1-19 | Already resolved; unchanged | D3 section 9.12 | resolved |
| R1-20 | Already resolved; unchanged | D3 section 8 | resolved |
| R1-21 | Already resolved; unchanged | D3 section 6 | resolved |
| R1-22 | See R2-12 | D3 section 9.3 | resolved |
| R1-23 | See R2-13 | D3 sections 3.3, 20 | resolved |
| R1-24 | See R2-14 | D3 section 9.8 | resolved |
| R1-25 | See R2-15 | D3 section 12; D2 section 12 | resolved |
| R1-26 | Already resolved; unchanged | D3 section 9.13 | resolved |

## Rule violations (no IDs in the review; all fixed)

Authorship and contribution wording removed or reworded in D2 (reviews now "an engineer on the framework side", the author-share in the new-cases row dropped) and D3 (library maintainers; two sentences dropped). Source-note wording in D2 and D3 section 22 reworded to "another description" or "other wording"; the interview-safe references removed. The two conditional rows in D3 section 22 are plain two-figure statements.

## Design details added (rule 3.4)

Pool file and lease for simulated heaters (D2 6.1); versioning as a published major.minor library (D2 8, 9.10); account creation and reuse (D2 9.12); weekly comparison set (D2 9.6); dispute rule and label rule (D2 9.7); retry nesting (D2 8, D3 8, 10); remote build trigger for the staging deploy (D3 5.6, 9.6); job-count rule and pool as a setting (D3 5.6, 17, 18); definition of the 70% and of a match in the comparison week (D3 12, 9.7); lock plugin state mechanism (D3 5.4); example split of the 18 minutes per run (D3 17, labelled as an illustration); all derived numbers show their math in the text.
