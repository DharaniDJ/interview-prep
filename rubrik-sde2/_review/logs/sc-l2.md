# Log: SC-L2 (concurrency lessons and lessons index)

Written last. Author: SC-L2. Date: 2026-12-07.

## Files written (under R/system-coding/lessons/)

- `00-index.md`
- `2-concurrency/00-index.md`, `01-processes-vs-threads.md`, `02-threads-and-the-thread-api.md`, `03-locks.md`, `04-lock-based-data-structures.md`, `05-condition-variables.md`, `06-semaphores.md`, `07-concurrency-bugs-and-deadlock.md`, `08-event-based-concurrency.md`, `09-monitors-and-python-mapping.md`, `10-building-primitives-from-scratch.md`, `11-cas-lock-free-and-aba.md`, `12-thread-pools-and-shutdown.md`
- This log.

Method: scripts were written and tested in my scratch dir, then a build script pasted each script and its **real output** into the lesson ("Test run" blocks). No git commands were used. No subagents.

## Scripts: pass or fail

Every script ran under `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>` with Python 3.12.9. The lesson output blocks come from the final build run. After that, I ran every script 3 more times (4 passes in total each) to look for flaky results.

| Script (lesson/file) | Final build run |
|---|---|
| `01/fork_isolation.py` | PASS (exit 0) |
| `01/gil_demo.py` | PASS (exit 0) |
| `01/race.py` | PASS (exit 0) |
| `02/create_join.py` | PASS (exit 0) |
| `02/join_with_cv.py` | PASS (exit 0) |
| `02/thread_errors.py` | PASS (exit 0) |
| `03/account_lock.py` | PASS (exit 0) |
| `03/sleeping_lock.py` | PASS (exit 0) |
| `03/spin_and_ticket.py` | PASS (exit 0) |
| `04/counters.py` | PASS (exit 0) |
| `04/linked_list.py` | PASS (exit 0) |
| `04/queues_and_hash.py` | PASS (exit 0) |
| `05/bounded_buffer.py` | PASS (exit 0) |
| `05/covering_allocator.py` | PASS (exit 0) |
| `06/philosophers.py` | PASS (exit 0) |
| `06/sem_uses.py` | PASS (exit 0) |
| `07/bugs.py` | PASS (exit 0) |
| `07/deadlock.py` | PASS (exit 0) |
| `08/event_loop.py` | PASS (exit 0) |
| `09/gil_not_atomic.py` | PASS (exit 0) |
| `09/monitor.py` | PASS (exit 0) |
| `09/notify_vs_notify_all.py` | PASS (exit 0) |
| `09/rlock_reentry.py` | PASS (exit 0) |
| `10/barrier.py` | PASS (exit 0) |
| `10/bounded_queue.py` | PASS (exit 0) |
| `10/event_latch.py` | PASS (exit 0) |
| `10/future.py` | PASS (exit 0) |
| `10/rwlock.py` | PASS (exit 0) |
| `10/semaphore.py` | PASS (exit 0) |
| `11/aba.py` | PASS (exit 0) |
| `11/cas_stack.py` | PASS (exit 0) |
| `12/delayed_scheduler.py` | PASS (exit 0) |
| `12/thread_pool.py` | PASS (exit 0) |

Total: 33 scripts, all PASS on the build run; flake check: 33 scripts x 3 extra runs = 99 runs, 0 failures.

Failures seen while writing (all fixed before the final runs, listed so the lessons stay honest):
- `05/covering_allocator.py`: first version asked for 105 bytes from a 100-byte budget, so one thread waited forever (alarm killed it). Budget changed to 120. A later flaky assert (`release(10)` let two 5-byte waiters run) was fixed by releasing 4 first.
- `06/philosophers.py` and `07/deadlock.py`: first versions let a timed-out thread release its first lock and free a neighbour, so the assert saw a mix. Fixed with a second gate (nobody lets go until all have tried) and a one-shot non-blocking try.
- `09/notify_vs_notify_all.py`: `wait_for` returned True for the unwoken waiter because it re-checks the predicate after the timeout. Rewrote with plain `wait`, which reports whether it was woken.
- `12/thread_pool.py`: `shutdown(cancel_pending=True)` raced with the first task being picked up. The test now waits for a started-Future handshake.
- A shell command that pasted three long scripts in one heredoc was blocked by a host safety rule (a false match on ssh text). I wrote the files with the file tool instead. Nothing ran from that blocked call.

Weak checks, named in the lessons: `10/rwlock.py` has one "still empty after sleep(0.05)" check that could pass for the wrong reason; the strong checks are the final order and the stress run. `01/race.py` stress run only asserts `<= expected`, because a lost update is likely but not guaranteed; the scripted schedule is the deterministic proof.

## Sources read (every link)

OSTEP pages, downloaded as PDF with curl and text-extracted with PDFKit, then read (read means I searched and read the passages I cite; I did not read every page of every chapter line by line):

- https://pages.cs.wisc.edu/~remzi/OSTEP/ (link list via the curl+grep command)
- ch 25: https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-concurrency.pdf
- ch 26: https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf
- ch 27: https://pages.cs.wisc.edu/~remzi/OSTEP/threads-api.pdf
- ch 28: https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf
- ch 29: https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks-usage.pdf
- ch 30: https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf
- ch 31: https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf
- ch 32: https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf
- ch 33: https://pages.cs.wisc.edu/~remzi/OSTEP/threads-events.pdf
- ch 34: https://pages.cs.wisc.edu/~remzi/OSTEP/threads-dialogue.pdf
- Monitors appendix dialogue: https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-monitors.pdf
- Monitors appendix: https://pages.cs.wisc.edu/~remzi/OSTEP/threads-monitors.pdf

Code and simulators:
- ostep-code folder listings via the GitHub API for threads-intro, threads-api, threads-locks, threads-cv, threads-sema, threads-bugs, threads-events (the last returned nothing: no folder). Files opened and read: `threads-locks/compare-and-swap.c`, `threads-sema/zemaphore.c`, `threads-sema/rwlock.c`, `threads-sema/dining_philosophers_no_deadlock.c`, `threads-cv/pc.c` and `pc_single_cv.c` (first 40 lines), `threads-bugs/deadlock.c`. Other code files were listed by name only, not read.
- ostep-homework folder listings for the same chapters. README read: `threads-cv` (first 40 lines) and `threads-sema` (first 60 lines, the overview only). I did not run the C simulators or the x86 simulator (`x86.py`); I only name them.

Other sources:
- https://docs.python.org/3.12/library/threading.html (Condition, notify, wait, GIL note, RLock)
- https://docs.python.org/3.12/glossary.html (global interpreter lock)
- The Rubrik interview doc (PDF, extracted), the SDE2 research pack (PDF, extracted), the Python handoff `.md` (read the prerequisites, the 12 lessons, the reference patterns and the 8 drills), and `00-ai-rules.md` (read sections 3, 4, 10, 11).

All URLs that appear in the lessons (HTTP status checked with curl):
- https://deadlockempire.github.io/ (HTTP 200 when checked)
- https://docs.python.org/3.12/glossary.html (HTTP 200 when checked)
- https://docs.python.org/3.12/library/threading.html (HTTP 200 when checked)
- https://github.com/remzi-arpacidusseau/ostep-code (HTTP 200 when checked)
- https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-api (HTTP 200 when checked)
- https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-bugs (HTTP 200 when checked)
- https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-cv (HTTP 200 when checked)
- https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-intro (HTTP 200 when checked)
- https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-locks (HTTP 200 when checked)
- https://github.com/remzi-arpacidusseau/ostep-code/tree/master/threads-sema (HTTP 200 when checked)
- https://github.com/remzi-arpacidusseau/ostep-homework (HTTP 200 when checked)
- https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-api (HTTP 200 when checked)
- https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-bugs (HTTP 200 when checked)
- https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-cv (HTTP 200 when checked)
- https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-intro (HTTP 200 when checked)
- https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-locks (HTTP 200 when checked)
- https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-sema (HTTP 200 when checked)
- https://pages.cs.wisc.edu/~remzi/OSTEP/ (HTTP 200 when checked)
- https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-concurrency.pdf (HTTP 200 when checked)
- https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-monitors.pdf (HTTP 200 when checked)
- https://pages.cs.wisc.edu/~remzi/OSTEP/threads-api.pdf (HTTP 200 when checked)
- https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf (HTTP 200 when checked)
- https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf (HTTP 200 when checked)
- https://pages.cs.wisc.edu/~remzi/OSTEP/threads-dialogue.pdf (HTTP 200 when checked)
- https://pages.cs.wisc.edu/~remzi/OSTEP/threads-events.pdf (HTTP 200 when checked)
- https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf (HTTP 200 when checked)
- https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks-usage.pdf (HTTP 200 when checked)
- https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf (HTTP 200 when checked)
- https://pages.cs.wisc.edu/~remzi/OSTEP/threads-monitors.pdf (HTTP 200 when checked)
- https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf (HTTP 200 when checked)

## Guesses and unchecked items (marked in the lessons)

- Java and POSIX table rows in lesson 09 are marked with a star: general knowledge, not from my sources.
- Free-threaded CPython: marked [GUESS] in lesson 09; docs not opened.
- `epoll`/`kqueue` remark in lesson 08: marked [GUESS].
- "CPython notify wakes the longest waiter": seen in my run, not promised by the docs; stated that way.
- Context-switch cost row in lesson 01: marked [GUESS] (no numbers quoted).
- Standard definitions of lock-free and wait-free, and the ABA trace: standard ideas, not taken from the OSTEP pages (flagged in lesson 11).
- Turnstile idea for reader-writer starvation in lesson 06: marked [GUESS: standard technique].
- No LeetCode numbers were printed.

## Skipped or not done

- The OSTEP C simulators and C code were not compiled or run (Python only, as asked).
- Rate limiter, token bucket, parking allocator and circular buffer lessons from the handoff (its lessons 8 and 9) are not lessons here. They are linked to the question files and noted in `2-concurrency/00-index.md`.
- The OA-style MCQs are my own, written from the lesson content. They are not copied from any real OA.
- Part 1 and Part 3 lesson files and all question files and the `00-start-here` file belong to other authors. I linked them by manifest name and did not check that they exist; links to my own files were checked and none is broken.
- Relative links to other authors' files assume this folder layout: lessons/2-concurrency -> ../../example-questions, ../../../behavioral.
- Interview-doc mentions of Java were overridden by the instruction to use Python only.
- Risk: the two threading demos that depend on timing (`gil_demo.py` speed shapes, `notify_vs_notify_all.py` 0.5 s timeouts) could fail on a very slow or very busy machine; they passed 4 of 4 runs here.
