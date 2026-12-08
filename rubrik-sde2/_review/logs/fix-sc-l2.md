# Fix log: SC-L2 round 3 (apply review RV-2, plus extra index rows from RV-1 and RV-3)

Date: 2026-12-07. Files changed: `lessons/00-index.md` and `lessons/2-concurrency/00-index.md` to `12-thread-pools-and-shutdown.md`. No git. No subagents.

## Findings and what I did

| Finding | Result | What I did |
|---|---|---|
| F-10-1 (high) Future order claim | Fixed | Rewrote the rule and MCQ Q3 as the review says. Added `future_bug.py`: a broken Future with two critical sections (waiter reads `None`) vs a good one (waiter reads 42), forced schedule, asserts. |
| F-10-2 recursive read deadlock | Fixed | Added follow-up and `try_acquire_read()` to the rwlock, asserted `False` while a writer waits. |
| F-10-3 reader-wait claim untested | Fixed | Added `waiting_readers()`. The test now waits until R2 is registered as blocked, asserts the log is empty, then checks the final order. The `sleep(0.05)` check is gone. |
| F-10-4 semaphore fairness, n<=0 | Fixed | Rejects `n <= 0` (asserted). Fairness note added. Added a FIFO semaphore (`fair_semaphore.py`, add item A-3). Its "nobody moved" check is weak; the lesson says so. |
| F-10-5 barrier timeout/reset | Fixed (text) | One sentence: Python's barrier has timeout/reset/abort; add timeout first. |
| F-10-6 `TimeoutError_` name | Fixed | `FutureTimeout(TimeoutError)` in lessons 10 and 12. |
| F-10-7, F-12-6, F-01-3, F-08-3 end-of-line comments | Fixed | A script moved every end-of-line comment above its line in all scripts (also in `aba.py`, `rlock_reentry.py`). |
| F-12-1 shutdown from a worker | Fixed | `shutdown` skips `current_thread()` when joining; test added; text and A-5 follow-ups (submit during shutdown, daemon vs non-daemon). |
| F-12-2 scheduler swallows errors | Fixed | Errors kept in a list, `errors()` method, asserted. |
| F-12-3 scheduler shutdown policy | Fixed | New row in the graceful/immediate table; `cancel_pending=True` added and tested. |
| F-12-4 wall-clock assert in delayed_scheduler | Fixed | Test now schedules a task 30 s away and checks the near tasks ran and the far one did not. No time bound. |
| F-12-5 `_threads` not pruned | Skipped | Review says keep the existing shortcut note. Kept. |
| F-03-1 FIFO untested (high) | Fixed | Forced-arrival tests for `SleepingLock` and `TicketLock` (5 rounds each), asserting entry order 1,2,3,4. Spin lock gets no order test and the text says why. |
| F-03-2 Lock order not promised | Fixed | Added the docs sentence with link (I opened the docs and read it: "which one ... is not defined"). |
| F-01-1 timing assert flakes | Fixed | CPU ratio assert removed; text says do not assert timings. Added the rule to both indexes. |
| F-01-2 context-switch [GUESS] | Kept | Review: fine as a guess, no number quoted. |
| F-09-1 free-threading [GUESS] | Fixed | Opened the [free-threading HOWTO](https://docs.python.org/3/howto/free-threading-python.html) (3.13 support, GIL disabled build, built-in types use internal locks, use threading primitives). Replaced the tag and the too-strong sentence. |
| F-09-2 notify order | Fixed | "implementation detail; do not rely on it" in text and script comment, with the docs wording. |
| F-09-3 per-wake timeout restart | Fixed | Demo uses one `time.monotonic` deadline. |
| F-09-4 appendix sections | Partly | Added a mapping paragraph. I did not re-read the appendix section numbers, so it says to check them against the PDF. |
| F-08-1 select/socket allowed | Fixed | One sentence. |
| F-08-2 signals | Fixed | Row added. I checked the chapter text: it has an "ASIDE: UNIX SIGNALS" and the AIO section uses signals. |
| F-05-1 / A-8 mutex vs condition table | Fixed | Table added in lesson 05 and linked from the top index. |
| F-06-1 `mutex-nostarve.c` | Fixed | Mentioned. [GUESS] on turnstile kept: I read only the file names, not the code (the review says keep unless read). |
| F-07-1 Banker's algorithm | Fixed | I checked `threads-bugs` text: it names Dijkstra's Banker's Algorithm. |
| F-07-2 random pause | Fixed | `transfer_trylock` now sleeps a random 0-1 ms after a failed round. |
| F-11-1 hazard pointers | Fixed | `[GUESS]` added in two places. |
| F-02-1 / A-9 excepthook | Fixed | Bullets added. Docs checked: `threading.excepthook` exists. |
| F-04-1, F-X-1 | No action | The review said none needed. |
| F-X-2 / A-1 rate limiter | Partly | Links to A19 added in lessons 04, 05, 12 and the indexes. No new lesson (A-1 belongs to another owner). |
| F-I-1..F-I-4 top index | Fixed | Condition variables anchor, mutex row gets 09, Tier 1.5 and 1.6 lessons, Tier 1.1 section 7, shortest path adds 09, time-keeping row names lesson 12 section 7, first-person note rewritten, timing rule added, new rows for rate limiter (A19), allocation policies (A10), delayed tasks (A20), sorted list (A21). |
| RV-1 section 7 item 5 (extra rows) | Done | M01 and E02 are on disk; links resolve. Items 1 to 4 of that section are for the virtualization index, not mine. |
| RV-3 section 7 item 5 (extra rows) | Done | Persistence line text replaced; rows added for disks/RAID (02), crash safety (06), distributed FS (11, 12), security (13, 14), backups (15), large-file transfer (17). Lessons 18 and 19 not listed, as instructed. |
| A-2, A-6, A-7 | Not mine | Owned by question-file authors. |
| A-5 shutdown section | Fixed | In lesson 12. |

## Script runs (10 runs each, `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`, Python 3.12.9)

35 scripts (33 old, 2 new: `10/future_bug.py`, `10/fair_semaphore.py`). Every script passed 10 of 10.

| Script | Passes |
|---|---|
| `01/fork_isolation.py` | 10/10 |
| `01/gil_demo.py` | 10/10 |
| `01/race.py` | 10/10 |
| `02/create_join.py` | 10/10 |
| `02/join_with_cv.py` | 10/10 |
| `02/thread_errors.py` | 10/10 |
| `03/account_lock.py` | 10/10 |
| `03/sleeping_lock.py` | 10/10 |
| `03/spin_and_ticket.py` | 10/10 |
| `04/counters.py` | 10/10 |
| `04/linked_list.py` | 10/10 |
| `04/queues_and_hash.py` | 10/10 |
| `05/bounded_buffer.py` | 10/10 |
| `05/covering_allocator.py` | 10/10 |
| `06/philosophers.py` | 10/10 |
| `06/sem_uses.py` | 10/10 |
| `07/bugs.py` | 10/10 |
| `07/deadlock.py` | 10/10 |
| `08/event_loop.py` | 10/10 |
| `09/gil_not_atomic.py` | 10/10 |
| `09/monitor.py` | 10/10 |
| `09/notify_vs_notify_all.py` | 10/10 |
| `09/rlock_reentry.py` | 10/10 |
| `10/barrier.py` | 10/10 |
| `10/bounded_queue.py` | 10/10 |
| `10/event_latch.py` | 10/10 |
| `10/fair_semaphore.py` | 10/10 |
| `10/future.py` | 10/10 |
| `10/future_bug.py` | 10/10 |
| `10/rwlock.py` | 10/10 |
| `10/semaphore.py` | 10/10 |
| `11/aba.py` | 10/10 |
| `11/cas_stack.py` | 10/10 |
| `12/delayed_scheduler.py` | 10/10 |
| `12/thread_pool.py` | 10/10 |

Load test: 8 timing-sensitive scripts, 6 copies each in parallel (48 processes): 48 of 48 passed.

Bugs I hit while fixing: `sleeping_lock.py` needed `import time` (fixed). The earlier delayed-scheduler bound `< 0.4` would have proved early wake-up only through a time limit; the new test proves it by behaviour.

## Link check

Every relative link in `00-index.md` and `2-concurrency/*.md` was checked against disk with a script: 246 links, 1 missing: `3-persistence/17-large-file-transfer-and-sync.md`, which another author is writing now (the row was requested). All A19, A20, A21, M01, E02 links resolve. All http links were fine in the earlier round; new ones are the free-threading HOWTO and the threading docs, both opened.

## Skipped or weak

- A-1, A-2, A-6, A-7 (other owners). No lessons for token bucket.
- F-09-4: appendix section letters not re-verified.
- Weak checks, named in the lessons: the "nobody moved" check in `fair_semaphore.py`; the `time.sleep(0.05)` that lets the scheduler reach its wait in `delayed_scheduler.py` (if late, the test still passes).
- I did not read the bodies of A19, A20, A21; I link them by their review names and describe them only loosely.
