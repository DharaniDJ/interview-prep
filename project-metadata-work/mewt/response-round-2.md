# Response, fix round 2 (line mewt)

Files are in project-metadata/mewt. Lint: 0 violations. number_coverage: 0 of 353 figures missing. Status words: resolved, not recorded in any source, disagree.

First fixes: every inline "not recorded" and "design detail" label is gone from the DELIV text (grep finds none). Missing facts are now settled as plain fact under rule 3.4 and listed below. The two contradicting design details (claim expiry, record version) were redesigned.

## Open questions

| ID | What changed | Where | Status |
|---|---|---|---|
| R2-01 | Claim expiry is now 15 seconds after the claim (worker timeout), not the 90-second visibility timeout. Claim table has live and expired rows. Done claim: skip and return success (message deleted). Live claim: return an error so the message stays and returns after 90 s. Timing table for the crash case added | 02 sections 6, 9.1 step 6, 10 | resolved |
| R2-02 | Record version moves only on business-state changes; publish bookkeeping writes (published-at, flag) leave it alone. Added to step 3 of 9.1 | 02 sections 6, 9.1 | resolved |
| R2-03 | Penny-drop expiry rule: longer than the longest provider call, shorter than the 24-hour TTL. A failed check deletes its record with a conditional delete. New state row: check outlives expiry | 03 sections 9.5 | resolved |
| R2-04 | One subscription filter per backend log group with the same structured-event pattern. Per-service event examples (steps, outcomes, reason codes, provider, empty columns). All twelve saved queries listed | 03 sections 3, 7 | resolved |
| R2-05 | Math now uses 52 / 12 = 4.33 weeks: 840 x 4.33 = 3,640; 8,000 / 3,640 = about 2.2 | 03 section 9.5 | resolved |
| R2-06 | Sample stated: 8 users x 12 queries = 96 timed runs per system; p95 is rank 92, nearest-rank p99 is rank 96, the slowest run, so p99 equals the worst case. Nearest-rank term added to glossary | 03 section 17, glossary | resolved |
| R2-07 | 8 hours is the joiner's clean-clone setup notes; the two timed rebuilds give provisioning only. Median of three old values is the middle one (75), the largest is 105. Scope: same five services before and after | 04 section 17 | resolved |
| R2-08 | The twelve manual steps are listed, with the command that replaced each (validate 5-7; build 1, 4, 9; test 10; deploy 2, 3, 8, 11, 12). Counting rule stated; clone and one-time tool install are not counted before or after | 04 section 17 | resolved |
| R2-09 | Lambda timeout is above the old p99 (8 s) and under the 29-second API Gateway integration limit. Package limit (250 MB unzipped) and native libraries are the reason WeasyPrint was rejected. Rollout stage kept in a configuration value read at start | 01 sections 5 | resolved |
| R2-10 | Statement lists posted entries only; pending entries at period end appear in the next statement | 01 section 6 | resolved |
| R2-11 | Derived tickets per 10,000 downloads: 3,000 x 5 = 15,000 a week; 18 gives about 12; 5 gives about 3.3. Volume caveat stated | 01 section 17 | resolved |
| R2-12 | New row in 04 section 7: the app signs in, an identity service exchanges the sign-in for short-lived AWS credentials, the app signs requests, the IAM authorizer checks them, the service reads business membership from the merchant-profile store. Cross-references added in 01 and 02 | 04 section 7; 01 section 7; 02 section 7 | resolved |
| R2-13 | App reads the profile when the pending screen opens and when a push arrives, no timer polling. Allowed steps while pending are the synchronous group; locked features are those needing the active state | 02 section 7, 9.1 step 9 | resolved |
| R2-14 | Negative result defined (decline or incomplete-data answer). Failed state is final for that application; merchant may submit a new application (new application and event IDs); credit features stay locked; non-credit features stay open | 02 section 5 | resolved |
| R2-15 | Public SQS guidance (six times the function timeout) added. Outage timeline: receives at 0, 90, 180, 270, 360 s; oldest-message alarm at 300 s; dead-letter move at 450 s (5 x 90); dead-letter alarm about 2.5 minutes later | 02 section 10 | resolved |
| R2-16 | Repair job runs every minute, one page of results per run. Maximum hidden window is 2 + 1 = about 3 minutes plus run time. No alarm of its own; stated as a known limit | 02 sections 8, 9.2, 15, 19 | resolved |
| R2-17 | Rollback switch is the rollout configuration value read on each registration; published events and pending records still complete | 02 sections 8, 9.4 | resolved |
| R2-18 | After 24 hours of failed S3 delivery Firehose drops the data (public doc for this source); the window is sent again from CloudWatch Logs (14-day retention). Replay steps: script decodes error-prefix objects, runs the corrected transform, puts records into the stream in batches of at most 500; duplicates removed by event ID. Buffer interval 300 s or less, range 60 to 900 s | 03 sections 8, 9.1, 9.2, 10 | resolved |
| R2-19 | Dynamic partitioning check: about 0.02 US dollars per GB x 600 GB = 12 dollars, about 960 rupees at about 80 per dollar. Normalization factor is 1 because volume was 600 GB in both months | 03 section 12 | resolved |
| R2-20 | Low-risk services defined (no money movement, no bank-partner calls). Load test: replayed traffic at twice the highest rate, pass when lag stays under 15 minutes and the error prefix stays empty. Filter limit: two per log group, one for the vendor and one for the new stream. History: bucket starts empty, no backfill | 03 sections 7, 9.3, 13 | resolved |
| R2-21 | Role table added: logs delivery role, Firehose role, transform role, analyst role, on-call role, key policy; who reads the error prefix | 03 section 11 | resolved |
| R2-22 | All twelve saved queries named and tagged by the input each needs | 03 section 3 | resolved |
| R2-23 | Incident rows reordered by date; last row labelled as a risk | 03 section 16 | resolved |
| R2-24 | Smoke test defined as one authenticated call that returns success. Order: shared parameters, then services whose values others read, then the services that read them | 04 sections 9.1 | resolved |
| R2-25 | CI trust rule (repository claim; one role per stage; pull requests reach only the development role; production role only from main). Shared package pinned by version; shared-folder change runs all service tests. Permission boundary contents | 04 section 7 | resolved |
| R2-26 | Only the transform Lambda and its log group are in the account-verification SAM stack; stream, bucket, schema and workgroup stayed handwritten | 04 section 5 | resolved |
| R2-27 | Alarms named (errors, throttles, API 5XX); alarm state read after deploy; drift checked before each production change set and acted on by the service owner; idle decided by a last-deployed tag, cleanup runs more often than every 14 days | 04 section 15 | resolved |
| R2-28 | Pilot IAM gap: missing permission on the function policy for the existing table; local runs use the developer's own credentials. Date given as "during the pilot" | 04 sections 9.1, 16 | resolved |
| R2-29 | Input, output and rule added to steps in 02 (9.1, 9.2, 9.3, 9.4), 03 (9.2, 9.3, 9.4, 9.5), 04 (9.2, 9.3) and 01 (9.1 steps 8, 9) | 01, 02, 03, 04 section 9 | resolved |
| R2-30 | December 2023 date removed | 03 section 5 | resolved |
| R2-31 | The account hash is an HMAC keyed with a secret from the managed secret store | 03 sections 9.5 | resolved |
| R2-32 | Added: base-path mapping, newline-delimited JSON, CloudWatch Logs Insights, smoke test, shard, redrive, API Gateway, Lambda, DynamoDB, S3, KMS, IAM, CloudTrail, event source mapping, HMAC, nearest-rank percentile | glossary | resolved |
| R2-33 | Approval gate lists added without names for each project | 02 section 14; 03 section 14; 04 section 14 | resolved |
| R2-34 | Visual review set is six files, one per bank format, from the 32; reviewed by the renderer's author and a senior reviewer | 01 section 13 | resolved |

## Earlier questions (R1 table in review round 2)

| ID | What changed | Where | Status |
|---|---|---|---|
| R1-01 | Expiry and release method set (see R2-03); hash is keyed (R2-31) | 03 section 9.5 | resolved |
| R1-02 | No change needed; reviewer marked resolved | 03 sections 3, 13 | resolved |
| R1-03 | Per-service mapping and filters (R2-04) | 03 section 3 | resolved |
| R1-04 | Claim expiry redesigned (R2-01) | 02 section 6 | resolved |
| R1-05 | Merchant-facing failed state added (R2-14) | 02 section 5 | resolved |
| R1-06 | Baseline mapping stated (R2-07) | 04 section 17 | resolved |
| R1-07 | Twelve steps listed (R2-08) | 04 section 17 | resolved |
| R1-08 | No change needed | 01 section 3 | resolved |
| R1-09 | No change needed | 01 section 9.2 | resolved |
| R1-10 | No change needed | 01 sections 9.3, 18 | resolved |
| R1-11 | Settings and stage store (R2-09) | 01 sections 5 | resolved |
| R1-12 | Posted-entry rule (R2-10) | 01 section 6 | resolved |
| R1-13 | Range kept; the exact release day is stated as within late May to June 2022 | 01 section 1 | resolved |
| R1-14 | Version race fixed (R2-02) | 02 section 6 | resolved |
| R1-15 | No change needed | 02 section 17 | resolved |
| R1-16 | No change needed | 02 sections 5, 7 | resolved |
| R1-17 | Repair frequency, batch and hidden window (R2-16) | 02 section 9.2 | resolved |
| R1-18 | Polling and lists (R2-13) | 02 section 7 | resolved |
| R1-19 | No change needed | 02 section 20 | resolved |
| R1-20 | Math fixed with 52 / 12 (R2-05) | 03 section 9.5 | resolved |
| R1-21 | Normalization factor is 1; partitioning cost derived (R2-19) | 03 section 12 | resolved |
| R1-22 | Buffer interval 300 s or less (R2-18) | 03 section 8 | resolved |
| R1-23 | Section 16 reordered (R2-23) | 03 section 16 | resolved |
| R1-24 | No change needed | 03 section 21 | resolved |
| R1-25 | No change needed | glossary | resolved |
| R1-26 | Replay mechanism (R2-18) | 03 section 9.2 | resolved |
| R1-27 | No change needed | 04 section 17 | resolved |
| R1-28 | Alarms, drift and cleanup (R2-27) | 04 section 15 | resolved |
| R1-29 | No change needed | 04 section 9.3 | resolved |
| R1-30 | Pilot gap (R2-28) | 04 section 16 | resolved |
| R1-31 | Step inputs and outputs (R2-29) | section 9 of all files | resolved |
| R1-32 | Terms added (R2-32) | glossary | resolved |

V-03 and V-05 (counting one person's migrations) are fixed: 04 now says four more services moved after the pilot, two of them by their owners, five of seven in all (04 sections 9.4, 14, 20).

## Rule rows

| ID | What changed | Where | Status |
|---|---|---|---|
| RV-1 | Ownership wording removed (rows 04:155, 208, 289) | 04 sections 9.4, 14, 20 | resolved |
| RV-2 | All inline "not recorded", "design detail" and "(derived" labels removed; settled facts written plainly | all files | resolved |
| RV-3 | December 2023 removed | 03 section 5 | resolved |
| RV-4 | README note changed to a neutral line about example values | README | resolved |

## Design details added in this round (all fit prep numbers and public tool docs)

- Claim expiry 15 s; claim table with live, expired and done rows; idempotency record TTL of 15 days (longer than the 14-day dead-letter retention); the timing table (02).
- Record version moves only on business-state changes (02).
- Failed credit result: definition, merchant view, retry by new application (02).
- App reads the profile on pending-screen open and on push (02).
- Repair job every minute, one page per run; hidden window about 3 minutes (02).
- Rollback by the rollout configuration value (02).
- Vendor outage timeline (02), from public SQS guidance and prep numbers.
- Lambda timeout bounds and the stage in a configuration value (01).
- Tickets per 10,000 downloads (01), derived.
- Caller authentication path and the CI trust, shared package, permission boundary rules (04).
- The twelve manual steps and their mapping; baseline mapping (04).
- Alarms, drift handling, idle tag (04); which pipeline parts are in the SAM stack (04).
- One filter per log group; per-service events; the twelve queries; replay steps; load test measure; low-risk definition; role table; bucket starts empty (03).
- Penny-drop expiry rule, conditional delete on failure, keyed hash (03).
- Sample for query times: 8 users x 12 queries = 96 runs per system (03).
- Dynamic partitioning price check (03).

No item is left as not recorded or disagree.
