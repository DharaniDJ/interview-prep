# Review round 2: rheem-a (Rheem context and project 1)

Reviewed: README.md, 00-context.md, 01-jenkins-jama-sync-service.md, glossary.md in DELIV/rheem (read in full). Prep read: top-level 00-overview and 01 (all 22 question groups A to Q, sections 3, 5, 6, 7, 8), plus the full-model pair, which is the same text without the SAFE MODE layer. Also read: RULES.md, review-round-1.md, response-round-1.md, handover-v1.md, coverage-map.md (spot checked). Files 02 and 03 belong to rheem-b; only their listing in README.md was checked.

## Counts

| Item | Count |
|---|---|
| New open questions, must | 4 |
| New open questions, should | 16 |
| New open questions, total | 20 |
| Rule violations | 7 (all minor) |
| Earlier questions R1-01 to R1-30 | 20 resolved, 10 partly, 0 not |
| Earlier violations V-01 to V-12 | 12 resolved |

Checks run:
- Lint over the four files: 0 violations.
- number_coverage.py: 11 of 596 prep figures missing. Same 11 as round 1: section numbers (0.2, 0.3, 3.1, 3.7, 5.5 minutes), 195 characters (a bullet length), 760 words (a speech length). None is a project fact.
- Coverage: all A1 to Q10 questions (about 110) walked against the DELIV text by topic; each has a place. Two thin spots are in R2-20. Rows checked in the coverage map against the text: the new rows for R1-03, R1-04, R1-06, R1-11, R1-14, R1-20, R1-21, R1-27 and the older rows for section 3.1 to 3.10 headings, B7, B11b, C4, C6, E3, F3, G3, H1, I2, J1 to J5, K1 to K3, M1, N4b, P2, P5, P9, P17, Q2, Q9. All point to real text.
- README.md lists rheem-b's two files (02-e2e-test-framework.md and 03-regression-pipelines.md) in its file table and says each ends with its own Glossary section. Both files exist in DELIV/rheem. Resolved.
- Arithmetic re-done: 1.5 + 0.1 + 1.3 + 1.7 + 0.1 = 4.7; 520 / 5 = 104 s; 15 x 35 = 525; 525 x 90 = 47,250; 30 x 6 x 24 = 4,320; 45 x 6 x 24 = 6,480; 10 + 1.5 + 1.9 = 13.4. All hold. One input does not hold (R2-02).

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R2-01 | must | 01 s8 (mapping file, Plan ids), s9.1 (where the event fields come from), s9.5 step 4 | 01 s3.4, s3.5, B8, P9 | How does the service choose the exact Jama plan for one event? Inputs named in the text: job pattern, product, version, a plan-override parameter, "Nightly" plan per product, "that release's plan". The rule that joins them is never written: which input is matched first, how a release-candidate build is told from a nightly build (the version being empty? a job name part? the job pattern?), and where the plan id for a release comes from once the mapping row exists. Version 1 had no product or version, so how did the name-based guess tell a nightly from a release candidate? | Write the rule as ordered steps with the inputs and output (for example: override parameter first, then job pattern plus version, then the nightly plan of the product) and say what version 1 used. Mark as added design detail where the prep gives only the outcome |
| R2-02 | must | 01 s6.5, s12 (big build, call split, storage), 00-context s9 (N12) | 01 s3.7, E2, G1; 00-overview N12, N8b | A big release-candidate build is given as about 500 results and about 500 run updates, but the December suite holds about 420 automated cases in total (140 + 200 + 80), and Jama makes one run per test case. About 500 updates cannot happen unless "results" (JUnit cases, which can repeat per heater model) and "runs updated" (one per Jama key) are different numbers. The call split (500 updates + 10 pages + 1 + 9 = 520) and the 4.7-minute time use 500 as runs. The nightly figure in 00-context N8b (about 380 results from about 330 cases) shows the same difference | Separate the two counts everywhere: JUnit results in a big build, distinct Jama cases (at most 420), runs updated. Redo the call count and the time derivation on the runs figure, or explain that a big build means more than one plan or cycle. Show the math and put the other figure in s22 |
| R2-03 | must | 01 s7.4 (last paragraph of the table notes), s9.3 step 1 and step 4, s6.2 (counts) | 01 s3.3, s3.4, D3, Q4 | Two contradictions about the "no tests" path. Section 7.4 says a build with a bad result and no report is marked "no tests" and "its runs stay NOT_RUN, as Jama created them", so a cycle exists. Section 9.3 marks "no tests" at step 1, before the cycle is created at step 4, so no cycle exists. Which is true? Also, "otherwise the event is flagged" (step 9, section 6.2) is never defined: is flagged a status, a column, a chat alert? | Say whether a cycle is created for a "no tests" event (and, if not, remove the NOT_RUN sentence). Define "flagged" as one status or alert, with what the reader sees and what the replay does with it |
| R2-04 | must | 00-context s4 (cloud team row), s6, s12 (last bullet), s10; handover | 00-overview s5 table, "cloud team built the simulated heater" (line 210), "Gave staging test accounts and their simulated heater" (line 224), "a simulator built by another team" (line 144), s7 closing paragraph (line 201) | Round 1 settled the wording as "who built it is not recorded". The prep story names the builder: the EcoNet cloud team built and provided the simulated heater. Rule 3.4 says the prep files are the story for a non-Amazon line, so this is a recorded fact, not a gap. 00-context s4 and s12 and s10 still list it as not recorded | State that the cloud team built and provided the simulated heater (neutral wording, no name), keep "who built the simulated heater" out of the not-recorded lists in 00-context s10, s12 and the handover. The framework's adapter for it is rheem-b's topic |
| R2-05 | should | 01 s9.3 step 4, s10 (crash halfway) | 01 s3.3 code comment, F2 | "The cycle id is saved before any run is updated" leaves a window: Jama has created the cycle but the service crashed before it saved the id. The retry would then create a second cycle for the same build. The text says "no second cycle is made" only for a crash after the save | State how the window is closed (for example look up an existing cycle by its name, version plus build number, before creating, or save an intent row first) and that a duplicate cycle is detectable by name. Mark as added design detail |
| R2-06 | should | 01 s10 (last paragraph), s6.5 (source of truth), s11 | 01 P17, E5, F2 | "The data can be rebuilt from Jenkins" holds only for builds Jenkins still keeps: the text says Jenkins keeps the last 30 builds per job, while results rows are kept 90 days. What can be rebuilt after a lost database (the last 30 builds per job, the events table, the cycles already in Jama)? What does the daily backup cover and how long is it kept? | Say what the rebuild covers (builds still in Jenkins plus what Jama already holds), that older rows would exist only in the backup, and give the backup retention as a derivation (for example the same 90 days) or add it to the not-recorded list |
| R2-07 | should | 01 s9.4 (reconcile), s8 (look-back), s12 (Jenkins calls) | 01 s3.3, F4, P15; 00-overview N6 | How does the reconcile know that a build "has tests"? One Jenkins call per build, or the list call with a field? The 30 calls a day in December count 12 nightly checks, which is one per job, so a per-build test-report check is not in the figure. Does the reconcile cover only jobs marked "events", or polling jobs too? When does it run: the hour is listed as not recorded, but the goal (results before morning triage) and the overnight bench runs (about 10 h) set it | State the call used to find builds with tests and add it to the call count (or show it fits the 12), state which jobs it covers, and give the run time as a derivation (after the overnight runs end and before morning triage; no new number) |
| R2-08 | should | 01 s9.2 steps 2 and 3, s7.1 table | 01 s3.1, H1 | Flow B step 3 says "otherwise rejects" without a code, while the table in s7.1 gives 401 for a stale event and 400 for a bad body. Step order is also unclear: the body is parsed after the signature check, so a bad body with a good signature gets 400 and a bad body with a bad signature gets 401 | Put the codes in the steps and state the order of checks (signature first, then parse, then time window, then mapping) |
| R2-09 | should | 01 s7.2 item 8, s8 (throttle), s11, s22; glossary Public references | 01 C6, B-sources | Jama's real rate limit is "not recorded", and the research above (public support article titled "REST API Throttle Limits (HTTP 429 Response Code)" on Jama's support site; the numbers inside were not readable from here) shows a public documented limit exists. Rule 3.4 allows public tool docs. Also public: Jama's REST API (and its cloud MCP server) is limited to users with a named creator licence, which fits the design (a service account that writes Test Center items) and is a real requirement of the service account | State that Jama documents a throttle that answers 429, add that article to the Public references table (title and link), and state the named-creator licence need for the service account. Keep the exact limit as "set by the Jama instance; the real figure is not recorded" unless the writer can read the article. Say how 5 calls a second compares in words (conservative) only if the article's number is read |
| R2-10 | should | 01 s9.3 step 5, s8 timing table, s10 retry table, s22 | 01 Q9, 3.3 comment | The readiness-check interval and time limit are "not recorded". They can be derived from prep numbers: a median wait of about 80 s with about 7 spare calls in a median sync (45 calls minus 35 updates, create and pages) gives about 4 to 5 checks, so a check every 15 to 20 s. The limit must be below the 15-minute lease and above the biggest wait; the 15-minute goal and the lease give an upper bound | Add the derived interval (show the math: 80 s / about 5 checks = about 16 s) and the derived bound for the limit (below the 15-min lease, so a stuck wait returns the event to the queue before the lease expires). Mark as added design detail and remove the entry from the not-recorded table |
| R2-11 | should | 01 s10 (note after the retry table), s22 (Intervals) | 01 s3.6, F3 | "The number of call-level tries is not recorded." The text can say how the tries are bounded without a new number: the in-call backoff must end well before the 15-minute lease and before one worker thread is held too long, and a Retry-After value above the in-call limit hands the event to the event schedule | Add the bounding rule in words and say that the per-call count is a configuration value with no recorded figure |
| R2-12 | should | 01 s15 (signals table), s8 (sweeper interval), s22 | 01 s3.3, s3.10, F2 | The stuck-queue signal has no alert condition and the sweeper interval is "not recorded", yet both follow from prep numbers. A queue is stuck when the oldest new event is older than the 15-minute goal, or a claimed event is older than its 15-minute lease. The sweeper must run often enough that reclaim lags the lease by seconds, so it can share the 5-second tick of the dispatcher | State the alert conditions as derived from the 15-minute goal and the lease, and the sweeper tick (same 5-second schedule as the dispatcher, added detail). The 429 counter stays "no threshold recorded" |
| R2-13 | should | 01 s8 (Secrets row), s11, s22 (Secret store) | 01 s3.9, H1 | The real secret store is "not recorded", but the prep and the stack fix most of it: the HMAC secret is in the Jenkins credentials store; the service runs under Docker Compose, so the Jama client secret, the Jenkins token and the HMAC secret reach it as environment variables from a file on the VM that is not in git and is readable only by the service user | Say that, as added design detail, and keep only "which vault product, if any" as not recorded |
| R2-14 | should | 01 s5 (Deployment table), s22 (Versions and hosting); 00-context s7 | 01 s3.10, A5 | Jama hosting and Spring Boot and Java versions are listed as not recorded. Public facts settle part of it: the service works with both a vendor-hosted and a self-hosted Jama (OAuth client credentials and the REST paths are the same; only the base address differs); Spring Boot 3 needs Java 17 or later and was the current line in 2024; the Docker image runs the same on the VM | Add the public constraints (no new numbers beyond those public ones) and keep the exact versions as not recorded. Or state that the service was built for whichever Jama the company runs |
| R2-15 | should | 01 s3 (who asked), s14 (version 1), s22 (deadline month) | 01 K1, K3 | The prep says "before the next firmware release candidate in [month], pilot ready in about eight weeks". The month follows from the prep timeline: weeks 1 to 4 onboarding, pilot weeks 5 to 8, so the pilot was ready at the end of July (week 8 of a June start) and the release candidate fell in late July or early August | Add the derived month with the math (June start + 8 weeks) and remove "real deadline month" from the handover list |
| R2-16 | should | 00-context s4 (team paragraph), 01 s22 (People row) | 00-overview s5, s0.3 | "The number of release teams is not recorded" while the text names three teams (firmware, cloud, app) that each ran release candidates. The number of release teams is three by the prep's own wording. The number of interns and engineers on the projects: the prep names one intern (the speaker's role), QA about 5, "the framework engineers" for the 35 cases | State three release teams (derived), one intern role in the prep story, and leave only the size of the engineering group as not recorded |
| R2-17 | should | 01 s18 (Number of workers, Throttle rows), s8, s22 | 01 s3.3, G1, P5 | Why 5 calls a second and why 4 threads are "not recorded", but the numbers give a reason. At 5 calls a second a median sync (45 calls) needs 9 s of call time and a big build (520) needs 104 s, both far inside the 15-minute goal. At 1 call a second a big build would take 520 s, about 8.7 min; at 10 a second it would take 52 s. Four threads fit the "a few builds end together" case (a few = 3 to 4) and each worker mostly waits on Jama | Add the derived reasons with the math and mark them as added design detail. Keep Jama's own limit as in R2-09 |
| R2-18 | should | README.md (bullet 1), 00-context s10, 01 s22 | 01 s8 item 1, 00-overview N2 | The files treat the existence of the polling first version as open in three places (README: "If there was no polling first version, the end reads ..."; 00-context s10: "whether the polling first version really existed in this form"; s22 last bullet row). Round 1 decided the incidents and the story are told as fact (R1-07). The rest of file 01 tells version 1 as fact, so these three places contradict it | Tell the polling version as the story everywhere; drop the conditional wording and keep only the two bullet versions word for word |
| R2-19 | should | 01 s17 (Jama calls per sync, Adoption), s13 | 01 s3.7, I3, M1 | Two numbers have no sample: "all three teams' results in Jama by early August" has no job or build count; the pilot's two-week comparison has no count of cycles compared (the prep gives none). Derive: the pilot period of 2 weeks x about 15 synced builds a day = about 210 cycles compared, or about 105 for firmware only if one team in three | Give the derived count with the math and say which team's jobs it covers (firmware), or add it to the not-recorded table |
| R2-20 | should | 01 s2 (how the 6 hours were made up), s4 | 01 P11, M5 | P11: "Can't QA bulk-set passes in Jama?" The text says passes were faster than failures but never says why bulk setting did not remove the work (each run still had to be found in the right cycle, the 250 results came from a report in Jenkins that QA read by hand, and failures needed the error and the link). M5: the QA tools owner was trained before the end of the internship; s4 says only that the owner took over with a runbook | Add two sentences on why bulk setting does not fit (derived from the 1.2 minutes: find run, set status, paste error, add link) and one line that the owner was trained in the handover |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| V2-01: README.md:31 | "If there was no polling first version, the end reads: ..." | 3.7 (a CONFIRM-style conditional written as a sentence; same as R2-18) |
| V2-02: 00-context.md:153 | "Items that no source records are: ... whether the polling first version really existed in this form, whether a real cross-layer bug was found by the framework ..." | 3.7 (uncertainty note about the story) |
| V2-03: 01-jenkins-jama-sync-service.md:723 | "... if there was no polling first version the end reads 'within minutes instead of the next day'" | 3.7 |
| V2-04: 01-jenkins-jama-sync-service.md lines 131, 132, 134, 135, 239, 286, 304, 310, 364, 491, 510, 549, 551, 559, 582, 584 and 00-context.md lines 58, 63, 147, 172, 173, 175 | "not recorded" and "not known" written in the middle of sentences and table cells | 3.7 and R1-07, which settled one list at the end ("Not recorded in any source" in s22). Move each to that list, or turn it into a plain statement of the design fact |
| V2-05: 01-jenkins-jama-sync-service.md:70 | "Feasibility check of the idea ... The 60% latency claim needs a baseline: against a manual process the change is far more than 99%, so 60% only makes sense against the earlier polling version" | 3.3 item 3 (bullet-wording verdict). The fact (60% is against version 1) is already in s17 and s22; drop the verdict sentence |
| V2-06: 01-jenkins-jama-sync-service.md:628 | "What the figures cover and do not cover: ..." | 3.3 item 3 (the prep's "do not claim" list in a new form). Keep the plain facts in the s17 table; drop the section as a list of what not to claim |
| V2-07: 00-context.md:129 | "Rules for reading the numbers" | 3.3 item 3 (coaching tone: "never stack baselines"). Restate as plain facts under each metric |

Not violations, checked: no names or aliases, no identifiers, no URLs outside glossary.md, no [CONFIRM]-style tags, no "I" or "you". The terms "Parker", "Isengard" and similar Amazon names do not occur (non-Amazon line).

## Earlier questions

| ID | Status | Note |
|---|---|---|
| R1-01 | resolved | 13.4 min worst case, 12.5 measured, window of up to about 210 builds, rounding listed in s22 |
| R1-02 | resolved | Split and time math present and correct. New input problem in R2-02 |
| R1-03 | resolved | Groups live in config next to the plan id; no automated group, group added later both covered |
| R1-04 | partly | Count source and retry path present; interval and limit still "not recorded". Derivable: R2-10 |
| R1-05 | partly | Wording is now consistent, but the prep names the cloud team as builder. R2-04 |
| R1-06 | resolved | Poller flow E has state, per-job call, fixed poller and the 4,320 math. The plan guess depends on R2-01 |
| R1-07 | partly | Incidents are told as story. The scattered not-recorded notes and the polling-existence doubt remain: V2-04, R2-18 |
| R1-08 | resolved | Four example records in s6.2 |
| R1-09 | resolved | Keys, purge, cache invalidation present |
| R1-10 | resolved | Reply table present. Step wording: R2-08 |
| R1-11 | resolved | Flows G to J present with steps |
| R1-12 | resolved | Source of product and version, empty-version case |
| R1-13 | partly | Honest about 5 calls a second. A public throttle article exists; R2-09 and R2-17 |
| R1-14 | partly | Retry table good. Call-level count still open: R2-11 |
| R1-15 | resolved | INPROGRESS never used, empty and mixed cases. The "no tests" path conflicts: R2-03 |
| R1-16 | resolved | 525 rows a day, about 47,000 rows with math. Unit caveat in R2-02 |
| R1-17 | resolved | Derived split given |
| R1-18 | resolved | Derived sample sizes. Pilot sample: R2-19 |
| R1-19 | resolved | Stages, tag, rollback; approver not recorded is fine as a not-recorded item |
| R1-20 | partly | Signal table added. Stuck-queue condition derivable: R2-12 |
| R1-21 | partly | One timing table. Sweeper tick, reconcile hour, readiness interval derivable: R2-07, R2-10, R2-12 |
| R1-22 | partly | Deployment table added. Public constraints: R2-14 |
| R1-23 | partly | Not recorded stated; three release teams derivable: R2-16 |
| R1-24 | resolved | Named negative cases listed |
| R1-25 | resolved | Example comment and cycle description present |
| R1-26 | resolved | Grouping rule and comment order present |
| R1-27 | partly | Rows added for all values. Reasons for 5 a second and 4 threads derivable: R2-17 |
| R1-28 | resolved | Full-model bullet wording and N16 in 00-context s11 and 01 s22 |
| R1-29 | resolved | Terms and four public links added. Throttle article to add: R2-09 |
| R1-30 | resolved | Requirements table present |
| V-01 to V-12 | resolved | Text checked; each fix is in place (V-06 and V-08 have mild successors, V2-06 and V2-07) |

## Reopened "not recorded" items

Each item below is listed as not recorded in s22, 00-context or the handover. Rule 3.4 lets prep numbers or public tool docs settle it.

| Item | Can it be settled | How |
|---|---|---|
| Who built the simulated heater | Yes | The prep names the cloud team (R2-04) |
| Number of release teams | Yes | Three teams in the prep (R2-16) |
| Real deadline month | Yes | June start plus eight weeks (R2-15) |
| Readiness-check interval and limit | Yes | 80 s over about 5 checks; below the 15-min lease (R2-10) |
| Sweeper interval | Yes | Same 5-second tick (R2-12) |
| Reconcile hour | Partly | After the overnight runs, before morning triage; the exact hour stays open (R2-07) |
| Stuck-queue alert condition | Yes | 15-minute goal and lease (R2-12) |
| Secret store (mechanism) | Partly | Environment file under Docker Compose; vault product stays open (R2-13) |
| Jama's rate limit (existence) | Partly | A public throttle article exists; the number stays open unless read (R2-09) |
| Jama hosting, Spring Boot and Java versions | Partly | Public constraints only (R2-14) |
| Why 5 calls a second and 4 threads | Yes | Call-time math (R2-17) |
| Call-level retry count | Partly | Bounding rule in words (R2-11) |
| Backup retention | Partly | Derive from the 90 days or list as open (R2-06) |
| Real hosting, VM size, database size, line coverage, number of tests, sandbox size | No | Would need new numbers |
| Whether the service still runs, chat channel members, numeric alert thresholds for the 429 counter | No | Not derivable |
| Who signed off, who approves a service release, tools checked before building | No | Not derivable; the prep leaves a blank |
| Number of firmware releases on the new pipeline | No | Needs a new number |
| Engineering group size | No | Needs a new number |
| Dollar cost | No | No source |

## Design details added beyond the prep files

From response-round-1.md and my read of the text. "Fits" means it agrees with the prep files and the public tool docs.

| Detail | Where | Fits the prep? |
|---|---|---|
| Replies: 202 saved, 202 duplicate, 401 bad signature, 401 stale event, 400 malformed body, 202 unmapped job | 01 s7.1 | Fits. Prep gives only "rejected" for the stale case. 401 for a stale event is a choice; 403 or 400 would fit too. No conflict |
| Group ids in config next to the plan id; failure when no automated group | 01 s8, s9.3 | Fits (prep s3.4 "test groups" in the create call) |
| Expected run count from the case count of the included groups; retry reuses the saved cycle id | 01 s9.3 step 5 | Fits (prep Q9). Window in R2-05 |
| Poller state and plan guess; the fixed poller keeps the highest stored build number | 01 s9.5 | Fits the prep's "tracked build numbers". Plan guess unclear: R2-01 |
| Flows G, H, I, J | 01 s9.7 to s9.10 | Fits |
| Source of product and version; empty-version handling | 01 s9.1 | Fits. Nightly "no version" fits the Nightly plan wording |
| Keys, constraints, daily purge, cache invalidation | 01 s6.2 | Fits |
| INPROGRESS never used; all-skipped gives NOT_RUN; no report gives "no tests" | 01 s7.4 | Fits Jama's five statuses. "No tests" conflicts with its own flow: R2-03 |
| Image tag with the build number; rollback by the earlier image | 01 s14 | Fits (prep says build, tests, image, deploy) |
| Alert table; conditions without a source marked as not alerting | 01 s15 | Fits. Conditions now derivable: R2-12 |
| Comment ordering (worst first), example comment, cycle description text | 01 s7.3, s7.4 | Fits (prep s3.3 comment "worst result wins") |
| Reasons for lease, window, timeout, poll interval, dead limit, worker count | 01 s18 | Fits; derived from prep numbers. Worker and throttle reasons: R2-17 |
| Derived figures: 13.4 min, 4.7 min, 525 rows, 47,000 rows, 210 builds, 750 results, 4,320 calls | 01 s12, s17 | Fit the prep numbers. The 4.7 min and the 520 calls rest on 500 runs: R2-02. The 750 results (250 x 3 weeks) assume one release-candidate batch every week, fits N1 |
| Section 16 table dates "Pilot (July)", "Version 1 (July to August)", "Early build (before July)" | 01 s16 | Prep gives no incident dates; July for the pilot follows the pilot period. No conflict |

No added detail contradicts a prep file. Contradictions inside DELIV: R2-02 (500 runs against 420 cases) and R2-03 (the "no tests" path). One conflict with the prep story: R2-04 (the simulated heater builder).

## Verdict for the fix round

The structure and the numbers are sound. Round 2 work: the plan-choice rule (R2-01), the 500-versus-420 unit mix (R2-02), the "no tests" path and "flagged" (R2-03), the heater builder from the prep (R2-04); then settle the items that prep numbers and public docs allow (R2-07, R2-09 to R2-17, R2-19); and remove the leftover doubt and inline not-recorded notes (V2-01 to V2-07, R2-18).
