# 22. Your multithreading experience

Index: [00-index](00-index.md) · System coding: [concurrency lessons](../system-coding/lessons/2-concurrency/00-index.md), [example questions](../system-coding/example-questions/00-index.md)

## 1. The question

- "Have you worked with multithreading?" (The pack says recruiters sometimes ask this first.)
- "Tell me about concurrency in your projects."
- The Rubrik doc warns: "If you claim 'multithreading' or 'distributed systems' experience, expect deep technical questions on each project."

## 2. What the interviewer listens for

- An honest line between what you built and what a platform did for you.
- You know the words: race condition, lock, deadlock, idempotency, ordering.
- You can explain one real case in detail.
- You know your gap and you have a plan.

## 3. The honest answer: what my prep files show

I read the prep files for every job. Here is what they actually show. I claim only this.

| Where | What I did with threads or concurrency | Level | Source |
|---|---|---|---|
| Infor, dashboard | A pool of Web Workers (browser background threads), about one per spare core. Messages between threads, number arrays handed over without copying, cancel of old work. | Real, safe numbers. No locks: workers share nothing. | `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/04-web-workers-dashboard.md` |
| Infor, Kafka outbox | Ordering by key, a relay that pauses and restarts from the oldest row, consumers that run in parallel and skip duplicates with a processed-ID table. [CONFIRM: one active relay picked by a scheduler lock is in the prep doc's model design, not its safe layer.] | Design-level concurrency over a database and Kafka. I did not write thread primitives. | `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/01-spring-cloud-kafka-outbox.md` |
| Rheem, sync service | A background worker that takes events from a queue. In the prep model: four worker threads under one shared rate limit, rows claimed with `SKIP LOCKED` and a lease. | The model is not confirmed yet [CONFIRM]. Say "a background worker" until you do. | `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/01-jenkins-jama-sync-service.md` |
| Rheem, pipelines | A queue for shared lab devices: a job waits, gets the devices, and releases them even if it fails. | A resource lock in Jenkins, not code I wrote. | `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/03-regression-pipelines.md` |
| SuperPe | Lambda, SQS and SNS give concurrency. A conditional DynamoDB write picks one winner when two requests arrive together. | Cloud-level. Atomic conditional write, no threads. | `/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/03-account-verification-log-pipeline.md` |

**What is missing, in plain words.** I have not written a thread-safe queue, a reader-writer lock or a thread pool from scratch in a job. I have used concurrency through databases, queues, platforms and browser workers. I know the rules, and I am practicing the from-scratch code now.

## 4. STAR-style answer (about 2 minutes)

**Situation.** "Rubrik's loop has a system-coding round where you build thread-safe code from basic locks and condition variables. I want to be straight about where I am."

**Task.** "The question is how much real concurrency work I have done."

**Action.** "Here is my real experience. At Infor, I moved the heavy work of a dashboard into a pool of Web Workers. Workers share no memory, so there were no locks. I handled the hard parts: cancel old work when the user changes a filter, drop stale results, and restart a worker that fails.

Also at Infor, I built a Kafka outbox. There the concurrency is across processes. Rows are sent in order by key. If a send fails, the relay restarts from the oldest row. [CONFIRM before you add: only one relay is active per service, picked by a scheduler lock.] Consumers can see the same event twice, so each saves processed event IDs in the same transaction as its change, with a unique key. At SuperPe, a conditional write in DynamoDB let exactly one of two simultaneous requests win.

What I have not done in a job is write a lock, a bounded queue or a thread pool from scratch. For that, I am practicing in Python with Thread, Lock and Condition. The GIL does not make multi-step updates atomic, so I guard shared data with a lock, wait in a while loop, release with `with`, and join every thread at shutdown."

**Result.** "So I can explain race conditions, ordering and idempotency from real systems. And I can build the primitives, but I have practiced them for this loop, not used them in production."

**Lessons learned.** "I now say exactly what I did and what the platform did. It builds trust. I also learned that most real concurrency bugs are about the shared state's rules, so I say aloud what each lock guards."

## 5. 30-second version

"I have used concurrency through a Web Worker pool at Infor, a Kafka outbox with ordered sends and idempotent consumers, and conditional writes at SuperPe. I have not built a thread pool or reader-writer lock in a job. I am practicing those from scratch in Python for this loop."

## 6. Follow-ups

**"Explain a race condition from your work."**
"Two requests for the same bank account arriving at once at SuperPe. If both read 'no record' and both write, you get two paid deposits. A conditional write makes one win. The other reads the existing record."

**"Can threads in your dashboard corrupt each other's data?"**
"No. Workers have their own memory and send messages. A large array can be handed over, and then the sender cannot use it. That is a rule I had to respect."

**"What is the difference between a lock and a condition variable?"**
"A lock gives one thread at a time into a section. A condition variable lets a thread wait until a condition is true, and releases the lock while it waits. I wait in a `while` loop, because a wake-up does not mean the condition is true. Practice code: [locks](../system-coding/lessons/2-concurrency/03-locks.md) and [condition variables](../system-coding/lessons/2-concurrency/05-condition-variables.md)."

**"Does the GIL make Python threads safe?"**
"No. The GIL makes single bytecode steps safe, not a multi-step update like check then change. I use a lock."

**"What would you build to show me you can do it?"**
"A bounded queue and a thread pool from a lock, a condition and a deque. See [A05 bounded queue and thread pool](../system-coding/example-questions/A05-bounded-queue-and-thread-pool.md) and [the GIL note](../system-coding/lessons/2-concurrency/09-monitors-and-python-mapping.md). I would ask which classes I may use."

## 7. Backup

If they push on the Rheem worker, say: "The safe version is a background worker that takes events one at a time. My design notes describe four workers and a database lease, and I am confirming how much of that I built." [CONFIRM first.]

## 8. [CONFIRM] in this file

1. Rheem: how many worker threads and the lease design. The prep file says "model".
2. Whether you ever used `synchronized`, `ExecutorService` or similar in Java at Infor or Rheem. The prep files do not say. If you did, add it here.
3. The statement "I am practicing from scratch" should stay true.
4. The scheduler lock for one active relay at Infor (model design only). Also SuperPe's conditional write: the prep file's design is a practice detail, so say "a conditional write" without more.
