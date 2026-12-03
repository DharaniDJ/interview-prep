# Response, fix round 1 (line mewt)

Files are in project-metadata/mewt. Lint: 0 violations. Status words: resolved, not recorded in any source, disagree.

| ID | What changed | Where | Status |
|---|---|---|---|
| R1-01 | Added the penny-drop record (key, fields, write condition), a state table of repeat-request outcomes, the repeat-click result, the reason for the account hash, and the failed-check release; added steps with input and output | 03 sections 6, 7, 9.5 | resolved. The expiry length and whether release deletes or expires the record are not recorded in any source (stated in the text) |
| R1-02 | Goal read as p95 (14 s passes); p99 24 s stated as above 15 s; "all passed" line fixed | 03 sections 3, 13 | resolved. The prep gives no percentile; the reading is stated as a reading |
| R1-03 | Rule for non-verification services: one stream, table and workgroup; same event shape; verification ID and provider empty; which of the twelve queries apply | 03 sections 3, 6 | resolved. The per-service field mapping is not recorded in any source |
| R1-04 | Claim record state table, claim expiry equal to the visibility timeout, reclaim rule, crash-after-vendor-call case | 02 section 6 and 10 | resolved (design detail, listed below) |
| R1-05 | State transition table; technical failures never set failed; dead-lettered record stays pending; the redriven run moves it on | 02 section 5 | resolved |
| R1-06 | Sample kinds stated for old and new runs; the old 8-hour point and individual values marked approximate | 04 section 17 | not recorded in any source: which old point gives 8 hours and the individual values |
| R1-07 | Table of the ten recorded old steps and the four new steps, with the counting note | 04 section 17 | not recorded in any source: the full list of twelve and the counting rule |
| R1-08 | Selection basis and the two-sprint window added | 01 section 3 | resolved |
| R1-09 | Hardest defect and five-whys chain added | 01 section 9.2 | resolved |
| R1-10 | Senior engineer's challenge and the resolution added | 01 sections 9.3, 18 | resolved |
| R1-11 | Failure table (bank layer, empty result, S3 write, Lambda timeout); link type defined; flag evaluation point given | 01 sections 5, 9.1, 10 | resolved. Memory, timeout and package size settings, and the flag stage store are not recorded in any source |
| R1-12 | How value parity was checked; posted-entry rule wording | 01 sections 6, 9.1 | resolved. The product rule's exact wording is not recorded in any source |
| R1-13 | "June 2022" replaced by the range late May to June 2022 | 01 sections 16, 20 | not recorded in any source: the exact month and day of first release and rollback |
| R1-14 | Record version: field, increment, compare, stale-result outcome | 02 section 6 | resolved (design detail) |
| R1-15 | Long-tail explanation with the 480 to 240 and 900 to 450 math; scopes as the prep states them | 02 section 17 | resolved |
| R1-16 | Analytics consumer row; notification trigger and payload; step 8 input and output | 02 sections 5, 9.1 | resolved |
| R1-17 | Repair job: race rule, retry on failure, example diagram | 02 section 9.2 | resolved. Run frequency, batch size and any alarm are not recorded in any source |
| R1-18 | State delivery and pending-state rule added | 02 section 7 | not recorded in any source: poll or push, and the full lists of steps and features |
| R1-19 | Timeline now has month-level milestones; sample timestamp removed | 02 section 20 | resolved |
| R1-20 | Math for 8,000 rupees (about 2.2 per avoided duplicate); price per request marked unrecorded | 03 section 9.5 | resolved |
| R1-21 | Reconciled: saving is inside the rounding of the 32,000 line | 03 section 12 | not recorded in any source: the unrounded figures and the normalization method |
| R1-22 | Buffer arithmetic (about 14 MB a minute; 64 MB public minimum) and the consistency with 2 to 5 minutes | 03 section 8 | not recorded in any source: the configured buffer size and interval |
| R1-23 | Derived calendar dates for days 1, 11, 15, 19; order fixed; undated rows dated | 03 sections 16, 20; 00-context | resolved (dates are derived and labelled as such) |
| R1-24 | Learning method line added | 03 section 13 | resolved |
| R1-25 | p99 wording matches the glossary | 03 section 17 | resolved |
| R1-26 | Replay steps from the error prefix with dedupe by event ID, plus diagram | 03 section 9.2 | resolved. The batch size is not recorded in any source |
| R1-27 | Medians, maxima and data point kinds listed; others marked | 04 section 17 | not recorded in any source: the other individual data points |
| R1-28 | Alarm check, drift check and cleanup details | 04 section 15 | not recorded in any source: which alarms, wait time, drift frequency, cleanup schedule |
| R1-29 | States that no gradual traffic shifting is recorded; mapping switch diagram | 04 section 9.3 | resolved |
| R1-30 | Working demo and approval added; how the IAM gap was found | 04 sections 14, 9.1, 16 | not recorded in any source: the date and the permission |
| R1-31 | Diagrams and input/output added to 01 9.2 and 9.3, 02 9.2 to 9.4, 03 9.2 to 9.5, 04 9.1, 9.3, 9.4 | the listed sections | resolved |
| R1-32 | Twelve terms added, plus claim record and claim expiry | glossary | resolved |
| V-01 | Rewritten as roles involved | 01 section 4 | resolved |
| V-02 | Ownership text removed | 03 section 9.5 | resolved |
| V-03 | Wording is now neutral: two more services, two owners, five of seven | 04 section 9.4 | resolved |
| V-04 | Pilot reason is that the tables stay outside the stack | 04 section 14 | resolved |
| V-05 | Neutral timeline row | 04 section 20 | resolved |
| V-06 | Personal timeline removed | 04 section 20 | resolved |
| V-07 | Label removed | 00-context | resolved |
| V-08 | Label removed | 00-context | resolved |
| V-09 | Label removed | 01 section 2 | resolved |
| V-10 | Label removed | 01 section 12 | resolved |
| V-11 | Replaced with "Estimate" | 01 section 17 | resolved |
| V-12 | Reworded as raw counts | 01 section 17 | resolved |
| V-13 | Label removed | 02 section 12 | resolved |
| V-14 | Removed with the 9.5 rewrite | 03 section 9.5 | resolved |
| V-15 | Replaced by a neutral sentence | 04 section 5 | resolved |
| V-16 | "a root build script" | 04 section 5 | resolved |
| V-17 | "Root build script" | 04 section 7 | resolved |

Also removed: the duplicate figure note in README line 3 (the one note in the Note on figures stays), and "The engineer had limited..." in 03 section 2 (now "The team").

## Design details added

All fit the prep numbers and public AWS behavior; none contradicts a prep file.

- Claim record states, claim expiry equal to the 90-second visibility timeout, reclaim after a crash (02).
- Record version rule: increments on each write, status write is conditional on it, stale result is dropped and logged (02).
- Repair job retry on failure and the race rule (02).
- Analytics consumer job and the notification trigger and payload (02).
- Statement failure table, presigned link meaning, flag evaluation at request start (01).
- Penny-drop record key hash reason, field list and state table (03).
- One stream, table and workgroup for all services; empty columns for non-verification events (03).
- Buffer arithmetic with the public 64 MB minimum for dynamic partitioning (03).
- Derived calendar dates for the 19 days from the 1 October vendor end (03).
- Implied 2.2 rupees per avoided duplicate (derived, math shown) (03).
- Alarm in alarm state read as a failed release (04).
