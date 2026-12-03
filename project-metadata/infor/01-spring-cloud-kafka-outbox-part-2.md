# Project 1: Spring Cloud services and the Kafka transactional outbox, part 2 of 2 (sections 9 to 22)

Sections 1 to 8 are in 01-spring-cloud-kafka-outbox-part-1.md. Company background is in 00-context.md.

## 9. End-to-end flows

### 9.1 Flow A: an approved shift change reaches every consumer

Trigger: a manager approves a shift change.

1. Gateway: receives the HTTPS request, checks the JWT, sets the tenant header from the token claim (removing any client-sent one), and routes to the billboard service through the load balancer, which looks up an instance in Eureka.
2. Billboard service: starts one database transaction and locks the shift change row for update (a row lock, so only one writer per change at a time). Two approvals of the same change cannot commit in parallel, so sequence order matches real order for each change.
3. Billboard service: applies the approval and raises the aggregate version by one. Saves the change.
4. Outbox publisher (from the library): in the same transaction and connection, inserts one outbox row holding the envelope. It only inserts and never talks to Kafka. If the transaction rolls back, the event row is gone too. Commit saves both rows or neither.
5. Billboard service: returns success to the caller. Kafka is not involved yet.
6. Relay (see flow B): picks the row up about half a second later and sends it to the billboard events topic with the shift change ID as key.
7. Consumers (flow C): schedule sync, notification and compliance each read the event.
8. Schedule-sync service: calls the WFM core API; publishes "schedule synced" (kept for audit and support; no service consumes it) or "sync failed" (read by the notification service) through its own outbox.
9. Compliance service: records consent and notice time; if the employer made a late change, publishes "premium pay flagged" through its own outbox.
10. Payroll-sync service: reads "premium pay flagged" and adds a premium-pay line to the WFM timecard. The timecards export (project 3) carries it to payroll.

Decision points: step 2 decides ordering per change (the row lock). Step 4 decides atomicity (one transaction). Step 6 decides when the event leaves.

```
Client   Gateway   Billboard svc      DB (change+outbox)   Relay    Kafka   Consumers
  |--POST--->|--route-->|--begin/lock------>|                 |        |        |
  |          |          |--save change+row->|                 |        |        |
  |<-------- 200 -------|--commit---------->|                 |        |        |
  |          |          |                   |<--poll 500 ms---|        |        |
  |          |          |                   |--oldest 300---->|--send->|--ack-->|
  |          |          |                   |<--mark sent-----|        |--poll->|
```

Failure paths: Kafka down at step 6 (flow B); a consumer down at step 7 (flow D); a database down at step 2 (the write fails, the caller sees an error, nothing is lost).

### 9.2 Flow B: the relay loop

Three rules shape the relay:

1. Order first. Always send the oldest pending rows. On any failure, pause the whole relay, then start again from the oldest row. No row gets its own retry time.
2. No open transaction while waiting for Kafka. Read the batch in a short query, send with no transaction open, mark the sent rows in a second short transaction.
3. Fail fast. The relay has its own producer with short timeouts and checks the first record before sending the rest.

Trigger: a scheduled run, 500 ms after the previous run ended.

1. Lock provider: ShedLock lets one instance per service take the run. It takes a lock row with a short update, runs, and releases it. The lock-at-most time of 5 minutes is well above the worst batch.
2. Relay: if the instance is inside a pause, return.
3. Relay: short query for the oldest 300 pending rows ordered by sequence, with no row locks. If empty, return.
4. Relay: send the first record and wait for the ack. This is the probe. If Kafka is down it fails within a minute, not hours.
5. Relay: send the remaining records, flush, then read the results in sequence order. Stop at the first failure.
6. On any failure, the attempts column of the head row goes up by one, the failure counter goes up and the whole relay pauses for 1, 2, 4, 8, 16, then 30 s. A failure metric is recorded. If the thread was interrupted (shutting down) the interrupt flag is kept.
7. Finally, in a short transaction: update the rows that were acknowledged to sent with the sent-at time, only where the status is still pending (the fencing rule).
8. On success the failure counter resets.

Each producer record has the topic for the aggregate type, the key (aggregate ID), the payload, and the event ID and tenant ID headers.

```
Relay                      DB                      Kafka
  |--oldest 300 pending---->|                        |
  |<--rows------------------|                        |
  |--send row 1 (probe)------------------------------>|
  |<--ack---------------------------------------------|
  |--send rows 2..300, flush------------------------->|
  |<--acks in order-----------------------------------|
  |--mark acked rows sent where still pending-------->|(DB)
  (on failure at row k: mark rows before k, pause 1..30 s, restart from oldest)
```

Points to know:

- Why backoff is relay-wide: suppose row 50 fails and gets its own "retry in 8 seconds". A new row 400 for the same change is saved a second later. The next run would send row 400 first, and Kafka would get "cancelled" before "approved". With a relay-wide pause the next run starts at row 50 again. Nothing newer can go first.
- Why no Postgres advisory lock: a session advisory lock is owned by one database connection. With a connection pool the lock, the read, the mark and the unlock can each borrow a different connection. An unlock on the wrong one does nothing, so the lock stays on a pooled connection, every later run gives up and the relay stops in silence. The transaction-level version would need a transaction open for the whole run, which breaks rule 2. So ShedLock alone.
- If two runs ever overlap (a run longer than 5 minutes, which the timeouts rule out): both read from the oldest pending row and send in sequence order. The first copy of each event still arrives before any newer event for the same change. The rest are duplicates and consumers skip them. The "still pending" condition on the update is the fencing rule: a late run cannot change a row that has moved on, for example one a person set to parked. That is also why the design does not use "for update skip locked": it is for parallel workers, and it would make a second run send the next rows ahead of the locked ones, which breaks order.
- The pause is per instance. It lives in one instance's memory. If ShedLock hands the next run to another instance, that instance has no pause and probes at once. With 2 or 3 instances that means a probe every few seconds, not every 30. Each probe is one record, so it is harmless, and order is still safe. If it mattered, the pause time could live in a one-row table.
- A row whose aggregate type has no topic: building the record fails, the relay pauses, and the row blocks the queue. The oldest-pending alert fires. Better: check at startup that every aggregate type in the configuration has a topic.
- Why no open transaction: a transaction held while Kafka is slow keeps a database connection busy and holds back vacuum, so dead rows pile up.
- Mark sent only after the broker ack: if the relay dies after sending but before the update, the rows stay pending and go again on the next run, before any newer row. Consumers skip them. That is the at-least-once part.
- Partial failures: the idempotent producer keeps order inside a partition across its own retries. In a rare case a later record in another partition is already acked when an earlier one fails. It is sent again next run and consumers skip it. A state consumer's version check is the last guard.
- The relay is a background thread. If send waits for metadata, no user request waits. That was a risk in the first version, where send ran on request threads.
- Why the first-record probe and the 5 s block time: with no topic metadata (a new relay instance, or a restart during an outage) each send blocks up to the maximum block time. The timeout comes back as a failed future, so a plain loop keeps going: 300 times 60 s is 5 hours. The probe and the 5-second limit stop that.
- Throughput: the fixed delay waits 500 ms after each run ends, so throughput is 300 / (0.5 s + batch time). The drill drained about 300 events a second, so a batch took about half a second.
- Worst batch: a 60 s probe plus a 60 s flush is about 2 minutes, under the 5-minute lock.
- Probe rate during a Kafka outage with metadata cached: up to 60 s for the probe to fail plus up to 30 s pause, about one probe every 90 s per instance.
- Sequence is assigned at insert, not at commit, so the relay can see sequence 101 before 100 for two different changes. That is fine because the relay reads all pending rows from the oldest, not "everything after the last sequence", so 100 goes on the next run. For one change it cannot happen because the row lock makes its writes commit one after another.

Decision points: step 3 decides the order (oldest first, by sequence); step 4 (the probe) decides whether the rest are sent; step 5 stops at the first failure; step 6 sets the pause; step 7 decides when a row counts as sent (only after the broker ack).

### 9.3 Flow C: a consumer handles an event

Trigger: a record arrives on the topic for the consumer's group.

1. Listener: parses the JSON envelope. Bad JSON throws an invalid-event error that is not retryable.
2. Idempotent handler: in one local transaction inserts the event ID into the processed-events table with "on conflict do nothing". One row inserted means a new event: run the business change. Zero rows means a duplicate: skip it.
3. Business step: apply the change in the same transaction (compliance writes its log, schedule sync calls the core API and records the result, and so on).
4. Commit the database transaction.
5. Listener: acknowledge, which commits the Kafka offset only after the database commit. A crash between the two means a redelivery, which is then skipped.

Why "on conflict do nothing" and not catching the duplicate-key error: in PostgreSQL a primary-key error aborts the whole transaction. With JPA it also shows up only at flush, after the business change already ran. The conflict clause plus the row count is clean. If two instances get the same event during a rebalance, the second insert waits on the unique index, then sees the conflict.

Database side effects (compliance, schedule sync's own records) are fully duplicate-safe, because the ID and the change commit together.

Skipped still means processed. An event a consumer ignores (an older version in schedule sync, a late approval in notifications) still inserts its processed-events row. Otherwise the count check comes up short.

```
Kafka        Listener        Idempotent handler        Consumer DB
  |--record---->|--parse------->|                         |
  |             |               |--insert ID on conflict->|
  |             |               |<--1 row (new) / 0 (dup)-|
  |             |               |--business change------->|
  |             |               |--commit---------------->|
  |<--ack/offset commit---------|                         |
```

Decision points: step 2 (the insert with "on conflict do nothing" and its row count) decides new or duplicate; step 5 decides when the offset is committed.

### 9.4 Flow D: a consumer or dependency is down

- Consumer down for an hour (drill B): events wait in Kafka (retention 7 days). When the consumer returns it reads from its last committed offset and catches up.
- Short errors: Spring Kafka's default error handler retries a failed record with exponential backoff (waits 1, 2, 4, 8, 16, 32 s: 6 retries after the first try, 7 attempts, about 63 s in total), then calls the dead-letter recoverer, which publishes to the dead-letter topic on the same partition number.
- Bad data (invalid-event error): no retry, straight to the dead-letter topic.
- The WFM core API down (schedule sync): the error is classified. "The core is down" (connect or read timeout, 5xx from the core API, or an open circuit breaker, looking through wrapped causes) is retried in place with a fixed 30 s wait and unlimited attempts. Any other error (a 4xx, a failed conditional update such as 409, a bug) uses the default 6 retries and then the dead-letter topic with an alert. If the exception type changes, the retry count resets and a new backoff is chosen (so a core that returns but now answers 409 starts a fresh count).
- While stuck: the same record is retried every 30 s, so the partition waits and order is kept. The dead-letter topic stays empty. A circuit breaker on the core API stops hammering it. Another option is to pause the listener container until the breaker closes. After about 5 minutes stuck, schedule sync publishes one "schedule sync failed" event through its own outbox in a separate transaction. A small marker row keyed by the event ID makes sure it is published once, not on every retry. The notification service then tells the manager the change has not reached the schedule yet. When the core is back the partition moves on. Nothing is lost, only late.
- Only the head event is flagged. "Sync failed" covers the event being retried. Changes queued behind it are not flagged one by one. The consumer-lag alert is the real outage signal.
- Why not send good events to the dead-letter topic during an outage: sending 180,000 good events there and replaying them by hand would also mix up their order.

Decision points: the error classification decides retry in place (the core is down) or retry then dead-letter (anything else); invalid-event errors skip retry and go straight to the dead-letter topic.

### 9.5 Flow E: a push notification (external side effect)

1. Listener: parses the event.
2. Notification service: claims the event in its own short transaction: inserts pending, or sets failed back to pending, and gets the old state.
3. Decision: if the old state was done, unknown or pending, it must not push again (maybe sent). It marks pending as unknown through the idempotent handler and acknowledges.
4. Otherwise (a new row, or failed, which was surely not sent): send the push with a short HTTP timeout.
5. Success: mark done through the idempotent handler.
6. Timeout (maybe delivered): mark unknown, count it in a metric, no exception. No retry, no dead-letter topic. A daily report lists unknown rows. The employee still sees the change in the app.
7. Refused or no connection (surely not sent): mark failed and throw, so normal backoff and then the dead-letter topic apply.
8. Acknowledge.

Why the timeout is handled inside the listener: an exception would reach the error handler and cause retries, and a dead-letter replay would push again. With a timeout that reached the error handler and no key, 6 retries could mean up to 7 pushes. A redelivery that finds pending treats it as maybe sent and skips it. There is no "check the provider's status" step because FCM and APNs have no lookup for "was message X delivered?".

Decision points: step 2 (the claim) and step 3 (the old state) decide "maybe sent"; step 6 (timeout) records unknown; step 7 (refused) decides a retry through the error handler.

### 9.6 Flow F: late or out-of-order events

The relay rules stop reordering at the source. This is only the last guard, and it depends on the consumer:

| Consumer | On an older version | Why |
|---|---|---|
| Schedule sync | Ack and ignore | Only the latest state belongs in the core schedule |
| Compliance, current-state table | Keep the higher version | Same reason |
| Compliance, consent log | Always append (keyed by event ID) | The law needs a record of every request and approval |
| Notifications | Keeps a small latest-version-per-change table from the events it reads. If the change is already cancelled, skip the push for the late approval | Telling someone "approved" after "cancelled" is wrong |

Why not "wait for the missing version": the missing event is usually behind the late one in the same partition. Retrying the late one would block the partition, so the missing one would never arrive.

Why order matters: if "cancelled" arrives before "approved" a consumer could think the swap is on. Compliance would record consent for a swap that did not happen. The schedule would be wrong. Ordering is kept by four things: the key is the shift change ID, only one relay per service sends in sequence order, any failure restarts from the oldest row, and the idempotent producer keeps order inside a partition even when it retries.

Two employees asking for the same open shift: different changes have different keys and may be in different partitions, but only one can be approved. The billboard locks the open shift row when a manager approves, so the second approval fails. Schedule sync then gets one approval for that shift. For extra safety its core API call is a conditional update on the shift's version.

Decision points: the consumer decides per type (table above) whether to drop an older version; the key decides the partition and so the order.

### 9.7 Flow G: service start-up and discovery

1. A service starts, imports its settings from the config server (retries up to about 16.5 s, then fails to start).
2. It registers with Eureka and sends a heartbeat every 30 s.
3. The gateway asks the load balancer, which reads Eureka's list (cached) to pick an instance.
4. On shutdown a graceful service deregisters.

Eureka details: two peer instances. A new instance can take up to 3 heartbeats to be visible to all clients. An instance expires after 90 s without a heartbeat. Clients refresh their registry copy every 30 s, and Spring Cloud LoadBalancer also caches the list (35 s by default). The server has a 60 s eviction timer and a 30 s response cache. So a crashed instance can stay in a caller's list for a few minutes: 90 + 60 + 30 + 30 + 35 = 245 s (about 4 minutes) with normal lease expiry, and up to 180 + 60 + 30 + 30 + 35 = 335 s (about 5.6 minutes) if expiry takes twice the lease, which Eureka's own code notes can happen. Mitigations: graceful shutdown, the gateway's retry filter for GET, and a circuit breaker.

Self-preservation: if Eureka gets far fewer heartbeats than expected (below 85% by default) it stops expiring instances, assuming a network problem and not a mass crash. That is safer than wiping the registry, but stale entries stay longer, and callers must handle a dead instance anyway.

Decision points: the heartbeat count decides expiry (90 s without one); the 85% rule decides self-preservation.

### 9.8 Flow H: a manager posts an open shift

Trigger: a manager posts an open shift in the billboard.

1. Gateway: checks the token and routes to the billboard service, as in flow A.
2. Billboard service: in one transaction saves the open shift and writes one outbox row for "open shift posted". The event uses its own aggregate type (open shift) and the open shift ID as the Kafka key, because no shift change exists yet.
3. Relay: sends it to the billboard events topic (flow B).
4. Notification service: reads the event and sends push and email (flow E). It tells the eligible employees of that store (those whose role or skill matches the open shift).
5. Other consumers: schedule sync and compliance do not read this type, so nothing else changes.

Failure path: the same as flow A. If Kafka is down the open shift is saved and the event waits in the outbox.

Decision points: step 2 decides the key (open shift ID); step 4 decides who is told.

### 9.9 Flow I: an employee asks to pick up a shift

Trigger: an employee asks to pick up an open shift.

1. Billboard service: in one transaction saves the pickup request as a shift change (version 1) and writes an outbox row for "shift pickup requested", keyed by the shift change ID.
2. Relay: sends it to the billboard events topic.
3. Notification service: tells the manager of the store that a pickup request is waiting, and the requesting employee that the request was received.
4. Schedule sync and compliance do not read this type. The core schedule changes only when a manager approves (flow A).

Decision points: step 1 decides the key and the version; the approval later decides whether the core schedule changes.

### 9.10 Flow J: an employee asks to swap with a coworker

Trigger: an employee asks to swap a shift with a coworker.

1. Billboard service: in one transaction saves the swap request and writes an outbox row for "shift swap requested", keyed by the shift change ID. The payload holds both employee IDs, the change type (swap) and "initiated by" (employee).
2. Relay: sends it to the billboard events topic.
3. Notification service: tells the coworker and the manager.
4. Compliance service: appends a row to its consent log (every event, keyed by event ID) and updates its current-state table (highest version wins). The consent log is the record that the employee asked for the swap.
5. A manager then approves (flow A) or the change is cancelled (flow K).

Decision points: step 4 (the compliance rules) decides whether the swap request is a consent record only or can lead to premium pay.

### 9.11 Flow K: a shift change is cancelled

Trigger: a manager or the employee cancels a change.

1. Billboard service: locks the shift change row, raises the aggregate version by one, saves, and writes an outbox row for "shift change cancelled" in the same transaction.
2. Relay: sends it.
3. Schedule sync: reads it, keeps only the latest state, and updates the core schedule through a conditional update.
4. Notification service: tells the people involved, and skips a late "approved" push for a change that is already cancelled (flow F).
5. Compliance service: appends to the consent log and updates its current-state table. A late cancel by the employer can itself owe predictability pay (section 10).

Decision points: step 1 (the lock row) decides that this change is cancelled; step 4 decides that a late approved push is skipped.

### 9.12 Compliance rules the service applies

Who is told for each event (the notification service finds contact details from IDs itself):

| Event type | Who is told | Channel |
|---|---|---|
| Open shift posted | Eligible employees of the store | Push and email |
| Shift pickup requested | The manager; the requester gets a receipt | Push |
| Shift swap requested | The coworker and the manager | Push |
| Shift change approved | Both employees | Push and email |
| Shift change cancelled | Both employees | Push and email |
| Schedule sync failed | The manager | Push |

| Item | What the service does |
|---|---|
| What it reads | Swap requested, approved and cancelled events from the billboard events topic |
| What it keeps | An append-only consent log (every event) and a current-state table (latest version wins). Kept for years (section 6.6) |
| What it publishes | "Premium pay flagged", decided from the current-state table, never from the consent log |
| Lateness rule | Notice = the shift start minus the time the employer made the change. The change is late when notice is shorter than the location's notice window: 10 days until 30 June 2022, 14 days from 1 July 2022 (Chicago). Example from the envelope: approved 2022-04-12 09:15:02 UTC, shift start 2022-04-15 14:00 at UTC minus 5 (19:00 UTC), notice 3 days 9 hours 45 minutes, under the 10-day window. The change was started by the employee (a swap), so it is exempt and only the consent is kept. Second example, an employer-initiated change: a manager cancels at 2022-04-08 18:00 UTC a shift that starts 2022-04-15 19:00 UTC. Notice is 7 days 1 hour, under the 10-day window, and the employer made the change, so the service flags premium pay: the pay code, the hours of the shift and the reason "late employer change". Flow K (step 4 decides, then the outbox publishes "premium pay flagged") carries it |
| Rest rule | A shift that starts less than the minimum rest after the previous shift ended earns the premium. The event carries no previous shift, so the service reads the employee's neighbouring shifts from the core schedule when it decides, for every approved change, through a read-only call to the core schedule API (section 7.3). If the core is down at that moment the read follows flow D's error classes: it is retried in place, and other errors go to the dead-letter topic, so the flag is delayed, not lost. Example: an employee's earlier shift ends 2022-04-14 23:00 and the next starts 2022-04-15 07:00. The rest is 8 hours, under 10 hours, so the service flags premium pay with reason "short rest" |
| Per-location rule shape | Minimum rest hours and premium multiplier per location (a law has no soft setting). The scheduler's hard or soft flag and weight (project 2) exist only in the scheduling code, so the two rule sets are not unified; unifying them would mean one shared per-location record read by both. Chicago: 10 hours at 1.25 times. Seattle and Oregon: 10 hours at 1.5 times |
| Consent record | The swap request event is the employee's electronic request (employee ID, coworker ID, time, "initiated by employee"), kept with its event ID. The approval event records the manager's step. The coworker's acceptance is not a separate event, because none of the eight types carries one |
| Premium amount | The service flags the pay code and hours only. The multiplier sits in the location rule and payroll applies the amount through the client's pay-code mapping |
| Overlap with the scheduling module | The scheduling code (project 2) and this service keep separate rules (section 18) |

## 10. Reliability and error handling

### Delivery promise

At-least-once, with duplicate-safe consumers. Exactly-once across a database and Kafka is not possible, so the design does not claim it. "Guaranteed delivery" is not claimed either; the claim is the drill result.

### Where duplicates come from

1. The relay crashes after sending and before marking.
2. A consumer crashes after its database commit and before the offset commit.
3. Kafka rebalances, which can replay a few records. Spring Kafka's documentation says duplicates after a rebalance are the application's job (the idempotent receiver pattern).

### Table: reliability mechanisms

| Concern | Mechanism |
|---|---|
| Dual write | Event row saved in the same transaction as the change |
| Lost send | Rows marked sent only after the Kafka ack; unsent rows resend |
| Order | One key per change, one active relay, relay-wide pause, restart from the oldest row, idempotent producer |
| Overlapping relay runs | ShedLock; fenced update (still pending); duplicates skipped by consumers |
| Slow Kafka | Relay-only producer with 5 s block time and 60 s delivery timeout; probe the first record |
| Duplicate delivery | Processed-events table in the consumer's transaction |
| Poison message | Retry with backoff, then dead-letter topic; bad JSON goes straight there |
| Dependency outage | Retry in place every 30 s, no dead-lettering of good events; "sync failed" event after about 5 minutes |
| Push timeout | Recorded as unknown, not retried, never dead-lettered |
| Stuck row | Oldest-pending alert; a person looks, fixes or sets parked by hand (parking breaks order for that one change, so a person decides) |
| Config server restart | Startup retry |

### Why not retry forever

Unlimited retry is used only for "the core is down" errors, where the events are good and their order matters. For bad data or a permanent error it would block the partition, so every other shift change on that partition would wait. Six retries over about a minute cover short glitches; after that the message goes to the dead-letter topic.

### Retry arithmetic

- Consumer retries: 1 + 2 + 4 + 8 + 16 + 32 = 63 s over 6 retries (7 attempts).
- Each single wait (at most 32 s, or 30 s for schedule sync) must stay under the maximum poll interval (5 minutes by default). Both do. Retries are "seek and poll again".
- A slow core API is the bigger risk. The whole poll must finish inside the maximum poll interval. With the default 500 records per poll and a 5 s HTTP timeout, one poll could take 500 times 5 = 2,500 s, far over 300 s, and the group would rebalance in a loop. So schedule sync takes 50 records per poll, uses a 2 s HTTP timeout and a circuit breaker that opens fast: 50 records times a 2 s call timeout, plus one 30 s back-off wait, is 130 s, under the 300 s maximum poll interval.
- One thread sleeps during a back-off, so every partition on that consumer waits, not just the failing one. With the core down they would all fail anyway.
- The dead-letter topic needs at least as many partitions as the source topic, because the recoverer writes to the same partition number by default.
- One dead-letter topic per source topic is shared by all consumer groups. To count per group, read the original-consumer-group header (added in Spring Kafka 2.8), or give each group its own destination. A replay to the main topic reaches every group. Groups that already processed it skip it through their processed-events table.
- Spring Kafka 2.8 (November 2021) has the default error handler that replaced the older seek-to-current handler. It retries with a backoff, then calls a recoverer. Some exceptions are not retried and go straight to the recoverer. On 2.7 the same setup uses the older handler.

### Dead-letter topic purpose

It is for messages that cannot be processed, not for outages. Bad data goes straight there. Permanent errors (a 4xx, a failed conditional update, a bug) go there after 6 retries. Any new dead-letter message raises an alert. Push timeouts never get there. There is no user interface for it; replay is a runbook step.

### Dead-letter replay (runbook)

Check the dead-letter count per group, read the failure headers, fix the cause, then republish to the main topic.

### Failure scenarios

| Scenario | What happens |
|---|---|
| Kafka down for a day | The outbox keeps filling and users can still make changes. The alert fires after 5 minutes. When Kafka returns the relay drains it. The limit is database space, and a day of this volume is small. The real cost is late notifications. |
| Two brokers down (min in-sync replicas 2) | The relay gets not-enough-replicas errors, pauses and retries. The outbox grows. The caller sees nothing. The backlog alert fires after 5 minutes. |
| Consumer down longer than Kafka retention | Kafka would delete unread events. Lag alerts fire after minutes, not days. The outbox keeps sent rows for 7 days, so events can be republished from there. |
| Config server down | Running services keep loaded settings. A new instance retries, then fails to start on purpose. |
| Stale Eureka instance | A caller may route to a dead instance for a few minutes in the worst case. The gateway retries GET and the breaker opens if errors pile up. |
| Database failover | The relay and consumers reconnect and carry on with no manual step. With async replicas a failover can lose the last second of writes, but the change and its outbox row are in one transaction, so they are lost together and nothing disagrees. The employee may have seen "approved" for that lost change. That is a database durability question outside the outbox. |
| Late premium pay after payroll exported the period | The design adds the line to the WFM timecard as a new row. The next export picks it up because it sends rows new or changed since the last acknowledged export. The exported period is not edited in place, so late premium pay lands in the next pay period. |
| Cancel after a premium-pay flag | None of the eight event types reverses a flag. Compliance decides by the law from its current-state table. A late cancel by the employer can itself owe predictability pay. A real reversal would be a new event type or a negative pay line. |
| Missing client pay-code mapping | The export holds the line and lists it before the payroll cutoff; it does not send it with a guessed code. |

### Rebalance mid-batch

Everything after the last committed offset is redelivered. With manual ack after the database commit that is only uncommitted records, and some may already be in the processed-events table and are skipped. In 2022 the default rebalance stopped all consumers in the group for a moment; cooperative rebalancing was not the default yet.

### Pitfalls the design avoids

These are reasons behind design choices, not events that happened in the project.

| Pitfall | Cause | What the design does |
|---|---|---|
| A newer row overtakes an older one for the same change | A per-row retry time | Relay-wide pause, restart from the oldest row |
| Rows sent out of order when two relays run at once | Ordering by key alone does not stop two relays sending the same change's rows in parallel | One active relay per service; reads always start from the oldest pending row |
| The next rows go ahead of locked ones when two runs overlap | Skip-locked is built for parallel workers | A lock row plus a fenced update (still pending) |
| The relay silently stops | A session advisory lock is owned by one connection and a pool hands out different ones | The lock-row library alone |
| A new relay instance with Kafka down blocks a batch for hours | 60 s default block time times 300 sends | Relay-only producer (5 s block time, 60 s delivery timeout) and a first-record probe |
| Events a consumer needs are dropped | One version-check rule for all consumers | Per-consumer late-event rules |
| The dead-letter topic fills with good events and replay order breaks | An outage treated as a poison message | Classify errors; retry in place for "the core is down" |
| A push timeout is pushed again on replay | A timeout treated as a failure | The listener records the unknown status |
| The outage test points at the wrong Kafka port | Stopping and starting a Testcontainers Kafka gives it a new random port | Pause and unpause the container, or put a proxy in front |
| Stale-instance time underestimated | Missing the lease, eviction and cache terms | 245 to 335 s (flow G) |

## 11. Security and access control

- Gateway: OAuth 2.0 JWT checked with Spring Security's resource server. The tenant ID comes from the token, never from the client.
- Consumers set the tenant context from the event header and reject an event with no tenant.
- Kafka: TLS and SASL, one principal per service. ACLs: each publisher writes only its own topic; consumers read only what they need.
- Idempotent producer and ACLs: on brokers before 2.8 an idempotent producer also needs the idempotent-write permission on the cluster; from 2.8 write permission on the topic is enough. Without it the client gets a cluster authorization error.
- Service identity: the compliance service's read of the core schedule (section 7.3) is read only and uses the service's own client credential, not a user token.
- Roles (the role comes from a JWT claim, with a tenant claim and a store claim):

| Role | May call | Check |
|---|---|---|
| Employee | Request a pickup or swap, cancel own request, list open shifts, read own notifications | Tenant and store claims must match the shift's tenant and store |
| Manager | Post an open shift, approve, cancel | Role claim "manager" and the manager is of that shift's store |
| Support engineer | Read outbox rows, read dead-letter records, run the runbook steps | Database and Kafka access by the platform's permission groups |
| Service | Publish and consume its own topics | The service's Kafka identity and ACLs |

- Payloads carry employee IDs, not names or contact details. Consent records stay in the compliance service's database.
- Secrets come from the secret store, not Git or logs.
- Multi-tenancy: every event has a tenant ID in the envelope and in a header.

## 12. Performance, scale and cost

| Item | Value |
|---|---|
| Expected peak | About 10 events a second on the weekly schedule-posting day (the expected number of shift changes on the posting day, a planning figure, not a measurement) |
| Drill load | About 50 billboard events a second (5 times the expected peak), replayed from anonymized test events |
| Relay throughput | About 300 events a second drained by one relay (see section 17) |
| Latency, save to Kafka, p95 | About 50 ms with a direct send (unsafe); about 1.2 s with the outbox polled every 500 ms |
| Polling wait | Average 250 ms, worst 500 ms, plus batch send and commit. A p95 of about 1.2 s fits when a backlog adds a batch or two. |
| Event size | About 1 KB |
| Database load | One extra small row per change. The relay query uses the partial index of pending rows. Marking sent is an update by primary key. Cleanup deletes in small chunks. |

Table growth and vacuum:

- A daily job deletes sent rows older than 7 days using the sent-at index, in chunks, so it never scans the whole table or holds a big lock.
- Autovacuum matters: tune it to run more often on this table. Short relay transactions also help because a long open transaction stops vacuum from cleaning.
- If volume grew a lot, partition the table by day and drop old partitions instead of deleting.
- Why keep 7 days: to answer "was this event sent, and when?" in support, and to replay if a consumer had a bug.

Scaling: one active relay per service limits throughput (about 300 a second against a 10 a second peak, so lots of room). For about 100 times more: split each relay by key so several relays send in parallel, send bigger batches, move to CDC, add partitions and consumer instances, and partition the outbox table by day.

Cost: the pilot added one small row per change to each outbox and a few messages to the brokers, which the platform team ran. The upper bound for outbox storage: if the expected peak of about 10 events a second lasted all day, that is 10 times 86,400 = 864,000 events a day, about 1 KB each, so about 0.86 GB a day and about 6 GB for the 7 days kept. Real traffic is lower than a full day at peak.

Volumes (about 1 KB per event): drill A backlog of about 45,000 rows is about 45 MB in the outbox. Drill B backlog of about 180,000 events is about 180 MB in Kafka, about 540 MB with 3 copies. Processed-events rows at the all-day peak: 864,000 a day times 14 days is about 12 million rows per consumer. Relay arithmetic: a cycle is the 500 ms wait plus the batch time; 300 events per second means a cycle of 1 s, so a batch took about 0.5 s; if the relay pause ate the first seconds after Kafka returned (a pause of up to 30 s, the backoff cap, so 180 s minus 30 s is 150 s of real sending), 54,000 events in about 150 s is 360 events per second, and a batch then took about 0.33 s (300 / 360 = 0.83 s per cycle, minus 0.5 s). A cycle of about 0.83 s is the faster case.

The pilot covered the five services in production for a limited set of tenants and stores, sized to the 10 events a second peak on the schedule-posting day; the drills passed in staging in April 2022 and the pilot ran from late April to the end of May 2022.

Why 45,000 is not "big": it is 15 minutes at 5 times the expected peak. The point of the drill was not size but that every event arrived.

## 13. Testing and quality

### Unit tests (JUnit 5, Mockito)

- The relay marks rows sent only on ack.
- It stops at the first failure.
- It pauses the whole relay and restarts from the oldest row.
- The backoff math.
- The helper skips a known ID.

### Integration tests (Testcontainers with PostgreSQL and Kafka)

- Approve a change and see one Kafka record with the right key and headers.
- Send the same record twice and see one database change.
- Kafka outage in a test: stopping and starting a Testcontainers Kafka gives it a new random port, so the producer would point at the old one. So the container is paused and unpaused through the Docker client instead (or a Toxiproxy container is placed between the app and Kafka). Both keep the port. Testcontainers 1.16 (2021) has both. Approve while paused, unpause, see the record arrive.

### Contract tests

The first version has a JSON Schema per event type in a shared repository, kept by convention and checked in code review, with no test that runs in every build. The planned contract tests (section 19) would run in the publisher and consumer builds, so a change that breaks a schema fails the build. Failure path without them: a renamed field breaks the consumer's parsing, those events go to the dead-letter topic, and the dead-letter alert fires.

### Drills in staging (three)

| Drill | How | Load | Result |
|---|---|---|---|
| A. Kafka unavailable 15 min | A network block between the services and all brokers (Kafka cut off at the network, like a real outage) | About 50 events/s for 15 min | 0 of about 45K lost; drained about 3 min after Kafka returned; billboard API kept working |
| B. Notification service down 60 min | Scaled to zero | About 50 events/s | About 180K events waited in Kafka; caught up in about 8 min; 0 lost |
| C. Relay killed mid-batch, then a database failover | A kill signal on the relay instance during a send; later a separate database failover | About 50 events/s | About 300 events sent twice; all about 300 skipped by consumers; the stub recorded no duplicate pushes; no duplicate premium-pay-flag rows |

Notes:

- The load script replayed anonymized billboard events (pickup requests, swap requests, approvals and so on). The 45K and 180K are billboard events. Downstream events were counted separately: premium pay flagged against the compliance consumer's database, and schedule synced as outbox rows against the topic's offsets (no consumer database holds it).
- In staging the push and email provider was a stub, so no real phones got 45,000 pushes.
- Drill C part 1: about 300 is one relay batch. The relay sent it, was killed before it marked the rows, and the next relay sent the same rows again.
- Drill C part 2: the failover showed the relay and consumers reconnect and carry on with no manual step.
- Why the drill was fair: it tested the failure the design was meant for (Kafka unreachable while users keep working), at 5 times peak, on the staging setup with 3 brokers, and the same drill ran on the old version first, which lost most events. So the drill could catch a loss. Kafka was cut off at the network, like a real outage.

### The count check (SQL, per drill window)

Each consumer is compared only with the event types it reads (section 5).

1. Publisher database: count outbox rows by event type for the shift change and open shift aggregates created between the window start and end. About 45,000 in total.
2. Each consumer database: count processed-events rows whose IDs are in the drill ID table (an export of event ID and event type from the publisher outbox for the window), restricted to the types this consumer reads. It must equal the outbox count for those types (about 45,000 for the notification service).
3. Missing IDs: a left join from the drill ID table to the processed-events table where the processed side is null, for the consumer's types. Expected 0 rows.
4. Plus the dead-letter count for each consumer group, by the original-consumer-group header. Expected 0.

The payroll-sync service reads no billboard events, so it was checked on its own premium-pay-flagged counts against the compliance outbox. A duplicate-skip counter in the helper gave the drill C number.

## 14. Build, CI/CD, deployment and rollout

- Each service is a Docker image built by Jenkins, with the same pipeline-as-code pattern as project 3. Stages of that pattern: (1) build, unit tests, the JaCoCo coverage check and the quality gate; (2) build the image and push it, tagged by the commit; (3) deploy to QA, wait until the running service reports the commit, then run the API tests. A separate release job promotes the same image that passed QA to staging without rebuilding. Production deploys are done by the platform team after a change request. The PostgreSQL and Kafka integration tests (Testcontainers) run in stage 1 on a build agent that has Docker access, and add a few minutes to its 15-minute limit (stage 1 of project 3 runs on a Maven agent and the image stage on a Docker agent, so these services use a Docker-capable build agent for stage 1).
- Flyway adds the outbox and processed-events tables on deploy.
- The outbox library is a versioned library. Each service picks the version in its build file. Auto-configuration plus one call to add an event is all a service needs.
- Why a shared library and not code in each service: three services publish, and the same tricky code in three places would drift. One tested version avoids that.
- Rollout: dev, then QA, then staging with the drills, then the pilot (a limited rollout). The wider rollout came after May 2022, the end of the period covered.
- Services ran as Docker containers on EC2 instances in the platform team's AWS environments (Infor's cloud runs on AWS), which is why Eureka and not a container platform's own discovery was used. On Kubernetes its own service discovery would replace Eureka. AWS Cloud Map was an option, but Eureka worked with Spring Cloud LoadBalancer with no extra code, and the platform team already ran Spring Cloud. It was the platform team's choice.
- Handover: a runbook (how to read the backlog and lag, how to replay the dead-letter topic, how cleanup works, what each alert means, how to park a stuck row), walked through with the team in May 2022.

## 15. Monitoring, alarms and operations

| Signal | Source | Alert | Failure it catches | Who is paged |
|---|---|---|---|---|
| Outbox backlog: count of pending rows and age of the oldest | Micrometer gauge from the relay | Oldest pending older than 5 minutes | Kafka down or slow (drill A), two brokers down, a stuck row | The owning team's on-call, through the platform's alerting. Severity: page at once |
| Relay send failures | Micrometer counter | Rising for 5 minutes | Kafka unreachable or refusing writes (drill A) | The owning team's on-call; ticket first, page if the oldest-pending alert also fires |
| Consumer lag per group | Kafka consumer-group lag, scraped by the platform's monitoring | Lag growing for 10 minutes | A consumer down (drill B), a slow core API | A ticket for the consumer's team; a page only if the dead-letter or "sync failed" signal also appears |
| Dead-letter messages | Count on the dead-letter topic | Any new message | Bad data, a renamed field, a permanent error | The owning team's on-call, paged at once |
| A row stuck at the head | Attempts on the oldest pending row | Over 20 attempts: look at it, fix it, or set it to parked by hand | A row that can never be sent | The owning team's on-call, paged at once |
| Duplicate skips | Counter in the helper | Dashboard only (normal after restarts) | Shows the relay or consumer crash case (drill C) | No page |
| Push unknown | Metric plus daily report | Report | Push timeouts | No page |

The alerts run in the platform's monitoring and go to the on-call of the team that owns the service. The runbook says what each alert means and what to do. The paging rule above is the design: oldest-pending and dead-letter page at once; lag growth and push unknown open a ticket.

Operations: the runbook covers backlog and lag reading, dead-letter replay, cleanup and parking a stuck row. Support checks the outbox for "was this event sent, and when?" for 7 days.

Stuck row against a long outage: with the relay-wide backoff (1, 2, 4, 8, 16 then 30 s) the head row reaches 20 attempts after 1 + 2 + 4 + 8 + 16 = 31 s plus 15 more waits of 30 s, about 31 + 450 = 481 s, about 8 minutes. During a Kafka outage the relay probes about every 90 s (section 9.2), so the head row passes 20 attempts after about 30 minutes of any outage. The two are told apart by the other signals. In an outage the relay failure counter and the consumer-lag alert rise together, the probe itself fails (Kafka unreachable), and every pending row waits. For a stuck row the failures come from one row, Kafka accepts other records, the failure counter shows build errors on that row, and the attempts figure is high on that row alone; a person reads the head row to see why.

A stuck row example: a row that can never be sent (a huge payload, or an aggregate type with no topic) sits at the head, so the relay keeps pausing and retrying it up to every 30 s. That blocks later rows on purpose to keep order. The oldest-pending alert fires after 5 minutes. A person looks at the row, fixes it or sets it to parked.

## 16. Incidents, bugs and fixes

| Date | What broke | Cause | Fix | Result |
|---|---|---|---|---|
| First staging drill, before the outbox (between February and early April 2022) | About 39,000 of about 45,000 events lost (about 87%) in a 15-minute Kafka outage | Dual write: send after commit, fire and forget; unsent records expired after the 2-minute delivery timeout | Transactional outbox with relay and duplicate-safe consumers | Same drill: 0 of about 45,000 lost |

Design pitfalls that were found and avoided are in section 10.

## 17. Metrics and results

| Number | Meaning | How measured | Period |
|---|---|---|---|
| 5 | Services on the event flow (billboard, schedule sync, notifications, compliance, payroll sync). 3 publish (billboard, schedule sync, compliance), 4 consume. | Design | 2022 |
| 8 | Event types | Event schema list | 2022 |
| About 10 events/s | Expected peak on the weekly schedule-posting day | Expected number of shift changes on the posting day | 2022 |
| About 50 billboard events/s | Drill load, 5 times the expected peak; downstream events counted separately | Load script | April 2022 |
| 0 of about 45K | Events lost in drill A with the outbox. 50 times 15 times 60 = 45,000. | Rows in the outbox by type against each consumer's processed-events table filtered to the types it reads (notification reads all so about 45K); payroll sync on premium-pay-flagged counts; dead-letter counts | 15-minute drill |
| About 39K of about 45K (about 87%) | Events lost by the first (dual-write) version in the same drill | Same counting | 15-minute drill |
| About 3 min | Time to drain the backlog after Kafka returned | Relay and lag metrics | Drill A |
| About 180K events, about 8 min | Drill B: 50 times 60 times 60 = 180,000 waited in Kafka; caught up in about 8 minutes (about 425 events/s consumed) with 0 lost; possible because the push and email provider was a stub | Consumer lag and row counts | 60-minute drill |
| About 300 sent twice | Drill C: one relay batch resent after a kill; all about 300 skipped; 0 duplicate notifications; 0 duplicate premium-pay flags | Duplicate-skip counter | Drill C |
| About 50 ms and about 1.2 s | Commit to event in Kafka, p95: direct send (unsafe) against outbox polled every 500 ms | Relay metrics | Staging |
| 7 days | Sent outbox rows are deleted after 7 days | Cleanup job configuration | Ongoing |
| 12 | Partition count per topic | Platform setting | Ongoing |

Arithmetic checks:

- Drill load: 10 events/s times 5 = 50 events/s.
- Dual-write loss: 13 times 60 times 50 = 39,000; 39,000 / 45,000 = 86.7%, so "about 87%". The last 2 minutes (6,000) were still buffered and went through.
- Drain: backlog 45,000 plus new arrivals 3 times 60 times 50 = 9,000, in 180 s: 54,000 / 180 = about 300 events/s through one relay. The fixed delay waits 500 ms after each run, so throughput is 300 / (0.5 s + batch time). 300 per second means a batch took about 0.5 s. The 600 per second ceiling holds only at zero send time.
- Drill B catch-up: (180,000 + 8 times 60 times 50 = 24,000) / 480 s = about 425 events/s consumed.
- Drill C: about 300 = one relay batch (batch size 300).
- Polling: 500 ms poll gives an average wait of 250 ms and a worst of 500 ms.
- Timeouts: delivery timeout 60,000 ms is at least linger (0) plus request timeout (30,000). Request timeout 30,000 is not below the broker's replica lag limit (30,000).
- Relay worst batch with the relay producer: 60 s probe plus 60 s flush is about 120 s, under the 5-minute lock. With defaults it could be 300 times 60 s = 18,000 s = 5 hours.
- Config client retry: 1 + 1.5 + 7 times 2 = 16.5 s over 10 attempts.
- processed-events retention: Kafka 7 days plus outbox 7 days = 14 days minimum.
- Push without a key on timeouts: up to 7 sends (first try plus 6 retries) if the timeout reached the error handler. It does not.

Limits of the claims: the zero-loss result is a staging drill result, not a production figure. The design is at-least-once, not exactly-once. It does not cover a database outage. Only three of the five services have an outbox. In staging the push and email provider was a stub, so the statement is that the stub recorded no duplicate sends. The version check does not protect every consumer (section 9, flow F). Partition count and retention are the design's values.

## 18. Decisions and trade-offs

| Decision | Options | Chosen | Why | Trade-off |
|---|---|---|---|---|
| How to publish | Dual write; after-commit event listener; Kafka transactions; XA/2PC; listen to yourself; outbox | Transactional outbox | Only option that makes the change and the event atomic with the available tools | Extra table, relay, about 1 s delay |
| Relay type | Polling; CDC (Debezium Outbox Event Router) | Polling | No Kafka Connect or database log access needed; simple to run | Polling queries; about 1.2 s p95 instead of sub-second |
| Poll interval | 100 ms; 500 ms; 5 s | 500 ms | Good balance of delay and database load | Average 250 ms wait |
| Relay count | One per instance; one active per service | One active per service (ShedLock) | Keeps per-key order; simple | Throughput limit (about 300/s in the drill) |
| Overlap guard | Skip-locked; Postgres session advisory lock; ShedLock plus fencing | ShedLock lock row (lock at most 5 min above the 2 min worst batch); mark sent only where still pending | Skip-locked sends the next rows and breaks order; a session lock leaks on a pooled connection | If a run outlived the lock a batch is sent twice (consumers skip it) |
| Failure inside a batch | Skip and continue; per-row retry time; pause the whole relay | Stop at first failure, pause the whole relay, restart from the oldest row | Newer rows cannot overtake older ones for the same key | One bad row blocks all; alert and parked status cover it |
| Transaction scope | One transaction around the send; read, send, mark | Short read, send with no transaction, short update | No connection or vacuum held while Kafka is slow | A crash after send means a resend (safe) |
| Relay producer timeouts | Defaults (60 s block, 2 min delivery); short | Relay-only producer: 5 s block, 30 s request, 60 s delivery, probe first record | Worst batch about 2 minutes, under the 5-minute lock; other templates keep Boot's defaults | Gives up sooner in a blip; next run retries |
| Mark sent | Before send; after ack | After ack | A duplicate is safe; a loss is not | Duplicates after a relay crash |
| Kafka key | Event ID; tenant ID; aggregate ID | Aggregate (shift change) ID | Order per change; spreads load | No order across changes (not needed) |
| Producer | Defaults; explicit | Explicit acks all, idempotence on, in-flight 5 or less | Safe on any client version | Slightly lower throughput than acks 1 |
| Delivery promise | At-most-once; at-least-once; exactly-once | At-least-once plus idempotent consumers | Exactly-once cannot span PostgreSQL and Kafka | Every consumer needs the helper |
| Duplicate check | Kafka offsets only; processed-events table; Redis cache | Processed-events table in the same database transaction | Atomic with the change; no new system | Table to clean up |
| Out-of-order guard | None; version check everywhere; per consumer | Per consumer: state consumers keep the latest; event consumers record every event | Dropping an old event would lose a consent record | More rules to explain |
| Consumer errors | Retry forever; drop; retry then dead-letter | Default error handler, 6 retries with backoff (7 attempts), then dead-letter; bad data straight to dead-letter | Short glitches heal; poison messages do not block | Manual replay |
| Dependency outage | Dead-letter and replay; retry in place; pause the container | Classify: "core is down" retried every 30 s; others 6 retries then dead-letter, with an alert | Keeps order; dead-letter stays for messages that cannot be processed | That consumer's partitions wait |
| Push on provider timeout | Retry; dead-letter; record unknown | Handle in the listener: unknown, save the ID, ack, report | A lost push is cheaper than several; no replay can push again | Rarely, a push is missed (the change still shows in the app) |
| Event format | Avro plus Schema Registry; JSON | JSON envelope, additive changes only | Easy to read and debug; no registry to run | No enforced schema |
| Config start | Optional import; fail fast plus retry | Fail fast plus retry | Wrong settings are worse than not starting | Startup depends on the config server |
| Gateway retry | All methods; GET only | GET only | POST retries could double-approve | Clients retry POST with an idempotency key |
| Outbox retention | Delete on send; keep 7 days | Keep 7 days | Support questions and replay | Table size; chunked deletes |
| Testing outages | Unit tests only; staged drills | Drills A, B, C with counts | Proves behavior under real failure | Staging time and setup |
| Acknowledgement mode | Auto; manual | Manual ack | The commit sits next to the database commit in the code | Needs the manual setting; default would also work |
| Shared library | Code in each service; one library | One library | Three publishers; avoid drift | Versioning the library |
| Topics | One per event type; one per publisher | One per publisher | Order across a change's events needs one partition | Consumers filter by type |
| Services | One service; five | Five | Each has a different job and failure mode (notifications depend on a push provider; schedule sync on the core product). If those are slow the billboard still takes requests. At this volume a well-built single service could also work; the split followed the platform direction | More moving parts |
| Events versus REST between services | REST calls; events | Events | With REST the billboard would wait for four services and an approval fails or hangs if one is down. With events the billboard saves and returns; new consumers join without changing it | Eventual consistency |
| Why not Kafka transactions | Kafka transactions | Not used | They make a group of Kafka writes atomic but do not include the PostgreSQL write, so the dual write remains | None |
| Why not after-commit event listener | Listener after commit | Not used | It only moves the send to just after commit; a crash or Kafka outage then still loses the event | None |
| Why not "listen to yourself" | Send to Kafka first and update the database from its own event | Not used | The API cannot confirm the change right away and reading its own writes gets harder | None |
| Why not direct calls with a retry table | Call four services directly with a database retry table | Not used | A retry table written in the same transaction is an outbox. Direct calls also tie the billboard to all four being up. The volume did not need Kafka for scale; it was used for decoupling and so new consumers could join later | None |
| Why not a bigger buffer or longer timeout | Larger producer buffer and timeout | Not used | Still memory, so a restart loses it, and a long block on request threads hurts the API. Durability needs a disk, and the database was already there | None |
| Why not Debezium | CDC | Not used | It needs a Kafka Connect cluster and logical replication on PostgreSQL. Kafka Connect was not set up, and log access needed database administrator approval. A stuck replication slot can also fill the disk. Polling was simple and about a second was fast enough | A later move needs configuration, not a schema change |
| Why Eureka | Kubernetes discovery; AWS Cloud Map; Eureka | Eureka | Worked with Spring Cloud LoadBalancer with no extra code; the platform team already ran it | Stale entries for minutes |
| Why not a single relay pod | One pod; ShedLock on many | ShedLock on many | One pod is a single point of failure for sending; with ShedLock any instance takes over on the next run | A short handover delay, at most the lock time |

The rest-between-shifts rule exists both in the LFSO scheduling code (project 2) and in the compliance service. They are two moments: LFSO checks it when the schedule is built, to avoid a short rest. The compliance service records consent and flags premium pay when a billboard change creates one after posting. They should share one rule configuration per location (for example 10 hours and 1.25 times pay in Chicago). This is a known gap and the two were not unified.

How the pattern compares with project 3's REST design: in 2021 the ERP integration used REST batches because the client's systems were batch-based and could call REST easily. Running a Kafka producer and tracking offsets would have been a big ask for them. Inside the platform both ends belonged to the team, so events fit. The idea was the same both times: save first, process later, make retries safe. Idempotency compared: in the API the client picks the key, and the service stores it with a hash of the body and the job; the same key and body get the same job back, a different body gets a 422. In the consumer the event ID comes from the outbox row, is saved in the same transaction as the change, and a repeat is skipped. Both store the key together with the effect.

## 19. Known limits and future work

Known limits:

1. One active relay per service limits throughput.
2. Polling adds load and about a second of delay. CDC would fix both.
3. No schema registry. Contracts are a JSON Schema in a repository, by convention.
4. External calls without an idempotency key (push) trade a repeat for a possible miss. A timeout or a crash mid-call is recorded as unknown and not sent again. The window is the length of a call timeout, not milliseconds.
5. A row that can never be sent blocks later rows until someone parks it.
6. No end-to-end delay metric per event.
7. No user interface for the dead-letter topic; replay is a runbook step.
8. Nothing forces a developer to call the outbox. Review and a test helper catch it.
9. The relay pause is per instance, and "sync failed" flags only the head event of a stuck partition.
10. What would break the design: much higher volume (one relay per service is too slow), a consumer with a side effect that cannot use an idempotency key, and a developer who saves a change without calling the outbox.

Future work: move to Debezium once Kafka Connect exists; add a schema registry (Avro or JSON Schema); run contract tests for the event JSON in every publisher and consumer build; a small user interface to see and replay the dead-letter topic; push the relay pause time into a one-row table if needed; split relays by key for volume; plan partitioning of the outbox table by day.

## 20. Timeline

| Date | Milestone |
|---|---|
| Feb 2022 | The project starts: new cloud services around the core product; the first feature is the shift billboard |
| Feb to early Apr 2022 | The first staging drill runs on the first version (save, then send to Kafka), on the same three-broker staging setup and with the same load script later used for the outbox, and finds the dual-write loss. It ran before the outbox work started, so between the start of the project and early April. The outbox library took weeks, not days, to build and its design and code went through review |
| Apr 2022 | Outage drills A, B and C on the outbox in staging |
| Late Apr to May 2022 | The pilot, a limited rollout, between the passing drills and the end of the period covered. The drills had to pass first |
| May 2022 | Handoff and runbook walk-through; end of the period covered. The wider rollout came after this |

## 21. Lessons learned

1. Two writes will disagree some day. Put the event in the same transaction as the change and send it later.
2. At-least-once is the delivery promise. Every consumer must handle repeats. Exactly-once across a database and Kafka is not on the table.
3. Test failure on purpose, and count. A drill (block Kafka for 15 minutes under load, then count) gives numbers that a design document cannot.
4. Trade latency for safety only where it is cheap. One second was fine here. For a user waiting on a screen it would need a rethink.
5. State duplicates openly. Everything resends safely, so consumers must handle repeats. For push, a small window remains, so a timeout is marked "maybe sent".
6. Plan ordering first: key alone does not give order if two relays can run at once, so there is one active relay per service.
7. With hindsight: the first version had schema files by convention but no contract tests in every build, so add them, and plan CDC for later once Kafka Connect is set up.

## 22. Where sources give different figures

| Item | Figure used in the text | Other figure |
|---|---|---|
| Relay throughput | About 300 events/s drained (a batch took about 0.5 s) | 600 events/s is the ceiling at zero send time (300 per 0.5 s wait). About 360 events/s if a relay pause ate the first seconds after Kafka returned (54,000 in about 150 s) |
