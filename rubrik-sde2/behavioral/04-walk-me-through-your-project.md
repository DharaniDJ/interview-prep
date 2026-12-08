# 04. Walk me through your project (the 40-minute deep dive)

Index: [00-index](00-index.md) · Next: [05-most-difficult-task](05-most-difficult-task.md) · Threads: [22-your-multithreading-experience](22-your-multithreading-experience.md)

## 1. The question

- "Walk me through a project you owned, end to end."
- "Pick your most systems-heavy project. We will go deep."
- The pack says the hiring manager often spends 40+ minutes on one project. A shallow answer is a reported reason for rejection, even after good technical rounds.
- The Rubrik doc says: if you claim multithreading or distributed systems, expect deep questions on each project.

## 2. What the interviewer listens for

- Architecture you can draw from memory.
- Trade-offs: what you chose, what you rejected, and why.
- Failure thinking: what breaks, how you know, how you recover.
- Real numbers with a method. "How did you measure it?"
- Honesty about your part versus the team's part.
- What you would change.

## 3. The project I pick, and why

**Pick: the Kafka transactional outbox at Infor (Feb to May 2022).**

Prep doc (read it the night before): `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/01-spring-cloud-kafka-outbox.md`
Clean project facts: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/project-metadata/infor/01-spring-cloud-kafka-outbox-part-1.md` and `...-part-2.md`

| Why it fits a 40-minute cross-examination | Detail |
|---|---|
| It is a real distributed-systems problem | Two writes (database and Kafka) that can disagree. Duplicates. Ordering. Outages. |
| Every claim has a test | Three outage drills, with a row count. "0 of about 45,000 events lost in a 15-minute Kafka outage." |
| It has a clean ownership line | A senior engineer led the design. I owned the outbox library, the relay, the consumer helper, the notification consumer and the drills. |
| It touches concurrency | Ordering by key, a relay that pauses and restarts from the oldest row, and consumers that skip repeats with a processed-ID table. [CONFIRM: one active relay with a scheduler lock is in the prep doc's model design, not in its safe layer.] See file 22. |
| It matches Rubrik's theme | Data must not be lost. The failure case is the product. |
| It has honest limits | At-least-once, not exactly-once. A database outage is out of scope. Rollout was a pilot, and the wider rollout was after I left. |

Projects I looked at and did not pick:

| Project | Why not the lead |
|---|---|
| Rheem Jenkins-to-Jama sync service | Fully mine and strong, but the design details beyond the safe section are a model. Use it as the backup deep dive: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/01-jenkins-jama-sync-service.md`. |
| SuperPe log pipeline | Good scale story (about 600 GB per month), but the numbers are practice values and less distributed-systems depth. |
| Amazon quality gate | Strong and evidence-based, but it is an ML evaluation path, not a systems core. Use it for "difficult task" (file 05). |

## 4. STAR-style answer (about 2 minutes)

**Situation.** "At Infor, I worked on Workforce Management. It builds staff schedules for retailers. In early 2022, we built new cloud services for a shift billboard. Employees pick up or swap shifts, and a manager approves. One approved change must reach the schedule, the notifications, a compliance record and sometimes payroll. Five services passed these events through Kafka."

**Task.** "A senior engineer led the design. My task was to make those events reliable. No lost events when Kafka or a consumer is down, and no double effects from repeats. I owned the outbox library, the relay, the consumer helper, the notification consumer and the outage drills."

**Action.** "The simple way is to save the change, then send to Kafka. Those are two writes. If the service crashes between them, or Kafka is down, the change is saved but the event is lost.

So I built a transactional outbox. The change and its event row are saved in one transaction. A relay reads new rows every half second and sends them to Kafka. It marks a row sent only after Kafka confirms. All events for one shift change share a key, so Kafka keeps their order. If a send fails, the relay pauses and restarts from the oldest row.

Sending this way can repeat an event. So each consumer saves the event IDs it processed, in the same transaction as its own change. A repeat is skipped.

Then I tested failure on purpose in staging. Three drills: Kafka down 15 minutes, a consumer down one hour, the relay killed mid-batch."

**Result.** "In the 15-minute Kafka outage drill, we lost zero of about 45,000 events. We counted rows in the outbox and in each consumer. They matched. The billboard kept taking requests. The cost is about a second of delay. It passed the drills in staging and ran in the pilot. The wider rollout was after I left."

**Lessons learned.** "One: two writes to two systems will disagree some day, so put them in one transaction and send later. Two: at-least-once is honest, so plan for duplicates in every consumer. Three: test failure on purpose and count the results."

## 5. 30-second version

"At Infor, I made events reliable between five services on Kafka. I built a transactional outbox: the change and its event are saved in one transaction, and a relay sends later. Consumers skip duplicates. In a 15-minute Kafka outage drill, we lost zero of about 45,000 events. The design is at-least-once, so duplicates are possible and handled."

## 6. Top 30 deep-dive questions, with spoken answers

Use only the numbers in "Safe numbers" below. For the deep design details, read the prep doc sections noted in each row. Items marked [CONFIRM] come from the model design in the prep doc, not from your memory yet.

### Safe numbers (the only ones to say)

| Claim | Say |
|---|---|
| Zero lost | "0 of about 45,000 events in a 15-minute Kafka outage drill." |
| Three drills | Kafka down 15 minutes, a consumer down one hour, relay killed mid-batch. |
| Five services, three publish | Billboard, schedule sync, notifications, compliance, payroll sync. Three of them publish. |
| Delay | "About a second from save to Kafka. About 1.2 seconds at the 95th percentile." |
| Relay timer | "It checks every half second." |

### Q1. Draw the system.
"Users call a gateway. The billboard service writes the shift change and an outbox row in one transaction in its own database. A relay reads pending rows and sends them to a Kafka topic, keyed by shift change ID. Three consumers read it: schedule sync, notifications and compliance. Compliance publishes its own events to payroll sync. Every consumer keeps a table of processed event IDs and has a dead-letter topic." (Prep doc section 3.1.)

### Q2. Why not just send to Kafka after the commit?
"The service can crash between the commit and the send, or Kafka can be down. Then the change is saved and the event is lost. If I send before the commit and the commit fails, consumers act on a change that never happened. Two-phase commit across the database and Kafka is not an option. Kafka transactions only make Kafka writes atomic. They do not include the database write, and Kafka cannot join a database XA transaction."

### Q3. Is it exactly-once?
"No. It is at-least-once. The relay can send a row, crash before it marks the row sent, and send it again. So each consumer must be idempotent. I will not say exactly-once."

### Q4. How does a consumer skip duplicates?
"It saves the event ID in a processed-event table, in the same transaction as its own change. A unique key on the event ID means a repeat fails the insert, so the change is not applied twice. Both happen or neither happens."

### Q5. How do you keep order?
"All events for one shift change carry the same key, so they land in the same Kafka partition. Inside a partition, order holds. One relay sends rows in the order they were saved. If a send fails, the relay pauses the whole relay and retries from the oldest row. A newer row cannot jump ahead of an older one."

### Q6. What if two relay instances run at once?
"[CONFIRM: the prep doc's model design has one active relay per service, picked by a scheduler lock. Say it only after you confirm.] If two runs overlapped anyway, rows could be sent twice. That is still safe, because consumers skip duplicates. But the order could break for a moment, so the lock matters. The safe part to say: the relay always restarts from the oldest row."

### Q7. Why polling, not change data capture?
"Change data capture, like Debezium, needs Kafka Connect and database log access. We did not have that set up. Polling was simple and fast enough, about a second. Notifications and compliance records only need seconds. I would plan change data capture for later."

### Q8. What happens when Kafka is down?
"The relay pauses and backs off, then tries again from the oldest row. The rows just wait in the table. The billboard keeps taking requests, because the write is local. When Kafka returns, the relay drains the backlog. In the drill, no event was lost."

### Q9. How did you know zero were lost?
"We counted rows. First, the events written to the outbox in the drill window. Then, for each consumer, the events of the types it reads, in its processed table. They matched. We also checked the dead-letter topic. A consumer that reads only some event types is compared only against those types."

### Q10. What does your design not cover?
"A database outage. Then the save itself fails, so there is nothing to lose, but the user sees an error. It also does not stop a bug that never writes the event. And exactly-once is not claimed."

### Q11. What about a bad message that keeps failing?
"The consumer retries with a backoff. Then it sends the message to a dead-letter topic, so one bad message does not block the rest. Some errors, like a bad format, skip the retries. An alert fires on any new dead-letter message. [CONFIRM: I proposed this alert.]"

### Q12. How does the outbox table not grow forever?
"A cleanup job deletes rows that were sent, after a retention period. The pending rows live in a small partial index, so the relay's query stays fast. [CONFIRM: retention period and job details from prep doc section 3.7.]"

### Q13. How would this scale 10 times?
"The relay is the first limit, because one instance sends in order. I would raise the batch size, then shard the relay by key range, one relay per shard, so order per key is still kept. Kafka partitions and consumers scale next. I did not run a 10x test, so I would say this is a design answer, not a measured one."

### Q14. How did you test it?
"Unit tests for the relay: marks sent only on ack, stops at the first failure, pauses and restarts from the oldest row. A test that the consumer helper skips a known ID. Then the three staging drills under load. The drills ran well above our expected peak. Then the row count check." (Prep doc 3.14, 3.12.)

### Q15. What would you change?
"I would add contract tests for the event JSON earlier. I would plan change data capture once Kafka Connect was available. And I would alert on backlog age and dead-letter messages from day one."

### Q16. Why not Kafka transactions?
"Kafka transactions make a group of Kafka writes atomic. They do not include the database write. So the two-write problem is still there." (Prep doc B5.)

### Q17. Why not an after-commit event listener?
"It only moves the send to just after the commit. If the service crashes then, or Kafka is down, the event is still lost. It is the same two writes with nicer code." (Prep doc B7.)

### Q18. Did the first version lose events? [CONFIRM]
"[CONFIRM: this is in the prep doc's model only. Do not tell it until you confirm it.] The model says the first version sent to Kafka after the commit and forgot. In the first drill, about 39,000 of 45,000 events were lost, about 87%. That is why I built the outbox. If you cannot confirm it, say the design reason: two writes can disagree." (Prep doc 3.11.)

### Q19. What did the consumer-down drill show? [CONFIRM]
"[CONFIRM: model numbers.] A consumer was down for an hour. About 180,000 events waited in Kafka. It caught up in about 8 minutes, and nothing was lost. Safe version: 'a consumer was down for an hour, and it caught up with nothing lost.'" (Prep doc 3.12.)

### Q20. What did the relay-killed drill show? [CONFIRM]
"[CONFIRM: model numbers.] I killed the relay in the middle of a batch. The next relay sent the same rows again, about 300 of them. The consumers skipped every repeat. Safe version: 'some events were sent twice, and the consumers skipped them.'" (Prep doc 3.12.)

### Q21. What if one row can never be sent?
"It sits at the head of the queue. The relay keeps pausing and retrying it. That blocks newer rows on purpose, to keep order. An alert fires when the oldest pending row is old. A person looks at the row, fixes it, or parks it by hand. Parking breaks order for that one change, so a person decides." [CONFIRM: the alert and the runbook steps are model.] (Prep doc D6.)

### Q22. What happens on a consumer group rebalance?
"A rebalance can replay a few records, because the offset was not committed yet. The consumer also commits its offset after its database commit. If it crashes between the two, the record comes again. The processed-ID table makes the repeat harmless." (Prep doc E1, E2.)

### Q23. Why this partition key? What about a hot key?
"The key is the shift change ID. One change goes to one partition, so its events stay in order. One change has only a few events, so one key does not get hot. [GUESS: at our volume I saw no hot partition. I did not measure key skew.] A key like the store ID would give more skew." (Prep doc B10, C4.)

### Q24. What about a push notification sent twice?
"This is the hard case. The database part is safe. A push is a side effect outside the database. The service can crash after the push, before it records it. Or the provider times out, but the push was delivered. So on a timeout, the design records 'maybe sent', does not send again, and shows it in a report. The user still sees the change in the app."

### Q25. Does the processed-ID table grow forever? [GUESS]
"Yes, if you never clean it. [GUESS: I would delete rows older than the longest time an event can come back, which is the Kafka retention period. CONFIRM what we did.] The ID has a unique key, so the insert and the check are fast."

### Q26. How did you change the event format?
"Additive changes only. A new optional field is fine, and consumers ignore fields they do not know. A breaking change gets a new version number, and both versions are supported for a while." (Prep doc F3.)

### Q27. Why Kafka events and not direct REST calls?
"With REST, the billboard waits for four other services. If one is down, the approval fails or hangs. With events, the billboard saves and returns. Each consumer catches up on its own. A new consumer can join without changing the billboard. Honest note: a senior engineer made the platform call." (Prep doc B2, B3.)

### Q28. What gateway routes did you write?
"I wrote the gateway routes and config for the billboard and notification services. A route sends a path to a service by name, and the load balancer finds an instance through the service registry. [CONFIRM: path names and the exact setup; the prep doc's route example is model.]"

### Q29. Which Kafka producer settings did you care about?
"`acks=all`, so a write is confirmed only when all in-sync replicas have it. Idempotence on, so producer retries do not make duplicates or reorder. At most 5 requests in flight, which idempotence needs. I set them explicitly, so the behavior did not depend on a client version default. [CONFIRM: from the prep doc's model.]" (Prep doc C1, C2.)

### Q30. What if events arrive out of order anyway?
"The relay is built so it should not happen. As a last guard, it depends on the consumer. Schedule sync needs only the latest state, so it ignores an older version. Compliance writes every event to its log. Notifications skip a push for a change that is already cancelled. [CONFIRM: consumer details are model.]" (Prep doc E9.)

## 7. Backup story

If the interviewer drops this project early, switch to the Rheem sync service. It has the same shape: an event comes in, a service replies fast, a worker does the slow work, with idempotency and retries. Full backup deep dive: [31-deep-dive-backup-rheem-sync-service](31-deep-dive-backup-rheem-sync-service.md). Prep doc: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/01-jenkins-jama-sync-service.md`. Safe numbers: about 45 jobs, about 85% less manual time, about 3 minutes from build end to Jama.

## 8. [CONFIRM] in this file

1. Whether the outbox reached production. Safe answer: "passed drills in staging, ran in the pilot, wider rollout after I left."
2. The scheduler lock (ShedLock), batch size 300, 12 partitions, retention. These are model values. I removed the "five times our peak" number because the safe answer says not to give it.
3. The alerts you proposed (backlog age, dead letters).
4. Whether the first version of the outbox lost events in a drill (prep doc section 3.11 says yes in the model). Do not tell this story until you confirm it.
5. Do not say "I architected it". Say "a senior engineer led the design, and I owned the outbox."
6. Q18 to Q20 (first version loss, the 180,000 backlog, the 300 repeats) are model values.
