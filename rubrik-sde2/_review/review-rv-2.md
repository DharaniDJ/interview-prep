# Review RV-2: concurrency lessons (2-concurrency) and the system-coding lessons index

Reviewer: RV-2. Date: 2026-12-07. Root R = `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2`. I changed no prep file.
Line numbers are for the .md files under `R/system-coding/lessons/`. `2-concurrency/` is shortened to `2c/`.

## 1. Verdict

1. Strong base. All 33 code blocks pass 10/10 runs. Every OSTEP chapter 25-34 and the Monitors appendix is taught, and the OSTEP URLs all resolve.
2. One real teaching error: lesson 10 says the order "set done, notify, then store the value" is a bug in `Future`. With the code as written it is not a bug (see F-10-1). Fix before the next round.
3. Gaps to close: FIFO/fairness claims in lesson 03 have no test, one timing assert in lesson 01 flakes under load, and a few follow-ups are missing (recursive read lock under writer preference, `shutdown` from a worker, rate limiter, mutex vs condition variable). `[GUESS]` in lesson 09 is settled by the Python docs.

## 2. Run table

Method: blocks extracted with a script into `$KIROCREW_SCRATCH/rv2/` (my own), each run 10 times as `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py` (python 3.12.9). A pass is exit code 0, which means the asserts passed. Lesson 00-index and the root index have no python blocks.

| File | Blocks | Runs per block | Passes |
|---|---|---|---|
| 2c/01-processes-vs-threads | 3 (race, fork_isolation, gil_demo) | 10 | 10/10 each |
| 2c/02-threads-and-the-thread-api | 3 | 10 | 10/10 each |
| 2c/03-locks | 3 | 10 | 10/10 each |
| 2c/04-lock-based-data-structures | 3 | 10 | 10/10 each |
| 2c/05-condition-variables | 2 | 10 | 10/10 each |
| 2c/06-semaphores | 2 | 10 | 10/10 each |
| 2c/07-concurrency-bugs-and-deadlock | 2 | 10 | 10/10 each |
| 2c/08-event-based-concurrency | 1 | 10 | 10/10 |
| 2c/09-monitors-and-python-mapping | 4 | 10 | 10/10 each |
| 2c/10-building-primitives-from-scratch | 6 (semaphore, event_latch, barrier, rwlock, bounded_queue, future) | 10 | 10/10 each |
| 2c/11-cas-lock-free-and-aba | 2 | 10 | 10/10 each |
| 2c/12-thread-pools-and-shutdown | 2 | 10 | 10/10 each |
| 00-index, 2c/00-index | 0 | n/a | n/a |

Extra load test (6 copies of 8 thread-heavy scripts in parallel, 48 processes, 10 cores): 42 of 48 pass. All 6 failures are `2c/01` Demo C `gil_demo.py` (finding F-01-1). Every other script passed under load, including pool, rwlock, delayed scheduler and bounded queue.

Static checks on all blocks:
- Banned names (`queue`, `concurrent.futures`, `multiprocessing`, `threading.Semaphore/Event/Barrier/Timer`): none imported. The classes `Semaphore`, `Event`, `Barrier` in lesson 10 are the author's own builds, which is correct.
- Every `Condition.wait` is inside a `while` loop or `wait_for`. I checked all 34 call sites by hand. Locks are released with `with` or `try/finally`. Every `notify` follows a state change under the same lock. Pool and scheduler join every thread.
- Allowed-list exceptions: `select`, `socket`, `dis`, `os.fork`, `time.sleep`, `sys` appear. They are declared at `2c/00-index.md:65`. See F-08-1.

## 3. Findings per file

### `2c/10-building-primitives-from-scratch.md`

- **F-10-1 (high, factual error).** Line 622 and MCQ Q3 (lines 773-775) say publishing `done` before the value, or notifying before storing, lets a waiter see an incomplete state. In the shown `Future.set_result` all three steps run inside one `with self._cond:`. A waiter in `wait_for` must re-take that lock before it re-checks the predicate, so it cannot see the half-done state. The order only matters if the writer releases the lock between steps, or a reader reads `_result` without the lock. A strict interviewer will catch this.
  Exact fix: reword line 622 to "Store the value, set `done`, notify, all in one critical section. If you set `done` and release the lock before storing, or read `_result` outside the lock, a waiter can see an empty box. Keep the habit: value first." Change Q3 to "`set_result` does `with cond: _done = True`, then in a second `with cond:` stores the value. Bug?" Answer B stays right for that code.
- **F-10-2 (medium, missing follow-up).** Writer preference plus recursive read is a deadlock: thread holds read, a writer queues, the thread asks for read again and waits for the writer, which waits for the thread. Lines 836-843 only cover upgrade (read to write). Exact fix: add one follow-up bullet "Why can a reader that re-acquires read deadlock under writer preference? (Reader waits for a queued writer who waits for that reader.) Fix: track reader thread ids, or use reader preference."
- **F-10-3 (medium, claim without test).** Lines 480-495 and the table promise "readers can wait longer" and "no writer starvation". The writer side is tested (order test). The reader-wait side has no test, and the author already says the `sleep(0.05)` check is weak (line 492 area). Exact fix: replace the sleep check with a handshake: have R2 set a flag after it enters, and assert the flag is still unset while W1 is `waiting_writers() == 1` and R1 holds. Keep the stress run.
- **F-10-4 (low).** `Semaphore.acquire(n)` with `n` larger than any possible permit count hangs, and a large `n` can starve behind small ones (no FIFO). Exact fix: add one sentence in the Notes under the Semaphore build: "No fairness: a big `n` can wait forever behind small requests. Say so, and offer a ticket queue." Also reject `n <= 0`.
- **F-10-5 (low).** `Barrier.wait` has no timeout and `abort` cannot be reset. Exact fix: one sentence that Python's own barrier has `timeout`, `reset`, `abort`, and say you would add `timeout` first.
- **F-10-6 (low).** `TimeoutError_` name hides the builtin `TimeoutError`. Exact fix: subclass the builtin: `class FutureTimeout(TimeoutError)`. Lesson 12 already uses a different name `FutureTimeout`; use one name in both lessons.
- **F-10-7 (low, style).** Code has end-of-line comments (the rule says comment on the line above): `10_04` block lines of `rwlock.py` (`rw.acquire_read()  # R1 is in`, `# W1 is really queued`, `# R1 leaves: W1 goes first`) and `bounded_queue.py` (`# full: times out`, `# empty: times out`). Move each above its line.

### `2c/12-thread-pools-and-shutdown.md`

- **F-12-1 (medium, interview gap).** `shutdown(wait=True)` called from inside a worker task makes `t.join()` join the current thread, which raises `RuntimeError`. Not shown or tested. Exact fix: add a follow-up "What if a task calls `shutdown(wait=True)`?" with the answer "join would wait for itself; skip the current thread (`threading.current_thread()`) or reject the call" and one assert in the test.
- **F-12-2 (medium).** `DelayedScheduler._run` ends with `except Exception: pass` (line 406). This swallows task errors, which the lesson itself lists as a mistake ("Not catching exceptions" row, line ~438). Exact fix: store the exception in a list `self.errors` or return a Future from `schedule`, and assert it in the test.
- **F-12-3 (medium).** `DelayedScheduler.shutdown` runs delayed tasks at once (the test prints `('slow', 0.16)` for a task due at 0.6 s). A strict interviewer may expect "graceful = wait for due time". It is stated in a comment but not in a table. Exact fix: add a row to the graceful/immediate table: "scheduler: graceful runs pending tasks now; `cancel_pending=True` drops them; pick one and say it".
- **F-12-4 (low).** The `delayed_scheduler.py` test asserts `order[0][1] < 0.4`. It passed 10/10 and under load, but it is a wall-clock bound. Exact fix: assert only the order, drop the 0.4 bound.
- **F-12-5 (low).** `_threads` is never pruned (author notes it). With `keep_alive` the list grows with every retired worker. Fine for an interview; keep the existing shortcut note.
- **F-12-6 (low, style).** End-of-line comments in `thread_pool.py` (lines with `# items are...`, `# every thread ever started...`, `# occupies the only worker`, `# graceful: all 10 must have run`, `# worker is still busy`). Move above.
- Verified OK: `submit` closes the check/append race; task runs outside the lock; `_idle` is restored in `finally`; retire path re-checks the queue under the lock so a task arriving at the same moment is not lost.

### `2c/03-locks.md`

- **F-03-1 (high by the review rule: fairness claim without a test).** Lines 20, 125, 162, 176, 191 and Q2 call the ticket lock and the `SleepingLock` "FIFO, fair". The tests only assert counts (`1200`, `800`) and ticket numbers (`[0,1,2]`); `sleeping_lock.py` records `order` but asserts only `sorted(order) == [0,1,2,3]` (line 53 of the block). FIFO is never proved. Exact fix: force an arrival order with a handshake (thread k starts only after thread k-1 shows `len(lock._waiters) == k`), then assert acquisition order equals arrival order. Do this for `SleepingLock` and for `TicketLock` (`_ticket` value).
- **F-03-2 (low).** Line 321 says a plain lock gives no fairness. Good. Add: Python docs do not promise an order for `Lock` either (the docs say which blocked thread proceeds is not defined). Source: [threading docs, Lock objects](https://docs.python.org/3.12/library/threading.html).

### `2c/01-processes-vs-threads.md`

- **F-01-1 (medium, flaky assert).** `gil_demo.py` ends with `assert par > seq * 0.5` (line 317). Under CPU load the sequential time inflates and the assert fails: 6 of 6 copies failed in my 48-process run. In a calm run the numbers are close (0.23 s vs 0.23 s; once 0.27 s vs 0.46 s). It would also fail on a free-threaded 3.13 build. Exact fix: delete the CPU ratio assert, keep the print and the `io < 1.0` assert (that one is safe). Say in the text "do not assert timings".
- **F-01-2 (low).** Context-switch row (line 45) carries `[GUESS]`. It is a generic claim; OSTEP ch 26 does not give a number, so leave as a guess or drop the sentence. No source needed.
- **F-01-3 (low, style).** `race.py` has end-of-line comments (`# A reads 0`, `# A is "descheduled"...`, `# A writes 1...`, `# B reads 0, writes 1`). Move above.

### `2c/09-monitors-and-python-mapping.md`

- **F-09-1 (medium).** Line 157 `[GUESS: introduced as optional in 3.13; I did not open the docs for it]`. The Python docs settle it: [free-threading HOWTO](https://docs.python.org/3/howto/free-threading-python.html) says free threading is supported starting with 3.13, as a separate build with the GIL disabled, and built-in `dict`/`list`/`set` use internal locks. Exact fix: remove the `[GUESS]`, write "Python 3.13 added an optional free-threaded build (no GIL). Built-in types keep internal locks, but your read-modify-write steps are still not atomic; the docs advise using `threading.Lock`." The current sentence "Code that relies on the GIL breaks there" is too strong; use the sentence above.
- **F-09-2 (low).** Block `notify_vs_notify_all.py` comment (line 76) says `notify()` wakes "the one that waited longest" in CPython. The 3.12 docs describe `notify(n)` as waking up to `n` waiters and say not to rely on which. Exact fix: add "(an implementation detail; do not rely on it)".
- **F-09-3 (low).** `Board.wait_for` (line 84) does not keep a deadline: each wake-up restarts the full `timeout`, so repeated unrelated wake-ups extend the wait. Exact fix: compute `deadline = time.monotonic() + timeout` once, as lesson 10's Semaphore does, or note this is demo code.
- **F-09-4 (low, coverage).** The Monitors appendix sections D.4 (a race in a Hoare-based design), D.5 (how a monitor is built, urgent queue), D.7 (semaphore from a monitor) are only touched. D.7 is effectively lesson 10 Build 1. Exact fix: add 3 lines in lesson 09 section 1 mapping D.4/D.5/D.7 to the lessons that cover them.

### `2c/08-event-based-concurrency.md`

- **F-08-1 (low).** The demo imports `select` and `socket`, which are outside the rule list. It is declared in `2c/00-index.md:65`, and OSTEP ch 33 is about `select`. Keep, but also say once in lesson 08 that these classes are "allowed because the topic is I/O, not thread construction".
- **F-08-2 (low, coverage).** OSTEP 33.6 uses Unix signals to tell a process an async I/O finished, and compares polling with interrupts. Not mentioned (no "signal" in the file). Exact fix: add one row to the "why hard" table: "Completion news: poll with `aio_error` or get a signal; signals bring their own bugs."
- **F-08-3 (low, style).** `event_loop.py` lines with `self.conns = {}  # fd -> Conn` and `self.timers = []  # heap...`. Move above.

### `2c/04-lock-based-data-structures.md`, `05`, `06`, `07`, `11`, `02`

- **F-04-1 (low).** Line 441: "separate atomic-style counter under its own lock" is fine, but give the OSTEP number: the approximate counter threshold S trades accuracy for scale. Already covered at "sloppy"; no change needed beyond a link. No action required.
- **F-05-1 (medium, pack follow-up).** The pack's follow-up "mutex vs condition variable" has no direct table. Lessons 05 and 09 explain each part but never contrast them. Exact fix: add a 3-row table to lesson 05 section 1: "Lock: protects state, never sleeps long. Condition: waits until state is true, always used with a lock, releases the lock while asleep. Binary semaphore vs lock (lesson 06)".
- **F-06-1 (low).** Line 351 `[GUESS]` for the turnstile idea is a known technique. The homework file `reader-writer-nostarve.c` exists in `ostep-homework/threads-sema` (I checked the repo listing: `README.md, barrier.c, common_threads.h, fork-join.c, mutex-nostarve.c, reader-writer-nostarve.c, reader-writer.c, rendezvous.c`), but `mutex-nostarve.c` is not mentioned anywhere. Exact fix: mention `mutex-nostarve.c` next to it in lesson 06 line 351 or in lesson 03.
- **F-07-1 (low).** Bug statistics are right: I checked `threads-bugs.pdf`, which gives 105 bugs, 74 non-deadlock, 31 deadlock, 97% atomicity or order. Avoidance (Banker's algorithm) is named only as "avoidance"; add the name Banker's algorithm once (OSTEP names it) so an MCQ using the word is not a surprise.
- **F-07-2 (low).** `transfer_trylock` passes in tests but the lesson says livelock is possible; line 259 comment says add a random pause. The code does not add it. Exact fix: add `time.sleep(random.random() * 0.001)` (allowed: `random` is not a thread API) or say "demo only".
- **F-11-1 (low).** Hazard pointers and ABA in GC languages are asserted from general knowledge (log says so). Mark with `[GUESS]` or link a source. I found none in the Python docs, so keep as `[GUESS]`.
- **F-02-1 (low, coverage).** Thread exception handling in Python covers "catch and store" but not `threading.excepthook` (docs: it handles uncaught exceptions from `Thread.run`). Exact fix: one bullet in lesson 02 follow-ups: "Can you log uncaught thread errors? Set `threading.excepthook`." Source: [threading docs](https://docs.python.org/3.12/library/threading.html).
- Verified OK: ABA replay is deterministic; the two-lock queue and hand-over-hand list pass; philosophers and deadlock demos use gates and try-locks and cannot hang; `07_02` detects a cycle and passed under load.

### `00-index.md` (system-coding/lessons): structure and topic map only

- **F-I-1 (medium).** Line 47 maps "Condition variables" to lessons 05 and 09 only, and "Mutex (locks)" to 03 and 04, but the doc's "Mutex, Semaphores, Condition Variables" and the pack's "mutex vs condition variable" follow-up have no row that points to the contrast (see F-05-1). After F-05-1 is done, add the 05 anchor.
- **F-I-2 (low).** The Tier 1.5 row (parking lot) and 1.6 row (web crawler) list no lesson. Add lesson 05 and lesson 10 for 1.5 (state + condition), and lesson 12 plus 02 for 1.6 (pool, join).
- **F-I-3 (low).** The "Part 2 lesson 11 and 08, 09 as breadth" reading order sits after Part 1 and Part 3. Fine, but the "shortest path" line (68) omits lesson 09, which holds the Python mapping and the "do not rely on the GIL" rule. Add 09 to the shortest path or say why not.
- **F-I-4 (low).** The Rubrik doc item "Time-Keeping" row points to `time.monotonic` in lessons 10 and 12. Correct. Also add lesson 12 section 7 (timed wait on the earliest deadline) as the anchor.
- Link check: no typos. All 21 unresolved targets are SQ-5 files not written yet (E01, E02, M01) and I ignore them. No other lesson or OSTEP link is broken; all OSTEP PDF names match the site's own list.

### `2c/00-index.md`

- **F-X-1 (low).** Script inventory line for lesson 11 lists `cas_stack.py`, `aba.py`: matches. For lesson 12 `thread_pool.py`, `delayed_scheduler.py`: matches. OK.
- **F-X-2 (low).** Line 91 says rate limiter, token bucket and leaky bucket "are not in these lessons". That is honest, but the Rubrik doc's sample question (requests per IP over a time window) leads straight to a rate limiter follow-up. See add list A-1.

## 4. Coverage matrix

Status: full = taught with runnable code and follow-ups; merged = taught inside another file; missing = not in the pack yet.

| Source row or topic | File | Status |
|---|---|---|
| OSTEP 25 Dialogue on Concurrency | 2c/01 | merged |
| OSTEP 26 Concurrency and Threads | 2c/01, 2c/02 | full |
| OSTEP 27 Thread API | 2c/02 | full |
| OSTEP 28 Locks (TAS, CAS, LL/SC, FAA, ticket, futex, two-phase) | 2c/03, 2c/11 | full |
| OSTEP 29 Lock-based data structures | 2c/04 | full |
| OSTEP 30 Condition variables | 2c/05, 2c/10 | full |
| OSTEP 31 Semaphores (Zemaphore, rw lock, philosophers, throttle) | 2c/06, 2c/10 | full |
| OSTEP 32 Common concurrency problems | 2c/07, 2c/11 | full (Banker's name missing, F-07-1) |
| OSTEP 33 Event-based concurrency | 2c/08 | full (signals missing, F-08-2) |
| OSTEP 34 Summary dialogue | 2c/00-index, 2c/09 | merged |
| Monitors appendix and its dialogue | 2c/09 | merged (D.4, D.5 thin, F-09-4) |
| Rubrik doc: processes vs threads | 2c/01, 2c/02 | full |
| Rubrik doc: mutex | 2c/03, 2c/04 | full |
| Rubrik doc: semaphores | 2c/06, 2c/10 | full |
| Rubrik doc: condition variables | 2c/05, 2c/09 | full |
| Rubrik doc sample: requests per IP over a time window | S00 (SQ-1) | full in question file; no lesson on window counters |
| Pack theory: deadlock, starvation, races | 2c/07, 2c/10 | full |
| Pack follow-up: mutex vs condition variable | none | **missing** (F-05-1) |
| Pack follow-up: locks released in finally | 2c/03, 2c/12 | full |
| Pack follow-up: wait in while loop | 2c/05, 2c/09 | full |
| Pack follow-up: no leaked threads | 2c/12 | full |
| Pack follow-up: exception, timeout, reclaim | 2c/12 | full |
| Pack A1/A2 dependency scheduler | A01, A02 (lesson 12 section 7 for delayed) | full |
| Pack A3 search/insert/delete | A03 + 2c/10 | full |
| Pack A4 reader-writer lock | 2c/10 + A04 | full (F-10-2, F-10-3) |
| Pack A5 bounded queue and pool | 2c/05, 2c/10, 2c/12 + A05 | full |
| Pack A6 parking lot | A06 | no lesson link (F-I-2) |
| Pack A7 web crawler | A07 | no lesson link (F-I-2) |
| Pack A8 submit/block until complete | 2c/10 Future, 2c/12 + A08 | full |
| Pack A9, A10 playground, resource allocation policies | A09, A10 | lessons name FIFO only; allocation policy comparison **missing** in lessons (add A-2) |
| Pack A11, A12 pread/pwrite | 3-persistence/09 + A11, A12 | other owner |
| Pack A13 single reader many writers | A13 | full in question |
| Pack A14 atomic stack CAS | 2c/11 + A14 | full |
| Pack A15 ticket booking | A15 | question only |
| Pack A16-A18 | A16, A17, A18 | questions only |
| Pack E1/E2 debugging | 2c/07 + E01, E02 | lesson full; question files not written yet |
| Pack F4 MCQs on threads and OS | 2c MCQs + M01 | lesson MCQs full; M01 not written yet |
| Handoff: rate limiter / token bucket | none | **missing** (A-1) |
| Handoff: tests without false confidence | 2c/12 section 7b | full |
| Handoff D1-D8 drills | 2c/00-index map | full by map; D8 sleep test is shown, D6 starvation shown in 2c/10 |

## 5. GUESS and CONFIRM table

| File:line | Claim | Settled? |
|---|---|---|
| `2c/01-processes-vs-threads.md:45` | Thread context switch cost differs by OS and CPU, no numbers quoted | Fine as a guess; it quotes no number. No source needed. |
| `2c/06-semaphores.md:351` | Turnstile stops writer starvation in the semaphore rw lock | Known technique, not in OSTEP text. `reader-writer-nostarve.c` exists in `ostep-homework/threads-sema` (repo listing) but I did not read its body. Keep `[GUESS]` or read the file. |
| `2c/08-event-based-concurrency.md:253` | `epoll`/`kqueue` exist for scale | Not in the OSTEP chapter (which only names `select`/`poll`). Keep `[GUESS]` or cite the Linux man page `epoll(7)` (not opened by me). |
| `2c/09-monitors-and-python-mapping.md:157` | Free-threaded build optional in 3.13 | **Settled** by the [Python free-threading HOWTO](https://docs.python.org/3/howto/free-threading-python.html): free threading supported starting with 3.13, GIL disabled in that build. Remove the tag (F-09-1). |
| `2c/11-cas-lock-free-and-aba.md` (hazard pointers, no tag) | Hazard pointers as an ABA fix | General knowledge, unmarked. Add `[GUESS]` (F-11-1). |
| `2c/12-thread-pools-and-shutdown.md` (`shutdown(wait=False)` contract note, in brackets) | A design choice, not a fact | OK, it is labelled as a choice. |

No `[CONFIRM]` tags are present in the reviewed files. No invented URLs: every URL I checked resolves (OSTEP list matches the site list printed by the curl command; `ostep-homework/threads-sema` file names verified through the GitHub listing).

## 6. Add list

| # | File name (manifest style) | Scope (one line) | Source row or topic | Proposed owner |
|---|---|---|---|---|
| A-1 | `system-coding/example-questions/S01-token-bucket-rate-limiter` (or a section at the end of `S00-request-counter-by-ip-time-window`) | Thread-safe token bucket and leaky bucket with `time.monotonic`, single-threaded first | Handoff lesson 8; Rubrik doc sample (requests per IP over a time window) | SQ-1 (owner of S00) |
| A-2 | `system-coding/example-questions/A10-resource-allocation-facility` (add a section, not a file) | Compare FIFO, priority and shortest-job allocation policies, starvation of each, and a test | Pack A10 "explain allocation policies, implement FIFO" | SQ-2 (A10 owner) |
| A-3 | `2-concurrency/10-building-primitives-from-scratch` (add section) | Fair FIFO semaphore with a ticket queue, plus a test of order | F-10-4, pack "starvation follow-up" | SC-L2 |
| A-4 | `2-concurrency/10-building-primitives-from-scratch` (add follow-up) | Recursive read lock under writer preference deadlock, with a forced test | F-10-2 | SC-L2 |
| A-5 | `2-concurrency/12-thread-pools-and-shutdown` (add section) | Shutdown from inside a worker, submit during shutdown, daemon vs non-daemon at exit | F-12-1, pack "deadlock on shutdown" (E1) | SC-L2 |
| A-6 | `system-coding/example-questions/E02-debug-buggy-concurrent-code` (when written) | Include a pool whose `shutdown` forgets `notify_all`, and a lock held while waiting; each as a bug to find in 50 minutes | Pack E2; drills D2, D4 | SQ-5 |
| A-7 | `system-coding/example-questions/M01-os-and-threading-mcqs` (when written) | 10 MCQs; reuse lesson MCQs but fix lesson 10 Q3 first | Pack F4 | SQ-5 |
| A-8 | `2-concurrency/05-condition-variables` (add table) | Mutex vs condition variable vs binary semaphore, 3 rows | Pack follow-up "mutex vs condition variable" | SC-L2 |
| A-9 | `2-concurrency/02-threads-and-the-thread-api` (add follow-up) | `threading.excepthook`, daemon threads at exit, `join(timeout)` + `is_alive` | F-02-1 | SC-L2 |

## 7. Index rows the index owner must add or change

For `system-coding/lessons/00-index.md` (owner SC-L2). Rows for virtualization and persistence are not touched (round 3).

| Row | Change |
|---|---|
| Map table, "Condition variables" | Add anchor to the new mutex vs condition table in `2-concurrency/05-condition-variables` (A-8). |
| Map table, "Mutex (locks)" | Add `2-concurrency/09-monitors-and-python-mapping` (RLock, monitors) as a third link. |
| Pack tiers, Tier 1.5 parking lot | Add lessons `05` and `10` as the building blocks. |
| Pack tiers, Tier 1.6 web crawler | Add lessons `02` (join) and `12` (pool). |
| Pack tiers, Tier 1.1 | Add lesson `12` section 7 (timed wait) for the 2026 expiry variant. Already linked to 12; name the section. |
| New row | "Rate limiter, token bucket" to `S01-token-bucket-rate-limiter` or the S00 section (A-1). |
| New row | "Allocation policies (FIFO, priority)" to `A10-resource-allocation-facility` (A-2). |
| "Shortest path" line | Add lesson `09` or say it is skipped on purpose. |
| Note on line 56 | Rewrite so it does not speak in first person ("I (the author...)"); the rest of the file does not use that tone, and it will go stale once Parts 1 and 3 exist. |
| Rules section | Add the rule "Do not assert on timing numbers; assert on state" (see F-01-1, F-12-4). |

Skipped: I did not run the Part 1 and Part 3 links or lessons, the SQ-5 files (not written), or the algorithm files. I did not open the candidate-report links in the handoff. Risk: lesson 10's `Future` error (F-10-1) will teach a wrong rule if it is not fixed before the authors apply this review.
