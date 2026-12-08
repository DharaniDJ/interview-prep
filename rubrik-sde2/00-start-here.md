# Start here: Rubrik SDE2 (G6) interview prep

You have a Rubrik SDE2 (G6) loop. This file tells you what the loop looks like, what to do and not do, how to use each folder, and in what order to study.

## 1. The five index files

| Folder | Index | What it holds |
|---|---|---|
| System coding lessons (OS, concurrency, persistence, distribution, security, backups) | [system-coding/lessons/00-index](system-coding/lessons/00-index.md) | The teaching notes, in Python 3.12. Read in order. |
| System coding example questions | [system-coding/example-questions/00-index](system-coding/example-questions/00-index.md) | Runnable solutions: brute force, thought process, better approach, tests. |
| Algorithm coding lessons | [algorithm-coding/lessons/00-index](algorithm-coding/lessons/00-index.md) | Data structures and algorithms, 23 short lessons. |
| Algorithm coding example questions | [algorithm-coding/example-questions/00-index](algorithm-coding/example-questions/00-index.md) | Reported and OA-style problems with solutions. |
| Behavioral and culture | [behavioral/00-index](behavioral/00-index.md) | 34 question files (28 core and 6 extra) with STAR answers, a story map and the full [CONFIRM] list. |

Your own rules file: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/00-ai-rules.md`. Python 3.12 replaces its Java line for this prep.

## 2. What the loop looks like

Sources: the Rubrik interview doc and the SDE2 research pack, both your own files. **No official process is published.** The pack says every account is candidate-reported, and the order and number of rounds vary. Confirm your exact loop and level with your recruiter.

### From the Rubrik doc (your loop)

| Round | What the doc says |
|---|---|
| System coding | OS and systems concepts. Processes vs threads, mutex, semaphores, condition variables, memory management, I/O, scheduling, time-keeping. Read OSTEP. Write thread-safe data structures. **Use of libraries is not allowed**: use basic thread constructs. Sample: count requests by IP address over a time window, then also group by browser agent. |
| Algo coding | Data structures and algorithms. Sorting and searching, hash tables, graphs and trees (DFS, BFS, Dijkstra, A*, Trie), dynamic programming, recursion, bit manipulation, math. Practice medium and hard problems. Solve in 30 to 45 minutes. State assumptions. Sample: insert a node in a left-complete binary tree ([S00](algorithm-coding/example-questions/S00-insert-left-complete-binary-tree.md)). |
| Culture | The doc links to Rubrik's core values and company pages. It has no culture text of its own. See [behavioral/02-why-rubrik](behavioral/02-why-rubrik.md). |
| Resume and project deep dive | Explain your projects in detail: architecture, trade-offs, challenges, RCA, data, learning. If you claim multithreading or distributed systems, expect deep questions. See [behavioral/04](behavioral/04-walk-me-through-your-project.md) and [behavioral/22](behavioral/22-your-multithreading-experience.md). |
| System design | The Rubrik doc lists it and marks it "for senior engineers only". **It is not in this pack.** The research pack lists HLD in the G6 shape (its section 10) and in weeks 3 and 4. Ask the recruiter in the first call. Until then, do one light pass of the pack's section 6 prompts. |

### From the research pack (what candidates report)

- A typical loop has 5 to 6 interviews (4 to 7 reported) over about 2 to 8 weeks.
- Steps: recruiter screen, sometimes an online assessment, one or two System Coding rounds, one DSA round, sometimes a debugging round, a hiring-manager deep dive of 40+ minutes on one project.
- The pack calls it "a concurrency loop". About 50% of prep time should go to System Coding.
- Code must compile and run. The expected shape is: single-threaded first, then thread-safe.
- Reported rejection reasons: stalling on the thread-safe step, a debugging round left not running, shallow project depth, and a manager veto.

## 3. Dos and Don'ts (from the Rubrik doc)

### Dos

1. Log in a few minutes early. Tell the recruiter in advance if you cannot attend.
2. Test your internet, camera, microphone and any software ahead of time.
3. Keep your video on and share your screen throughout.
4. Say it if you have seen the exact problem before. Integrity matters.
5. Listen. Use the interviewer's hints. Speak clear cues.
6. Use STAR (Situation, Task, Action, Result) for behavioral questions. These files add "Lessons learned" at the end.
7. It is okay to make mistakes. Show how you handle them.

### Don'ts

1. Do not rush to code. Understand the problem, validate with test cases, and make sure the code runs.
2. Do not hesitate to ask questions. The problem is often vague on purpose.
3. **Do not use AI tools, web solutions or online libraries during the interview.** The doc says tools monitor for this, and a violation means permanent disqualification.
4. Do not be passive. Talk through your approach.
5. Do not stick to one solution. Stay open when the interviewer guides you.

## 4. The loop for you, step by step (a working routine)

1. **Understand**: repeat the problem. Ask about inputs, limits and which classes you may use. For thread code, ask: "May I use `queue`, `concurrent.futures` or `threading.Semaphore`, or only `Thread`, `Lock` and `Condition`?" Assume only the basic ones are allowed.
2. **Examples**: write one normal case and one edge case.
3. **Brute force**: say the simple way and its cost.
4. **Better approach**: say why it is better. State the invariant: what each lock guards.
5. **Code**: single-threaded first. Then add the lock. Wait in a `while` loop. Release with `with`.
6. **Test**: run the examples out loud. Add a thread test and a shutdown test.
7. **Say the complexity** and the limits. The GIL does not make multi-step updates atomic.

## 5. How to use each folder

| Folder | How to use it |
|---|---|
| `system-coding/lessons/` | Read the lessons in order: 1-virtualization (CPU, memory), 2-concurrency (the center of the loop), 3-persistence (files, disks, crash safety, distribution, security, backups). Run each code block. Say the "Say it like this" script out loud. |
| `system-coding/example-questions/` | One problem lives in one file. First read the question, then try yourself for 30 minutes, then read the thought process and the better approach. Re-do the problem from memory. |
| `algorithm-coding/lessons/` | Read 01 first (how to solve in the interview), then the topic lessons. They link to problem files instead of repeating the solutions. |
| `algorithm-coding/example-questions/` | Timed practice. 30 to 45 minutes each. State assumptions, complexity and edge cases. |
| `behavioral/` | Read [00-index](behavioral/00-index.md) first. Files 29 to 34 are the extra files (distributed systems, hardest bug, backup deep dive, recruiter call, quality habits, AI tools and integrity). Say each 30-second version, then the 2-minute version. Confirm every [CONFIRM] item with your own memory before the interview. |

## 6. Study order

The pack's priority tiers are mapped to files in this folder.

### Tier 1: prepare first

| # | Topic (pack) | Files |
|---|---|---|
| 1 | Dependency job scheduler, with the dependency-graph and retention variant | [A01](system-coding/example-questions/A01-dependency-job-scheduler.md), [A02](system-coding/example-questions/A02-dependency-graph-with-retention.md) |
| 2 | Search / insert / delete with exclusion | [A03](system-coding/example-questions/A03-search-insert-delete-exclusion.md) |
| 3 | Reader-writer lock | [A04](system-coding/example-questions/A04-reader-writer-lock.md), plus [locks](system-coding/lessons/2-concurrency/03-locks.md), [condition variables](system-coding/lessons/2-concurrency/05-condition-variables.md) |
| 4 | Bounded queue, thread pool, shutdown | [A05](system-coding/example-questions/A05-bounded-queue-and-thread-pool.md), [thread pools and shutdown](system-coding/lessons/2-concurrency/12-thread-pools-and-shutdown.md) |
| 5 | Thread-safe parking lot | [A06](system-coding/example-questions/A06-parking-lot-car-truck.md) |
| 6 | Web crawler, multithreaded | [A07](system-coding/example-questions/A07-web-crawler-multithreaded.md) |
| 7 | OS and concurrency theory | [concurrency lessons](system-coding/lessons/2-concurrency/00-index.md), [virtualization lessons](system-coding/lessons/1-virtualization/00-index.md), [MCQs M01](system-coding/example-questions/M01-os-and-threading-mcqs.md) |
| 8 | Parallel file I/O at an offset | [A11](system-coding/example-questions/A11-parallel-file-copy-pread-pwrite.md), [A12](system-coding/example-questions/A12-file-read-write-at-offset.md), [Python file I/O](system-coding/lessons/3-persistence/09-python-file-io-pread-pwrite-mmap.md) |
| Warm-up | The doc's sample question: request counter by IP in a time window | [S00](system-coding/example-questions/S00-request-counter-by-ip-time-window.md) |

### Tier 2: very likely

| Topic (pack) | Files |
|---|---|
| Minimum absolute difference in a stream | [B02](algorithm-coding/example-questions/B02-min-abs-difference-last-k-stream.md) |
| Debugging buggy multithreaded code | [E01](system-coding/example-questions/E01-debug-barber-shop.md), [E02](system-coding/example-questions/E02-debug-buggy-concurrent-code.md), [E03](system-coding/example-questions/E03-debug-deadlock-two-locks.md) |
| In-memory file system, LLD | [D02](system-coding/example-questions/D02-in-memory-file-system.md) |
| Segment-tree range updates | [B03](algorithm-coding/example-questions/B03-range-module-segment-tree.md), [lesson 22](algorithm-coding/lessons/22-segment-tree-and-fenwick-tree.md) |
| Interval merge and line sweep | [B16](algorithm-coding/example-questions/B16-interval-merge-line-sweep.md), [lesson 21](algorithm-coding/lessons/21-greedy-intervals-and-line-sweep.md) |
| Count lattice points in circles | [B01](algorithm-coding/example-questions/B01-count-lattice-points-in-circles.md) |
| DP on strings, OA patterns | [B11](algorithm-coding/example-questions/B11-unnamed-oa-patterns.md), [lesson 20](algorithm-coding/lessons/20-dynamic-programming.md) |
| Hash map plus binary search | [A17 snapshot map](system-coding/example-questions/A17-snapshot-map.md), [B18](algorithm-coding/example-questions/B18-snapshot-array.md) |
| HLD: unique ID generator, large file transfer, message queue, crash-prone VMs | **Not in this pack.** These are System Design topics, which the Rubrik doc marks "for senior engineers only". Read the pack's section 6 lightly if your recruiter confirms a design round. |

### Extra practice (files the pack's tiers do not rate)

| Topic | Files |
|---|---|
| Rate limiter, delayed and periodic tasks, per-node locks | [A19](system-coding/example-questions/A19-rate-limiter.md), [A20](system-coding/example-questions/A20-delayed-and-periodic-task-scheduler.md), [A21](system-coding/example-questions/A21-concurrent-sorted-list-hand-over-hand.md) |
| The Rubrik doc's named Algo topics: Dijkstra, A*, trie, BFS and DFS, sorting, hash table, bit manipulation | [G01](algorithm-coding/example-questions/G01-dijkstra-shortest-path.md), [G02](algorithm-coding/example-questions/G02-a-star-grid-pathfinding.md), [G03](algorithm-coding/example-questions/G03-trie-prefix-search.md), [G04](algorithm-coding/example-questions/G04-bfs-dfs-grid-and-graph.md), [G05](algorithm-coding/example-questions/G05-quicksort-mergesort-from-scratch.md), [G06](algorithm-coding/example-questions/G06-hash-table-from-scratch.md), [G07](algorithm-coding/example-questions/G07-bit-manipulation-classics.md) |

### Tier 3: breadth only

[T01 to T10](algorithm-coding/example-questions/00-index.md) (enemy battles, Candy Crush, random pick with weight, 3Sum and 4Sum, task scheduler, scramble string, remove invalid parentheses, smallest string with swaps, memory allocator, circular queue), plus [B09 paint fence](algorithm-coding/example-questions/B09-paint-fence.md), [B10 LRU cache](algorithm-coding/example-questions/B10-lru-cache.md), [B15 stamping the grid](algorithm-coding/example-questions/B15-stamping-the-grid.md). The pack says only a few of these were backed by a candidate report, so treat the rest as pattern practice.

## 7. Four-week plan

Compress weeks 1 and 2 if your loop is sooner. Add a mock week if it is later. Every day: runnable code from scratch, locks released with `with`, waiting in a `while` loop, no leaked threads.

| Week | Focus | Do this |
|---|---|---|
| 1 | System coding foundations | Read [concurrency lessons](system-coding/lessons/2-concurrency/00-index.md) 01 to 07, 10 and 12. Build and re-build [A05](system-coding/example-questions/A05-bounded-queue-and-thread-pool.md), [A04](system-coding/example-questions/A04-reader-writer-lock.md), [A03](system-coding/example-questions/A03-search-insert-delete-exclusion.md), then [A01](system-coding/example-questions/A01-dependency-job-scheduler.md) (single-threaded first, then thread-safe). One debugging drill: [E01](system-coding/example-questions/E01-debug-barber-shop.md). One timed mock. Read [algorithm lesson 01](algorithm-coding/lessons/01-how-to-solve-in-the-interview.md). |
| 2 | Signature prompts | [A02](system-coding/example-questions/A02-dependency-graph-with-retention.md), [A06](system-coding/example-questions/A06-parking-lot-car-truck.md), [A07](system-coding/example-questions/A07-web-crawler-multithreaded.md), [A11](system-coding/example-questions/A11-parallel-file-copy-pread-pwrite.md), [A17](system-coding/example-questions/A17-snapshot-map.md), [S00](system-coding/example-questions/S00-request-counter-by-ip-time-window.md). Read the OSTEP concurrency chapters (the Rubrik doc says "Read OSTEP"). OS theory: [virtualization lessons](system-coding/lessons/1-virtualization/00-index.md), [persistence lessons](system-coding/lessons/3-persistence/00-index.md), [M01](system-coding/example-questions/M01-os-and-threading-mcqs.md). |
| 3 | DSA and the rest of System coding | [B03](algorithm-coding/example-questions/B03-range-module-segment-tree.md), [B01](algorithm-coding/example-questions/B01-count-lattice-points-in-circles.md), [B16](algorithm-coding/example-questions/B16-interval-merge-line-sweep.md), [B02](algorithm-coding/example-questions/B02-min-abs-difference-last-k-stream.md), [B13 LCA with binary lifting](algorithm-coding/example-questions/B13-lca-binary-lifting.md), then the [graph and DP lessons](algorithm-coding/lessons/00-index.md). Also [D02](system-coding/example-questions/D02-in-memory-file-system.md), [A10](system-coding/example-questions/A10-resource-allocation-facility.md), [A13](system-coding/example-questions/A13-single-reader-many-writers-pipeline.md), [A15](system-coding/example-questions/A15-ticket-booking.md), [E03](system-coding/example-questions/E03-debug-deadlock-two-locks.md), [E02](system-coding/example-questions/E02-debug-buggy-concurrent-code.md). Until the recruiter answers, do one light pass of the pack's section 6 design prompts. |
| 4 | Full-loop rehearsal and the hiring manager | Timed System coding and debugging mocks. All of [behavioral](behavioral/00-index.md): read 01 to 04, 22, 26 and [29](behavioral/29-your-distributed-systems-experience.md) first, then 05 to 28 and 30 to 34. Read [32](behavioral/32-recruiter-screen-and-logistics.md) before the recruiter call and [34](behavioral/34-ai-tools-and-integrity.md) before the interview day. Say every 30-second version out loud. Re-do your weakest Tier 1 problem from memory. Confirm every [CONFIRM] item. |

## 8. Honesty rules for you in the room

- Say "I" for what you did and "we" for team work. Do not name teammates.
- Use the safe numbers of your prep files. SuperPe numbers are practice values. Say only the PDF-backed ones (63% less logging spend, under three weeks, 200 to 100 ms average API time, 10 to 6 minutes onboarding, 40% faster PDF) until you confirm. If you do not remember, say: "I don't remember that exact number. What I do know is ___."
- Do not say "I architected it" for Infor or the federated pipeline. See the [CONFIRM] list in [behavioral/00-index](behavioral/00-index.md).
- P99 for latency.
- If you have seen a question before, say so.

## 9. The week before

- Re-do two Tier 1 problems from memory.
- Read the [behavioral story map](behavioral/00-index.md).
- Confirm the loop, the time, and the tools with the recruiter. Test your setup.
- Sleep.
