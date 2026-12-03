# Onboarding Microservice: Event-Driven Credit Checks with SNS and SQS

Company: Mewt (now SuperPe). Working dates: July to August 2022.

## 1. Summary

Merchant onboarding at Mewt used to fetch credit details from an external service inside the registration API call. A slow response raised API time, and a vendor timeout returned an error, so users often restarted the form. The team moved the credit check out of the request. The API now saves the merchant with a pending credit status, publishes a credit-check-requested event to an Amazon SNS topic, and returns HTTP 202. SNS fans the event out to an SQS queue read by a Python Lambda worker, which calls the external service, retries failures, and updates the merchant's status. Duplicate protection uses an event ID and a DynamoDB conditional write. Failed messages go to a dead-letter queue after five attempts. Average API time fell from 200 ms to 100 ms, p99 from 900 ms to 450 ms, and, with the wider team's shorter mobile flow, full onboarding fell from 10 to 6 minutes. The wider team also reported install-to-activation rising from 8% to 12% and customer acquisition cost (CAC) falling from about 375 to 250 rupees; these are team results, not proven to be caused by the backend change.

## 2. Context and problem

Company context: Mewt was a Bengaluru fintech helping Indian small businesses use several bank accounts through one app. A new merchant registers, adds business details and finishes account checks before every feature is available. Mewt raised a 4.6 million US dollar seed round (Quona Capital led) in June 2022 and claimed more than 200,000 businesses in more than 600 cities. The tech team had about 15 people, including interns. The onboarding project involved two backend engineers, one mobile engineer, a senior engineer, a product manager and a growth owner.

Before: one registration step fetched credit details from an external service and waited for the answer. The credit call used about 100 ms of a 200 ms average request. At p95 the API took about 480 ms and at p99 about 900 ms. When the vendor timed out, registration returned an error and the merchant often repeated the form. Those restarts, not the normal 100 ms call, cost users minutes.

After: basic registration finishes first. The credit check runs asynchronously and credit-based features stay locked until it completes. A backend teammate had argued for keeping the call synchronous because it was simpler to build and debug; the design answered that concern with correlation IDs, alarms and a pending state, backed by proof-of-concept data.

## 3. Goals, requirements and constraints

| Kind | Item |
|---|---|
| Functional | Accept registration, store onboarding state, run the credit check, update status, notify the merchant. |
| Non-functional | Cut response time; protect registration from vendor failures; keep credit-dependent actions safe; make duplicate delivery harmless. |
| Synchronous group | Authentication, request validation, consent, saving the merchant profile. |
| Asynchronous group | Fetching credit details, sending status notifications, writing non-blocking analytics. |
| In scope | Backend event flow, worker, tests, monitoring, staged rollout. |
| Out of scope | Mobile screens, product steps, copy, acquisition channels (outside this project). A full transactional outbox was not built in this project. |
| Constraint | Events carry only opaque IDs, not personal or credit data. |

## 4. Users and use cases

| User | Use case |
|---|---|
| New merchant | Registers, sees a pending credit status, gets a notification when the status changes. |
| Mobile app | Shows the pending state and allows non-credit onboarding steps. |
| Backend and on-call engineers | Trace one request across API, event, worker and vendor call using one correlation ID; redrive failed messages. |
| Product and growth | Track activation and acquisition cost. |

## 5. Architecture

| Component | Role | Technology |
|---|---|---|
| Onboarding service | Accepts registration, stores state, publishes the event | Python 3.9 on AWS Lambda behind API Gateway |
| Merchant profile store | Holds onboarding state and credit status | DynamoDB |
| Onboarding events topic | Fans out events | Amazon SNS |
| Credit-check queue | Durable queue for credit work | Amazon SQS standard queue |
| Analytics queue | Second subscriber queue of the same topic | Amazon SQS |
| Analytics consumer | Reads the analytics queue and records funnel events from the same credit-check-requested event; receives no raw credit result | Service |
| Credit-check worker | Calls the external credit service and updates status | Python 3.9 Lambda, batch size one |
| Dead-letter queue | Holds messages that failed five times | Amazon SQS |
| Notification service | Sends the merchant a status update when the worker has written the final status; the send uses the event ID as a stable key and carries the new status | Service |
| Idempotency record | Claim record for an event ID, written with a conditional write (states in section 6) | DynamoDB |
| Repair job | Scheduled check that republishes events whose publish was not confirmed | Scheduled job |

Before:

```text
App -> Onboarding API -> save profile
                     \-> credit service (wait) -> finish request
                              '-> vendor failure -> registration fails
```

After:

```text
App -> Onboarding API -> merchant profile (pending)
                     |-> SNS topic -> credit queue -> worker -> credit service
                     |                    |             |-> status update, notification
                     |                    '-> dead-letter queue (after 5 tries)
                     |            '-> analytics queue
                     '-> HTTP 202 to app
```

User state:

```text
registered -> credit check pending -> active
                                   '-> credit check failed
```

Basic registration finishes before the credit check. Credit-based features require the active state.

State transitions:

| Event | From | To |
|---|---|---|
| API saves the profile (step 2 of flow 9.1) | none | registered, then credit check pending once the request is accepted |
| Credit service returns an acceptable result | credit check pending | active |
| Credit service returns a negative result (a decline or an incomplete-data answer: a valid business answer, not a technical failure) | credit check pending | credit check failed |
| Vendor down, timeout or any technical failure | credit check pending | stays credit check pending (retried) |
| Message dead-lettered after five receives | credit check pending | stays credit check pending; the merchant still sees the pending screen |

After a dead-letter message, engineers fix the cause and redrive; the redriven worker run writes the final status and moves the record on. Technical failures never set credit check failed.

What the merchant sees when the state is credit check failed: the app shows that credit-based features are not available, and non-credit features stay open. The result is final for that application. The merchant may submit a new credit application, which creates a new application ID and a new event ID and starts the flow again. Credit-based features stay locked until a state of active.

Environments: releases moved new registrations to the new path in stages (see section 14).

## 6. Data model

| Entity | Fields and notes | Retention |
|---|---|---|
| Merchant onboarding record | Application ID, merchant reference, onboarding state (registered, credit check pending, active, credit check failed), record version, credit status, consent flag stored before the credit request, a published-at time set only after SNS confirms, and a publish-pending flag removed after SNS confirms | Kept for the life of the merchant account |
| Publish-pending index | A sparse index on the publish-pending flag; it holds only unpublished records, so the repair job avoids a table scan | Records leave the index once published |
| Idempotency record | Event ID, claim state, claim expiry time. A conditional write creates it as in progress with an expiry 15 seconds after the claim, which is the worker timeout: a claim older than 15 seconds belongs to a worker that is gone. It becomes done only when the final status write succeeds. See the state table below. | Removed by a DynamoDB TTL 15 days after creation. A record is created at the first receive, at most 4 days after enqueue, and a dead-lettered message is at most 14 days old, so the record must live at least 14 days; the extra day is a margin chosen in the design, so a redriven message always finds its record |
| Event | See section 7 | Queue keeps messages 4 days; dead-letter queue keeps them 14 days |

Claim record states:

| State | Set by | Next state | Rule |
|---|---|---|---|
| none | | in progress | A worker creates the claim with a conditional write that succeeds only if no record exists, or the record is in progress and its expiry has passed |
| in progress, claim live (under 15 seconds old) | A worker that received the message | done, or in progress again | A second copy of the same message (standard queues can deliver twice) fails the claim. That worker returns an error, so the message is not deleted. It becomes visible again after 90 seconds, when the first worker has finished or died. The receive count belongs to the message and is shared by its copies, so a duplicate with a live claim adds one receive: a healthy message with one duplicate has used 2 of the 5 receives and needs three more failures to be dead-lettered; a copy that finds a done claim deletes the message at once |
| in progress, claim expired | | in progress (new worker) | The next worker's conditional write succeeds and it takes over the work |
| done | The worker, after the final status write | | Any later delivery of the same event ID fails the claim. The worker sees done, skips the vendor call and returns success, so SQS deletes the message |

Timing of the crash case (times count from the first receive of the message):

| Time | What happens |
|---|---|
| 0 s | A worker receives the message and claims the event ID; the claim expires at 15 s |
| up to 15 s | The worker finishes, or Lambda stops it at its 15-second timeout |
| 15 s | An unfinished claim is now expired |
| 90 s | SQS makes the message visible again; the claim has been expired for 75 s, so the next worker reclaims it, calls the credit service again and writes the status |

The repeated vendor call is safe because the status write is conditional on the record version (below), so only one result is applied. If the first worker only slowed down and finishes after the second one, its status write finds a changed version or a done claim and is dropped.

Record version: the version number moves only when the business state changes (registered, credit check pending, active, credit check failed). The publish bookkeeping writes (the published-at time and clearing the publish-pending flag) touch only those two attributes and leave the version alone, so a fast worker never loses a result because of them. The worker reads the version when it starts and its status write succeeds only if the version is unchanged. A stale result (the version has moved on) is dropped and logged; no alarm is raised for it.

Example event (fields, in order): event version 1; event type credit-check-requested; event ID (a UUID); occurrence time 2022-07-20 10:15 UTC; application ID (an opaque application reference); merchant reference (an opaque merchant reference); correlation ID (an opaque request reference).

## 7. Interfaces

| Interface | Detail |
|---|---|
| Registration API | Accepts registration, saves the profile with credit status pending, publishes the event, returns HTTP 202 Accepted because the request is saved but credit processing continues. |
| Event fields | Event version (supports later schema change, additive fields only); event ID (duplicate protection); event type; occurrence time; application ID (points to onboarding state); merchant reference (avoids full personal data); correlation ID (joins logs across services). Message size is under one kilobyte. |
| SNS to SQS | Raw message delivery is enabled, so the Python worker parses the event directly without an SNS wrapper. |
| Worker to vendor | Call to the external credit service; vendor credentials come from a managed secret store. |
| Notifications | A notification is sent when status changes; the send uses the event ID as a stable key so it is not repeated. |
| Auth | Callers authenticate to the API as described in the backend monorepo file, section 7 (signed requests with short-lived credentials; business membership is read from the merchant profile). Only the onboarding service may publish to the topic; only that topic may send to the queue; only the worker may receive. |
| State to the app | The app reads the merchant's profile state when the pending screen opens and again when a push notification arrives; it does not poll on a timer. While pending, the steps in the synchronous group (authentication, validation, consent, profile saving) and other non-credit onboarding steps are allowed. Features that need the active state, the credit-based features, stay locked until active. |

## 8. Configuration, flags and environments

| Setting | Value |
|---|---|
| Queue type | Standard (high throughput, at-least-once delivery, loose ordering) |
| Batch size | 1 message, so vendor calls and failures stay isolated |
| Worker timeout | 15 seconds |
| Visibility timeout | 90 seconds (six times the worker timeout) |
| Max receives before dead-letter | 5 attempts; retry about every 90 seconds |
| Queue retention | 4 days; dead-letter queue 14 days |
| Repair delay | 2 minutes before a record is republished |
| Alarms | Oldest queue message older than 5 minutes; any message in the dead-letter queue |
| Rollout | 10% of new registrations, then 50%, then all |
| Rollout switch | A configuration value holds the stage; the API reads it for each registration and hashes the application to decide between the new asynchronous path and the old synchronous path |
| Claim expiry | 15 seconds after the claim (the worker timeout) |
| Idempotency record TTL | 15 days |
| Repair job schedule | Every 1 minute; one page of results per run |
| Encryption | Server-side encryption on topic and queues |


## 9. End-to-end flows

### 9.1 Registration with an asynchronous credit check

Trigger: a merchant submits registration.

1. Onboarding API: input is the signed request from the app. It authenticates the caller (a new merchant uses the sign-up identity described in the backend monorepo file, section 7), validates the request and stores consent. Rule: consent is saved before the credit request. Output: a validated request.
2. Onboarding API: writes the merchant profile with credit status pending, the publish-pending flag set, a record version, and a new event ID. Output: saved record.
3. Onboarding API: publishes the credit-check-requested event (IDs only) to the SNS topic. On success it sets the published-at time and clears the publish-pending flag; these two writes leave the record version alone.
4. Onboarding API: returns HTTP 202 to the app. This step decides that registration is accepted without waiting for credit.
5. SNS: delivers the event to the credit-check queue (and the analytics queue). Output: one message in each queue.
6. Credit-check worker: input is one message. It reads the record version and claims the event ID with a DynamoDB conditional write (expiry 15 seconds). Rule: if the claim fails because the state is done, skip and return success so the message is deleted; if it fails because another claim is live, return an error so the message stays and returns after 90 seconds.
7. Worker: fetches needed data through its own limited role and calls the external credit service. Input: IDs. Output: the vendor result.
8. Worker: input is the vendor result. It writes the final status (active, or credit check failed on a negative result) with the version check, marks the claim done, and triggers the notification service with the event ID and the new status. Output: updated record and a merchant notification.
9. Mobile app: shows a pending screen until the profile state changes (it re-reads the profile when the notification arrives or the app opens), and credit-based actions stay locked until active.

Failure paths: vendor failure keeps the record retryable and SQS retries; after five failed receives the message goes to the dead-letter queue and an alarm fires; if the API saved the record but SNS publish failed, the repair job handles it (9.2); a late older result is dropped by the version check; a crash after the vendor call is recovered by the expired claim (section 6).

```text
App     API      DynamoDB    SNS     SQS      Worker     Vendor
 |-reg-->|--save(pending)->|    |       |         |          |
 |       |--publish------------>|--msg->|         |          |
 |<-202--|                                |--recv->|--call--->|
 |                                         |        |<-result--|
 |                                         |        |--status->DynamoDB
 |<----------- notification --------------------------------|
```

### 9.2 Repair of unpublished events

1. Scheduled repair job (every minute): input is the clock. It queries one page of the sparse index of records still flagged publish-pending. Output: a list of unpublished records.
2. Repair job: input is that list. Records older than two minutes are republished with their original event ID. The two-minute delay keeps the job from racing the API's own publish, which normally finishes much sooner. Output: a published event; then the published-at time is set and the flag cleared. If the publish fails, the record stays flagged and the next run tries again.
3. Credit-check worker: idempotency absorbs any duplicate, including one caused by a race with a slow API publish.
4. The job checks only missing publish confirmation; it does not republish healthy worker retries or dead-lettered events.

A publish failure stays hidden for at most the two-minute delay plus the run interval, so about three minutes (2 + 1) plus the run time. No separate alarm watches the job. If the job itself stops, the effect shows as records staying flagged and as a missing notification for the affected merchants; this is a known limit (section 19).

```text
Repair job (every minute) -> sparse index: one page of flagged records
Repair job -> (older than 2 min) -> SNS publish with original event ID
Repair job -> record: set published-at, clear flag
```

### 9.3 Dead-letter redrive

1. Engineers fix the cause of the failures. Output: a working worker or vendor path.
2. Engineers test one message: input is one message in the dead-letter queue. It is redriven to the credit-check queue, the worker runs it, and the engineer confirms the record has a final status. Output: one record with a final status.
3. Engineers redrive small batches from the dead-letter queue to the credit-check queue. Input: a batch of dead-lettered messages. Rule: each message is claimed by event ID, so a message already handled finds a done claim and is skipped. Output: records with final statuses and an empty dead-letter queue.

```text
Dead-letter queue -> (fix cause) -> 1 message -> credit queue -> worker -> status
Dead-letter queue -> small batches -> credit queue -> worker -> status
```

### 9.4 Rollback

1. Trigger: a bad reading at a rollout stage (errors, queue age or activation). Input: the stage metrics.
2. Engineers set the rollout configuration value back, so the API reads it on each registration and sends new registrations through the old synchronous path. Output: new registrations call the credit service inside the request again.
3. Events already published and records already saved as pending still complete through the queue and the worker; nothing is deleted.

```text
New registration -> (rollout config value) -> old synchronous credit call -> finish request
Pending records and published events -> queue -> worker -> status (unchanged)
```

## 10. Reliability and error handling

| Risk | Control |
|---|---|
| Database saved, publish failed | Repair job republishes records lacking the published-at time, using the original event ID |
| Message delivered twice (standard queues are at-least-once) | DynamoDB conditional idempotency record keyed by event ID. If the first claim is done the copy is skipped and deleted; if the first claim is live the copy returns an error and comes back after 90 seconds |
| Claim succeeded but vendor failed | Record stays retryable until the final status write |
| Vendor is down | Retry about every 90 seconds, up to five attempts, then dead-letter and redrive after recovery |
| Bad message | Five attempts, then dead-letter queue and alarm |
| Worker is slow | 90-second visibility timeout for a 15-second Lambda |
| Large backlog | Alarm on oldest message age over 5 minutes |
| Worker crashes after the vendor call, before the status write | The claim expires 15 seconds after it was written; the message returns after 90 seconds and the next worker reclaims it |
| Repair job fails | Record stays flagged; the next scheduled run retries |
| Old result arrives late | Record version check |
| User sees no result | Pending screen and final notification |
| Schema changes | Versioned, additive fields |
| Duplicate notification | Event ID used as a stable send key |

Why six times: public SQS guidance for a Lambda consumer is a visibility timeout of at least six times the function timeout, so a message is not handed to a second worker while the first still runs (6 x 15 s = 90 s).

Vendor outage timeline (from the first receive, five receives at 90-second intervals):

| Time | What happens |
|---|---|
| 0 s, 90 s, 180 s, 270 s, 360 s | Receives 1 to 5; each one fails at the vendor call |
| 300 s (5 minutes) | The oldest-message alarm fires first |
| 450 s (5 x 90 s, 7.5 minutes) | The message becomes visible a sixth time and moves to the dead-letter queue; the dead-letter alarm fires about 2.5 minutes after the oldest-message alarm |

Why no full outbox: a transactional outbox is stronger, but needs a table, publisher and more operating work. The repair job met the first release's deadline and scale. A brief lost-event window remains until the repair runs.

## 11. Security and access control

- Events carry opaque IDs, not full credit details, names or phone numbers.
- The topic accepts publishes only from the onboarding service; the queue accepts sends only from that topic.
- The worker reads only the onboarding records it needs, through its own limited role.
- Logs mask mobile numbers and business identifiers; they hold event IDs, status, reason code and safe timing fields.
- Queue and topic data use server-side encryption.
- Dead-letter messages have limited access and retention.
- Vendor credentials come from a managed secret store, outside code and messages.
- Consent is saved before the credit request.
- Analytics receives no raw credit result.

## 12. Performance, scale and cost

- Volume: a few hundred registrations a day, with larger spikes after campaigns.
- The credit call used about 100 ms of the 200 ms average request before the change.
- Lambda gives managed scaling and low idle cost, within runtime and timeout limits; a container worker would give more control at higher operating cost.
- Lambda and SQS cost at a few hundred registrations a day is small; the project made no cost claim.

## 13. Testing and quality

| Test | Method |
|---|---|
| Duplicate delivery | The same event is delivered twice and exactly one result is expected |
| Vendor outage | A stub times out while SQS keeps the work |
| Lost publishing | The publish is failed on purpose and the repair job is checked |
| Proof of concept | Measured the existing path first (about 100 ms of a 200 ms average for the credit call; p95 about 480 ms; p99 about 900 ms), then compared after the change |
| Release comparison | API time, total completion time, worker errors, queue age and activation compared at each stage |

## 14. Build, CI/CD, deployment and rollout

- The backend path launched to 10% of new registrations, then 50%, then everyone.
- Basic registration launched first, then asynchronous credit checks were enabled.
- Approval gates, in order: the proof-of-concept data was reviewed with the team; a senior engineer approved the design and the staged path; the product manager agreed that registration could continue while credit status stayed pending; each stage (10%, 50%, all) was promoted after the stage metrics were read.
- Rollback: send new registrations through the old synchronous path.

## 15. Monitoring, alarms and operations

- Metrics watched: average, p95 and p99 API time, completion time, queue age and failures.
- Alarms: oldest queue message older than 5 minutes; any message in the dead-letter queue (the most important one is the oldest-message alarm). The repair job has no alarm of its own.
- One correlation ID travels through the API, the event, the worker and the vendor call, so logs can be joined across services. This is correlation-ID tracing, not full distributed tracing.
- Dead-letter handling: fix the cause, test one message, redrive small batches.

## 16. Incidents, bugs and fixes

| Date | What broke | Cause | Fix | Result |
|---|---|---|---|---|
| Before July 2022 | Registration failed when the credit vendor timed out; users restarted the form | Credit call inside the request | Move the call to an asynchronous worker with a pending state | Vendor timeouts no longer force restarts |
| July to August 2022 | Risk: database saved but publish failed | No transactional outbox | Publish-pending flag, sparse index, repair job after two minutes | Lost events republished with the original event ID |
| July to August 2022 | Risk: duplicate delivery from a standard queue | At-least-once delivery | Event ID claimed by a conditional write | One result per event |

## 17. Metrics and results

| Number | Meaning | How measured | Period |
|---|---|---|---|
| Registration API average 200 ms to 100 ms (50% lower) | Mean response time of the registration API | `(200 - 100) / 200 = 50%` | Before and after launch |
| p95 480 ms to 240 ms (50%) | 95th percentile response time (the scope is stated for p99 only) | Same | Same |
| p99 900 ms to 450 ms (50%) | 99th percentile response time of successful registrations; vendor timeouts counted separately as failures | `(900 - 450) / 900 = 50%` | Same |
| Full onboarding 10 min to 6 min (40% lower) | Registration start through final onboarding completion | `(10 - 6) / 10 = 40%` | Same |
| Install-to-activated merchant 8% to 12% (50% increase) | Activated merchants divided by completed app installs | `(12 - 8) / 8 = 50%` | Matched four-week periods |
| Cost per install about 30 rupees, unchanged | Acquisition spend per install | Team data | Same |
| CAC 375 to 250 rupees (about 33% lower) | Acquisition spend divided by newly activated merchants; CAC equals cost per install divided by the install-to-activation rate | 30 / 0.08 = 375; 30 / 0.12 = 250; fall `(375 - 250) / 375 = 33.3%` | Same |
| Credit-service failure impact | Failed request became a pending state, flow continued | Observed | Launch |

The p99 shows rare vendor delays that the average and p95 hide. Why a call of about 100 ms explains cuts of 240 ms at p95 and 450 ms at p99: the cuts (480 to 240, 900 to 450) are larger than the normal 100 ms call, so the credit call had a long tail. Slow vendor responses, not the normal call, made up most of the time at the tail, and removing the call from the request removed that tail.

Measurement limit: the team compared matched four-week periods (matched on acquisition channel, platform and spend type), not a random experiment. The full redesign contributed, but the data does not prove the backend change caused the funnel results. Backend speed alone did not save four minutes: asynchronous work removed timeout-driven restarts, and mobile changes and clearer copy removed other steps. Activation and CAC are team results. The backend result is API speed and failure isolation.

## 18. Decisions and trade-offs

| Decision | Options | Chosen | Why | Trade-off |
|---|---|---|---|---|
| Messaging | SNS plus SQS, SQS only, Kafka, Step Functions | SNS plus SQS | SNS fans out, SQS gives each consumer durable retries; analytics used the same event at launch and notifications were next. No need for long replay or partition management (Kafka); first flow had one independent job (Step Functions) | More resources and later consistency |
| SQS only | One worker only | Not chosen | Simpler now | Harder future fan-out |
| Queue type | Standard or FIFO | Standard | Throughput and simple setup; duplicates handled in code | Possible duplicates and loose ordering |
| FIFO | Ordering and short duplicate window | Not chosen | | Lower throughput and grouping rules |
| Credit check | Asynchronous or synchronous | Asynchronous | Fast, failure-isolated registration | Pending state and repair logic |
| Synchronous | Simple request flow | Not chosen | | Vendor latency blocks the merchant |
| Publishing | Repair job or transactional outbox | Repair job | Fast release with small scope | Brief lost-event window |
| Outbox | Strong publishing | Not chosen now | | More code and operations |
| Worker | Lambda or container | Lambda | Managed scaling and low idle cost | Runtime and timeout limits |
| SNS delivery | Wrapped or raw | Raw | Worker parses the event directly | None stated |
| Disagreement | Keep the call inside registration vs asynchronous | Asynchronous after measurement and a proof of concept; correlation IDs, queue alarms and a pending state answered the debugging concern | Shared data settled the question | Gave up a faster release with one blocking call |

## 19. Known limits and future work

- No transactional outbox; replace the repair job with a DynamoDB transaction and a stream publisher.
- The two-minute repair covers only missing publish confirmation, and no alarm watches the repair job itself.
- Funnel results are from matched periods, not an experiment.
- The vendor stays a dependency: if it stays down, registration stays saved and credit features remain pending.

## 20. Timeline

| Date | Milestone |
|---|---|
| Late May to June 2022 | Bank statement defects (earlier project) |
| July 2022 | Onboarding redesign begins; the backend path is designed and measured |
| July to August 2022 | Proof of concept, then staged launch to 10%, 50%, all new registrations |
| Late August 2022 | Penny-drop fix (see the log pipeline file) |
| September 2022 | Next project: logging pipeline |

## 21. Lessons learned

- A fast API does not mean a finished workflow; measure both response time and completion time.
- Asynchronous systems need visible state; pending must not mean lost.
- Duplicate delivery is normal, so workers must be safe to run twice.
- Data and a prototype settle technical disagreements better than argument.

## 22. Where sources give different figures

| Item | Figure used | Other figure |
|---|---|---|
| Conversion and acquisition cost | Activation 8% to 12%; CAC 375 to 250 rupees (matched-period team values) | Other figures given: a 200% conversion rise and an 80% CAC fall |
