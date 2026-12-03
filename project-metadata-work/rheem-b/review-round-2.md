# Review round 2: line rheem-b (Rheem projects 2 and 3)

D2 = DELIV/rheem/02-e2e-test-framework.md, D3 = DELIV/rheem/03-regression-pipelines.md. Read in full: D2, D3, review-round-1.md, response-round-1.md, RULES.md, and the prep files rheem/02, rheem/03 (top-level; full-model differs only by the SAFE MODE block and speech headings, checked in round 1) plus the overview number table (N1 to N17).

Checks run: lint 0 violations. number_coverage.py: 8 of 444 figures missing, all section numbers ("3.6", "3.7") or "700 words" in prep headings. None matter. Coverage walk: prep 02 sections 3.1 to 3.8 and questions A1 to Q8; prep 03 sections 3.1 to 3.9 and questions A1 to Q8, K3b, P1 to P19. Every round-1 DELIV fix was re-read in place.

## Counts

| Item | Count |
|---|---|
| Open questions, must | 7 |
| Open questions, should | 19 |
| Rule violations | 15 |
| Earlier questions (R1-01 to R1-26) | resolved 11, partly 15, not 0 |
| Earlier rule violations (V1-01 to V1-15) | all 15 resolved (checked by search in D2 and D3: no "Real-world check", "model story", "Wording that fits", "What not to claim", "numbers model" left) |

Of the 14 items the writer marked "not recorded in any source", 12 are reopened below because the prep numbers or rule 3.4 settle them or part of them (R1-01, 02, 03, 06, 07, 13, 17, 18, 22, 23, 24, 25 = R2-01, 02, 03, 05, 06, 08, 09, 11, 12, 13, 14, 15). Two stay owner-only because only the person can know the fact: phone, bench and pool counts (R1-14), and the December state of the cloud gate (R1-04; R2-04 only asks for one consistent sentence). Exact counts that stay owner-only after reopening: spot-checked rows, escaped bugs, flash tool name, wait limit value.

## Open questions

Reopened items first (R2-01 to R2-15, each names the earlier ID), then new gaps (R2-16 to R2-26).

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R2-01 | must | D3 17, 22 (earlier R1-01) | 03 N13, K3, C1 | The 2.5 attended days is called "not itemised". The prep numbers settle most of it. Firmware 140 cases give about 180 bench runs (ratio about 1.29). Before: 40 cases x 1.29 = about 51 runs x 5 min = about 255 min = about 4.3 bench-hours. 2.5 days x 8 h = 20 attended hours. 20 h / 51 runs = about 23 min per run, so about 18 min per run is not test time. What is that time? | Add this math to D3 17 and 22 (replace "40 x 5 min = 3.3 bench-hours"). Then add design detail allowed by rule 3.4: the per-run attended time was a manual flash of each board, setting up each model, watching the run, collecting logs and waiting for a free bench (booked in a spreadsheet). Label the split as an example; keep the 18 minutes as the derived total. |
| R2-02 | must | D3 12, 17, 22 (R1-02) | 03 K3, K3b, Q2, N16 | 70% of 24 h is 16.8 lock-hours a day, but the nightly bench lane is about 10 h (about 42%). The text says the gap (about 6.8 h a day) is "not itemised". The prep gives parts: release-candidate runs ("about one RC build a week", overview N4; if one bench run of about 10 h per RC, 10 / 7 = about 1.4 h a day, about 6%), hand-started runs, reruns of blocked shards, and one nightly job per pool (bench lane is "several jobs, one per bench pool"). | Show the math: 42% nightly + about 6% RC = about 48%; the other about 22% (about 5.3 h a day) comes from hand-started and rerun jobs. Define the 70% as an average across benches of lock hours divided by 24 (design detail), and say a reserved bench is not counted because build logs record job locks only. Keep "split not recorded" only for the last 22%. |
| R2-03 | must | D3 9.6, 22 (R1-03) | 03 P8, N14 | D3 9.6 says the cloud API suite already ran nightly and "which manual cloud checks a staging-deploy run replaced is not recorded", while D3 22 quotes "replaced about 2 days of manual checks". The prep's P8 "2 days" is the same figure as N14 (about 2 watched days of app and cross-layer regression). They are one figure, not two. | State in 9.6 and 22 that the "2 days" in the deploy-hold answer is the N14 figure (about 16 watched hours at 8 h a day, now run unattended in about 5 h). The 1 to 2 hour deploy job runs the cloud suite subset (cloud suite of about 200 cases, about 2 min each on the simulator, 200 x 2 = 400 min = about 6.7 serial hours; at the 3-heater parallelism of R2-08 about 2.2 h, so "1 to 2 hours" needs about 3 to 4 heaters). Show that math instead of "not recorded". |
| R2-04 | must | D3 3.4, 5.6, 9.6, 18, 22 (R1-04) | 03 B7, P8, Q1 | The December state of the cloud result (report or gate) is still given in five places with different phrasing, and 9.6 step 3 still holds a conditional ("If it is a gate, a failure stops the deploy job"). | Put one sentence in 5.6, 9.6 and 18: "It started as a report; a gate was the plan once the results were steady; whether it became a gate by December is not recorded." Keep the conditional only in section 22. This fact is owner-only. |
| R2-05 | must | D2 6.1, 9.8, 10 (R1-06) | 02 3.5 item 3, H3, 3.6 | How each parallel simulator-lane test gets its own simulated heater and account is "not recorded". Rule 3.4 settles this as design detail that fits the prep: the framework's device pool (pool file, Java lease with a try-with-resources block, as in the prep sketch) held simulated heaters, each with a serial number and an owning staging account, and handed one per test; this pool file is the one used from September in the simulator lane; from October the same lease takes its heater list from the Jenkins bench lock in the bench lane only. The pool size is the parallelism (at least 3, see R2-08). | Add this design to D2 6.1 and 9.8 and remove "not recorded". Mark the pool size as derived (R2-08). Add the sentence that shared accounts were the August cause and one account per heater is the fix. |
| R2-06 | must | D2 12, 22; D3 12 (R1-07) | 02 3.8, H4; 03 3.6, 3.7, C1 | 330 nightly cases, 380 nightly results and 420 total cases are left unreconciled. Prep numbers reconcile them. Results minus cases: 380 - 330 = 50 extra model runs. Firmware alone: 140 cases give about 180 runs, so 40 extra runs; the other 10 are cloud and app on a second model. This fits: the 380 includes the bench runs. Cases: 420 - 330 = 90 cases run only on release candidates (tag extended, section 6 of D3). Split: firmware 140 nightly (if all), so 330 - 140 = 190 of the 280 cloud and app cases are nightly and 90 are extended-only. | Add this reconciliation (labelled derived, with the assumption "all 140 firmware cases are in the nightly regression tag") to D2 12 and 22 and D3 12. Also state the tag sizes it implies: smoke is a small subset of regression (15 minutes on the simulator and API lanes; at about 2 min a test and 3 parallel heaters, about 20 cases at most, derived from 15 min x 3 / 2 min = 22). |
| R2-07 | must | D2 9.1 (checks table and note), 8 (R1-12) | 02 3.3 golden example, 3.2 timeline, B5 | D2 9.1 says "the limits count from the tap". The prep code sketch calls the waits one after the other (desired within 5 s, then reported within 15 s, then the board read, then the screen within 20 s). Each wait starts when the one before returns. D2's own example timeline fits both readings (from the tap: 0.9, 6.4, 11.2 s; from the previous check: 0.9, 5.5, 4.6 s). The text contradicts the prep sketch and says "not recorded". | Rewrite: each limit counts from the moment the previous check finished (the tap for the first), as the sketch shows. Give the second set of numbers (0.9 s, 6.4 - 0.9 = 5.5 s, 11.2 - 6.6 = 4.6 s) so a reader sees both are inside the limits. Remove the sentence "Whether each limit counts from the tap or from the previous event is not recorded." |
| R2-08 | should | D2 9.8 (R1-18) | 02 H4, P9 | The parallelism math assumes all 380 nightly results run in the 5-hour lanes at 2 minutes. If the 380 includes about 180 bench runs (R2-06), those run in the 10-hour bench lane. Redo: 380 - 180 = 200 simulator and app results x 2 min = 400 min; 400 / 300 min = 1.3, so at least 2 in parallel; the bench lane needs about 2 benches (D3 12: 180 x 5 / 2 = 7.5 h). Phones set the real limit for the app part. | Replace the "at least 3" math by the split math, and keep the old math only if the writer keeps the all-in-5-hours reading. |
| R2-09 | should | D2 9.1 failure paths (R1-13) | 02 3.5 item 2, P9 | The reset wait limit is "not recorded". The prep gives test time: about 2 min on the simulator and about 5 min on a bench "mostly reset time". The example timeline ends at 11.2 s (about 0.2 min). So the reset takes about 5 - 0.2 = 4.8 min on a bench and about 1.8 min on the simulator. A wait limit must sit above these. | Add the derived reset times, state that the wait limit is above them (exact value not recorded), and state the order: reset wait, then (if it fails) one retry of the setup, then BLOCKED. |
| R2-10 | should | D2 9.2, 10 (R1-09) | 02 3.4, Q3 | Section 10 says "each BLOCKED needs a reason from a fixed list" while 9.2 says the fixed list is "not recorded". The six reasons in 9.2 are the list. | Say: the fixed list is the six reasons of the 9.2 table (closed set; anything else is not written as BLOCKED). Remove "complete fixed list is not recorded". |
| R2-11 | should | D2 9.7 (R1-17) | 02 N3, 3.8 | Dispute settlement and spot-check size are "not recorded". Rule 3.4 allows the design detail that fits the prep: the QA lead, who spot-checked, decided disputed rows; a Product bug label needs a linked bug ticket and a free-text note. The row count stays owner-only. | Add the design sentence (labelled as the working rule) and keep only the row count as not recorded. |
| R2-12 | should | D3 9.3 (R1-22) | 03 C2, P6, B9 | "Whether the two retry rules are one rule is not recorded." The prep math settles it: two tries equal one first try plus one retry, which is the one-retry rule for setup errors. | State that a flash failure is a setup error, so the flash is tried once and retried once; a second failure gives BLOCKED. Keep "tool name not recorded" (a vendor tool). |
| R2-13 | should | D3 3.3, 20 (R1-23) | 03 H1; 02 K1 | The firmware release-candidate date is "not recorded". The prep says the deadline was "the first nightly tests before the Q4 release candidate" (D2) and the bench pools took over in October (D3 20). The candidate is therefore in Q4, October to December, after the October pools. | Write "a Q4 2024 release candidate (October to December); exact date not recorded" in D3 3.3 and the timeline. |
| R2-14 | should | D3 9.8, 17 (R1-24) | 03 P13, D1 | The count of escaped bugs is "not recorded". A bound is derivable: the firmware suite grew by 140 - 40 = 100 cases and the whole project by 420 - 210 = 210 cases, and the picks were fault codes, power loss, mode and limit checks, and escaped bugs, so escaped-bug tests are at most 100 (firmware) and at most 210 (all). | Add the bound with the math; keep the exact count as owner-only. |
| R2-15 | should | D3 12, 17, 22 (R1-25); D2 12 | 03 C1, Q2; 02 P9 | The share of lock time spent on flashing, checks and resets is "not recorded". C1 gives it: about 7.5 h of test time inside about 10 h, so about 2.5 h or 25% of a nightly lock is flashing, checks and resets. Applied to 16.8 lock-hours a day: about 12.6 h or about 52% of 24 h is test time. Also, D2 12 says the bench test minutes (about 5) are "mostly reset time" while D3 12 adds "flashing, checks and resets" on top of the 5 minutes. Which resets are inside the 5 minutes? | Add the 25% and 52% math (labelled derived). Reword D3 12 so reset inside the 5 minutes is not counted twice: the 2.5 h is flashing and health checks plus any reset time beyond the per-test reset. |
| R2-16 | should | D3 2.1, 17, 18 (job count) | 03 P3, N15, 3.6 | The 12 jobs are not broken down. P3 gives the rule: separate jobs where the trigger differs (smoke, nightly, release candidate) per team, plus a few special. 3 teams x 3 triggers = 9, plus about 3 special = 12. But 5.6 says nightly and release-candidate are "several jobs, one per lane or bench pool", and firmware has three bench pools (hybrid, gas, electric), which gives more than 9 jobs. Do the two statements agree? | Add a count rule that sums to 12 or state that "about 12" counts job definitions (settings), not runs per pool. Give the 3 x 3 + 3 math as the derivation. Add the ratio: 45 to 12 is a 73% cut (1 - 12/45). |
| R2-17 | should | D3 2.1, 17 | 03 K3b, N16 | "About a third of the day" is never turned into hours. 24 / 3 = 8 h, which equals booked office hours (an 8-hour day, as D2 17 uses). The ratio 70 / 33 = about 2.1 (the prep says "about double"). | Add both calculations to D3 17: before about 8 h of 24 (office hours from the spreadsheet), after about 16.8 h of 24 (lock hours), ratio about 2.1. |
| R2-18 | should | D2 8, 9.10 | 02 Q6 | How the framework was versioned and how jobs pinned a version is not described (published how, pinned where). Rule 3.4 allows public-tool detail: a Java library built with a build tool, published with a version number to the team's artifact repository, pinned by version in each job's build file. | Add one paragraph in D2 8 and 9.10: publish step, version scheme (major.minor), how a job pins it, and how a fix reaches a pinned job (bump the version). Mark as design detail. |
| R2-19 | should | D2 6.1, 9.12 | 02 P10 | How test accounts are created and cleaned is missing (the prep says "how accounts were cleaned" is open). D2 says only "each test resets the heater, not the account". | State: staging test accounts are created by the cloud team, each owns one heater, are reused across nights, and are never deleted; cleanup is the per-test reset plus reading alerts as before-and-after differences. Mark the account creation as design detail. |
| R2-20 | should | D2 17 | 02 P11 | The prep adds: "Before, a test took about 12 hours, so they wrote very few." D2 gives the 495-hour math but not what the same time would buy at the old speed. | Add: 175 tests x 12 h = 2,100 h at the old speed against about 525 h at 3 h each (about 1,575 h saved); at 12 h each the about 495 available hours would give 495 / 12 = about 41 tests. |
| R2-21 | should | D3 9.7 step 3 to 4 | 03 3.8, J3, P2 | "Switch when they match" has no definition of a match. | Add the working rule (design detail): every test gives the same status on both jobs on the same build; each difference gets a cause (job setting, library bug, flaky test); known flaky tests are in quarantine and not counted. Note that the week has 7 nights, so each job runs about 3 or 4 nights, so a test is compared only if it ran in both; say how this is handled (the same build is run again if a night is missed). |
| R2-22 | should | D3 10, 5.3; D2 8 | 03 B9, P3 | The framework has one setup-only retry and the pipeline has one setup-only retry (D3 17 says the pipeline rule "may have helped"). Are they two nested retries (up to 4 tries) or one rule? Where does the pipeline retry sit (around the fetch and the flash only, with the public Jenkins retry step)? | State that the pipeline retry wraps only setup steps (fetch, lock health check, flash) and the test-level retry wraps the lease and reset; they never wrap a failed check; the maximum is one retry at each level. Mark as design detail. |
| R2-23 | should | D3 9.10 | 03 E1, P7 | "The lock plugin keeps its state across restarts" is stated without the mechanism or the effect on a running build. | Add public-doc detail: the plugin saves resource state in the Jenkins controller's configuration; a build that resumes after a restart keeps its lock, and a build that fails is rerun per shard and takes a new lock. |
| R2-24 | should | D2 9.6 | 02 3.6, E5, P12 | The weekly bench versus simulator comparison does not say which tests run on both, how many, or what counts as a difference. A bench-only firmware test cannot run on the simulator. | State: the suite is the set of cases that can run on both (power loss and fault tests are bench-only); a difference is any case whose verdict differs between the two; the number of cases in the weekly set is not recorded. Mark as design detail. |
| R2-25 | should | D3 9.6, 5.6 | 03 3.6, P9 | How a cloud staging deploy starts the Jenkins job is not described (the prep says "each staging deploy starts our regression job"). | Add public-tool detail: the cloud deploy pipeline calls the Jenkins remote build trigger (REST) or an upstream-job trigger after a successful deploy, passing the build version. The Jenkins Remote Access API is already in the public references. Mark as design detail. |
| R2-26 | should | D3 section 19, 12 | 03 section 5 gaps; L1; P19 | The suite growth cost (maintenance doubles) and the bench lane limit have no number tying them: the bench lane is about 10 h of a 24 h day at 140 cases. Is the 10-hour limit the stated reason for "add more benches"? | Add the headroom math (about 10 h now; doubling the firmware cases would give 7.5 h x 2 = 15 h of test time plus about 2.5 h overhead = about 17.5 h on 2 benches) as the reason for the future-work items. Label as derived. |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| D2:373 | "At first the framework's authors reviewed these." | 3.3 authorship. Say "At first a senior reviewer on the framework side reviewed these" or only "reviewed by an engineer on the framework side". |
| D2:487 | "first by the framework's authors, later peer review among QA" | 3.3 authorship. Same fix. |
| D2:494 | "The first QA reviews were done by the framework's authors." | 3.3 authorship. Same fix. |
| D2:531 | "QA about 175, framework authors about 35 (mostly the first ones, written while building the step library)" | 3.3 contribution share. Keep "about 210 new cases, about 175 written by QA" (needed for the 525-hour math) and drop the author share. |
| D2:52 | "About 175 of about 210 new cases were written by QA" | 3.3 borderline: this is the team-level figure behind "no extra headcount". Keep; no change needed unless the owner prefers. |
| D3:13 | "QA wrote most of the new tests on the end-to-end framework." | 3.3 borderline, same reason; keep. |
| D3:314 | "Reviews of their Jenkinsfiles were done by the library's authors." | 3.3 authorship. Say "reviewed by the library maintainers". |
| D3:322 | "QA wrote most of the new tests on the framework. The library's authors wrote some." | 3.3 contribution share. Drop the second sentence. |
| D3:456 | "The tests themselves were partly from the library's authors and partly from QA." | 3.3 authorship and contribution. Drop the sentence. |
| D2:612 | "The situation description says 'about 2 or 3 in every 100'" | 3.7 source note naming a prep part. Say "Another description of the same period gives about 2 to 3 per 100". |
| D2:613 | "The spoken answers say 'about 3 a morning' ..." | 3.7 and 3.3 (names the spoken answers). Reword as "Other wording gives ...". |
| D2:620 and D2:621 | "The shorter interview-safe version of the story ..." | 3.3 interview-room framing, 3.7. Reword as "A shorter description gives lab test heaters only" and "a few every morning". |
| D3:521 | "The situation description says 'most of a working week' ..." | 3.7 source note. Reword as "Another description gives most of a working week". |
| D3:527 | "One answer says holding the deploy 1 to 2 hours was accepted because ..." | 3.7 source note. After R2-03 this row is replaced by the shared 2-day figure. |
| D3 section 22 (rows for "Release evidence", "Cloud regression and releases") | "if it later became one", "the plan for the next release" style conditionals | 3.4 facts only. Keep as plain statements of two figures with neutral wording (after R2-04). |

Lint-missed internal names: none. No person names, ticket IDs or URLs outside the Public references tables. Public tool names only (Appium, UiAutomator2, XCUITest, Paho, Jenkins plugins). "hybrid-50" and "bench hybrid 02" are example values, not identifiers. "Teams" is the public product. No tags or brackets other than example placeholders such as "<from spec>".

## Earlier questions

| ID | Status | Note |
|---|---|---|
| R1-01 | partly | Added only the 40 x 5 min check; the prep math gives 23 min per run (R2-01). |
| R1-02 | partly | 42% versus 70% shown; derivation of the rest missing (R2-02). |
| R1-03 | partly | 2-day claim removed from the flow, still quoted in section 22 as a separate figure (R2-03). |
| R1-04 | partly | Flow says report first; the same fact is stated five ways (R2-04). |
| R1-05 | resolved | Suite size table in D3 section 6 has the "How new tests were picked" column. |
| R1-06 | partly | Allocation in the simulator lane still "not recorded"; rule 3.4 settles it (R2-05). |
| R1-07 | partly | Notes say 330, 380 and 420 are not itemised; they reconcile with prep numbers (R2-06). |
| R1-08 | resolved | 1.5 x 8 = 12 h; (12 - 3) / 12 = 75% in D2 17. |
| R1-09 | partly | The six reasons are listed; section 10 still says the fixed list is a separate list (R2-10). |
| R1-10 | resolved | Example matrix record added (D2 6.1). |
| R1-11 | resolved | Lease record and release rule added; allocation per test is R2-05. |
| R1-12 | partly | Check table added, but "limits count from the tap" contradicts the prep sketch (R2-07). |
| R1-13 | partly | Mismatch rule added; wait limit derivable (R2-09). |
| R1-14 | resolved | One statement in D2 5.4. The facts stay owner-only. |
| R1-15 | resolved | Three rows kept as facts with "Not recorded" dates; wording consistent with section 10. |
| R1-16 | resolved | Two rows added in D2 22. |
| R1-17 | partly | Spot-check count is owner-only; dispute rule is design detail (R2-11). |
| R1-18 | partly | Math present but rests on the wrong lane split (R2-08). |
| R1-19 | resolved | Two versions in D3 9.12. |
| R1-20 | resolved | Bench jobs set a value above the 8-hour default; the example 12 is stated. |
| R1-21 | resolved | Example bench record in D3 6. |
| R1-22 | partly | Retry relation derivable (R2-12). |
| R1-23 | partly | Quarter derivable (R2-13). |
| R1-24 | partly | Bound derivable; count owner-only (R2-14). |
| R1-25 | partly | Share derivable (R2-15). |
| R1-26 | resolved | Seven-step trace in D3 9.13 matches D2 7.3 and D3 5.3. |

## Spot check of coverage-map rows

34 rows checked against DELIV text (prep 02: sections 3.1 to 3.8 and questions B1 to B10, C1 to C5, D1 to D4, E1 to E5, F1 to F4, G1 to G6, H1 to H4, M1 to M4, N1 to N5, P1 to P18, Q1 to Q8; prep 03: sections 3.2 to 3.9 and questions A2 to A5, B1 to B9, C1 to C4, E1 to E3, P1 to P19, Q1 to Q8). All 34 hold. Two answers that rely on a derived or still-open fact: prep 03 Q2 (share of locked time, see R2-15) and prep 03 P8 (see R2-03).

## Consistency notes

| Where | Contradiction or tension |
|---|---|
| D2 9.1 note versus the prep code sketch | Limits count from the tap versus from the previous check (R2-07). |
| D2 9.8 versus D3 12 | 380 results treated as all 5-hour-lane results, while D3 12 puts about 180 bench runs in the 10-hour lane (R2-06, R2-08). |
| D2 12 versus D3 12 | Bench test minutes "mostly reset time" versus resets listed as extra overhead (R2-15). |
| D3 5.6 versus D3 17 | Nightly and release-candidate are "several jobs, one per lane or pool" versus "about 12 jobs" (R2-16). |
| D3 9.6 versus D3 22 | Two-day claim removed from 9.6 yet shown as a separate figure in 22 (R2-03). |
| D3 5.3, 8 | Inner timeout default 8 h, example 12 h, nightly bench lane 10 h: consistent (12 = 10 h + 2 h margin, 20%). No question. |

## Design details the writer added beyond the prep files (non-Amazon line)

All fit the prep files and public tool docs except where flagged.

| Detail | Where | Fits prep |
|---|---|---|
| Example model matrix record, lease record, bench resource record | D2 6.1, D3 6 | Yes; marked as examples. |
| Modes list under the example record (Energy Saver, Heat Pump, High Demand, Electric) | D2 6.1 | Yes; the first appears in the prep (baseline mode); the rest come from the public client modes list. |
| Four-check table with limits and a rule for disagreement | D2 9.1 | Partly. The limits are the prep's examples; "count from the tap" contradicts the prep code sketch (R2-07). |
| Reset mismatch gives BLOCKED and ties into the one retry | D2 9.1 | Yes (derived from "if it never reports, BLOCKED"). |
| BLOCKED reason list of six | D2 9.2 | Yes; each reason appears in prep 02 3.4, B8 or prep 03 B5, P6. |
| Parallelism math (380 x 2 / 300) | D2 9.8 | Math fits the figures but the lane split is wrong (R2-08). |
| "Jenkins keeps 30 builds, artifacts for 10 builds, about 10 days a nightly job" | D2 6.4 | Yes (prep B8 and F3). |
| Steps file "present from October" | D2 6.4 | Yes (prep 01: only jobs on the standard pipeline archive it, from October). Round-1 doubt resolved. |
| Public MQTT facts, topics, fields, modes | D2 7.1 | Yes; taken from the open-source client named in the prep. |
| End-to-end trace of one result | D3 9.13 | Yes; assembled from D2 7.3 and D3 5.3, 7. |
| "Merge smoke builds are not sent to Jama" | D3 7 | Yes (overview N4 states it). Round-1 doubt resolved. |
| 40 x 5 min = 3.3 bench-hours check | D3 17, 22 | Yes as math; superseded by R2-01. |
| Two sharding versions | D3 9.12 | Yes (prep H2 and P10). |
| Library rollback story (about 10 min) | D3 9.9, 16 | Yes (prep 03 3.9, marked as a story in the prep; stated as fact here, consistent with a non-Amazon line). |

No added detail contradicts the prep files except the limit start point in D2 9.1 (R2-07).

## Where I could not settle a point without the person

Phone count and models, bench and pool counts, lab layout (benches per PC), the vendor flash tool name, the count of spot-checked rows, the count of escaped bugs, the December state of the cloud gate, the firmware release-candidate date, and the number of firmware releases on the new pipeline. The first seven stay "not recorded"; the date is bounded to Q4 (R2-13) and the release count is already marked early data.
