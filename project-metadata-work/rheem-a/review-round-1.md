# Review round 1: rheem-a (Rheem context and project 1)

Reviewed: README.md, 00-context.md, 01-jenkins-jama-sync-service.md, glossary.md in DELIV/rheem. Read in full: top-level and full-model 00-overview and 01 prep files (the full-model 01 differs from the top-level 01 only by the missing SAFE MODE layer and two headings), coverage-map.md, term-map.md, handover-v1.md. Files 02 and 03 belong to rheem-b and were not reviewed.

## Counts

| Item | Count |
|---|---|
| Open questions, must | 7 |
| Open questions, should | 23 |
| Open questions, total | 30 |
| Rule violations | 12 |
| Earlier questions | none (round 1) |

Checks run:
- Lint over the four files: 0 violations.
- number_coverage.py: 11 of 596 prep figures missing. All 11 are section references (0.2, 0.3, 3.1, 3.7, 5.5 minutes), a bullet length (195 characters) or a speech length (760 words). None is a project fact. Nothing to add.
- Coverage-map spot check: 32 rows read against the DELIV text (overview headings 0.2 to 8; file 01 headings 3.1 to 3.10, 5, 6; questions A2, A5, B7, B11b, C4, C6, D4, E3, G3, I2, J1, K1 to K3, M1, N4b, N8, P2, P9, P15, P17, Q2, Q9). All 32 are covered at the stated place, except the gaps raised in R1-06, R1-13 and R1-20.
- Arithmetic re-done: 250 x 1.2 min = 5 h; 45 x 6 x 24 = 6,480; 30 x 6 x 24 = 4,320; 10 + 10 + 12 = 32; 2,400 x 2.5% = 60; 2,400 x 0.75% = 18; 0.9 / 6 = 0.15; 3.4 / 8.5 = 0.40. These hold. Items that do not reconcile are in R1-01 and R1-18.

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R1-01 | must | 01 s12, s17 (90th percentile, median build-up) | 01 s3.7 table | The version 1 90th percentile is given as about 12.5 min "poll wait up to 10 min plus work". The same file gives 1.5 min Jenkins archiving + 1.9 min work, so the worst case is 10 + 1.5 + 1.9 = about 13.4 min. The median build-up 1.5 min + 5 s + 1.9 min is about 3.5 min, not 3.4. Which figure is right, and what does the 90th percentile mean (builds, jobs, days)? | Show the math in the text, or say the figures are rounded and give the window and the count of builds the 90th percentile covers. List the other figure in section 22 |
| R1-02 | must | 01 s12, s17 | 01 s3.7 closing paragraph, E2, G1 | A big release-candidate build is given as about 520 Jama calls and about 5 min end to end. At the stated throttle of 5 calls a second, 520 calls take about 104 s, plus about 80 s for Jama to build the runs, plus the Jenkins fetch, which is about 3.2 min, not 5. Where do the other minutes go (response time above the throttle, readiness checks, retries, Jenkins 1.5 min archiving counted in the 5)? Also say how about 520 splits (cycle, readiness checks, pages, updates, comments) | Add the split and show that it adds up to the 5 min, stating whether the 5 min includes the 1.5 min of Jenkins archiving |
| R1-03 | must | 01 s8 (mapping file), s7.3, s9.3 step 4 | 01 s3.4, s3.5 | The mapping file is said to map a job pattern to a project and a plan only, yet the cycle-creation call lists the test groups to include. Where does the group list come from for each job (the file, the plan, a Jama setting, a rule such as "automated groups only")? A new engineer cannot rebuild the create-cycle call without it | State the source of the group list and what happens when a plan has no automated group or a group is added later |
| R1-04 | must | 01 s9.3 step 5 | 01 Q9 | The worker compares the number of runs in the cycle with "the test groups' case count". How is the expected count obtained (which Jama call, counted when), how often is it checked ("every few seconds"), and what is the time limit? Also what happens to an event retried later when the cycle already exists (reuse the saved cycle id and continue)? | Give the call that returns the expected count, the check interval and the time limit, and the retry path. Mark as added design detail if the prep does not give them |
| R1-05 | must | 00-context s6 (time share paragraph) against s4 and s12 | 00-overview s3, 02 prep | Section 6 says the team leaned on "the cloud team's simulated heater". Section 4 says it is "not recorded" who built the simulator, and s12 repeats "whether it was built by the cloud team is not recorded". The three statements disagree | Use one wording everywhere. For example: "a simulated heater used by the cloud tests" and keep the builder in the not-recorded list |
| R1-06 | must | 01 s9.5 (version 1), s16 row 2 | 01 s3.7, M2, P1, P2, Q8 | How did the poller know which builds it had already seen, before and after the fix (it "tracked build numbers")? Where was that state kept, how did it call each job, how did it guess the plan "from the job name", and how did polling for the freestyle jobs (mid-August to December) differ from the first poller? Version 1 is half of the 60% comparison and has no steps | Add a numbered flow for the poller with its state, the per-job call, the plan guess rule and the fixed build-number tracking |
| R1-07 | must | 01 s16 and s9.5, s10, s21, s7.5 | 01 s8 items 1, 9; M2, C2, Q10 | Several facts are written as uncertain in the middle of sentences (see violations V-01 to V-05). The reader cannot tell which incidents are part of the story. Decide one rule and apply it everywhere | Write the three incidents (pilot worst-result bug, missed-build bug, first steps mistake) as part of the project story, as the prep does, and put all "not recorded" items in one list at the end of s22 or in 00-context s10 |
| R1-08 | should | 01 s6 (all subsections) | 01 s3.1, s3.3, E1, E3 | The template asks for example records. None is shown. Give one example event (all eight fields with values), one events-table row, one results-table row and one key-cache row, using the prep's example values (a firmware product, version "2.4.1-rc3", build 457, a failed test with "Expected 125F, got 120F") | Add four short example records in section 6 |
| R1-09 | should | 01 s6.2 | 01 s3.3, E3 | Table content is described by field list only. Which fields are indexed or unique, what is stored in "counts" (cases, updated, unmapped), when the 90-day purge runs, and how a stale key-cache entry is handled (item deleted or moved in Jama) | Add keys and constraints, the purge, and cache invalidation. Mark as added design detail |
| R1-10 | should | 01 s7.1 | 01 s3.3, H1 | The prep says a bad or missing signature gives 401 and an event older than 5 minutes is rejected. DELIV states 401 for the stale case and 202 for a duplicate. What does the endpoint return for a malformed body (missing field), and for a job not in the mapping file (202 or 200)? | State the replies for each case, and list those the prep does not give as added detail |
| R1-11 | should | 01 s9 (flows) | 01 s3.5, L2, Q1, B12, O1 | Missing flows: (a) replay of a dead or failed event, (b) adding a new job or a new release plan (the QA lead's pull request to the mapping file, the one-line pipeline change), (c) what QA does with the unmapped list and the chat summary, (d) a manager reading a cycle during a sync. Each needs trigger, numbered steps, data in and out | Add flows G, H and I with numbered steps and a short text diagram |
| R1-12 | should | 01 s9.1 | 01 s3.2 | The event fields come from the pipeline (product, version) but the file does not say where they come from in the Jenkinsfile (parameters, job config), what values product can take (firmware, cloud, app), or what happens when the version parameter is empty | Add the source of product and version for each team and the empty-version case |
| R1-13 | should | 01 s8, s10, s12 | 01 C6, 00-overview s4 | The throttle is 5 calls a second, but the file never says how it was chosen or whether Jama gave a limit. 00-context s4 says the Jama admin "advised on API limits". Prep C6 says "the real limit you were given" is open | Say how 5 calls a second was chosen (admin advice, a safe default, measured) and that Jama's real limit is not recorded. Give why 4 threads, 15-min lease, 5-min window and 10-s timeout were picked, or say they are not recorded (see R1-27) |
| R1-14 | should | 01 s10 | 01 s3.6, F3, P3 | Retry rules are spread over a table. Which failures are "retryable" and which are not (429, 5xx, timeouts, 4xx other than 429, a missing report, an unmapped key)? Is the backoff per call inside one sync or per event, how many tries before the event goes back to the queue, and how does the 1-2-4-60 minute schedule relate to the 24 h dead limit? | Add a retry table: failure | retryable or not | where retried | schedule | limit |
| R1-15 | should | 01 s7.4 | 01 s3.4, C3 | Jama has five statuses. The file maps four. When is INPROGRESS used (during a sync, never)? What status does a run get when all its JUnit results are NOT_RUN, or when the build is UNSTABLE with no report? | State whether INPROGRESS is used, and the status for the empty and mixed cases |
| R1-16 | should | 01 s12 | 01 s3.7, E2 | No storage or sizing figure. From the prep numbers: about 15 syncs a day x about 35 results is about 525 rows a day, so about 47,000 rows over 90 days. Say so, with the math, and say that VM size and database size are not recorded | Add the derived storage figure with the math, and a not-recorded line for the VM and database size |
| R1-17 | should | 01 s12, s6.5, 00-context N4 | 01 B11b, E2, P9 | About 15 synced events a day: how many are nightly and how many release-candidate? N4 says about one release-candidate build a week across three teams, and about 10 a day in December with about 12 jobs. A reader cannot rebuild 15 from these | Give the split, or show a derivation (jobs x nights, release-candidate builds a week) from the prep numbers |
| R1-18 | should | 01 s17 (latency, time study) | 01 s3.7, N3, P12 | No sample sizes. How many builds were in each 2-week latency window, and how many people and cycles were timed in each 3-week study? The 20-night figure in project 2 shows the prep does give sample sizes when they exist | Give the sample as derived math (for example about 15 a day x 14 days for the all-jobs figure, noting that only cloud and app jobs were compared) or say not recorded |
| R1-19 | should | 01 s14 | 01 s3.10, K3 | The service's own pipeline is one line (build, tests, image, deploy). Missing: how the image is versioned, how a bad service release is rolled back (previous image), whether the sandbox Jama run gates the deploy, and who approves | Add the stages, versioning and rollback. Mark as added design detail |
| R1-20 | should | 01 s15 | 01 s3.10, F3, P5 | Monitoring lists counters and alerts but no thresholds or owners. Which counter would show a stuck queue or a Jama outage (queue age, count of events in claimed state, 429 rate)? Who receives the chat alert, and what does the unmapped summary contain? | Add a table: signal | meaning | alert condition | who reads it. Mark conditions the prep lacks as added detail |
| R1-21 | should | 01 s8 | 01 s3.3, s3.6 | Missing config values: the reconcile schedule time and look-back (one day is given, the hour is not), the sweeper interval, the dispatcher interval (5 s is in s9.3 only), the retry limit for a missing report, the 90-day purge | Gather every timing and size setting in one table in section 8 |
| R1-22 | should | 01 s5, 00-context s3 | 01 s3.10, 00-overview s2 | Facts about Jama and Jenkins in use are absent: Jama hosted or self-hosted, the three Jama projects (what they hold), the number of Jenkins controllers and agents, how many test cases per plan (about 250 results a week hints at the size). Say what is not recorded | Add a short "deployment of the tools" table with "not recorded" where nothing is known |
| R1-23 | should | 00-context s4 | 00-overview s4 | Team size is given for QA (about 5) but not for the engineering side: how many engineers and interns worked on the three projects, the size of the engineering group, the number of release teams | Add the figures or one line that they are not recorded |
| R1-24 | should | 01 s13 | 01 s3.9 | No count of unit or integration tests, no list of the negative cases (bad signature, stale event, duplicate, 404 report), no description of the sandbox project size. The 429 test is described; the others are not | List the named cases per level, and state that counts and coverage are not recorded |
| R1-25 | should | 01 s7.4, s9.3 | 01 s3.4 | The comment format on failed or blocked runs is not shown: what text, which fields (error text, link, model list for worst-result), how long errors are cut, and how a step note differs from a comment. Same for the cycle description text ("sync in progress" and the final counts) | Add an example comment and an example cycle description |
| R1-26 | should | 01 s9.3 | 01 s3.3 code comment "worst result wins when one key has many JUnit cases" | When one Jama key has many JUnit results (one per heater model), how is the key found for parameterized test names, and does the per-model list in the comment have an order? Also what happens when the same key appears in two different job types in one build | Add the grouping rule and the ordering of the comment lines |
| R1-27 | should | 01 s18 | 01 s3.3, s3.6 | The decisions table gives reasons for most choices but not for the numbers: 4 workers, 5 calls a second, 15-min lease, 5-min window, 10-s timeout, 10-min poll interval, 90-day retention, 24-h dead limit. Each is a decision a reader may ask about | Add one row each: value | options | why. If the prep gives no reason, say not recorded |
| R1-28 | should | 00-context s9, s11 and 01 s22 | full-model 00-overview s6, 01 s2 | Rule 12 says the top-level file wins and section 22 lists the other figure. The full-model files give "status-update latency by 60%" in the suggested bullet and the 60-second speech. Only the resume wording is in 00-context s11. Section 22 of file 01 does not list the full-model wording. Also N16 compares two different sources (spreadsheet vs lock logs) and the strength table calls 60% (project 3) the weakest figure, with no row in s11 | Add the full-model differences and the N16 source difference to section 22 / s11 |
| R1-29 | should | glossary.md | 01 s3.9, s3.10, 00-overview s7 | Terms used in the files but not defined: WireMock, Testcontainers, Mockito, Micrometer, Actuator, JSON Patch, triage, evidence bundle, shard, bench health check, sweeper, dead event, unmapped list (present as "Unmapped test"), reconcile | Add the missing terms with one line each, and a public link for WireMock, Testcontainers, Micrometer and Actuator in the references table |
| R1-30 | should | 01 s2 and s3 | 01 s0 table (real-world check), J3 | Non-functional requirements lack numbers other than 15 minutes: availability target, maximum build impact (10-s timeout), maximum loss (none). State them as a table with value and source (prep) so a reader sees which are targets and which are measured | Add a requirements table: requirement | value | measured result |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| V-01: 01-jenkins-jama-sync-service.md:207 | "(If the real behavior differed, step runs got the run status only.)" | 3.7 (a confirm-style tag written as a sentence) |
| V-02: 01-jenkins-jama-sync-service.md:319 | "(Whether the missed-build bug really happened is not confirmed in the sources.)" | 3.7 and 8 (uncertainty note; belongs in one not-recorded list) |
| V-03: 01-jenkins-jama-sync-service.md:355 | "The database has a daily backup (recorded as the plan, not confirmed)" | 3.7 |
| V-04: 01-jenkins-jama-sync-service.md:421 | "The sources describe these cases as possible stories; none is confirmed as a real dated incident." | 3.7 (source note; also contradicts s16 table, which states the incidents as events) |
| V-05: 01-jenkins-jama-sync-service.md:532 | "the missed-build bug (if it happened)" | 3.7 |
| V-06: 01-jenkins-jama-sync-service.md:463 | "Claims the figures do not support: ..." (a list of what not to claim) | 3.3 item 3 (interview-room advice and bullet-wording verdict, from the prep's "Do not claim" list). The facts inside (85% is results-recording time only; 60% is against polling) are already in s17 table and s22 and can stay as plain statements |
| V-07: 00-context.md:6 | "The team is best described as the water heating engineering group in Montgomery." | 3.3 item 3 (the prep's "say this only if it matches your team" coaching) |
| V-08: 00-context.md:135-147 | "Strength of each figure (how direct the evidence is)" with Strong / Medium / Weakest | 3.3 item 3 (interview defence weighting, "how hard it is to defend"). Keep "how measured" and the evidence, drop the ranking |
| V-09: README.md:35-44 | "How the wording changed from the original bullets, and why" and the "no-number" wording; for example "The original claimed more than can be shown." | 3.3 item 3 (bullet-wording verdicts). Keep the two bullet versions word for word (rule 5); drop the verdicts |
| V-10: README.md:53-54 | "(written by the rheem-b line)" | Process wording that means nothing to a reader of the folder; also 4 (internal process name) |
| V-11: 01-jenkins-jama-sync-service.md:111 (diagram) and :184 | Example names: plan "WH FW 2.4.1" and cycle "2.4.1-rc3, Jenkins #457" | 4.3 (they read as resource names). Describe them in words: "a plan named for the product and release, a cycle named for the version and build number", and keep the example only as a value in R1-08's example records if the sources allow |
| V-12: 00-context.md:153 | "The sources for the figures are a consistent model, not company records... Names given to the three code bases in the source material were examples." | 3.7 (source note about the prep material). If the numbers model must be stated as a model, say it once in README and drop the reference to "source material" |

Not violations, checked: no names or aliases, no identifiers, no URLs outside glossary, no tags such as [CONFIRM]; the lint is clean. Terms such as "Teams" were replaced by "chat"; that is allowed.

## Design details added beyond the prep files

Taken from handover-v1.md and from my read of the DELIV text:

| Detail | Where | Fits the prep? |
|---|---|---|
| Event status names (new, claimed, done, failed, dead, no tests) | 01 s6.2 | Fits. The prep names claimed, done, failed, dead and "no tests"; "new" is implied |
| A duplicate event returns 202 | 01 s7.1 | Fits (prep: the insert is a no-op); status code is implied |
| A stale event (older than 5 minutes) returns 401 | 01 s7.1 | Not stated in the prep; the prep gives 401 only for the missing or bad signature. Needs a source or a "not recorded" (R1-10) |
| The endpoint checks the mapping file before saving, and skips unmapped jobs | 01 s9.2 step 4 | Fits (prep s3.1 step 4 comment) |
| Dispatcher runs every 5 seconds; sweeper returns expired leases | 01 s9.3 | Fits (prep s3.3) |
| Cycle id saved before runs are updated; the cycle description "sync in progress" | 01 s9.3 | Fits |
| Dated table of incidents with "Pilot (July)", "Version 1 (July to August)" | 01 s16 | Prep gives no dates for the incidents; "July" for the pilot bug comes from the pilot period in s20. The "Design review" rows cite the prep's review log (a process history that the handover skipped), so the table mixes real events with design fixes. Keep only what the prep tells as project history; the two design-review rows belong in s18 |
| "Version 2 cost another three weeks" | 01 s18 | Fits K3 |
| "Jenkins admin's worry ... approved it" | 01 s21 | Fits M1 |
| "Chat alert" instead of the named product | throughout | Fits |

No added detail contradicts a prep file. Two internal tensions inside DELIV, both raised above: the 90th percentile and the 5-minute big-build time (R1-01, R1-02), and the simulated heater wording (R1-05).

## Walk of the prep files (summary)

| Prep file | Result |
|---|---|
| rheem/00-overview.md (sections 0 to 8) | Section 0 is coaching, skipped correctly. The facts inside it (numbers and how measured, safe defaults for open items, claims not supported) are in 00-context s9 to s12. Sections 1 to 8 are covered. The only loss: the EcoNet fields are described in words, which is correct under rule 4 |
| rheem/full-model/00-overview.md | Same as above, and the only differences are the suggested-bullet wording and the missing safe layer. See R1-28 |
| rheem/01 sections 0 to 3 | Covered. See R1-03, R1-04, R1-06, R1-08 to R1-12, R1-25, R1-26 for depth gaps |
| rheem/01 sections 4 A to Q (about 100 questions) | Every question has a place. The facts behind J2, L2, M1 to M6 are in s21, which is long prose; consider a table of "adoption steps" and "requirements work". A1 to O2 answerable from the file |
| rheem/01 sections 5, 6 | Covered (s17, s18, s19). V-06 is the only issue |
| rheem/01 sections 7 to 9 | Section 7 (review log) is process history, skipped correctly. Section 8 open items are reflected as not-recorded lines, but scattered (R1-07). Section 9 sources are in the glossary |
| rheem/full-model/01 | Same text as the top-level file less the safe layer; nothing extra to cover |

## Verdict for the fix round

The facts and the numbers are in. The work now is depth (R1-03, R1-04, R1-06, R1-08, R1-11, R1-14), the two arithmetic gaps (R1-01, R1-02), one consistent way of stating what is not recorded (R1-07, V-01 to V-05, V-12), and removal of coaching text (V-06 to V-09).
