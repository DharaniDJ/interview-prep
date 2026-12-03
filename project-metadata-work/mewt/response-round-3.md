# Response, fix round 3 (line mewt)

Files are in project-metadata/mewt. Lint: 0 violations. grep for "not recorded" and "design detail" in the DELIV files prints nothing. Status words: resolved, not recorded in any source, disagree. Every file is under 80 KB.

## Open questions

| ID | What changed | Where | Status |
|---|---|---|---|
| R3-01 | One rule: verification ID empty outside account verification; provider filled whenever a service calls an outside party (bank layer, credit vendor, message provider), empty for merchant-profile. Section 3 rows and section 6 agree | 03 sections 3, 6 | resolved |
| R3-02 | Each of the twelve queries now lists its service input (one, list or all). Scan check: 20 GB a day gives at most 0.83 GB an hour, 1.67 GB for two hours, under 2 GB; all-service queries (4, 8, 11) use windows of at most two hours; single-service queries rely on the workgroup limit. Common-query goal left as a reading in section 22 | 03 section 3 | resolved |
| R3-03 | Removed price per GB, exchange rate, 64 MB minimum and the 60 to 900 second range; the partitioning check is derived from prep numbers (1,000 / 600 = 1.67 rupees per GB). Removed the 250 MB reason. Added references for PutRecordBatch (500), API Gateway quotas (29 s), Lambda with SQS (six times guidance) and scheduled rules (1 minute) | 03 sections 8, 9.2, 12; 01 section 5; 02; glossary | resolved |
| R3-04 | One basis: 8 users x 12 investigations = 96 runs per system, timed on days 15 to 19; before runs split 48 on the vendor tool (recent cases) and 48 on Logs Insights (older cases), pooled for the percentiles; rank math kept | 03 section 17 | resolved |
| R3-05 | Registration uses a sign-up identity; membership check does not apply to registration; later calls check the profile record. Cross-reference in 02 step 1 | 04 section 7; 02 section 9.1 | resolved |
| R3-06 | Added a table: day 11 group (statement, onboarding, merchant-profile, notification) 9 days; day 15 group (account verification, payments, bank integration) 5 days. Low-risk redefined as no money movement and not on the verification path | 03 section 9.3 | resolved |
| R3-07 | TTL derived: record created at most 4 days after enqueue, message at most 14 days old, so at least 14 days, plus 1 day margin chosen in the design | 02 section 6 | resolved |
| R3-08 | Receive count is per message; a live-claim duplicate adds one receive (2 of 5 used, three more failures needed); a done-claim copy deletes the message | 02 section 6 | resolved |
| R3-09 | Three old values: 75 and 105 from the timed rebuilds, a value of 75 or less from the joiner's notes, which also gave the 8 hours | 04 section 17 | resolved |
| R3-10 | One counting rule applied to both sides: tool install and clone not counted; test call counted before and part of deploy after; after diagram says deploy ends with a smoke-test call | 04 sections 2, 17 | resolved |
| R3-11 | Reason reworded: native libraries need a layer or container image, larger build and extra packaging; container image avoids the size limit at the cost of a heavier build and cold start | 01 section 5 | resolved |
| R3-12 | Removed unbacked company facts (founded year, bank types, QR, tiers, four months, January 2022, marketplace) and the rename status note and row | 00-context | resolved |
| R3-13 | Load test rate derived: twice the highest hourly volume seen, floor 2 x 14.2 = 28.4 MB a minute | 03 sections 9.3, 13 | resolved |
| R3-14 | Percentile reading moved to section 22; aside removed from goals row | 03 sections 3, 22 | resolved |
| R3-15 | SAM proposed in the last days of the log work (late September); pilot started in October after the 30 September cutover | 04 section 20 | resolved |
| R3-16 | Added Cognito identity pools, transform Lambda, error prefix, base path, freshness alarm | glossary | resolved |

## Rule violations

All ten rows fixed: ownership wording (02 scope, 01 users table, 01 visual review), source note in 03 table cell, status wording in 04 cutover, source notes in 01 sections 17 and 18, document asides in 03, bullet-wording verdicts in 03, 02, 04 and README (now neutral "another figure in circulation"), README figure notes, 00-context status notes.

## Design details added

Day-11 and day-15 service groups; all-service two-hour window rule; 15 day TTL margin of one day; receive-count worst case; registration sign-up identity; 96-run split of 48 and 48; load-test floor of 28.4 MB a minute; pilot start in October.

## Earlier questions

| ID | What changed | Where | Status |
|---|---|---|---|
| R2-01 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-02 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-03 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-04 | Provider and service-input rules settled (R3-01, R3-02) | see R3 rows | resolved |
| R2-05 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-06 | One basis for the sample (R3-04) | see R3 rows | resolved |
| R2-07 | Three old values shown (R3-09) | see R3 rows | resolved |
| R2-08 | One counting rule on both sides (R3-10) | see R3 rows | resolved |
| R2-09 | Reason reworded (R3-11) | see R3 rows | resolved |
| R2-10 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-11 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-12 | Registration case added (R3-05) | see R3 rows | resolved |
| R2-13 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-14 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-15 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-16 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-17 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-18 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-19 | Price and rate removed; derived from prep numbers (R3-03) | see R3 rows | resolved |
| R2-20 | Service table and load-test rate added (R3-06, R3-13) | see R3 rows | resolved |
| R2-21 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-22 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-23 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-24 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-25 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-26 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-27 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-28 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-29 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-30 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-31 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-32 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-33 | Already resolved in round 2; unchanged | see R3 rows | resolved |
| R2-34 | Already resolved in round 2; unchanged | see R3 rows | resolved |
