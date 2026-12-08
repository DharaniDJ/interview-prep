# Part 2: Concurrency lessons (index)

Source: OSTEP chapters 25-34 (the concurrency part) and the Monitors appendix, taught in Python 3.12 for the Rubrik System Coding round. Up: [lessons index](../00-index.md).

## How to use this part

1. Read a lesson top to bottom. Each one has: the idea, an analogy, a diagram, the OSTEP C idea, worked numbers, runnable Python, mistakes, interview questions and a "Say it like this" box.
2. Run every script yourself: `python3 <file>.py`. Each ends in asserts and prints `ok`. To be safe against a hang, run it as `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`.
3. Then do the matching question files in [example-questions](../../example-questions/00-index.md). One problem lives in one file; lessons link to them and do not repeat them.

## Reading order and time

| # | Lesson | OSTEP chapter(s) | Why this order | About |
|---|---|---|---|---|
| 01 | [processes vs threads](01-processes-vs-threads.md) | 25, 26 | What a thread is. The race. The GIL. | 40 min |
| 02 | [threads and the thread API](02-threads-and-the-thread-api.md) | 26, 27 | start, join, results, errors. | 30 min |
| 03 | [locks](03-locks.md) | 28 | Mutual exclusion and how locks work. | 45 min |
| 04 | [lock-based data structures](04-lock-based-data-structures.md) | 29 | Coarse vs fine locking. | 40 min |
| 05 | [condition variables](05-condition-variables.md) | 30 | Waiting for a predicate. `while`, not `if`. | 60 min |
| 06 | [semaphores](06-semaphores.md) | 31 | The counter. Dining philosophers. | 45 min |
| 07 | [concurrency bugs and deadlock](07-concurrency-bugs-and-deadlock.md) | 32 | The debugging round. | 50 min |
| 08 | [event-based concurrency](08-event-based-concurrency.md) | 33 | The other model. Theory and MCQs. | 30 min |
| 09 | [monitors and the Python mapping](09-monitors-and-python-mapping.md) | Monitors appendix, 34 | Python vs Java vs C. GIL. | 40 min |
| 10 | [building primitives from scratch](10-building-primitives-from-scratch.md) | 30, 31 | **The core build lesson.** | 2-3 h |
| 11 | [CAS, lock-free and ABA](11-cas-lock-free-and-aba.md) | 28, 26, 32 | The follow-up on the atomic stack. | 40 min |
| 12 | [thread pools and shutdown](12-thread-pools-and-shutdown.md) | 26-31, 32 | Puts it all together. | 1.5-2 h |

Shortest path if you have little time: 01, 03, 05, 07, 10, 12, then [A05-bounded-queue-and-thread-pool](../../example-questions/A05-bounded-queue-and-thread-pool.md) and [A04-reader-writer-lock](../../example-questions/A04-reader-writer-lock.md).

## OSTEP chapter map (every chapter in range 25-34 and the appendix)

| OSTEP ch | Title | Link | Lesson |
|---|---|---|---|
| 25 | A Dialogue on Concurrency | [PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-concurrency.pdf) | 01 |
| 26 | Concurrency and Threads | [PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf) | 01, 02, 11 |
| 27 | Interlude: Thread API | [PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-api.pdf) | 02 |
| 28 | Locks | [PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf) | 03, 11 |
| 29 | Lock-based Concurrent Data Structures | [PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks-usage.pdf) | 04 |
| 30 | Condition Variables | [PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf) | 05, 10 |
| 31 | Semaphores | [PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf) | 06, 10 |
| 32 | Common Concurrency Problems | [PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf) | 07, 11 |
| 33 | Event-based Concurrency (Advanced) | [PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-events.pdf) | 08 |
| 34 | Summary Dialogue on Concurrency | [PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-dialogue.pdf) | 09 (see below) |
| App. | A Dialogue on Monitors, Monitors (Deprecated) | [dialogue](https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-monitors.pdf), [appendix](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-monitors.pdf) | 09 |

The summary dialogue (ch 34) gives the advice behind every lesson: keep it simple, use well-known patterns such as simple locking and a producer-consumer queue, use concurrency only when really needed, and do not optimize too early, and if you need parallelism, look for simple forms such as Map-Reduce. The book's footnote points to a gamified practice site: [The Deadlock Empire](https://deadlockempire.github.io/). Also: the professor says some early concurrent algorithms in papers were wrong, so trust invariants, not intuition.

Code and simulators (opened for this part): [ostep-code](https://github.com/remzi-arpacidusseau/ostep-code) folders `threads-intro`, `threads-api`, `threads-locks`, `threads-cv`, `threads-sema`, `threads-bugs`; [ostep-homework](https://github.com/remzi-arpacidusseau/ostep-homework) folders `threads-intro` (x86 simulator `x86.py`), `threads-api`, `threads-locks`, `threads-cv`, `threads-sema`, `threads-bugs`. Ch 29 and ch 33 have no folder in `ostep-code` (checked); their homework is in the chapter text.

## The rules for every script in this part

| Rule | Why |
|---|---|
| Only `threading.Thread`, `Lock`, `Condition` (and `RLock` only when re-entry is the point), `dict`/`list`/`set`, `collections.deque`, `heapq`, `time.monotonic`, `os` file calls. | Matches the Rubrik doc: no libraries, basic thread construct. |
| No `queue`, `concurrent.futures`, `threading.Semaphore`, `BoundedSemaphore`, `Event`, `Barrier`, `Timer`, `multiprocessing`. | We build these (lesson 10). |
| **Ask the interviewer which classes are allowed**, before you start. | Rules differ by interviewer. |
| Single-threaded first, then thread-safe. | The expected shape of the round. |
| Say what each lock guards. | Reviewers check the invariant. |
| Wait in `while` (or `wait_for`). Release with `with` or `try/finally`. | Mesa semantics. |
| Shut down cleanly and join every thread. | No leaked threads. |
| The GIL does **not** make multi-step updates atomic. | Lesson 01 and 09. |
| **Do not assert on timing numbers.** Assert on state and behaviour. Print timings if you want to see them. | A busy machine breaks time bounds. |

Two small exceptions in the demo scripts, both marked in the lessons: lesson 01 uses `os.fork` and `time.sleep` only to illustrate, and lessons 08 and 09 use `select`, `socket` and `dis` from the standard library.

## Cross-check with the Python handoff (its claims are leads, not facts)

The handoff `Rubrik_System_Coding_From_Scratch_Handoff.md` has 12 lessons and 8 debugging drills. Here is where each one lives in this pack.

| Handoff lesson | Where covered |
|---|---|
| 1 Threads, OS basics, sync primitives | 01, 02, 03, 05, 06, 09 |
| 2 Bounded blocking queue | 05 (build), 10 (with timeouts), [A05-bounded-queue-and-thread-pool](../../example-questions/A05-bounded-queue-and-thread-pool.md) |
| 3 Thread pool executor | 12, A05 |
| 4 Future | 10, 12, [A08-submit-work-block-until-complete](../../example-questions/A08-submit-work-block-until-complete.md) |
| 5 Reader-writer lock | 10, [A04-reader-writer-lock](../../example-questions/A04-reader-writer-lock.md), [A03-search-insert-delete-exclusion](../../example-questions/A03-search-insert-delete-exclusion.md) |
| 6 Delayed and dependency scheduler | delayed: 12 section 7, [A20-delayed-and-periodic-task-scheduler](../../example-questions/A20-delayed-and-periodic-task-scheduler.md). dependency: [A01-dependency-job-scheduler](../../example-questions/A01-dependency-job-scheduler.md), [A02-dependency-graph-with-retention](../../example-questions/A02-dependency-graph-with-retention.md) |
| 7 Thread-safe linked-list stack, CAS | 04, 11, [A14-atomic-stack-cas](../../example-questions/A14-atomic-stack-cas.md) |
| 8 Rate limiter, request counter | Question files only: [S00-request-counter-by-ip-time-window](../../example-questions/S00-request-counter-by-ip-time-window.md), [A19-rate-limiter](../../example-questions/A19-rate-limiter.md). Not taught as a lesson here; lessons 04 and 05 link to them. |
| 9 Fixed allocator, circular buffer, parking | Question files only: [A06-parking-lot-car-truck](../../example-questions/A06-parking-lot-car-truck.md), [A16-two-queues-one-array](../../example-questions/A16-two-queues-one-array.md), [A18-thread-safe-memory-allocator](../../example-questions/A18-thread-safe-memory-allocator.md). OS side of free space: [10-free-space-management](../1-virtualization/10-free-space-management.md) |
| 10 Deadlock, starvation, CAS, debugging | 07, 11, [E01-debug-barber-shop](../../example-questions/E01-debug-barber-shop.md), [E02-debug-buggy-concurrent-code](../../example-questions/E02-debug-buggy-concurrent-code.md) |
| 11 Timed practice and testing | 12 section 7b, 10 follow-ups |
| 12 Mock interview | The practice order below |

| Handoff drill | Where |
|---|---|
| D1 wrong wake-up predicate (`if` vs `while`) | 05 (stolen wake-up table), 09 worked numbers |
| D2 lock held while waiting or sleeping | 05 mistakes, 07 mistakes |
| D3 wrong condition notified | 05 mistakes and Q3 |
| D4 race during pool shutdown | 12 (race table) |
| D5 Future result published wrongly | 10 section 10 and Q3 |
| D6 reader/writer starvation | 10 section 8 |
| D7 scheduler misses an earlier deadline | 12 section 7 |
| D8 `sleep` as a test guarantee | 10 (rwlock test notes), 12 section 7b |

Concurrency topics in the handoff that I **added** to the lessons because they were missing: linearizability (09), testing without false confidence (12 section 7b), critical-section boundaries and shutdown states (12), backpressure through a bounded queue (05, 10), spurious wake-ups (05, 09), livelock (07).

## A practice order that matches the pack

The pack suggests: build search/insert/delete with the starvation fix from memory; build a readers-writers lock and a single-reader/multi-writer pipeline from primitives; convert any single-threaded design to thread-safe in one session; debug a deadlocking program on a timer.

1. Lesson 10, then rebuild the reader-writer lock **without looking**. ([A04-reader-writer-lock](../../example-questions/A04-reader-writer-lock.md))
2. [A03-search-insert-delete-exclusion](../../example-questions/A03-search-insert-delete-exclusion.md), then [A13-single-reader-many-writers-pipeline](../../example-questions/A13-single-reader-many-writers-pipeline.md).
3. Take [S00-request-counter-by-ip-time-window](../../example-questions/S00-request-counter-by-ip-time-window.md): write it single-threaded, then make it thread-safe.
4. [E01-debug-barber-shop](../../example-questions/E01-debug-barber-shop.md) and [E02-debug-buggy-concurrent-code](../../example-questions/E02-debug-buggy-concurrent-code.md) on a 50-minute timer.
5. [M01-os-and-threading-mcqs](../../example-questions/M01-os-and-threading-mcqs.md) to revise MCQs.

## Script inventory (all run with Python 3.12.9; see the log for the pass/fail record)

| Lesson | Scripts |
|---|---|
| 01 | `race.py`, `fork_isolation.py`, `gil_demo.py` |
| 02 | `create_join.py`, `thread_errors.py`, `join_with_cv.py` |
| 03 | `spin_and_ticket.py`, `sleeping_lock.py`, `account_lock.py` |
| 04 | `counters.py`, `linked_list.py`, `queues_and_hash.py` |
| 05 | `bounded_buffer.py`, `covering_allocator.py` |
| 06 | `sem_uses.py`, `philosophers.py` |
| 07 | `bugs.py`, `deadlock.py` |
| 08 | `event_loop.py` |
| 09 | `notify_vs_notify_all.py`, `gil_not_atomic.py`, `rlock_reentry.py`, `monitor.py` |
| 10 | `semaphore.py`, `event_latch.py`, `barrier.py`, `rwlock.py`, `bounded_queue.py`, `future.py`, `future_bug.py`, `fair_semaphore.py` |
| 11 | `cas_stack.py`, `aba.py` |
| 12 | `thread_pool.py`, `delayed_scheduler.py` |
