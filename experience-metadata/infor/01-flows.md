# Infor: Flows, architecture and details per project

Label every item: [you said] = you stated it in chat. [prep] = in the prep docs, not confirmed by you (service names, class names, numbers are plausible models, marked "made up" in the prep). [public] = from a public doc (see 03-sources.md).

What you actually said about each project (the only [you said] facts) is the resume bullet text in 00-overview.md section 5. All detail below is [prep] unless a row says otherwise. Tool behavior rows marked [public] come from official docs.

---

# Project 1: Spring Cloud microservices and the Kafka transactional outbox (Feb-May 2022)

## 1.1 What and why

| Item | Detail | Label |
|---|---|---|
| What | A shared Spring Boot library ("starter", name made up: `wfm-outbox-starter`) that saves an event row in the same database transaction as the business change. A relay sends it to Kafka. Consumers skip duplicates. | [prep] |
| Why | Saving to the database and sending to Kafka are two separate writes. If Kafka is down or the service crashes between them, the change is saved but the event is lost. Sending before commit can send an event for a change that later rolls back. | [prep]; the dual-write problem is [public] (microservices.io) |
| Business reason | An approved shift change must reach: core schedule, a notification, a Fair Workweek compliance record, and sometimes payroll. A lost event means a person not told, consent not recorded, or premium pay missed. | [prep]; the laws are [public] |
| Your part | Outbox starter (table, relay, publish logic), idempotent consumer helper, notification consumer, gateway routes and config for the billboard and notification services, outage drill scripts and count check, outbox runbook. You proposed the backlog-age and dead-letter alerts. | [prep] (all [CONFIRM]) |
| Others | Senior engineer: overall design and topics. Teammates: the other services. Platform team: Kafka, Eureka, Config Server, Gateway runtime. | [prep] |
| Safe wording | "A senior engineer led the overall design. I owned the reliable-events part." Never "I architected it." | [prep] |

## 1.2 Architecture: components

| Component (names made up) | Owner | Job |
|---|---|---|
| `shift-billboard-service` | Teammates | Open shifts, pickup/swap requests, approvals. Publishes 5 event types: OpenShiftPosted, ShiftPickupRequested, ShiftSwapRequested, ShiftChangeApproved, ShiftChangeCancelled |
| `schedule-sync-service` | Teammates | Consumes ShiftChangeApproved/Cancelled; calls the WFM core schedule API; publishes ScheduleSynced, ScheduleSyncFailed |
| `notification-service` | You (consumer) | Consumes all 5 billboard types plus ScheduleSyncFailed; sends push and email |
| `compliance-service` | Teammates | Consumes swap requested, approved, cancelled; keeps an append-only consent log and a current-state table; publishes PremiumPayFlagged |
| `payroll-sync-service` | Teammates | Consumes PremiumPayFlagged; adds a premium-pay line to the WFM timecard through an internal WFM API. Payroll reads it in the bullet 3 timecards export, as its own pay code |
| `wfm-outbox-starter` | You | Auto-config, `OutboxPublisher`, `OutboxRelay`, cleanup job, `IdempotentHandler`, metrics |
| `outbox_event` table (per publisher DB) | You | Durable event store |
| `processed_event` table (per consumer DB) | You | IDs already handled |
| Eureka (2 peers), Config Server (Git repo `wfm-config-repo`, made up), Spring Cloud Gateway | Platform team | Discovery, config, routing, JWT check |
| Kafka (3 brokers, RF 3, min.insync.replicas 2: model) | Platform team | Event log |

Counts: 5 services, 3 publishers (billboard, schedule sync, compliance), 4 consumers, 8 event types (5 + 2 + 1). [prep]

Which consumer reads what [prep]:

| Consumer | Types read | Kind |
|---|---|---|
| notification-service | all 5 billboard types (+ ScheduleSyncFailed) | event consumer (each step is a message to a person) |
| compliance-service | 3 (swap requested, approved, cancelled) | event log + current-state table |
| schedule-sync-service | 2 (approved, cancelled) | state consumer (latest state wins) |
| payroll-sync-service | 0 billboard types; PremiumPayFlagged only | event consumer |

Text diagram [prep]:

```
Mobile app / web --HTTPS + OAuth 2.0 JWT--> Spring Cloud Gateway (/billboard/** -> lb://shift-billboard-service via Eureka)
shift-billboard-service --one DB transaction--> PostgreSQL: shift_change row + outbox_event row
   OutboxRelay (one active per service via ShedLock, every 500 ms, oldest 300 PENDING rows)
   --> Kafka topic wfm.billboard.events (key = shiftChangeId; openShiftId for OpenShiftPosted)
       |--> schedule-sync-service --> WFM core schedule API --> outbox: ScheduleSynced / ScheduleSyncFailed
       |--> notification-service  --> push / email provider
       '--> compliance-service    --> consent + notice record --> outbox: PremiumPayFlagged
                                         --> wfm.compliance.events --> payroll-sync-service
                                         --> internal WFM timecard API --> timecards export (bullet 3) --> payroll
Every consumer: processed_event table + DefaultErrorHandler + <topic>.DLT
```

## 1.3 Flow A: publish an event (happy path)

| Step | What happens | Data in / out | Label |
|---|---|---|---|
| 1 | A manager approves a shift change; `ShiftChangeService.approve` runs in one `@Transactional` method | in: changeId, managerId | [prep] |
| 2 | `SELECT ... FOR UPDATE` on the shift change row, so two approvals cannot commit in parallel; `aggregateVersion++` | row lock | [prep] |
| 3 | `OutboxPublisher.add(...)` does only an INSERT into `outbox_event` (status PENDING) on the same connection | out: row with seq, id (eventId UUID), aggregate_type, aggregate_id, event_type, payload JSONB, tenant_id | [prep] |
| 4 | Commit: both rows saved, or neither | | [prep] |
| 5 | `OutboxRelay.publishBatch` runs every 500 ms (`@Scheduled(fixedDelay = 500)`), guarded by ShedLock `@SchedulerLock(name="outbox-relay", lockAtMostFor="PT5M")` | | [prep] |
| 6 | Short read, no row locks: `SELECT * FROM outbox_event WHERE status='PENDING' ORDER BY seq LIMIT 300` | batch of up to 300 rows | [prep] |
| 7 | Probe: send the oldest row and wait for the ack. If Kafka is down this fails within about a minute, not hours | | [prep] |
| 8 | Send the rest of the batch, `flush()`, wait for each future in seq order; stop at the first failure | ProducerRecord: topic, key = aggregate_id, value = envelope, headers eventId and tenantId | [prep] |
| 9 | Short transaction: `UPDATE outbox_event SET status='SENT', sent_at=now() WHERE seq IN (...) AND status='PENDING'` (the `AND status='PENDING'` is the fencing rule) | | [prep] |
| 10 | Consumers read the topic (Flow C) | | [prep] |

Relay producer settings (relay only, from `outbox.relay.producer.*`) [prep]: `acks=all`, `retries=2147483647`, `enable.idempotence=true` (set explicitly because of a Kafka 3.0.0/3.1.0 client default bug), `max.in.flight.requests.per.connection=5`, `max.block.ms=5000`, `request.timeout.ms=30000`, `delivery.timeout.ms=60000`, String serializers. Kafka defaults and the bug are [public] (Kafka 3.0 docs and upgrade notes). Worst batch about 2 minutes (60 s probe + 60 s flush), under the 5-minute lock. With defaults it could be 300 x 60 s = 5 hours. [prep]

Errors and retries (relay) [prep]:
- Any failure pauses the whole relay with exponential backoff 1, 2, 4, 8, 16, then 30 s cap, then restarts from the oldest unsent row. No per-row retry time, so a newer row for the same change cannot overtake an older one.
- If the relay dies after sending but before marking, rows stay PENDING and go again before newer rows. Consumers skip duplicates (at-least-once).
- A row whose type has no topic blocks the queue; the oldest-pending alert fires. Rows can be set to PARKED by hand.
- The pause lives in one instance's memory; another instance may probe at once (harmless).
- Cleanup: daily job deletes SENT rows older than 7 days in chunks of a few thousand, using the `sent_at` index.

## 1.4 Flow B: the event envelope and keys

```json
{ "eventId": "uuid", "eventType": "ShiftChangeApproved", "version": 1,
  "occurredAt": "2022-04-12T09:15:02.311Z", "aggregateType": "ShiftChange",
  "aggregateId": "sc-88213", "aggregateVersion": 4, "tenantId": "tenant-retail-01",
  "payload": { "shiftId": "sh-5512", "storeId": "st-0412", "fromEmployeeId": "e-10021",
               "toEmployeeId": "e-10377", "changeType": "SWAP", "initiatedBy": "EMPLOYEE",
               "shiftStart": "2022-04-15T14:00:00-05:00", "approvedAt": "2022-04-12T09:15:02.000Z" } }
```
[prep] (all values made up). Rules: eventId = dedupe key; aggregateId = Kafka key (one change = one partition, in order); aggregateVersion rises by one; tenantId in envelope and header; payload has IDs only (no names, phones, emails); additive schema changes only, no Schema Registry in v1; OpenShiftPosted uses aggregateType OpenShift and the open shift ID as key. Partition count model: 12 per topic. [prep]

## 1.5 Flow C: consume with duplicate protection

| Step | What happens | Label |
|---|---|---|
| 1 | `@KafkaListener(topics="wfm.billboard.events", groupId="compliance-service")` receives a record; manual ack mode (`spring.kafka.listener.ack-mode: manual`) | [prep] |
| 2 | `EventEnvelope.parse` throws `InvalidEventException` on bad JSON (not retryable, goes straight to the DLT) | [prep] |
| 3 | `IdempotentHandler.handleOnce(eventId, work)`: one local transaction. `INSERT INTO processed_event(event_id) VALUES (?) ON CONFLICT DO NOTHING`; 1 row inserted = run the business change, 0 rows = duplicate, skip | [prep] |
| 4 | `ack.acknowledge()` only after the DB commit. A crash between the two means redelivery, then a skip | [prep] |
| 5 | Late/out-of-order rule per consumer: schedule sync acks and ignores an older version; compliance current-state keeps the higher version; compliance consent log always appends; notifications keep a latest-version-per-change table and skip a late approval after cancel. An ignored event still inserts its processed_event row. | [prep] |

`processed_event` kept at least 14 days (Kafka retention 7 days + outbox 7 days: model). [prep]

Push and email (external side effects) [prep]:
- With an idempotency key (`Idempotency-Key: <eventId>`): a timeout is retried with the same key.
- Without a key (push): a timeout is recorded as UNKNOWN ("maybe sent"), not retried, not sent to the DLT, counted in a metric and a daily report. `notification_sent(event_id, status)` has states PENDING, DONE, UNKNOWN, FAILED. FAILED (surely not sent) is set back to PENDING on retry.
- FCM and APNs have no "was it delivered?" lookup. [prep] (stated from general knowledge in the prep, not fetched)

## 1.6 Flow D: consumer errors and the dead-letter topic

| Case | Handling | Label |
|---|---|---|
| Short error | Spring Kafka `DefaultErrorHandler` with exponential backoff: 6 retries (waits 1, 2, 4, 8, 16, 32 s = about 63 s, 7 attempts), then `DeadLetterPublishingRecoverer` to `<topic>.DLT` (same partition number, so the DLT needs at least as many partitions) | [prep]; API behavior [public] (Spring Kafka 2.8 reference) |
| Bad data | `addNotRetryableExceptions(InvalidEventException.class)`: straight to the DLT | [prep] |
| Dependency down (core API) | Schedule sync classifies: timeouts, 5xx, open circuit breaker = retry the same record every 30 s without limit (`setBackOffFunction` + `FixedBackOff(30_000, UNLIMITED)`, `setResetStateOnExceptionChange(true)`). 4xx, failed conditional update, bugs = default 6 retries then DLT. After about 5 minutes stuck it publishes one ScheduleSyncFailed through its own outbox | [prep] |
| Slow core API poll budget | Default 500 records x 5 s = 2,500 s > 300 s `max.poll.interval.ms` (rebalance loop). Model fix: `max.poll.records: 50`, 2 s HTTP timeout, fast breaker: 50 x 2 + 30 = 130 s | [prep] |
| DLT runbook | Check DLT count per group (header `DLT_ORIGINAL_CONSUMER_GROUP`, since Spring Kafka 2.8), read failure headers, fix cause, republish to the main topic; groups that already processed it skip via processed_event. Any new DLT message alerts. | [prep]; header [public] |
| Push timeout | Never reaches the DLT (handled in the listener as UNKNOWN) | [prep] |

## 1.7 Flow E: platform parts (owned by the platform team)

| Part | Detail | Label |
|---|---|---|
| Config client | `spring.config.import: "configserver:"` (no `optional:` so it fails fast), `spring.cloud.config.fail-fast: true`, retry max-attempts 10, initial-interval 1000, multiplier 1.5, max-interval 2000; needs spring-retry; total wait about 16.5 s | [prep]; bootstrap off since 2020.0 and `spring.config.import` are [public] |
| Refresh | `@RefreshScope` / `@ConfigurationProperties` reload on `POST /actuator/refresh`; Spring Cloud Bus optional; connection settings need restart | [prep] |
| Gateway routes (you wrote two) | `billboard`: `lb://shift-billboard-service`, Path `/billboard/**`, StripPrefix=1, CircuitBreaker (Resilience4j) with fallback `forward:/fallback/billboard`, Retry 2 times for GET on SERVER_ERROR. `notifications`: `lb://notification-service`, Path `/notifications/**` | [prep]; filter defaults [public] (Spring Cloud Gateway 3.1 docs) |
| Gateway auth | OAuth 2.0 JWT check (Spring Security resource server); sets `X-Tenant-Id` from the token claim and strips any client-sent tenant header (may have been the company API gateway instead) | [prep] |
| Eureka | Two peers; heartbeat 30 s; lease expires after 90 s; client registry refresh 30 s; LoadBalancer cache 35 s; a crashed instance can stay in a caller's list about 245 s (4 min), up to about 335 s (5.6 min) if expiry takes twice the lease (that 2x note is from memory in the prep). Self-preservation below 85% of expected heartbeats | [prep]; heartbeat, defaults [public] (Spring Cloud Netflix docs) |
| Why Eureka | Platform team's choice; services in Docker on EC2 (model) | [prep] |

## 1.8 Data model

```sql
CREATE TABLE outbox_event (
  seq BIGSERIAL PRIMARY KEY, id UUID NOT NULL UNIQUE, aggregate_type VARCHAR(64) NOT NULL,
  aggregate_id VARCHAR(64) NOT NULL, event_type VARCHAR(64) NOT NULL, payload JSONB NOT NULL,
  tenant_id VARCHAR(64) NOT NULL, created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  status VARCHAR(16) NOT NULL DEFAULT 'PENDING',   -- PENDING | SENT | PARKED
  attempts INT NOT NULL DEFAULT 0, sent_at TIMESTAMPTZ );
CREATE INDEX outbox_pending_idx ON outbox_event (seq) WHERE status = 'PENDING';
CREATE INDEX outbox_sent_at_idx ON outbox_event (sent_at) WHERE status = 'SENT';
CREATE TABLE processed_event ( event_id UUID PRIMARY KEY, processed_at TIMESTAMPTZ NOT NULL DEFAULT now() );
CREATE TABLE shedlock ( name VARCHAR(64) PRIMARY KEY, lock_until TIMESTAMP NOT NULL,
  locked_at TIMESTAMP NOT NULL, locked_by VARCHAR(255) NOT NULL );
-- notification-service: notification_sent(event_id, status PENDING|DONE|UNKNOWN|FAILED)
```
[prep] (Flyway migrations, PostgreSQL is a model; DB unconfirmed). Debezium default outbox columns (id, aggregatetype, aggregateid, type, payload) are [public]; the prep says its columns differ slightly and can be mapped in Debezium config if you move to CDC.

Postgres notes [prep]: each event makes three row versions (insert, update to SENT, delete); update changes `status`, which is in the partial index, so it is not a HOT update; tune autovacuum; keep transactions short; if volume grows, partition by day and drop partitions. A Postgres session advisory lock was rejected because it can leak on a pooled connection; ShedLock used instead.

## 1.9 Integrations, APIs, auth

| Item | Detail | Label |
|---|---|---|
| Kafka security | TLS and SASL, one principal per service; ACLs: each publisher writes only its own topic; idempotent producer needs `IDEMPOTENT_WRITE` on brokers before 2.8 | [prep]; ACL rule [public] (Kafka upgrade notes) |
| Secrets | From the platform secret store, not Git or logs (store unconfirmed) | [prep] |
| Tenant | `tenantId` from the JWT at the gateway, never from the client; consumers reject events with no tenant | [prep] |
| Internal API | payroll-sync writes the premium-pay line to the WFM timecard through an internal WFM API (not one of the 12 bullet 3 endpoints) | [prep] |

## 1.10 Numbers, how measured

| Number | Value | How measured | Label |
|---|---|---|---|
| Services | 5 (3 publish, 4 consume) | Design doc | [prep] |
| Event types | 8 | Event schema list | [prep] |
| Expected peak | about 10 events/s (weekly schedule-posting day) | Pilot estimate | [prep] |
| Drill load | about 50 billboard events/s (5x peak), replayed anonymized test events | Load script | [prep] |
| Drill A, Kafka blocked 15 min | First version (send after save): about 39K of about 45K lost (87%), because sends in minutes 0-13 expired after the 2-minute delivery timeout and the last 6,000 were still buffered. Outbox: 0 of about 45K lost; backlog drained about 3 min after Kafka came back; billboard API kept working. | Row counts: outbox rows by type vs each consumer's processed_event rows for the types it reads; DLT counts. Arithmetic: 50 x 900 = 45,000; 13 x 60 x 50 = 39,000 | [prep] |
| Drill B, notification-service down 60 min | about 180K events waited; caught up in about 8 min (about 425 events/s, possible because the push provider was a stub in staging); 0 lost | Consumer lag and row counts | [prep] |
| Drill C, relay killed mid-batch + DB failover | about 300 events sent twice (one batch); all skipped; stub recorded no duplicate pushes; no duplicate PremiumPayFlagged rows | Duplicate-skip counter | [prep] |
| Save-to-Kafka p95 | about 50 ms direct (unsafe) vs about 1.2 s outbox | Relay metrics | [prep] |
| Relay drain | about 300 events/s | (45,000 + 9,000) / 180 s | [prep] |
| Cleanup | SENT rows deleted after 7 days | Cleanup job config | [prep] |

Count check SQL (per drill window): count outbox rows by event_type in the window; for each consumer join `processed_event` with `drill_event_ids(event_id, event_type)` filtered to `:subscribedTypes` and expect equal counts; select missing IDs (expect 0 rows); plus DLT count per consumer group (expect 0). payroll-sync was checked on its own PremiumPayFlagged counts. [prep]

## 1.11 Decisions and trade-offs [prep]

| Decision | Chose | Rejected | Why |
|---|---|---|---|
| Publish method | Transactional outbox | dual write, `@TransactionalEventListener`, Kafka transactions, XA/2PC, listen to yourself | Only one that makes change and event atomic with the stack available; 2PC and XA are not supported by Kafka ([public] microservices.io) |
| Relay type | Polling | CDC (Debezium) | No Kafka Connect or DB log access; simple; about 1.2 s p95 acceptable |
| Poll interval | 500 ms | 100 ms, 5 s | Balance of delay and DB load |
| Relay count | One active per service (ShedLock) | one per instance | Keeps per-key order |
| Overlap guard | ShedLock + fenced SENT update | `FOR UPDATE SKIP LOCKED`, Postgres session advisory lock | SKIP LOCKED sends later rows first and breaks order; session lock leaks on a pooled connection |
| Failure in batch | Pause whole relay, restart from oldest | skip and continue, per-row retry time | Newer rows cannot overtake older ones |
| Transaction scope | Short read, send with no transaction, short update | one transaction around the send | No pooled connection or vacuum held while Kafka is slow |
| Mark sent | After broker ack | before send | Duplicate is safe, loss is not |
| Kafka key | Aggregate (shift change) ID | event ID, tenant ID | Order per change |
| Delivery promise | At-least-once + idempotent consumers | exactly-once | Cannot span Postgres and Kafka |
| Duplicate check | `processed_event` in the same DB transaction | offsets only, Redis | Atomic with the change, no new system |
| Consumer errors | `DefaultErrorHandler`, 6 retries, then DLT; bad data direct to DLT | retry forever, drop | Short glitches heal, poison messages do not block |
| Event format | JSON envelope, additive changes | Avro + Schema Registry | Easy to read, no registry to run |
| Config start | Fail-fast + retry | `optional:` | Wrong settings are worse than not starting |
| Gateway retry | GET only | all methods | POST retry could double-approve |
| Outage testing | Staged drills A, B, C with counts | unit tests only | Proves behavior under real failure |

Known gaps [prep]: one active relay limits throughput; polling adds load and about 1 s delay (CDC would fix both); no schema registry; push without a key trades a repeat for a possible miss; a row that can never be sent blocks later rows until parked; no end-to-end delay metric; no DLT UI; nothing forces a developer to call the outbox; relay pause is per instance.

## 1.12 Testing, deployment, lessons [prep]

- Unit tests (JUnit 5, Mockito): marks sent only on ack; stops at first failure; pauses the whole relay; backoff math; helper skips a known ID.
- Integration tests with Testcontainers (PostgreSQL + Kafka). Kafka outage in a test by pausing the container (`pauseContainerCmd`/`unpauseContainerCmd`) or Toxiproxy, because stop/start changes the port (stated from general knowledge in the prep).
- Contract tests: a JSON Schema file per event type in a shared repo (may have been added later; your "do differently" says earlier).
- Drills A, B, C in staging.
- Deploy: Docker image per service built by Jenkins; Flyway adds tables; starter is a versioned library; rollout dev, QA, staging with drills, pilot. It passed drills in staging and ran in the pilot; wider rollout was after you left (unconfirmed).
- Monitoring signals: outbox backlog count and oldest age (alert over 5 min), relay send failures, consumer lag, DLT messages (any), attempts on the head row (over 20), duplicate-skip counter (dashboard only).
- Lessons: two writes will disagree some day; at-least-once is the honest promise; test failure on purpose and count; trade latency for safety only where it is cheap.

---

# Project 2: Six LFSO forecasting and scheduling defects (Jul-Nov 2021)

## 2.1 What and why

| Item | Detail | Label |
|---|---|---|
| What | Reproduced, root-caused, fixed and tested six critical defects in the WFM LFSO module for a large retail client; about 140 JUnit tests; coverage work | [you said] ("6 critical", JUnit, 40%) + [prep] (detail) |
| Why | In edge cases (time changes, moving holidays, rounding, rest rules, availability) forecasts and schedules were wrong | [prep] |
| Your part | Root cause, fix and tests for all 6; test-data builders; coverage work; first draft of a review checklist for time zones, holidays, edge cases; a short time-handling page for the team | [prep] ([CONFIRM]) |
| Others | Senior engineer reviewed; QA verified; Infor Support talked to the client; release team shipped patches; client IT did UAT | [prep] |

## 2.2 Architecture: the LFSO pipeline [prep, with public parts]

```
POS / ERP volume data (sales, transactions) per store per 15-min interval
 1. Forecast per store per volume driver (ToHA: average of the same weekday over past weeks by local time of day, adjusted by trend; + holiday lift)   <- D2
 2. Interval builder: store-local business day -> 15-min intervals (92 / 96 / 100 a day)                                                        <- D1
 3. Staff requirements = volume / labor standard per interval per department (e.g. 1 cashier per 25 transactions per 15 min)                    <- D3
 4. Schedule optimization (staff groups + rule library): honor availability <- D6; min/max hours per shift <- D4; min hours between shifts <- D5; budget
 5. Posted schedule (about 14 days ahead) -> time and attendance -> payroll
```
Forecast methods, staff groups and the rule library names are [public] (Infor solution summary). The class names (`IntervalBuilder`, `HolidayHistoryResolver`, `RequirementAggregator`, `ShiftBuilder` threshold config, `BusinessDayRule`, `MinHoursBetweenShiftsRule`, `AvailabilityMerger`, `LfsoTestDataBuilder`) are made up. [prep]

Scale arithmetic [prep]: about 1,100 stores x 2 drivers = about 2,200 store-driver forecasts a day; x 8 departments = about 8,800 requirement sets; x 96 = about 845K interval requirements a day.

## 2.3 Flow: how each defect was worked (same 10 steps) [prep]

1. Concierge incident from the client (severity set).
2. Infor Support triages and creates a JIRA defect assigned to you.
3. Ask Support for store IDs, dates, expected vs actual, config export.
4. Get an approved snapshot with PII masked (same masked ID in every table).
5. Reproduce locally or in QA (logs, debugger, SQL); same store, date, config, wrong number.
6. Write a failing JUnit test with the same wrong output; characterization tests on legacy code first.
7. Find the root cause; short RCA note (cause, fix, risk, tests); fix; run all tests; pull request.
8. Senior engineer code review.
9. QA verifies on the snapshot and runs the full LFSO regression suite.
10. Release team builds the patch; deploy to the client's cloud test environment; client UAT; production in the weekly maintenance window (Wednesdays, model); close the ticket. You did not deploy to production.

Prioritization rule [prep]: severity first, then a hard date, then number of stores hit.

## 2.4 The six defects [prep] (names and details modeled; you must confirm your real six)

| ID | Sev | Symptom | Root cause | Fix | Test |
|---|---|---|---|---|---|
| D1 Daylight saving | 1 | In 24-hour stores on the clock-change Sunday, requirements and shifts after 2 a.m. were one hour off; fall day lost its last hour | New interval builder read the store's UTC offset once at the start of the business day (midnight), then made 96 fixed 15-minute steps with that one offset. On Nov 7, 2021 Chicago goes from -05:00 to -06:00 at 2 a.m., so labels after 2 a.m. were one hour ahead and 96 steps covered 24 of 25 hours | Rebuild with `ZonedDateTime` and the store `ZoneId`; instants downstream (lists sized from the builder, instant keys); injected `Clock`; repeated fall hour in history copied to both (product owner's choice) | Parameterized over zones and DST dates (92/96/100), Arizona no-DST, fixed `Clock` |
| D2 Moving holidays | 2 | Thanksgiving week forecast treated Thu Nov 25, 2021 as a normal Thursday; Black Friday off | "Same holiday last year" matched by month-day (`MM-dd`); Thanksgiving 2020 was Nov 26 | Match by holiday ID: `holidayCalendar.dateOf(THANKSGIVING, year - 1)`; fixed-date holidays still work | Parameterized over 2020, 2021, 2022 Thanksgiving and Black Friday, plus July 4 |
| D3 Rounding | 2 | Small stores over budget every week; required hours too high | Code rounded up each interval (`Math.ceil`) before summing; adds about half a person per interval | Keep fractions through the sum; round once when building shifts with a configurable threshold (model 0.3); `BigDecimal.valueOf` for budget sums, `double` + tolerance elsewhere | Worked example: 56 intervals, 31.9 h vs 34.5 h (+8%); whole-number needs; 2.0000000004; budget boundary |
| D4 Overnight shifts | 2 | At the week edge, daily view and weekly total disagreed; hidden overtime | A 10 p.m.-6 a.m. shift counted two ways: all 8 h on the start day for daily max, split 2 h + 6 h across days for weekly totals | One rule in one helper: a shift belongs to the business day it starts on, configurable day start (default midnight); length via `Duration.between` instants | Saturday 10 p.m.-6 a.m. at week edge, normal and DST nights |
| D5 Rest across week boundary | 1 | Saturday close at 11 p.m. then Sunday 7 a.m. open: only 8 h rest (rule needs 10; Chicago pays 1.25x) | Rest rule only looked at shifts inside the week being built; Saturday was in the previous, posted week | Load previous-week shifts that start before week start and end at or after (week start - min rest) into the rule context; compare instants; also runs on edits and looks forward; values per org unit (Chicago 10 h at 1.25x; Seattle and Oregon 10 h at 1.5x, model) | Sat 3-11 p.m. + Sun 7 a.m. = violation; ends 9 p.m. = OK; Sat 6 p.m.-2 a.m. + Sun 10 a.m. = violation (8 h); DST night |
| D6 Split availability | 2 | Evening shifts never offered to students who were available | Loader kept only the first of several availability ranges ("8-12 and 17-22" became "8-12") | Model availability as minute-of-week ranges, sort and merge (even across midnight); shift fits if inside one merged range; previous week's Saturday ranges shifted by -10,080 minutes | Two ranges, overlapping, touching, one, none, overnight range + overnight shift (fits), Sunday 2 a.m. covered by last Saturday night |

Public facts behind the defects [public]: US DST dates (second Sunday of March, first Sunday of November, 2 a.m.; 2021: Mar 14, Nov 7); Java `ZonedDateTime`/`ZoneRules` gap and overlap behavior; `Clock`; `BigDecimal.valueOf` vs `new BigDecimal(double)`; Thanksgiving is the fourth Thursday (Nov 26, 2020; Nov 25, 2021; Nov 24, 2022); Chicago rest rule (10 h, 1.25x) and lawsuits from Jan 2021. Why bugs showed in 2021 (client moved to a newer WFM release in mid-2021; 2021 first year of automatic holiday lift; rest check moved to a newer rule engine) is [prep] and unconfirmed.

Deadline chain (model, 2021) [prep]: D1 ticket about Sep 27; fix merged about Oct 5; QA Oct 6-8; UAT Oct 11-15; first Nov 7-week forecast run about Oct 17 (old code); D1 in production about Oct 20 (Wednesday window); re-run about Oct 21; schedules built Oct 21-23; posted about Oct 24 (14 days ahead); D2 live about Oct 27; Chicago 10-day notice about Oct 28; Thanksgiving week forecast about Oct 31; DST Nov 7; client holiday change freeze from about Nov 15 to early Jan.

## 2.5 Coverage work and regression numbers [prep]

| Item | Detail |
|---|---|
| Scope | JaCoCo line coverage on two packages: forecast and schedule rules (names made up: `com.infor.wfm.lfso.forecast`, `com.infor.wfm.lfso.schedule.rules`). Not all of LFSO. |
| Numbers | about 42% (Jul 2021) to about 72% (Nov 2021) = +30 percentage points; about 140 new JUnit 5 tests (about 36 defect tests + about 104 others) |
| What the tests were | Characterization tests on legacy code before each change; `@ParameterizedTest` with `@MethodSource`; `LfsoTestDataBuilder`; fixed `Clock`; Mockito for repositories; small seams (repository interface) over legacy statics |
| Gate | SonarQube new-code coverage in PRs; JaCoCo XML to SonarQube; Maven plugin jacoco-maven-plugin 0.8.7 (sketch; build tool unconfirmed) |
| Regression defects | Count of JIRA tickets with a "regression" label, LFSO component, per quarterly release: about 10 (two releases before) to about 6 (two after) = -40%. Team number. Small sample (noise about plus or minus 3). Causes: more tests, and the review checklist |
| Meaning of "30%" | Your bullet said "coverage by 30%". The prep reads it as +30 percentage points (42% to 72%). |
| Data safety | Approved anonymized snapshot, restricted QA or encrypted local DB, deleted after ticket closure; synthetic test data in repo |
| Other clients | Fixes merged to mainline too; tests in the shared build; before/after diff of forecast output on standard QA test tenants; release notes list behavior changes |

JaCoCo counters and PIT mutation testing background are [public] (jacoco.org, pitest.org).

## 2.6 Decisions and trade-offs [prep]

| Decision | Chose | Rejected | Why |
|---|---|---|---|
| DST fix | Fix the builder with `ZoneId` | special case for change days | Works for every zone and year |
| Time source | Injected `Clock` | `LocalDate.now()` | Testable, no server-zone dependency |
| Storage of times | UTC instants + store zone ID | local times | One true time-line |
| Holiday match | Holiday ID per year | `MM-dd` | Moving holidays work |
| Rounding | Round once, threshold in config | round each interval | Matches real need |
| Overnight day | Start day, configurable day start | split or end day | One rule for every check |
| Rest context | Previous-week shifts ending after (week start - min rest) | current week only | Catches the week edge |
| Availability | Minute-of-week ranges, merged | one range per day | Overnight availability |
| Legacy safety | Characterization tests first, minimal change | refactor first | Low risk in a patch |
| Coverage gate | New-code gate | global % gate | Global gate blocks old code |

Known gaps [prep]: line coverage only; no mutation testing; no property-based tests; time helpers fixed in LFSO only; regression number is a small sample; no static rule against `LocalDate.now()` without a `Clock`.

---

# Project 3: ERP and payroll REST APIs + Jenkins CI/CD (late Aug-Dec 2021)

## 3.1 What and why

| Item | Detail | Label |
|---|---|---|
| What | A Spring Boot REST service (name made up: `wfm-erp-integration-service`; Spring Boot 2.5, Java 11, Docker) with 5 resources and 12 endpoints that replaced nightly CSV files over SFTP. A Jenkins pipeline builds, tests, deploys to QA and runs API regression on every merge. | [you said] (REST APIs, ERP integration, Spring Boot, Jenkins, regression on every merge) + [prep] (names, counts) |
| Why | Each feed had a client-specific script; failures found next morning; no row-level feedback. Releases were manual: build, copy to QA, long Postman checklist. | [prep] |
| Your part | Code for the 5 resources, input checks, job service and import worker for your resources (built to the tech lead's design), error format, OpenAPI docs, most of the API tests (about 130 of 180), API test project and base class, Jenkinsfile stages (build, test, deploy to QA, regression) | [prep] ([CONFIRM]) |
| Others | Tech lead and an integration architect agreed the API contract and designed the async job and lease pattern and the export flow. DevOps owned Jenkins servers and production deploys. QA wrote about 50 API tests. | [prep] |
| Caution | Jenkins deployed to QA (and staging via a release job, unconfirmed). Production deploy was DevOps via change request. Your original bullet said "deployed via Jenkins CI/CD"; the prep dropped that phrase. | [prep] |

## 3.2 Architecture

| Component (names made up) | Job |
|---|---|
| Company API gateway (maybe ION API Gateway) | Token check, body size cap (413), rate limits (unconfirmed), routing. ION API Gateway uses OAuth 2.0 bearer tokens [public]; whether you used it is unconfirmed [prep] |
| Resource controllers | Scope and tenant checks, envelope validation, 200/201/202 answers |
| `ImportJobService` | Idempotency check; saves job and raw rows in one transaction |
| `ImportWorker` | Claims oldest QUEUED job per tenant and type; lease token; two passes; JDBC batch upserts |
| `MappingService` | Per-tenant pay-code and org-ID mapping |
| `TimecardExportService` | POST creates export snapshot, cursor pages, acknowledgement |
| `ProblemHandler` (`@RestControllerAdvice`) | RFC 7807 errors (Spring Boot 2.5 has no built-in `ProblemDetail`) |
| springdoc-openapi 1.x | OpenAPI 3 spec and Swagger UI in QA |
| Tables | `import_job`, `import_job_row`, `import_job_error`, `idempotency_key`, `timecard_export`, `pay_code_map` |
| `api-tests` Maven module | about 180 REST Assured tests (JUnit 5, Awaitility) |
| Jenkinsfile | Multibranch pipeline: PR build, merge pipeline to QA, nightly suite |

```
Client ERP / HR / POS --OAuth 2.0 token--> company API gateway --> wfm-erp-integration-service
   small write: PUT /v1/employees/{externalId} -> upsert in one transaction -> 200/201
   batch write: save job + raw rows (one transaction) -> 202 + Location: /v1/import-jobs/{id}
   ImportWorker: claim oldest QUEUED job (one RUNNING per tenant + type) -> pass 1 check -> pass 2 write
   sender polls GET /v1/import-jobs/{id} and /errors
   payroll: POST /v1/timecard-exports -> GET pages (cursor) -> POST acknowledgement
   --> WFM database (tenant-scoped) --> LFSO forecast, scheduling, time and attendance
```
[prep]. In 2021 sales data reached the forecast through nightly files; the APIs took over for the client pilot from January 2022 (after the client's holiday freeze). [prep]

## 3.3 The 12 endpoints [prep]

| # | Resource | Method and path | Response |
|---|---|---|---|
| 1 | Employees | `PUT /v1/employees/{externalId}` (create or update, full replacement) | 201 / 200 |
| 2 | Employees | `POST /v1/employees/batch` (async, up to 10,000 rows) | 202 + job ID |
| 3 | Employees | `GET /v1/employees/{externalId}` | 200, 404 |
| 4 | Org units | `POST /v1/org-units/batch` | 202 + job ID |
| 5 | Org units | `GET /v1/org-units/{externalId}` | 200, 404 |
| 6 | Volume drivers | `POST /v1/volume-drivers/batch` (sales / transactions per 15-minute interval) | 202 + job ID |
| 7 | Volume drivers | `GET /v1/volume-drivers?storeId=&driver=&from=&to=` (max 31 days, paged) | 200 |
| 8 | Timecards | `POST /v1/timecard-exports` body `{payPeriodEnd}` (snapshot of approved lines on new or changed employee-days; same period returns same open export; one open export per tenant) | 201 / 200 / 409 |
| 9 | Timecards | `GET /v1/timecard-exports/{exportId}/timecards?cursor=&limit=` | 200, 404 |
| 10 | Timecards | `POST /v1/timecard-exports/{exportId}/acknowledgement` (record count + total hours) | 200, 409, 422 |
| 11 | Import jobs | `GET /v1/import-jobs/{jobId}` | 200, 404 |
| 12 | Import jobs | `GET /v1/import-jobs/{jobId}/errors?page=&size=` | 200, 404 |

Counts: 3 + 2 + 2 + 3 + 2 = 12 endpoints in 5 resources. A job list endpoint was cut to a later release. No DELETE endpoints (terminate by status and date). Versioning in the path (`/v1`). [prep]

## 3.4 Flow A: batch import (volume drivers example)

| Step | What happens | Label |
|---|---|---|
| 1 | Client sends `POST /v1/volume-drivers/batch` with `Authorization: Bearer ...`, `Idempotency-Key: <uuid>`, JSON `{rows:[{storeId, driver, intervalStart, value}]}`; row fields are strings on purpose, so a bad date or number becomes a row error, not a whole-batch 400 | [prep] |
| 2 | Gateway: token check; 413 if the body is too large. Service also caps request size (servlet filter checks `Content-Length`, counts bytes for chunked requests) | [prep] |
| 3 | Controller: Bean Validation on the envelope only (valid JSON, `rows` list, 1-10,000 rows, key present). Whole-request errors return 400 with `application/problem+json` and an `invalidParams` extension list | [prep]; RFC 7807 [public] |
| 4 | `ImportJobService`: same key + same body returns the same job; same key + different body returns 422; saves job and raw rows in one transaction (durable before 202) | [prep]; Idempotency-Key draft [public] (draft since 2021, still a draft) |
| 5 | Response `202 Accepted`, `Location: /v1/import-jobs/{id}`, body `{jobId, status:"QUEUED", rowCount}` | [prep] |
| 6 | `ImportWorker` claims the oldest QUEUED job whose tenant + type has nothing RUNNING (UPDATE with `NOT EXISTS`; partial unique index `import_job_one_running ON (tenant_id, type) WHERE status='RUNNING'`), with a new lease token and `lease_until = now + 10 min` | [prep] |
| 7 | Pass 1 (check): parse, validate and map every row; write only to `import_job_error` keyed (job, row, field). Over 20% bad rows (model) = job `FAILED`, nothing written | [prep] |
| 8 | Pass 2 (write): good rows upserted in 1,000-row chunks, one transaction per chunk; each chunk first renews the lease with `WHERE lease_token = :token AND status='RUNNING'`; 0 rows updated means another worker took over, roll back and stop | [prep] |
| 9 | Final status: `COMPLETED` or `COMPLETED_WITH_ERRORS` (RUNNING until the last chunk commits) | [prep] |
| 10 | Sender polls job status and pages through errors; errors show row, field and code only (no values, to keep PII out of logs) | [prep] |

Failure paths [prep]: pod dies after 6 of 10 chunks = job stays RUNNING, lease expires, another worker takes over and redoes the write pass (upserts make it safe; error rows use an upsert on job/row/field); unknown org unit = row error; org units sorted parents first within a batch; client sends org units before employees; very large inputs: 413, client splits into calls of 10,000 rows (about 1 MB); a 2 GB file would be about 2,000 calls (so wrong tool); optional `batchGroupId` field; the client's daily volume about 22 calls (211,200 rows / 10,000).

Job statuses: QUEUED, RUNNING, COMPLETED, COMPLETED_WITH_ERRORS, FAILED. [prep]

## 3.5 Flow B: timecard export to payroll

| Step | What happens | Label |
|---|---|---|
| 1 | Payroll, Monday after the pay period ends: `POST /v1/timecard-exports {"payPeriodEnd":"2021-11-13"}` returns 201 `{exportId, recordCount}` (about 699,812 in the example) | [prep] |
| 2 | Export is a delta of employee-days that are new or changed since the last acknowledged export, with all current lines for a changed day | [prep] |
| 3 | `GET .../timecards?limit=1000` then `?cursor=...` (keyset cursor encodes export ID + last key); about 700 pages for about 700K rows | [prep] |
| 4 | `POST .../acknowledgement {recordCount, totalHours}`: 200 if counts match (repeat gives 200 again), 422 if they differ, 409 if already acknowledged with different counts | [prep] |
| 5 | A POST for another period while one export is unacknowledged returns 409 naming the open export | [prep] |

Row shape: `{timecardId:"TC-88412-20211108", version:1, changeType:"NEW", employeeId, workDate, payCode, hours}`. Corrections: same `timecardId`, higher `version`, `changeType: CORRECTION` with the whole day's current lines; a removed day goes out as `VOID` with 0 hours. Client payroll rule decides how it pays the difference. [prep]

Design reasons [prep]: POST creates, GET reads (GET is a safe method); keyset pagination over a snapshot (offset pages get slow and can skip rows); check numbers (count + total hours) instead of a hash (both sides would need identical input format); premium-pay lines from bullet 1 (from 2022) appear as their own pay code and need a row in each client's mapping table.

Mapping table (ERP to WFM) [prep]: pay codes per tenant ("E01 Regular" to `REG`); org IDs (external ID stored next to WFM key); hierarchy changes via effective dates; time zones (IANA zone per store, intervals in UTC plus local work date); DST days of 92 and 100 intervals; overnight shift counted on its start work date (client rule unconfirmed).

## 3.6 Flow C: the Jenkins pipeline

| Stage | What happens | Label |
|---|---|---|
| Trigger | Multibranch pipeline. PR builds run only stage 1 (no Sonar). Merge to `develop` runs all stages. `cron('H 2 * * *')` on `develop` runs the nightly suite (tag `merge,nightly`, 60-minute test timeout). `disableConcurrentBuilds()` keeps one running + one queued build per branch, so closely landing merges fold into one run (every merge is covered by a run, not every merge gets its own) | [prep] |
| 1 Build, unit test, quality gate | Agent `maven-jdk11`; `mvn -B clean verify -Pci -pl app -am` runs about 450 unit tests and the JaCoCo `check` goal; on `develop`, `mvn sonar:sonar` then `waitForQualityGate abortPipeline: true` (needs a SonarQube webhook to Jenkins); `stash` of `app/target/*.jar` and Dockerfile; `junit` and `jacoco` reports in `post` | [prep]; `waitForQualityGate` [public] |
| 2 Image | Only on `develop`, `beforeAgent true`; unstash the jar; `docker login` with `withCredentials`; if the image tag (12-character commit SHA) already exists in the registry, reuse it (nightly on same commit), else `docker build` and `docker push` | [prep] |
| 3 Deploy QA and API regression | Fresh checkout on `maven-jdk11`; `lock('wfm-erp-qa')`; `deploy/deploy-qa.sh "$IMAGE"` (script, Helm or Ansible unconfirmed), 5-minute timeout; `deploy/wait-version.sh` polls health UP and `/actuator/info` until `git.commit.id` equals the build SHA (git-commit-id-plugin `abbrevLength` 12); then `mvn -pl api-tests -Papi-tests verify -Dgroups="merge" -DexcludedGroups=quarantine -DbaseUrl=...` (15 min on a merge) | [prep] |
| Post | `failure` sends `emailext` to culprits and developers (channel unconfirmed) | [prep] |

Maven layout [prep]: root POM `<packaging>pom</packaging>` with modules `app` (service jar, Surefire unit tests) and `api-tests` (REST Assured, Failsafe bound only in the `api-tests` profile). Spring Boot 2.5 does not expose `/actuator/info` over HTTP by default; `management.endpoints.web.exposure.include=health,info` is set.

Timeouts [prep]: stage 1 15 min, Image 10, deploy 5, version wait 5, tests 15 (merge) or 60 (nightly); outer 120 min. Nightly worst case 15 + 10 + 5 + 5 + 60 = 95 min plus lock wait. A merge run's caps: 50 min; normal run about 15 min.

Merge-run time model [prep]: checkout and compile 1 + unit tests and JaCoCo 3 + Sonar 2 + stash/Docker 1.5 + deploy and wait 2.5 + about 180 REST Assured tests 4 + reports 1 = 15 minutes. API tests about 1.3 s each on average (about 40 import tests of about 3 s plus about 140 simple tests under a second); tests run one at a time.

What fails a build [prep]: compile error, any failing unit or API test, JaCoCo check threshold (unconfirmed), red Sonar gate, failed deploy or version check, stage timeout.

Flaky tests [prep]: a test that fails twice in a week with no code cause gets the `quarantine` tag and a ticket for the same sprint; no auto-retry of failed tests.

Promotion [prep]: staging promotion is a separate release job that re-uses the same image (approval `input` step unconfirmed). Production: DevOps deploys the same image after a change request linking the Jenkins run, test report and Sonar result. Secrets only via `withCredentials`.

## 3.7 The API tests [prep]

| Area | Tests |
|---|---|
| Employees | 45 |
| Org units | 25 |
| Volume drivers | 35 |
| Timecards | 40 |
| Import jobs | 20 |
| Security (missing token, wrong scope, other tenant) | 15 |
| Total | 180 (about 130 by you, about 50 by QA) |

Rules: each test creates its own data with prefix `RUN-<build number>-`; Awaitility with a time limit, never `Thread.sleep`; one big QA tenant (about 50K employees) loaded once and read only; nightly cleanup of `RUN-` rows older than 2 days; `@Tag("merge")`. REST Assured given/when/then style is [public].

## 3.8 Security [prep]

OAuth 2.0 token via the gateway; service is a Spring Security resource server checking the JWT (signature, issuer, expiry) (gateway vs service check unconfirmed); scope pattern `wfm.<resource>.<read|write>` (may have been gateway roles); tenant from the token claim only, every query has `tenant_id = ?`, security test calls with tenant A's token for tenant B's job ID; PII in employee rows (names, work email, job code, dates, hourly rate), no bank or national IDs (unconfirmed); logs hold external IDs and job IDs only; HTTPS only; batch cap and request size cap. ION API calls with OAuth 2.0 bearer tokens and authorized apps are [public].

## 3.9 Numbers, how measured [prep]

| Number | Value | How measured |
|---|---|---|
| API size | 5 resources, 12 endpoints | OpenAPI spec |
| Manual release work per sprint, before | about 16 person-hours: build and package 2 + deploy to QA 2 + manual Postman regression 7 + fix and redeploy 2 + release notes and sign-off 2 + prod handoff to DevOps 1 | Release-checklist time log, 3 sprints before (mid-Sep to late Oct) |
| After | about 8 person-hours: review pipeline results 1 + exploratory tests on new endpoints 4 + release notes and sign-off 2 + prod handoff 1 | 3 sprints after (Nov to mid-Dec). Feature work and code review not counted either side |
| Change | -50% (13 h removed, 5 h added) | 8 / 16 |
| Tests per merge | about 450 unit + about 180 API; about 15 min | Jenkins reports |
| Merges per sprint | about 25 | Git history |
| Test tenant | about 50K employees; about 1.5M volume-driver rows a week (1,100 x 2 x 96 x 7 = 1,478,400); about 700K timecard-day rows per pay period (50K x 14) | Arithmetic |
| Machine time | about 6.25 h per sprint for merges (25 x 15 min) | Arithmetic |

## 3.10 Decisions and trade-offs [prep]

| Decision | Chose | Rejected | Why |
|---|---|---|---|
| Transport | REST + JSON (architects' call) | nightly files, ION BODs, streaming | Fast feedback, row errors, easy for client IT |
| Single writes | `PUT` by external ID | `POST` | Idempotent; ERP owns the ID |
| Big writes | Async job, 202 + Location | synchronous | No long HTTP calls; restart-safe |
| Partial failure | Partial success with a failure cap | all-or-nothing | One bad row does not block good data |
| Row checks | Envelope in controller, rows in worker | `@Valid` per row | A bad row cannot make the batch a 400 |
| Worker shape | Check pass then write pass | validate and write per chunk | `FAILED` means nothing saved |
| Export creation | `POST` | first GET creates | GET stays safe |
| Corrections | New version of whole day; VOID for removed day | edit old export, reversal + new line | Payroll never guesses; locked periods stay locked |
| Job order | Oldest-first, one RUNNING per tenant + type | any order | Older data cannot overwrite newer |
| Retries | `Idempotency-Key` + upserts | client-side only | Repeat = same job |
| Merge suite | About 15 min merge suite + nightly | everything on every merge | Fast enough that people keep it on |
| Build output | `app` + `api-tests` modules, one agent for build and Sonar, stash jar | rebuild per stage | Sonar sees classes; image holds the tested jar |
| QA | Lock per deploy-and-test | shared freely | No cross-merge confusion |
| Production | DevOps via change request | Jenkins | Company policy for a multi-tenant cloud |

Known gaps [prep]: no consumer contract tests at first; clients poll (no webhook); single-threaded tests; release-effort measured once; QA lock serializes merges; no self-service import health view; no file-upload path for huge files; no job list endpoint in the first release; `waitForQualityGate` holds an agent up to 5 minutes.

---

# Project 4: Web Workers for the labor dashboard (Dec 2021-Jan 2022)

## 4.1 What and why

| Item | Detail | Label |
|---|---|---|
| What | A pool of Web Workers that fetch (model), parse and aggregate labor data for a district dashboard, return `Float32Array` buffers by transfer, and leave the main thread to draw | [you said] (web workers, dashboard, data-heavy) + [prep] |
| Why | After the data arrived, the page froze about 3 seconds (CPU slowed 4x). The 8 API calls were already parallel; the cost was `JSON.parse` of about 18 MB, about 430K `new Date()` calls, grouping loops, sorting and Angular change detection. | [prep] |
| Correction | Your bullet said "concurrent API calls". HTTP waits do not block the main thread; CPU work does. Workers fix CPU work. | [prep]; MDN/web.dev [public] |
| Your part | Profiling, worker pool, data transforms, typed-array transfer, cancel logic, tests; a senior engineer reviewed | [prep] |
| Others | UX owned the design; another team owned the APIs (release already planned); QA ran performance checks | [prep] |
| Unconfirmed | Whether it was Angular at all (model: Angular 12 with Infor Design System), who made the HTTP call (worker, or HttpClient with ArrayBuffer transfer) | [prep] |

## 4.2 Architecture

| Component (names made up) | Job |
|---|---|
| `labor-aggregate.ts` | Pure TypeScript: parse rows, slot index, sums, rollups, variance, coverage gaps. Per-store week start and length; padded stride 676. No DOM, no Angular |
| `labor-aggregate.spec.ts` | Unit tests with fixtures (normal week, DST weeks, mixed zones, missing rows) |
| `labor.worker.ts` | Message handling + fetch; messages in: `init`, `token`, `load`, `cancel`; out: `result`, `error`, `cancelled` |
| `LaborWorkerPool` (Angular service) | Creates `min(cores - 1, 4)` workers outside the zone; queue of store groups; request IDs; timeouts; restart; single-flight token refresh; merge; fallback |
| Dashboard components | OnPush; 250 ms debounce on week and district change; hourly rollups for charts; grid of about 2,240 rows with virtual scrolling |
| Fallback | `HttpClient` + same functions, one store per chunk, `setTimeout(0)` between chunks |
| Perf check script | `PerformanceObserver` type `longtask` started before the route; sums the part over 50 ms; 5 runs, median |

Created with `ng generate web-worker dashboard/labor` and `new Worker(new URL('./labor.worker', import.meta.url))` (Angular 12 uses webpack 5). [prep]; CLI schematic [public] (Angular guide)

## 4.3 Data in the view [prep]

| Item | Value |
|---|---|
| District | 40 stores x 8 departments x 672 intervals (7 x 96) = 215,040 slots (about 215K) |
| Values | x 3 series (forecast, scheduled, actual) = 645,120 (about 650K) |
| API shape | 2 endpoints (plan rows carry forecast + scheduled; actual rows carry actual) x 4 store groups of 10 stores = 8 calls |
| Rows | 10 x 8 x 672 = 53,760 per call; 8 calls = 430,080 rows (about 430K) |
| Size | about 18 MB JSON (about 2.25 MB per call, about 42 bytes per row on average; about 2 MB gzipped) |
| Row example | `{"t":"2021-12-13T15:15:00Z","f":1.25,"s":1.5},` (46 bytes plan row); actual row 38 bytes |

## 4.4 Flow: load the dashboard

| Step | What happens | Label |
|---|---|---|
| 1 | Route opens or the user changes the week or district; changes are debounced 250 ms (first open has none) | [prep] |
| 2 | `LaborWorkerPool.load(groups)`: new `requestId`, posts `cancel` for older requests, drops old queued groups, rejects the old promise as `StaleResult` (caller ignores it) | [prep] |
| 3 | Each free worker takes the next group (10 stores): `postMessage({type:'load', requestId, group, urls (absolute), stores})`. Worker URLs must be absolute because relative URLs in a worker resolve against the worker script | [prep]; MDN [public] |
| 4 | Worker fetches its 2 calls together (`Promise.all`) with the token from `init` (or the session cookie) and an `AbortController` | [prep] ([CONFIRM] who made the HTTP call) |
| 5 | Worker parses JSON and maps each row to a slot index counted in real 15-minute steps from that store's week start, using `Date.UTC` on string slices (no `Date` object per row). DST weeks have 668 or 676 slots; Arizona stays 672 | [prep] |
| 6 | Sums into `Float32Array` buffers: index = ((store x DEPTS + dept) x SERIES + series) x STRIDE + slot, DEPTS 8, SERIES 3, STRIDE 676; padding filled with 0 and never read; hourly rollups stride 169; totals in `Float64Array` | [prep] |
| 7 | `postMessage(result, [buffers])` transfers the memory (sender buffer becomes length 0). Typed arrays are not transferable; their `.buffer` is | [prep]; MDN [public] |
| 8 | Main thread drops results whose `requestId` is old; when all groups are done, `zone.run(...)` once; OnPush components redraw charts and virtual grid | [prep] |

Zone handling [prep]: worker listeners registered inside `zone.runOutsideAngular`, so worker messages do not trigger change detection; one `zone.run` re-enters at the end.

Cancel rules [prep]: abort stops the download; if the worker is already in the math, it finishes, posts, and the page drops the stale ID; `terminate()` used only for hung workers.

Per-store week data [prep]: the store list sends `{id, weekStartUtc, intervalsInWeek}` for each store; the browser cannot turn "Sunday 00:00 in America/Chicago" into UTC by `Intl` alone, so the server supplies it. District chart adds 40 stores by store-local hour (168 points). Grid row = store x department x day (40 x 8 x 7 = 2,240 rows, 25 hour columns for DST days; unconfirmed).

## 4.5 Failure handling [prep]

| Failure | Handling |
|---|---|
| 401 | Worker posts error with status 401; page runs one token refresh (single flight, shared promise); sends `{type:'token'}` to every worker; retries each failed group once |
| 5xx or network error | Group fails; normal error with retry button; groups that worked stay on screen, marked partial (unconfirmed) |
| Worker throws | Pool terminates and recreates it, retries the group once; second failure shows error |
| Worker hangs | 30 s per group; terminate, recreate, retry once |
| Workers not available (no `Worker`, CSP block) | Fallback: chunked main-thread path; reduces blocking but each 2.25 MB parse is still a long task (about 100-160 ms at 4x) |
| User leaves page | `ngOnDestroy` cancels all work and terminates workers |

## 4.6 Numbers, how measured [prep]

| Number | Before | After | How measured |
|---|---|---|---|
| Main-thread blocking after data arrives (sum of long tasks over 50 ms) | about 3,000 ms | about 150 ms (-95%) | Chrome DevTools Performance + Long Tasks API (`PerformanceObserver`), same 40-store QA data, CPU slowed 4x, median of 5 runs, main thread only |
| Longest single task | about 1,900 ms | about 80 ms | Same |
| Time from opening the view until it responds to clicks | about 6.5 s | about 2.8 s | Measured without throttling on a mid-range 4-core office laptop (pool of 3 workers), median of 5 runs (unconfirmed) |
| Worker pool size | | min(cores - 1, 4) | Code |
| Before-profile split (model, background) | 8 response handlers about 880 ms + final grouping task about 1,850 ms + render about 270 ms = about 3,000 ms | | Model |
| Result buffers | about 649 KB per 10-store group, about 2.6 MB for the district | | 10 x 8 x 3 x 676 x 4 bytes |

Public facts [public]: long task = 50 ms or more; blocking time = part over 50 ms (web.dev TBT); DevTools CPU throttling does not slow worker threads (Chromium issue) so total-time numbers must be unthrottled; `SharedArrayBuffer` needs cross-origin isolation (COOP/COEP); `navigator.hardwareConcurrency` may report fewer cores; structured clone copies by default; Angular 13 removed IE11.

## 4.7 Decisions and trade-offs [prep]

| Decision | Chose | Rejected | Why |
|---|---|---|---|
| Where CPU work runs | Web Workers (chunked main-thread as fallback) | main thread, server | Removes long tasks; no API change needed |
| Long-term home of the math | Browser now, server later | server now | API team's release already planned |
| Who fetches | Worker fetches (unconfirmed) | page fetches, HttpClient `responseType: 'arraybuffer'` + transfer | 18 MB text never lands on main thread; option 3 is what the prep would pick today |
| Workers | Pool of `min(cores - 1, 4)` | one | Groups in parallel; leaves a core for the page |
| Split | 4 groups of 10 stores | by series or day | Each call already returned a store group |
| Message format | Typed arrays + transfer | structured clone objects | Zero-copy; no per-row objects |
| Shared memory | Transfer | `SharedArrayBuffer` | Needs COOP/COEP; risky for embedded parts |
| Dates | `Date.UTC` index from each store's week start | `new Date()` per row | No object per row; DST-correct |
| Week length | Per store, padded stride 676 | per group | A group can mix zones |
| Precision | Float32 for series, Float64 for sums | Float64 only | Half the memory |
| Change detection | OnPush + listeners outside the zone + one `zone.run` | default | Avoids many full checks |
| Grid | Virtual scrolling for about 2,240 rows (unconfirmed) | render all | Only visible rows in the DOM |
| Charts | Main thread, hourly rollups | OffscreenCanvas | Charts were SVG/DOM (unconfirmed) |
| Stale work | Debounce + request IDs + AbortController + `cancelled` ack | ignore only | Old results never overwrite new |
| Browsers | Chrome and Edge (unconfirmed) | IE11 | Product list; IE11 lacks fetch and AbortController |
| Faster math | TypeScript | WebAssembly | Cost was parsing and objects, not arithmetic |

Known gaps [prep]: browser still downloads about 18 MB (server rollups are the real fix); no performance budget in the pipeline; no real-user timing; auth and error handling exist twice (interceptors and worker); fallback only covered by unit tests; no cache when switching back to a loaded week; no heap measurement per worker.

## 4.8 Testing, security, accessibility, deploy [prep]

- Tests: Karma and Jasmine (Angular default then; unconfirmed) on the pure module (normal week, spring and fall DST weeks, Arizona + Texas mix, missing intervals, nulls, rounding); "same answer" test that runs the old aggregation code and the new one on one fixture within float32 tolerance (relative error under 1e-5, unconfirmed); worker protocol test with fake `fetch` and `postMessage`; pool test with a fake `Worker`; real-browser check that `buffer.byteLength === 0` after transfer; performance script (5 runs, median) repeated by QA.
- Security: token held in worker memory only (or an HttpOnly cookie sent by same-origin fetch); Angular interceptors do not run in a worker, so the worker adds the header and sends 401s to the page; CSP `worker-src 'self'`, no `blob:` workers; no employee names in the view (unconfirmed).
- Accessibility: `aria-busy` on the region while loading; a polite live region says "Labor data loaded" once.
- Deploy: normal frontend release with the WFM web UI; optional settings flag to switch back to the main-thread path (unconfirmed); no server change.
- Lessons: profile first (first guess was API calls); know what blocks (waiting does not, running code does); moving work is not removing work; pure functions pay off; know tool limits (throttling does not slow workers).
