# Rheem: Session Facts

Source: pinned session rheem.md (dated 2026-11-04 to 2026-11-05), portfolio.md (2026-11-08 to 2026-11-09), and the memory note in history/2026-11-05.md.

## Confirmed by you

| Date | Fact | Label |
|---|---|---|
| 2026-11-04 | Company Rheem Manufacturing, Montgomery, AL | [you said] |
| 2026-11-04 | Title Systems Software Engineering Intern, Jun 2024 to Dec 2024 | [you said] |
| 2026-11-04 | The three resume bullets (service Jenkins to Jama; end-to-end test automation framework for mobile apps, cloud integrations, IoT water heaters; expanded regression suites through Jenkins CI/CD) with claims of 85%, 60% latency, 70% accuracy | [you said] |
| 2026-11-04 | You allowed the assistant to invent service names and update the bullets and story | [you said] |
| 2026-11-04 | You asked for simple speech-style English, STAR with lessons, all question types, and agent review rounds | [you said] |
| 2026-11-04 20:28 | You did not have answers to the CONFIRM list and asked for content safe to say in an interview | [you said] |
| 2026-11-04 23:54 | You asked for bullets with metrics and weightage | [you said] |
| 2026-11-05 18:20 | You asked for two-line bullets | [you said] |
| 2026-11-08 | Portfolio rewrite uses the prep numbers and, after your PDF resume, resume wording for Rheem. The exact Rheem text in the PDF is not in the session text. | [you said] request; wording not found |

No technical fact beyond the above was confirmed by you. Treat everything else as [prep].

## Corrections made during prep (wrong, then right)

| Was | Became | Source |
|---|---|---|
| "60% latency" read as vs. manual | Only valid against own polling v1 (about 8.5 to 3.4 min); vs. manual it is next day to about 3 min | prep review round 1 |
| "Test accuracy 70%" | False alarms per 100 runs, 2.5 to 0.75, on the same about 120 cloud tests | prep review round 1 |
| 70% compared old tests with different new tests | Same 120 cases, 20 nights each | prep review round 1 |
| August labels depended on a tool built later | Required cause label started late July | prep review round 1 |
| 1.5 days called "measured" | QA's estimate; only the 3 h was timed | prep review round 1 |
| Latency before and after compared different jobs | Same cloud and app jobs, 2 weeks v1 then 2 weeks v2 | prep review round 1 |
| One intern doing everything | Ownership split (you about 35 tests, QA about 175; cloud team owns simulator; teams moved own jobs) | prep review round 1 |
| Bench use "before" from a tool that did not exist | Booking spreadsheet | prep review round 1 |
| Jenkins signing code would crash (`Mac` not serializable) | `@NonCPS` helper | prep fact check |
| Top-level `post` with `agent none` had no workspace | `post` moved into each lane stage | prep fact check |
| Job queue held a DB lock during HTTP calls | Short claim plus 15-min lease, 4 workers | prep review |
| Heaters "echo" the transaction ID | Join by serial number and value; no public proof of echo | prep fact check |
| Cloud deploy "gated" on your tests | "Cloud team reads the result before they promote" (CONFIRM) | prep review round 2 |
| "Advanced Technology Integration:" prefix | Dropped from bullet; maybe a team name | prep |
| Full detailed model with exact numbers | Safe mode layer added at top of each file; full model saved in full-model/ | 2026-11-04 20:28 |
| Bullet 1 numbers in bullet vs spoken follow-ups | Two-line bullets; cut details become spoken follow-ups | 2026-11-05 |
| Portfolio title "Systems Software Engineer" vs prep "Intern" | Open | portfolio session |

## Ownership facts [prep unless noted]

| Project | You | Others |
|---|---|---|
| 1 Sync service | Design, code, tests, rollout, runbook | Mentor reviewed; Jenkins admin approved library step; Jama admin made service account |
| 2 Framework | Core, step library, device adapters, evidence timeline, verdict rules, about 35 tests, QA workshop | QA about 175 tests; cloud team built simulator (CONFIRM); app team accessibility IDs; lab owned benches |
| 3 Pipelines | Standard pipeline, bench locking, flash and health steps, firmware and cloud job moves | App team moved own jobs; lab set up bench resources; QA lead picked tests |

Bullet wording "Designed and implemented" and "Built" are [you said]; the split above is [prep].

## Numbers

| Number | Status |
|---|---|
| 85%, 60%, 70% in original bullets | [you said] as resume claims |
| 6 h to under 1 h a week; about 3 min; 45 jobs, 3 teams; 2.5 to 0.75 per 100; 1.5 days to 3 h; 175 and 35 tests; 210 to 420 cases; 45 to 12 jobs; 4 to 1.5 days | [prep] model numbers; you did not confirm |
| Safe numbers list (overview section 0.3): 85%, about 3 min, 45 jobs/3 teams, 70%, 75%, 175 tests/5-person team, 210 to 420, 45 to 12, 60% | [prep], flagged "say about, say how measured" |
| Numbers not to say: 6,500 or 30 API calls a day, 3.4 or 8.5 minutes, bench use third to 70%, 1 day to 1 hour job setup, 60% faster than polling | [prep] never-say list |

## Open questions still unanswered

From the prep docs' CONFIRM lists, none answered in later sessions:

| # | Question |
|---|---|
| 1 | Was there a polling v1 before the event version? |
| 2 | Real numbers for every row of the numbers model (results per week, hours, latency, counts) |
| 3 | Did the framework find a real cross-layer bug? |
| 4 | Was there a simulated heater, and who built it? |
| 5 | Did the cloud deploy wait for your tests (hard gate) or just read the result? |
| 6 | How many firmware releases ran on the new pipeline? |
| 7 | What existing tools did you check before building the service? |
| 8 | Is "Advanced Technology Integration" your team's name? |
| 9 | Real stack: Spring Boot and Java versions, database, where it ran, secret store; framework language (Java vs Python) |
| 10 | Test-name key convention, Jama rate limit, real time limits from requirements |
| 11 | Bench setup, flash tool, lab layout, phone count |
| 12 | Did the "library broke every job" story, clock mistake, no-deploy window, lab-reservation conflict happen? |
| 13 | Real deadline and what was cut; line coverage |
| 14 | Final title on portfolio: Intern or Engineer |

## Session log

| Date | Asked | Produced |
|---|---|---|
| 2026-11-04 18:34 | Prep for 3 Rheem bullets, one MD per bullet, STAR, questions, agent review | 00-overview.md and files 01 to 03; review round 1 (22 serious issues), round 2 (16), round 3 READY with 8 CONFIRM items |
| 2026-11-04 20:28 | No CONFIRM answers; make content safe | SAFE MODE layer in each file; full model in full-model/ |
| 2026-11-04 23:54 | Add metrics and weightage to bullets | Numbered bullets, weight tables, number-strength table, no-number fallback |
| 2026-11-05 18:20 | Shorten bullets to two lines | Three bullets of about 193 characters each; spoken follow-up table |
| 2026-11-08 to 11-09 | Portfolio site update from pinned chats; later PDF resume wording | Rheem content on site follows prep numbers then PDF wording; title question left open |
