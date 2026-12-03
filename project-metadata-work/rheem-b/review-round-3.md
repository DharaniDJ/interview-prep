# Review round 3: line rheem-b (Rheem projects 2 and 3)

D2 = DELIV/rheem/02-e2e-test-framework.md, D3 = DELIV/rheem/03-regression-pipelines.md. Read in full: RULES.md, D2, D3, review-round-1/2.md, response-round-1/2.md. Prep files: rheem/02 and rheem/03 (top-level) read in full for the deep-dive, question bank sections P and Q, metrics and sources; the SAFE MODE and speech layers and the full-model copies were compared by diff (84 and 82 changed lines, all in the SAFE MODE block, speech headings and review logs, as in rounds 1 and 2). The overview number table (N1 to N17) was used for the derived math.

Checks run: lint 0 violations. number_coverage.py: 14 of 444 figures missing. Twelve are section numbers ("3.6", "3.7") or "700 words" in prep headings. One is "35 tests" (authorship, skipped by rule 3.3). One is not listed by the tool but is missing in the text: the MQTT TLS port (R3-16). Coverage walk: prep 02 sections 3.1 to 3.8, questions A to Q (P1 to P18, Q1 to Q8, O1); prep 03 sections 3.1 to 3.9, questions A to L (P1 to P19, Q1 to Q8, L1). 36 coverage-map rows spot-checked against the DELIV text; all hold except the rows that touch R3-05, R3-14 and R3-15.

## Counts

| Item | Count |
|---|---|
| Open questions, must | 6 (R3-01 to R3-06) |
| Open questions, should | 11 (R3-07 to R3-17) |
| Rule violations | 9 (V3-01 to V3-09) |
| Earlier questions R2-01 to R2-26 | resolved 21, partly 5, not 0 |
| Earlier rule violations (15 listed in round 2) | resolved 14, partly 1 |
| "Not recorded" or design-detail labels found in DELIV text | 45 lines (D2 21, D3 24); listed in R3-01 and R3-02 |

All derivations shown in the text were re-computed from prep numbers. All are correct arithmetic except the job count, which conflicts with the one-lane-per-job rule (R3-04). Several others are correct arithmetic on a weak premise (R3-06, R3-09, R3-11, R3-12, R3-13).

Arithmetic re-checked and correct: 120 x 20 = 2,400; 2.5% = 60; 0.75% = 18; 60 / 20 = 3 and 18 / 20 = about 1 per night; 0.75 / 2.5 = 0.30; 1.5 x 8 = 12 h and (12 - 3) / 12 = 75%; 40 h x 11 = 440 and 5 h x 11 = 55, so 495; 175 x 3 = 525; 175 x 12 = 2,100 and 495 / 12 = 41; 140 / 40 and 180 / 140 = 1.29; 380 - 330 = 50, 40 firmware plus about 10; 420 - 330 = 90; 330 - 140 = 190 and 280 - 190 = 90; 200 x 2 = 400 min and 400 / 300 = 1.3; 180 x 5 = 900 min = 15 h and 15 / 2 = 7.5 h; 7.5 + 2.5 = 10 h and 2.5 / 10 = 25%; 10 / 24 = 42%; 10 / 7 = 1.4 h = 6%; 70% - 48% = 22% = 5.3 h; 0.70 x 24 = 16.8 and 16.8 x 0.75 = 12.6 h = 52%; 16.8 / 8 = 2.1; 40 x 1.29 = 51 and 51 x 5 = 255 min = 4.3 h; 2.5 x 8 = 20 h and 1,200 / 51 = 23 min, 23 - 5 = 18; (4 - 1.5) / 4 = 62.5%; 200 x 2 = 400 min = 6.7 h, 6.7 / 3 = 2.2 and 6.7 / 4 = 1.7; 15 + 2.5 = 17.5 and 15 / 2 + 2.5 = 10; 1 - 12 / 45 = 73%; 15 x 3 / 2 = 22; 6.4 - 0.9 = 5.5 and 11.2 - 6.6 = 4.6.

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R3-01 | must | D2: lines 164, 180, 185, 195, 263, 299, 385, 398, 409, 424, 432, 474, 512, 516 to 518, 520, 521, 523, 543, 553 (sections 5.4, 6.1, 8, 9.1, 9.6, 9.7, 9.8, 12, 16, 17) | 02 B8, F3, H4, P9, P12 | The text still carries labels the owner asked to remove: "not recorded", "not recorded in any source", "No example ... is recorded in any source", "Working design", "This is the working design that fits the facts above", "Working rule", "an illustration built from the facts above", "(derived; assumes ...)". The facts behind them are fine; the labels are source and authoring notes (rule 3.7). | Rewrite each as a plain statement. Examples: "The weekly suite is the set of cases that can run on both device kinds." "The model matrix record looks like this:" (drop "illustration"). "The QA lead decides a dispute between QA and the lab." Keep the math and the assumption sentence in plain words ("assuming all 140 firmware cases are in the nightly tag"). Move each real gap to section 22 as a neutral row (what is open, what the text assumes), or drop it if it is only a count the story does not need. |
| R3-02 | must | D3: lines 68, 175, 177, 207, 232, 233, 236, 283, 301, 303, 313, 322, 396, 397, 431, 435 to 437, 447, 476, 491, 507, 525, 528 (sections 3.3, 5.6, 5.7, 6, 8, 9.3, 9.6, 9.7, 9.8, 12, 16, 17, 18, 19, 20, 22) | 03 B9, C2, K3, P1, P8, P13 | Same labels as R3-01, plus "(working design; see the Remote Access API ...)" in 5.6 and 9.6, "(working rule)" in 9.7, "(derived)" in 19, "an illustration, not a measured split" in 17, "the release count is not recorded" in 17 and 22, "the exact date is not recorded" in 3.3 and 20, "its name is not recorded" in 9.3. | Same fix as R3-01. For the 18-minute split, say "for example, ..." without the word "illustration". For the release date say "a Q4 2024 release candidate (October to December)". For the flash tool say "the board vendor's command-line programmer" and drop the sentence about its name. For the release count say "early data from the first firmware releases after the switch". |
| R3-03 | must | D2 16 (date column and intro line 512), D3 16 (intro line 431 and date column), D3 20 | 02 3.5, G, H; 03 3.9, J, E | Date columns hold "Not recorded" in 6 rows of D2 and 3 rows of D3, and the intro says "Dates are not recorded". Rule 3.4 lets the writer place events from the prep timeline. | Use the periods the prep already gives. D2: first version = September (framework core built in September); Monday-night false alarms = September to November (nightly cloud tests ran on the framework from September); layout-ID breakage = the sprint after the ask, autumn; false pass and flaky-test rows = autumn 2024. D3: library break = early in the rollout, October; technician worry = before the bench pools started, October; app team hook = October to December. Delete the two intro lines. |
| R3-04 | must | D3 5.6, 17, 18 (job count) | 03 P3, N15, 3.6 | The count rule "3 teams x 3 triggers = 9, plus about 3 special = 12" does not agree with other statements in the same file. (1) A job runs one lane (5.6, 5.3). The nightly "all lanes" run therefore needs one definition per lane, and smoke runs on two lanes (simulator and API), so smoke alone needs two definitions per team that has both. (2) 5.6 says "nightly and release candidate are several job definitions, one per lane". If a "team" equals a lane (firmware = bench, cloud = simulator and API, app = mobile), then 9 = 3 lanes x 3 triggers is wrong for smoke, which does not run on the bench or mobile lanes and runs on two lanes for cloud. (3) The sentence "a bench pool is a setting" is fine, but then the same logic must say why smoke has a definition per team. | Give one table: team | lane | trigger | definition (for example firmware: bench nightly, bench release candidate; cloud: simulator nightly, API nightly, smoke, release candidate, staging-deploy; app: mobile nightly, mobile release candidate, smoke) and count it. If the count does not give 12, state "about 12" as the definition count the team reports and drop "3 x 3 = 9 + 3". Keep 1 - 12 / 45 = 73%. |
| R3-05 | must | D2 5.4, 12, 17; D3 5.4, 8, 12 | 02 P9, H4, section 8 item 5; 03 C1, Q2 | Counts of phones, benches and pools are listed as "not recorded" (about eight places). Rule 3.4 allows derived numbers from prep figures with the math shown. The prep gives: three pools by heater type; the firmware bench lane of about 180 runs in about 7.5 h implies 2 benches in the job's pool (D3 12); 80 app cases in the 5-hour mobile lane; the Jama cloud run uses about 3 simulated heaters (D2 9.8). | Add a short derived block (once, in D2 12 and D3 12) such as: "At least 3 pools (hybrid, gas, electric). The nightly firmware job uses 2 benches of its pool, so a pool has at least 2 benches and the lab has at least 6 benches if each of the 3 pools has 2 (derived lower bound). Phones: 80 app cases at an example 5 minutes each is 400 minutes; in a 300-minute lane that needs at least 400 / 300 = 1.3, so at least 2 phones at a time (derived lower bound; the Android and iOS split makes it at least 1 phone of each OS, so 2)." State these as lower bounds. Then remove the five "not recorded" sentences about counts. |
| R3-06 | must | D3 12 (70% definition and breakdown), 5.4, 17 | 03 K3, K3b, N16, Q2 | The 70% is defined as the average over all benches of lock hours / 24, and the nightly bench lane is "about 10 of 24 hours, about 42%". That only holds if every bench in the average is locked for the whole 10 hours every night. But D3 12 puts the 180 firmware runs on 2 benches (7.5 h), and D3 5.6 says there are three pools. If the nightly job locks 2 benches of one pool, benches in the other pools sit idle at night and the lab-wide average is lower than 42%. Which benches does the average cover, and does each pool run its own nightly job? | State the scope of the average: "the benches that the nightly firmware job locks" (then say it is about 2 benches per pool and each of the 3 pools has its own nightly job on a share of the 140 cases, which changes the 7.5 h math: 180 runs / 3 pools x 5 min / 2 benches = 2.5 h of test time) or "all benches in all pools" (then the 7.5 h figure is per pool and the 140 cases are 3 x 47). Pick one reading, redo the 42%, 48% and 7.5 h figures in that reading, and show the math. |
| R3-07 | should | D3 5.6, 9.6, 18, 22 (cloud gate) | 03 P8, Q1, B7 | The December state of the cloud result (report or gate) is now one consistent sentence, but it still ends with "is not recorded" in four places. This fact has only the two prep versions. | Write the report-first fact plainly and put both outcomes in section 22 as two neutral rows: "stayed a report" and "became a staging gate after a few weeks of steady results". Drop "is not recorded" from sections 5.6, 9.6 and 18. |
| R3-08 | should | D2 5.4, 9.1, 9.7, 12; D3 3.3, 8, 9.3, 12, 17 | 02 P9, P1; 03 P1, P13, L1 | Several single values stay as "not recorded" labels: the reset wait limit, the number of rows the QA lead spot-checked, the number of cases in the weekly bench-versus-simulator set, the exact bench job inner timeout, the split inside the about 22% of lock hours. Rule 3.4 lets the writer add bounds from the prep numbers. | Give each a derived bound with math and no label. Examples: reset wait limit "above about 4.8 minutes on a bench" (already derived); weekly set "at most the 140 firmware cases that can run on both, and at most 330 nightly cases; for a weekly run on a few benches it is a subset" (write the bound only); spot-check rows "a sample of the about 2,400 results per window" (no count); bench job inner timeout "12 hours in the example, 2 hours above the 10-hour lane (20% margin)" (already in 8; delete the label). |
| R3-09 | should | D2 9.1 (reset times) | 02 3.3, B5, P9 | "About 4.8 minutes on a bench" treats everything in a 5-minute test except the 11-second timeline as reset. A test also logs in to the app, subscribes, builds the evidence and reads the board, and the example timeline is for one setpoint test only. The text calls 4.8 minutes "the reset". | Say "the reset takes up to about 4.8 minutes on a bench and up to about 1.8 minutes on the simulator (the rest of the test time is the checks and teardown)", and keep the wait limit "above the observed reset time". |
| R3-10 | should | D2 12 (smoke size) | 03 N3, 3.6 | "15 x 3 / 2 = about 22, so about 20 cases at most" contradicts itself: 22 is more than 20. | Write "about 22 cases at most" (or "about 20 to 22"), and say it is an upper bound because the 15 minutes also includes setup. |
| R3-11 | should | D3 12 (75% test time applied to 16.8 lock-hours) | 03 C1, Q2 | The 25% overhead (2.5 h of flashing and checks in a 10-hour night) is applied to all 16.8 lock-hours. The other 22% (5.3 h a day) comes from hand-started and rerun jobs, which may have a different overhead (a rerun of one shard flashes once for few tests; a hand-started job may run only a few tests). So 12.6 h (52%) may be too high or too low. | Say "if the same 25% overhead applies to the whole 16.8 hours, about 12.6 hours (52% of the day) is test time; hand-started runs and reruns may differ", or apply the 25% only to the 10-hour lane and the release-candidate run (about 8.4 + 1.4 hours, test time about 7.5 + 1.1 = 8.6 hours, 36% of the day) and give the 22% a separate range. |
| R3-12 | should | D3 2.1, 17 (before: 8 of 24 hours) | 03 K3, K3b, N16 | The table says the before figure is "about 8 of 24 hours of booked office hours, from the booking spreadsheet". The prep gives only "about a third of the day"; 8 hours is 24 / 3 and equals an 8-hour working day. The text presents 8 as a read figure ("booked hours divided by 24"), which is circular. | Write "about a third of the day (24 / 3 = 8 hours, the same as an 8-hour office day), from booked hours in the spreadsheet". Keep the ratio 16.8 / 8 = 2.1. |
| R3-13 | should | D3 17 (example split of the 18 minutes) | 03 N13, K3 | The example split of the 18 minutes per run counts "flashing each board and checking the version, about 5" and "waiting for a free bench, about 5". But the same row already counts 0.5 day for "booking and flashing" as a separate part of the 4 days (0.5 + 2.5 + 1). The 2.5 days (20 h) is only "attended bench runs". So the example double counts booking and flashing. | Replace the example with parts that belong to attended runs only: starting each run and choosing the build, watching the run, collecting and renaming logs, restarting after a hang, and typing results into Jama notes; for example about 5 + 5 + 4 + 4 = 18. Say flashing and booking are in the separate 0.5 day. |
| R3-14 | should | D2 9.8, 12 (200 simulator and app results at 2 minutes) | 02 P9, 3.8; 03 N3, C3 | The 200 non-bench results include about 80 app cases. A phone test through Appium is not the simulator example (2 minutes), and phones are called the real limit. The math "400 / 300 = 1.3 side by side" uses 2 minutes for all 200. | Split the 200 into about 120 cloud-and-schema results on the simulator (120 x 2 = 240 min) and about 80 app results (an example 5 minutes each = 400 min, at least 2 phones at a time in the 300-minute lane), and say the result is a lower bound. |
| R3-15 | should | D2 17 (QA hours) | 02 P11 | The prep answer says the hours come from the one-day-a-week plan, the 5 hours a week saved on Jama, "and the attended bench time we no longer needed". The text has the first two parts (440 + 55 = 495) and leaves the third out. | Add the third source as a plain statement (the attended bench time that automation freed is the 2.5 days per firmware release of D3 17) or say that 495 hours is the whole sum and the bench time is not a separate part. |
| R3-16 | should | D2 7.1 | 02 section 9 (sources) | The prep names MQTT over TLS on port 1884 in the open-source client. The text says "MQTT over TLS" without the port. | Add "on port 1884 (the port the open-source client uses)". |
| R3-17 | should | D2 6.1 (device and account pool) | 02 H4, P10, 3.5 item 3 | The cell says "the file layout is not recorded" and then describes the pool file in full (serial number, owning account, one lease at a time, always closes). The first sentence contradicts the rest. | Delete the first sentence about the layout. |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| V3-01 D3:304 | "The answer on holding a deploy for 1 to 2 hours quotes the same figure as the app and cross-layer result" | 3.7 source note naming a prep answer; 3.3 interview framing. Say "The 2 days of manual checks that the 1 to 2 hour deploy hold replaces is the same figure as the app and cross-layer result: about 2 watched days, about 16 hours at 8 hours a day, now about 5 hours unattended. It is one figure, not an extra saving." |
| V3-02 D3:529 (section 22 row) | "The answer on holding a deploy for 1 to 2 hours quotes the same about 2 days: one figure, not an extra saving" | 3.7 same. Say "Another description of the deploy hold gives the same about 2 days". |
| V3-03 D3:472 | "changing CI tools was not a six-month job and not the intern's call" | 3.3 ownership and role framing about one person. Say "changing CI tools was a large job that the QA team could not decide alone". |
| V3-04 D2:610 | "7. Say plainly what is an estimate and what was timed." | 3.3 coaching (what to say). Say "The 1.5 days is an estimate; the 3 hours is a timing." |
| V3-05 D2:541 | "No source records that a hire was planned." | 3.7 source note. Delete, or say "The plan was to grow coverage without a hire." |
| V3-06 D2:539 and D3:456 | "Limits of each figure: ..." and "Attribution of the 70%" / "Attribution of the 4 to 1.5 days" (D2:545, D3:458) | 3.3 coaching in the form of the prep's "Do not claim" list. The content is fact (what the figures cover); rename the paragraphs "Scope of the figures" and "What drove the 70%" / "What drove the 4 to 1.5 days" and drop the negative claim wording ("not", "never") where a positive statement works. |
| V3-07 D2:3 and D3:3 | "It covers the whole system and the whole team's work." and "Numbers in this file come from one consistent set." | 3.1 and 3.7. Authoring notes about the file, not facts. Delete. |
| V3-08 D2:523 | "That example is an illustration of the bug class, not a recorded event." and "No example of a real cross-layer bug ... is recorded in any source." | 3.7 source note. Write the bug class as a plain description ("A typical cross-layer bug is ...") without the disclaimer. |
| V3-09 D3 section 22 rows "Cloud regression and releases" and "Cloud regression and manual checks" (D3:528, 529) | "blocking is the cloud team's call; whether it became a gate by December is not recorded" | 3.4 facts only and 3.7. See R3-07. |

Lint-missed internal names: none found. No person names, ticket IDs, URLs outside the Public references tables, file names or class names. Public product names only (Appium, UiAutomator2, XCUITest, Paho, Jenkins plugins, JenkinsPipelineUnit, Jama, Teams, EcoNet). "hybrid-50" and "bench hybrid 02" are example values. "Version 1.6" is an example tag. The words "internship" (D2:3, D3:3, D3:87, D3:417) and "intern" (D3:472) are the only role words; "internship" is fine as the setting, "intern" is V3-03.

## Earlier questions

| ID | Status | Note |
|---|---|---|
| R2-01 | resolved | Math in D3 17 and 22 is correct (51 runs, 4.3 h, 20 h, 23 min, 18 min). The example split double counts booking and flashing (R3-13). |
| R2-02 | partly | 42% + 6% = 48% and 22% shown and correct, but the scope of the average and the nightly share depend on how many benches the nightly job locks (R3-06, R3-11). |
| R2-03 | resolved | One figure of 2 watched days stated in 9.6 and 22; the 200 x 2 min = 6.7 h math is shown. Wording still names "the answer" (V3-01, V3-02). |
| R2-04 | partly | One sentence used in 5.6, 9.6, 18; "not recorded" remains in four places (R3-07). Owner-only fact. |
| R2-05 | partly | Pool file, lease and per-test allocation added in 6.1, 9.8 and 10. The first sentence still says the layout is not recorded (R3-17); the "working design" label remains (R3-01). |
| R2-06 | resolved | Reconciliation 380 / 330 / 420 / 140 / 190 / 90 correct. Smoke 22 versus 20 (R3-10). |
| R2-07 | resolved | Limits count from the previous check; 0.9, 5.5, 4.6 s correct. |
| R2-08 | resolved | 380 - 180 = 200, 400 / 300, 7.5 h correct. Uses 2 minutes for app results (R3-14). |
| R2-09 | partly | Derived 4.8 and 1.8 minutes and the order (wait, one retry, BLOCKED) added. 4.8 is an upper bound, not the reset alone (R3-09). Value label remains (R3-08). |
| R2-10 | resolved | Six reasons are the closed list; section 10 agrees. |
| R2-11 | resolved | Dispute and label rule added. Label "Working rule" remains (R3-01). |
| R2-12 | resolved | Flash failure is the one setup retry; two tries. Tool name label remains (R3-02). |
| R2-13 | resolved | Q4 2024 (October to December). Label "exact date is not recorded" remains (R3-02). |
| R2-14 | resolved | At most 100 and at most 210. |
| R2-15 | resolved | 25% and 52% added. Applied to all 16.8 hours (R3-11). |
| R2-16 | partly | Count rule and 73% added; the rule does not agree with "one lane per job" (R3-04). |
| R2-17 | resolved | 8 h, 16.8 h, 2.1 shown. Source of the 8 h is circular (R3-12). |
| R2-18 | resolved | Versioning paragraph in D2 8 and 9.10. |
| R2-19 | resolved | Accounts created by the cloud team, one heater per account, never deleted. |
| R2-20 | resolved | 2,100 h, 525 h, 1,575 h, 41 tests. |
| R2-21 | resolved | Definition of a match in D3 9.7. |
| R2-22 | resolved | One retry at each level, never around a failed check; D2 8, D3 8 and 10 agree. |
| R2-23 | resolved | Lock plugin state mechanism in D3 5.4 and 9.10. |
| R2-24 | resolved | Weekly suite is the set of cases that can run on both. |
| R2-25 | resolved | Remote build trigger added in D3 5.6 and 9.6. |
| R2-26 | resolved | 15 h, 17.5 h, 10 h on 4 benches shown. |
| Round-2 violations | 14 resolved, 1 partly | The authorship and contribution lines are gone (searched: "authors", "wrote ... about 35" not present). The section 22 source notes are reworded except the deploy-hold row (V3-02). |

## Reopening the remaining "not recorded" items under rule 3.4

| Item | Can rule 3.4 settle it? | How |
|---|---|---|
| Phone, bench and pool counts | Partly, as lower bounds | R3-05: derive from the 7.5 h on 2 benches, the 3 pools and the 80 app cases. |
| Reset wait limit value | Partly | Bound: above 4.8 min on a bench (R3-08, R3-09). |
| Spot-checked row count | No (a count of human work) | State the sample as part of the 2,400 results; no number. Keep out of the text. |
| Weekly comparison case count | Partly | At most 140 firmware cases and at most 330 nightly cases (R3-08). |
| Flash tool name | Yes, generically | "The board vendor's command-line programmer" (R3-02). Name is vendor specific and public; no need to name it. |
| Firmware release candidate date | Done (Q4 2024) | Remove the label (R3-02). |
| Number of firmware releases on the new pipeline | No | Keep "early data". |
| Count of escaped bugs | Bound done (at most 100 / 210) | Remove the label. |
| Cloud gate in December | No (two prep versions) | R3-07, state both versions neutrally. |
| Split inside the 22% of lock hours | Partly | Range by overhead (R3-11). |
| Per-case numbers per lane and trigger | Done (D2 12) | Remove the label. |
| Real cross-layer bug, firmware release count, real incident dates | No | Dates: use the prep's months (R3-03). Bug: keep as a bug class (V3-08). |

## Consistency notes

| Where | Tension |
|---|---|
| D3 12 (7.5 h on 2 benches) versus D3 5.6 and 5.4 (three pools, a pool as a setting) versus the 42% nightly share | Which benches does the 10-hour night cover (R3-06)? |
| D3 5.6 (a job runs one lane) versus the 3 x 3 + 3 job count | R3-04. |
| D3 2.1 versus D3 17 versus D3 12 | "About a third of the day" and "8 of 24 hours" are used as read and as derived in different places (R3-12). |
| D2 6.1 versus D2 10 (measure 3) and 9.8 | The pool file is described in full in three places while 6.1 says its layout is not recorded (R3-17). |
| D2 12 versus D2 9.8 | The 380 results are split 180 / 200 in both. Consistent. |
| D2 22 versus D3 22 | Both give the "about 2 days" figure; consistent after V3-01 and V3-02 are fixed. |

## Design details the writer added beyond the prep files (non-Amazon line)

None contradicts the prep files. Each fits the prep numbers and public tool behavior.

| Detail | Where | Fits prep |
|---|---|---|
| Model matrix record, lease record, bench resource record (examples) | D2 6.1, D3 6 | Yes |
| Pool file of simulated heaters with serial number and owning account; Java lease with an always-closing block; pool size equals parallelism | D2 6.1, 9.8 | Yes (3.5 item 3 and the lease sketch); the pool layout statement conflicts with the "layout not recorded" sentence (R3-17) |
| Check table, limits counted from the previous check, mismatch gives BLOCKED | D2 9.1 | Yes (code sketch) |
| Six BLOCKED reasons (closed list) | D2 9.2 | Yes |
| Versioning as a published major.minor library pinned in each job's build file | D2 8, 9.10 | Yes (Q6) |
| Test accounts created by the cloud team, one per heater, reused and never deleted | D2 9.12 | Yes (P10) |
| Weekly comparison set and difference rule; dispute rule and label rule | D2 9.6, 9.7 | Yes |
| Jenkins retention (30 builds, artifacts for 10) | D2 6.4 | Yes (B8) |
| Public MQTT facts (topics, fields, modes) | D2 7.1 | Yes (pyeconet) |
| Retry nesting: one setup-only retry per level | D2 8, D3 8, 10 | Yes |
| Remote build trigger for the staging deploy | D3 5.6, 9.6 | Yes (3.6: each deploy starts the job) |
| Lock plugin state saved in the controller; resumed build keeps its lock | D3 5.4, 9.10 | Yes (P7); matches public plugin behavior |
| Definition of a match in the comparison week; missed night run again | D3 9.7 | Yes |
| Job count rule 3 x 3 + 3 | D3 5.6, 17, 18 | Prep P3 gives the rule in words; the arithmetic does not fit the lane facts (R3-04) |
| 70% definition (average over benches of lock hours / 24); breakdown 42% + 6% + 22% | D3 12 | Fits N16 and K3; scope of the average is open (R3-06) |
| 18-minute example split | D3 17 | Fits the arithmetic; double counts the 0.5 day (R3-13) |
| Headroom math (doubling the suite; 4 benches) | D3 19 | Yes (L1, P19) |
| Rollback story (about 10 minutes) | D3 9.9, 16 | Yes (3.9) |

## Final read for leftover names, identifiers, tags, authorship and coaching

| Check | Result |
|---|---|
| Person names, aliases, emails | None |
| Class, file, repository and variable names | None (the prep's code-style names such as the step calls and the library name with version are described in words) |
| Tags ([CONFIRM], [GUESS], [inferred], "Verified in code") | None in DELIV; labels in prose remain (R3-01, R3-02) |
| Authorship and contribution share | "About 175 of about 210 new cases were written by QA" (D2 1, 2.4, 17, 20; D3 1, 9.8) stays as a team-level fact behind the 525-hour math and the "no extra headcount" claim; no individual share |
| Coaching and interview-room text | D2:610, the "Limits of each figure" paragraphs and the "answer" wording (V3-01 to V3-06) |
| URLs | Only in the Public references tables |
| Internal or Amazon terms | None; Rheem product names (EcoNet) and Teams, Jenkins, Jama are public |
