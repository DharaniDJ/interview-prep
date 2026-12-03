# Interview Prep: Account Verification Log Pipeline

**Company:** Mewt, now SuperPe  
**Role:** Full-time Software Engineer  
**Location:** Bengaluru, India  
**Tenure:** May 2022 through November 2022  
**Tech team:** About 15 people, including interns  
**Working project dates:** September 2022, delivered in 19 days

> This is a practice narrative. The behavioral PDF supports the three-week deadline, AWS pipeline, service comparison, 63% result, and second-based queries. The vendor, volumes, cost lines, query percentiles, security details, and exact dates are realistic practice values.

---

## 1. Updated resume bullet

> **Built an in-house log pipeline using CloudWatch Logs, Lambda, Kinesis Data Firehose, S3, Glue, and Athena in 19 days, replacing a third-party log tool, cutting monthly logging spend 63% (₹125K→₹46.25K), and reducing p99 investigation latency 86.7% (180→24 seconds).**

Shorter version:

> **Built a CloudWatch-to-Athena log pipeline in under three weeks, cutting monthly logging spend 63% and p99 query latency from 180 to 24 seconds.**

The vendor name is unknown.

Say “a third-party log tool” until you remember it.

---

## 2. Context

“Mewt’s account-verification flow called banking partners and created penny-drop requests. Engineers needed logs to trace one verification across APIs and provider responses.

The team used CloudWatch plus a third-party tool for search and retention across backend services. Account verification produced the most logs. The next quarter’s budget review created a three-week deadline for a cheaper path.

My manager asked me to replace the third-party tool for all backend logs. I began with low-risk services and moved account verification last. I had limited experience with Firehose, Glue, and Athena, so I learned while building.”

---

## 3. Service names used in the interview

These are clear practice labels, not proven internal names.

| Name | Job |
|---|---|
| `account-verification-service` | Run account and penny-drop checks |
| `backend-log-transformer` | Unpack and clean CloudWatch batches |
| `backend-log-stream` | Firehose delivery stream |
| `backend-log-lake` | Private S3 log bucket |
| `backend_logs` | Glue and Athena table |
| `backend-log-queries` | Athena workgroup |
| `backend-log-errors` | Failed-transform S3 prefix |

---

## 4. Numbers to remember

| Metric | Before | After | Change |
|---|---:|---:|---:|
| Monthly log volume | 600 GB | 600 GB | Same volume |
| Monthly logging spend | ₹125,000 | ₹46,250 | 63% lower |
| Standard query p50 | 52 seconds | 6 seconds | 88% lower |
| Standard query p95 | 118 seconds | 14 seconds | 88% lower |
| Standard query p99 | 180 seconds | 24 seconds | 86.7% lower |
| CloudWatch retention | 30 days | 14 days | Short live window |
| S3 retention | None | 365 days | Low-cost history |
| Saved investigations | Vendor searches | 12 SQL queries | Team-ready |
| Delivery time | Vendor-dependent | 2–5 minutes | Near-real-time |

The 63% headline comes from the PDF.

The 52-second baseline covered older investigations. The vendor indexed only fifteen days. Longer searches used CloudWatch Logs Insights across several log groups.

The detailed values are realistic practice values.

---

## 5. Thirty-second answer

“At Mewt, backend logs used an expensive third-party search tool. Account verification was the largest source. My manager gave me three weeks to lower cost without losing incident visibility.

I built a managed pipeline. CloudWatch sent batches through a Lambda transform and Firehose into date-and-service S3 paths. Glue described the data, and Athena ran saved SQL queries.

Monthly spend fell from ₹125,000 to ₹46,250, a 63% reduction. Standard query p99 fell from 180 seconds to 24 seconds. The main lesson was that replacing a vendor also means owning data safety, alarms, replay, and user tools.”

---

## 6. Sixty-second answer

“At Mewt, backend logs were important for tracing failures across services. Account verification was the largest source because one request touched our API, bank partners, and penny-drop providers. We used a third-party tool, but its indexed-log cost had reached about ₹93,000 monthly, on top of CloudWatch.

My manager asked me to build a cheaper path before the next quarter’s budget review. I compared Kinesis Data Streams with Firehose. Streams offered replay and more control, but needed shard and consumer work. Firehose gave managed buffering and S3 delivery, which fitted the deadline.

In 2022, Firehose could not unpack CloudWatch batches itself. I added a Python Lambda transform to decompress each batch, drop control records, remove unsafe fields, and produce line-delimited JSON. Firehose wrote compressed files into service, date, and hour paths in S3.

Glue held the schema. Athena used twelve saved queries. We ran both paths for five days, compared counts, then switched.

Monthly spend fell 63%, from ₹125,000 to ₹46,250. Query p99 moved from 180 seconds to 24 seconds. I delivered it in 19 days.”

---

## 7. Main STAR speech

### Situation

“In September 2022, Mewt used a third-party log tool for microservice search and longer retention.

Account verification generated many logs because one user flow could touch our API, a bank partner, and a penny-drop provider. We processed about 600 gigabytes monthly.

The total logging run-rate was around ₹125,000 per month. The vendor represented about ₹93,000 of that amount.

My manager wanted the cost reduced before the next quarter’s budget was fixed. We could not lose the ability to investigate production failures.”

### Task

“My manager asked me to replace the third-party tool for backend logs in three weeks. Account verification set the hardest data and query needs, but I rolled out low-risk services first.

I owned the technical comparison, prototype, pipeline, schema, saved queries, tests, rollout, and runbook. A senior engineer reviewed IAM and data fields. My manager approved the vendor cutover.

The success goals were clear: equal event coverage, common queries under fifteen seconds, no sensitive bank data in S3, and at least 50% lower monthly spend.”

### Action

“I began with the users, not the AWS services. I met the backend and support users and listed their twelve common investigations.

Examples included tracing one verification ID, counting failures by reason code, finding provider timeouts, and comparing p95 latency by service.

I compared Kinesis Data Streams with Kinesis Data Firehose. Streams gave longer replay and custom consumers. That was more control than this three-week project needed. Firehose handled buffering, scaling, retries, and S3 delivery for us.

I built a small development prototype first.

CloudWatch Logs used a subscription filter for structured verification events. In 2022, those events arrived as compressed CloudWatch batches. Native Firehose decompression came later.

The `backend-log-transformer` Lambda decompressed each batch, ignored `CONTROL_MESSAGE` records, and produced one newline-delimited JSON record per log event. It wrote `event_time` as UTC `yyyy-MM-dd HH:mm:ss.SSS`. It returned `env` and `service_key` as Firehose dynamic-partitioning keys. A field allowlist dropped unknown data.

The safe schema included event time, event ID, verification ID, service, step, outcome, reason code, provider, and latency. It excluded names, phone numbers, bank account numbers, document data, and full provider responses.

Firehose buffered the clean records and wrote gzip JSON into private S3 storage. The key used environment, service, UTC date, and hour.

```text
env=prod/service_key=account-verification/dt=2022-09-15/hour=10/
```

The first Athena query was still slow because my first S3 layout did not limit files well. I changed the layout from one broad date path to service, date, and hour partitions.

Glue stored the table schema. Athena partition projection computed `env`, `service_key`, `dt`, and `hour` from a `storage.location.template`. New hourly data needed no crawler or `MSCK REPAIR`. An Athena workgroup enforced an encrypted result location and a 2 GB per-query scan limit. I added twelve saved SQL queries with required time filters.

CloudWatch kept fourteen days for live debugging. S3 kept one year. Current alerts stayed in CloudWatch. Athena handled investigations and trend analysis after the Firehose buffer delay.

During the five-day parallel run, I checked delivery freshness and the error prefix each hour. After cutover, I added a formal fifteen-minute freshness alarm, transformation-failure alarms, and a pipeline-health dashboard during October. Firehose retried failed S3 delivery for up to 24 hours.

I started dual delivery for low-risk services on day 11 and added account verification on day 15. Each service ran on both systems for at least five days. I compared hourly counts by service, step, and outcome. The difference stayed under 0.1%, caused by duplicate delivery. Saved queries removed duplicates by event ID.

We also replayed ten recent incidents in both systems. After parity passed, my manager approved the switch. The monthly vendor plan ended on October 1.”

### Result

“The October run-rate was ₹46,250, compared with a volume-normalized August run-rate of ₹125,000.

That was a 63% reduction.

The p50 time for our twelve standard queries fell from 52 seconds to 6 seconds. P95 fell from 118 seconds to 14 seconds. P99 fell from 180 seconds to 24 seconds.

The pipeline handled about 600 gigabytes monthly. No critical investigation was lost during the cutover.

I delivered the production path in 19 calendar days.”

### Lessons learned

“First, start with investigation questions. A log lake without useful queries is only storage.

Second, a schema is also a security boundary. Unsafe fields should never enter it.

Third, partition design controls Athena speed and cost.

Fourth, vendor replacement includes alarms, access, replay, and training.”

---

## 8. Architecture

```mermaid
flowchart LR
    A[Backend services] --> B[CloudWatch Logs]
    B --> C[Subscription filter]
    C --> D[Firehose]
    D --> E[Transform Lambda]
    E --> D
    D --> F[(S3 log lake)]
    D --> G[(Error prefix)]
    F --> H[Glue table]
    H --> I[Athena workgroup]
    I --> J[Saved SQL]
```

### Why the Lambda existed

CloudWatch Logs sent gzip-compressed batches.

Each batch held a wrapper and many `logEvents`.

In 2022, Firehose lacked native CloudWatch decompression.

The Lambda unpacked and cleaned records before S3 delivery.

### Data flow

1. A backend service writes one structured JSON event.
2. CloudWatch groups events into compressed batches.
3. The subscription sends batches to Firehose.
4. Firehose invokes the transform Lambda.
5. Lambda returns clean JSON and dynamic partition keys.
6. Firehose buffers and compresses S3 objects.
7. Glue stores the schema and projection rules.
8. Athena runs SQL inside one workgroup.

---

## 9. Example schema

| Field | Type | Purpose |
|---|---|---|
| `event_time` | timestamp | Real event time |
| `event_id` | string | Duplicate handling |
| `verification_id` | string | Trace one verification |
| `service` | string | Producing service |
| `step` | string | Verification stage |
| `outcome` | string | Pass, fail, error, or review |
| `reason_code` | string | Safe fixed failure code |
| `provider` | string | Bank or check provider label |
| `latency_ms` | integer | Step duration |
| `correlation_id` | string | Cross-service trace |
| `env` | partition | Environment |
| `service_key` | partition | Service path |
| `dt` | partition | UTC arrival date |
| `hour` | partition | UTC arrival hour |

### Time detail

Firehose partition time used the oldest record’s approximate arrival time.

It could differ from `event_time` by several minutes.

Saved day queries widened `dt` by one day on each side.

That also covered the IST-to-UTC offset.

They then filtered precisely on `event_time`.

---

## 10. Cost model

### Old monthly run-rate

| Cost | Amount |
|---|---:|
| CloudWatch ingestion and storage | ₹32,000 |
| Vendor indexed logs and retention | ₹93,000 |
| **Total** | **₹125,000** |

### New monthly run-rate

| Cost | Amount |
|---|---:|
| CloudWatch ingestion and 14-day storage | ₹32,000 |
| Transform Lambda and Firehose | ₹5,750 |
| S3 storage and requests | ₹4,500 |
| Glue, Athena, and result storage | ₹3,000 |
| KMS and other requests | ₹1,000 |
| **Total** | **₹46,250** |

The ₹5,750 Firehose line includes about ₹1,000 for dynamic partitioning.

Reducing CloudWatch retention saved under ₹1,000 monthly.

Ingestion dominated that ₹32,000 line.

```text
(125000 - 46250) / 125000 × 100 = 63%
```

### What actually disappeared

CloudWatch ingestion stayed in both designs.

The main saving came from removing indexed vendor retention.

---

## 11. Query model

### Tail latency

```text
(180 - 24) / 180 × 100 = 86.7%
```

P99 measured the slowest one percent of standard investigations.

The resume uses p99 instead of the faster median.

### Saved query inputs

The twelve saved investigations required:

- an environment;
- a service;
- a start time;
- an end time;
- an optional verification ID;
- an optional outcome or reason code.

### Example

```sql
SELECT event_time, step, outcome, reason_code, latency_ms
FROM backend_logs
WHERE env = 'prod'
  AND service_key = 'account-verification'
  AND dt BETWEEN '2022-09-14' AND '2022-09-16'
  AND event_time BETWEEN TIMESTAMP '2022-09-15 00:00:00'
                     AND TIMESTAMP '2022-09-16 00:00:00'
  AND verification_id = 'verification-id'
ORDER BY event_time;
```

Support found the date from the case timestamp.

A missing date defaulted to the last seven days.

---

## 12. Reliability and security

### Reliability

| Risk | Control |
|---|---|
| S3 delivery fails | Firehose retries up to 24 hours |
| Delivery becomes stale | Alarm after 15 minutes |
| Transform fails | Three Lambda retries, then error prefix |
| Record arrives twice | Dedupe by `event_id` |
| Schema changes | Add optional columns only |
| Unknown field appears | Transform allowlist drops it |
| Small files slow Athena | Larger Firehose buffer |
| Bad record blocks conversion | Error prefix and replay runbook |
| KMS or IAM breaks | Freshness alarm and clear owner |

### Security

- The S3 bucket blocked public access.
- Firehose, S3, and Athena results used encryption.
- Bucket policy required TLS.
- Analysts used one limited Athena workgroup.
- Query results expired after seven days.
- CloudWatch kept only fourteen days.
- S3 logs expired after one year.
- Events excluded direct personal and bank data.
- CloudTrail recorded Athena API calls.
- S3 object-read events were enabled only for the log bucket.

---

## 13. Three-week plan

### Days 1–4

- Gather twelve required investigations.
- Compare Streams with Firehose.
- Define the safe schema.
- Build a small development path.

### Days 5–10

- Add Lambda transformation.
- Add S3 partition paths.
- Build Glue and Athena setup.
- Tune saved queries.

### Days 11–14

- Add IAM, encryption, retention, and manual health checks.
- Start dual delivery for low-risk services.
- Run a two-times-peak load test.
- Write replay and access runbooks.

### Days 15–19

- Add account verification to dual delivery.
- Compare event counts and investigations.
- Train eight users on saved queries.
- Cut over and watch delivery.

### October follow-up

- Added fifteen-minute freshness alarms.
- Added transform and error-prefix alarms.
- Added a CloudWatch pipeline-health dashboard.

The behavioral PDF says formal alarms came after deployment.

---

## 14. Trade-offs

| Choice | Benefit | Cost |
|---|---|---|
| Firehose over Data Streams | Managed delivery and less work | Shorter replay and buffer delay |
| S3 over search cluster | Low storage cost | No instant full-text search |
| Athena over OpenSearch | Pay per query | Not suited for live alerting |
| Gzip JSON over Parquet | Fast three-week delivery | More data scanned |
| Service/date/hour paths | Fast common searches | More partition planning |
| Transform allowlist | Safer, stable schema | New fields need planned changes |
| Fourteen-day CloudWatch | Fast recent debugging | Older data requires Athena |
| One-year S3 retention | Cheap history | Deletion needs partition work |

### Why not Parquet in the first release

Parquet could reduce Athena scans further.

In 2022, CloudWatch batches already needed transformation.

Adding Parquet also needed strict type handling and more tests.

Gzip JSON met the deadline and query goal.

Parquet became a valid next step.

---

## 15. Optional penny-drop behavioral story

The behavioral PDF also contains this account-verification story.

### Situation

“CloudWatch showed some users sending several penny-drop requests within seconds. Every request created another paid provider action.”

### Action

“I traced requests by session and found repeated button clicks. The ticket belonged to a newer intern, so I paired with them in late August. We added a DynamoDB conditional record keyed by merchant and account hash. The write succeeded only when no record existed, or its `expiresAt` value was already past. While a check was running or had succeeded, a repeat request returned the existing verification ID. A failed check released the record. A 24-hour TTL cleaned old records later.”

### Result

“Duplicate penny drops fell from about 900 weekly to fewer than 60. That saved about ₹8,000 monthly at our practice volume. The larger gains were fewer confused users and fewer support tickets.”

These are practice values. Do not repeat the older “thousands of dollars” claim.

### Technical correction

This is not a true leaky-bucket design.

It is a conditional idempotency record with business expiry.

The `expiresAt` check controls requests.

DynamoDB TTL only removes old records later.

---

## 16. Question bank

### Ownership and deadline

1. **What did your manager ask you to do?**  
   Replace the third-party search path for backend logs within three weeks.

2. **Why three weeks?**  
   The next quarter’s budget was being finalized.

3. **Was this full-time work?**  
   Yes. I was a full-time Software Engineer.

4. **How large was the tech team?**  
   Around 15 people, including interns.

5. **What did you own?**  
   Comparison, build, queries, testing, rollout, and runbook.

6. **Who approved the cutover?**  
   My manager, after five days of parallel checks.

7. **Who reviewed data access?**  
   A senior engineer reviewed fields, IAM, and retention.

8. **Had you used these services before?**  
   I had limited Firehose, Glue, and Athena experience.

9. **How did you learn quickly?**  
   AWS docs, a prototype, focused tests, and senior review.

### Architecture

10. **Walk through one log event.**  
    CloudWatch, Firehose, Lambda transform, S3, Glue, then Athena.

11. **Why does the diagram show Lambda inside Firehose?**  
    Firehose called Lambda for each CloudWatch batch transformation.

12. **Why was Lambda needed in 2022?**  
    Native Firehose CloudWatch decompression did not exist yet.

13. **What did Lambda do?**  
    Decompress, drop control records, allow fields, and emit JSON.

14. **Why Firehose over Data Streams?**  
    We needed managed S3 delivery under a short deadline.

15. **What did Streams offer?**  
    Longer replay, shards, and custom real-time consumers.

16. **Why S3?**  
    It gave low-cost durable log storage.

17. **What did Glue do?**  
    It stored the schema and partition-projection rules used by Athena.

18. **What did Athena do?**  
    It ran SQL directly against S3 data.

19. **Why not OpenSearch?**  
    It added always-on cost and more operations.

20. **Why not CloudWatch Logs Insights alone?**  
    Long retention and cross-service history cost more at our volume.

21. **Why gzip JSON?**  
    It met the deadline without strict Parquet conversion rules.

22. **Why not Parquet?**  
    We delayed its schema and conversion risk.

### Data and partitions

23. **What was the log volume?**  
    About 600 gigabytes each month.

24. **What fields did you keep?**  
    IDs, step, outcome, reason, provider, service, and timing.

25. **What fields did you drop?**  
    Names, phones, accounts, documents, and raw provider data.

26. **Why fixed reason codes?**  
    They were safer and easier to count than free text.

27. **How did you partition S3?**  
    Environment, service, UTC date, and hour.

28. **Why not partition by account?**  
    It would create too many small paths and files.

29. **What timestamp created partitions?**  
    The oldest record’s approximate Firehose arrival time.

30. **How did queries handle late records?**  
    They widened partitions, then filtered exact event time.

31. **What if support lacked a date?**  
    The query searched the last seven days.

32. **How did you handle schema changes?**  
    Add optional fields and keep old readers tolerant.

### Reliability

33. **Could Firehose lose data?**  
    Yes. Failed S3 delivery stops retrying after 24 hours.

34. **How did you act before that?**  
    I checked freshness hourly during cutover. A fifteen-minute alarm followed in October.

35. **What happened after transform failure?**  
    Firehose retried three times, then used the error prefix.

36. **How did you replay bad records?**  
    Fix the cause, test a sample, then replay small batches.

37. **Could records arrive twice?**  
    Yes. Saved queries deduplicated by event ID.

38. **How did you detect missing records?**  
    Parallel counts compared service, step, and outcome.

39. **What count gap was accepted?**  
    Under 0.1%, explained by duplicates.

40. **How did you prevent tiny files?**  
    Firehose buffered records before each S3 write.

### Security

41. **Why was verification logging risky?**  
    Raw provider data could contain financial or personal details.

42. **How did you prevent that?**  
    The transform used a strict field allowlist.

43. **Who could query Athena?**  
    Eight approved engineering and support users.

44. **How was S3 protected?**  
    Private access, encryption, TLS-only policy, and limited roles.

45. **How long did data stay?**  
    Fourteen days in CloudWatch and one year in S3.

46. **How were query results protected?**  
    Encrypted private storage with seven-day expiry.

47. **How did you audit access?**  
    CloudTrail covered Athena calls and S3 data events.

### Query performance

48. **Why did the first Athena query stay slow?**  
    The first S3 layout used partitions that were too broad.

49. **What changed?**  
    I added service, date, and hour paths.

50. **What was the final p50?**  
    Six seconds across twelve standard queries.

51. **What was the final p95?**  
    Fourteen seconds.

52. **What was the old p50?**  
    About 52 seconds. Older lookups used Logs Insights across several log groups.

53. **How did you stop costly scans?**  
    Required time filters and a 2 GB query limit.

54. **Was this real-time search?**  
    No. Firehose added a two-to-five-minute delivery delay.

55. **Where did live alerts stay?**  
    In CloudWatch metrics and alarms.

### Cost

56. **How did you calculate 63%?**  
    ₹125,000 fell to ₹46,250 at equal volume.

57. **What cost disappeared?**  
    ₹93,000 of indexed vendor logs and retention.

58. **What stayed?**  
    CloudWatch ingestion remained in both designs.

59. **Did you include engineering time?**  
    No. The 63% measured monthly service spend.

60. **Which new line cost most?**  
    Firehose and Lambda were the largest new line at ₹5,750.

61. **Was this a full-month result?**  
    October was compared with normalized August volume.

62. **Did the vendor overlap?**  
    Five dual-run days were excluded from steady run-rate.

### Delivery and behavior

63. **How did you finish in 19 days?**  
    Managed services, one shared schema, and staged service rollout.

64. **What did you cut?**  
    Parquet stayed outside the first release. A health dashboard followed in October.

65. **What was the largest risk?**  
    Losing logs during the vendor cutover.

66. **How did you reduce it?**  
    Five days of parallel delivery and replay tests.

67. **What failed during development?**  
    Broad partitions made the first Athena query slow.

68. **What did your manager say?**  
    Cost and query goals passed before the budget deadline.

69. **Who owned it afterward?**  
    The backend on-call rotation owned alarms and replay.

70. **How did four projects fit about six months?**  
    This followed onboarding. The SAM proposal came next in late September.

71. **What would you do next?**  
    Build freshness alarms with the prototype, then convert stable fields to Parquet.

72. **What was your key lesson?**  
    A cheap pipeline still needs safe, usable operations.

73. **Why did you leave after about six months?**  
    Use your real reason. Keep it short and neutral.

74. **How did the service enter each S3 prefix?**  
    Firehose dynamic partitioning used keys returned by the transform Lambda.

75. **How did Athena find each new hour?**  
    Partition projection calculated paths. No crawler ran in the query path.

76. **What was the old query p99?**  
    About 180 seconds across the twelve standard investigations.

77. **What was the new query p99?**  
    Twenty-four seconds.

78. **Why use p99 on the resume?**  
    It showed rare cross-service searches hidden by p50 and p95.

---

## 17. Sources

### User document

- Behavioral PDF, pages 11–14, 23–26, and 51–53: `/Users/nvchinta/.kiro/crew/uploads/118ab7473f7c40299dcba14c5d12a86d_Amazon_behavioural_dj.pdf`

### AWS

- [CloudWatch Logs subscription filters](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/SubscriptionFilters.html)
- [Firehose with CloudWatch Logs](https://docs.aws.amazon.com/firehose/latest/dev/writing-with-cloudwatch-logs.html)
- [Firehose delivery behavior](https://docs.aws.amazon.com/firehose/latest/dev/basic-deliver.html)
- [Firehose retry behavior](https://docs.aws.amazon.com/firehose/latest/dev/retry.html)
- [Firehose dynamic partitioning](https://docs.aws.amazon.com/firehose/latest/dev/dynamic-partitioning.html)
- [AWS Glue Data Catalog](https://docs.aws.amazon.com/glue/latest/dg/catalog-and-crawler.html)
- [Athena partition projection](https://docs.aws.amazon.com/athena/latest/ug/partition-projection.html)
- [Amazon Athena overview](https://docs.aws.amazon.com/athena/latest/ug/what-is.html)
- [Athena workgroup controls](https://docs.aws.amazon.com/athena/latest/ug/workgroups-manage-queries-control-costs.html)
- [S3 security best practices](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html)

AWS renamed Kinesis Data Firehose during 2024.

Public and AWS source text was rephrased.