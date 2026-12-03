# Review round 1 (line mewt)

Reviewer read: all 6 prep files in superpe-mewt, all 7 DELIV files in project-metadata/mewt, coverage-map.md, term-map.md, handover-v1.md. Lint: 0 violations. number_coverage.py: 0 of 353 figures missing. The lint and number check pass; the gaps below are in facts and mechanisms behind the answers, which neither tool sees.

## Counts

| Item | Count |
|---|---|
| Open questions, must | 7 |
| Open questions, should | 25 |
| Open questions, total | 32 |
| Rule violations (lint-missed) | 17 (6 ownership text, 9 "practice" labels, 2 file names) |
| Earlier questions | none (round 1) |

Coverage-map spot check: 36 rows checked against DELIV text. Every row points to a real section. These rows are marked "covered" but a question in the range has no answer in the metadata: 01 Q8, Q12, Q16, Q49; 02 Q30-Q31 (how the app learns the state); 03 Q9, Q36; 04 Q10. See R1-08, R1-09, R1-10, R1-18, R1-24, R1-26, R1-30.

## Open questions

| ID | Sev | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R1-01 | must | 03 sections 6, 7, 9.5 | 03 prep sec 15 (penny-drop story) | The penny-drop duplicate fix has no data model or interface. What are the record's key (merchant plus account hash), fields (expiry time, status, verification ID), and the write condition? What does a repeat request get in each state (no record, expired, check running, check succeeded, check failed)? Why is the account hashed, and what does the app do on a repeat click? How is the failed-check release done? | Add to section 6 a record table, to section 7 the request outcomes, and to 9.5 a state table (state, condition, response) plus component, input and output per step. |
| R1-02 | must | 03 sections 3, 13, 17 | 03 prep sec 7 Task ("common queries under fifteen seconds"); sec 4 | Section 3 sets "common queries under 15 seconds" and section 13 says all success goals passed. Section 17 gives p99 24 s, p95 14 s, p50 6 s. The goal is true only for some percentile. Which percentile does "common queries under 15 seconds" use? | State the percentile (p95 passes at 14 s; p99 at 24 s does not) and fix the "all passed" line in section 13 to match. |
| R1-03 | must | 03 sections 3, 5, 6, 7 | 03 prep sec 2, sec 7 Action, sec 9 | The goal is to replace the vendor for all backend logs, but the subscription filter, schema and queries are built for verification events (verification ID, step, outcome, provider). How do logs from the other services (statements, onboarding, merchant profile, notifications) fit the schema and the twelve queries? Is one stream and one table used for all services, and what do non-verification events fill in these columns? | Add the rule for non-verification services (which fields are empty or generic, which log groups subscribe, one table or several), or state that only verification events were moved and the rest stayed on the vendor until cutover. |
| R1-04 | must | 02 sections 9.1, 10 | 02 prep Q22, Q23, sec 10 | "Claim the event ID with a conditional write" and "the record stays retryable until a final status write" conflict unless the claim has states. What are the claim record's states (in progress, done), what stops a second worker taking an in-progress claim after a crash, and how does a retry reclaim it (expiry or lease)? What happens if the worker crashes after the vendor call but before the status write? | Add a state table for the claim record (state, set by, next state, retry rule) and the crash cases to sections 6 and 10. |
| R1-05 | must | 02 sections 5, 9.1, 10, 19 | 02 prep sec 8 user state, Q28, Q33 | The user state has "credit check failed" but the metadata never says when it is set. Is it set when the credit service returns a negative result, after five failed receives (dead-letter), or never for technical failures? Prep Q33 says vendor-down users stay pending. What does the merchant see after a message is dead-lettered, and who moves that record on after the redrive? | Add the transition rules (event, from, to) for pending, active and failed, and say what a dead-lettered record shows to the merchant. |
| R1-06 | must | 04 section 17 | 04 prep sec 4, sec 13 | The 8 hours to 3 hours fresh-setup figure has no data source. The "three old, five new" data points are described only for provisioning. Which runs give 8 hours and 3 hours (median of which values), and is 8 hours a timed run or a note from a recent joiner? | State the sample size and kind for both fresh-setup figures, or mark the old figure as an estimate from notes. |
| R1-07 | must | 04 sections 1, 2, 17 | 04 prep sec 7 Action ("twelve steps across a README, scripts, copied environment values, and AWS console work"), sec 4 | The 12 to 4 manual-step figure has no list. What are the twelve steps and the four after? The four-step flow (validate, build, test, deploy) cannot be the four manual steps without the install and stage-choice steps in the "after" diagram. | List both sets of steps in a table (number, step, before or after) and say how a step was counted. |
| R1-08 | should | 01 sections 2, 3, 16 | 01 prep Q8 | Why were these four groups chosen? Prep says they were the four largest PDF ticket groups over two sprints. Not stated. | Add the selection basis and the two-sprint window to section 2 or 3. |
| R1-09 | should | 01 sections 9.2, 13 | 01 prep Q12, Q13, Q16 | Q12 (the hardest defect was multi-page tables because simple files never showed it) and Q16 (the five-whys chain: slow download, heavy rendering, unsuitable library) are not written. | Add the hardest-defect fact and the chain to 9.2. |
| R1-10 | should | 01 sections 9.3, 18 | 01 prep Q49, Q50, sec 14 | The disagreement over the library is missing: a senior engineer challenged complex-layout support. Section 9.3 only says reviewers found broken statements. | Add the challenge and its resolution (roll back, more real-shape tests) to section 18 or 9.3. |
| R1-11 | should | 01 sections 5, 9.1, 10, 12 | 01 prep sec 8, sec 12 | No failure path for the bank adapter (timeout, empty result, error), the S3 write, or a Lambda timeout. No memory, timeout or package-size setting although package size drove the WeasyPrint rejection. "Short-lived link" is not defined (presigned object link?). The flag is not located: where is the account-ID hash evaluated and stored? | Add failure rows and the settings as design detail that fits prep (public Lambda and S3 behavior), and name the link type and the flag evaluation point. List any that stay "not recorded". |
| R1-12 | should | 01 sections 6, 9.1 | 01 prep Q26, Q32 | Q26: values stayed identical but layout improved for large and Unicode cases. Section 9.1 never says how identical values were checked. Q32: "the product rule for posted entries" is not stated. | State how value parity was checked (row counts, totals) and the posted-entry rule, or mark the rule "not recorded". |
| R1-13 | should | 01 sections 16, 20 | 01 prep sec 1 header, Q6, Q42 | The first release and rollback are dated "June 2022"; prep gives only late May through June and "a few days after". | Use the range, or mark the month "not recorded". |
| R1-14 | should | 02 sections 9.1, 10 | 02 prep Q26 | The "record version check" is undefined: which version, who increments it, and what the worker does with a stale result (drop, log, alarm)? | Add the version field, the compare rule and the stale-result outcome. |
| R1-15 | should | 02 sections 2, 17 | 02 prep sec 4, sec 12, Q67 | Average, p95 and p99 all fall by exactly 50% while the credit call is described as about 100 ms. How does a roughly 100 ms call explain a 450 ms cut at p99 and 240 ms at p95? Section 17 also says the average covers "successful registrations", but prep says only the p99 covered successful responses. | Say the credit call had a long tail (derived from 900 to 450 and 480 to 240), and give the scope of each percentile as prep states it. |
| R1-16 | should | 02 sections 5, 9.1 | 02 prep sec 3 (analytics consumer, notification service), sec 8 | The analytics consumer is in prep but missing from the component table. Who triggers the notification (worker or a status-change event), and what does analytics record? Step 8 lacks data in and out. | Add the analytics consumer row and its job, and the notification trigger and payload. |
| R1-17 | should | 02 sections 9.2, 10 | 02 prep sec 7 Action, Q24, Q68 | The repair job has no trigger or run frequency, no batch size, and no rule for racing with a slow API publish. How often does it run, what does it do on failure, what stops it republishing a record the API is still publishing? | Add the schedule, the race rule (the two-minute delay), and an alarm or "none". |
| R1-18 | should | 02 sections 7, 9.1 | 02 prep Q31, Q32 | How does the app learn the state: poll, push, or the notification only? Which steps are allowed while pending, and which features need active? | Add the delivery method and the lists, or mark "not recorded". |
| R1-19 | should | 02 section 20 | 02 prep sec 9 | The timeline row "event contract example dated 20 July 2022" treats a sample timestamp as a milestone. | Replace with month-level milestones from prep (proof of concept, staged launch, July to August). |
| R1-20 | should | 03 sections 9.5, 17 | 03 prep sec 15, sec 4 | The 8,000 rupees a month saving has no math. 900 to under 60 a week is about 840 fewer duplicates a week; what cost per penny drop gives 8,000? | Derive the implied cost per duplicate from prep numbers, show the math, and say the per-request price is not recorded. |
| R1-21 | should | 03 section 12 | 03 prep sec 10 | The CloudWatch line is 32,000 in both tables, yet the text says shorter retention saved under 1,000. The August baseline is "volume-normalized" with no method. | Reconcile the two statements (rounding, or the saving sits elsewhere) and state the normalization, or mark it "not recorded". |
| R1-22 | should | 03 sections 5, 8, 12 | 03 prep sec 4 (2 to 5 minute delivery), sec 14 | The Firehose buffer settings are not given, yet "larger buffer", the 2 to 5 minute delay and file size depend on them. At 600 GB a month (about 20 GB a day, about 14 MB a minute) a public-doc dynamic-partitioning buffer of 64 MB fills in about 4 to 5 minutes. | Add the buffer size and interval as design detail with the math, so the 2 to 5 minutes is explained. |
| R1-23 | should | 03 sections 14, 16, 20 | 03 prep sec 13, sec 7 | No calendar dates for day 1, 11, 15, 19. They must fit the 1 October vendor end, the sample path dated 15 September, and the SAM proposal in late September. Section 16 has a row dated "2022 (design constraint)" and the section 20 rows are out of order. | Give a consistent date range for days 1 to 19 and fix the order and the undated row. |
| R1-24 | should | 03 sections 2, 14 | 03 prep Q9 | How the learning happened is missing: AWS docs, a prototype, focused tests, senior review. | Add one line under section 14. |
| R1-25 | should | 03 section 17, glossary | 03 prep sec 11 | Section 17 defines p99 as "slowest 1%" while the glossary says the time 99% meet or beat. | Use the glossary wording in section 17. |
| R1-26 | should | 03 sections 9.2, 10 | 03 prep Q36 | The replay has no mechanism. How do records in the error prefix re-enter the stream, in what batch size, and how are duplicates avoided? | Add the steps (read from error prefix, fix, re-send, dedupe by event ID). |
| R1-27 | should | 04 section 17 | 04 prep sec 4, sec 13, Q61, Q79 | Medians and maxima (75 and 105; 30 and 38) are given but the other data points are not. A median of 3 values that includes one note-based value is weak. | List the values that follow from prep (median and maximum) and mark the others "not recorded". |
| R1-28 | should | 04 sections 9.2, 10, 15 | 04 prep Q48, Q49, Q57 | Details of the production alarm check (which alarms, how long to wait, what fails the release), drift checks (how often, who acts) and the dev stack idle-tag cleanup schedule are missing. | Add the settings from prep or mark them "not recorded". |
| R1-29 | should | 04 sections 9.3, 14 | 04 prep sec 17 (gradual deployments link), sec 15 | Prep cites the gradual-deployment doc but never says whether traffic shifting was used. Cutover is a mapping switch; is there any gradual shift? | State that none was used, or describe it. |
| R1-30 | should | 04 sections 9.4, 16 | 04 prep Q10, Q72, Q73 | Q10 (why one limited pilot was approved: a working demo) is missing. The pilot IAM gap has no date, no permission and no way it was found. | Add the demo and approval fact. Add what the permission was and how it was found, or mark "not recorded". |
| R1-31 | should | 01 9.2, 9.3; 02 9.2 to 9.4; 03 9.2 to 9.5; 04 9.1, 9.3, 9.4 | RULES section 5 item 9 | Template section 9 needs a text sequence diagram per flow and, per step, component, input, output and rule. Only 01 9.1, 02 9.1, 03 9.1 and 04 9.2 have diagrams. Many other steps lack input or output. | Add diagrams and the missing in and out data, starting with 03 9.5. |
| R1-32 | should | glossary | prep terms across files | Terms that need a definition are missing: MSME, seed round, fan-out, at-least-once delivery, raw message delivery, conditional write, sparse index, cold start, dual delivery, partition projection, presigned link, buffer interval. | Add them to the glossary. |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| 01-bank-statements-microservice.md:41 | "...worked with the engineer who took the four defect groups." | 3.3 ownership: say the roles that were involved, not who took the work |
| 03-account-verification-log-pipeline.md:163 | "A newer intern owned the ticket; the engineer paired with them in late August." | 3.3 who did what |
| 04-backend-monorepo-aws-sam.md:143 | "the engineer migrated two more services (three in total). Two service owners migrated their own..." | 3.3 who did what; state that five services moved |
| 04-backend-monorepo-aws-sam.md:191 | "...and the engineer knew it from the penny-drop and logging work" | 3.3 personal credit; the pilot reason is the stateful tables staying outside |
| 04-backend-monorepo-aws-sam.md:247 | "Two more services migrated by the engineer; two owners migrate theirs" | 3.3 who did what |
| 04-backend-monorepo-aws-sam.md:248 | "...Five of seven services on SAM; engineer leaves" | 3.3 personal timeline |
| 00-context.md:10 | "These roles are realistic practice details." | 3.7 made-up style label |
| 00-context.md:15 | "...the rest are coherent practice choices." | 3.7 same |
| 01-bank-statements-microservice.md:15 | "(a practice volume)" | 3.7 same |
| 01-bank-statements-microservice.md:170 | "(practice volume)" | 3.7 same |
| 01-bank-statements-microservice.md:222 | "Practice estimate" | 3.7 same |
| 01-bank-statements-microservice.md:224 | "the raw weekly counts are practice values" | 3.7 same |
| 02-onboarding-pub-sub.md:198 | "(practice volume)" | 3.7 same |
| 03-account-verification-log-pipeline.md:169 | "at practice volume" | 3.7 same |
| 04-backend-monorepo-aws-sam.md:73 | "The pattern is a practice design and does not copy private company code." | 3.7 same |
| 04-backend-monorepo-aws-sam.md:62 | "a root Makefile" | 4.2 file name; say "a root build script" |
| 04-backend-monorepo-aws-sam.md:93 | "Root Makefile" | 4.2 file name |

Notes on the labels: the README note on figures already says the figures are realistic example values. Keep that one note and remove the inline copies. The wording "an earlier written account" (00-context:35, 01:238, 01:271 to 272, 03:323 to 326, README:34) names no internal item, so it is acceptable.

## Design details added beyond the prep files

No detail contradicts a prep file. Added or sourced outside the prep files:

| Detail | File | Source |
|---|---|---|
| Founded 2021, state-run, private and neo banks, QR payments, tier-2 and tier-3 cities, January 2022 launch, SuperPe described as a credit-card marketplace | 00-context | Research and the owner's pasted company text |
| Native CloudWatch decompression in Firehose announced December 2023 | 03 section 5 | Research (a search snippet only; keep the claim soft) |
| CAC fall of 33.3% | 02 section 17 | Derived from prep numbers, math shown |
| "SAM is not a separate deployment engine" and the glossary entries | 04 section 14, glossary | Prep and public docs |

handover-v1.md says "None of substance" and does not list the December 2023 note or the company facts. Add them to the next hand-over.
