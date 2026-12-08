# Fix log: SC-L1a (apply review RV-1)

Files changed (only these): `system-coding/lessons/1-virtualization/00-index.md` and `01` to `07` in that folder. No other file in R was touched. No git add, commit or push. No subagents.

## Sources I opened for the fixes

- RFC 5905 (NTPv4), https://www.rfc-editor.org/rfc/rfc5905.txt: step threshold STEPT = 125 ms, panic threshold PANICT = 1000 s, reference code `MAXFREQ 500e-6 /* frequency tolerance (500 ppm) */`, `adjust_time()` "slew system clock to given offset value".
- Linux man page clock_gettime(2), https://man7.org/linux/man-pages/man2/clock_gettime.2.html: CLOCK_MONOTONIC is not affected by jumps but is affected by frequency adjustments, does not count suspend; CLOCK_BOOTTIME includes suspend; CLOCK_MONOTONIC_RAW not subject to frequency adjustments.
- Linux man page execve(2), https://man7.org/linux/man-pages/man2/execve.2.html: descriptors stay open across execve unless close-on-exec.
- Linux man page sched_setaffinity(2) and the Python 3.12 `os` docs (`os.sched_setaffinity`, `os.sched_getaffinity` text).
- OSTEP `vm-complete.pdf` (Ch 23, section 23.1: copy-on-write text), `threads-locks.pdf` (Ch 28 aside on priority inversion), `cpu-sched-multi.pdf` re-searched for "NUMA" (no hit).
- Python 3.12 `time` docs (already used before).

## Findings from section 3 (my files)

| # | Sev | File | Action | Result |
|---|---|---|---|---|
| 1 | medium | 02 | COW [GUESS] removed. Spoken answer added, cited OSTEP Ch 23 section 23.1, linked `14-complete-vm-systems.md` | fixed |
| 2 | medium | 02 | exec keeps pid and descriptors: now sourced to the Linux `execve(2)` page, with the `FD_CLOEXEC` nuance and the Python 3.4+ non-inheritable default. New demo 7 (`l02_h_exec_keeps_fds.py`) proves both runs with asserts | fixed |
| 3 | medium | 05 | Stride new-job fix tagged [GUESS]; the chapter's own words (problem, no fix) are stated | fixed |
| 4 | medium | 05 | **Cause found.** Boost at 50 hits the middle of a quantum (quantum 4). The simulator gives the running job a fresh quantum and the front of the top queue, so shares go 254 / 200 / 146. Boost periods that are multiples of the quantum (48, 60, 96, 100, 200) give 200 / 200 / 200 (I ran each). Demo now has three identical hogs, prints boost 0, 48 and 50, asserts the equal split for 0 and 48, and for 50 asserts total 600 and nobody starves. Lesson text explains it and says it is a simulator choice | fixed |
| 5 | medium | 07 | `SlidingWindowCounter` now has `purge_every` and `purge()`; script shows 1100 keys without purge vs 100 with it, then 0 after an explicit purge, and asserts all three. Lesson text and follow-ups explain the leak and the cost | fixed |
| 6 | medium | 00-index | See section 7 below | fixed |
| 11 | low | 04 | RR tie rule stated (new arrival goes before the preempted job); follow-up added: ask the interviewer | fixed |
| 15 | low | 01 | Prose now says the unsafe total is "usually lower, not always"; the demo text no longer says the bug shows every time | fixed |
| 16 | low | 03 | MCQ 2 reworded to "no timer interrupt"; answer text explains option B | fixed |
| 7-10, 12-14 | - | 15, 16, 10, 14, 13 | Not my files | skipped, not mine |

## Section 5 rows for my files

| file:line | Row | What I did |
|---|---|---|
| 00-index:71 | Study priority order | Kept [GUESS]. Sentence now puts 07 and 11 first (add items 1-5 have landed: 11 has the shootdown follow-up, 08 has `threading.stack_size`, mine are in) |
| 02:494 | COW | GUESS removed (finding 1) |
| 02:493 | exec keeps pid and fds | Sourced (finding 2) |
| 05:36 | New-job stride fix | Tagged [GUESS] (finding 3) |
| 07:7 | NTP, CLOCK_MONOTONIC, tick facts | Opened RFC 5905 and clock_gettime(2); the header now lists the sources. Tick rate stays [GUESS] |
| 07:30 | NTP step vs slew limits | Settled by RFC 5905: STEPT 125 ms, PANICT 1000 s, 500 ppm. **My earlier "128 ms" memory was wrong**; the lesson never printed it |
| 07:34 | Linux slews, not steps | Settled by the man page: CLOCK_MONOTONIC is affected by frequency adjustments, not by jumps. CPython-on-Linux using CLOCK_MONOTONIC stays [GUESS] (I only ran on macOS, where `monotonic` is `mach_absolute_time()`) |
| 07:255, 257 | Same two claims in the script comments | Script comments rewritten to cite RFC 5905 and the man page |
| 07:712 | Monotonic across suspend | Linux part settled by the man page (CLOCK_MONOTONIC no, CLOCK_BOOTTIME yes). macOS and Windows stay [GUESS] |

## Section 6 add rows (SC-L1a)

| Row | Where | Done |
|---|---|---|
| 1 Logical clocks | New section 7 in lesson 07 (not a new file): happened-before, Lamport, vector, hybrid idea, analogy, diagram, worked numbers, 5 MCQs, follow-ups, demo `l07_g_logical_clocks.py`. Sources: none opened, so the rules carry [GUESS: check against Lamport's paper]. I grepped the tree first: no Lamport hits elsewhere | done |
| 2 Clock functions and resolution | Lesson 07 section 5A and demo 1: `monotonic` vs `perf_counter` vs `_ns`, `get_clock_info`, asserts on positive resolution below 1 ms and int return, smallest step printed (not asserted) | done |
| 3 Idle-key purge and two-attribute grouping | Lesson 07 demo 6: `purge_every`, `purge()`, `GroupedCounter` (IP, agent, pair), with asserts and a threaded check | done |
| 8 IPC | Lesson 02 new section 7: table (pipe, socket, shared memory), demo 8 (`l02_g_ipc.py`), process vs thread cost printed not asserted (about 1.1 ms vs 0.05 ms here). Non-OSTEP rows tagged | done |
| 9 NUMA and affinity | Lesson 06: five NUMA lines tagged [GUESS] (OSTEP Ch 10 has no NUMA text, I searched), demo 2 (`l06_b_affinity.py`): `os.sched_setaffinity` exists on Linux only, absent on this Mac, demo checks first | done |
| 10 Priority inversion | Lesson 05 demo 4: five lines, OSTEP Ch 28 aside cited, deterministic simulator (`l05_d_priority_inversion.py`): H finishes at tick 9 without inheritance, tick 5 with it. Links to `../2-concurrency/03-locks.md` and `07-concurrency-bugs-and-deadlock.md` | done |

## Section 7 rows (1-virtualization/00-index.md)

| Row | Action |
|---|---|
| 1 chapter map for 12-24 and the VMM appendix | Added 13 rows plus 2 appendix rows (PDF names and titles). I checked each of the 15 file names with curl: all HTTP 200 on 2026-12-07 |
| 2 Part B columns | Added "OSTEP chapters" and "Main ideas" for 08-17; states 15 and 16 are not OSTEP chapters |
| 3 Priority sentence | Updated (see above), [GUESS] kept |
| 4 Simulator note | Added a short "Which simulators were run (Part B)" paragraph written from what the lessons say now (10 and 13 ran theirs, 09 ran two, 11 and 12 read only) |
| 5 Missing question files | `M01-os-and-threading-mcqs.md` and `E02-debug-buggy-concurrent-code.md` are on disk now; no action |
Part A rows and the other sections of the index were not changed.

## Runs (Python 3.12.9, `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`)

All 27 scripts: rc 0, asserts pass, real output pasted under "Test run" in the lessons (built by script from the saved outputs).

| Group | Scripts | Runs |
|---|---|---|
| Thread scripts | `l01_b_race`, `l07_c_sleep_timeout`, `l07_d_delay_queue`, `l07_f_sliding_window` | 10 of 10 each, pass |
| Fork and process scripts | `l02_g_ipc`, `l02_h_exec_keeps_fds`, plus `l05_a_mlfq`, `l05_d_priority_inversion` | 10 of 10 each, pass |
| All others (`l01_a`, `l01_c`, `l02_a-f`, `l03_a-b`, `l04_a`, `l05_b-c`, `l06_a-b`, `l07_a`, `l07_b`, `l07_e`, `l07_g`) | | 1 final run, pass |

Bugs I hit and fixed on the way: `l07_f` purge test assumed a sweep with no activity (sweeps run on records), `l05_d` first version released the lock before H arrived. Timing values (sleep, syscall, switch, process vs thread, smallest clock step) are printed, never asserted.

## Link check

I scanned every markdown link in 00-index and 01 to 07 (outside code blocks), resolved each relative path against the lesson folder: 0 broken. This includes `../2-concurrency/03-locks.md`, `../2-concurrency/07-concurrency-bugs-and-deadlock.md`, `../3-persistence/10-distributed-systems-basics.md`, the example-question files and `14-complete-vm-systems.md`. Also checked: no banned buzzwords, no em dashes, no non-inclusive terms in my files; no `queue`, `concurrent`, Semaphore, Event, Barrier, Timer or multiprocessing in the new scripts.

## Still [GUESS] in my files

Tick rates; CPython `monotonic` on Linux; macOS suspend behavior; Lamport and vector clock rules and uses, hybrid clock idea (no source opened); NUMA lines; IPC choice advice and process-vs-thread advice; macOS has no affinity call; study order in the index.

## Skipped

Nothing in my scope was skipped. I did not touch findings 7 to 14 (other authors' files) or the `../00-index.md` rows (SC-L2's).
