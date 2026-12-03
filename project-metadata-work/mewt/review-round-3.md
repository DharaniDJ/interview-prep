# Review round 3 (line mewt)

Reviewer read: all 6 prep files in superpe-mewt (00 to 05), all 7 DELIV files in project-metadata/mewt, coverage-map.md, review-round-1/2.md and response-round-1/2.md. Lint: 0 violations. number_coverage.py: 0 of 353 figures missing. Both pass. A grep of the DELIV text finds no "not recorded" and no "design detail" labels. The corrected timeline of 00-read-me-first.md is followed (statements late May to June, onboarding July to August, penny drop late August, logging September in 19 days, SAM late September to November; the derived dates 12, 22, 26 and 30 September and 1 October agree across 00-context, 03 sections 9.3 and 20).

Coverage-map spot check: 36 rows read against the DELIV text. All point to real sections. No row is false. Walk of all prep files section by section and question by question: every section and every question has an answer in the metadata. The gaps below are internal contradictions in the added design detail, added numbers with no prep or derived basis, and wording the lint cannot see.

## Counts

| Item | Count |
|---|---|
| Open questions, must | 5 |
| Open questions, should | 11 |
| Open questions, total | 16 |
| Rule violations (lint-missed) | 10 rows |
| Earlier questions (R2-01 to R2-34, 34 in all) | 26 resolved, 8 partly, 0 not |

## Open questions

| ID | Sev | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R3-01 | must | 03 sections 3 and 6 | 03 prep sec 9 (schema), sec 7 | Section 3 ("Events per service") gives the provider column a value for the statement service (the bank layer label) and the onboarding service (the credit vendor label). Section 6 says the verification ID and provider columns are empty for every service that is not account verification. Both cannot hold. Which is it? | Pick one rule. For example: provider is filled whenever a service calls an outside party (bank layer, credit vendor), and only the verification ID is empty outside verification. Then fix section 6 and the "Non-verification services" row to match. |
| R3-02 | must | 03 section 3 (twelve investigations) and section 7 | 03 prep sec 11 (saved query inputs), sec 7 (2 GB scan limit, required time filters) | The prep says every saved query needs an environment, a service, a start and an end time. The added list says queries 2 and 4 to 9 and 12 "run across services" and query 11 searches by correlation ID across services. A query without a service filter reads every service partition for the period. With about 20 GB a day (derived in section 8), does a cross-service day query stay under the 2 GB per-query scan limit, and under the 15 second goal? Which saved queries take one service, a list of services, or all? | State per query (1 to 12) its service input (one service, a list, or all). For all-service queries, show that the scan fits: either they read a short window (give the hours and the compressed size from the prep numbers), or they are the ones that exceed the common-query goal. Make the "Each needs a service" sentence agree. |
| R3-03 | must | 03 sections 8, 9.2, 12; 01 section 5; 02 section 10; glossary Public references | RULES 3.4 (new numbers) | Several numbers are neither in the prep files nor derived from them: 0.02 US dollars per GB for dynamic partitioning, 80 rupees to the dollar (section 12), the 64 MB minimum buffer and 60 to 900 second range (section 8), 500 records per batch call (9.2), the 29 second API limit and 250 MB package limit (01), and the "six times the function timeout" guidance (02). The public references table has no row for any of them (Firehose pricing, Firehose buffering, PutRecordBatch limits, API Gateway quotas, Lambda quotas, SQS visibility guidance). The price and the exchange rate are not tool behavior. Where does each number come from? | Remove the price and exchange rate and derive the check from prep numbers instead: the prep gives about 1,000 rupees for dynamic partitioning on 600 GB, so about 1.67 rupees per GB, or about 0.02 US dollars per GB only if the rate is stated; or say the 1,000 is the prep figure and delete the price check. For the public limits (buffer range, batch limit, API and package limits, SQS guidance) add one Public references row each, with its link. |
| R3-04 | must | 03 section 17 (sample) and section 2 | 03 prep sec 4 ("The 52-second baseline covered older investigations. The vendor indexed only fifteen days..."), sec 11, Q52, Q76, Q77 | The added sample says each of the eight trained users ran each of the twelve investigations once on each system (96 runs per system). The prep says the 52 second old median covered older investigations (those older than the vendor's 15 day index ran in CloudWatch Logs Insights). Two bases for one number. Also the eight users are trained in days 15 to 19, so when did the "before" runs happen, and on which system (the vendor tool or Logs Insights)? | Give one basis. For example: the before figures are the same twelve investigations on the vendor tool for the first 15 days and Logs Insights for older ones, timed in the same window as the after runs; show how the 96 runs split between the two before sources, and state which source drives p50, p95 and p99. Keep the rank math (92 and 96) only if the split leaves 96 runs per system. |
| R3-05 | must | 02 sections 7 and 9.1 step 1; 04 section 7 (API caller identity) | 02 prep sec 7 ("authentication, request validation, consent, saving the merchant profile"), Q36 | Section 7 of file 04 says the app signs the merchant in, gets short-lived credentials, and the service reads the caller's business and account membership from the merchant profile store. File 02 step 1 says the registration API "authenticates the caller" and file 02 section 7 points to that path. A merchant who is registering has no profile yet. How does a new merchant get credentials for the registration call, and what membership check applies when there is no business record? | Add one sentence in 04 section 7 (cross-referenced in 02): registration uses a sign-up identity from the identity service, the membership check does not apply to registration, and the profile record created in step 2 is what later calls check. |
| R3-06 | should | 03 sections 3, 9.3, 14 | 03 prep sec 2 ("replace the third-party tool for all backend logs"), sec 7, sec 13 (days 11 to 19) | The "all backend logs" goal covers seven services (04 section 5). Dual delivery is described only for low-risk services (day 11) and account verification (day 15). The low-risk definition (no money movement, no bank-partner calls) excludes the older payments and bank-integration services and arguably the onboarding service. When did each of the seven services start dual delivery, and did each get five days before cutover? The statement, merchant-profile and notification services are the only examples given. | Add a small table: service | start day | days on both systems. Use only day 11 and day 15 as start days (the two prep dates) and show every service gets at least five days by day 19. |
| R3-07 | should | 02 section 6 (idempotency record TTL) | 02 prep sec 10 (4 day queue retention, 14 day dead-letter retention) | The 15 day TTL is a new number. The text says it is "longer than the 14-day dead-letter retention". The basis for the margin of one day is not shown. A dead-lettered message keeps its original enqueue time, so it is at most 14 days old; the record is created at the first receive, at most 4 days after enqueue. | Show the derivation: the record must live at least as long as the longest a message can live (14 days), so the TTL is the 14 day dead-letter retention plus one day of margin. State that the margin is a design choice. |
| R3-08 | should | 02 section 6 (claim states) | 02 prep sec 10, Q21 to Q23, Q28 | A second copy of a message that finds a live claim returns an error, so it is received again after 90 seconds. Each receive counts toward the five receives that send a message to the dead-letter queue. Can a healthy message reach the dead-letter queue because duplicate copies and a slow first worker add receives? | Say whether the receive count belongs to the message (shared by copies) and show the worst case: one duplicate adds at most one receive, so a healthy message still needs four more failures; or state that a done claim ends the message before the fifth receive. One line plus the count is enough. |
| R3-09 | should | 04 section 17 (baselines) | 04 prep sec 13 (three old data points: two timed rebuilds and one joiner's notes; median 75, maximum 105), sec 4 | The joiner's notes are used for two things: one of the three provisioning values (median 75) and the 8 hour fresh-setup baseline. The text also says "the timed rebuilds give provisioning only". If the notes give the fresh-setup time, which provisioning value comes from them? The three old values are not shown. | State the three old provisioning values as far as the prep numbers fix them: the median is 75 and the maximum is 105, so the third value is 75 or less. Say which source gave the 105 and which the 75, or say the joiner's notes also listed the provisioning time. |
| R3-10 | should | 04 section 17 (twelve manual steps) | 04 prep sec 7 Action, sec 8, sec 13 | The counting rule says cloning and installing the tool set are not counted "before or after", but before step 4 (install the service's dependencies in its own way) is counted. The "after" four are commands (validate, build, test, deploy), while the after diagram in section 2 still has "make one test call", a person's action, which the table maps to deploy. Is the 12 to 4 a like-for-like count? | Either count the after list as four commands and the test call as part of deploy (say so in the counting rule), or add the test call and the tool install to both sides. State the rule once and apply it to both lists. |
| R3-11 | should | 01 section 5 (statement Lambda row) and section 18 | 01 prep sec 10, Q19 | The added reason for rejecting WeasyPrint is the 250 MB unzipped package limit. In 2022 a Lambda could also run a container image up to 10 GB, so the package limit alone does not rule out native libraries. The prep reason is heavy native libraries, a larger build and slower 1,000-row tests. | Reword the added reason: native libraries need a layer or container image, which makes a larger build and extra packaging; drop the 250 MB limit as the reason, or add that a container image would avoid it at the cost of a heavier build and cold start. |
| R3-12 | should | 00-context (The company) and glossary | 00-read-me-first (Public company facts) | 00-context adds facts that are not in the prep files: founded in 2021, state-run, private and neo banks, payments by QR code, tier-2 and tier-3 cities, within four months of launch, a January 2022 launch, and SuperPe described as India's first credit-card-focused marketplace. Only the seed, lead investor, 200,000 businesses and 600-plus cities are in the prep. The text also says "The rename was not confirmed from a public page" (a status note). Which public page backs each added fact? | Add the public link for each added fact to the Public references table, or remove the facts that have no link. Delete the "not confirmed" sentence and the matching row in the last section; say only that Mewt is now called SuperPe. |
| R3-13 | should | 03 section 9.3 and 14 | 03 prep sec 13 (days 11 to 14, load test at two times peak) | The load test passes when lag stays under 15 minutes and the error prefix stays empty. The peak rate is not given anywhere. The text says "twice the peak rate seen" with no number, but section 8 derives the average (about 14 MB a minute). | Give the derived test rate as a multiple of a stated base, for example: twice the highest hourly volume seen in the prototype days, with the average 14 MB a minute as the floor, so at least 28 MB a minute. State it as derived, with the math. |
| R3-14 | should | 03 section 3 (success goals) and section 13 | 03 prep sec 7 Task ("common queries under fifteen seconds") | The added reading "under 15 seconds, read here as p95" decides that a goal with p99 24 s still passed. The prep does not name a percentile. The reading is a design choice that changes a pass or fail, and it is not listed in the last section. | Add it to section 22 as a reading (the prep names no percentile; p50 6 s and p95 14 s are under 15 s, p99 24 s is not), and drop the "(read here as p95...)" aside from the goals row. |
| R3-15 | should | 04 section 20 and section 9.4 | 00-read-me-first (Working timeline: logging September, SAM late September to November) | The timeline puts the SAM pilot in late September. The log pipeline cutover is about 30 September (day 19), and day 15 to 19 (26 to 30 September) are the busiest days of that project. Does the pilot start before the cutover, or after? | Say when the proposal happened (late September, as in 03 section 20) and when the pilot began (for example after the 30 September cutover, so October). If the two overlapped, say so. |
| R3-16 | should | glossary | prep terms | New terms are used but not defined: Amazon Cognito identity pools (04 section 7), transform Lambda, error prefix, base path (only the full term is defined), freshness alarm. | Add the missing terms. |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| 02-onboarding-pub-sub.md:26 | "acquisition channels (owned by others)" | 3.3 ownership wording. Say "outside this project". |
| 01-bank-statements-microservice.md:38 | "Backend engineers | Own the rendering path" | 3.3 ownership wording. Say "Maintain the rendering path" or "work on". |
| 01-bank-statements-microservice.md:208 | "the engineer who changed the renderer and a senior reviewer" | 3.3 authorship. Say "the author of the change and a senior reviewer". |
| 03-account-verification-log-pipeline.md:116 | "(public behavior for this source)" | 3.7 source note inside a table cell. Delete; the reference table carries the link. |
| 04-backend-monorepo-aws-sam.md:152 | "No gradual traffic shifting ... is recorded; the cutover was ..." | 3.7 status wording. Write "The cutover used a single mapping switch per service, not gradual traffic shifting." |
| 01-bank-statements-microservice.md:251, 265 | "The earlier written account gave 100 ms to 60 ms ..." and "Library comparison note: the written account names both XHTML2PDF and PyPDF2" | 3.7 source notes in the body. Both facts are already in section 22; delete from sections 17 and 18. |
| 03-account-verification-log-pipeline.md:11 and :22 | `It is called "a third-party log tool" here.` and "(read here as p95: ...)" | 3.7 notes about the document itself. State the fact without the aside (see R3-14). |
| 03-account-verification-log-pipeline.md:184, :234; 02-onboarding-pub-sub.md:370; 04-backend-monorepo-aws-sam.md:313; README.md:19 | "(optional story, late August 2022)"; "The older 'thousands of dollars' claim is not used"; "Earlier resume wording claimed a 200% conversion rise ..."; "Earlier wording said 'over 50%'"; "Earlier bullet versions in the source material ... not used" | 3.3 bullet-wording verdicts. Section 22 may list another figure neutrally ("another figure in circulation: 200%"). Remove the words "resume", "claim is not used" and the heading label; keep only the figure and its source type. |
| README.md:3, :32 | "See 'Note on figures' for how the figures are sourced" and "The narrative says which numbers it keeps from a written account" | 3.7 source note. Reduce to one neutral line: figures beyond the listed values are example values. |
| 00-context.md:5, :36 | "The rename was not confirmed from a public page" and "Not confirmed from a public page" | 3.7 status note (see R3-12). |


## Earlier questions (R2 table in review round 2)

| ID | Status | Note |
|---|---|---|
| R2-01 | resolved | Claim expiry 15 s, live and done cases, timing table read and the arithmetic is right (claim expired for 75 s at 90 s). See R3-08 for the receive count. |
| R2-02 | resolved | Version moves only on business-state changes; step 3 of 9.1 says so. |
| R2-03 | resolved | Expiry rule, conditional delete on failure and the "check outlives expiry" row present. |
| R2-04 | partly | One filter per log group and per-service events present, but provider and verification ID rules contradict (R3-01); service input of the queries (R3-02). |
| R2-05 | resolved | 840 x 4.33 = 3,640; 8,000 / 3,640 = 2.2. Arithmetic correct. |
| R2-06 | partly | Sample given with correct rank math (ceil(0.95 x 96) = 92; ceil(0.99 x 96) = 96), but conflicts with the prep baseline (R3-04). |
| R2-07 | partly | Mapping given; joiner's notes used twice (R3-09). Median and maximum of three values read correctly. |
| R2-08 | partly | Twelve steps listed; counting rule not applied to both sides (R3-10). |
| R2-09 | partly | Timeout bounds and stage store added; the 250 MB reason is weak (R3-11). |
| R2-10 | resolved | Posted entries only; pending in the next statement. |
| R2-11 | resolved | 3,000 x 5 = 15,000; 18 / 15,000 x 10,000 = 12; 5 / 15,000 x 10,000 = 3.3. Correct. |
| R2-12 | partly | Identity path added; registration case missing (R3-05). |
| R2-13 | resolved | Profile read on screen open and on push; lists given. |
| R2-14 | resolved | Negative result defined; failed state final; new application allowed. |
| R2-15 | resolved | 6 x 15 = 90; timeline 5 x 90 = 450 s; alarm at 300 s; gap 150 s. Correct. |
| R2-16 | resolved | Every minute, one page; hidden window 2 + 1 minutes. |
| R2-17 | resolved | Rollback value read on each registration; pending records finish. |
| R2-18 | resolved | 24 hour drop and resend from CloudWatch; replay steps; 500 per call; buffer 300 s or less. |
| R2-19 | partly | Derivation present, but it needs a public price and rate not in prep (R3-03). Factor 1 is stated. |
| R2-20 | partly | Low-risk definition, load test, filter limit, history added; service order incomplete (R3-06) and test rate (R3-13). |
| R2-21 | resolved | Role table present and consistent with section 3 and section 8. |
| R2-22 | resolved | Twelve queries listed, four from the prep plus eight added. See R3-02 for inputs. |
| R2-23 | resolved | Section 16 is in date order; the last row is labelled a risk. |
| R2-24 | resolved | Smoke test defined; order of deploys given. |
| R2-25 | resolved | Trust rule, shared package and permission boundary present. |
| R2-26 | resolved | Only the transform Lambda and its log group moved into the SAM stack. |
| R2-27 | resolved | Alarms, drift and idle tag present. |
| R2-28 | resolved | Missing permission on the function's table policy; "during the pilot". |
| R2-29 | resolved | Spot-checked sections 9 of files 01 to 04: each step has component, action, input or output and rule. |
| R2-30 | resolved | The December 2023 date is gone; section 5 says decompression "came later". |
| R2-31 | resolved | Keyed hash (HMAC) with a secret from the managed secret store. |
| R2-32 | resolved | Terms added. See R3-16 for the remaining ones. |
| R2-33 | resolved | Approval gates listed in 02, 03 and 04 section 14. |
| R2-34 | resolved | Six files, one per format. |

## Design details added beyond the prep files (non-Amazon line)

Checked against the prep files. Contradictions and numbers with no basis are flagged.

| Detail | File | Fits prep and arithmetic? |
|---|---|---|
| Claim expiry 15 s; claim states; timing table | 02 | Fits (15 s worker, 90 s visibility). Arithmetic correct. See R3-08 |
| Idempotency record TTL 15 days | 02 | New number, margin unexplained (R3-07) |
| Record version moves on business-state changes only | 02 | Fits |
| Negative-result definition; failed state is final; new application allowed | 02 | Fits prep Q33 (vendor down stays pending) |
| App reads profile on screen open and on push | 02 | Fits |
| Repair job every minute, one page, hidden window about 3 minutes | 02 | Fits; the 1 minute is a public scheduler minimum (add a reference, R3-03) |
| Outage timeline 0, 90, 180, 270, 360 s; alarm 300 s; dead-letter 450 s | 02 | Fits prep numbers; arithmetic correct |
| Rollback by the rollout configuration value | 02 | Fits Q48 |
| Registration identity and membership check | 04 section 7, 02 | Registration case not covered (R3-05) |
| Timeout above old p99 and under 29 s; 250 MB package limit | 01 | Public numbers without a reference; reason is weak (R3-03, R3-11) |
| Tickets per 10,000 downloads (12 and 3.3) | 01 | Derived, correct |
| Posted entries only; empty statement renders an empty PDF | 01 | Fits prep (empty-statement unit test, posted transactions) |
| Visual review of six files | 01 | Derived (one per bank format) |
| One filter per log group; per-service events; twelve queries | 03 | Contradiction between sections 3 and 6 (R3-01); service input (R3-02) |
| Buffer interval 300 s or less; 20 GB a day; 14 MB a minute; 64 MB minimum; 4.5 minutes | 03 | Arithmetic correct (600 / 30 = 20; 20,480 / 1,440 = 14.2; 64 / 14.2 = 4.5). The 64 MB and range need references (R3-03) |
| Replay steps, up to 500 per call, dedupe by event ID | 03 | Fits prep Q36; limit needs a reference |
| Firehose drops data after 24 hours; resend from 14 day CloudWatch retention | 03 | Fits prep Q33 ("stops retrying") and the 14 day retention |
| Dynamic partitioning price check 0.02 US dollars per GB, 80 rupees per dollar | 03 | Not derived from prep numbers (R3-03) |
| Derived dates for the 19 days (day 1 about 12 September) | 03 | Fits; arithmetic correct (30 - 18 = 12; 12 + 10 = 22; 12 + 14 = 26) |
| Sample of 96 runs per system | 03 | Rank math correct; conflicts with prep baseline text (R3-04) |
| Penny-drop expiry rule, conditional delete, HMAC key, state table | 03 | Fits prep; 840 x 4.33 = 3,640 and 8,000 / 3,640 = 2.2 are correct |
| Role table for logs | 03 | Fits |
| Low-risk definition and service order | 03 | Incomplete (R3-06) |
| Load test measure and pass rule | 03 | Rate not stated (R3-13) |
| Twelve manual steps and their replacement | 04 | Counting rule not applied to both sides (R3-10) |
| Baseline mapping (8 hours = joiner's notes; 75 and 105 from three values) | 04 | Median and maximum read correctly; third value and double use (R3-09) |
| Stack list: only the transform Lambda in the SAM stack | 04 | Fits prep section 3 |
| Alarm list, drift handling, last-deployed tag | 04 | Fits |
| CI trust rule, shared package versioning, permission boundary | 04 | Fits public OIDC and SAM docs |
| Company facts: founded 2021, bank types, QR payments, tier-2 and tier-3, January 2022, marketplace | 00-context | Not in the prep files; no link (R3-12) |

No added detail contradicts a prep fact. Three conflict with each other or with prep text: provider column rule (R3-01), baseline basis of the query sample (R3-04), and registration identity (R3-05).
