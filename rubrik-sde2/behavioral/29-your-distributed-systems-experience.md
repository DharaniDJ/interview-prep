# 29. Your distributed-systems experience

Index: [00-index](00-index.md) · Related: [22-your-multithreading-experience](22-your-multithreading-experience.md), [04-walk-me-through-your-project](04-walk-me-through-your-project.md), [31-deep-dive-backup-rheem-sync-service](31-deep-dive-backup-rheem-sync-service.md)

## 1. The question

- "Have you worked on distributed systems?"
- "Tell me about a distributed system you built or fixed."
- The Rubrik doc warns: "If you claim 'multithreading' or 'distributed systems' experience, expect deep technical questions on each project."
- The research pack lists the design stance for these prompts: plan for a node dying mid-task, retries without double-counting, idempotency, and knowing when the result is complete.

## 2. What the interviewer listens for

- You say what you built and what the platform did for you.
- You know the failure words: partial failure, retry, duplicate, ordering, at-least-once.
- You can show one failure on purpose, and the result you counted.
- You say plainly what you have not done.

## 3. The honest answer: what my prep files show

I claim only this. Each row comes from a safe layer or a number the PDF backs.

| Where | What I did | Level | Source |
|---|---|---|---|
| Infor, event flow | Kafka transactional outbox for five services, three of which publish. At-least-once delivery, order by key, consumers that skip repeats, a dead-letter topic, three failure drills. | Real. I owned the outbox library, the relay, the consumer helper and the drills. A senior engineer led the design. | `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/01-spring-cloud-kafka-outbox.md` (SAFE MODE) |
| Rheem, sync service | Event-driven callbacks from Jenkins, a unique key per build, retries when the other system is busy, a nightly check for missed builds, never break the build. | Real. A small service, one instance. | `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/01-jenkins-jama-sync-service.md` (SAFE MODE) |
| SuperPe, onboarding | A credit check moved off the request path with a topic and a queue. The PDF says the average API time went from 200 ms to 100 ms and onboarding from 10 to 6 minutes. | Real, cloud-level. The platform did the delivery. | `/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/02-onboarding-pub-sub.md`, behavioral PDF |
| SuperPe, logs | A log pipeline on managed streaming and storage. Both old and new ran side by side before the switch [CONFIRM]. | Cloud-level. Say only the PDF facts: under three weeks, 63% less logging spend. | `/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/03-account-verification-log-pipeline.md` |

**What I have not done, in plain words.** I have not written consensus, leader election, replication, sharding or a distributed lock service. I have not run a database cluster. I used distributed pieces (Kafka, queues, managed streams) and made them safe to use. I know the ideas, and I can talk about them as design, not as something I operated at large scale.

## 4. STAR-style answer (about 2 minutes)

**Situation.** "I will be straight about this. I have not built a consensus system or a database cluster. What I have done is make events reliable between services. At Infor, five cloud services passed events through Kafka. Employees picked up shifts, a manager approved, and the change had to reach the schedule, a notification and a compliance record."

**Task.** "A senior engineer led the design. My task was to make three publishing services send their events reliably. No lost events when Kafka or a consumer is down, and no double effects from repeats."

**Action.** "The first idea is to save the change and then send to Kafka. Those are two writes in two systems. If the service crashes between them, the change is saved and the event is lost. So I built a transactional outbox. The change and its event row are saved in one database transaction. A small relay job reads new rows and sends them to Kafka. It marks a row sent only after Kafka confirms.

That makes delivery at-least-once, so repeats can happen. Each consumer saves the IDs of the events it processed, in the same transaction as its own change. A repeat is skipped. Events for one shift change share a key, so Kafka keeps their order. A message we cannot process goes to a dead-letter topic, so it does not block the rest.

Then I tested failure on purpose in staging. Three drills: Kafka down for 15 minutes, a consumer down for an hour, and the relay killed in the middle of a batch."

**Result.** "In the 15-minute Kafka outage drill, we lost zero of about 45,000 events. We counted rows in the outbox and rows at each consumer, and they matched. The cost was about a second of delay. It passed the drills in staging and ran in the pilot. The wider rollout was after I left."

**Lessons learned.** "Two writes to two systems will disagree some day. Delivery is at-least-once, so every consumer must handle repeats. And I do not trust a design until I break it on purpose and count the result."

## 5. 30-second version

"I have not built consensus or replication. I have made events reliable between services. At Infor, I built a Kafka outbox: the change and its event are saved in one transaction, a relay sends later, and consumers skip repeats. In a 15-minute Kafka outage drill, we lost zero of about 45,000 events."

## 6. Follow-ups

**"Is that really distributed systems?"**
"Yes, but at the application level. The hard parts are partial failure, repeats and order. I have not worked on the lower layers, like consensus. I know the ideas, and I am happy to say where my real experience stops."

**"Why not exactly-once?"**
"Kafka can make writes to Kafka atomic. It cannot join a write to my database in the same transaction. So I chose at-least-once, and made each consumer safe to repeat. That is simpler to reason about."

**"What happens if the relay dies in the middle of a batch?"**
"Rows it did not mark as sent are still there. On restart it picks up from the oldest unsent row. Some events may go out twice. The consumers skip them. We ran that as one of the three drills."

**"How do you keep order?"**
"All events for one shift change carry the same key, so they land in the same Kafka partition. Inside one partition, order is kept. One relay sends rows in the order they were saved, and it retries from the oldest unsent row."

**"What about a partial failure in the Rheem sync service?"**
"Each Jenkins build has a unique key, so a repeat message does nothing. If the other system is busy or down, the service waits and retries. A nightly check finds builds it missed. If my service has a problem, the build still passes."

## 7. Backup story

**Credit check off the request path (SuperPe).** I use this to show the same ideas on cloud queues: a topic, a queue, a worker and a dead-letter queue, so a slow outside service does not slow the user. The only numbers I say are the PDF ones: average API time 200 ms to 100 ms, onboarding 10 to 6 minutes. See [10-conflict-with-a-teammate](10-conflict-with-a-teammate.md). Use P99 only after I confirm my own value.

## 8. [CONFIRM] in this file

1. Whether the credit-check queue story is mine to tell, and which parts I built. The numbers come from the PDF only.
2. Whether any other system I worked on had more than one instance of a service writing to the same store. If yes, add it here.
3. The pilot: say "a limited rollout" until I confirm the scale. I give no event-per-day number.
4. That I did not use `synchronized`, Java executors or a lock service. The prep files do not show any. See [22](22-your-multithreading-experience.md).
