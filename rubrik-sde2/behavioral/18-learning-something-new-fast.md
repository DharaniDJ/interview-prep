# 18. Learning something new, fast

Index: [00-index](00-index.md) · Related: [09-tight-deadline](09-tight-deadline.md), [04-walk-me-through-your-project](04-walk-me-through-your-project.md)

## 1. The question

- "Tell me about a time you had to learn a new technology quickly."
- "Tell me about a time you worked outside your comfort zone."
- "How do you get up to speed in a new area?"

## 2. What the interviewer listens for

- A method, not luck: read the source docs, build a small thing, test failure.
- You check your understanding with an experiment.
- You still deliver on time.
- You know what you do not know, and you say it.
- You can teach it after.

## 3. Best story and source

**Kafka for the outbox (Infor).** I had not used Kafka. I read the producer settings docs, built a small demo, and tested outages before writing the real code.
Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/01-spring-cloud-kafka-outbox.md` (section 0.6 "Learning fast", and "Facts from the docs that shape the design"). The settings facts below come from that file's own notes of the Kafka docs.

## 4. STAR-style answer (about 2 minutes)

**Situation.** "At Infor, in early 2022, our new cloud services passed events through Kafka. I was an associate engineer, and I had never used Kafka. My part was making those events reliable."

**Task.** "I had to learn enough Kafka to build a reliable producer path and test it, in a few weeks, while the team kept moving."

**Action.** "I did not start with a tutorial. I started with the questions my work needed. What happens to a message when the broker is down? What do the producer settings control?

I read the producer docs. I learned that `acks=all` waits for all in-sync replicas. Idempotence stops duplicates from producer retries, but needs `acks=all`. A record that cannot be sent is dropped after the delivery timeout, which defaults to two minutes. So a plain 'send after commit' loses events during a long outage. That is why I chose an outbox.

Then I built a small demo and cut Kafka off on purpose to see what happened. I set the producer settings explicitly, so the behavior did not depend on a client version default.

Only after that did I write the real library. Later, I ran three drills in staging: Kafka down, a consumer down, and the relay killed."

**Result.** "In the 15-minute Kafka outage drill, we lost zero of about 45,000 events. I could explain every setting, because I had seen what it did. [CONFIRM: that you set the settings explicitly. The prep file says so.]"

**Lessons learned.** "I learn best from questions plus a failure experiment. Docs tell me what a setting should do. A demo that fails on purpose shows me what it really does."

## 5. 30-second version

"I had never used Kafka when I had to make events reliable at Infor. I read the producer docs with specific failure questions, built a small demo, and cut Kafka off on purpose before writing the real code. Later, our drill lost zero of about 45,000 events."

## 6. Follow-ups

**"How do you know you learned it enough?"**
"I can predict what happens in a failure, then I test it. If I am wrong, I learn more."

**"How do you decide what to skip?"**
"I skip anything my current task does not touch. I write down what I skipped so I know where my knowledge stops."

**"Another example?"**
"The log pipeline at SuperPe. I had little experience with Firehose and Glue. I built a small prototype first, then measured. My first Athena query was slow because my layout was too broad, so I partitioned by service, date and hour. See [09-tight-deadline](09-tight-deadline.md)."

**"How do you teach others what you learned?"**
"A short note and a runbook. At Infor, I wrote an outbox runbook: how to check the backlog, replay from the dead-letter topic, and clean old rows."

**"What is something you want to learn next?"**
"Concurrency and storage internals at a deeper level. That is part of why I want this role. I am working through operating systems material now. [CONFIRM: say only what is true.]"

## 7. Backup story

**MediStreamPACS (academic project).** I had no healthcare imaging experience. I read the DICOM documents, built a test environment, and talked to a radiologist and a senior engineer. Source: the behavioral PDF only (Questions 8, 10 and 19). Its numbers conflict (compression 40 to 60% in one place, 20% in another; retrieval 3 times faster versus 30%), so I use no numbers. [CONFIRM which are real.]

## 8. [CONFIRM] in this file

1. That the Kafka settings you read are the ones listed. They are from the prep file's doc notes.
2. Academic project numbers: do not quote until confirmed.
3. What you are learning now.
