# Review RV-1: virtualization lessons (1-virtualization 00-17)

Reviewer: RV-1. Date: 2026-12-07. Report only. No prep file was edited. Scratch: `$KIROCREW_SCRATCH/rv1` (my own).
Root: `R` = `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2`. Lessons: `R/system-coding/lessons/1-virtualization/`.

## 1. Verdict

1. Strong set. All 32 code blocks pass their asserts (thread code 10 of 10 runs), and my independent model tests (random inputs) found no wrong answers. All MCQ math I hand-checked is right.
2. Open items are small: three claims the authors said were [GUESS] in their log but left untagged in the lessons, one unexplained simulator number (254 vs 200 in lesson 05), a memory leak in the lesson 07 counter, and an index with no OSTEP chapter map for Part B.
3. Coverage: OSTEP Preface, ch 1-24 and the VMM appendix are all taught. Every System Coding topic in the Rubrik doc is covered here or in the concurrency/persistence lessons. A few hard follow-ups are missing (section 6).

## 2. Run table

Command: `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`. Blocks extracted from each .md into my scratch. Thread code (any `threading`) run 10 times, the rest once. No banned names found (grep for queue, concurrent, Semaphore, Event, Barrier, Timer, multiprocessing, multiprocessing pools: zero hits).

| File | Blocks | Runs each | Passes |
|---|---|---|---|
| 00-index | 0 | - | - |
| 01-what-an-os-does | 3 | 1 / 10 (block 2 uses threads) / 1 | 3 of 3 blocks; block 2 10/10 |
| 02-processes-and-process-api | 6 | 1 | 6/6 |
| 03-limited-direct-execution-and-context-switch | 2 | 1 | 2/2 |
| 04-cpu-scheduling-basics | 1 | 1 | 1/1 |
| 05-mlfq-lottery-stride | 3 | 1 | 3/3 |
| 06-multi-cpu-scheduling | 1 | 1 | 1/1 |
| 07-time-keeping-and-clocks | 6 | 1; blocks 3, 4, 6 threaded: 10 | 6/6; blocks 3, 4, 6 each 10/10 |
| 08 to 17 | 1 each | 1 | 10/10 |

Total 32 blocks, 32 pass. Every block has asserts (min 1 in 02 block 3, usually 4 to 28). Lessons 01-07 show a low assert count in 01 and 02 (2 to 3 per block). That is thin but acceptable for concept demos.

Extra model checks I wrote (scratch only):

| Target | Test | Result |
|---|---|---|
| 07 block 6 `SlidingWindowCounter` | 300 random seeds vs `BruteForce` (random time steps, 3 keys) | 0 mismatches |
| 13 block 1 `simulate` FIFO, LRU, OPT | 500 random traces vs my naive model; OPT hits >= every other policy | 0 mismatches |
| 04 block 1 `simulate` STCF | 500 random job sets vs my naive STCF; per-job tick counts for FIFO, SJF, STCF, RR | 0 mismatches |
| 10 block 1 `FreeListHeap` (first, best, worst, next) | 300 seeds x 80 ops: used + free = size, no overlap, free list fully coalesced, ends as one chunk | 0 violations |

## 3. Findings per file

Severity: high = wrong or misleading for an interview; medium = untagged guess, gap or latent bug a strict interviewer may probe; low = polish.

| # | Sev | File | Evidence | Fix |
|---|---|---|---|---|
| 1 | medium | `02-processes-and-process-api.md` | line 494: copy-on-write "Not in the chapters I read. [GUESS]". But `14-complete-vm-systems.md` line 66-67 (section 4, VMS) and the sequence diagram teach COW from OSTEP ch 23 | Replace the GUESS with a spoken answer and cite OSTEP ch 23.1 and link [14](14-complete-vm-systems.md) (use the manifest name `./14-complete-vm-systems.md`). Remove the [GUESS] |
| 2 | medium | `02-processes-and-process-api.md` | line 493: "exec keeps the PID and open file descriptors". Log `sc-l1a.md` line 72 says this is [GUESS] (standard UNIX, not quoted from the chapter). The lesson has no tag | Tag it: `[general UNIX knowledge, not quoted from OSTEP]`, or cite `man 2 execve` after opening it. The man page says file descriptors stay open unless close-on-exec is set; add that nuance (`FD_CLOEXEC`, `O_CLOEXEC`) |
| 3 | medium | `05-mlfq-lottery-stride.md` | line 36: "New job: what should its pass be? If 0, it hogs the CPU". Log lists "the stride new-job fix" as [GUESS]. Not tagged. The chapter only raises the problem | Tag the "set new job's pass to the current minimum pass" fix as `[GUESS: common fix, not in ch 9]`, or state only the problem |
| 4 | medium | `05-mlfq-lottery-stride.md` | lines 123-124 and block 1 line 143 (`hog ticks in 600: no boost 200 \| boost every 50 254`). The text says "I did not investigate". Three equal CPU hogs cannot give one hog 254 of 600 ticks in a fair round robin. The sim likely orders the queue unfairly after a boost (the boosted jobs re-enter in a fixed order) or one hog is counted more than once | Find the cause in `simulate` (the boost step near line 33). Either fix the re-queue order so each hog gets about 200, or explain it in the lesson. Add an assert that the three hogs' shares are within a few ticks of each other. A strict reader will ask "why not 200?" |
| 5 | medium | `07-time-keeping-and-clocks.md` | block 6, `SlidingWindowCounter` lines 23-60 of the block: a key that is recorded but never queried keeps its deque forever (`record` evicts only its own key; `del` happens only in `count`). Memory grows with every IP ever seen | Add a purge: `record` also sweeps a few keys, or a `purge()` that drops empty keys and is called every N records. Add one assert that `len(_by_key)` returns to 0 after the window. State the cost in the follow-ups. This is the exact Rubrik sample question |
| 6 | medium | `00-index.md` | Part B table (lines 29-41) lists lessons only. No OSTEP chapter map, no "Main ideas" column. Part A has both. The OSTEP chapter map (lines 43-57) stops at ch 11 | Add rows: 12 dialogue-vm.pdf (08); 13 vm-intro.pdf (08); 14 vm-api.pdf (08); 15 vm-mechanism.pdf (09); 16 vm-segmentation.pdf (09); 17 vm-freespace.pdf (10); 18 vm-paging.pdf (11); 19 vm-tlbs.pdf (11); 20 vm-smalltables.pdf (12); 21 vm-beyondphys.pdf (13); 22 vm-beyondphys-policy.pdf (13); 23 vm-complete.pdf (14); 24 vm-dialogue.pdf (14); appendix dialogue-vmm.pdf and vmm-intro.pdf (17). All file names are on the OSTEP site (checked by curl on 2026-12-07). Also add "Main ideas" for 08-17 and say that 15 and 16 are not OSTEP chapters |
| 7 | medium | `15-python-memory-heap-stack-gc.md` | line 74: "`sys.getrecursionlimit()` is 1000 ... protects the C stack". The 3.12 `sys` docs say this (so it is sourced), but since 3.11 pure Python-to-Python calls do not use the C stack, and 3.12 added a separate C recursion limit [GUESS from memory of the 3.11/3.12 release notes; not opened] | Open https://docs.python.org/3.12/whatsnew/3.12.html and the `sys.setrecursionlimit` entry; add one line: "a Python call costs a frame object on the heap; C calls (for example in `repr` or a C extension) also count against a separate C limit". Keep the 1000 and the loop advice. Line 116 "StackOverflowError ... -Xss" for Java is general knowledge: tag it |
| 8 | low | `15-python-memory-heap-stack-gc.md` | line 102: pymalloc "arenas" tagged `[general knowledge]`, not `[GUESS]` or a source. Line 123: "28 bytes for most" ints is machine-measured, fine | Either open https://docs.python.org/3.12/c-api/memory.html and cite it, or change the tag to `[GUESS]` (the rule is [GUESS] on anything unsourced) |
| 9 | low | `16-cpu-caches-locality-false-sharing.md` | Latency numbers come from the jboner gist (sourced, dated about 2012, caveat stated, lines 2-3 and 38-40). OK. But three claims use `[general knowledge]` instead of `[GUESS]`: line 23 (64-byte line), line 98 (MESI), line 107 area (cross-core cost "tens to hundreds of ns, no source") | Change the tag to `[GUESS]` for the cross-core cost. Cite a vendor manual or a public page for the 64-byte line if you find one; otherwise tag `[GUESS: true on most x86; ARM can differ]` (Apple M-series chips use 128-byte lines [GUESS, not checked]). This matters because Dharini may run the demo on an M-series Mac |
| 10 | low | `16-cpu-caches-locality-false-sharing.md` | AMAT demo (block 1 near line 240) uses "my example miss rates", marked. Math checked: 0.5 + 0.05 x (7 + 0.2 x 100) = 1.85 ns; MCQ 4 = 6.2 ns correct | none (verified) |
| 11 | low | `04-cpu-scheduling-basics.md` | block 1 `simulate`, RR branch: a job that arrives on the same tick a slice ends is queued before the preempted job. This is a convention. OSTEP's `scheduler.py` may differ | Add one sentence to section 5 stating the tie rule, and "ask the interviewer" in the follow-ups. Hand math for all three sets and the 5 MCQs is correct (FIFO 110, SJF 50, SJF late 103.33, STCF 50, RR slice 1 gives 14) |
| 12 | low | `10-free-space-management.md` | block 1 `BuddyHeap.free_block` raises `KeyError` for a bad address, while `FreeListHeap.free` raises `RuntimeError("invalid or double free")`. `malloc(0)` takes an 8-byte header and succeeds | Make both raise the same error, and assert it. Add one follow-up: "what does `malloc(0)` return" (OSTEP's chapter does not say; mark [GUESS]: either NULL or a unique pointer) |
| 13 | low | `14-complete-vm-systems.md` | line 88: "Policies matter less than mechanisms for the author". The ch 24 text (vm-dialogue.pdf) has the Student saying he found mechanisms more interesting and policies less so, and "buy more memory" for policy problems | Reword: "The Student finds mechanisms more interesting; the chapter says the best fix for policy problems is more memory" |
| 14 | low | `13-swapping-mechanisms-and-policies.md`, `14-...`, `15-...`, `17-...` | Section numbers of "Say it like this" are 10, 11, 10 and 12. Other lessons use 9 | Renumber or keep; the rule only needs the box to exist. Low |
| 15 | low | `01-what-an-os-does.md` block 2 | The unsafe counter asserts only `unsafe <= 2*LOOPS`, so a lucky run with no lost update still passes. It passed 10/10; the lesson cannot claim the race shows up every time | State "the unsafe total is usually lower, not always" next to the pasted output. This is already honest in the assert; make the prose match |
| 16 | low | `03-limited-direct-execution-and-context-switch.md` | MCQ 2 answer A says "the book says reboot" but option B is also the modern answer. Fine, but a strict reader may pick B | Reword the question: "With a cooperative scheduler and no timer interrupt..." |

Style check: no banned words (leverage, robust, seamless, synergy, cutting-edge, delve), no em dashes anywhere (0 in all 18 files), no inclusive-term violations. Every lesson has analogy, diagram, worked numbers, common mistakes, interview section with 5 MCQs, follow-ups, and a "Say it like this" box. No queue, concurrent.futures, Semaphore, Event, Barrier, Timer or multiprocessing in code. Condition waits in 07 blocks 3 and 4 sit in `while` loops with a deadline recomputed once; notify follows a state change under the lock; threads are joined.

## 4. Coverage matrix

OSTEP checked against the site's file list (curl `https://pages.cs.wisc.edu/~remzi/OSTEP/`, 2026-12-07) and the chapter PDFs the authors list. I opened `vm-dialogue.pdf` myself; the others I compared by chapter title and the authors' logs, and by the content and numbers in the lessons.

| OSTEP | File | Status |
|---|---|---|
| Preface | `01-what-an-os-does.md` | full |
| 1 Dialogue on the book | `01-what-an-os-does.md` | merged |
| 2 Introduction to OS | `01-what-an-os-does.md` | full |
| 3 Dialogue on virtualization | `01-what-an-os-does.md` | merged |
| 4 The process | `02-processes-and-process-api.md` | full |
| 5 Process API | `02-processes-and-process-api.md` | full |
| 6 Limited direct execution | `03-limited-direct-execution-and-context-switch.md` | full |
| 7 Scheduling intro | `04-cpu-scheduling-basics.md` | full |
| 8 MLFQ | `05-mlfq-lottery-stride.md` | full |
| 9 Proportional share | `05-mlfq-lottery-stride.md` | full (CFS included) |
| 10 Multiprocessor scheduling | `06-multi-cpu-scheduling.md` | full |
| 11 Summary dialogue on CPU | `06-multi-cpu-scheduling.md` | merged |
| 12 Dialogue on memory | `08-address-spaces-and-memory-api.md` | merged |
| 13 Address spaces | `08-address-spaces-and-memory-api.md` | full |
| 14 Memory API | `08-address-spaces-and-memory-api.md` | full |
| 15 Address translation | `09-address-translation-and-segmentation.md` | full |
| 16 Segmentation | `09-address-translation-and-segmentation.md` | full |
| 17 Free-space management | `10-free-space-management.md` | full (plus buddy, slab) |
| 18 Paging intro | `11-paging-and-tlbs.md` | full |
| 19 TLBs | `11-paging-and-tlbs.md` | full |
| 20 Smaller tables | `12-advanced-page-tables.md` | full |
| 21 Beyond physical memory: mechanisms | `13-swapping-mechanisms-and-policies.md` | full |
| 22 Beyond physical memory: policies | `13-swapping-mechanisms-and-policies.md` | full |
| 23 Complete VM systems | `14-complete-vm-systems.md` | full |
| 24 Summary dialogue on memory | `14-complete-vm-systems.md` | merged (section 6 only) |
| Appendix: dialogue + VMM | `17-virtual-machines-appendix.md` | full (dialogue merged) |

Rubrik doc topics ("Memory Management (Heap, Stack, Paging, Virtual Memory, Caching) and I/O, Scheduling, Time-Keeping", plus "Processes vs Threads, Concurrency"):

| Rubrik topic | File | Status |
|---|---|---|
| Processes | `02-processes-and-process-api.md` | full |
| Processes vs threads | `../2-concurrency/01-processes-vs-threads.md` | full (outside my area; not reviewed) |
| Heap | `08-...`, `10-free-space-management.md`, `15-python-memory-heap-stack-gc.md` | full |
| Stack | `08-...`, `15-...` | full (no guard page, thread stack size: see add list) |
| Paging | `11-paging-and-tlbs.md`, `12-advanced-page-tables.md` | full |
| Virtual memory | `13-...`, `14-...` | full |
| Caching | `16-cpu-caches-locality-false-sharing.md`, `11-...` (TLB), `13-...` (replacement) | full |
| I/O | `../3-persistence/01-io-devices.md` | outside my area; not reviewed |
| Scheduling | `04-...`, `05-...`, `06-...` | full |
| Time-keeping | `07-time-keeping-and-clocks.md` | full (physical clocks); logical clocks missing |
| Thread-safe request counter by IP over a window | `07-...` block 6, `../../example-questions/S00-request-counter-by-ip-time-window.md` | full (leak finding 5) |

## 5. GUESS / CONFIRM table

Tags found in `1-virtualization`: 11 lines. Plus untagged claims the author log calls GUESS.

| file:line | Claim | Settled by a source? |
|---|---|---|
| `00-index.md:71` | Study priority order 07, 02, 03, 04, 05, 06 | No source; it is a judgment. Rubrik doc lists topics without rank. Keep the tag |
| `02-processes-and-process-api.md:494` | COW on fork is lazy page copying | Yes: OSTEP ch 23.1 (VMS) and `14-...` lines 66-67. Remove the GUESS (finding 1) |
| `02-processes-and-process-api.md:493` (untagged) | exec keeps PID and file descriptors | Not in OSTEP ch 5 as quoted. `man 2 execve` would settle it. Tag it (finding 2) |
| `05-mlfq-lottery-stride.md:36` (untagged) | New-job stride fix (start at current minimum pass) | Not in ch 9. Tag [GUESS] (finding 3) |
| `07-time-keeping-and-clocks.md:7` | NTP, CLOCK_MONOTONIC, tick-rate facts are general knowledge | Partly: Python docs for `time.monotonic` (not affected by system clock updates) is already cited. NTP man page `ntpd(8)`/RFC 5905 would settle slew and step. Python docs: https://docs.python.org/3.12/library/time.html |
| `07-...:30` | NTP step vs slew exact limits | Open: ntp docs state the step threshold is 128 ms and slew limit 500 ppm [GUESS from memory; not opened]. Check the NTP documentation or RFC 5905 |
| `07-...:34` | Linux slews, not steps, CLOCK_MONOTONIC | Open: `man 7 time` / `clock_gettime(2)` (CLOCK_MONOTONIC is affected by adjtime slewing, CLOCK_MONOTONIC_RAW is not [GUESS from memory]) |
| `07-...:255,257` | Same two claims in the script comments | Same as above |
| `07-...:712` | `time.monotonic` across laptop sleep differs by OS | Python docs for `time.monotonic` do not say; `clock_gettime(2)` says CLOCK_MONOTONIC does not count suspend on Linux while CLOCK_BOOTTIME does [GUESS from memory; not opened] |
| `17-virtual-machines-appendix.md:118` | Consolidation example (10 servers at 10% on 2 hosts) | Example numbers, no source needed. Reword to "example" instead of GUESS |
| `17-...:321` | Backing up a running VM by snapshot | Open. Needs a hypervisor doc. Optional |
| `16-...:23, 98, 107` | 64-byte line, MESI, cross-core cost | Tagged `[general knowledge]`. 64-byte line: x86 vendor manual. Cross-core cost: no source. Change tags (finding 9) |
| `15-...:102, 116` | pymalloc arenas, Java stack size | Tagged `[general knowledge]`. https://docs.python.org/3.12/c-api/memory.html would settle pymalloc (finding 8) |

Other numbers: all lesson 08-14 numbers trace to OSTEP chapters or to the simulators the author ran (log `sc-l1b.md`): relocation.py -s 1 (261 to 14145), segmentation.py (108 to 492), 70% TLB, VA 21 to PA 117, 4 MB table, 192 B vs 1 KB, OPT 54.5%, FIFO 36.4%, Belady 9 vs 10. I re-derived 70%, 4 MB, 2 MB (8 KB pages), AMAT 90 ns and 50,100 ns by hand. Latency numbers in 16: sourced (gist, 2012). On SC-L1b not running the simulators: it did run `relocation.py`, `segmentation.py` and `paging-policy.py`, and read `malloc.py`, `paging-multilevel-translate.py`, `mem.c` without running them. The log says so. See add list item 6.

## 6. Add list

Names are manifest style. Owner is the author of the nearest file. "Source" is the thing that needs it.

| # | File to add or extend | One-line scope | Source that needs it | Owner |
|---|---|---|---|---|
| 1 | extend `07-time-keeping-and-clocks.md` (new section) or add `07b-logical-clocks.md` | Lamport clocks, vector clocks, hybrid clock idea; why you cannot trust two machines' wall clocks; 5 MCQs | Rubrik doc "Time-Keeping"; interviewers often follow "monotonic vs wall" with "across machines?". Check `../3-persistence/10-distributed-systems-basics.md` first: grep for "Lamport" in the whole lessons tree found 0 hits | SC-L1a |
| 2 | extend `07-time-keeping-and-clocks.md` | Add `time.perf_counter` vs `time.monotonic` vs `time.monotonic_ns`, and clock resolution (`time.get_clock_info`) with one assert | Python 3.12 `time` docs | SC-L1a |
| 3 | extend `07-time-keeping-and-clocks.md` block 6 | Purge of idle keys, plus group by two attributes (IP and BrowserAgent) in the same class | Rubrik sample question (doc lines 25-27); finding 5 | SC-L1a (S00 owner SQ-1 to link) |
| 4 | extend `11-paging-and-tlbs.md` | Hard follow-ups: what a TLB miss costs with a 4-level walk (up to 4 extra reads plus the data read); TLB flush vs ASID on context switch with a numeric example; TLB shootdown on multi-core | OSTEP ch 19, ch 23; Rubrik "Paging" | SC-L1b |
| 5 | extend `08-address-spaces-and-memory-api.md` | Stack: guard page, `ulimit -s` (typically 8 MB [GUESS]), thread stack size (`threading.stack_size`), why deep recursion kills a thread first | Rubrik "Stack"; `threading.stack_size` is in the Python 3.12 docs (0 hits in all lessons now) | SC-L1b |
| 6 | extend `10-free-space-management.md` | Run `malloc.py` from `ostep-homework/vm-freespace` once (`-c`) and paste the free list; add a note on `malloc(0)` and alignment | OSTEP ch 17 homework; the lead on unrun simulators | SC-L1b |
| 7 | extend `13-swapping-mechanisms-and-policies.md` | Run `vm-smalltables/paging-multilevel-translate.py` and `vm-beyondphys/mem.c` ideas, plus thrashing numbers (CPU use falls as more processes run) and the Linux OOM killer in two lines | OSTEP ch 21-22; Rubrik "Virtual memory" (`thrash` appears in 1 file only) | SC-L1b |
| 8 | extend `02-processes-and-process-api.md` | IPC overview: pipe, socket, shared memory (`mmap`) in one table, with when to use each; process vs thread cost numbers [GUESS] | Rubrik "Processes vs threads"; grep "shared memory" found 0 hits in this folder | SC-L1a |
| 9 | extend `06-multi-cpu-scheduling.md` | NUMA in 5 lines and `os.sched_setaffinity` as a real Python call for affinity (Linux only; Mac has no such call [GUESS]) | OSTEP ch 10; 0 NUMA hits in all lessons | SC-L1a |
| 10 | extend `05-mlfq-lottery-stride.md` | Priority inversion in 5 lines with a link to `../2-concurrency/07-concurrency-bugs-and-deadlock.md` (grep shows 1 concurrency file mentions it) | Common interview follow-up | SC-L1a |
| 11 | extend `16-cpu-caches-locality-false-sharing.md` | Row-major vs column-major sum of a list of lists with a real timing printed (not asserted), and a note on Python's pointer chasing | Rubrik "Caching"; Dharini can show it live | SC-L1b |
| 12 | extend `14-complete-vm-systems.md` | `mmap` of a file, page cache, and `madvise` in 6 lines; links to `../3-persistence/09-python-file-io-pread-pwrite-mmap.md` | Rubrik "Virtual memory" and "I/O" | SC-L1b |

## 7. Index rows the index owner must add or change

For `1-virtualization/00-index.md` (owner SC-L1a), and for `../00-index.md` (SC-L2):

1. Add the Part B OSTEP chapter map for chapters 12-24 and the VMM appendix (finding 6 lists the exact rows and PDF names).
2. Part B table: add "OSTEP chapters" and "Main ideas" columns. Suggested rows: 08 = ch 12, 13, 14, "virtual address, heap, stack, malloc, leaks"; 09 = ch 15, 16, "base and bounds, segments, fragmentation"; 10 = ch 17, "free list, fit policies, buddy, slab"; 11 = ch 18, 19, "page table, TLB, AMAT"; 12 = ch 20, "multi-level, inverted tables"; 13 = ch 21, 22, "present bit, OPT/FIFO/LRU/Clock, thrashing"; 14 = ch 23, 24, "demand zero, COW, VMS, Linux, KPTI"; 15 = no chapter, "CPython refcount, GC, recursion limit"; 16 = no chapter, "cache lines, coherence, false sharing"; 17 = VMM appendix, "trap-and-emulate, shadow tables, containers".
3. Line 71: keep the [GUESS] on the study order. If add items 1-5 land, update the priority sentence to put 07 and 11 first.
4. After the authors fix findings 1-3, the index text "I ran all five" simulators is fine. Add a line saying lessons 10, 12, 13 only read (not ran) `malloc.py`, `paging-multilevel-translate.py` and `mem.c`, until add item 6 and 7 land.
5. In `../00-index.md` and `../../example-questions/00-index.md`: `M01-os-and-threading-mcqs.md` (14 links) and `E02-debug-buggy-concurrent-code.md` (1 link from `01-what-an-os-does.md` line 268) are not on disk yet. I ignored them as instructed. All other links in this folder resolve; the one other non-hit, `current` in `03-...md:160`, is code, not a link.

Links: no typos found. The cross-area links I could resolve (`B18-snapshot-array`, `T05-task-scheduler`, A-series) exist.

Not checked: I did not open each chapter PDF side by side, only `vm-dialogue.pdf`; chapter coverage is judged by the lesson text, the authors' logs and the OSTEP file list. Not run: the OSTEP simulators. Lessons in `2-concurrency` and `3-persistence` were only grepped for topic presence.
