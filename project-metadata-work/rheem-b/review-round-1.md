# Review round 1: line rheem-b (Rheem projects 2 and 3)

Files reviewed: DELIV/rheem/02-e2e-test-framework.md and DELIV/rheem/03-regression-pipelines.md (D2 and D3 below). Prep files read fully: rheem/02 and rheem/03 (top-level), and full-model/02 and full-model/03 (compared by diff; they differ only by the SAFE MODE block, the speech length headings and one safe-mode note). Overview read for context. Lint: 0 violations. number_coverage.py: 8 of 444 figures missing; all 8 are section references ("3.6", "3.7") or "700 words" in the prep text. No figure that matters is missing. Coverage-map spot check: 34 rows checked against DELIV text; 33 hold, 1 does not (row for prep 3.7 in file 03, see R1-05).

## Counts

| Item | Count |
|---|---|
| Open questions, must | 9 |
| Open questions, should | 17 |
| Rule violations | 15 |
| Earlier questions | not applicable (round 1) |

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R1-01 | must | D3 section 17, 2.1, 9.1 | 03 section 3.1, N13; C1 math | Before: about 2.5 working days of attended bench runs for about 40 firmware cases. After: about 140 cases run in one overnight run of about 10 hours (about 15 bench-hours). 40 cases at about 5 minutes is about 3.3 hours, not 2.5 days. What explains the before figure (more models per case, manual setup per run, waiting for benches, reruns)? | Add the before-state arithmetic: runs per case, minutes per run, benches available, and what made 2.5 days. Say why 10 overnight hours count as 0 working days in the 1.5 total. |
| R1-02 | must | D3 section 17, 12, 2.1 | 03 K3, K3b, N16 | 70% of the day locked, but the nightly bench lane is about 10 hours (about 42% of 24 h). What fills the rest: release-candidate runs, several pools, manual reservations, extra runs? Is 70% an average per bench or per pool? | Add a derivation of 70% from the stated run times, or state the pool-level average and which runs are counted. |
| R1-03 | must | D3 section 9.6, 3.4 | 03 P8, Q1, N14 | Section 9.6 says the cloud team accepted the 1 to 2 hour hold because it "replaced about 2 days of manual checks". Section 2.1 says the cloud API suite already ran nightly and the 2 watched days were app and cross-layer checks. Which manual checks did cloud regression on a staging deploy replace? | Name the manual cloud checks and their time, or remove the 2-day claim from 9.6. |
| R1-04 | must | D3 section 9.6, 3.4, 5.6, 18, 22 | 03 B7, P8, Q1 | The text has three states for the cloud result: report only; "if it is a gate, a failure stops the deploy"; a gate after steady weeks. The Users table and 3.4 say blocking was the cloud team's call. Which one is the fact for December? | One sentence stating the December state and when it changed; keep the others only as history with dates. |
| R1-05 | must | D3 section 9.8, 6 | 03 section 3.7 table | The coverage map row for 3.7 says "suite sizes and selection", but the per-suite selection is missing: firmware (fault codes, power-loss recovery, mode and limit checks per model, escaped bugs), cloud (every desired and reported field, alerts, energy data, schema checks), app (top user flows on Android and iOS). Section 9.8 gives only the general risk order. | Add the per-suite "how new tests were picked" column to the suite size table in section 6 or 9.8. |
| R1-06 | must | D2 section 5.3, 6.1, 10 (measure 3), 9.8, 18 | 02 3.5 item 3, H3, P3; 03 3.5 | Cloud tests run on simulated heaters and "never used benches", yet section 10 says from October Jenkins bench pools locked a set of heaters for the job and each test got one. What pool or lock gives each parallel test its own simulated heater in November? Do simulator lane jobs lock anything (section 5.5 of D3 shows no lock for that lane)? | Describe how simulated heaters and test accounts are allocated per test in the simulator lane (a pool of simulator instances, a lock label, or a pool file), and in which month each was used. |
| R1-07 | must | D2 section 17, 12, 9.8; D3 section 12, 5.6 | 02 3.8, H4; 03 3.6, 3.7 | About 330 cases run in the nightly lanes (D2) but the automated total is about 420 (D3), and the cloud suite is about 200 after growth. Which cases run only on release candidates or in the extended tag, and how do 330 and 420 relate (for example, 420 minus extended-only cases)? Do the 380 nightly results include bench runs? | A short reconciliation: cases per lane per trigger (smoke, regression, extended), with the 330 and 380 derived from it. |
| R1-08 | must | D2 section 17 | 02 section 6 table, G1; overview N9 | The 75% cut for time to automate rests on 1.5 working days equalling about 12 hours. The working-day length is not stated and the math is not shown. | Add: 1.5 days x 8 hours = 12 hours; (12 - 3) / 12 = 75%. State the day length used. |
| R1-09 | must | D2 sections 6.4, 5, 7.3 (and whole file) | 02 3.4 "BLOCKED reason" and Q3 "fixed list" | Q3 says each BLOCKED needs a reason from a fixed list. D2 never gives the list. The metadata cannot say what the reasons are or how they are counted in the BLOCKED rate. | Add the list of BLOCKED reasons the verdict module can write (bench offline, reset did not finish, app install failed, broker unreachable, unknown pop-up, others) and say where the reason is stored (the skipped message and the triage sheet). |
| R1-10 | should | D2 section 6.1 | 02 3.1, 3.2, F2 | The model matrix has no example record. A new engineer cannot see its fields. | Add one example record in a code block (model family, supported modes, setpoint lower and upper limit, feature flags for leak detection, energy report, Away), derived only from the prep facts. List the added design details. |
| R1-11 | should | D2 section 6.1, 6.4, 9.1 | 02 3.1, 3.3 | The device and account pool and the lease have no record layout: what a lease holds (serial, account, device kind), how locks work in the framework's own pool file in September, and how a lease is released if a test crashes. | Add the lease record fields and the release rule (released at the end of the test, also on failure). |
| R1-12 | should | D2 section 9.1, 9.2, 13 | 02 3.3, B5 | The rule "passes only if all three agree within the time" is not stated as an exact check: which comparisons (desired equals target, reported equals target, board equals reported, screen equals target), which limits apply to which hop (5, 15, 20 seconds measured from the tap or from the previous event), and what happens when two checks disagree. | Add a table of the four checks with the start point of each timer and the verdict for each way to fail. |
| R1-13 | should | D2 section 9.1 step 3, 10 | 02 3.5 item 2, P10 | The baseline reset: what happens when the heater reports a different value than the baseline after the wait, how long the wait is, and whether a failed reset counts toward the one retry. | State the reset wait limit (an example is acceptable if marked as an example) and how it interacts with the one retry. |
| R1-14 | should | D2 section 8, 14 | 02 C1, C4, 8.5 | Phone count and models, build source and install path are covered only as "not recorded" in one place (section 12). Section 5.4 gives no phone count statement. | State once, in section 5.4 or 8, that the phone count, bench count and phone models are not recorded; keep the rest. |
| R1-15 | should | D2 section 16, 22 | 02 section 4 M1, M4, P15 | Three rows in the incident table (clock drift, Monday-night deploys, desired-only false pass) have no date and no figure and are stated as facts in section 10 ("the team asked the cloud team for a no-deploy window"). Section 16 says they are model stories. Which is it? | Decide: either keep them as facts with the same wording everywhere, or move them under "patterns the design addresses" and fix section 10 and section 9 text to match. |
| R1-16 | should | D2 section 22 | SAFE MODE layer of 02 vs sections 2 and 3.6 | The top-level SAFE MODE layer says the heater adapter was for "a lab test heater" and QA "chased a few every morning", and tells no simulator story. The background and full-model say a cloud-team simulator and about three a morning. RULES section 12 says the top-level file wins and section 22 lists the other figure. | Add rows to section 22: device kind in the safe layer (lab test heaters only) versus bench plus simulator; "a few every morning" versus about 3. |
| R1-17 | should | D2 section 9.7, 17 | 02 3.8, N3 | Labels are human, but how were disputes between QA and the lab on Product bug versus Test problem versus Environment settled? Who spot-checked and how many rows? | Add the spot-check rule if recorded; otherwise add "not recorded" in the section. |
| R1-18 | should | D2 section 12, 9.8 | 02 H4, P9 | Nightly durations (5 h cloud and app, 10 h bench) and the per-test minutes (2 and 5) do not link: 380 results at about 2 minutes on one simulator is about 12.7 hours serial. How many parallel heaters give 5 hours? | Add the parallelism implied by the figures (derived from prep numbers, math shown) or say the parallel count is not recorded. |
| R1-19 | should | D3 section 9.12 | 03 B6, P10, H2 | Step 1 says tests are split by tag into groups, step 4 says split by past run time. Which is the first split and which the second version? Where is each test's duration stored for the first nightly after a new test appears? | Rewrite as two versions: version 1 split by tag or count, version 2 by past run time with the average rule for new tests. |
| R1-20 | should | D3 section 8, 5.3, 9.1, 12 | 03 3.2, 3.3, C1 | The default inner timeout is 8 hours, but the nightly bench lane takes about 10 hours. Which timeout did the bench jobs use (the example says 12)? | State the bench-lane job setting and why the default is lower than the run time. |
| R1-21 | should | D3 section 6, 9.1, 9.2 | 03 3.4 | The bench resource record has no example (name pattern, pool label, properties with example values, needs-repair label, note text). | Add one example record in a code block built from the prep facts. |
| R1-22 | should | D3 section 9.3, 10 | 03 C2, P6, B9 | Flash retry: two tries for a wrong version, but the standard rule is one retry for setup errors. Is flashing the same rule or a separate one? What is the tool's name or kind (vendor command line tool is stated; name not recorded)? | State the relationship of the two rules and add "tool name not recorded". |
| R1-23 | should | D3 section 3.3, 14, 20 | 03 H1 | The firmware release-candidate date and month are not stated, and not marked "not recorded". | Add "date not recorded" in section 3.3 or the timeline. |
| R1-24 | should | D3 section 9.8, 17 | 03 P13, D1 | Escaped bugs from the past year became tests: the count is not stated and is not marked "not recorded". | Add the count if recorded, else "not recorded". |
| R1-25 | should | D3 section 12, 17 | 03 K3, Q2 | The prep says bench use matters because benches were the bottleneck and "no new benches bought". The share of lock time that is flashing and health checks is not recorded and not marked. Also no statement of the lab layout (one PC for several benches: how many benches per PC). | Mark the share and the lab layout figures "not recorded"; add the bottleneck sentence in section 12. |
| R1-26 | should | D2 and D3 whole files | 03 3.1 "Results to Jama", 02 3.4 | The link between the two files is only a sentence. The BLOCKED mapping, the evidence bundle, the Jama key and the sync event are described in D2 section 7.3 and D3 sections 5.3, 7 separately. A reader needs one place that traces a result from a test through the library to the sync event. | Add a short end-to-end trace (test result to JUnit XML to library post step to sync event to Jama status) in D3 section 9, with numbered steps, naming the component, data in and data out. |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| D2:48-52 (section 2.4 table, column "Real-world check" and verdicts "Realistic") | "Realistic and common kind of framework", "Realistic" | 3.3: bullet-wording verdicts and coaching are left out. Keep the factual meaning of each term; remove the verdicts and the "Real-world check" framing. |
| D2:54 | "Wording that fits the facts: an end-to-end test framework ... " | 3.3: resume bullet wording advice. Remove. |
| D2:362 | "Present the number as a trend, not a lab-precise figure." | 3.3: interview-room advice. Rephrase as a fact: "The figure is a trend; labels are human." |
| D2:496 | "What not to claim from these numbers: ..." paragraph | 3.3: what to say or avoid. Rewrite as facts about each figure's limits or remove. |
| D2:498 | "so 'saved a hire' is not claimed." | 3.3: coaching. State only: "No source records a planned hire." |
| D2:158 | "...and the numbers model would need redoing. The model assumes a simulator exists." | 3.7 (tags and source notes) and 3.4: refers to the prep's "numbers model". Remove the sentence or state the fact: "Run counts depend on the simulator." |
| D2:432 | "The model gives about 2 minutes on the simulator and about 5 minutes on a bench ... as an example." | 3.7: source note ("the model"). Write "An example: about 2 minutes ... ". |
| D2:471 | "The prep material marks the first three as model stories." | 3.7: source note naming prep. Remove; keep "dates are not recorded". |
| D2:472-478 (incident rows 1 to 3) and D2:503 | Facts stated as incidents next to "model story" wording | 3.4 facts only; see R1-15. |
| D3:43 | "Wording that fits the facts: expanded automated regression ..." | 3.3: resume wording advice. Remove. |
| D3:324 | "In a model story, one early library change broke every job at once" | 3.7 and 3.4: "model story" is a made-up tag. |
| D3:404 | "The first row is a model story." | 3.7: same. |
| D3:429 | "What not to claim: that all manual testing is eliminated; ..." | 3.3: what to say or avoid. |
| D3:497-498 (section 22 rows "The resume bullet uses 60%" and "A fallback exists if no release ran: the plan for the next release was about 1.5 days ...") | Coaching fallback text and resume reference | 3.3 coaching; the second row gives a "fallback" answer, not a figure. Rewrite as a plain statement of the two figures or remove. |

D3 section 2.2 ("Real-world check" column with "Normal work; size needed") and the "Claim" framing carry the same bullet-wording verdicts as D2 section 2.4. Counted as violation 15 of the same type (D3:36-41); the table above lists 14, this note is the 15th.

Lint-missed internal names: none found. No person names, aliases, ticket IDs or URLs outside the Public references tables. "Teams" is a public product name and allowed. "Lockable Resources", "JenkinsPipelineUnit", "Timestamper" are public tools. No code identifiers seen (the writer replaced them with job words).

## Consistency notes (contradictions found; each is also covered by an open question above)

| Where | Contradiction |
|---|---|
| D3 9.6 vs D3 2.1 | "Replaced about 2 days of manual checks" versus the cloud API suite already running nightly (R1-03). |
| D2 10 (measure 3) vs D2 9.7 and 17 (P3 attribution) | October bench-pool locks versus tests that never used benches (R1-06). |
| D2 12 (330 nightly cases) vs D3 6 (420 total) | Not reconciled (R1-07). |
| D3 17 vs D3 12 | 70% of the day locked versus a 10 hour nightly lane (R1-02). |
| D3 9.12 steps 1 and 4 | Split by tag versus split by past run time (R1-19). |
| D3 8 | Default inner timeout 8 hours versus a 10 hour bench lane (R1-20). |
| Rule 3.6, D2 22 | The SAFE MODE layer wins per RULES section 12; D2 follows the full model without listing the difference (R1-16). |

Numbers checked and correct: 0.75 / 2.5 = 0.30; 120 x 20 = 2,400; 2,400 x 2.5% = 60 and 2,400 x 0.75% = 18; 120 x 2.5% = 3 and 120 x 0.75% about 1; 175 x 3 = 525; 40 hours x 11 weeks = 440 plus 5 x 11 = 55 gives 495; (4 - 1.5) / 4 = 62.5%; 140 cases, about 180 bench runs x 5 min about 15 hours, over 2 benches about 7.5 hours; 0.5 + 2.5 + 1 = 4; firmware 40 + cloud 120 + app 50 = 210 and 140 + 200 + 80 = 420; 100 + 80 + 30 = 210 new cases.

## Design details the writer added beyond the prep files

The prep files are the story for this line. Added or sharpened details found in the DELIV text, with a check against the prep files:

| Detail | Where | Fits prep? |
|---|---|---|
| Public protocol facts: MQTT TLS, desired and reported topics, transaction ID, fields list, modes list (Off, Energy Saver, Heat Pump, High Demand, Electric, Gas, Performance, Vacation), "Wi-Fi signal only on MQTT" | D2 7.1 | Yes. Taken from the prep sources section and the open-source client named there. |
| Retention "Jenkins keeps 30 builds per job" and "artifacts for last 10 builds, about 10 days for a nightly job" | D2 6.4 | Yes. 30 and 10 appear in the library sketch and B8; the "about 10 days" is in F3. |
| Steps file "present from October" | D2 6.4 | Yes (timeline of the prep). Month taken from the October pool change; confirm it is stated in the prep (the prep says only "for the few Jama cases that have steps"). Flagged R1-26 for one trace; low risk. |
| Agent split: Linux agent for Prepare and simulator lanes, lab agents for bench, Mac agent with phones | D3 5.1 | Yes (3.3 and 3.5). |
| "A lab agent has a different workspace, so firmware is stashed" | D3 9.1 | Yes (3.3 comment). |
| Alert via Teams for a broken bench | D3 5.1, 7, 15 | Yes (B1, B5, E2). |
| "A job runs one lane, so each build sends one Jama event" | D3 5.3 | Yes (3.3 text). |
| "Merge smoke builds are not sent to Jama, by design" | D3 7 | Partly. Prep 3.6 says only the staging deploy results stay in Jenkins and "every nightly and release-candidate job sends its results to Jama". Merge smoke not sent is implied, not stated. No contradiction; confirm wording. |
| "Polling off in December except a nightly safety check" | D3 2.1, 9.7 | Yes (overview and file 01). |
| "Setup time was timed for the last two suites" | D3 9.11 | Yes (P17). |
| The 2-day cloud justification | D3 9.6 | Conflicts with prep N14 (R1-03). |
| "About 2.5 days of watched bench runs became one overnight run" | D3 17 | Matches prep wording but not its arithmetic (R1-01). |
| No contradiction found between added detail and prep for: framework versioning and fixed version, model fan-out (one model per family nightly), quarantine lane, "BLOCKED rate watched", "no-deploy window". |

## Coverage walk summary

Prep sections and questions of 02 (sections 0 to 9; questions A1 to O1 including P1 to P18 and Q1 to Q8) and 03 (sections 0 to 9; questions A1 to L1 including K3b, P1 to P19, Q1 to Q8) were each traced to DELIV text. Answerable from the metadata: all except the points listed above (R1-01 to R1-09, R1-14, R1-22 to R1-25). Safe-mode answers are covered through the same facts. Skipped as ownership or coaching (acceptable): speaker lines, who did what, "things only you can answer", review logs, "Do not claim" (but see violations: DELIV reintroduced it).
