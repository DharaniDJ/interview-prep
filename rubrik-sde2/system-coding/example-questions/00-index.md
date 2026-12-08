# System coding example questions: index

Home of every System Coding practice question for the Rubrik SDE2 (G6) loop. Every solution is Python 3.12, built from `threading.Thread`, `Lock` and `Condition`, with real test output.

Back to [start here](../../00-start-here.md). Lessons: [concurrency lessons](../lessons/2-concurrency/00-index.md), [all system coding lessons](../lessons/00-index.md).

## How to read the columns

| Column | Meaning |
|---|---|
| ID | The pack's row id (A1 is written A01 here). S00 is the sample in Rubrik's own doc. D, E, M ids follow the pack's design (D), debugging (E) and MCQ (M, from the OA row F4) groups |
| Difficulty | As reported in the SDE2 research pack, section 4 (A rows). "Not rated" is the pack's word. "n/a" means the pack gives no difficulty for that item |
| Tier | From the pack's section 3. "Tier 1 (n)" means item n in its Tier 1 list. "Tier 2" means the pack's Tier 2 list names it. "not tiered" means the pack's tier lists do not name it |
| Owner | Which author wrote the file (SQ-1 to SQ-5, or a later author for rows added in review). Every file in the table is on disk |

## All questions

| ID | Title | Family | Difficulty (pack) | Tier (pack) | Owner | File |
|---|---|---|---|---|---|---|
| S00 | Request counter by IP over a time window | Counters, time windows | n/a (Rubrik doc sample) | not tiered | SQ-1 | [S00](S00-request-counter-by-ip-time-window.md) |
| A01 | Dependency job scheduler (supplied `get_next_jobs`, then in-degree, then dynamic submit) | Schedulers | Hard | Tier 1 (1) | SQ-1 | [A01](A01-dependency-job-scheduler.md) |
| A02 | Dependency graph with per-backup retention (also restore plan, expiry in a chain, tiered retention) | Schedulers, graphs | Hard (2026 variant) | Tier 1 (1) | SQ-1 | [A02](A02-dependency-graph-with-retention.md) |
| A03 | Search / insert / delete with asymmetric exclusion (also FairGate, the fair version with no starvation; see also A21) | Locks, starvation | Hard (starvation follow-up) | Tier 1 (2) | SQ-2 | [A03](A03-search-insert-delete-exclusion.md) |
| A04 | Reader-writer lock (also write-to-read downgrade) | Locks, starvation | Hard | Tier 1 (3) | SQ-2 | [A04](A04-reader-writer-lock.md) |
| A05 | Bounded queue and thread pool | Queues, pools | Hard (exception, timeout, reclaim follow-ups) | Tier 1 (4) | SQ-3 | [A05](A05-bounded-queue-and-thread-pool.md) |
| A06 | Parking lot (car 1 spot, truck 2 spots; also pack D1) | Resource allocation | Hard | Tier 1 (5) | SQ-3 | [A06](A06-parking-lot-car-truck.md) |
| A07 | Web crawler, multithreaded | Pools, graph walk | Medium | Tier 1 (6) | SQ-3 | [A07](A07-web-crawler-multithreaded.md) |
| A08 | submitWork and blockUntilComplete | Workers | Medium-hard | not tiered | SQ-1 | [A08](A08-submit-work-block-until-complete.md) |
| A09 | Shared playground, one team at a time | Fairness | Hard | not tiered | SQ-2 | [A09](A09-shared-playground-one-team.md) |
| A10 | Resource allocation facility (max 3, one group) | Fairness, policies | Medium-hard | not tiered | SQ-2 | [A10](A10-resource-allocation-facility.md) |
| A11 | Parallel file copy with pread / pwrite | File I/O | Medium | Tier 1 (8) | SQ-4 | [A11](A11-parallel-file-copy-pread-pwrite.md) |
| A12 | File read / write at an offset | File I/O | Not rated | Tier 1 (8) | SQ-4 | [A12](A12-file-read-write-at-offset.md) |
| A13 | Single reader, many writers pipeline (also the ordered sink) | Pipelines | Not rated | not tiered (practice sequence step 2 names a single-reader/multi-writer pipeline) | SQ-2 | [A13](A13-single-reader-many-writers-pipeline.md) |
| A14 | Atomic stack with compare-and-swap | Lock-free | Medium-hard | not tiered | SQ-3 | [A14](A14-atomic-stack-cas.md) |
| A15 | Ticket booking | Booking, consistency | Hard | not tiered | SQ-3 | [A15](A15-ticket-booking.md) |
| A16 | Two queues in one array (also pack D3, circular buffer; T10 links here) | Data structures | Not rated | not tiered | SQ-4 | [A16](A16-two-queues-one-array.md) |
| A17 | Snapshot map (also pack D8, snapshot and rollback) | Data structures | Not rated (pack note: version list + binary search; secondary source) | not tiered (in week 2 of the plan) | SQ-4 | [A17](A17-snapshot-map.md) |
| A18 | Thread-safe memory allocator | Allocation | Hard | not tiered | SQ-4 | [A18](A18-thread-safe-memory-allocator.md) |
| D02 | In-memory file system (pack id D2) | File system design | n/a (pack gives none) | Tier 2 | SQ-4 | [D02](D02-in-memory-file-system.md) |
| E01 | Debug: barber shop | Debugging | n/a (pack: about 170-180 lines of buggy code; my drill: 165 lines buggy, 169 fixed, 7 bugs) | Tier 2 (debugging) | SQ-5 | [E01](E01-debug-barber-shop.md) |
| E02 | Debug: buggy concurrent code | Debugging | n/a (pack: 50 minutes to a running fix; my drill: 226 lines buggy, 234 fixed, 6 bugs) | Tier 2 (debugging) | SQ-5 | [E02](E02-debug-buggy-concurrent-code.md) |
| E03 | Debug: deadlock between two locks | Debugging | n/a (pack E2 story: the deadlock was fixed, then the code did not compile; my drill: 80 lines buggy, 1 bug, 15 minutes) | Tier 2 (debugging) | added in review | [E03](E03-debug-deadlock-two-locks.md) |
| M01 | OS and threading MCQs (49 numbered questions; Q27 has two parts) | Theory | n/a (pack: 10 MCQs in the experienced OA) | Tier 1 (7) | SQ-5 | [M01](M01-os-and-threading-mcqs.md) |
| A19 | Rate limiter (token bucket, sliding window) | Counters, time windows | n/a, added in review | not tiered | new author (added in review) | [A19](A19-rate-limiter.md) |
| A20 | Delayed and periodic task scheduler | Schedulers | n/a, added in review | not tiered | new author (added in review) | [A20](A20-delayed-and-periodic-task-scheduler.md) |
| A21 | Concurrent sorted list, hand-over-hand locking | Locks, linked lists | n/a, added in review | not tiered | new author (added in review) | [A21](A21-concurrent-sorted-list-hand-over-hand.md) |

Pack tier list, for checking: Tier 1 items are (1) dependency job scheduler, (2) search/insert/delete, (3) reader-writer lock, (4) bounded queue + thread pool + shutdown, (5) parking lot, (6) web crawler LC 1242, (7) OS and concurrency theory, (8) parallel file I/O with pread/pwrite. Tier 2 lists the debugging round and "Linux-like or in-memory file system LLD". "Not tiered" only means the pack does not list it. It does not mean "will not be asked".

Pack ids that live in another file: D1 = A06, D3 = A16, D8 = A17. Rows E03 and A19 to A21 were added in review.

Difficulty cells for A9 to A18 were checked against the PDF page, row by row (the plain text export scrambles the difficulty column): A14 Medium-hard, A15 Hard, A18 Hard.

The family column is my own label. Difficulty and tier come from the pack. The pack's difficulty text is laid out in a table that is hard to read in text form; I read the A rows from the page layout, and A1 to A18 match what is in the table above.

## Practice order (my suggestion)

This order follows the pack's 4-week plan (week 1: bounded queue + pool, reader-writer lock, search/insert/delete, dependency scheduler, a debugging drill; week 2: dependency graph with retention, parking lot, web crawler, parallel file copy, snapshot map, theory). I put the small ones first and the not-tiered ones last. The order is my choice, not the pack's.

| Step | Question | Why now |
|---|---|---|
| 1 | M01 OS and threading MCQs | Fast theory warm-up. Read it with the [concurrency lessons](../lessons/2-concurrency/00-index.md) |
| 2 | A08 submit and block | Smallest queue + Condition + counter. Teaches "decrement after finish" and two Conditions on one lock. Not tiered in the pack; it comes early because it is the thread pool in small form |
| 3 | A20 delayed and periodic scheduler | A heap and a timed wait. Builds on the A08 idea |
| 4 | A05 bounded queue and pool | The building block under many other questions. The pack calls it the most-named prompt |
| 5 | A04 reader-writer lock | Tier 1. A primitive inside A03 |
| 6 | A03 search / insert / delete | Uses the A04 idea with exact exclusion rules |
| 7 | A21 concurrent sorted list, hand-over-hand | Per-node locks. Comes after A03 |
| 8 | A01 dependency scheduler | Pool + graph. Needs the A05 and A08 ideas |
| 9 | S00 request counter | Rubrik's own sample. Locks + time windows. Short |
| 10 | A19 rate limiter | Same window ideas as S00, with a limit |
| 11 | A02 dependency graph with retention | The 2026 variant. Needs A01 |
| 12 | E03, then E02, then E01 debugging | The pack lists a debugging round in some loops. E03 is a 15-minute warm-up (one deadlock). E02 and E01 use a 50-minute timer |
| 13 | A06 parking lot, A07 web crawler | Tier 1 items 5 and 6 |
| 14 | A11, A12 file I/O with pread / pwrite | Tier 1 item 8 |
| 15 | A17 snapshot map, A13 pipeline, D02 file system | Week 2 of the plan, practice sequence, and Tier 2 |
| 16 | A09, A10, A14, A15, A16, A18 | Not tiered. Do them if time remains. A09 and A10 reuse the A03 and A04 ideas, and the A09 `_Ticket` idea (one small object per waiter, so `deque.remove` matches by identity, not `==`) |

Time split from the pack: about half of prep time goes to System Coding. If the loop is soon, do steps 2 to 11 first.

## Rules that apply to every file

1. Solve single-threaded first, then make it thread-safe. The pack names this as the expected shape.
2. Say what each lock guards. Wait in a `while` loop (or `wait_for`). Release with `with` or `try/finally`. Join every thread.
3. The GIL does not make multi-step updates atomic. `x += 1` and check-then-act still need a lock.
4. Ask the interviewer which classes are allowed. Rubrik's own doc says libraries are not allowed and you should use the basic thread constructs. These files use only `threading.Thread`, `Lock`, `Condition`, plain containers, `deque`, `heapq`, `time.monotonic`, and `os` file calls where files are involved.
5. Every code block is a full script with asserts. Run it with `perl -e 'alarm shift; exec @ARGV' 60 python3 file.py` so a deadlock cannot hang you.
