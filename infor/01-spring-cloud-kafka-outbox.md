# Interview Prep: Spring Cloud Microservices and the Kafka Transactional Outbox (Infor, Feb–May 2022)

Resume bullet under review:

> Architected resilient Spring Boot microservices with Eureka service registry, Spring Cloud Config, and API gateway routing; implemented Kafka-based transactional outbox pattern guaranteeing reliable event delivery across 5 distributed services during outages.

Speaker: Dharani Chinta, Associate Software Engineer, Infor (India) Pvt. Ltd, Hyderabad, India (Jun 2021 – May 2022). This bullet covers Feb–May 2022.

Read `00-overview.md` first. Names marked *(made up)* are examples. Numbers come from the numbers model (overview, section 5, N1–N9). Items marked **[CONFIRM]** need your real answer (section 8).

---

## SAFE MODE: say this part in the interview

Numbers match `00-overview.md` section 0.3. Rules are in overview section 0.
Everything below this section is background. Don't quote its numbers or stories until you confirm them.

### Bullet (weight: High for backend and distributed-systems roles, from overview 0.2)

*Engineered a Kafka transactional outbox for a 5-service Spring Boot event flow (Eureka discovery, Spring Cloud Config, Gateway routing), losing 0 of ~45K events in a 15-minute Kafka outage drill.*

The only numbers to say:
- 5 services, and 3 of them publish.
- 0 of about 45,000 events lost in a 15-minute Kafka outage drill.
- 3 drills: Kafka down 15 minutes, a consumer down an hour, the relay killed mid-batch.
- About a second from save to Kafka.

Everything else: "I don't want to give you a number I can't back up. Here is how we measured it."

Words to explain once, if you use them: a **relay** is a small background job that sends saved events to Kafka. A **partition** is one slice of a Kafka topic; order holds inside one slice. A **dead-letter topic** is a side topic for messages we can't process, so they don't block the rest. A **starter** is a small shared library that a Spring Boot service adds to get a feature.

### Safe 60-second version

"At Infor, I worked on Workforce Management. That product forecasts store traffic, builds staff schedules and sends hours to payroll.

In early 2022, we built new cloud services for the shift billboard. That is where employees pick up or swap shifts, and a manager approves. One approved change must reach four places. The core schedule, a notification to the people, a compliance record for US scheduling laws, and sometimes payroll.

Five services passed these events through Kafka. A senior engineer led the overall design. I owned the reliable-events part. Saving to the database and sending to Kafka are two separate writes. If Kafka is down at the wrong moment, the change is saved but the event is lost.

So I built a transactional outbox. The service saves the event in its own database, in the same transaction as the change. A relay sends it to Kafka a moment later. Consumers skip duplicates. In a 15-minute Kafka outage drill, we lost zero of about 45,000 events."

### Safe STAR speech (about 4 minutes)

**Situation.** "I was an associate software engineer at Infor, on the Workforce Management team. Workforce Management builds staff schedules for large retailers.

In early 2022, we started new cloud services around the core product. The first one was the shift billboard. Employees see open shifts, pick them up, or ask to swap. A manager approves.

An approved change is more than a database row. The core schedule must be updated. People must be told. And US cities have Fair Workweek laws. Late changes by the employer can cost extra pay. Swaps the employee asks for need recorded consent. So a lost event is a real problem. Someone is not told, or consent is not recorded, or extra pay is missed."

**Task.** "A senior engineer led the design of the services. We had five services that talk through Kafka. Three of them publish events. My task was to make those events reliable. No lost events when Kafka or a consumer is down, and no double effects from repeats. I also wrote the gateway routes and config for the billboard and notification services. And I ran the outage drills."

**Action.** "First, I looked at the simple way: save the change, then send to Kafka. Those are two separate writes. Say the service crashes between the two writes. Or Kafka is down. Then the change is saved, but the event is lost. If you send first, you can send an event for a change that later rolls back.

So I built a transactional outbox. I packaged it as a small shared library that any of our Spring Boot services could add. Each publishing service has an outbox table in its own database. The business change and the event row are saved in one transaction. So both are saved, or neither is.

A relay is a small background job. It reads new rows every half second. It sends them to Kafka, and marks a row sent only after Kafka confirms. If Kafka is down, the relay pauses and tries again from the oldest row. The rows just wait.

All events for one shift change carry the same key. So Kafka puts them in the same slice of the topic. One relay sends them in the order they were saved.

Sending this way can repeat an event. So I also wrote a consumer helper. Each consumer records the event IDs it has processed, in the same transaction as its own change. A repeat is skipped. A message we can't process goes to a dead-letter topic. That is a side topic, so one bad message doesn't block the rest.

Then I tested failure on purpose in staging. We ran three drills under load. We took Kafka away for 15 minutes. We stopped a consumer for an hour. And we killed the relay in the middle of a batch."

**Result.** "In the 15-minute Kafka outage drill, we lost zero of about 45,000 events. We counted rows. Events written to the outbox, and for each consumer, the events of the types it reads. They matched. The billboard kept taking requests during the outage. The cost is a small delay, about a second from save to Kafka. The outbox passed the drills in staging and ran in the pilot. The wider rollout was after I left."

**Lessons.**
1. "Two writes to two systems will disagree some day. Put them in one transaction, and send later."
2. "At-least-once is honest. Plan for duplicates in every consumer."
3. "Test failure on purpose, and count the results. The drill showed what really happens, not what I hoped."

### Safe answers for the risky questions

**"Did you architect this?"**
"No. A senior engineer led the overall design and the topics. I owned the outbox starter, the relay, the consumer helper, the notification consumer and the outage drills. I also wrote gateway routes and config for the billboard and notification services."

**"Your resume claims reliable delivery. Can you promise it?"**
"I can't promise that for any system. What I can say is the drill result. Zero of about 45,000 events lost in a 15-minute Kafka outage. The design also has known limits. If the database itself is down, the write fails. But then there is nothing to lose, because the save failed."

**"How did you know zero were lost?"**
"We counted rows. Events written to the outbox in the drill window. And for each consumer, the events of the types it reads. They matched. The notification service reads all billboard events, so it saw all of them. We also checked the dead-letter topic."

**"Does each event arrive only once?"**
"No. It is at-least-once. Some events can arrive twice. Each consumer keeps a table of event IDs it has processed and skips repeats."

**"Was it in production?"**
"It passed the outage drills in staging and ran in the pilot. The wider rollout was after I left."

**"So the pilot was production?"**
"The pilot was a limited rollout. I don't have production numbers to share. So I talk about the drills, where we counted every event."

**"What does 'during outages' cover?"**
"A Kafka outage, a consumer outage, and a relay crash. Those are the three drills. It does not cover a database outage. Then the save itself fails, so there is nothing to lose."

**"Why five services?"**
"Five services passed events through Kafka. The shift billboard, schedule sync, notifications, compliance and payroll sync. Three of them publish, so those three use the outbox. Eureka, the Config Server and the Gateway are platform parts. I don't count them."

**"Why not change data capture, like Debezium?"**
"It needs Kafka Connect and database log access, which we didn't have set up for this. Polling was simple and fast enough. About a second was fine for notifications and records."

**"Did you lose events in production before this?"**
"I'd rather not tell a story I can't back up. The reason was a design reason. Saving to the database and sending to Kafka are two separate writes. If one fails, they disagree."

**"How many events a day?"**
"I don't want to give you a number I can't back up. The drill ran well above our expected peak, to be safe."

**"What about order?"**
"All events for one shift change carry the same key. So Kafka puts them in the same slice of the topic. Inside one slice, order is kept. One relay sends them in the order they were saved. If a send fails, the relay retries from the oldest unsent row. So a newer event can't jump ahead."

**"What was hard?"**
"Being honest about duplicates. Everything resends safely, so consumers must handle repeats. For push notifications, there is still a small window. The service can crash after the push, before recording it. Or the provider call times out, but the push was delivered. If the provider let us send a request ID, the design used it. Then the provider can spot a repeat. For push, the design didn't count on one. So on a push timeout, the design records it as 'maybe sent' and moves on. It is not sent again, and it shows up in a report. The user still sees the change in the app."

**"What would you do differently?"**
"I'd add contract tests for the event JSON earlier. And I'd plan change data capture for later, once Kafka Connect was set up."

**"What did you learn?"**
"I had not used Kafka before. I read the producer settings docs, built a small demo, and tested outages before writing the real code."

---

## 0. Read this first: does the bullet make sense?

**Short answer: yes, the outbox part is a well-known pattern and fits Spring Boot and Kafka in 2022. Two words need care: "Architected" and "guaranteeing".**

| Part of the original bullet | Real-world check | Verdict |
|---|---|---|
| "Architected" | You were an associate. A senior engineer led the service design. An interviewer will ask you to defend every choice in the whole system. | **Fix.** Say "Engineered" and lead with the outbox, which you owned. |
| "resilient Spring Boot microservices" | Spring Boot 2.6 with Spring Cloud 2021.0 (Jaguar, Dec 2021) was current in Feb 2022. A normal stack. | Realistic. "Resilient" is vague; the drill result says it better. |
| "Eureka service registry" | Spring Cloud Netflix Eureka was still supported in 2021.0. Clients heartbeat every 30 s by default. | Realistic |
| "Spring Cloud Config" | Since Spring Cloud 2020.0, bootstrap is off by default. Clients use `spring.config.import=configserver:`. | Realistic. Know the new import way. |
| "API gateway routing" | Spring Cloud Gateway 3.1 routes `lb://service-name` through Spring Cloud LoadBalancer. Netflix Zuul, Ribbon and Hystrix were removed in 2020.0. | Realistic. Don't say Zuul or Hystrix. |
| "Kafka-based transactional outbox pattern" | A standard pattern (microservices.io). Save the event in the same database transaction; a relay sends it later. | Realistic |
| "guaranteeing reliable event delivery" | The pattern is at-least-once. It needs duplicate-safe consumers. It can't protect against the database being down, or a bug that never writes the event. | **Fix.** Replace the absolute with a measured drill result. |
| "across 5 distributed services" | Fits if 5 services take part in the event flow. Only 3 publish, so only 3 have an outbox. | Realistic. Be ready to name them and say 3 publish. |
| "during outages" | Covers a Kafka outage and a consumer outage. Does not cover a database outage (writes fail; nothing to lose). | Needs care. Say which outages. |

### Facts from the docs that shape the design

1. **The dual-write problem.** microservices.io says it plainly. Sending a message inside the transaction is unsafe, because the transaction may not commit. Sending after the commit is unsafe, because the service may crash first. 2PC (two-phase commit) across the database and the broker is not a real option. Kafka does not support XA.
2. **The relay can send twice.** The same page says the relay may crash after sending but before marking the row. So consumers must be idempotent. Track processed message IDs.
3. **Two ways to build the relay:** polling the table, or tailing the database log (CDC). Debezium's Outbox Event Router does the log way, with `aggregateid` as the Kafka key. Column names can be mapped in its config (see 3.4).
4. **Producer settings (Kafka 3.0 client docs).** `acks=all` waits for all in-sync replicas. `enable.idempotence=true` stops duplicates from producer retries, and needs `acks=all`, `retries > 0` and `max.in.flight.requests.per.connection ≤ 5`. `delivery.timeout.ms` defaults to 120,000 (2 minutes). After that, a buffered record fails. `max.block.ms` defaults to 60,000. `send()` can block that long waiting for metadata or buffer space.
5. **The defaults changed in Kafka 3.0.** Before 3.0, `acks` defaulted to 1 and idempotence to off. In 3.0 the defaults became `acks=all` and idempotence on. Also, the 3.0.0 and 3.1.0 clients had a bug: the new idempotence default was not applied unless you set it yourself (fixed in 3.0.1, 3.1.1 and 3.2.0). I set both explicitly, so the behavior does not depend on the client version or that bug.
6. **Spring Kafka 2.8 error handling.** `DefaultErrorHandler` replaced `SeekToCurrentErrorHandler`. It retries a failed record with a `BackOff`, then calls a recoverer, such as `DeadLetterPublishingRecoverer`. Some exceptions (like `DeserializationException`) are not retried. They go straight to the recoverer.
7. **Spring Kafka says duplicates are your job.** On a rebalance, a processed record can come back. The framework can't know. This is the "idempotent receiver" pattern.
8. **Spring Cloud platform parts** (2020.0 changes, Config fail-fast, Eureka timing, Gateway retry defaults): see 3.10.

### Suggested bullet

*Engineered a Kafka transactional outbox for a 5-service Spring Boot event flow (Eureka discovery, Spring Cloud Config, Gateway routing), losing 0 of ~45K events in a 15-minute Kafka outage drill.*

Why: "Engineered" fits your role. The outbox is first because you owned it. The tools stay. "Guaranteeing" becomes a fact you can defend. "A 5-service event flow" is more exact than "5 microservices": only 3 of the 5 have an outbox.

No-number fallback: *...adding a Kafka transactional outbox so no events were lost when Kafka went down in our outage tests.*

---

## 1. The 60-second version (model version: say the SAFE MODE one until you confirm)

"At Infor, I worked on Workforce Management, which builds staff schedules for large retailers. In early 2022, we built five new cloud services for the shift billboard. That is where employees pick up or swap shifts.

One approved change must reach four places. The core schedule. A notification. A Fair Workweek consent record. And sometimes payroll, for extra pay. The first version saved the change, then sent to Kafka. In our first outage drill, Kafka was down for 15 minutes. Sends piled up in the producer and timed out after two minutes. We lost about 39,000 of about 45,000 events.

So I built a transactional outbox, as a small shared library. The change and the event are saved in one database transaction. A relay sends events every half second, and marks them sent only after Kafka confirms. Consumers record event IDs and skip repeats. Messages with bad data go to a dead-letter topic.

We ran the same drill again. Zero of about 45,000 events were lost, and the backlog cleared about three minutes after Kafka came back. The cost was delay. 95 of 100 events reached Kafka within about 1.2 seconds. A direct send took about 50 milliseconds."

---

## 2. Main STAR speech (model version: say the SAFE MODE one until you confirm)

### Situation (about 1 minute)

"I joined Infor in June 2021 as an associate software engineer, on Workforce Management. Our big client was a large US retailer. In February 2022, our team started new cloud services around the core product. The first feature was the shift billboard.

On the billboard, a manager posts an open shift. Employees can pick it up, or ask to swap with a coworker. The manager approves.

An approval must reach four places. `schedule-sync-service` updates the core schedule. `notification-service` tells the people, by push or email. `compliance-service` records consent and notice times for Fair Workweek laws. It flags premium pay when the employer makes a late change. And `payroll-sync-service` adds a premium-pay line to the WFM timecard, through an internal WFM API. Payroll then reads that line in the timecards export. I built that export earlier (bullet 3). The line has its own pay code. *(service names made up)*

So five services passed events through Kafka. Three of them publish: the billboard, schedule sync and compliance. A lost event has a real cost. A worker isn't told about a shift. Consent isn't recorded. Or premium pay is missing from a paycheck."

### Task (about 30 seconds)

"A senior engineer led the design and the topics. Teammates built most of the services. My part was reliable events. No event lost when Kafka or a consumer is down. No double effect when an event repeats. And it had to be a shared piece that all three publishers could use. I also wrote the gateway routes and config for the billboard and notification services. And I owned the outage drills."

### Action (about 2 minutes)

"Our first version used a dual write. Save the change, then call `kafkaTemplate.send()` after the commit. Before going further, I wanted to test it under failure. So I wrote a load script that replays anonymized events at about 50 a second. That is five times our expected peak.

In the first drill, we blocked Kafka for 15 minutes. The sends waited in the producer buffer. Each one failed after the two-minute delivery timeout. Only the last two minutes of sends made it, when Kafka came back. We lost about 39,000 of 45,000 events. That made the problem clear to everyone.

So I built `wfm-outbox-starter` *(made up)*, a Spring Boot starter. It adds an `outbox_event` table to each publisher's own PostgreSQL database. The service saves the business row and the event row in one `@Transactional` method. One commit, so both exist or neither does.

A relay polls every 500 milliseconds and takes the oldest 300 pending rows. Only one relay is active per service, using a lock. The message key is the shift change ID, so one change always lands on one partition. The producer uses `acks=all` and idempotence. A row is marked sent only after Kafka confirms.

If any send fails, the whole relay pauses for a moment. Then it starts again from the oldest unsent row. So a newer event for the same change can't overtake an older one. The relay also never holds a database transaction open while it waits for Kafka.

On the consumer side, I wrote a helper. Each consumer has a `processed_event` table. The event ID and the consumer's own change are saved in one transaction. A repeat finds its ID and is skipped. Short errors are retried with backoff. If a service we call is down, the consumer keeps trying the same event. The other events wait behind it, in order. Bad data goes straight to a dead-letter topic. Errors that won't heal, like a rejected request, go there after a few tries. I wrote a runbook to replay it.

Then we ran three drills. Kafka down for 15 minutes. The notification service down for an hour. And the relay killed mid-batch, with a database failover."

### Result (about 1 minute)

"In the same 15-minute Kafka drill, we lost zero of about 45,000 events. The backlog cleared about three minutes after Kafka came back. And the billboard API kept accepting changes the whole time.

When the notification service was down for an hour, about 180,000 events waited in Kafka. It caught up in about eight minutes, with nothing lost. When we killed the relay mid-batch, about 300 events were sent twice. The consumers skipped all of them. The stub push provider recorded no duplicate sends. And there were no duplicate PremiumPayFlagged rows.

The trade-off was delay. A direct send took about 50 milliseconds. With the outbox, 95 of 100 events reached Kafka within about 1.2 seconds. That is the 95th percentile, or p95. For notifications and compliance records, that was fine.

It passed the drills in staging and ran in the pilot. The wider rollout came after I left in May. **[CONFIRM]**"

### Lessons learned (about 40 seconds)

1. "**Two writes will disagree some day.** Put the event in the same transaction as the change. Send it later."
2. "**At-least-once is the honest promise.** Every consumer must handle repeats. Exactly-once across a database and Kafka is not on the table."
3. "**Test failure on purpose, and count.** The first drill changed the team's mind more than any design doc."
4. "**Trade latency for safety only where it is cheap.** One second was fine here. For a user waiting on a screen, I'd think again."

---

## 3. Deep-dive notes (use these when they ask for more)

### 3.1 The flow, step by step

```
Mobile app / web
   │  HTTPS + OAuth 2.0 JWT
   v
Spring Cloud Gateway (platform)          Eureka x2 (platform)      Config Server (platform, Git-backed)
   │  /billboard/** -> lb://shift-billboard-service  (Spring Cloud LoadBalancer looks up Eureka)
   v
shift-billboard-service ── one DB transaction ──> PostgreSQL: shift_change row + outbox_event row
   │
   │  OutboxRelay (one active per service, every 500 ms, oldest 300 pending rows)
   v
Kafka topic wfm.billboard.events  (key = shiftChangeId; openShiftId for OpenShiftPosted)
   ├──> schedule-sync-service ──> WFM core schedule API ──> outbox: ScheduleSynced / ScheduleSyncFailed
   ├──> notification-service  ──> push / email provider
   └──> compliance-service    ──> consent + notice record ──> outbox: PremiumPayFlagged
                                                                  │
                                       Kafka topic wfm.compliance.events
                                                                  v
                                                        payroll-sync-service ──> internal WFM timecard API
                                                                  │  (premium-pay line, its own pay code)
                                                                  v
                                                        WFM timecard ──> timecards export (bullet 3) ──> payroll

Every consumer: processed_event table + DefaultErrorHandler + <topic>.DLT
```

Topic names are *(made up)*. **[CONFIRM partition counts; a model value is 12 per topic.]**

### 3.2 The five services and eight event types

| Service *(made up)* | Publishes (outbox) | Consumes | Owns |
|---|---|---|---|
| `shift-billboard-service` | OpenShiftPosted, ShiftPickupRequested, ShiftSwapRequested, ShiftChangeApproved, ShiftChangeCancelled | — | Open shifts, requests, approvals |
| `schedule-sync-service` | ScheduleSynced, ScheduleSyncFailed | ShiftChangeApproved, ShiftChangeCancelled | Calls into the WFM core schedule |
| `notification-service` | — | OpenShiftPosted, ShiftPickupRequested, ShiftSwapRequested, ShiftChangeApproved, ShiftChangeCancelled, ScheduleSyncFailed | Push and email |
| `compliance-service` | PremiumPayFlagged | ShiftSwapRequested, ShiftChangeApproved, ShiftChangeCancelled | Consent, notice times, premium-pay rules |
| `payroll-sync-service` | — | PremiumPayFlagged | Adds a premium-pay line to the WFM timecard through an internal WFM API |

That is 5 + 2 + 1 = **8 event types** (N2), **3 publishers** and **4 consumers** (N1).

**How payroll gets the money.** `payroll-sync-service` does not call payroll directly. It writes a premium-pay line on the employee's WFM timecard, through an internal WFM API. Payroll already reads timecards through the timecards export from bullet 3. The line shows up there as its own pay code, with a mapping entry per client. (The bullet 3 export holds any line whose pay code has no client mapping, so adding that mapping is an onboarding step.) The 12 endpoints of bullet 3 are external-only, so this internal API is not one of them.

**Where the premium-pay flag comes from.** Compliance decides from its current-state table, not the consent log. So a late Approved that arrives after Cancelled can't flag pay for a cancelled change.

**Which consumer reads what** (this matters for the count check in 3.12):

| Consumer | Billboard event types it reads | Kind |
|---|---|---|
| `notification-service` | All 5 (plus ScheduleSyncFailed) | Event consumer: each step is a message to a person |
| `compliance-service` | 3 (swap requested, approved, cancelled) | Both: an append-only consent log (every event) and a current-state table (latest wins) |
| `schedule-sync-service` | 2 (approved, cancelled) | State consumer: only the latest state of a change matters |
| `payroll-sync-service` | 0 (reads PremiumPayFlagged only) | Event consumer: each flag is one pay line |

**Keys.** Request, approval and cancel events use the shift change ID as the key. `OpenShiftPosted` happens before any change exists, so it uses its own aggregate type (`OpenShift`) and the open shift ID as the key.

**Why compliance cares (public facts).** Chicago's Fair Workweek rules: schedules posted ahead, predictability pay for late employer changes, and 1.25× pay for a shift that starts less than 10 hours after the last one ended. Changes the employee asks for, like a swap, are usually exempt, but written consent should be kept. So `compliance-service` must see every approval and every swap request.

### 3.3 The event envelope

```json
{
  "eventId": "6f1c2a3e-...-uuid",
  "eventType": "ShiftChangeApproved",
  "version": 1,
  "occurredAt": "2022-04-12T09:15:02.311Z",
  "aggregateType": "ShiftChange",
  "aggregateId": "sc-88213",
  "aggregateVersion": 4,
  "tenantId": "tenant-retail-01",
  "payload": {
    "shiftId": "sh-5512",
    "storeId": "st-0412",
    "fromEmployeeId": "e-10021",
    "toEmployeeId": "e-10377",
    "changeType": "SWAP",
    "initiatedBy": "EMPLOYEE",
    "shiftStart": "2022-04-15T14:00:00-05:00",
    "approvedAt": "2022-04-12T09:15:02.000Z"
  }
}
```

Rules:
- `eventId` is the unique ID. Consumers use it to skip repeats.
- `aggregateId` is the Kafka key. All events for one shift change go to one partition, in order.
- `aggregateVersion` goes up by one on each change. Events carry the full current state of the change. A **state** consumer (schedule sync, compliance's current-state table) can ignore an older version, because only the latest state matters. An **event** consumer (notifications, the consent log) must not drop it. See 3.8.
- `tenantId` is in the envelope and in a Kafka header. Infor's cloud is multi-tenant.
- Payload has IDs only. No names, phone numbers or emails. `notification-service` looks up contact details itself.
- Schema changes are additive only. New optional fields are fine. Never rename or remove. A breaking change gets a new `version`. No Schema Registry in v1. **[CONFIRM]**

### 3.4 The outbox table (Flyway migration, PostgreSQL)

```sql
CREATE TABLE outbox_event (
  seq             BIGSERIAL    PRIMARY KEY,          -- send order
  id              UUID         NOT NULL UNIQUE,      -- eventId
  aggregate_type  VARCHAR(64)  NOT NULL,
  aggregate_id    VARCHAR(64)  NOT NULL,             -- Kafka key
  event_type      VARCHAR(64)  NOT NULL,
  payload         JSONB        NOT NULL,             -- the full envelope
  tenant_id       VARCHAR(64)  NOT NULL,
  created_at      TIMESTAMPTZ  NOT NULL DEFAULT now(),
  status          VARCHAR(16)  NOT NULL DEFAULT 'PENDING',  -- PENDING | SENT | PARKED
  attempts        INT          NOT NULL DEFAULT 0,       -- metrics and the stuck-row alert only
  sent_at         TIMESTAMPTZ
);

-- Small index: only pending rows are in it.
CREATE INDEX outbox_pending_idx ON outbox_event (seq) WHERE status = 'PENDING';
-- For the cleanup job, so it does not scan the table.
CREATE INDEX outbox_sent_at_idx ON outbox_event (sent_at) WHERE status = 'SENT';
```

There is no per-row "next attempt" time on purpose. Backoff is for the whole relay (see 3.6). A per-row retry time would let newer rows for the same change go first.

Why `seq` and `id`: a UUID has no order. `seq` gives the order rows were inserted. Debezium's default outbox columns are `id`, `aggregatetype`, `aggregateid`, `type`, `payload`. Mine have slightly different names. The Outbox Event Router maps them in config (`table.field.event.id`, `.key`, `.type`, `.payload`), so a move to CDC needs config, not a schema change. Debezium reads real tables from the database log, so a view would not work. With Debezium, the relay and the SENT update go away. The usual pattern is insert, then delete. **[CONFIRM DB: PostgreSQL is the model.]**

### 3.5 The publisher side

```java
@Service
@RequiredArgsConstructor
public class ShiftChangeService {

    private final ShiftChangeRepository changes;
    private final OutboxPublisher outbox;   // from wfm-outbox-starter (made up)

    @Transactional
    public ShiftChange approve(String changeId, String managerId) {
        ShiftChange change = changes.findByIdForUpdate(changeId)   // row lock: one writer per change
                .orElseThrow(() -> new NotFoundException(changeId));
        change.approve(managerId);                                  // aggregateVersion++
        changes.save(change);

        // Same transaction, same connection. Commit saves both rows, or neither.
        outbox.add("ShiftChange", change.getId(), "ShiftChangeApproved",
                   change.getAggregateVersion(), ShiftChangeApprovedPayload.from(change));
        return change;
    }
}
```

`OutboxPublisher.add` only does an `INSERT`. It never talks to Kafka. If the transaction rolls back, the event row is gone too.

The row lock on the shift change (`SELECT ... FOR UPDATE`) matters. Two approvals of the same change can't commit in parallel. So `seq` order matches the real order for each change.

### 3.6 The relay

Three rules shape the relay:
1. **Order first.** Always send the oldest pending rows. On any failure, pause the whole relay, then start again from the oldest row. No row gets its own retry time.
2. **No open transaction while waiting for Kafka.** Read the batch in a short query. Send with no transaction open. Mark the sent rows in a second short transaction.
3. **Fail fast.** The relay has its own producer with short timeouts, and checks the first record before sending the rest.

One lock: ShedLock. No second lock, no `SKIP LOCKED` (see "If two runs ever overlap" below).

```java
@RequiredArgsConstructor          // created by the starter's auto-config (below)
class OutboxRelay {

    private final OutboxRepository repo;
    private final KafkaTemplate<String, String> relayKafka;   // built by the starter, not a bean (see below)
    private final OutboxProperties props;                     // topic per aggregate type, batch size
    private final Clock clock;
    private final RelayMetrics metrics;                      // Micrometer counters and gauges
    private Instant pausedUntil = Instant.EPOCH;              // in this instance's memory only
    private int failures = 0;

    @Scheduled(fixedDelay = 500)
    @SchedulerLock(name = "outbox-relay", lockAtMostFor = "PT5M")   // ShedLock: one active instance per run
    public void publishBatch() {
        if (clock.instant().isBefore(pausedUntil)) return;          // backoff after a failure

        // Short read, no row locks:
        // SELECT * FROM outbox_event WHERE status = 'PENDING' ORDER BY seq LIMIT 300
        List<OutboxEvent> batch = repo.headOfQueue(props.getBatchSize());
        if (batch.isEmpty()) return;

        int ok = 0;
        try {
            // Probe: send the oldest row and wait. If Kafka is down, we know within a minute, not hours.
            relayKafka.send(toRecord(batch.get(0))).get();
            ok = 1;
            List<ListenableFuture<SendResult<String, String>>> acks = new ArrayList<>();
            for (OutboxEvent e : batch.subList(1, batch.size())) {
                acks.add(relayKafka.send(toRecord(e)));
            }
            relayKafka.flush();
            for (var f : acks) { f.get(); ok++; }        // seq order; stops at the first failure
            failures = 0;
        } catch (Exception ex) {
            if (ex instanceof InterruptedException) Thread.currentThread().interrupt();   // shutting down: keep the flag
            failures++;
            long waitMs = Math.min((1L << Math.min(failures - 1, 5)) * 1_000, 30_000);  // 1, 2, 4 ... 30 s
            pausedUntil = clock.instant().plusMillis(waitMs);
            metrics.sendFailed(batch.get(ok), ex);
        } finally {
            // Short transaction, fenced:
            // UPDATE outbox_event SET status = 'SENT', sent_at = now()
            //  WHERE seq IN (...) AND status = 'PENDING'
            if (ok > 0) repo.markSent(batch.subList(0, ok));
        }
    }
}
```

The relay producer and the lock, in the starter's auto-config:

```java
@Configuration
@EnableScheduling
@EnableSchedulerLock(defaultLockAtMostFor = "PT5M")
class OutboxRelayAutoConfiguration {

    @Bean
    LockProvider outboxLockProvider(DataSource dataSource) {          // ShedLock 4.x, JDBC
        return new JdbcTemplateLockProvider(JdbcTemplateLockProvider.Configuration.builder()
                .withJdbcTemplate(new JdbcTemplate(dataSource))
                .usingDbTime()                                         // lock times from the DB clock
                .build());
    }

    @Bean
    OutboxRelay outboxRelay(KafkaProperties boot, OutboxProperties props, OutboxRepository repo,
                            RelayMetrics metrics) {
        Map<String, Object> p = new HashMap<>(boot.buildProducerProperties());  // bootstrap servers, TLS, SASL
        p.putAll(props.getRelayProducer());          // Map<String, String> from outbox.relay.producer.*, over Boot's
        // Not a ProducerFactory or KafkaTemplate bean on purpose: Boot backs off its own
        // defaults when it sees one, and the DLT recoverer needs Boot's default template.
        var relayKafka = new KafkaTemplate<String, String>(new DefaultKafkaProducerFactory<>(p));
        return new OutboxRelay(repo, relayKafka, props, Clock.systemUTC(), metrics);
    }
}
```

```sql
-- ShedLock's table (Flyway, in each publisher DB)
CREATE TABLE shedlock (
  name       VARCHAR(64)  PRIMARY KEY,
  lock_until TIMESTAMP    NOT NULL,
  locked_at  TIMESTAMP    NOT NULL,
  locked_by  VARCHAR(255) NOT NULL
);
```

`toRecord` builds a `ProducerRecord` with the topic, the key (`aggregate_id`) and the payload, plus `eventId` and `tenantId` headers.

Points to know:
- **Why backoff is relay-wide.** Say row 50 fails and gets its own "retry in 8 seconds". A new row 400 for the same change is saved a second later. The next run would send row 400 first. Kafka would get "cancelled" before "approved". With a relay-wide pause, the next run starts at row 50 again. Nothing newer can go first.
- **One active relay.** ShedLock keeps one row per lock name in a `shedlock` table, with a `lock_until` time. An instance takes the lock with a short update, runs, and releases it. So any instance can take the next run. `lockAtMostFor = 5 min` is well above the worst batch. With the timeouts below, one batch takes at most about two minutes: a 60-second probe plus a 60-second flush.
- **Why no Postgres advisory lock.** `pg_try_advisory_lock` is a *session* lock, owned by one DB connection. With a Hikari pool, the lock, the read, the mark and the unlock can each borrow a different connection. An unlock on the wrong one does nothing, so the lock stays on a pooled connection. Every later run then "gives up", and the relay stops in silence. The transaction version (`pg_try_advisory_xact_lock`) would need a transaction open for the whole run, which breaks rule 2. So ShedLock alone.
- **If two runs ever overlap** (a run longer than 5 minutes, which the timeouts rule out), both read from the oldest pending row. Each sends in `seq` order. So the first copy of each event still arrives before any newer event for the same change. The rest are duplicates, and consumers skip them. The `AND status = 'PENDING'` on the update is the fencing rule: a late run can't change a row that has moved on, for example one a person set to PARKED. That is also why I don't use `FOR UPDATE SKIP LOCKED`. It is for parallel workers, and it would make a second run send the *next* rows, ahead of the locked ones. That breaks order. **[CONFIRM: ShedLock, and whether you had a fencing rule]**
- **The pause is per instance.** `pausedUntil` lives in one instance's memory. If ShedLock hands the next run to instance B, B has no pause and probes at once. With 2–3 instances, that means a probe every few seconds, not every 30. Each probe is one record, so it is harmless, and order is still safe. If it mattered, `paused_until` could live in a one-row table.
- **A row whose type has no topic.** `toRecord` fails, the relay pauses, and the row blocks the queue. The oldest-pending alert fires. Better: check at startup that every aggregate type in the config has a topic.
- **Why no open transaction.** A transaction held while Kafka is slow keeps a database connection busy. It also holds back vacuum, so dead rows pile up. Short read, send, short update avoids both.
- **Mark sent only after the broker ack.** If the relay dies after sending but before the update, the rows stay PENDING. They go again on the next run, before any newer row. Consumers skip them. That is the at-least-once part.
- **Partial failures.** The idempotent producer keeps order inside a partition across its own retries. In a rare case, a later record in another partition is already acked when an earlier one fails. It is sent again next run, and consumers skip it. A state consumer's version check is the last guard.
- **The relay is a background thread.** If `send()` waits for metadata, no user request waits. That was a risk in the first version, where `send()` ran on request threads.
- **Throughput.** `fixedDelay` waits 500 ms after each run ends. So throughput is 300 / (0.5 s + batch time). The drill drained about 300 events a second, so a batch took about half a second. (If a pause ate the first seconds after Kafka came back, the real rate was a bit higher.)

Relay producer config (in Config Server, per service). These keys are read only by the relay's own producer (see the auto-config above). Boot's `spring.kafka.producer.*` keeps its defaults for every other `KafkaTemplate`, including the DLT recoverer's.

```yaml
outbox:
  relay:
    producer:                                       # relay only; bound to Map<String, String>, so dotted keys stay whole
      acks: all
      retries: 2147483647
      key.serializer: org.apache.kafka.common.serialization.StringSerializer
      value.serializer: org.apache.kafka.common.serialization.StringSerializer
      enable.idempotence: true                      # set explicitly (3.0.0/3.1.0 default bug)
      max.in.flight.requests.per.connection: 5
      max.block.ms: 5000                            # default 60000; fail fast with no metadata
      request.timeout.ms: 30000                     # the default; Kafka advises > broker replica.lag.time.max.ms (30 s)
      delivery.timeout.ms: 60000                    # default 120000; must be >= linger.ms + request.timeout.ms
```

Why `request.timeout.ms` stays at 30 s: the Kafka docs advise keeping it above the broker's `replica.lag.time.max.ms` (30 s since Kafka 2.5). Below that, the producer can give up on a request the broker would still complete, and retry it for nothing. Idempotence would drop those duplicates, but there is no reason to cause them.

Why short timeouts: with no topic metadata (a new relay instance, or a restart during an outage), each `send()` blocks up to `max.block.ms`. The timeout comes back as a failed future, so a plain loop keeps going: 300 × 60 s = 5 hours. The probe and the 5-second limit stop that.

Broker side (platform team): 3 brokers, replication factor 3, `min.insync.replicas=2` **[CONFIRM]**. With `acks=all`, one broker can fail with no data loss and no stop.

### 3.7 Cleanup and table growth

- A daily job deletes SENT rows older than 7 days (N9), in chunks of a few thousand. It uses the `sent_at` index, so it never scans the whole table or holds a big lock.
- Each event makes three row versions in Postgres: the insert, the update to SENT, and the delete. The update changes `status`, which is in the partial index, so it can't be a cheap in-place (HOT) update.
- So autovacuum matters. I'd tune it to run more often on this table. Short relay transactions also help, because a long open transaction stops vacuum from cleaning.
- Pending rows are few, so the partial index stays tiny. The relay query is an index scan.
- If volume grew a lot, I'd partition the table by day and drop old partitions instead of deleting.
- Why keep 7 days: to answer "was this event sent, and when?" during support, and to replay if a consumer had a bug.

### 3.8 The consumer helper

```java
@Component
@RequiredArgsConstructor
class ShiftChangeConsumer {

    private final IdempotentHandler idem;          // from wfm-outbox-starter (made up)
    private final ComplianceRecorder recorder;

    @KafkaListener(topics = "wfm.billboard.events", groupId = "compliance-service")
    public void onEvent(ConsumerRecord<String, String> rec, Acknowledgment ack) {
        EventEnvelope e = EventEnvelope.parse(rec.value());   // throws InvalidEventException on bad JSON
        // One local transaction:
        //   INSERT INTO processed_event(event_id) VALUES (?) ON CONFLICT DO NOTHING
        //   1 row inserted -> run the business change; 0 rows -> a duplicate, skip it.
        idem.handleOnce(e.getEventId(), () -> recorder.apply(e));
        ack.acknowledge();   // commit the offset only after the DB commit
    }
}
```

```sql
CREATE TABLE processed_event (
  event_id     UUID        PRIMARY KEY,
  processed_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

```yaml
spring:
  kafka:
    listener:
      ack-mode: manual   # needed for the Acknowledgment parameter
```

- **Why ON CONFLICT and not "catch the duplicate key".** In Postgres, a primary-key error aborts the whole transaction. With JPA, it also shows up only at flush, after the business change already ran. `ON CONFLICT DO NOTHING` plus the row count is clean. If two instances get the same event during a rebalance, the second insert waits on the unique index, then sees the conflict.
- **DB side effects** (compliance, schedule sync's own records): fully duplicate-safe. The ID and the change commit together.
- **Offset commit.** Spring Kafka already turns off Kafka's auto commit and commits after the listener returns (since 2.3). I used manual ack so the commit sits right next to the DB commit in the code. A crash between the two means a redelivery, which is then skipped.
- **Clean-up of `processed_event`.** Keep IDs longer than the longest redelivery window: Kafka retention (7 days) plus outbox retention (7 days). Delete older rows in chunks. A replay older than that would rely on the state consumers' version check. **[CONFIRM retention]**

**Late or out-of-order events.** The relay rules in 3.6 stop reordering at the source. This is only the last guard, and it depends on the consumer:

| Consumer | On an older version | Why |
|---|---|---|
| Schedule sync | Ack and ignore | Only the latest state belongs in the core schedule |
| Compliance, current-state table | Keep the higher version | Same reason |
| Compliance, consent log | Always append (keyed by event ID) | The law needs a record of every request and approval |
| Notifications | It keeps a small latest-version-per-change table from the events it reads. If the change is already cancelled, skip the push for the late approval | Telling someone "approved" after "cancelled" is wrong |

Why not "wait for the missing version"? The missing event is usually *behind* the late one in the same partition. Retrying the late one would block the partition, so the missing one would never arrive.

**Skipped still means processed.** An event a consumer ignores (an older version in schedule sync, a late approval in notifications) still inserts its `processed_event` row. Otherwise the count check in 3.12 comes up short.

**External side effects** (push, email, the WFM core API, the timecard API). The duplicate window is small, but it is not milliseconds. Two causes:
1. The service crashes after the call and before it records the ID.
2. The call times out, but the provider did deliver. If the timeout went to the error handler, 6 retries with no key could mean up to 7 pushes.

What the design does (one rule):
- **With an idempotency key** (`Idempotency-Key: <eventId>`), a timeout is retried with the same key. The other system drops the repeat. The WFM APIs and the email provider are the main ones. **[CONFIRM which had keys]**
- **Without a key** (push), a timeout is recorded as UNKNOWN ("maybe sent"). It is not retried and it does not go to the DLT. It is counted in a metric and listed in a daily report. The user still sees the change in the app. One missed push is cheaper than several.
- The listener handles the timeout itself, with no exception. An exception would go to the error handler, and from there to retries or the DLT. A DLT replay would then push again, the duplicate the rule is meant to stop.

`notification_sent(event_id, status)` has four states: PENDING (a call is in flight, or the service crashed mid-call), DONE, UNKNOWN (timed out) and FAILED (the provider said no, or we never connected, so it was surely not sent).

```java
// notification-service listener, push part (sketch)
EventEnvelope e = EventEnvelope.parse(rec.value());
SendState prior = sent.claim(e.getEventId());       // own short transaction: insert PENDING (or set FAILED back to PENDING); returns the old state
if (prior == SendState.DONE || prior == SendState.UNKNOWN || prior == SendState.PENDING) {
    // DONE: already sent. PENDING or UNKNOWN: maybe sent. Never push twice.
    idem.handleOnce(e.getEventId(), () -> sent.markUnknownIfPending(e.getEventId()));
} else {                                             // a new row, or FAILED (surely not sent)
    try {
        push.send(toMessage(e));                     // short HTTP timeout
        idem.handleOnce(e.getEventId(), () -> sent.mark(e.getEventId(), SendState.DONE));
    } catch (PushTimeoutException t) {               // maybe delivered
        idem.handleOnce(e.getEventId(), () -> sent.mark(e.getEventId(), SendState.UNKNOWN));
        metrics.pushUnknown();
    } catch (PushNotSentException notSent) {         // refused or no connection: safe to retry
        sent.mark(e.getEventId(), SendState.FAILED);
        throw notSent;                               // normal back-off, then the DLT
    }
}
ack.acknowledge();
```

So a redelivery that finds a PENDING row treats it as maybe sent and skips it. There is no "check the provider's status" step: FCM and APNs have no lookup for "was message X delivered?".

### 3.9 Consumer errors and the dead-letter topic

```java
static BackOff standardBackOff() {
    var backoff = new ExponentialBackOffWithMaxRetries(6);          // waits 1, 2, 4, 8, 16, 32 s
    backoff.setInitialInterval(1_000);
    backoff.setMultiplier(2.0);
    backoff.setMaxInterval(32_000);
    return backoff;
}

@Bean
DefaultErrorHandler errorHandler(KafkaTemplate<Object, Object> template) {
    var recoverer = new DeadLetterPublishingRecoverer(template);   // -> <topic>.DLT, same partition number
    var handler = new DefaultErrorHandler(recoverer, standardBackOff());
    handler.addNotRetryableExceptions(InvalidEventException.class);  // bad data: no point retrying
    return handler;
}

// Schedule sync's own container factory. Errors are classified.
@Bean
DefaultErrorHandler scheduleSyncErrorHandler(KafkaTemplate<Object, Object> template) {
    var handler = new DefaultErrorHandler(new DeadLetterPublishingRecoverer(template), standardBackOff());
    // "The core is down": retry in place, without a limit. Anything else: null = the default above
    // (6 retries, then the DLT): a 4xx, a failed conditional update, a bug.
    handler.setBackOffFunction((rec, ex) -> isDependencyDown(ex)
            ? new FixedBackOff(30_000L, FixedBackOff.UNLIMITED_ATTEMPTS) : null);
    handler.setResetStateOnExceptionChange(true);   // the core comes back but now answers 409: start a fresh count
    handler.addNotRetryableExceptions(InvalidEventException.class);   // bad data: straight to the DLT
    return handler;
}

static boolean isDependencyDown(Throwable ex) {
    for (Throwable t = ex; t != null; t = t.getCause()) {        // the cause may be wrapped (HTTP client, Resilience4j)
        if (t instanceof DependencyUnavailableException          // ours: connect/read timeout, 5xx from the core API
                || t instanceof CallNotPermittedException) {      // Resilience4j: the breaker is open
            return true;
        }
    }
    return false;
}
```

- **What Spring Kafka 2.8 gives you.** `addNotRetryableExceptions` sends a type straight to the recoverer. `setBackOffFunction` picks a `BackOff` per record and exception; returning null means the handler's default. `setResetStateOnExceptionChange(true)` restarts the retry count, and picks a new back-off, when the exception type changes. All three are in the 2.8 reference.
- That is 6 retries after the first try, so 7 attempts. The waits add up to about 63 s.
- Retries are "seek and poll again". Each single wait (at most 32 s, or 30 s for schedule sync) must stay under `max.poll.interval.ms` (5 min by default). Both do.
- **A slow core API is the bigger risk.** The whole poll must finish inside `max.poll.interval.ms`. With the default `max.poll.records` (500) and a 5 s HTTP timeout, one poll could take 500 × 5 = 2,500 s, far over 300 s, and the group would rebalance in a loop. So schedule sync uses `max.poll.records: 50`, a 2 s HTTP timeout and a breaker that opens fast: 50 × 2 + 30 = 130 s, under 300 s. **[CONFIRM: model values]**
- **One thread, all its partitions.** `DefaultErrorHandler` sleeps the consumer thread during a back-off. So every partition on that consumer waits, not just the failing one. With the core down, they would all fail anyway.
- **Bad JSON.** The listener uses `StringDeserializer` and parses the JSON itself. So bad JSON is not a `DeserializationException`. `EventEnvelope.parse` throws `InvalidEventException`, which is not retryable, so it goes straight to the DLT.
- **DLT partitions.** `DeadLetterPublishingRecoverer` writes to the same partition number by default. So `<topic>.DLT` needs at least as many partitions as the source topic.
- `DefaultErrorHandler` is Spring Kafka 2.8 (Nov 2021). On 2.7 the same setup is `SeekToCurrentErrorHandler`. **[CONFIRM your version]**
- **The DLT is for messages we can't process,** not for outages. Bad data goes straight there. Permanent errors (a 4xx, a failed conditional update, a bug) go there after 6 retries. Any new DLT message raises an alert. Push timeouts never get there (3.8).
- **One DLT per source topic, shared by all groups.** `wfm.billboard.events.DLT` gets failures from all four consumer groups. To count per group, read the `KafkaHeaders.DLT_ORIGINAL_CONSUMER_GROUP` header (added in 2.8), or give each group its own destination resolver. Runbook: check the DLT count per group, read the failure headers, fix the cause, then republish to the main topic. The replay reaches every group. The groups that already processed it skip it through `processed_event`.
- **When a dependency is down** (for example, the WFM core API for an hour): schedule sync does not send events to the DLT. Sending 180,000 good events to a DLT and replaying them by hand would also mix up their order. Instead it retries the same record every 30 seconds, so the partition waits and order is kept. A circuit breaker on the core API stops us from hammering it. Another option is to pause the listener container until the breaker closes. After about 5 minutes stuck, schedule sync publishes one ScheduleSyncFailed event through its own outbox, in a separate transaction. A small marker row keyed by the event ID makes sure it is published once, not on every retry. `notification-service` then tells the manager the change hasn't reached the schedule yet. When the core is back, the partition just moves on. **[CONFIRM: model; you may have paused the container instead.]**
- **Only the head event gets flagged.** ScheduleSyncFailed covers the event being retried. Changes queued behind it on the same partitions are not flagged one by one. The consumer-lag alert is the real outage signal.

### 3.10 The platform parts (owned by the platform team; know them well)

**Eureka.** Two peer instances. Defaults (the docs advise keeping them in production): a new instance can take up to 3 heartbeats to be visible to all clients; heartbeat every 30 s, an instance expires after 90 s without one, clients refresh their registry copy every 30 s. Spring Cloud LoadBalancer also caches the list (35 s by default). The server also has a 60 s eviction timer and a 30 s response cache. So a crashed instance can stay in a caller's list for a few minutes, up to about 5–6 in the worst case: about 4 minutes with a normal lease expiry, up to about 5.6 if expiry takes twice the lease. (From memory: Eureka's own code notes that expiry can take about twice the lease.) Mitigations: graceful shutdown (the instance deregisters), the gateway's retry filter for GETs, and a circuit breaker.

Self-preservation: if Eureka gets far fewer heartbeats than expected (below 85% by default), it stops expiring instances. It assumes a network problem, not a mass crash. Safer than wiping the registry, but stale entries stay longer. Callers must handle a dead instance anyway.

**Config Server.** Git-backed repo `wfm-config-repo` *(made up)* with profiles dev, qa, staging, prod.

```yaml
spring:
  application:
    name: shift-billboard-service
  config:
    import: "configserver:"          # no "optional:" -> fail fast
  cloud:
    config:
      fail-fast: true
      retry:
        max-attempts: 10
        initial-interval: 1000
        multiplier: 1.5
        max-interval: 2000           # the default; waits 1, 1.5, then 2 s each
```

Retry needs `spring-retry` on the classpath (and `spring-boot-starter-aop` for the old bootstrap way). With these values, the client tries for about 16–17 seconds before it gives up: 1 + 1.5 + 7 × 2 = 16.5 s of waits.

- I chose fail-fast with retry. A publisher that starts with wrong Kafka or DB settings is worse than one that doesn't start. Retry covers a Config Server restart.
- Secrets (DB passwords, Kafka credentials) are not in Git. They come from the platform's secret store. **[CONFIRM which]**
- Refresh: `@RefreshScope` beans and `@ConfigurationProperties` reload on `POST /actuator/refresh`. Spring Cloud Bus can broadcast it. **[CONFIRM if you used Bus]** Rule: only refresh safe settings (feature flags, timeouts). Connection settings, like Kafka bootstrap servers, need a restart.

**Spring Cloud Gateway.**

```yaml
spring:
  cloud:
    gateway:
      routes:
        - id: billboard
          uri: lb://shift-billboard-service
          predicates:
            - Path=/billboard/**
          filters:
            - StripPrefix=1
            - name: CircuitBreaker
              args:
                name: billboard
                fallbackUri: forward:/fallback/billboard
            - name: Retry
              args:
                retries: 2
                methods: GET
                series: SERVER_ERROR
        - id: notifications                      # notification preferences (made up path)
          uri: lb://notification-service
          predicates:
            - Path=/notifications/**
          filters:
            - StripPrefix=1
```

I wrote these two routes and the profile config for both services.

- `lb://` means "ask Spring Cloud LoadBalancer, which asks Eureka". Ribbon is gone since 2020.0.
- Circuit breaker is Resilience4j (Hystrix is gone).
- Retry only for GET (the Retry filter's defaults are GET only, 3 retries, on 5xx; I set 2). A POST like "approve" is retried only by the client, with an idempotency key.
- The gateway checks the OAuth 2.0 JWT (Spring Security resource server). It sets `X-Tenant-Id` from the token claim and removes any tenant header the client sent. **[CONFIRM: you may have used the company's API gateway in front.]**

**Why Eureka and not Kubernetes or AWS Cloud Map?** The services ran as Docker containers on EC2 **[CONFIRM]**, and the platform team already ran Spring Cloud. On Kubernetes, its own service discovery would replace Eureka. Cloud Map was an option, but Eureka worked with Spring Cloud LoadBalancer with no extra code. It was the platform team's choice, not mine.

### 3.11 The first version and why it lost events

```java
@Transactional
public ShiftChange approve(...) { ... }        // commit

// called after the method returns
kafkaTemplate.send("wfm.billboard.events", change.getId(), json);   // fire and forget
```

Four ways this breaks:
1. **Crash between commit and send.** The change is saved. The event never leaves.
2. **Kafka down.** `send()` puts the record in a memory buffer. After `delivery.timeout.ms` (2 min), it fails. Nobody retries, so it is lost. A restart loses the whole buffer.
3. **Blocked threads (a risk).** If the producer has no metadata, `send()` blocks up to `max.block.ms` (60 s) on the request thread. In Drill A it didn't happen, because the producer already had metadata and the buffer was not full. But a restart during an outage would hit it.
4. **The reverse risk.** If you send before commit, and the commit then fails, consumers act on a change that never happened.

N5 arithmetic for the first drill: 50 events/s × 900 s = 45,000. Kafka was blocked from minute 0 to minute 15. A send made at minute *t* fails at *t* + 2. Sends from minutes 0–13 failed before Kafka came back: 13 × 60 × 50 = 39,000 lost (about 87%). Sends from minutes 13–15 were still in the buffer and went through: 2 × 60 × 50 = 6,000. Buffer check: 6,000 events × about 1 KB = about 6 MB, inside the 32 MB default `buffer.memory`.

This was found in the **first drill in staging**, not in production.

### 3.12 The drills (staging)

| Drill | How | Load | Result (model) |
|---|---|---|---|
| A. Kafka unavailable 15 min | Security-group rule blocked the services from all brokers **[CONFIRM: or stopped the brokers]** | ~50 events/s for 15 min (N4) | 0 of ~45K lost; drained ~3 min after Kafka returned; billboard API kept working (N5) |
| B. `notification-service` down 60 min | Scaled to zero | ~50 events/s | ~180K events waited in Kafka; caught up in ~8 min; 0 lost (N6) |
| C. Relay killed mid-batch, then a DB failover | `kill -9` on the relay instance during a send. Later, a separate DB failover | ~50 events/s | ~300 events sent twice; all ~300 skipped by consumers; the stub recorded no duplicate pushes; no duplicate PremiumPayFlagged rows (N7) |

- The load script replayed anonymized billboard events (ShiftPickupRequested, ShiftSwapRequested, ShiftChangeApproved and so on). The ~45K and ~180K are **billboard events**. Downstream events (ScheduleSynced, PremiumPayFlagged) were checked the same way, but counted separately (N4).
- In staging, the push and email provider was a stub, so no real phones got 45,000 pushes (N6). **[CONFIRM]**
- Drill C, part 1: ~300 is one relay batch. The relay sent it, was killed before it marked the rows, and the next relay sent the same rows again.
- Drill C, part 2: the failover proved the relay and consumers reconnect and carry on with no manual step. With async replicas, a failover can lose the last second of writes. But the change and its outbox row are in one transaction, so they are lost together. Nothing disagrees. The user may have seen "approved" for that lost change. That is a database durability question, outside the outbox. **[CONFIRM sync or async replication]**

**The count check (SQL, per drill window).** Each consumer is compared only against the event types it reads (see 3.2).

```sql
-- Publisher DB: billboard events in the window
SELECT event_type, count(*) FROM outbox_event
 WHERE aggregate_type IN ('ShiftChange', 'OpenShift')
   AND created_at BETWEEN :start AND :end
 GROUP BY event_type;                                         -- ~45,000 in total

-- Each consumer DB: drill IDs of the types this consumer reads
SELECT count(*) FROM processed_event p
  JOIN drill_event_ids d ON d.event_id = p.event_id
 WHERE d.event_type IN (:subscribedTypes);
-- = the outbox count for those types (~45,000 for notification-service)

-- Missing IDs (expected 0 rows)
SELECT d.event_id FROM drill_event_ids d
  LEFT JOIN processed_event p ON p.event_id = d.event_id
 WHERE d.event_type IN (:subscribedTypes) AND p.event_id IS NULL;

-- Plus the DLT count for each consumer group, by the DLT_ORIGINAL_CONSUMER_GROUP header (expected 0)
```

`drill_event_ids(event_id, event_type)` was exported from the publisher outbox for the window. `payroll-sync-service` reads no billboard events, so it was checked on its own PremiumPayFlagged counts against the compliance outbox. A duplicate-skip counter in the helper gave the Drill C number.

### 3.13 Monitoring

| Signal | Source | Alert (model) **[CONFIRM]** |
|---|---|---|
| Outbox backlog: count of PENDING and age of the oldest | Micrometer gauge from the relay | Oldest pending > 5 min (I proposed this one **[CONFIRM]**) |
| Relay send failures | Micrometer counter | Rising for 5 min |
| Consumer lag per group | Kafka consumer-group lag, scraped by the platform's monitoring | Lag growing for 10 min |
| DLT messages | Count on `<topic>.DLT` | Any new message (I proposed this one **[CONFIRM]**) |
| A row stuck at the head | `attempts` on the oldest pending row | Over 20 attempts: look at it, fix it, or set it to PARKED by hand |
| Duplicate skips | Counter in the helper | Dashboard only (normal after restarts) |

### 3.14 How I tested it

- **Unit tests** (JUnit 5, Mockito): relay marks sent only on ack; stops at first failure; pauses the whole relay and restarts from the oldest row; backoff math; helper skips a known ID.
- **Integration tests** with Testcontainers (PostgreSQL + Kafka): approve a change, see one Kafka record with the right key and headers. Send the same record twice, see one DB change.
- **Kafka outage in a test.** Stopping and starting a Testcontainers Kafka gives it a new random port, so the producer would point at the old one. So we paused the container instead (`pauseContainerCmd` and `unpauseContainerCmd` through `kafka.getDockerClient()`). Approve while paused, unpause, see the record arrive. Toxiproxy (`ToxiproxyContainer`) between the app and Kafka is the other way. Both keep the port. Testcontainers 1.16 (2021) has both. **[CONFIRM which]**
- **Contract test**: a JSON Schema file for each event type in a shared repo. Publisher tests check what they write. Consumer tests parse sample events. **[CONFIRM: you may have added this later; your "do differently" says earlier.]**
- **Drills** A, B and C in staging.

### 3.15 Security

- Kafka: TLS and SASL, with one principal per service. ACLs: each publisher can write only its own topic. Consumers can read only what they need. **[CONFIRM]**
- Idempotent producer and ACLs: on brokers before 2.8, an idempotent producer also needs `IDEMPOTENT_WRITE` on the cluster. From 2.8, `WRITE` on the topic is enough. Without it you get `ClusterAuthorizationException`. **[CONFIRM broker version]**
- Payload has employee IDs, not names or contact details. Consent records stay in `compliance-service`'s database.
- `tenantId` comes from the JWT at the gateway, never from the client. Consumers set the tenant context from the header and reject an event with no tenant.
- Secrets come from the secret store, not Git or logs.

### 3.16 Deploy

- Each service is a Docker image built by Jenkins (same Jenkinsfile pattern as bullet 3). **[CONFIRM]**
- Flyway adds the `outbox_event` and `processed_event` tables on deploy.
- The starter is a versioned library. Each service picks the version in its build file.
- Rollout: dev, then QA, then staging with the drills, then the pilot. **[CONFIRM]**

---

## 4. Question bank with spoken answers

> **Safe mode:** concept answers here (how the outbox works, what Eureka does, design reasons) are safe. Any answer with **[CONFIRM]**, a number not in overview 0.3, or a story about a specific event is not safe yet. For those, use the SAFE MODE answers at the top.

### A. Basics

**A1. What is a transactional outbox?**
"It is a way to save a change and send an event without losing either. The service writes the event into an outbox table, in the same database transaction as the change. A separate relay reads that table and sends the events to Kafka. So if the change is saved, the event is saved too."

**A2. What problem does it solve?**
"The dual write. Saving to the database and sending to Kafka are two separate writes. There is no transaction across both. If the service crashes between them, or Kafka is down, they disagree."

**A3. What does the API gateway do here?**
"It is the single front door. It checks the token, finds the right service through Eureka, and adds a circuit breaker. Clients see one address, not five services."

### B. Design and architecture

**B1. Walk me through the design.**
"A request comes through the gateway to the billboard service. In one transaction, it saves the shift change and an outbox row. A relay polls the outbox every half second and sends to Kafka, keyed by the change ID. Four consumers read the events. Each one saves the event ID with its own change, so repeats are skipped. Bad data goes to a dead-letter topic."

**B2. Why five services and not one?**
"Each has a different job and a different failure mode. Notifications depend on a push provider. Schedule sync depends on the core product. If those are slow, the billboard should still take requests. Honestly, at our volume a well-built single service could also work. The split was the platform direction, and a senior engineer made that call."

**B3. Why events and not direct REST calls between services?**
"With REST, the billboard would wait for four other services. If one is down, the approval fails or hangs. With events, the billboard saves and returns. Each consumer catches up on its own. A new consumer can join without changing the billboard."

**B4. Why the outbox and not change data capture with Debezium?**
"Debezium reads the database log, so it is faster and adds no polling load. But it needs a Kafka Connect cluster and logical replication on Postgres. We didn't have Kafka Connect set up for this, and log access needed DBA approval. **[CONFIRM]** Also, a stuck replication slot can fill the disk. Polling was simple and about a second was fast enough. My columns are close to Debezium's, and its router can map column names in config. So a later move needs config, not a schema change."

**B5. Why not Kafka transactions?**
"Kafka transactions make a group of Kafka writes atomic. They don't include the Postgres write. So the dual write is still there."

**B6. Why not two-phase commit?**
"Kafka doesn't support XA. And even where 2PC works, it ties every request to both systems being up. That is the opposite of what we wanted."

**B7. Why not `@TransactionalEventListener(AFTER_COMMIT)`?**
"It only moves the send to just after the commit. If the service crashes, or Kafka is down then, the event is still lost. It is the same dual write with nicer code."

**B8. What about 'listen to yourself', where you send to Kafka first and update the DB from your own event?**
"It works, but the API can't confirm the change right away. The user sees 'approved' only after the round trip. And reading your own writes gets harder. For an approval screen, the outbox was simpler."

**B9. Why a shared starter and not code in each service?**
"Three services publish. The same tricky code in three places would drift. A starter gives one tested version, with auto-configuration. A service adds the dependency and calls `outbox.add()`."

**B10. Why one topic per publisher and not one per event type?**
"Order. All events about one shift change must stay in order: requested, then approved, then cancelled. They only stay in order if they are in the same partition of the same topic. So the billboard's events share one topic, keyed by the change ID."

**B11. Why carry full state in the event, not just 'something changed'?**
"So consumers don't need to call back to the billboard. If they had to call back, a billboard outage would block them. Full state with a version also lets a state consumer, like schedule sync, ignore an older event safely. Event consumers, like notifications, still handle it."

### C. Kafka and the producer

**C1. Which producer settings matter here, and why?**
"`acks=all`, so a write is confirmed only when all in-sync replicas have it. `enable.idempotence=true`, so producer retries don't create duplicates or reorder records. `max.in.flight.requests.per.connection` at 5 or less, which idempotence needs. And short relay timeouts: 5 seconds to block, 60 seconds to deliver. Those are set only on the relay's own producer."

**C2. Weren't those the defaults?**
"In the Kafka 3.0 client, yes. Before 3.0, `acks` was 1 and idempotence was off. There was also a bug in the 3.0.0 and 3.1.0 clients where the new default was not applied. Setting it explicitly avoided both problems."

**C3. What does `min.insync.replicas` do with `acks=all`?**
"With replication factor 3 and `min.insync.replicas` 2, a write needs two copies before it is confirmed. One broker can fail, and writes still work with no loss. If two fail, writes stop instead of risking loss. **[CONFIRM the platform settings]**"

**C4. How do you keep order?**
"Four things. The key is the shift change ID, so one change goes to one partition. Only one relay per service sends, in `seq` order. On any failure, the whole relay pauses and starts again from the oldest row, so nothing newer jumps ahead. And the idempotent producer keeps order inside a partition, even when it retries."

**C5. Why does order matter for a shift change?**
"If 'cancelled' arrives before 'approved', a consumer could end up thinking the swap is on. Compliance would record consent for a swap that didn't happen. The schedule would be wrong."

**C6. How long does Kafka keep events?**
"The platform default was 7 days, I believe. **[CONFIRM]** That covers a consumer outage of hours easily. The outbox also keeps sent rows for 7 days, so we can replay from either side."

**C7. What does `max.block.ms` have to do with any of this?**
"If the producer has no metadata, `send()` blocks up to 60 seconds by default. In the first version, that could happen on request threads. In the outbox, only the relay waits. I also gave the relay its own producer with a 5-second `max.block.ms`. And it checks the first record before sending the rest. Otherwise one batch of 300 could take hours to fail."

### D. The outbox and the relay

**D1. Walk me through the relay loop.**
"Every 500 milliseconds, the active relay reads the oldest 300 pending rows. It sends the first one and waits, as a quick check that Kafka is up. Then it sends the rest and flushes. It walks the results in order. Rows up to the first failure are marked sent in a short transaction. On a failure, the whole relay pauses for 1 to 30 seconds, then starts again from the oldest row."

**D2. How do you make sure only one relay runs?**
"ShedLock picks one relay for each run. It is a lock row in the database with a 'locked until' time, set well above the longest batch. Overlap would need a run longer than 5 minutes, and the timeouts cap a run at about two. If it still happened, both runs start from the oldest row, so the cost is duplicates, which consumers skip. Rows are marked sent only if they are still pending. I don't use SKIP LOCKED, because it skips ahead and breaks order. **[CONFIRM: ShedLock]**"

**D3. Doesn't one relay limit throughput?**
"Yes, a little. One relay drained about 300 events a second in our drill. Our expected peak was about 10 a second. So we had lots of room. If we needed more, I'd split by key into several relays, each owning some keys."

**D4. Why mark 'sent' only after the ack?**
"If I marked it before, and the send failed, the event would be lost. Marking after the ack can cause a duplicate instead. A duplicate is safe. A loss is not."

**D5. How does the outbox affect database load?**
"Each change writes one extra small row. The relay query uses a partial index with only pending rows, so it is fast. Marking sent is an update by primary key. The cleanup deletes in small chunks. On our load, it was a small part of the database work."

**D6. What if a row can never be sent, like a huge payload?**
"It sits at the head of the queue, so the relay keeps pausing and retrying it, up to every 30 seconds. That blocks later rows on purpose, to keep order. The oldest-pending alert fires after 5 minutes. The runbook says: look at the row, fix it, or set it to PARKED by hand. Parking breaks order for that one change, so a person decides. **[CONFIRM: model]**"

### E. Consumers, duplicates and errors

**E1. How do consumers skip duplicates?**
"Each consumer has a `processed_event` table with the event ID as the primary key. In one transaction, it inserts the ID with `ON CONFLICT DO NOTHING`. If one row went in, it does its own change. If zero rows went in, it is a repeat, so it skips. Then the offset is committed."

**E2. Where do duplicates come from?**
"Three places. The relay crashes after sending, before marking. A consumer crashes after its DB commit, before the offset commit. And Kafka rebalances, which can replay a few records."

**E3. What about side effects outside the database, like a push notification?**
"That is harder. The helper writes a PENDING row first, then calls the provider. Where the provider takes an idempotency key, we send the event ID, so a retry is safe. Push had no key **[CONFIRM]**. So on a push timeout, we record it as 'maybe sent' and move on. It never goes to the DLT, so a replay can't send it again. A redelivery that finds a PENDING row also treats it as maybe sent."

**E4. What is a poison message, and how do you handle it?**
"A message that fails every time, like bad JSON or a request the other system always rejects. Without care, it blocks its partition forever. We use Spring Kafka's `DefaultErrorHandler`. It retries with backoff a few times, then sends the message to a dead-letter topic. Bad JSON skips the retries and goes straight there."

**E5. How do you replay from the dead-letter topic?**
"The runbook says: read the failure headers, fix the cause, then republish the message to the main topic. The DLT is shared by all consumer groups on that topic, so the replay reaches all of them. That is safe, because a group that already processed it skips the ID. A header tells us which group failed, so we count per group."

**E6. Why not retry forever?**
"For bad data or a permanent error, retrying forever just blocks the partition. Other shift changes on that partition wait. Six retries over about a minute catch short glitches. But for a dependency outage, we do retry in place, because those events are good and their order matters."

**E7. What if the WFM core API is down for an hour?**
"Schedule sync keeps retrying the same record every 30 seconds. It does not send good events to the DLT. The partition just waits, so order is kept. Only 'the core is down' errors retry forever. A 4xx or a bug still goes to the DLT after six retries. After a few minutes, it publishes ScheduleSyncFailed through its own outbox, so the manager is told. When the core is back, the partition moves on. Nothing is lost, just late. **[CONFIRM: model; you may have paused the container]**"

**E8. Why manual ack and not auto commit?**
"Spring Kafka already turns off Kafka's auto commit, and commits after the listener returns. So the default was fine too. I used manual ack so the commit sits right next to the DB commit in the code. It needs `ack-mode: manual` in the listener config. The worst case is a redelivery, which is skipped."

**E9. How do you handle an event arriving out of order?**
"First, the relay is built so it doesn't happen. As a last guard, it depends on the consumer. Schedule sync only needs the latest state, so it ignores an older version. Compliance still writes every event to its consent log. Notifications keep a small table of the latest version of each change, and skip a push for an approval that is already cancelled."

### F. Data

**F1. What data was in the events?**
"IDs and facts about the shift change. Shift ID, store, the employees by ID, the change type, who started it, the shift start and the approval time. No names, phones or emails."

**F2. What format were the events?**
"JSON, with an envelope: event ID, type, version, time, the aggregate ID and version, tenant ID, and a payload. JSON was easy to read in the DLT and in logs. **[CONFIRM: no Avro or Schema Registry in v1]**"

**F3. How did you evolve the schema?**
"Additive changes only. A new optional field is fine, and consumers ignore fields they don't know. Spring Boot's Jackson setup does that by default. A breaking change gets a new version number, and both versions are supported for a while."

**F4. How did you handle multi-tenancy?**
"Infor's cloud is multi-tenant. Every event has a tenant ID, in the envelope and in a Kafka header. The gateway sets it from the token. Consumers set the tenant context from it, and reject an event without one."

### G. Reliability and outages

**G1. What does 'during outages' cover?**
"A Kafka outage, a consumer outage, and a relay crash. We tested all three. It does not cover a database outage. If the publisher's database is down, the write itself fails and the user gets an error. There is nothing to lose, because the save failed."

**G2. What if Kafka is down for a day?**
"The outbox keeps filling. Users can still make changes. The alert fires after 5 minutes. When Kafka returns, the relay drains it. The limit is database space, and a day of our volume is small. The real cost is that people get notified late."

**G3. What if a consumer is down for longer than Kafka retention?**
"Then Kafka would delete events it hasn't read. That is why we alert on lag after minutes, not days. And the outbox keeps sent rows for 7 days, so we could republish from there."

**G4. What happens when an Eureka instance is stale?**
"A caller may route to a dead instance for a while, a few minutes in the worst case with the default timings. The gateway retries GETs, and the circuit breaker opens if errors pile up. Graceful shutdown deregisters on purpose, which makes it rare in normal deploys."

**G5. What if the Config Server is down?**
"Running services keep the settings they already loaded. A new instance retries for a while, then fails to start. I chose that on purpose. Starting with wrong Kafka or DB settings is worse than not starting."

**G6. Is config refresh safe?**
"Only for some settings. Feature flags and timeouts are fine with `@RefreshScope`. Connection settings, like Kafka servers or the database URL, need a restart. We kept those out of refresh."

### H. Scale and performance

**H1. What load did you test?**
"About 50 events a second, which is five times the expected peak. The peak is the weekly schedule-posting day. **[CONFIRM]**"

**H2. What limits throughput?**
"The single relay per service, and the database round trips. For far more volume, I'd split the relay by key, send bigger batches, or move to Debezium."

### I. Security

**I1. How was Kafka secured?**
"TLS and SASL, with one identity per service. ACLs let each publisher write only its own topic. Consumers could read only their topics. **[CONFIRM]**"

**I2. How did the gateway check users?**
"It checked the OAuth 2.0 JWT with Spring Security's resource server. It took the tenant ID from the token and removed any tenant header the client sent. So a client can't pretend to be another tenant."

### J. Testing

**J1. How did you test the outbox?**
"Unit tests for the relay logic. Integration tests with Testcontainers, using real Postgres and Kafka. One test pauses the Kafka container, makes a change, unpauses it, and checks the event arrives. Pausing keeps the same port. And the three drills in staging."

**J2. How did you test duplicate handling?**
"I sent the same record twice in an integration test and checked one DB change. In Drill C, we killed the relay mid-batch. The duplicate-skip counter matched the batch, and the stub push provider recorded no duplicate sends."

**J3. How did you count 'zero lost'?**
"SQL counts. Events written to the outbox in the drill window, by type. For each consumer, the IDs in `processed_event`, for the types it reads. I also checked for missing IDs with a left join, and the DLT counts."

**J4. How did you make the drill realistic?**
"We replayed anonymized events at five times the expected peak. We cut Kafka off at the network, like a real outage. And we used the staging setup, with three brokers, not a laptop."

### K. Requirements and stakeholders

**K1. Where did the reliability requirement come from?**
"From the product side and from the law. Fair Workweek rules mean consent and notice times must be recorded, and premium pay must be paid. A lost event is a missed record or a missed payment."

**K2. What does Fair Workweek require, roughly?**
"In cities like Chicago, schedules must be posted ahead. Late changes by the employer can cost extra pay. Chicago also pays extra for a shift that starts less than 10 hours after the last one. Swaps the employee asks for are usually exempt, but consent should be kept."

**K3. Who were the stakeholders?**
"The product owner for the billboard, the senior engineer who led the design, the platform team who ran Kafka and Eureka, QA, and the teams that owned the core schedule and payroll APIs."

**K4. How did you agree on the latency trade-off?**
"I showed the numbers: about 50 milliseconds direct but unsafe, about a second with the outbox. The product owner agreed that a second is fine for a notification. Nobody waits on a screen for these events."

### L. Deadlines

**L1. Was there a deadline?**
"The pilot date. The drills had to pass in staging before the pilot. **[CONFIRM the real date]** So I built the starter first, then the drills, and fixed issues before the pilot."

**L2. How did you fit it in?**
"I kept v1 small. Polling, not CDC. JSON, not a schema registry. One relay per service. Each of those was a choice to ship safely on time."

### M. Team

**M1. Who did what?**
"A senior engineer led the design and the topics. Teammates built most of the services. The platform team ran Kafka, Eureka and the Config Server. I owned the outbox starter, the relay, the consumer helper, the notification consumer, routes and config for the billboard and notification services, and the drills."

**M2. How did you hand it over?**
"I wrote a runbook. How to read the backlog and lag, how to replay the DLT, how cleanup works, and what each alert means. I walked the team through it before I left."

### N. Behavioral (design decisions, not invented incidents)

**N1. Tell me about a trade-off you defended.**
"Polling over the database log. The log way is faster and adds no polling queries. But it needed Kafka Connect and database log access, which we didn't have. Polling was simple, and about a second was fast enough. I kept the table compatible with Debezium, so it was not a dead end."

**N2. Tell me about learning something new fast.**
"I had not used Kafka before. I read the producer settings docs, built a small demo, and broke it on purpose. That's how I learned what `delivery.timeout.ms` really does. Then I wrote the real code."

**N3. Tell me about convincing others.**
"Some people felt the simple send-after-save was fine. Instead of arguing, I proposed a drill. Block Kafka for 15 minutes under load, and count. The numbers made the case."

**N4. Tell me about owning something end to end.**
"The outbox. I wrote the starter, the tests, the drills and the runbook. I also proposed the alerts for backlog age and DLT messages, so someone would notice a problem. **[CONFIRM]**"

**N5. What was your biggest mistake here?**
"Early on, I thought ordering was solved by the key alone. Then I saw that two relays running at once could send rows out of order. That's why I made one active relay, and reads that always start from the oldest row instead of skipping ahead. **[CONFIRM: say this only if it matches what happened; otherwise say 'I'd plan ordering first next time']**"

**N6. Tell me about dealing with ambiguity.**
"'Reliable' was not defined at first. I wrote it down as three tests: no loss when Kafka is down, no loss when a consumer is down, and no double effect after a crash. Then each test became a drill."

### O. Hard follow-ups on the bullet

**O1. "You say 'architected'. Defend the whole architecture."**
"I'd be overstating it. A senior engineer led the design. I can defend the outbox, the relay, the consumer helper and the drills in detail. I can explain the platform choices too, but they weren't mine."

**O2. "'Guaranteeing reliable delivery' is a big claim."**
"Yes, too big. The honest version is: zero of about 45,000 events lost in a 15-minute Kafka outage drill, with at-least-once delivery and duplicate-safe consumers."

**O3. "Is 45,000 a lot?"**
"No, it is not big-data scale. It is 15 minutes at about five times our expected peak. The point is not size. It is that every one of them arrived."

**O4. "How do you know the drill was a fair test?"**
"We tested the failure the design was meant for: Kafka unreachable while users keep working. We used five times peak load. And we ran the same drill on the old version first, which lost most events. So the drill could catch a loss."

**O5. "Your first version lost 87%. Wasn't that bad engineering?"**
"It was the common first version, and we found the problem in a staging drill, before production. That's what drills are for. **[CONFIRM before quoting 87%]**"

**O6. "Why not just retry the send in the API?"**
"Retries in the API keep the user waiting and still lose events on a crash. The event only lives in memory. The outbox makes it durable first."

**O7. "Why not make the producer buffer bigger and the timeout longer?"**
"It's still memory. A restart loses it. And a long block on request threads hurts the API. Durability needs a disk, and we already had one: the database."

**O8. "What would break this design?"**
"Much higher volume, where one relay per service is too slow. A consumer with a side effect that can't use an idempotency key. And a developer who saves a change without calling the outbox. Code review and a test helper cover that last one."

**O9. "Did you build Eureka, Config and the gateway?"**
"No. The platform team ran them. I wrote gateway routes and config for the billboard and notification services, and I understand how they behave. I'm not claiming I built them."

### P. Future and improvements

**P1. What would you improve?**
"Move to Debezium once Kafka Connect exists. Add a schema registry with Avro or JSON Schema. Add contract tests from day one. And build a small UI to see and replay the DLT."

**P2. How would you scale it 100 times?**
"Split each relay by key, so several relays send in parallel. Or move to CDC. Add partitions and consumer instances. And partition the outbox table by day."

### Q. Bar-raiser follow-ups (round 1)

**Q1. "Your relay failed on row 50 and backed it off 8 seconds. Row 400 for the same shift change came a second later. What does the next poll send?"**
"With a per-row retry time, it would send row 400 first, and that breaks order. So the backoff is for the whole relay, not per row. After a failure, the relay pauses, then starts again from the oldest pending row. Row 50 goes before row 400."

**Q2. "A new relay instance starts while Kafka is down. How long does one batch take?"**
"With default settings, very long. A new producer has no metadata, so each `send()` can block 60 seconds. The timeout comes back as a failed future, so a simple loop keeps going: 300 times 60 seconds. So the relay has its own producer with a 5-second block and a 60-second delivery timeout. It also sends one record first and waits. The worst batch is then about two minutes, under the 5-minute lock."

**Q3. "Approved arrives after Cancelled. Compliance ignores it as an older version. Where is the consent record?"**
"It would be lost, so compliance doesn't do that for consent. It has two parts. The consent log appends every event, keyed by event ID, whatever the version. The current-state table keeps the highest version. Only state consumers, like schedule sync, may drop an older version. And the relay rules stop most reordering at the source."

**Q4. "Two employees ask to pick up the same open shift. Different changes, different keys, maybe different partitions. Can schedule sync apply them in the wrong order?"**
"Only one of them can be approved. The billboard locks the open shift row when a manager approves, so the second approval fails. Schedule sync then gets one approval for that shift. For extra safety, its call to the core API is a conditional update on the shift's version. **[CONFIRM the core API check]**"
Fallback: "Only one pickup can be approved, because the billboard checks the shift is still open in the same transaction."

**Q5. "The core API is down for an hour. Show me your DLT and how you replay in order."**
"The DLT would be empty. A dependency outage is not a message we can't process, so schedule sync retries the same record every 30 seconds. The partition waits, and order is kept. The manager gets a ScheduleSyncFailed notice after a few minutes. When the core is back, the partition moves on. **[CONFIRM: you may have paused the container instead]**"

**Q6. "Your push provider timed out but actually delivered. Your error handler retries 6 times. How many pushes?"**
"If the timeout reached the error handler, up to 7: the first try plus 6 retries. So it doesn't reach it. The listener catches the timeout, records the push as 'maybe sent', saves the event ID and acks. No exception, so no retry and no DLT. And a redelivery that finds the PENDING row skips the push too."

**Q7. "A consumer rebalance happens in the middle of a batch. What gets redelivered?"**
"Everything after the last committed offset. With manual ack after the DB commit, that is only records not yet committed. Some may already be in `processed_event`, so they are skipped. In 2022, the default rebalance stopped all consumers in the group for a moment. Cooperative rebalancing was not the default yet."

**Q8. "Why ShedLock and not just one relay pod?"**
"One pod is a single point of failure for sending. If it dies, nothing is sent until someone restarts it. With ShedLock, any instance can take over on the next run. The cost is a short handover delay, at most the lock time."

**Q9. "You use JSON with no registry. A teammate renames a field. What stops it reaching prod?"**
"The rule is additive changes only, and consumers ignore unknown fields. The real stop would be contract tests on the JSON Schema in CI. **[CONFIRM if they ran in v1]** Without them, a rename would break the consumer's parsing, and those events would go to the DLT. The DLT alert would catch it fast."

**Q10. "Your load is 10 events a second. Why not call the four services directly, with a DB retry table?"**
"A DB retry table written in the same transaction is an outbox. So we'd build the same thing. Calling four services directly also ties the billboard to all four being up. Honestly, the volume didn't need Kafka for scale. We used it for decoupling, and new consumers could join later."

**Q11. "Who decided 'about a second' is fine, and what would make it not fine?"**
"The product owner agreed, after I showed the numbers. Nobody waits on a screen for these events. If a user had to wait on screen, for example to see that a swap reached the schedule, we'd need a different design."

**Q12. "You had never used Kafka. How long did the starter take, and who reviewed it?"**
"Weeks, not days. I built a small demo first, then the starter. The senior engineer reviewed the design and the code. **[CONFIRM the timeline]**"
Fallback: "It took a few weeks. My senior engineer reviewed it."

**Q13. "min.insync.replicas is 2 and two brokers are down. What does the relay see? What does the user see?"**
"The relay gets not-enough-replicas errors, so it pauses and retries. The outbox grows. The user sees nothing, because the billboard only writes to Postgres. The backlog alert fires after 5 minutes."

**Q14. "Your drill ran at 50 events a second and your expected peak is 10. Where did 10 come from?"**
"It was an estimate for the pilot, on the weekly schedule-posting day. That is when most pickups and swaps happen. I'd call it an estimate, not a measurement. We tested at five times that to be safe. **[CONFIRM the pilot size]**"

### R. Fresh-interviewer follow-ups (round 2)

**R1. "Is your relay lock a session lock or a transaction lock? With Hikari, which connection holds it?"**
"Neither. I don't use a Postgres advisory lock. A session advisory lock belongs to one connection, and a pool hands out a different one each time, so the lock can leak. The transaction version would need a transaction open for the whole run. So it's ShedLock: a lock row with a 'locked until' time, longer than the worst batch. **[CONFIRM: ShedLock]**"

**R2. "The core API returns 409 on your conditional update. With unlimited retries, what happens to that partition?"**
"It doesn't retry forever. Only 'the core is down' errors do: timeouts, 5xx, or the breaker being open. A 409 is a real failure. It gets six retries, then goes to the DLT, and the DLT alert fires. Spring Kafka 2.8 lets you pick the back-off per exception for that."

**R3. "A push times out and you don't retry it. Where does that record go? The DLT?"**
"No. The listener catches the timeout itself. It marks the push as 'maybe sent', saves the event ID and acks. There is no exception, so no retry and no DLT. So a replay can't push it twice. It shows up in a report instead."

**R4. "Instance A is in a 30-second pause. ShedLock gives the next run to instance B. Does B wait?"**
"No. The pause lives in each instance's memory. So B probes right away with one record. That's harmless, and order is still safe. If it mattered, I'd keep the pause time in a one-row table."

**R5. "The core API is slow, 5 seconds per call, not down. `max.poll.records` is 500. What happens to the group?"**
"One poll could take 500 times 5 seconds. That is far over the 5-minute `max.poll.interval.ms`, so the group rebalances in a loop. So schedule sync takes 50 records a poll, with a 2-second HTTP timeout and a breaker that opens fast. That keeps a poll near 2 minutes. **[CONFIRM: model values]**"
Fallback: "I'd keep records per poll times the call timeout well under `max.poll.interval.ms`."

**R6. "Why is your `request.timeout.ms` not below the broker's `replica.lag.time.max.ms`?"**
"Kafka advises keeping it above that, 30 seconds by default. Below it, the producer can give up on a request the broker would still finish, and retry it for nothing. Idempotence would drop the duplicate, but there's no reason to cause it. So I kept 30 seconds, and made the delivery timeout 60."

**R7. "`seq` comes from the insert, not the commit. Can the relay see seq 101 before seq 100?"**
"Yes, for two different changes. That's fine, because the relay reads all pending rows from the oldest, not 'everything after the last seq'. So 100 goes on the next run. For one change it can't happen. The row lock on the change means its writes commit one after another."

**R8. "Approved, then PremiumPayFlagged, then Cancelled. Is the premium line reversed?"**
"None of the eight event types reverses it. Compliance decides by the law, from its current-state table. A late cancel by the employer can itself owe predictability pay. A real reversal would be a new event type or a negative pay line. **[CONFIRM]**"
Fallback: "I'd leave that to the compliance rules owner. The design would add a new event type, not edit the old line."

**R9. "Premium pay shows up in the timecard export as a new pay code. A client has no mapping for it. What happens?"**
"The export holds the line and lists it before the payroll cutoff. It doesn't send it with a guessed code. So adding the mapping is part of onboarding a client for the billboard."

**R10. "Four consumer groups share one DLT. How do you count per group, and is a replay safe for the others?"**
"Spring Kafka 2.8 adds a header with the original consumer group, so we count by that. A replay to the main topic reaches all four groups. The groups that already processed it skip it, because the event ID is in their `processed_event` table."

**R11. "During Drill A, how often did the new relay probe Kafka, and what did a failed probe cost?"**
"With metadata cached, a probe could take up to the 60-second delivery timeout to fail. Then the relay paused up to 30 seconds. So about one probe every minute and a half, per instance. Nothing else waited, and no DB transaction was held."

**R12. "A row's `aggregate_type` has no topic in the config. What does the relay do?"**
"It fails at the head of the queue on every run, so it blocks everything behind it. The oldest-pending alert fires after 5 minutes. The runbook says to fix the config, or park the row. Better: check at startup that every type has a topic."

**R13. (bullet 1 → 3) "Compliance flags premium pay after payroll already exported that period. What does payroll see?"**
"The design adds the line to the WFM timecard as a new row. The next export picks it up, because it sends rows that are new or changed since the last acknowledged export. The exported period is not edited in place. So late premium pay lands in the next pay period. **[CONFIRM]**"
Fallback: "I'd have to check how payroll handled late lines. The rule I'd want is: add a new line, never edit an exported one."

**R14. (bullet 1 ↔ 3) "In 2021 you used REST batches for the ERP. In 2022 you used Kafka between services. Why not events for the ERP too?"**
"The client's systems were batch-based and could call REST easily. Running a Kafka producer and tracking offsets would have been a big ask for them. Inside our platform, we owned both ends, so events fit. The idea was the same both times: save first, process later, and make retries safe."

**R15. (bullet 1 ↔ 3) "You used idempotency in both bullets. Compare the API's Idempotency-Key with the consumer's `processed_event` table."**
"In the API, the client picks the key. We store it with a hash of the body and the job. The same key and body get the same job back; a different body gets a 422. In the consumer, the event ID comes from the outbox row. It is saved in the same transaction as the change, and a repeat is skipped. Both store the key together with the effect."

**R16. (bullet 2 ↔ 1) "The rest-between-shifts rule is in LFSO and in compliance-service. Is the same law coded twice?"**
"They are two moments. LFSO checks it when the schedule is built, to avoid a short rest. Compliance-service records consent and flags premium pay when a billboard change creates one after posting. They should share one rule config per location, like 10 hours and 1.25 times pay in Chicago. I'd call that a known gap. I didn't unify them."

---

## 5. Technical notes, decisions and trade-offs

### Components

| Component | Owner | Job |
|---|---|---|
| `wfm-outbox-starter` *(made up)* | You | Auto-config, `OutboxPublisher`, `OutboxRelay`, cleanup job, `IdempotentHandler`, metrics |
| `outbox_event` table (per publisher DB) | You | Durable event store, written in the business transaction |
| `processed_event` table (per consumer DB) | You | Event IDs already handled, for duplicate skipping |
| `OutboxRelay` | You | Poll the oldest rows, probe, send, mark sent after ack, pause the whole relay on failure |
| Notification consumer | You | Reads billboard events, sends push and email (idempotency key where the provider takes one; push timeouts recorded as UNKNOWN) |
| Gateway routes and config for the billboard and notification services | You | Routes, circuit breaker, retry for GETs, profile config |
| Drill scripts and the count check | You | Load replay, failure injection, SQL counts |
| Runbook | You | Backlog, lag, DLT replay, cleanup, parking a stuck row |
| Backlog-age and DLT alerts | You proposed them **[CONFIRM]**; the platform's monitoring ran them | Tell someone before users notice |
| The other services | Teammates | Business logic |
| Kafka, Eureka (x2), Config Server, Gateway runtime | Platform team | Run and secure the shared parts |
| Overall design and topics | Senior engineer | Service split and event flow |

### Decisions and trade-offs

| Decision | Options | Chosen | Why | Cost |
|---|---|---|---|---|
| How to publish | Dual write; `@TransactionalEventListener`; Kafka transactions; XA/2PC; listen to yourself; outbox | Transactional outbox | Only option that makes the change and the event atomic with what we had | Extra table, relay, ~1 s delay |
| Relay type | Polling; CDC (Debezium Outbox Event Router) | Polling | No Kafka Connect or DB log access needed; simple to run | Polling queries; ~1.2 s p95 instead of sub-second |
| Poll interval | 100 ms; 500 ms; 5 s | 500 ms | Good balance of delay and DB load | Average 250 ms wait |
| Relay count | One per instance; one active per service | One active per service (ShedLock) | Keeps per-key order; simple | Throughput limit (~300/s in drill) |
| Overlap guard | `FOR UPDATE SKIP LOCKED`; Postgres session advisory lock; ShedLock + fencing | ShedLock lock row (`lockAtMostFor` 5 min > ~2 min worst batch); mark SENT only `WHERE status = 'PENDING'` | SKIP LOCKED sends the next rows and breaks order; a session advisory lock leaks on a pooled connection | If a run ever outlived the lock, a batch is sent twice (consumers skip it) |
| Failure inside a batch | Skip and continue; per-row retry time; pause the whole relay | Stop at first failure, pause the whole relay, restart from the oldest row | Newer rows can't overtake older ones for the same key | One bad row blocks all; alert and PARKED status cover it |
| Transaction scope | One transaction around the send; read, send, mark | Short read, send with no transaction, short update | No connection or vacuum held while Kafka is slow | A crash after send means a resend (safe) |
| Relay producer timeouts | Defaults (60 s block, 2 min delivery); short | Relay-only producer: `max.block.ms` 5 s, `request.timeout.ms` 30 s (default), `delivery.timeout.ms` 60 s, probe first record | Worst batch about 2 minutes, under the 5-minute lock; other templates keep Boot's defaults | Gives up sooner in a blip; next run retries |
| Mark sent | Before send; after ack | After ack | Duplicate is safe; loss is not | Duplicates after a relay crash |
| Kafka key | Event ID; tenant ID; aggregate ID | Aggregate (shift change) ID | Order per change; spreads load | No order across changes (not needed) |
| Producer | Defaults; explicit | Explicit `acks=all`, idempotence, in-flight ≤ 5 | Safe on any client version | Slightly lower throughput than `acks=1` |
| Delivery promise | At-most-once; at-least-once; exactly-once | At-least-once + idempotent consumers | Exactly-once can't span Postgres and Kafka | Every consumer needs the helper |
| Duplicate check | Kafka offsets only; `processed_event` table; Redis cache | `processed_event` in the same DB transaction | Atomic with the change; no new system | Table to clean up |
| Out-of-order guard | None; version check everywhere; per consumer | Per consumer: state consumers keep the latest; event consumers record every event | Dropping an old event would lose a consent record | More rules to explain |
| Consumer errors | Retry forever; drop; retry then DLT | `DefaultErrorHandler`, 6 retries with backoff (7 attempts), then DLT; bad data straight to the DLT | Short glitches heal; poison messages don't block | Manual replay from DLT |
| Dependency outage | Send to DLT and replay; retry in place; pause the container | Classify: "core is down" (timeouts, 5xx, breaker open) retries in place every 30 s via `setBackOffFunction`; 4xx, failed conditional update, bugs take the default 6 retries, then the DLT, with an alert | Keeps order; the DLT stays for messages we can't process | That consumer's partitions wait; with the core down they'd all fail anyway |
| Push on provider timeout | Retry; send to the DLT; record UNKNOWN | Handled in the listener: record UNKNOWN, save the event ID, ack; listed in a report | A lost push is cheaper than several; no DLT replay can push again | Rarely, a push is missed (the change still shows in the app) |
| Event format | Avro + Schema Registry; JSON | JSON envelope, additive changes only | Easy to read and debug; no registry to run | No enforced schema |
| Config start | `optional:`; fail-fast + retry | Fail-fast + retry | Wrong settings are worse than not starting | Startup depends on Config Server |
| Gateway retry | All methods; GET only | GET only | POST retries could double-approve | Clients retry POST with idempotency key |
| Outbox retention | Delete on send; keep 7 days | Keep 7 days | Support questions and replay | Table size; chunked deletes |
| Testing outages | Unit tests only; staged drills | Drills A, B, C with counts | Proves behavior under real failure | Staging time and setup |

### Known gaps (good "what would you improve" answers)

1. One active relay per service limits throughput.
2. Polling adds load and about a second of delay. CDC would fix both.
3. No schema registry. Contracts were a JSON Schema in a repo, by convention.
4. External calls without an idempotency key (push) trade a repeat for a possible miss: a timeout or a crash mid-call is recorded as UNKNOWN and not sent again. The window is the length of a call timeout, not milliseconds.
5. A row that can never be sent blocks later rows until someone parks it.
6. No end-to-end delay metric per event.
7. No UI for the DLT; replay is a runbook step.
8. Nothing forces a developer to call the outbox. Review and tests catch it.
9. The relay pause is per instance, and ScheduleSyncFailed flags only the head event of a stuck partition.

---

## 6. Metrics with justification

All numbers come from the overview's numbers model (N1–N9). **[CONFIRM each]** Say only the overview 0.3 numbers in SAFE MODE.

| # | Metric | Value | How it was measured | How to say it | Confidence |
|---|---|---|---|---|---|
| N1 | Services on the event flow | 5; 3 publish, 4 consume | Design doc | "five services, three publish" | Model (Strong) |
| N2 | Event types | 8 | Event schema list | "eight event types" (only if asked) | Model |
| N3 | Expected peak | ~10 events/s | Pilot estimate (weekly schedule-posting day) | background only | Model |
| N4 | Drill load | ~50 billboard events/s (5× N3); downstream events counted separately | Load script | "five times our expected peak" | Model |
| N5 | Drill A, Kafka down 15 min | Dual write: ~39K of ~45K lost (~87%). Outbox: 0 of ~45K lost; drained ~3 min after; API kept working | Outbox rows by type vs. each consumer's `processed_event`, filtered to the types it reads (notification reads all, so ~45K); payroll sync on PremiumPayFlagged; DLT counts | "zero of about 45,000 in a 15-minute drill" | Model (Strong) |
| N6 | Drill B, notification down 60 min | ~180K waited; caught up in ~8 min; 0 lost; push provider was a stub **[CONFIRM]** | Consumer lag and row counts | background only | Model |
| N7 | Drill C, relay killed + DB failover | ~300 sent twice; all skipped; the stub recorded no duplicate pushes; no duplicate PremiumPayFlagged rows | Duplicate-skip counter | background only | Model |
| N8 | Save → Kafka, p95 | ~50 ms direct (unsafe) → ~1.2 s outbox | Relay metrics | "about a second" | Model |
| N9 | Outbox cleanup | SENT rows deleted after 7 days | Cleanup job config | "kept a week" | Model |

### Arithmetic checks

- N4: 10 events/s × 5 = 50 events/s. ✔
- N5 total: 50 × 15 × 60 = 45,000. ✔
- N5 dual-write loss: sends in minutes 0–13 expire 2 minutes later, before Kafka returns at minute 15. 13 × 60 × 50 = 39,000. 39,000 / 45,000 = 86.7%, so "about 87%". The last 2 minutes (6,000) were still buffered and went through. ✔
- N5 buffer check: ~6,000 records × ~1 KB ≈ 6 MB, under the 32 MB default `buffer.memory`. So the buffer didn't overflow first. ✔
- N5 drain (derived): backlog 45,000 + new arrivals 3 × 60 × 50 = 9,000, in 180 s → (45,000 + 9,000) / 180 = **~300 events/s** through one relay. `fixedDelay` waits 500 ms after each run ends, so throughput = 300 / (0.5 s + batch time). 300/s means a batch took ~0.5 s. The 600/s ceiling holds only at zero send time. If a relay pause ate up to 30 s right after Kafka returned, the drain ran in ~150 s: 54,000 / 150 ≈ **~360/s**, so ~0.83 s per cycle and ~0.33 s per batch. Say "about 300 a second, a bit more if the pause ate the first seconds". ✔
- N6: 50 × 60 × 60 = 180,000. ✔ Catch-up (derived): (180,000 + 8 × 60 × 50 = 24,000) / 480 s = **~425 events/s** consumed. Plausible only because the push provider was a stub in staging. **[CONFIRM]**
- N7: ~300 = one relay batch (batch size 300). ✔
- N8: 500 ms poll → average wait 250 ms, worst 500 ms; plus the batch send and commit. A p95 of ~1.2 s fits when a backlog adds a batch or two. ✔

New background numbers (derived, not in 0.3; don't say them in SAFE MODE):
- Relay worst batch with the relay producer: 60 s probe (`delivery.timeout.ms`) + 60 s flush ≈ **~120 s (2 min)**, under `lockAtMostFor` 5 min. With the defaults it could be 300 × 60 s (`max.block.ms`) = 18,000 s = **5 hours**.
- `delivery.timeout.ms` 60,000 ≥ `linger.ms` (0) + `request.timeout.ms` (30,000). ✔ `request.timeout.ms` 30,000 is not below the broker's `replica.lag.time.max.ms` (30,000). ✔
- Probe rate in Drill A, with metadata cached: up to 60 s for the probe to fail + up to 30 s pause ≈ **one probe every ~90 s** per instance. A second instance with no pause can probe sooner (per-instance pause).
- Schedule sync poll budget: default 500 records × 5 s = **2,500 s** > 300 s `max.poll.interval.ms` (rebalance loop). Model: 50 × 2 s + 30 s back-off = **130 s** < 300 s. **[CONFIRM]**
- Relay backoff: 1, 2, 4, 8, 16, then 30 s cap.
- Consumer retries: 1 + 2 + 4 + 8 + 16 + 32 = **63 s** over 6 retries (7 attempts). Push without a key on timeouts: up to **7** sends.
- Config client retry: waits 1 + 1.5 + 7 × 2 = **16.5 s** over 10 attempts.
- Eureka stale entry: normal lease expiry 90 + 60 eviction + 30 server cache + 30 client fetch + 35 LoadBalancer cache = **245 s (about 4 min)**. If expiry takes twice the lease: 180 + 60 + 30 + 30 + 35 = **335 s (about 5.6 min)**. Say "a few minutes, up to about 5–6" (2× detail from memory).
- `processed_event` retention: Kafka 7 days + outbox 7 days = **14 days** minimum. **[CONFIRM retention]**

### Do not claim

- "Guaranteed delivery" or "exactly-once". Say "at-least-once, with duplicate-safe consumers; zero lost in the drill".
- "Zero lost in production." The zero is a staging drill result.
- That it covers a database outage. A DB outage fails the write; it doesn't lose events.
- "I architected the microservices." Say "a senior engineer led the design; I owned the outbox and the drills".
- That you built Eureka, the Config Server or the Gateway.
- The ~39K / 87% first-drill loss in SAFE MODE. Give the design reason instead.
- A production incident that lost events, unless you remember one.
- Daily or monthly event volumes. You have only the drill load.
- "Real-time." It is about a second.
- "Five services" as five outboxes. Only three publish.
- "No one got two notifications." In staging the provider was a stub. Say "the stub recorded no duplicate sends".
- That the version check protects every consumer. It is right only where the latest state is enough.
- That the dead-letter topic held events during the core API outage, or push timeouts. It is for messages we can't process: bad data, and permanent errors after 6 retries.
- That the relay used a Postgres advisory lock. Say ShedLock, with the fenced SENT update.
- Kafka cluster size, partition counts or retention unless confirmed.

---

## 7. Review log

| Round | Critic | Found | Fixed |
|---|---|---|---|
| 1 | Bar raiser + fact-checker | Per-row backoff let newer rows overtake older ones; SKIP LOCKED breaks order on overlap; `max.block.ms` could stall a batch for hours with a DB transaction open; version check dropped events notifications and consent need; DLT used as a parking lot in a core API outage; Debezium "view" claim; Testcontainers stop/start changes the port; "milliseconds" duplicate window; Kafka 3.0.0/3.1.0 idempotence bug and ACL note; "same shift" wording; 15 minor items; 24 new questions | Relay-wide pause from the oldest row; advisory lock instead of SKIP LOCKED; relay producer with short timeouts, a probe and no open transaction; per-consumer late-event rules; retry in place for dependency outages, DLT for bad data; Debezium config mapping; pause/unpause or Toxiproxy; honest window plus no retry on push timeouts; C2 and 3.15 notes; "same shift change"; minors applied; group Q |
| 1 | Cross-file auditor | "Two services" still in 7 places; "each consumer recorded ~45K" did not fit subscriptions; payroll-sync had no endpoint behind it; long SAFE lines and unexplained jargon; "6 tries"; idempotency-key claim vs staging stub | Billboard and notification services everywhere; count check per consumer by subscribed types; payroll-sync writes a timecard line via an internal WFM API, carried by the bullet 3 export; plain-English rewrites and one-line term explanations; "6 retries (7 attempts)"; "the design used" wording; new 0.2 bullet |
| 2 | Fresh interviewer + verifier | Session advisory lock leaks on a pooled connection; unlimited retry for every schedule-sync exception; push timeout as not-retryable sent it to the DLT and a replay re-pushed; Eureka 335 s called 3–4 min; per-instance pause; YAML not relay-only; `request.timeout.ms` below `replica.lag.time.max.ms`; C1 vs config; "other partitions go on"; slow-core poll budget; head-only ScheduleSyncFailed; shared DLT; ignored events skipped the count; notifications state; premium-pay mapping; drain vs pause; code nits; SAFE DLT wording; 12 new questions | ShedLock alone + fenced SENT update; `setBackOffFunction` classification with `resetStateOnExceptionChange`; push timeout handled in the listener as UNKNOWN, no DLT; 245–335 s, "up to about 5–6 min"; relay producer built from `outbox.relay.producer.*`, 30 s / 60 s timeouts; all minors applied; group R (16); cut 28 questions that repeated other answers or the deep dive, and renumbered |
| 2 | Cross-file auditor | SAFE "We didn't run Kafka Connect then", "No system is guaranteed", "nothing was saved"; five hard sentences (#1, #7, #8, #10, #11); cross-bullet questions 1, 2, 3, 8 | Overview 0.4 CDC wording; "I can't promise that for any system"; "there is nothing to lose, because the save failed" (also G1); sentences rewritten; R13–R16 |
| 3 | Final verifier | All round-2 SERIOUS fixed; "guaranteeing" left in a SAFE question heading; §2 said bad data reaches the DLT "after a few tries"; FAILED push rows not set back to PENDING on retry; component row claimed push idempotency keys; known-gaps item 9 out of order | Heading reworded; "bad data goes straight to the DLT"; `claim` comment fixed; component row aligned with 3.8; gap list reordered; `isDependencyDown` comment matched to the 2.8 source |

---

## 8. Things only you can answer [CONFIRM]

1. Did your team really use Eureka, Spring Cloud Config, Spring Cloud Gateway and Kafka? If it was Consul, RabbitMQ or another gateway, swap the words. The design answers stay the same.
2. Versions: Spring Boot 2.5 or 2.6, Spring Cloud 2020.0 or 2021.0, Spring Kafka 2.7 or 2.8 (`SeekToCurrentErrorHandler` vs `DefaultErrorHandler`), Kafka broker and client version (the 3.0.0/3.1.0 idempotence bug, and `IDEMPOTENT_WRITE` on brokers before 2.8).
3. Database: PostgreSQL, or something else (for example SQL Server or Oracle)? `ON CONFLICT` and partial indexes differ.
4. Relay lock: ShedLock with a JDBC lock table? Was the SENT update fenced (`AND status = 'PENDING'`)? Did the relay have its own producer with short timeouts, separate from Boot's default one? If you really used a Postgres advisory lock, how was it tied to one connection?
5. Kafka setup: brokers, replication factor, `min.insync.replicas`, partitions per topic, retention, TLS/SASL and ACLs.
6. Where the services ran (Docker on EC2? ECS? Kubernetes?) and why Eureka was used.
7. Secret store, and whether you used Spring Cloud Bus for refresh.
8. Was the API exposed through Spring Cloud Gateway alone, or behind the company's API gateway (for example ION API Gateway)?
9. Did the first version (send after save) exist, and was its loss found in a drill? If not, drop the 39K story and keep the design reason.
10. How the drills were run: network block or stopped brokers; push provider a stub; Testcontainers pause or Toxiproxy.
11. Real drill numbers (N4–N8), peak estimate and pilot size (N3), and the event size.
12. How the WFM core API outage was handled in schedule sync (retry in place, or pausing the container).
13. Which external systems took an idempotency key, and whether push timeouts were not retried.
14. Contract tests: added in v1 or later?
15. Pilot date, and whether it reached production after you left.
16. Whether the "two relays out of order" lesson (section 4, question N5) really happened.
17. Alert thresholds (oldest pending, lag, DLT), and whether you proposed the backlog-age and DLT alerts.
18. DB replication: sync or async replicas (Drill C failover).
19. Kafka retention, so `processed_event` is kept long enough (model: 14 days).
20. How long the starter took, and who reviewed it.
21. Whether the core API call from schedule sync was a conditional update on a version.
22. Whether Kafka Connect existed at all at the time (SAFE says only "we didn't have it set up for this").
23. How schedule sync classified errors (only "core is down" retried in place?), and its `max.poll.records` and HTTP timeout.
24. How a push timeout was recorded (UNKNOWN status, a report), and whether FCM/APNs or another push provider was used.
25. How a late premium-pay line reached payroll after the period was exported, and whether a cancel after a flag reversed it.

---

## 9. Sources

- Transactional outbox pattern (dual-write problem, polling publisher vs. log tailing, relay may publish twice, idempotent consumers): [microservices.io](https://microservices.io/patterns/data/transactional-outbox.html)
- Debezium Outbox Event Router (expected columns `id`, `aggregatetype`, `aggregateid`, `type`, `payload`; `aggregateid` as the message key for partition order; `route.by.field` and topic routing): [debezium.io](https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html)
- Kafka 3.0 producer configs (`acks` default `all`, `enable.idempotence` default `true` and its needs, `max.in.flight.requests.per.connection` ≤ 5, `delivery.timeout.ms` 120000, `max.block.ms` 60000, `buffer.memory` 32 MB, `retries`): [kafka.apache.org](https://kafka.apache.org/30/configuration/producer-configs/)
- Kafka 3.0 upgrade notes (new producer defaults; the 3.0.0/3.1.0 idempotence default bug; `IDEMPOTENT_WRITE` before broker 2.8): [kafka.apache.org](https://kafka.apache.org/30/getting-started/upgrade/)
- Older Kafka producer configs (`acks=1` default before 3.0, meaning of `acks` values): [kafka.apache.org 2.1](https://kafka.apache.org/21/configuration/producer-configs/)
- Spring for Apache Kafka 2.8 reference (`DefaultErrorHandler` replacing `SeekToCurrentErrorHandler`, `BackOff`, not-retryable exceptions, `DeadLetterPublishingRecoverer`, manual ack modes, duplicates on rebalance and the idempotent receiver note): [docs.spring.io](https://docs.spring.io/spring-kafka/docs/2.8.0/reference/html/)
- Spring Cloud 2020.0 (Ilford) release (bootstrap disabled by default, `spring.config.import`, Netflix modules removed, Spring Cloud LoadBalancer): [spring.io blog](https://spring.io/blog/2020/12/22/spring-cloud-2020-0-0-aka-ilford-is-available)
- Spring Cloud Config client (`spring.config.import=configserver:`, `optional:` prefix, fail-fast, retry with spring-retry, Spring Cloud Bus and `/monitor`): [docs.spring.io](https://docs.spring.io/spring-cloud-config/docs/current/reference/html/)
- Spring Cloud Netflix Eureka (30-second heartbeat, up to 3 heartbeats to be visible, keep defaults in production, use with Spring Cloud LoadBalancer): [docs.spring.io](https://docs.spring.io/spring-cloud-netflix/docs/3.1.x/reference/html/)
- Spring Cloud Gateway 3.1 (Retry filter defaults: 3 retries, GET only, 5xx series; body caching for retried POSTs; StripPrefix): [docs.spring.io](https://docs.spring.io/spring-cloud-gateway/docs/3.1.x/reference/html/)
- Chicago Fair Workweek FAQ (predictability pay, right to rest under 10 hours at 1.25×), as listed in the overview: [chicago.gov PDF](https://www.chicago.gov/content/dam/city/depts/bacp/OSL/faqfairworkweekv2final.pdf)
- Infor WFM healthcare brief (shift billboard, shift swapping), as listed in the overview: [dam.infor.com PDF](https://dam.infor.com/api/public/content/500170ba7a2947ee8d512412e77e59cb?v=11503bbd)

Not fetched directly, from general knowledge (verify if asked): Testcontainers' new port after stop/start and its pause/Toxiproxy options; Spring Kafka's container commit since 2.3; Postgres HOT updates and `ON CONFLICT`; Eureka's 2× lease expiry note, 90-second lease expiration, 30-second registry fetch and 85% self-preservation threshold; Spring Cloud LoadBalancer's 35-second cache; Kafka's 7-day default log retention; Postgres advisory locks being per session (or per transaction for the `xact` form); the 30 s broker default of `replica.lag.time.max.ms` since 2.5; FCM and APNs having no "was it delivered?" lookup; ShedLock 4.x's JDBC lock table, `JdbcTemplateLockProvider` and `usingDbTime()`.

Checked in the Spring Kafka 2.8 reference this round: `setBackOffFunction` (null means the default back-off), `setResetStateOnExceptionChange`, not-retryable exceptions, and the `DLT_ORIGINAL_CONSUMER_GROUP` header (since 2.8).

Content from these sources was rephrased for compliance with licensing restrictions.
