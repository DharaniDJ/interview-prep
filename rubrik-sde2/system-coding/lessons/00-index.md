# System Coding lessons: index

For the Rubrik SDE2 (G6) System Coding round. All code is Python 3.12. Back to the pack start: [00-start-here](../../00-start-here.md).

The SDE2 research pack puts about **50% of prep time on System Coding**, and the round is a concurrency round: runnable, thread-safe code written from scratch, usually with built-in concurrent utilities not allowed. So the lessons are in three parts, and **Part 2 comes first**.

| Part | Folder | What it teaches | Index |
|---|---|---|---|
| 1 | Virtualization (CPU and memory) | processes, scheduling, address spaces, paging, caches, time | [1-virtualization/00-index](1-virtualization/00-index.md) |
| 2 | Concurrency | threads, locks, condition variables, semaphores, bugs, primitives, thread pools | [2-concurrency/00-index](2-concurrency/00-index.md) |
| 3 | Persistence | I/O, disks and RAID, file systems, crash safety, SSDs, integrity, file I/O at an offset, distributed file systems, security, storage framing, labs | [3-persistence/00-index](3-persistence/00-index.md) |

Source for all three: OSTEP, [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/). Practice problems: [example-questions](../example-questions/00-index.md).

## Reading order

1. **Part 2, lessons 01 to 07** (threads, locks, condition variables, semaphores, bugs). This is the base for everything.
2. **Part 2, lesson 10** (build the primitives) and **12** (thread pools). Do the matching [example questions](../example-questions/00-index.md) right away.
3. **Part 1, lessons 01 to 07** (process, scheduling, time-keeping). OS questions in the OA and the HM chat come from here.
4. **Part 1, lessons 08 to 16** (memory: address spaces, paging, swapping, Python heap and stack, caches).
5. **Part 3, lessons 01 to 09** (I/O, files, crash consistency, Python `pread` and `pwrite`). The pack lists parallel file I/O at an offset as Tier 1.
6. **Part 2, lessons 08, 09, 11** (events, monitors and Python mapping, CAS and ABA) as breadth.
7. Part 3, lessons 10 to 16 (distributed, NFS, AFS, security, storage backups) as breadth.

If the loop is soon, take only the shortest path: Part 2 lessons 01, 03, 05, 07, 09 (the Python mapping and the "do not rely on the GIL" rule), 10, 12, then questions A05, A04, A03, E01.

## Map: the Rubrik doc's System Coding topics to lessons

The Rubrik preparation doc's System Coding section lists: "Processes vs Threads, Concurrency & Synchronization (Mutex, Semaphores, Condition Variables), Memory Management (Heap, Stack, Paging, Virtual Memory, Caching) and I/O, Scheduling, Time-Keeping". It also says to read OSTEP and to implement thread-safe data structures using basic thread constructs (no libraries), with the sample question "count incoming requests grouped by IP address over a time window, then group by other attributes such as BrowserAgent".

| Topic in the doc | Lesson file(s) |
|---|---|
| Processes vs threads | [2-concurrency/01-processes-vs-threads](2-concurrency/01-processes-vs-threads.md), [1-virtualization/02-processes-and-process-api](1-virtualization/02-processes-and-process-api.md), [2-concurrency/02-threads-and-the-thread-api](2-concurrency/02-threads-and-the-thread-api.md) |
| Mutex (locks) | [2-concurrency/03-locks](2-concurrency/03-locks.md), [2-concurrency/04-lock-based-data-structures](2-concurrency/04-lock-based-data-structures.md), [2-concurrency/09-monitors-and-python-mapping](2-concurrency/09-monitors-and-python-mapping.md) (RLock, monitors) |
| Semaphores | [2-concurrency/06-semaphores](2-concurrency/06-semaphores.md), [2-concurrency/10-building-primitives-from-scratch](2-concurrency/10-building-primitives-from-scratch.md) |
| Condition variables | [2-concurrency/05-condition-variables](2-concurrency/05-condition-variables.md), including its table "Mutex vs condition variable vs binary semaphore"; [2-concurrency/09-monitors-and-python-mapping](2-concurrency/09-monitors-and-python-mapping.md) |
| Deadlock, starvation, races (theory in the pack's Tier 1 item 7) | [2-concurrency/07-concurrency-bugs-and-deadlock](2-concurrency/07-concurrency-bugs-and-deadlock.md) |
| Heap and stack | [1-virtualization/08-address-spaces-and-memory-api](1-virtualization/08-address-spaces-and-memory-api.md), [1-virtualization/15-python-memory-heap-stack-gc](1-virtualization/15-python-memory-heap-stack-gc.md), [1-virtualization/10-free-space-management](1-virtualization/10-free-space-management.md) |
| Paging | [1-virtualization/11-paging-and-tlbs](1-virtualization/11-paging-and-tlbs.md), [1-virtualization/12-advanced-page-tables](1-virtualization/12-advanced-page-tables.md) |
| Virtual memory | [1-virtualization/09-address-translation-and-segmentation](1-virtualization/09-address-translation-and-segmentation.md), [1-virtualization/13-swapping-mechanisms-and-policies](1-virtualization/13-swapping-mechanisms-and-policies.md), [1-virtualization/14-complete-vm-systems](1-virtualization/14-complete-vm-systems.md) |
| Caching | [1-virtualization/16-cpu-caches-locality-false-sharing](1-virtualization/16-cpu-caches-locality-false-sharing.md), [1-virtualization/11-paging-and-tlbs](1-virtualization/11-paging-and-tlbs.md) (TLB) |
| I/O | [3-persistence/01-io-devices](3-persistence/01-io-devices.md), [3-persistence/09-python-file-io-pread-pwrite-mmap](3-persistence/09-python-file-io-pread-pwrite-mmap.md), [2-concurrency/08-event-based-concurrency](2-concurrency/08-event-based-concurrency.md) |
| Disks, RAID | [3-persistence/02-hard-disks-and-raid](3-persistence/02-hard-disks-and-raid.md) |
| Crash safety (fsck, journaling) | [3-persistence/06-crash-consistency-fsck-journaling](3-persistence/06-crash-consistency-fsck-journaling.md) |
| Distributed file systems | [3-persistence/11-nfs](3-persistence/11-nfs.md), [3-persistence/12-afs](3-persistence/12-afs.md) |
| Security basics | [3-persistence/13-security-authentication-access-control](3-persistence/13-security-authentication-access-control.md), [3-persistence/14-cryptography-and-distributed-security](3-persistence/14-cryptography-and-distributed-security.md) |
| Backup, retention, snapshots | [3-persistence/15-storage-snapshots-backups-retention](3-persistence/15-storage-snapshots-backups-retention.md) |
| Large-file transfer and sync | [3-persistence/17-large-file-transfer-and-sync](3-persistence/17-large-file-transfer-and-sync.md) |
| Scheduling | [1-virtualization/04-cpu-scheduling-basics](1-virtualization/04-cpu-scheduling-basics.md), [1-virtualization/05-mlfq-lottery-stride](1-virtualization/05-mlfq-lottery-stride.md), [1-virtualization/06-multi-cpu-scheduling](1-virtualization/06-multi-cpu-scheduling.md) |
| Time-keeping | [1-virtualization/07-time-keeping-and-clocks](1-virtualization/07-time-keeping-and-clocks.md); in code: `time.monotonic` in [2-concurrency/10-building-primitives-from-scratch](2-concurrency/10-building-primitives-from-scratch.md) and [2-concurrency/12-thread-pools-and-shutdown](2-concurrency/12-thread-pools-and-shutdown.md); the timed wait on the earliest deadline is section 7 of lesson 12 |
| Basic OS concepts | [1-virtualization/01-what-an-os-does](1-virtualization/01-what-an-os-does.md), [1-virtualization/03-limited-direct-execution-and-context-switch](1-virtualization/03-limited-direct-execution-and-context-switch.md) |
| Thread-safe data structure sample (requests per IP over a time window) | [example-questions/S00-request-counter-by-ip-time-window](../example-questions/S00-request-counter-by-ip-time-window.md) |
| Rate limiter, token bucket (the usual follow-up to the request counter) | [example-questions/A19-rate-limiter](../example-questions/A19-rate-limiter.md); lessons [04](2-concurrency/04-lock-based-data-structures.md), [05](2-concurrency/05-condition-variables.md) |
| Allocation policies (FIFO, priority) | [example-questions/A10-resource-allocation-facility](../example-questions/A10-resource-allocation-facility.md); fair FIFO semaphore in lesson [10](2-concurrency/10-building-primitives-from-scratch.md) |
| Delayed and periodic tasks | [example-questions/A20-delayed-and-periodic-task-scheduler](../example-questions/A20-delayed-and-periodic-task-scheduler.md); lesson [12](2-concurrency/12-thread-pools-and-shutdown.md) section 7 |
| Sorted list with hand-over-hand locks | [example-questions/A21-concurrent-sorted-list-hand-over-hand](../example-questions/A21-concurrent-sorted-list-hand-over-hand.md); lesson [04](2-concurrency/04-lock-based-data-structures.md) |

Note: the Part 1 and Part 3 lesson files in these tables are written by other authors. Check that a link opens before you rely on it.

## Pack tiers and where to look

The SDE2 research pack ranks System Coding topics in tiers. This is my mapping of its Tier 1 list (from the pack, item numbers as in the pack) to this folder.

| Pack tier and item | Lesson and question files |
|---|---|
| Tier 1.1 Dependency job scheduler (DAG on your own thread pool, fail-fast; 2026 variant with retention and expiry) | [A01-dependency-job-scheduler](../example-questions/A01-dependency-job-scheduler.md), [A02-dependency-graph-with-retention](../example-questions/A02-dependency-graph-with-retention.md); lesson [12](2-concurrency/12-thread-pools-and-shutdown.md), section 7 (timed wait on the earliest deadline) for the expiry variant |
| Tier 1.2 Search, insert, delete with asymmetric exclusion | [A03-search-insert-delete-exclusion](../example-questions/A03-search-insert-delete-exclusion.md); lesson [10](2-concurrency/10-building-primitives-from-scratch.md) |
| Tier 1.3 Reader-writer lock | [A04-reader-writer-lock](../example-questions/A04-reader-writer-lock.md); lesson [10](2-concurrency/10-building-primitives-from-scratch.md) |
| Tier 1.4 Bounded queue, thread pool, shutdown, exception, timeout, thread reclaim | [A05-bounded-queue-and-thread-pool](../example-questions/A05-bounded-queue-and-thread-pool.md); lessons [05](2-concurrency/05-condition-variables.md), [12](2-concurrency/12-thread-pools-and-shutdown.md) |
| Tier 1.5 Thread-safe parking lot (car 1 spot, truck 2 consecutive) | [A06-parking-lot-car-truck](../example-questions/A06-parking-lot-car-truck.md); building blocks: lessons [05](2-concurrency/05-condition-variables.md) (state plus condition) and [10](2-concurrency/10-building-primitives-from-scratch.md) |
| Tier 1.6 Web Crawler Multithreaded | [A07-web-crawler-multithreaded](../example-questions/A07-web-crawler-multithreaded.md); lessons [02](2-concurrency/02-threads-and-the-thread-api.md) (start and join) and [12](2-concurrency/12-thread-pools-and-shutdown.md) (pool) |
| Tier 1.7 OS and concurrency theory | all of Part 2, lessons [01](2-concurrency/01-processes-vs-threads.md) to [07](2-concurrency/07-concurrency-bugs-and-deadlock.md); [M01-os-and-threading-mcqs](../example-questions/M01-os-and-threading-mcqs.md); Part 1 memory lessons |
| Tier 1.8 Parallel file I/O at an offset (`pread`, `pwrite`), file copy and sync | [A11-parallel-file-copy-pread-pwrite](../example-questions/A11-parallel-file-copy-pread-pwrite.md), [A12-file-read-write-at-offset](../example-questions/A12-file-read-write-at-offset.md); [3-persistence/09-python-file-io-pread-pwrite-mmap](3-persistence/09-python-file-io-pread-pwrite-mmap.md) |
| Tier 2 Debugging buggy multithreaded code | [E01-debug-barber-shop](../example-questions/E01-debug-barber-shop.md), [E02-debug-buggy-concurrent-code](../example-questions/E02-debug-buggy-concurrent-code.md); lesson [07](2-concurrency/07-concurrency-bugs-and-deadlock.md) |
| Tier 2 In-memory file system LLD | [D02-in-memory-file-system](../example-questions/D02-in-memory-file-system.md); [3-persistence/04-file-system-implementation](3-persistence/04-file-system-implementation.md) |
| Tier 3 breadth: Snapshot Array, Design Memory Allocator, Design Circular Queue and others | [A17-snapshot-map](../example-questions/A17-snapshot-map.md), [A18-thread-safe-memory-allocator](../example-questions/A18-thread-safe-memory-allocator.md), [A16-two-queues-one-array](../example-questions/A16-two-queues-one-array.md); algorithm side in [algorithm-coding/lessons/00-index](../../algorithm-coding/lessons/00-index.md) |

How to read the tiers: **Tier 1 first** (prepare these before anything else), **Tier 2 very likely**, **Tier 3 breadth only** (a quick pass for coverage). Time split from the pack: about 50% System Coding, then debugging, then algorithms and OA, then design and the project deep dive, weighted by level.

## Rules for all code in System Coding lessons

- Python 3.12. Build from `threading.Thread`, `Lock`, `Condition`, plain containers, `deque`, `heapq`, `time.monotonic`, and `os` file calls.
- Never use `queue`, `concurrent.futures`, `Semaphore`, `Event`, `Barrier`, `Timer`, `multiprocessing` in answers. Build what you need. **Ask the interviewer which classes are allowed.**
- Solve single-threaded first, then make it thread-safe. Say what each lock guards. Wait in a `while` loop. Release with `with`. Join every thread.
- The GIL does not make multi-step updates atomic.
- Do not assert on timing numbers in tests. Assert on state and behaviour; print timings if you want to see them.
