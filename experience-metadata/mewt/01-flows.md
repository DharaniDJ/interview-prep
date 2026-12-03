# SuperPe (Mewt): project flows

Every item below is [prep] unless marked. No internal code, docs or tickets exist for this job, so nothing here is verified against company systems. Service names are interview labels, not real names. [prep]

---

# Project 1: Bank Statements microservice

## What and why
- A service that builds downloadable PDF statements from normalized bank transactions. [prep]
- Four repeated ticket groups: slow generation, tables cut across pages, misaligned columns, missing Unicode characters (names, currency symbols). [prep] (prep says the PDF covers the PDF-library story)
- Stated by you: you "resolved the top 4 user-reported defects" in the Bank Statements microservice. [you said] The four defect types, causes and fixes are made up for you. [prep]

## Your part
- Grouped tickets, profiled the PDF path, prototyped libraries, rewrote the renderer, built 32 fixtures, rolled out behind a flag, monitored. Two sprints. [prep]
- Worked with one support lead, one senior backend engineer, one product manager. [prep]

## Architecture

| Component | Job | Basis |
|---|---|---|
| Mobile app | Sends account, start date, end date | [prep] |
| API Gateway | Entry point | [prep] |
| `bank-statement-service` (Lambda, Python 3.9) | Access check, fetch rows, validate, render | [prep] |
| Bank adapter / bank-partner integration API | Returns normalized posted transactions | [prep] |
| HTML template plus XHTML2PDF | Renders PDF | [prep] (library: prep says PDF) |
| S3 private bucket | Stores PDF; link expires in 15 minutes; objects expire after 7 days | [prep] |
| CloudWatch | Logs with request IDs and timings | [prep] |
| Feature flag (account-ID hash) | Traffic split 10%, 50%, 100% | [prep] |

```text
App -> API Gateway -> Statement Lambda -> access check -> bank adapter
    -> normalized rows -> validate (dates, order, totals) -> HTML template (escaped)
    -> XHTML2PDF -> private S3 -> short-lived link -> App
Statement Lambda -> CloudWatch (request IDs, timings)
```

## Flow A: statement download (end to end)
1. App sends account ID, start date, end date to API Gateway. In: IDs and dates. [prep]
2. Lambda checks business membership and account ownership; it never trusts a client-supplied S3 key. Out on failure: 4xx. [prep]
3. Bank adapter returns normalized posted transactions (pending entries follow the product rule for posted entries; user periods use IST; source timestamps normalized first). [prep]
4. Service checks date range, ordering, and that credits, debits and balances match the normalized input. A mismatch is raised with the bank partner; the service never edits a balance. [prep]
5. Template builds a stable table; every bank and user text field is HTML-escaped; header rows repeat per page; page-break rules on table groups; fixed column widths with wrapping; embedded Unicode fallback font. [prep]
6. XHTML2PDF renders the PDF. [prep]
7. PDF written to private S3. Out: link valid 15 minutes. [prep]
8. Logs hold request IDs and timings, never statement rows. [prep]

Error and retry notes: no retry design is described for the bank adapter. Not found. Empty statements, reversals, refunds and empty descriptions are test cases, not documented runtime branches. [prep]

## Flow B: the old path (before)
1. Build a Pandas DataFrame from rows. 2. Style it. 3. Render with Matplotlib's PDF backend. [prep]
- Cold start: the Pandas import dominated. Warm: DataFrame build and styling dominated. Every request still built and styled a new DataFrame. [prep]

## Flow C: debugging and root-cause work
1. Group tickets by symptom; get request times, account shapes and screenshots from support. 2. Match request IDs to CloudWatch logs. 3. Recreate each case with sanitized data (no customer data locally). 4. Time import, data shaping, templating and rendering separately; bank source time stayed stable. [prep]

## Flow D: release
1. First version shipped to everyone without a second reviewer; it was faster but complex multi-page statements broke. 2. Manager and a senior engineer showed the failures. 3. You rolled back. 4. Built the 32-file set, fixed page breaks, widths, fonts. 5. Second release reviewed by the senior engineer; flag moved internal accounts, 10%, 50%, all. 6. Old Pandas-and-Matplotlib path kept behind the flag one week. [prep]

## Data model
- No tables are stored. The service uses normalized rows in memory and writes a PDF to S3. [prep]
- Statement parameters: account, start date, end date. [prep]

## Integrations and APIs
- Inbound: one statement endpoint through API Gateway (route and payload not named). Not found.
- Outbound: bank-partner integration API (partner not named). Not found. Auth: business and account ownership check; S3 key generated server-side. [prep]

## The four defects

| Defect | Symptom | Cause | Fix | Basis |
|---|---|---|---|---|
| Slow PDF | Waited several seconds | Pandas loaded for simple table work | HTML plus XHTML2PDF | [prep] |
| Cut tables | Rows split or lost at page edges | No page-break rules | Repeated headers, controlled breaks | [prep] |
| Bad alignment | Columns moved on large statements | Widths followed text | Stable widths, wrapping | [prep] |
| Missing text | Blank names or symbols | Default font lacked glyphs | Embedded Unicode fallback font | [prep] |

## Numbers

| Number | Value | How measured | Basis |
|---|---|---|---|
| PDF speed gain | 40% | (8.0-4.8)/8.0 = 40% on p99; same 40% on p95 and median | [prep]; the 40% and "100 ms to 60 ms" are what the prep says the PDF states; the seconds are practice |
| p99 | 8.0 to 4.8 s | Warm-request duration, CloudWatch | [prep] practice |
| p95 | 5.0 to 3.0 s | Same | [prep] practice |
| Median | 2.5 to 1.5 s | Same | [prep] practice |
| Weekly tickets | 18 to 5 (72%) | Four weeks before vs after, same ticket tags | [prep] practice |
| Test set | 32 files, 6 bank formats (before: 6 simple files) | Sanitized golden files | [prep] practice |
| Daily volume | about 3,000 on weekdays, month-end peaks | Not stated how measured | [prep] practice |
| Repeat defects | 0 in four weeks | Ticket tags | [prep] practice |

The prep notes raw ticket counts can move with traffic; a better measure is tickets per 10,000 downloads. [prep]

## Decisions and trade-offs

| Option | Pro | Con | Decision | Basis |
|---|---|---|---|---|
| Pandas | Easy shaping | Heavy for PDF work | Removed from request path | [prep] |
| WeasyPrint | Strong CSS | Slower on 1,000-row tests; native libraries | Rejected | [prep] |
| Python PDFKit | Familiar | Needs `wkhtmltopdf` binary | Rejected | [prep] |
| XHTML2PDF | Python fit, enough layout control | Limited modern CSS | Chosen | [prep] |
| PyPDF2 | Edits existing PDFs | Poor HTML table rendering | Not chosen | [prep] |

Conflict: the prep says your PDF names both XHTML2PDF and PyPDF2; the prep chose XHTML2PDF. [prep]

## Failure handling and security
- Escape all text before HTML; private S3; links expire in 15 minutes; objects 7 days; logs hold request IDs only; sanitized fixtures; access logs for review. [prep]

## Testing
- Unit: date validation, ordering, empty statements, negative and reversed transactions, Unicode escaping, column widths, header repetition. Golden files (32). Performance: p50, p95, p99, cold start, memory, size, 1/100/500/1,000 rows. Text, totals, page count, headers and labels are checked; a small visual review. [prep]

## Deployment and CI/CD
- Feature flag by account-ID hash: internal, 10%, 50%, 100%; watch p95, p99, errors, memory, PDF size, ticket tags; old path one week. [prep] CI tool for this project is not stated. Not found.

## Lessons
- Faster output is useless if real documents break; test real document shapes; act on critical feedback quickly; choose libraries on speed, quality and operating cost. [prep]
- Behavior question: "critical feedback" story is the first-release rollback. [prep]

---

# Project 2: Onboarding microservice (SNS/SQS credit checks)

## What and why
- Before: the registration API called an external credit service before continuing. A slow call raised API time; a vendor timeout returned an error and users repeated the form. [prep] (prep says the PDF supports the credit-check design, the SNS/SQS choice, 200 to 100 ms and 10 to 6 minutes)
- After: API saves the profile with `PENDING` credit status, publishes `CreditCheckRequested`, returns `202 Accepted`. A worker finishes the check. [prep]
- Stated by you: you "pioneered publish-subscribe architecture using AWS SNS/SQS" and the API response time fell 50%. [you said] The 200% conversion and 80% CAC parts of your bullet are not supported; the prep dropped them. [prep]

## Your part
- Backend event flow, worker, tests, monitoring, API-time result, failure isolation. Others owned mobile screens, product steps, copy, acquisition. Project team: two backend engineers, one mobile engineer, a senior engineer, a product manager, a growth owner ("realistic practice details"). [prep]
- A backend teammate wanted to keep the call synchronous; you measured and built a proof of concept. [prep]

## Architecture

| Component | Job | Basis |
|---|---|---|
| `onboarding-service` (API Gateway plus Lambda) | Validate, save profile, publish event, return 202 | [prep] |
| `onboarding-events` SNS topic | Fan-out; only `onboarding-service` may publish | [prep] |
| `credit-check-requests` SQS standard queue | Durable work for the credit worker | [prep] |
| Analytics queue | Second consumer of the same event | [prep] |
| `credit-check-worker` (Lambda, Python 3.9) | Calls external credit service; updates status | [prep] |
| `credit-check-dlq` | Messages after five failed attempts | [prep] |
| DynamoDB | Merchant profile; idempotency records; `publishPending` sparse index | [prep] |
| `notification-service` | Status notification | [prep] |

```text
App -> Onboarding API -> save profile (PENDING, publishPending=true)
                      -> SNS onboarding-events -> 202 to app
SNS -> SQS credit-check-requests -> credit worker -> credit service
                                -> DynamoDB status (ACTIVE / FAILED) -> notification
SNS -> SQS analytics queue -> analytics consumer
SQS credit queue --5 failures--> DLQ
Repair job (every 2 min) -> republish records with publishPending still set
```

## Flow A: registration with async credit check
1. Sync part: authentication, request validation, consent saved before the credit request, profile saved with `PENDING`. [prep]
2. API sets `publishPending`, publishes `CreditCheckRequested` to SNS, sets `publishedAt` and clears `publishPending` only after SNS confirms. Returns `202 Accepted`. [prep]
3. SNS delivers to `credit-check-requests` (raw message delivery on, so the worker parses the event directly). [prep]
4. Worker reads one message at a time (batch size 1), conditionally claims the event ID in DynamoDB, calls the credit service, writes the final status. [prep]
5. Version check: the worker compares the onboarding record version to drop stale results. [prep]
6. State changes `CREDIT_CHECK_PENDING` to `ACTIVE` or `CREDIT_CHECK_FAILED`; a notification is sent with the event ID as a stable key. [prep]
7. Mobile app shows a pending state; credit-based actions stay locked until `ACTIVE`. [prep]

## Flow B: failure and retry
- Vendor down: retry about every 90 seconds, up to five attempts, then DLQ; redrive in small batches after fix and a one-message test. [prep]
- Duplicate delivery (standard queue is at-least-once): conditional write on the event ID makes it safe. If the claim succeeded but the vendor failed, the record stays retryable until the final status write. [prep]
- Publish lost after DB save: repair job republishes after 2 minutes using the original `eventId` (sparse index on `publishPending`, no table scan). It does not republish healthy retries or dead-lettered events. [prep]
- Alarms: oldest queue message older than 5 minutes; any message in the DLQ. [prep]
- Not built: a transactional outbox. Prep says it would replace the repair job today. [prep]

## Flow C: rollout
- Backend path to 10% of new registrations, then 50%, then all; compared API time, total completion time, worker errors, queue age, activation. Rollback: route new registrations through the old synchronous path. [prep]

## Data model

| Item | Fields / settings | Basis |
|---|---|---|
| Event `CreditCheckRequested` | `eventVersion` (1), `eventId`, `eventType`, `occurredAt`, `applicationId`, `merchantRef`, `correlationId`; under 1 KB; IDs only, no personal or credit data | [prep] |
| Merchant profile state | `REGISTERED`, `CREDIT_CHECK_PENDING`, `ACTIVE`, `CREDIT_CHECK_FAILED`; `publishedAt`; `publishPending`; record version | [prep] |
| Idempotency record | Event ID claimed by DynamoDB conditional write | [prep] |
| Queue settings | Lambda timeout 15 s; visibility 90 s; retention 4 days; DLQ retention 14 days; max 5 receives | [prep] |

## Integrations and APIs
- Outbound: external credit service (vendor not named; about 100 ms per call). Not found. Credentials in a managed secret store. [prep]
- Inbound: onboarding registration API returning `202`. Route and payload are not named. Not found.
- Auth and security: topic accepts publishes only from `onboarding-service`; queue accepts sends only from the topic; worker role reads only needed records; SSE on queue and topic; masked mobile numbers in logs; limited DLQ access. [prep]

## Numbers

| Number | Value | How measured | Basis |
|---|---|---|---|
| API average | 200 to 100 ms (50%) | Existing path measured; credit call about 100 ms of the 200 ms | [prep] prep says PDF; the split is practice |
| API p95 | 480 to 240 ms | CloudWatch percentile | [prep] practice |
| API p99 | 900 to 450 ms | Successful registrations only; vendor timeouts tracked separately | [prep] practice |
| Full onboarding time | 10 to 6 min (40%) | Registration start to onboarding complete | [prep] prep says PDF; the four-minute gain includes mobile changes and fewer restarts |
| Install-to-activation | 8% to 12% (50%) | Matched four-week periods, not an A/B test | [prep] practice, team metric |
| Cost per install | about 30 INR, unchanged | | [prep] practice |
| CAC | 375 to 250 INR (33%) | 30 / 0.08 and 30 / 0.12 | [prep] practice, team metric |
| Daily registrations | a few hundred, spikes after campaigns | | [prep] practice |

Prep note: do not link backend speed to pre-install conversion; the 200% and 80% claims are kept off the resume. [prep]

## Decisions and trade-offs

| Choice | Why | Cost | Basis |
|---|---|---|---|
| SNS plus SQS (not SQS only) | Analytics consumed the same event at launch; notifications next | More resources | [prep] |
| Standard queue (not FIFO) | Throughput; duplicates handled in code | Duplicates, loose ordering | [prep] |
| Not Kafka | No long replay or partitions needed | | [prep] |
| Not Step Functions | One independent credit job | | [prep] |
| Repair job (not outbox) | Fits first release | Brief lost-event window | [prep] |
| Lambda worker | Managed scaling | Runtime limits | [prep] |
| Async credit check | Fast, failure-isolated | Pending state, repair logic | [prep] |

## Testing
- Same event delivered twice gives one result. Vendor outage stub times out while SQS keeps work. Failed publish checked against the repair job. Monitor average, p95, p99, completion time, queue age, failures. One correlation ID joins API, event, worker and vendor logs. [prep]

## Deployment and CI/CD
- Staged rollout 10%, 50%, 100%. CI tool for this project is not stated. Not found. (SAM came later, Project 4.)

## Lessons
- A fast API is not a finished workflow; async needs visible state; duplicates are normal; data and a prototype settle technical disagreements. [prep]

---

# Project 3: Account Verification log pipeline

## What and why
- Backend logs went to CloudWatch plus a third-party search tool (vendor name unknown). Account verification produced the most logs: one request touched the API, bank partners and penny-drop providers. [prep]
- Goal: replace the vendor for backend logs in three weeks without losing incident visibility. Success goals: equal event coverage, common queries under 15 seconds, no sensitive bank data in S3, at least 50% lower monthly spend. [prep]
- Stated by you: you "architected an in-house log ingestion pipeline (CloudWatch, Kinesis Firehose, S3, Glue, Athena)" replacing a costly third-party solution, 63% lower AWS logging costs, queries in seconds, under 3 weeks. [you said] The prep says the PDF supports the three-week deadline, the AWS service chain, the service comparison, 63% and second-based queries. [prep]
- The prep says the PDF calls this an early team problem, and the prep moved it to September 2022 for timeline consistency. [prep]

## Your part
- Technical comparison, prototype, pipeline, schema, saved queries, tests, rollout, runbook. A senior engineer reviewed IAM and fields; your manager approved cutover. You had limited Firehose, Glue and Athena experience. [prep]

## Architecture

| Component | Job | Basis |
|---|---|---|
| Backend services | Write one structured JSON event per step | [prep] |
| CloudWatch Logs plus subscription filter | Batches compressed gzip events to Firehose | [prep]; [public] gzip batches (AWS doc) |
| `backend-log-stream` (Firehose) | Buffers, invokes transform, writes to S3 | [prep] |
| `backend-log-transformer` (Lambda) | Decompress, drop `CONTROL_MESSAGE`, field allowlist, emit newline JSON, return partition keys | [prep] |
| `backend-log-lake` (S3) | Private, encrypted, TLS-only, gzip JSON | [prep] |
| `backend-log-errors` | Failed-transform prefix | [prep] |
| Glue table `backend_logs` | Schema plus partition projection | [prep] |
| Athena workgroup `backend-log-queries` | 2 GB per-query scan limit; encrypted results, 7-day expiry | [prep] |

```text
Service -> CloudWatch Logs -> subscription filter -> Firehose -> transform Lambda -> Firehose
        -> S3 env=/service_key=/dt=/hour=/ (gzip JSON) -> Glue table -> Athena (12 saved queries)
Transform failure (3 Lambda retries) -> error prefix
```

## Flow A: one log event
1. Service writes a structured JSON verification event. 2. CloudWatch groups events into compressed batches. 3. Subscription filter sends batches to Firehose. 4. Firehose invokes the transform Lambda. 5. Lambda decompresses, drops control records, keeps only allowlisted fields, writes `event_time` as UTC `yyyy-MM-dd HH:mm:ss.SSS`, returns `env` and `service_key` partition keys. 6. Firehose buffers and writes gzip JSON to `env=prod/service_key=account-verification/dt=2022-09-15/hour=10/`. 7. Glue defines the table; Athena partition projection computes the partitions, so no crawler or `MSCK REPAIR`. 8. Users run the twelve saved queries with required time filters. [prep]

Why a Lambda: the prep says native Firehose decompression of CloudWatch Logs did not exist in 2022. [public] A public AWS announcement of that feature is dated December 2023, so the claim is consistent. Dynamic partitioning is described by the prep as available in 2022; I did not verify its launch date.

## Flow B: partition time and late records
- Firehose partition time uses the oldest record's approximate arrival time and can differ from `event_time` by minutes. Saved day queries widen `dt` by one day on each side (also covers IST to UTC), then filter on `event_time`. Missing date defaults to the last seven days. [prep]

## Flow C: cutover
1. Day 11: dual delivery starts for low-risk services; day 15: account verification added. Each service ran both paths at least five days. 2. Hourly counts compared by service, step, outcome; difference under 0.1% (duplicates). Saved queries dedupe by `event_id`. 3. Ten recent incidents replayed on both systems. 4. Manager approved; vendor plan ended Oct 1. 5. October follow-up: 15-minute freshness alarm, transform and error-prefix alarms, health dashboard. [prep]

## Flow D: failure and replay
- Firehose retries failed S3 delivery up to 24 hours. [prep]; [public] Firehose retry doc is cited by the prep.
- Transform failure: three Lambda retries, then error prefix; fix cause, test a sample, replay small batches. Duplicates: saved queries dedupe. Unknown field: allowlist drops it. Schema changes: add optional columns only. [prep]
- Live alerts stay in CloudWatch metrics and alarms; Athena is for investigations. Delivery delay 2 to 5 minutes, so it is interactive, not real time. [prep]

## Data model

| Field | Type | Purpose | Basis |
|---|---|---|---|
| `event_time` | timestamp | Event time | [prep] |
| `event_id` | string | Dedupe | [prep] |
| `verification_id` | string | Trace one verification | [prep] |
| `service`, `step`, `outcome`, `reason_code`, `provider` | string | Filtering; fixed reason codes, no free text | [prep] |
| `latency_ms` | integer | Step duration | [prep] |
| `correlation_id` | string | Cross-service trace | [prep] |
| `env`, `service_key`, `dt`, `hour` | partition | S3 layout | [prep] |

Excluded: names, phone numbers, bank account numbers, document data, full provider responses. [prep]

## Integrations and security
- AWS only: CloudWatch, Firehose, Lambda, S3, Glue, Athena, KMS, CloudTrail. Eight approved users on one Athena workgroup. Public access blocked; encryption; TLS-only bucket policy; CloudWatch 14 days, S3 365 days; CloudTrail on Athena calls; S3 data events on the log bucket only. [prep]

## Numbers

| Number | Value | How measured | Basis |
|---|---|---|---|
| Build time | 19 calendar days | Production path; vendor cutover Oct 1 | [prep] practice; "under three weeks": prep says PDF |
| Volume | about 600 GB per month | | [prep] practice |
| Spend | 125,000 to 46,250 INR (63%) | October run-rate vs volume-normalized August; five dual-run days excluded; engineering time excluded | [prep] practice; 63%: prep says PDF |
| Old cost split | CloudWatch 32,000 plus vendor 93,000 INR | | [prep] practice |
| New cost split | CloudWatch 32,000; Lambda and Firehose 5,750; S3 4,500; Glue/Athena/results 3,000; KMS and other 1,000 | | [prep] practice |
| Query p50 / p95 / p99 | 52 to 6 s; 118 to 14 s; 180 to 24 s | Twelve standard investigations; old values from older lookups using Logs Insights | [prep] practice |
| Retention | CloudWatch 30 to 14 days; S3 none to 365 days | | [prep] practice |
| Count gap | under 0.1% | Hourly parallel counts | [prep] practice |

Prep note: the saving came from removing indexed vendor retention; CloudWatch ingestion stayed in both designs. [prep]

## Decisions and trade-offs

| Choice | Pro | Con | Basis |
|---|---|---|---|
| Firehose over Data Streams | Managed delivery | Short replay, buffer delay | [prep] |
| S3 plus Athena over OpenSearch | Low storage cost, pay per query | No instant full-text search, not for live alerts | [prep] |
| Gzip JSON over Parquet | Met deadline | More data scanned; Parquet is next step | [prep] |
| Service/date/hour partitions | Fast common searches | Partition planning; first broad layout was slow | [prep] |
| Allowlist transform | Safe stable schema | New fields need planned change | [prep] |

## Testing
- Dev prototype first; two-times-peak load test; five-day parallel run; ten incident replays; eight users trained on saved queries. [prep]

## Deployment and CI/CD
- Before SAM, deployed with a handwritten CloudFormation template and a script (this repeated YAML helped the SAM case). [prep]

## Three-week plan (prep)
- Days 1-4: gather twelve investigations, compare Streams vs Firehose, define schema, small dev path. Days 5-10: Lambda, partitions, Glue/Athena, tune queries. Days 11-14: IAM, encryption, retention, health checks, dual delivery for low-risk services, load test, runbooks. Days 15-19: add account verification, compare, train, cut over. [prep]

## Lessons
- Start with investigation questions; a schema is a security boundary; partition design drives Athena speed and cost; replacing a vendor means owning alarms, access, replay and training. [prep]

## Optional story inside this project: penny-drop duplicates
- Situation: users sent several penny-drop requests within seconds; each created a paid provider action. [prep] (prep says PDF)
- Action: traced by session, found repeated button clicks; paired with a newer intern in late August; DynamoDB conditional record keyed by merchant and account hash; write succeeds only if no record or `expiresAt` already past; repeat request returns existing verification ID; failed check releases the record; 24-hour TTL cleans old records later. [prep]
- Result: duplicates about 900 per week to under 60; about 8,000 INR per month saved. [prep] practice
- Correction: the PDF calls it a leaky bucket; the prep says the behavior is an idempotency lock, and the older "thousands of dollars" claim should not be repeated. [prep]

---

# Project 4: Backend monorepo with AWS SAM

## What and why
- The backend monorepo held seven Python Lambda services, each with different scripts, role steps, environment files and console checks. About twelve manual steps; a fresh environment took about 75 minutes; a new engineer needed about eight hours to the first successful test call. [prep]
- Stated by you: you "initiated AWS SAM for serverless IaC", provisioning down by over 50%, deployment standardized across the backend monorepo. [you said] Everything about the seven services, the pilot and the measurements is practice. The prep says the PDF does not cover this work. [prep]

## Your part
- Proposed it to a senior engineer and your manager after the logging pipeline exposed the pattern; approved as one pilot on `account-verification-service`; you migrated three services in total; two owners migrated theirs with your template and checklist; five of seven moved before you left. A short demo and a six-page setup guide. [prep]

## Architecture

| Component | Job | Basis |
|---|---|---|
| `template.yaml` and `samconfig.toml` per service (`dev` and `prod` config envs) | Functions, API events, policies, explicit log groups, alarms, parameters | [prep] |
| Root Makefile | Wraps validate, build, test, deploy; stack name `dev-$(ALIAS)-$(SERVICE)` | [prep] |
| Separate CloudFormation stack per service | Smaller blast radius | [prep] |
| SSM Parameter Store | Cross-service values and stage names (instead of stack exports) | [prep] |
| Secrets Manager | Runtime secrets; never in templates | [prep] |
| GitHub Actions with OIDC | Path-filtered validate and test; short-lived roles | [prep] |
| Permission boundary | On roles created in dev stacks | [prep] |
| Platform stack | Owns shared custom domain; cutover switches one base-path mapping | [prep] |

```text
PR -> changed paths -> sam validate + cfn-lint -> sam build -> pytest
   -> dev deploy (OIDC role) -> integration test (one authenticated API call)
   -> prod change set -> senior approval -> prod deploy -> alarm check
Stateful resources (existing DynamoDB tables, S3 buckets) stay outside stacks; passed as parameters.
```

Seven services (prep labels): bank-statement, onboarding, account-verification, merchant-profile, notification, payments, bank-integration. Five moved to SAM; payments and bank-integration stayed on the old path because they own stateful resources. The credit-check worker lives in the onboarding stack; the log transformer in the account-verification stack. [prep]

## Flow A: developer setup after SAM
1. Clone, install one tool set. 2. Choose service and stage. 3. `sam validate` and standalone `cfn-lint`. 4. `sam build`. 5. `pytest`. 6. `sam deploy --config-env dev` using a limited role. 7. Make one authenticated API call. [prep]
- `sam local invoke` and `sam local start-api` for fast checks; real dev stacks still test IAM, API Gateway and event sources. [prep]; [public] SAM local docs cited by the prep.

## Flow B: production deploy
1. Pipeline (not a laptop) builds and creates a CloudFormation change set. 2. A senior engineer reviews. 3. A replacement of a table or bucket stops the release. 4. Deploy. 5. Alarm check. Rollback: CloudFormation rolls back a failed update; pipeline can redeploy the last known artifact. [prep]

## Flow C: live function migration
1. Stateless functions are recreated, not imported: new functions with generated names and a new API stage. 2. Move one base-path mapping from old stage to new. 3. Watch errors one week, then remove old functions. 4. Switching the mapping back is the rollback. [prep]
- Stateful resources: existing tables and buckets passed in by parameter. Import into plain CloudFormation (not SAM) is a later project. [prep]

## Flow D: environments
- Dev: personal stacks named `dev-<alias>-<service>`, limited deploy role, permission boundary, short log retention, test data, cleanup after 14 idle days by a scheduled job. Prod: pipeline-only role, reviewed change set, longer retention. [prep]

## Data model and config
- Parameters: `Stage`, `VerificationTableName`, `PermissionsBoundaryArn` (example template). Globals: runtime python3.9, timeout 15, tracing active, permission boundary, `STAGE` env var; API default authorizer AWS_IAM. [prep]
- Repo layout: `backend/` with `Makefile`, `shared/python/`, `services/<name>/{template.yaml, samconfig.toml, requirements.txt, src/, tests/}`, `events/`, `scripts/`, `docs/`. [prep]
- The example template is labeled "practice design, not company code". [prep]

## Numbers

| Number | Value | How measured | Basis |
|---|---|---|---|
| Provisioning | 75 to 30 min (60%) | Median; deploy shared parameters plus five service stacks in order, stop when all smoke tests pass; each stack about 4 to 6 min | [prep] practice |
| Worst observed | 105 to 38 min | Maximum | [prep] practice |
| Fresh setup | 8 to 3 h (62.5%) | Clean clone through first successful API call | [prep] practice |
| Manual steps | 12 to 4 (about 67%) | | [prep] practice |
| Services on SAM | 0 to 5 of 7 | | [prep] practice |
| Data points | 3 old (2 timed rebuilds, 1 from a joiner's setup notes); 5 timed new (2 interns, 2 engineers, 1 clean rebuild) | | [prep] practice |
| Drift | no claim (one month of data) | | [prep] |

The prep gives no p99 for SAM: eight data points (three old plus five new) cannot support a stable tail percentile. [prep]

## Decisions and trade-offs

| Option | Pro | Con | Decision | Basis |
|---|---|---|---|---|
| Raw CloudFormation | Full control | More serverless YAML | SAM instead | [prep] |
| AWS SAM | Short serverless syntax, local tools | AWS-specific | Chosen | [prep] |
| AWS CDK | Code constructs | More abstraction and learning | Not in 2022 | [prep] |
| Terraform | Broad providers | Another state and tool | Not chosen | [prep] |
| Serverless Framework | Fast | Plugins and dependency | Not chosen | [prep] |
| One stack vs per-service stacks | Per-service limits blast radius | Cross-service values via parameters; dependency order | Per-service | [prep] |

## Failure handling
- Local test missed an IAM permission in the pilot; real dev integration became a required step. Change-set review blocks stateful replacement. Stack drift checked; console edits stopped. [prep]

## Testing
- `sam validate`, `cfn-lint`, change-set replacement check, `pytest` per changed service, integration test on a real endpoint, rollback test on a failed dev update, CI deploys dev with each required stage value. [prep]

## Deployment and CI/CD
- GitHub Actions with OIDC short-lived roles; path filters for changed services; production by pipeline with approval. [prep]

## Lessons
- IaC must replace hidden steps; stateful resources need a separate plan; local emulation cannot prove IAM; a small pilot earns trust. Next time: temporary pull-request stacks and policy checks earlier. [prep]
