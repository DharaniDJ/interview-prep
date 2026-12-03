# Project 1: Spring Cloud services and the Kafka transactional outbox (Infor, February to May 2022), part 1 of 2 (sections 1 to 8)

Company, product and team background is in 00-context.md. This file describes the whole system and the whole team's work.

## 1. Summary

In early 2022 the Workforce Management team built new cloud services around the core product, starting with the shift billboard, where employees pick up open shifts or ask to swap and a manager approves. One approved change must reach the core schedule, the people concerned, a compliance record for US Fair Workweek laws, and sometimes payroll (premium pay). Five Spring Boot services pass events through Kafka: three publish and four consume, with Eureka, the config server and the gateway shared and run by the platform team. The first version saved the change and then sent a Kafka message, a dual write with no shared transaction, and a first staging drill showed it lost about 39,000 of about 45,000 events in a 15-minute Kafka outage. The team replaced it with a transactional outbox in a shared library: the change and the event row commit in one database transaction, a relay sends the row to Kafka and marks it sent only after the broker confirms, consumers skip event IDs they have already processed, and messages that cannot be processed go to a dead-letter topic. The same drill then lost 0 of about 45,000 events, at the cost of about 1.2 seconds at the 95th percentile from save to Kafka against about 50 milliseconds for a direct send. The design is at-least-once with duplicate-safe consumers. The outbox passed the staging drills in April 2022 and ran in the pilot (a limited rollout) until the period ended in May 2022; drill figures are in section 17.

## 2. Context and problem

### Before

- The core WFM product already existed. New cloud services were being built around it.
- Events between services were to be sent directly to Kafka after saving to the database.

### The dual-write problem

Saving to the database and sending to Kafka are two separate writes. There is no transaction across both.

| Order | What goes wrong |
|---|---|
| Save, then send | The service crashes between the two, or Kafka is down. The change is saved, the event is lost. |
| Send, then save | The save then fails and rolls back. Consumers act on a change that never happened. |
| Two-phase commit across database and broker | Kafka does not support XA. Even where it works, it ties every request to both systems being up. |

### Why a lost event is costly here

| Lost event | Effect |
|---|---|
| Schedule sync | The core schedule is wrong |
| Notification | A worker is not told about a shift |
| Compliance | Consent or notice time goes unrecorded; premium pay may be missed |
| Payroll sync | Premium pay is missing from a paycheck |

### First version and why it lost events

The first version saved the change in a transactional method, then after the method returned called the Kafka template's send, fire and forget. Four ways it breaks:

1. Crash between commit and send: the change is saved, the event never leaves.
2. Kafka down: the send puts the record in a memory buffer. After the delivery timeout (2 minutes by default) it fails. Nobody retries, so it is lost. A restart loses the whole buffer.
3. Blocked threads (a risk): if the producer has no metadata, send blocks up to the maximum block time (60 s by default) on the request thread. In the first drill it did not happen because the producer already had metadata and the buffer was not full, but a restart during an outage would hit it.
4. The reverse risk: if the service sends before commit and the commit then fails, consumers act on a change that never happened.

Arithmetic for the first drill (see section 17): 50 events a second for 15 minutes is 45,000 events. Kafka was blocked from minute 0 to minute 15. A send at minute t fails at t + 2. Sends from minutes 0 to 13 failed before Kafka returned: 13 times 60 times 50 is 39,000 lost (about 87%). Sends from minutes 13 to 15 were still buffered and went through: 2 times 60 times 50 is 6,000. Buffer check: 6,000 events of about 1 KB is about 6 MB, inside the 32 MB default buffer, so the buffer did not overflow first. This was found in the first drill in staging, not in production.

### After

Each publishing service has an outbox table in its own database. The event is saved with the change, sent later by a relay, and consumers skip repeats.

## 3. Goals, requirements and constraints

### Functional goals

- No lost events when Kafka is down.
- No lost events when a consumer is down.
- No double effect when an event is delivered twice (relay crash, consumer crash, rebalance).
- One shared piece that all three publishers can use.
- Events for one shift change stay in order.

### Non-functional goals

- The billboard keeps accepting changes during a Kafka outage.
- A delay of about a second from save to Kafka is acceptable. Notifications and compliance records need seconds, not milliseconds. The product owner agreed after seeing the numbers: about 50 ms direct but unsafe, about 1.2 s with the outbox.
- Tests must prove behavior under real failure, with counts.

### Constraints

- Kafka Connect and database log access were not set up for this, and log access needed database administrator approval. So change data capture (CDC) was not used.
- The platform team ran Kafka, Eureka and the config server. Services ran as Docker containers.
- The drills had to pass in staging in April 2022 before the pilot, which ran from late April to the end of May 2022.
- The first version of the outbox was kept small on purpose: polling, not CDC; JSON, not a schema registry; one active relay per service.

### Out of scope

- A database outage. If the publisher's database is down the write itself fails and the caller gets an error. There is nothing to lose because the save failed.
- Exactly-once delivery across a database and Kafka (not possible).
- Real-time delivery. It is about a second.

### What "during outages" covers

A Kafka outage, a consumer outage and a relay crash. Those are the three drills.

### Where the reliability requirement came from

From the product side and from the law (Fair Workweek: consent and notice times must be recorded and premium pay must be paid). "Reliable" was not defined at first. It was written down as three tests: no loss when Kafka is down, no loss when a consumer is down, and no double effect after a crash. Each test became a drill.

## 4. Users and use cases

| User | Use case |
|---|---|
| Employee | Sees an open shift, asks to pick it up or to swap with a coworker, receives a notification |
| Manager | Posts an open shift, approves or cancels a change |
| Support engineers | Check "was this event sent, and when?" from the outbox; replay from the dead-letter topic |
| Platform team | Runs Kafka, Eureka, the config server and the gateway |

Consent and notice records and premium pay on the paycheck serve compliance and payroll processes, which depend on these events (section 2). Stakeholders: the product owner for the billboard, the design lead, the platform team, QA, and the teams that owned the core schedule and payroll APIs.

The Fair Workweek rules are in 00-context.md. The compliance service must see every approval and every swap request, because employee-requested changes are exempt only when written consent is kept.

## 5. Architecture

### Components

| Component | Role | Technology |
|---|---|---|
| Billboard service | Open shifts, pickup and swap requests, approvals and cancels. Publishes 5 event types. | Spring Boot, PostgreSQL |
| Schedule-sync service | Calls the WFM core schedule API when a change is approved or cancelled. Publishes 2 event types (sync done, sync failed); only sync failed has a consumer. | Spring Boot, PostgreSQL |
| Notification service | Sends push and email to people. Consumes 5 billboard event types plus sync failed. Publishes nothing. | Spring Boot, push and email providers |
| Compliance service | Records consent and notice times; flags premium pay. Consumes 3 billboard event types. Reads the employee's neighbouring shifts from the WFM core schedule API (read only) for the rest rule. Publishes 1 event type (premium pay flagged). | Spring Boot, PostgreSQL |
| Payroll-sync service | Consumes premium pay flagged. Adds a premium-pay line to the WFM timecard through an internal WFM API. Publishes nothing. | Spring Boot |
| Outbox library (shared starter) | Auto-configuration, the publisher that adds an outbox row, the relay, the cleanup job, the idempotent handler, metrics | Spring Boot starter, versioned library |
| Outbox table (per publisher database) | Durable event store written in the business transaction | PostgreSQL |
| Processed-events table (per consumer database) | Event IDs already handled, for duplicate skipping | PostgreSQL |
| Relay | Polls the oldest pending rows, probes, sends, marks sent after the ack, pauses on failure | Scheduled job in the library, own Kafka producer |
| Lock table | One row per lock name so only one relay instance runs per service | ShedLock (JDBC) |
| Eureka (2 peers) | Service registry | Spring Cloud Netflix Eureka |
| Config server | Settings per service and profile, Git-backed, profiles dev, qa, staging, prod | Spring Cloud Config |
| Gateway | One front door: routes, token check, circuit breaker, retry for GET | Spring Cloud Gateway 3.1 with Spring Cloud LoadBalancer |
| Kafka | Events: 3 brokers, replication factor 3, min in-sync replicas 2 | Kafka |
| Monitoring | Backlog, lag, dead-letter alerts | Micrometer metrics scraped by the platform's monitoring |

Spring Boot 2.6 with Spring Cloud 2021.0 was current in February 2022. Since Spring Cloud 2020.0 the old bootstrap file is off by default, so clients use an import of the config server. Netflix Zuul, Ribbon and Hystrix were removed in 2020.0, so the stack uses Spring Cloud LoadBalancer and Resilience4j.

### Which service reads and writes what

| Service | Publishes | Consumes | Owns |
|---|---|---|---|
| Billboard | open shift posted, shift pickup requested, shift swap requested, shift change approved, shift change cancelled | nothing | Open shifts, requests, approvals |
| Schedule sync | schedule synced (audit only), schedule sync failed | shift change approved, shift change cancelled | Calls into the WFM core schedule |
| Notification | nothing | all 5 billboard types plus schedule sync failed | Push and email |
| Compliance | premium pay flagged | shift swap requested, shift change approved, shift change cancelled | Consent, notice times, premium-pay rules |
| Payroll sync | nothing | premium pay flagged | Adds a premium-pay line to the WFM timecard |

That is 5 + 2 + 1 = 8 event types, 3 publishers and 4 consumers.

Which consumer reads what matters for the count check (section 13):

| Consumer | Billboard event types it reads | Kind |
|---|---|---|
| Notification | All 5 (plus schedule sync failed) | Event consumer: each step is a message to a person |
| Compliance | 3 (swap requested, approved, cancelled) | Both: an append-only consent log (every event) and a current-state table (latest wins) |
| Schedule sync | 2 (approved, cancelled) | State consumer: only the latest state of a change matters |
| Payroll sync | 0 (reads premium pay flagged only) | Event consumer: each flag is one pay line |

### Text diagram

```
Mobile app / web
   |  HTTPS + OAuth 2.0 JWT
   v
Gateway (platform)                Eureka x2 (platform)       Config server (platform, Git-backed)
   |  billboard paths -> load-balanced route to the billboard service (LoadBalancer looks up Eureka)
   v
Billboard service -- one DB transaction --> PostgreSQL: shift change row + outbox row
   |
   |  Relay (one active per service, every 500 ms, oldest 300 pending rows)
   v
Kafka billboard events topic (key = shift change ID; open shift ID for "open shift posted")
   +--> Schedule-sync service --> WFM core schedule API --> outbox: schedule synced / sync failed
   +--> Notification service  --> push / email provider
   +--> Compliance service    --> consent + notice record --> outbox: premium pay flagged
                                 (also reads neighbouring shifts: WFM core schedule API, read only)
                                                                |
                                         Kafka compliance events topic
                                                                v
                                                  Payroll-sync service --> internal WFM timecard API
                                                                |  (premium-pay line, its own pay code)
                                                                v
                                                  WFM timecard --> timecards export (project 3) --> payroll

Every consumer: processed-events table + error handler + dead-letter topic named after the source topic
```

Partition count per topic: 12.

### How payroll gets the money

The payroll-sync service does not call payroll directly. It writes a premium-pay line on the employee's WFM timecard through an internal WFM API. Payroll already reads timecards through the timecards export (project 3), where the line shows up as its own pay code with a mapping entry per client. The export holds any line whose pay code has no client mapping, so adding that mapping is an onboarding step for each client. The 12 endpoints of project 3 are external only, so this internal API is not one of them.

The line carries a premium pay code and the hours of the affected shift. The premium multiplier (for example 1.25 in Chicago) lives in the per-location rule of the compliance service. Payroll turns the line into money through the client's pay-code mapping, so the compliance service never computes an amount. This matches project 3: the line is system-approved, carries the shift's work date and enters through the internal interface.

### Instances and concurrency

Each publishing service ran 2 to 3 instances, with one active relay per service (the lock row). Each topic has 12 partitions, so a consumer group has at most 12 consumer threads working at once. The thread count is sized for drill B (about 425 events per second consumed, section 17). The estimate assumes about 25 ms per event against a stub provider, so one thread handles about 40 events per second. 425 / 40 is about 11 threads, so each consumer group needs close to its 12-thread ceiling. The notification consumer is sized as 3 instances of 4 threads each (12 threads). The notification service publishes nothing, so the 2 to 3 instances above do not apply to it. In the drill load, the notification service reads all five billboard types, which gives its count of about 45,000; the other consumers' counts in the count check are the shares of the load that carry their event types.

### Where the premium-pay flag comes from

The compliance service decides from its current-state table, not from the consent log. So a late "approved" that arrives after "cancelled" cannot flag pay for a cancelled change.

### Environments

Dev, then QA, then staging (where the drills ran), then the pilot. What differs by environment is in section 8.5.

## 6. Data model

### 6.1 The event envelope

Every event is a JSON document with these fields:

| Field | Meaning |
|---|---|
| Event ID | Unique ID (UUID). Consumers use it to skip repeats. |
| Event type | One of the 8 types |
| Version | Schema version, 1 |
| Occurred at | Time stamp |
| Aggregate type | The kind of thing the event is about (shift change, or open shift) |
| Aggregate ID | The Kafka key. All events for one shift change go to one partition, in order. |
| Aggregate version | Goes up by one on each change. Events carry the full current state of the change. |
| Tenant ID | Infor's cloud is multi-tenant. It is in the envelope and in a Kafka header. |
| Payload | Shift ID, store ID, from-employee ID, to-employee ID, change type (swap or pickup), initiated by (employee or manager), shift start, approved at |

Example (an approved swap): event type "shift change approved", aggregate type "shift change", aggregate ID "sc-88213", aggregate version 4, tenant "tenant-retail-01", payload with shift "sh-5512", store "st-0412", employees "e-10021" and "e-10377", change type swap, initiated by employee, shift start 2022-04-15 14:00 at UTC minus 5, approved at 2022-04-12 09:15:02 UTC.

Payload of each event type (the fields follow the envelope above and hold what the consumers need):

| Event type | Aggregate type and key | Payload fields |
|---|---|---|
| Open shift posted | Open shift; open shift ID | Open shift ID, store ID, shift start and end, role or skill needed, posted by (manager ID), posted at |
| Shift pickup requested | Shift change; shift change ID | Shift change ID, open shift ID, shift ID, store ID, requesting employee ID (the from-employee), change type "pickup", initiated by "employee", requested at |
| Shift swap requested | Shift change; shift change ID | Shift change ID, shift ID, store ID, requesting employee ID, coworker ID (the to-employee), change type "swap", initiated by "employee", shift start, requested at |
| Shift change approved | Shift change; shift change ID | The example above: shift ID, store ID, both employee IDs, change type, initiated by, shift start, approved at, approved by (manager ID) |
| Shift change cancelled | Shift change; shift change ID | Shift change ID, shift ID, store ID, employee IDs, change type, initiated by, shift start, cancelled at, cancelled by (manager or employee) |
| Schedule synced | Shift change; shift change ID | Shift change ID, shift ID, the core schedule version that was written, synced at |
| Schedule sync failed | Shift change; shift change ID | Shift change ID, shift ID, ID of the stuck event, first failure time, number of attempts, reason class ("core unavailable") |
| Premium pay flagged | Shift change; shift change ID | Employee ID, work date of the shift, a premium pay code, hours of the affected shift, system-approved true, reason ("late employer change" or "short rest"), source shift change ID, shift ID, store ID |

"Premium pay flagged" holds everything the payroll-sync service needs to write one timecard line (employee, work date, pay code, hours, system-approved), which is what the timecard needs (project 3). The reason and the source shift change ID are there for audit. "Schedule synced" is a record that the core schedule was written. It is kept for audit and support, read from the outbox table and the topic, and no service consumes it in the first version. The drill counted it as outbox rows against the topic's offsets, since no consumer database holds it (section 13). "Schedule sync failed" is the one sync event that has a consumer: the notification service.

Rules:

- The aggregate version lets a state consumer (schedule sync, compliance's current-state table) ignore an older version, because only the latest state matters. An event consumer (notifications, the consent log) must not drop it (section 10).
- The payload has IDs only. No names, phone numbers or emails. The notification service looks up contact details itself.
- Schema changes are additive only. New optional fields are fine. Never rename or remove. A breaking change gets a new version and both are supported for a while. Spring Boot's JSON setup ignores unknown fields by default. There is no schema registry in the first version. JSON was chosen because it is easy to read in the dead-letter topic and in logs.
- Keys: request, approval and cancel events use the shift change ID as the key. "Open shift posted" happens before any change exists, so it uses its own aggregate type (open shift) and the open shift ID as the key.
- Why full state and not "something changed": consumers do not need to call back to the billboard. If they had to, a billboard outage would block them.

### 6.2 The outbox table (PostgreSQL, created by a Flyway migration)

| Column | Type | Meaning |
|---|---|---|
| Sequence | big serial, primary key | Send order |
| ID | UUID, unique | The event ID |
| Aggregate type | text up to 64 | Kind of aggregate |
| Aggregate ID | text up to 64 | Kafka key |
| Event type | text up to 64 | Type |
| Payload | JSONB | The full envelope |
| Tenant ID | text up to 64 | Tenant |
| Created at | timestamp with time zone, default now | When saved |
| Status | text up to 16, default pending | pending, sent or parked |
| Attempts | integer, default 0 | Used only for metrics and the stuck-row alert. The relay adds one to the head row each time a run fails at that row (flow B, step 6). |
| Sent at | timestamp with time zone | When Kafka confirmed |

Indexes:

- A small partial index on the sequence column containing only pending rows. The relay query is an index scan and the index stays tiny because pending rows are few.
- A partial index on the sent-at column for rows with status sent, so the cleanup job does not scan the table.

Design notes:

- The relay query reads only rows with the pending status, so a row set to the parked status is skipped. A person sets a row to parked with a hand-run database update after reading it (runbook, section 15). Setting it back to pending to retry it is the same kind of update. Parking breaks order for that one change, so a person decides.
- There is no per-row "next attempt" time on purpose. Backoff is for the whole relay. A per-row retry time would let newer rows for the same change go first.
- Why a sequence and an ID: a UUID has no order. The sequence gives the order rows were inserted.
- The column names differ slightly from the Debezium outbox defaults (id, aggregate type, aggregate ID, type, payload). Debezium's Outbox Event Router can map column names in configuration, so a later move to CDC needs configuration, not a schema change. Debezium reads real tables from the database log, so a view would not work. With Debezium the relay and the sent update go away; the usual pattern is insert, then delete.

### 6.3 The processed-events table (per consumer database)

| Column | Type | Meaning |
|---|---|---|
| Event ID | UUID, primary key | The ID of an event already handled |
| Processed at | timestamp with time zone, default now | When |

Retention: keep IDs longer than the longest redelivery window, which is Kafka retention (7 days) plus outbox retention (7 days), so a minimum of 14 days. Delete older rows in chunks. A replay older than that would rely on the state consumers' version check.

### 6.4 The lock table

ShedLock keeps one row per lock name: name (primary key), lock until, locked at, locked by. It lives in each publisher's database and is created by a Flyway migration.

### 6.5 The notification-sent table

Each notification consumer keeps a table of event ID and status with four states:

| State | Meaning |
|---|---|
| pending | A call is in flight, or the service crashed mid-call |
| done | Sent |
| unknown | Timed out, so maybe sent |
| failed | The provider said no, or the service never connected, so it was surely not sent |

### 6.5a Example records

Built from the approved-swap example (event ID "9f2c...e1", shift change "sc-88213", version 4):

| Table | Example row |
|---|---|
| Outbox | sequence 101234; ID "9f2c...e1"; aggregate type "shift change"; aggregate ID "sc-88213"; event type "shift change approved"; payload the full envelope; tenant "tenant-retail-01"; created at 2022-04-12 09:15:02 UTC; status "pending"; attempts 0; sent at empty. After the relay: status "sent", sent at 2022-04-12 09:15:03 UTC |
| Processed events (compliance database) | event ID "9f2c...e1"; processed at 2022-04-12 09:15:04 UTC |
| Notification-sent | event ID "9f2c...e1"; status "done" (a timed-out push would show "unknown") |
| Lock | name "outbox-relay"; lock until 2022-04-12 09:20:03 UTC; locked at 2022-04-12 09:15:03 UTC; locked by the instance name |
| Drill ID table (drill A window) | event ID "9f2c...e1"; event type "shift change approved" (one row per outbox event in the window, about 45,000 rows) |
| Dead-letter record | Topic: the billboard events dead-letter topic; same partition number as the source; key "sc-88213"; value the original envelope; headers: original topic, original partition, original offset, original consumer group, exception class, exception message, first and last stack frames |

### 6.6 Other records

- The compliance service has an append-only consent log (every event, keyed by event ID) and a current-state table (highest version wins).
- The notification service keeps a small table of the latest version it has seen for each change.
- Retention: sent outbox rows are deleted after 7 days. Kafka keeps events 7 days (the Kafka default log retention of 168 hours, which the platform kept). Dead-letter topics use the same 7 days and the same partition count as their source topic. The consent log and the current-state table of the compliance service are the legal record of consent and notice times, so they are kept for years: the design keeps them at least 3 years and never cleans them with the 7-day outbox job or the 14-day processed-events job. Chicago's ordinance sets its own record-keeping period for employers, which the real value follows.
- Table growth: each event makes three row versions in PostgreSQL: the insert, the update to sent and the delete. The update changes the status column, which is in the partial index, so it cannot be a cheap in-place (HOT) update.

## 7. Interfaces

### 7.1 Client to services

- Mobile app and web call the gateway over HTTPS with an OAuth 2.0 JWT.
- Two routes were configured: a billboard path to the billboard service, and a notifications path (notification preferences) to the notification service. Both strip the first path segment and use a load-balanced address, which means "ask Spring Cloud LoadBalancer, which asks Eureka". The billboard route also has a circuit breaker with a fallback route, and a retry filter.
- Retry filter: GET only, on server errors (5xx), 2 retries (the filter's default is GET only, 3 retries, on 5xx; the team set 2). A POST such as "approve" is retried only by the client, with an idempotency key, because a retried POST could double-approve.
- Client calls of the billboard service (the same pattern as the project 3 APIs):

| Action | Method and meaning | Who may call | Key header | Success | Errors |
|---|---|---|---|---|---|
| Post an open shift | POST, creates an open shift | Manager of that store | Idempotency key | 201 | 400 bad body, 401 no token, 403 wrong role or store, 422 same key with a different body |
| Request a pickup | POST, creates a pickup request on an open shift | Employee of that store | Idempotency key | 201 | 403, 404 unknown open shift, 409 shift already taken, 422 |
| Request a swap | POST, creates a swap request with a coworker | Employee of that store | Idempotency key | 201 | 403, 404, 409, 422 |
| Approve | POST, approves a change | Manager of that store | Idempotency key | 200 | 403, 404, 409 already approved, cancelled or taken, 422 |
| Cancel | POST, cancels a change | Manager, or the employee who asked | Idempotency key | 200 | 403, 404, 409 already cancelled, 422 |
| List open shifts | GET | Any employee of the store | None | 200 | 401, 403 |

  The idempotency key is a client-made UUID in a header. The billboard stores it with a hash of the request body and the result. The same key and the same body return the same result and change nothing again. The same key with a different body returns 422. If two managers approve the same change at once, the row lock makes the second wait; when it runs it sees the change is already approved and answers 409 with the current state, and no second event is written. The second manager has a different key, so the key alone does not stop this; the row lock and the status check do.
- The gateway checks the JWT (Spring Security resource server). It sets a tenant header from the token claim and removes any tenant header the client sent, so a client cannot pretend to be another tenant.

### 7.2 Events

- Two topics are named in the design: a billboard events topic (key = shift change ID, or open shift ID for "open shift posted") and a compliance events topic (premium pay flagged). One topic per publisher, not one per event type, because order for one shift change (requested, then approved, then cancelled) holds only inside one partition of one topic. Each topic has a dead-letter topic named after it.
- Each Kafka record has a key (the aggregate ID), the JSON envelope as the value, and event ID and tenant ID headers.
- Contract: a JSON Schema file for each event type in a shared repository. In the first version the schema files are a convention checked in code review. The publisher integration test checks the one record it writes (key and headers) and consumer unit tests parse sample events, but no build step checks every event type against its schema. Contract tests in every publisher and consumer build are future work (section 19). There is no registry.

### 7.3 Calls to other systems

| From | To | Call | Duplicate control |
|---|---|---|---|
| Schedule-sync service | WFM core schedule API | Conditional update on the shift's version: the update applies only if the shift's version in the core schedule is still the version the service read | The conditional update, plus an idempotency key where the API takes one. Response classes (section 9.4): success; a failed condition comes back as a conflict (409) and is permanent; any other 4xx is permanent; 5xx and timeouts mean the core is down. |
| Compliance service | WFM core schedule API | Read the employee's neighbouring shifts (read only, no key needed) | A read has no effect to repeat. If the core is down, the read follows flow D's error classes (retried in place; other errors go to the dead-letter topic), so the flag is delayed, not lost |
| Payroll-sync service | Internal WFM timecard API | Add a premium-pay line | Idempotency key (the event ID) |
| Notification service | Push provider | Send a push | No key available, so a timeout is treated as unknown |
| Notification service | Email provider | Send an email | Idempotency key (the event ID) |

The WFM APIs (core schedule and timecard) and the email provider are the main calls that take an idempotency key header carrying the event ID. The event ID is a UUID created when the outbox row is written. Each side stores it with the effect: the consumer in its processed-events table, the receiving system in its own store. The key travels in an idempotency key header and carries the event ID. A receiver keeps keys at least as long as the longest redelivery window, 14 days, to match the processed-events retention. The push provider has no such key.

### 7.4 Producer settings used by the relay's own producer

| Setting | Value | Why |
|---|---|---|
| Acknowledgements | all | A write is confirmed only when all in-sync replicas have it |
| Idempotence | on, set explicitly | Stops duplicates and reordering from producer retries. Needs acknowledgements all, retries above 0 and at most 5 in-flight requests per connection |
| Retries | maximum integer | Kafka retries inside the delivery timeout |
| Max in-flight requests per connection | 5 | Idempotence needs 5 or less |
| Max block time | 5 s (default 60 s) | Fail fast when no metadata |
| Request timeout | 30 s (the default) | Kafka advises keeping it above the broker's replica lag limit (30 s since Kafka 2.5) |
| Delivery timeout | 60 s (default 120 s) | Must be at least linger plus request timeout (0 + 30 s) |
| Serializers | String for key and value | JSON is a string |

Why the request timeout stays at 30 s: below the broker's replica lag limit the producer can give up on a request the broker would still complete and retry it for nothing. Idempotence would drop those duplicates, but there is no reason to cause them.

Why the settings are explicit: before Kafka 3.0 the acknowledgements default was 1 and idempotence was off. In 3.0 the defaults became all and on. The 3.0.0 and 3.1.0 clients had a bug where the new idempotence default was not applied unless set (fixed in 3.0.1, 3.1.1 and 3.2.0). Setting both explicitly means behavior does not depend on the client version or the bug.

## 8. Configuration, flags and environments

### 8.1 Config server

- A Git-backed repository with profiles dev, qa, staging and prod.
- Each service has its name and an import of the config server. There is no "optional" prefix, so a missing config server fails startup (fail fast).
- Retry on startup needs the spring-retry library: 10 attempts, first wait 1 s, multiplier 1.5, maximum wait 2 s. Waits are 1, 1.5, then 2 s each: 1 + 1.5 + 7 times 2 is 16.5 s before the client gives up.
- Choice: fail fast with retry. A publisher that starts with wrong Kafka or database settings is worse than one that does not start. Retry covers a config server restart.
- Secrets (database passwords, Kafka credentials) are not in Git. They come from the platform's secret store.
- Refresh: beans marked refreshable and configuration properties reload on the actuator refresh endpoint. Spring Cloud Bus can broadcast it. Only safe settings (feature flags, timeouts) are refreshed. Connection settings such as Kafka servers or the database URL need a restart and are kept out of refresh.

### 8.2 Relay and outbox settings (per service, in the config server)

| Setting | Value |
|---|---|
| Poll style | Fixed delay of 500 ms after each run ends |
| Batch size | 300 oldest pending rows |
| Lock | ShedLock, lock at most 5 minutes, times from the database clock |
| Relay producer overrides | The relay-only producer settings of section 7.4, bound as a map so dotted keys stay whole |
| Topic per aggregate type | Configured per service |
| Relay backoff | 1, 2, 4, 8, 16, then 30 s maximum, for the whole relay |
| Cleanup | Daily job, deletes sent rows older than 7 days in chunks of a few thousand |

The relay producer is built from Boot's Kafka properties (bootstrap servers, TLS, SASL) with the relay overrides on top. It is not registered as a producer factory or Kafka template bean on purpose: Boot backs off its own defaults when it sees one, and the dead-letter recoverer needs Boot's default template. Boot's own producer settings keep their defaults for every other template.

### 8.3 Consumer settings

- Listener acknowledgement mode is manual, so the offset commit sits right after the database commit in the code.
- Spring Kafka already turns off Kafka's auto commit and commits after the listener returns (since 2.3), so the default would also have worked.
- Schedule sync uses 50 records per poll and a 2 s HTTP timeout (section 10).

### 8.4 Kafka platform

3 brokers, replication factor 3, min in-sync replicas 2. With acknowledgements all, one broker can fail with no data loss and no stop. If two fail, writes stop instead of risking loss. TLS and SASL with one identity per service.

### 8.5 What differs by environment

| Environment | What runs there | Provider and data | Who deploys | Drills |
|---|---|---|---|---|
| Dev | The services with the dev profile of the config server | Stub providers and synthetic data, a single small Kafka | The team through the build pipeline | No |
| QA | The services with the QA profile | Stub providers and synthetic test data, API tests run here | The pipeline (project 3 pattern) | No |
| Staging | The services with the staging profile, Kafka with 3 brokers | Push and email provider is a stub; load script replays anonymized billboard events (anonymized replayed events) | The pipeline, through a release job | Drills A, B and C |
| Pilot (production) | The services with the prod profile, a limited rollout | Real providers | The platform team (production deploys are theirs) | No |

What differs per profile: Kafka broker addresses and credentials, the database URL and credentials, the push and email provider endpoints and keys, the gateway token issuer, and the log level. The relay, retry, cleanup and timeout settings are the same in every profile, so the drills in staging test the settings that production uses.

Sections 9 to 22 are in 01-spring-cloud-kafka-outbox-part-2.md.
