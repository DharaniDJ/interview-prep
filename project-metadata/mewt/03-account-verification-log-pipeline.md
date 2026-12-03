# Account Verification Log Pipeline: CloudWatch to Athena

Company: Mewt (now SuperPe). Working dates: September 2022, delivered in 19 days. Also covers the penny-drop duplicate-request fix (late August 2022).

## 1. Summary

Mewt's backend logs used a third-party search tool on top of CloudWatch. The account-verification flow produced the most logs because one verification touched the API, bank partners and penny-drop providers. About 600 GB of logs a month cost roughly 125,000 rupees, of which about 93,000 was the vendor's indexed logs and retention. Ahead of the next quarter's budget review the team had three weeks to build a cheaper path without losing incident visibility. It built a managed pipeline: a CloudWatch Logs subscription filter sends compressed batches to Kinesis Data Firehose, a Python Lambda transform unpacks and cleans them, Firehose writes compressed JSON into S3 under environment, service, date and hour paths, AWS Glue holds the table schema and Athena runs twelve saved SQL investigations. After five days of parallel delivery and ten replayed incidents the vendor was cut over; production was delivered in 19 calendar days. Monthly logging spend fell from 125,000 to 46,250 rupees (63%), and the p99 time of standard investigation queries fell from 180 to 24 seconds (86.7%).

## 2. Context and problem

Before: account verification called banking partners and created penny-drop requests. Engineers needed logs to trace one verification across APIs and provider responses. CloudWatch plus a third-party tool provided search and retention for all backend services. The vendor indexed only 15 days; longer searches used CloudWatch Logs Insights across several log groups, which was slow (older investigations had a median of 52 seconds).

After: CloudWatch keeps 14 days for live debugging and alerts; S3 keeps one year; Athena answers investigations and trend questions after the Firehose buffer delay. The company context: Mewt was a Bengaluru fintech for Indian small businesses with a tech team of about 15 people, including interns. The team had limited Firehose, Glue and Athena experience and learned while building.

## 3. Goals, requirements and constraints

| Kind | Item |
|---|---|
| Functional | Replace the third-party tool for all backend logs; start with low-risk services and move account verification last; support twelve common investigations. |
| Non-verification services | All backend services share one stream, one table and one workgroup; the service key partition tells them apart. Each backend log group has its own subscription filter with the same pattern: it selects log lines that are structured JSON events holding an event ID. Every service writes the same structured event with its own step names and outcomes (examples in the next row). The verification ID column is empty for every event that is not part of an account verification. The provider column is filled whenever the service calls an outside party (a bank layer, a credit vendor, a message provider) and is empty otherwise. Queries that need a verification ID apply to verification events; the service input of each query is in the "Twelve investigations" row. |
| Events per service | Statement service: steps such as request received, bank data fetched, PDF rendered, link issued; outcomes pass or error; reason codes such as bank timeout; provider is the bank layer label; verification ID empty. Onboarding service: steps such as registered, event published, credit checked, merchant notified; outcomes pass, fail or error; provider is the credit vendor label. Merchant-profile service: steps read and update; outcomes pass or error; provider empty (no outside call). Notification service: step send; outcomes pass or fail with a reason code such as provider rejected; provider is the message provider label. Account-verification service: steps such as verify requested, provider called, result stored; every column filled, including the verification ID |
| Success goals | Equal event coverage; common queries under 15 seconds; no sensitive bank data in S3; at least 50% lower monthly spend. |
| Constraint | Three weeks (the next quarter's budget was being finalized); production investigation ability must not be lost. |
| Twelve investigations | Each takes an environment, a start time, an end time, a service input and optionally a verification ID and an outcome or reason code. The service input is one service, a list of services, or the list of all seven (called "all services" below). The twelve saved queries and their service input: (1) trace one verification ID: one service (account verification), verification ID required; (2) count failures by reason code: one service or a list; (3) find provider timeouts: one service or a list; (4) compare p95 latency by service: all services; (5) top reason codes by day: one service; (6) provider timeout count by hour: one service or a list; (7) duplicate rate, meaning events that share an event ID: one service; (8) step latency by service: all services; (9) outcomes by provider: one service or a list; (10) the slowest steps of one verification: one service, verification ID required; (11) every event for one correlation ID across services: all services, correlation ID required; (12) the list of events with a review outcome in a time range: one service. Scan check for the 2 GB per-query limit: the volume is about 20 GB a day over all services (section 8), so one hour of all services is at most 20 / 24 = 0.83 GB and two hours at most 1.67 GB, under 2 GB. All-service queries (4, 8, 11) therefore name a window of at most two hours, for example the two hours around a case timestamp. Gzip files are smaller than the raw volume, so these are upper bounds. A single-service query or a list may use a longer window of dates and hours; the workgroup limit stops any query that would scan more than 2 GB, and the analyst narrows the hours. |
| Out of scope | Parquet conversion in the first release; instant full-text search; live alerting (stays in CloudWatch metrics and alarms). |

## 4. Users and use cases

| User | Use case |
|---|---|
| Backend engineers | Trace failures across services; query by verification ID, reason code, provider. |
| Support staff | Find a case by timestamp; a missing date defaults to the last seven days. |
| Approved Athena users | Eight engineering and support users trained on saved queries. |
| Backend on-call rotation | Owns alarms and replay after delivery. |
| Manager and senior engineer | Manager approves the vendor cutover; the senior engineer reviews fields, IAM and retention. |

## 5. Architecture

| Component | Role | Technology |
|---|---|---|
| Backend services | Write one structured JSON event per log event | Python services on AWS Lambda |
| CloudWatch Logs | Collects logs; groups events into compressed batches | Amazon CloudWatch Logs with a subscription filter |
| Delivery stream | Buffers, retries, delivers to S3 with dynamic partitioning | Amazon Kinesis Data Firehose (since renamed) |
| Transform Lambda | Decompresses each batch, drops control records, allows known fields, writes newline-delimited JSON, returns partition keys | Python Lambda called by Firehose |
| Log bucket | Private compressed log storage | Amazon S3 |
| Error prefix | Records that failed transform | S3 prefix |
| Table schema | Columns and partition rules | AWS Glue Data Catalog |
| Query engine | SQL over S3 inside one workgroup | Amazon Athena |
| Saved queries | Twelve investigations with required time filters | Athena |

```text
Services -> CloudWatch Logs -> subscription filter -> Firehose
                                                       |-> transform Lambda -> back to Firehose
                                                       |-> S3 log bucket (gzip JSON, partitioned)
                                                       '-> S3 error prefix
S3 -> Glue table (with partition projection) -> Athena workgroup -> saved SQL
```

Why the Lambda existed: CloudWatch Logs sends gzip-compressed batches, each holding a wrapper and many log events. In 2022 Firehose had no native CloudWatch decompression (that came later), so the Lambda unpacked and cleaned records before delivery.

Environments: development prototype first, then production with dual delivery to the vendor and the new pipeline.

The penny-drop duplicate fix belongs to the same account-verification flow (section 9.5).

## 6. Data model

Safe log schema (columns):

| Field | Type | Purpose |
|---|---|---|
| Event time | timestamp (UTC, year-month-day hour:minute:second.millisecond) | Real event time |
| Event ID | string | Duplicate handling |
| Verification ID | string | Trace one verification |
| Service | string | Producing service |
| Step | string | Verification stage |
| Outcome | string | Pass, fail, error or review |
| Reason code | string | Safe fixed failure code (counted more easily than free text) |
| Provider | string | Bank or check provider label |
| Latency | integer, milliseconds | Step duration |
| Correlation ID | string | Cross-service trace |
| Environment | partition | Environment |
| Service key | partition | Service path |
| Date | partition | UTC arrival date |
| Hour | partition | UTC arrival hour |

The verification ID column is empty for every service except account verification. The provider column is filled when the service calls an outside party and empty otherwise (for example for the merchant-profile service). Excluded from the schema: names, phone numbers, bank account numbers, document data and full provider responses. A field allowlist in the transform drops unknown fields, so the schema is also a security boundary.

S3 key layout: the key starts with the environment, then the service key, then the UTC date, then the hour (one folder level per value, for example production, account verification, 15 September 2022, hour 10). Account-level partitions were rejected: too many small paths and files.

Time detail: Firehose partition time uses the oldest record's approximate arrival time, which can differ from the event time by several minutes. Saved day queries widen the date by one day on each side, which also covers the IST-to-UTC offset, then filter exactly on event time.

Penny-drop record: one conditional record per merchant and keyed account hash, with fields as listed in section 9.5; a 24-hour TTL cleans old records.

Retention: CloudWatch 14 days (was 30); S3 one year (was none); Athena query results 7 days.

## 7. Interfaces

| Interface | Detail |
|---|---|
| Service to CloudWatch | One structured JSON event per log line |
| CloudWatch to Firehose | One subscription filter per backend log group. The pattern selects structured JSON events that hold an event ID; compressed batches. A log group may have only two subscription filters, so one filter fed the vendor and the second fed the new stream during dual delivery |
| Firehose to transform | Batch in, clean line-delimited JSON out, plus environment and service key as dynamic-partitioning keys |
| Firehose to S3 | Gzip JSON files, buffered, dynamic partitioning |
| Athena | SQL in one workgroup; partition projection computes environment, service key, date and hour from a location template, so new hourly data needs no crawler or partition-repair command |
| Query shape | Filter on environment and service, a date range widened by one day each side, an exact event-time range, and optionally a verification ID; order by event time |
| Auth | Analysts use one limited Athena workgroup (see section 11) |
| Penny-drop request | Verify request with merchant and account; the response is a verification ID, new or existing, per the table in section 9.5 |

## 8. Configuration, flags and environments

| Setting | Value |
|---|---|
| CloudWatch retention | 14 days |
| S3 retention | 365 days |
| Athena workgroup | Encrypted result location; 2 GB per-query scan limit; results expire after 7 days |
| Firehose retry on failed S3 delivery | Up to 24 hours; after that Firehose drops the data |
| Transform retries | Three Lambda retries, then the error prefix |
| Freshness alarm | 15 minutes (added in October) |
| Delivery delay | 2 to 5 minutes (buffer) |
| Firehose buffer size and interval | The buffer interval is 300 seconds or less, which fits the 2 to 5 minute delivery delay (5 minutes is 300 seconds). Arithmetic: 600 GB a month is about 20 GB a day (600 / 30), or about 14 MB a minute (20,480 MB / 1,440). Each partition buffers separately, and a few minutes of buffering gives larger files for Athena. |
| Query date default | Last 7 days when no date is given |
| Dual delivery | Low-risk services from day 11; account verification from day 15; each service at least 5 days (days 15 to 19 is 5 days counted inclusively) |

## 9. End-to-end flows

### 9.1 One log event

1. Backend service: writes one structured JSON event.
2. CloudWatch Logs: input is the log events; groups them into a compressed batch. Output: a gzip batch with a wrapper and many log events.
3. Subscription filter: matches the structured events and sends the batch to Firehose. Output: the batch in the delivery stream.
4. Firehose: calls the transform Lambda with the batch. Output: the transformed batch back.
5. Transform Lambda: decompresses, ignores control messages, drops fields not on the allowlist, writes event time as UTC text, emits one line-delimited JSON record per event, and returns the environment and service key as partition keys. Rule: this step decides which fields ever reach S3.
6. Firehose: buffers and compresses the records and writes them into the partitioned S3 path.
7. Glue: stores the table schema and the projection rules.
8. Athena: runs the saved SQL in the workgroup, scanning only the partitions the date and hour filters name.

Failure paths: transform failure retries three times and then the record goes to the error prefix; S3 delivery failure retries up to 24 hours, after which Firehose drops that data and the affected window is sent again from CloudWatch Logs, which still holds it for 14 days (a one-off replay, like 9.2); duplicate records are removed by event ID in saved queries.

```text
Service -> CloudWatch -> filter -> Firehose <-> transform Lambda
                                      |-> S3 (service/date/hour)  -> Glue -> Athena
                                      '-> error prefix (failed)
```

### 9.2 Replay of bad records

1. Engineers fix the cause. Input: the failed records in the error prefix; each object holds the failed record (encoded) and the failure reason. Output: a corrected transform.
2. Engineers test a sample: a script reads a few objects from the error prefix, decodes the stored record, and runs it through the corrected transform. Output: clean records checked by eye.
3. Engineers replay in small batches: the script decodes each batch and puts the clean records into the delivery stream (at most 500 records per call, the limit of one batch call). Output: the records in the normal S3 path.
4. Duplicates are expected, not prevented. A record already delivered once appears twice, and saved queries remove duplicates by event ID.

```text
Error prefix -> script decodes failed records -> corrected transform
  -> small batches (up to 500) -> delivery stream -> S3
  '-> saved queries dedupe by event ID
```

### 9.3 Cutover

1. Days 11 to 15: dual delivery. Input: each service's log group, which has its vendor filter and gets a second filter to the new stream. Services that do not move money and are not on the account-verification path come first (the low-risk group: statement, onboarding, merchant-profile and notification services, which may read bank data or send messages); account verification and the two older money and bank services (payments and bank integration) follow on day 15. Every service gets at least five days on both systems before cutover (table below). If day 19 was 30 September (the day before the vendor plan ended), day 1 was 12 September, day 11 was 22 September and day 15 was 26 September.
2. A two-times-peak load test checks the stream. Input: replayed log traffic at twice the highest hourly volume seen in the prototype days, with the average of about 14 MB a minute (section 8) as the floor, so at least 2 x 14.2 = 28.4 MB a minute. Pass rule: no delivery lag beyond the 15-minute freshness limit used later for the alarm, and no records in the error prefix. Output: a pass or fail.
3. For at least five days per service, hourly counts by service, step and outcome are compared between the two systems. Input: the counts from both. The difference stayed under 0.1%, explained by duplicate delivery. Output: a parity result.
4. Ten recent incidents are replayed in both systems. Input: the incident searches. Output: the same findings in both.
5. After parity passes, the manager approves the switch and the vendor filter is removed. The monthly vendor plan ended on 1 October 2022.
6. History: the log bucket started empty at the first day of dual delivery and was not backfilled. Older logs stayed in CloudWatch for its retention period and in the vendor tool until the plan ended.

| Service | Starts dual delivery | Days on both systems by day 19 (inclusive) |
|---|---|---|
| Statement, onboarding, merchant-profile, notification | Day 11 | 9 (days 11 to 19) |
| Account verification, payments, bank integration | Day 15 | 5 (days 15 to 19) |

```text
Service logs -> CloudWatch -> (vendor filter) + (new filter)
Hourly counts by service, step, outcome: compare -> gap under 0.1%
10 incidents replayed in both -> manager approves -> vendor filter removed
```

### 9.4 Investigation by an analyst

1. Support reads the date from the case timestamp. Output: a date range (the last seven days if none is given).
2. Support runs a saved query with environment, service, time range and optional verification ID. Input: those values. Output: a query sent to Athena.
3. Athena scans only the partitions the date and hour filters name. Required time filters and the 2 GB scan limit prevent costly scans. Output: ordered rows; duplicates are removed by event ID.

```text
Support -> case timestamp -> saved query (env, service, times, optional ID)
Athena -> only the matching partitions -> rows -> support
```

### 9.5 Penny-drop duplicate requests (late August 2022)

Trigger: CloudWatch showed some users sending several penny-drop requests within seconds; each created another paid provider action. The ticket was handled in late August 2022.

Cause: tracing requests by session showed repeated button clicks.

Fix: a DynamoDB conditional record, one per merchant and bank account.

Record (see also section 6):

| Field | Meaning |
|---|---|
| Key | The merchant plus a keyed hash of the account number. The hash is an HMAC whose secret comes from the managed secret store, so the raw account number is never stored and the stored value cannot be reversed by trying account numbers |
| Expiry time | The business expiry. It is longer than the longest check a provider call can take, and shorter than the 24-hour TTL |
| Status | Running, succeeded or failed |
| Verification ID | The ID of the check that this record stands for |
| TTL attribute | A 24-hour DynamoDB TTL that removes old records later |

Write condition: the write succeeds only if no record exists for the key, or the existing record's expiry time is already past.

What a repeat request gets:

| State when the repeat arrives | Condition | Response |
|---|---|---|
| No record | The write succeeds | A new check starts; a new record with status running and a new verification ID is stored |
| Expired record | Expiry time is past, so the write succeeds | A new check starts; the record is replaced |
| Check running | Record exists, not expired | The existing verification ID is returned; no new provider action |
| Check succeeded | Record exists, not expired | The existing verification ID is returned; no new provider action |
| Check failed | The failed check deleted its record (a conditional delete that runs only when the status is failed) | The next request is treated as no record and starts a new check |
| Check runs longer than the expiry | The record has expired while the check still runs, so a repeat write succeeds | A second paid check could start. This is why the expiry is set above the longest provider call |

The app, on a repeat click, receives the same verification ID, so it shows the same check and no second paid action is created.

Steps of one request:

1. App: sends a verify request with merchant and account. Output: request.
2. Verification service: input is the request. It computes the keyed hash of the account and tries the conditional write. Rule: this step decides whether a new provider action is allowed.
3. If the write fails because a live record exists, the service returns the existing verification ID. End.
4. If the write succeeds, the service calls the provider and returns the new verification ID.
5. When the check ends, the service sets the status; on failure it deletes the record with a conditional delete.
6. The TTL removes old records after 24 hours. TTL does not control requests; the expiry-time check does. This is a conditional idempotency record with business expiry, not a true leaky-bucket design.

```text
App -> Service: verify(merchant, account)
Service -> DynamoDB: put if no record or expired
  ok   -> provider call -> verification ID -> App
  fail -> read record -> existing verification ID -> App
Check ends -> status set; failed -> record deleted
```

Result: duplicate penny drops fell from about 900 a week to fewer than 60. Math for the saving: about 840 fewer a week (900 - 60); a month is 52 / 12 = 4.33 weeks, so 840 x 4.33 = 3,640 fewer a month; 8,000 rupees / 3,640 is about 2.2 rupees per avoided duplicate. The 2.2 rupees is an implied value, not the provider's price list. Larger gains were fewer confused users and fewer support tickets.

## 10. Reliability and error handling

| Risk | Control |
|---|---|
| S3 delivery fails | Firehose retries up to 24 hours; after that it drops the data, and the window is sent again from CloudWatch Logs (14 days of retention) |
| Delivery becomes stale | Hourly manual checks during cutover; a 15-minute alarm from October |
| Transform fails | Three Lambda retries, then the error prefix |
| Record arrives twice | Dedupe by event ID in saved queries |
| Schema changes | Add optional columns only; older readers stay tolerant |
| Unknown field appears | Transform allowlist drops it |
| Small files slow Athena | Larger Firehose buffer |
| Bad record blocks conversion | Error prefix and replay runbook |
| Key management or IAM breaks | Freshness alarm and a clear owner |
| Missing records | Parallel counts by service, step and outcome; accepted gap under 0.1% |

## 11. Security and access control

- The S3 bucket blocks public access.
- Firehose, S3 and Athena results use encryption; the bucket policy requires TLS.
- Analysts use one limited Athena workgroup; eight approved engineering and support users.
- Query results expire after seven days.
- CloudWatch keeps 14 days; S3 logs expire after one year.
- Events exclude direct personal and bank data (strict allowlist).
- CloudTrail records Athena API calls; S3 object-read events are enabled only for the log bucket.
- A senior engineer reviewed fields, IAM and retention.

Roles:

| Principal | Can | Cannot |
|---|---|---|
| CloudWatch Logs delivery role | Put records into the one delivery stream | Anything else |
| Firehose role | Invoke the transform Lambda; write to the log bucket (log paths and the error prefix); use the encryption key | Read other buckets; delete log objects |
| Transform Lambda role | Write its own logs | Reach S3, the table or the stream directly (it only returns data to Firehose) |
| Analyst role (eight approved users) | Run queries in the one workgroup; read the log paths of the bucket; write query results to the results location | Read the error prefix; change workgroup limits; delete data |
| On-call rotation role | Read the error prefix for replay | Change the bucket policy |
| Encryption key policy | Key use for Firehose, S3 and the analyst role; administration kept to a separate admin group | Use by any other principal |

## 12. Performance, scale and cost

Volume: about 600 GB of logs a month, the same before and after.

| Old monthly run-rate | Rupees |
|---|---:|
| CloudWatch ingestion and storage | 32,000 |
| Vendor indexed logs and retention | 93,000 |
| Total | 125,000 |

| New monthly run-rate | Rupees |
|---|---:|
| CloudWatch ingestion and 14-day storage | 32,000 |
| Transform Lambda and Firehose (about 1,000 is dynamic partitioning) | 5,750 |
| S3 storage and requests | 4,500 |
| Glue, Athena and result storage | 3,000 |
| Key management and other requests | 1,000 |
| Total | 46,250 |

`(125,000 - 46,250) / 125,000 = 63%`. CloudWatch ingestion stays in both designs and dominates the 32,000 line; shortening retention saved under 1,000 a month, which is inside the rounding of that line, so both tables show 32,000. The main saving came from removing indexed vendor retention. Firehose and Lambda is the largest new line. The dynamic partitioning part, about 1,000 rupees for 600 GB, is about 1.67 rupees per GB (1,000 / 600). Engineering time is not included. The comparison is the October run-rate against the August run-rate; volume was about 600 GB in both months, so the volume-normalizing factor is 1 and the August figure is used as it is. The five dual-run days are excluded.

## 13. Testing and quality

- A small development prototype came first. The team learned Firehose, Glue and Athena from the AWS documentation, the prototype, focused tests and senior review.
- Five-day parallel run per service: hourly counts by service, step and outcome compared (difference under 0.1%, from duplicates).
- Ten recent incidents replayed in both systems.
- A load test at two times peak (days 11 to 14): replayed log traffic at twice the highest hourly volume seen, at least 28.4 MB a minute, passing when delivery lag stayed under 15 minutes and the error prefix stayed empty; the rate is derived in section 9.3.
- The first Athena query was slow; the layout was changed from one broad date path to service, date and hour partitions, then query times were measured over the twelve standard investigations (sample described in section 17).
- Queries use required time filters; the workgroup enforces a 2 GB scan limit.
- Success goals checked: equal coverage, no sensitive data in S3, at least 50% lower spend (all passed before the budget deadline), and common queries under 15 seconds (p50 6 s and p95 14 s are under 15 s; p99 of 24 s is above 15 s, see section 22).

## 14. Build, CI/CD, deployment and rollout

Three-week plan:

| Days | Work |
|---|---|
| 1 to 4 | Gather twelve required investigations; compare Streams with Firehose; define the safe schema; build a small development path |
| 5 to 10 | Add the Lambda transform; S3 partition paths; Glue and Athena setup; tune saved queries |
| 11 to 14 | IAM, encryption, retention and manual health checks; dual delivery for low-risk services; two-times-peak load test; replay and access runbooks |
| 15 to 19 | Add account verification to dual delivery; compare counts and investigations; train eight users; cut over and watch delivery |
| October follow-up | Fifteen-minute freshness alarms; transform and error-prefix alarms; a CloudWatch pipeline-health dashboard |

Before this, the pipeline's own deployment used a handwritten CloudFormation template and a script. Formal alarms came after deployment.

Approval gates, in order: a senior engineer reviewed the fields, IAM roles and retention (days 11 to 14); the parallel run and the ten replayed incidents had to pass (days 15 to 19); the manager approved the vendor cutover.

## 15. Monitoring, alarms and operations

- Hourly delivery freshness and error-prefix checks during the five-day parallel run.
- After cutover: 15-minute freshness alarm, transformation-failure alarms and a pipeline-health dashboard (October).
- Live alerts stay in CloudWatch metrics and alarms; Athena is for investigation and trends and is not real time (Firehose adds 2 to 5 minutes).
- The backend on-call rotation owns alarms and replay.
- Replay: fix the cause, test a sample, replay small batches.

## 16. Incidents, bugs and fixes

| Date | What broke | Cause | Fix | Result |
|---|---|---|---|---|
| Late August 2022 | Duplicate penny-drop requests | Repeated button clicks | Conditional DynamoDB record with expiry time | About 900 a week down to under 60 |
| September 2022 (design stage, days 5 to 10) | First Athena query slow | First S3 layout used partitions that were too broad | Service, date and hour paths | Standard query p99 24 s |
| September 2022 (design stage, days 5 to 10) | Small files slow Athena | Many tiny objects | Larger Firehose buffer | Faster scans |
| Late September 2022 (risk, not an incident; days 11 to 19) | Risk: records could be lost during vendor cutover | Single-path delivery | Five days dual delivery and replay tests | No critical investigation lost |

## 17. Metrics and results

| Number | Meaning | How measured | Period |
|---|---|---|---|
| Monthly log volume 600 GB, same before and after | Logs ingested | Volume total | Monthly |
| Monthly logging spend 125,000 to 46,250 rupees (63% lower) | Total service spend on logging | `(125,000 - 46,250) / 125,000 = 63%` | October run-rate vs volume-normalized August run-rate |
| Query p50 52 s to 6 s (88% lower) | Median time of the twelve standard investigations | Timed runs | Before and after |
| Query p95 118 s to 14 s (88%) | 95th percentile of those | Same | Same |
| Query p99 180 s to 24 s (86.7% lower) | The time that 99% of standard investigations meet or beat | `(180 - 24) / 180 = 86.7%` | Same |
| CloudWatch retention 30 days to 14 days | Live window | Config | After cutover |
| S3 retention none to 365 days | Low-cost history | Config | After cutover |
| Saved investigations 12 | Team-ready SQL queries | Count | At cutover |
| Delivery time 2 to 5 minutes | Firehose buffer delay | Observed | After cutover |
| Delivery in 19 calendar days | Time to the production path | Calendar | September 2022 |
| Count gap under 0.1% | Hourly difference between systems in parallel run | Hourly counts | Five days |

Sample for the query times: the eight trained users ran each of the twelve saved investigations once on each system during days 15 to 19, while the vendor tool was still live, so each system has 8 x 12 = 96 timed runs. The "before" system depends on the age of the case: the vendor indexed only 15 days, so 6 of the 12 investigations were run on recent cases in the vendor tool (8 x 6 = 48 runs) and 6 on older cases in CloudWatch Logs Insights across several log groups (48 runs). The 96 before runs are pooled into one sorted list, and p50, p95 and p99 are taken from that list; the slowest runs, which set p95 and p99, are the Logs Insights runs. With 96 runs the p50 is the middle of the sorted list, the p95 is about the 5th slowest run (rank 92, since 0.95 x 96 = 91.2 rounds up to 92) and the nearest-rank p99 is the slowest run (rank 96, since 0.99 x 96 = 95.04), so the p99 equals the worst case. P99 shows rare cross-service searches hidden by p50 and p95. The 63% measures monthly service spend, not engineering time.

## 18. Decisions and trade-offs

| Decision | Options | Chosen | Why | Trade-off |
|---|---|---|---|---|
| Stream service | Kinesis Data Streams or Firehose | Firehose | Managed buffering, scaling, retries and S3 delivery under a short deadline; Streams offered longer replay, shards and custom real-time consumers, more control than needed | Shorter replay and buffer delay |
| Storage and search | S3 with Athena, a search cluster (OpenSearch), CloudWatch Logs Insights alone | S3 with Athena | Low storage cost, pay per query; OpenSearch adds always-on cost and operations; Logs Insights is costly for long retention at this volume | No instant full-text search; not for live alerting |
| File format | Gzip JSON or Parquet | Gzip JSON | In 2022 CloudWatch batches already needed a transform; Parquet needs strict type handling and more tests; JSON met the deadline and query goal | More data scanned; Parquet is a valid next step |
| Partitions | Broad date, or service/date/hour, or by account | Service, date, hour | Fast common searches; account partitions create too many small files | More partition planning |
| Transform | Pass all fields or allowlist | Allowlist | Safer, stable schema | New fields need planned changes |
| CloudWatch retention | 30 days or 14 | 14 | Fast recent debugging | Older data needs Athena |
| S3 retention | Short or one year | One year | Cheap history | Deletion needs partition work |
| Cutover | Direct or parallel | Parallel run | Reduce risk of lost logs | Brief double cost (excluded from run-rate) |

## 19. Known limits and future work

- Not real-time search: Firehose adds 2 to 5 minutes.
- The twelve saved queries cover known investigations only; a new kind of question needs a new saved query.
- Gzip JSON scans more data than Parquet; convert stable fields to Parquet next.
- Next steps: build freshness alarms together with the prototype, then convert stable fields to Parquet. The 12 saved queries cover known investigations only.
- Deletion in S3 needs partition work.

## 20. Timeline

Calendar dates for the 19 days are derived: if day 19 was 30 September (the day before the vendor plan ended on 1 October), day 1 was 12 September. The fixed dates are the late August fix, the 1 October vendor end and the late September monorepo proposal.

| Date | Milestone |
|---|---|
| Late August 2022 | Penny-drop duplicate fix |
| September 2022 (day 1, about 12 September) | Start; compare services; build prototype |
| About 22 September (day 11) | Dual delivery for low-risk services |
| About 26 September (day 15) | Account verification added to dual delivery |
| Late September 2022 | The next project (backend monorepo SAM) proposed |
| About 30 September (day 19) | Cutover, production path delivered |
| 1 October 2022 | Monthly vendor plan ends |
| October 2022 | Freshness alarms, error alarms, health dashboard |

## 21. Lessons learned

- Start with the investigation questions; a log lake without useful queries is only storage.
- A schema is also a security boundary; unsafe fields should never enter it.
- Partition design controls Athena speed and cost.
- Replacing a vendor also means owning alarms, access, replay and training.
- A cheap pipeline still needs safe, usable operations.

## 22. Where sources give different figures

| Item | Figure used | Other figure |
|---|---|---|
| Timeline of the logging work | September 2022 | Another account treats it as an early team problem |
| Athena timing | Interactive, with a 2 to 5 minute delivery delay | Another account calls it real time |
| Cost wording | Logging spend (a third-party tool was removed; CloudWatch ingestion stayed) | Another account says AWS logging cost |
| Penny-drop control | Conditional idempotency record with an expiry time | Another account calls it a leaky bucket |
| Penny-drop savings | About 8,000 rupees a month | Another figure given: thousands of dollars |
| Common-query goal of 15 seconds | The goal names no percentile: p50 6 s and p95 14 s are under 15 s, p99 24 s is not | The goal is read as met at p50 and p95 and not met at p99 |
