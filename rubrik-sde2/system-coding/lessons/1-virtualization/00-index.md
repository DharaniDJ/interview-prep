# 1 Virtualization: index

This folder teaches the first "easy piece" of OSTEP (Operating Systems: Three Easy Pieces): **virtualization**. Part A is the CPU (lessons 01-07). Part B is memory (lessons 08-17).

Back to: [../00-index](../00-index.md). Next piece: [../2-concurrency/00-index](../2-concurrency/00-index.md).

Python 3.12 only. Every lesson has the same shape: the idea in plain words, an analogy, a diagram, the OSTEP C idea, worked numbers, a runnable Python demo with asserts, common mistakes, an interview section (MCQs and follow-ups) and a "Say it like this" box.

## Part A: CPU virtualization, plus time-keeping (author SC-L1a)

| # | Lesson | OSTEP chapters | Main ideas |
|---|---|---|---|
| 01 | [01-what-an-os-does](01-what-an-os-does.md) | Preface, Ch 1, Ch 2, Ch 3 | Three pieces, virtualization, design goals, counter race |
| 02 | [02-processes-and-process-api](02-processes-and-process-api.md) | Ch 4, Ch 5 | Process, states, fork/exec/wait, pipes, signals, zombies |
| 03 | [03-limited-direct-execution-and-context-switch](03-limited-direct-execution-and-context-switch.md) | Ch 6 | User/kernel mode, trap, timer interrupt, context switch |
| 04 | [04-cpu-scheduling-basics](04-cpu-scheduling-basics.md) | Ch 7 | Turnaround, response, FIFO, SJF, STCF, RR |
| 05 | [05-mlfq-lottery-stride](05-mlfq-lottery-stride.md) | Ch 8, Ch 9 | MLFQ rules, lottery, stride, CFS |
| 06 | [06-multi-cpu-scheduling](06-multi-cpu-scheduling.md) | Ch 10, Ch 11 | Caches, affinity, SQMS, MQMS, work stealing, wrap-up |
| 07 | [07-time-keeping-and-clocks](07-time-keeping-and-clocks.md) | Ch 6 timer, Rubrik doc | Wall vs monotonic clock, timeouts, delay queue, timer wheel, sliding window |

## Part B: memory virtualization (author SC-L1b)

| # | Lesson | OSTEP chapters | Main ideas |
|---|---|---|---|
| 08 | [08-address-spaces-and-memory-api](08-address-spaces-and-memory-api.md) | Ch 12, 13, 14 | Virtual address, heap, stack, malloc and free, leaks |
| 09 | [09-address-translation-and-segmentation](09-address-translation-and-segmentation.md) | Ch 15, 16 | Base and bounds, segments, fragmentation |
| 10 | [10-free-space-management](10-free-space-management.md) | Ch 17 | Free list, fit policies, buddy allocator, slab |
| 11 | [11-paging-and-tlbs](11-paging-and-tlbs.md) | Ch 18, 19 | Page table, TLB, average access time |
| 12 | [12-advanced-page-tables](12-advanced-page-tables.md) | Ch 20 | Multi-level tables, inverted tables |
| 13 | [13-swapping-mechanisms-and-policies](13-swapping-mechanisms-and-policies.md) | Ch 21, 22 | Present bit, OPT, FIFO, LRU, Clock, thrashing |
| 14 | [14-complete-vm-systems](14-complete-vm-systems.md) | Ch 23, 24 | Demand zero, copy-on-write, VAX/VMS, Linux, KPTI |
| 15 | [15-python-memory-heap-stack-gc](15-python-memory-heap-stack-gc.md) | none (not an OSTEP chapter) | CPython reference counting, garbage collector, recursion limit |
| 16 | [16-cpu-caches-locality-false-sharing](16-cpu-caches-locality-false-sharing.md) | none (not an OSTEP chapter) | Cache lines, coherence, false sharing |
| 17 | [17-virtual-machines-appendix](17-virtual-machines-appendix.md) | VMM appendix | Trap-and-emulate, shadow page tables, containers |

Lessons 15 and 16 apply OSTEP ideas to Python and to hardware. They have no OSTEP chapter of their own.

## OSTEP chapter map

| OSTEP number | Title | File on the OSTEP site | Lesson |
|---|---|---|---|
| Preface | Preface | preface.pdf | 01 |
| 1 | A Dialogue on the Book | dialogue-threeeasy.pdf | 01 |
| 2 | Introduction to Operating Systems | intro.pdf | 01 |
| 3 | A Dialogue on Virtualization | dialogue-virtualization.pdf | 01 |
| 4 | The Abstraction: The Process | cpu-intro.pdf | 02 |
| 5 | Interlude: Process API | cpu-api.pdf | 02 |
| 6 | Mechanism: Limited Direct Execution | cpu-mechanisms.pdf | 03 |
| 7 | Scheduling: Introduction | cpu-sched.pdf | 04 |
| 8 | Scheduling: MLFQ | cpu-sched-mlfq.pdf | 05 |
| 9 | Scheduling: Proportional Share | cpu-sched-lottery.pdf | 05 |
| 10 | Multiprocessor Scheduling | cpu-sched-multi.pdf | 06 |
| 11 | Summary Dialogue on CPU Virtualization | cpu-dialogue.pdf | 06 |
| 12 | A Dialogue on Memory Virtualization | dialogue-vm.pdf | 08 |
| 13 | The Abstraction: Address Spaces | vm-intro.pdf | 08 |
| 14 | Interlude: Memory API | vm-api.pdf | 08 |
| 15 | Mechanism: Address Translation | vm-mechanism.pdf | 09 |
| 16 | Segmentation | vm-segmentation.pdf | 09 |
| 17 | Free-Space Management | vm-freespace.pdf | 10 |
| 18 | Paging: Introduction | vm-paging.pdf | 11 |
| 19 | Paging: Faster Translations (TLBs) | vm-tlbs.pdf | 11 |
| 20 | Paging: Smaller Tables | vm-smalltables.pdf | 12 |
| 21 | Beyond Physical Memory: Mechanisms | vm-beyondphys.pdf | 13 |
| 22 | Beyond Physical Memory: Policies | vm-beyondphys-policy.pdf | 13 |
| 23 | Complete Virtual Memory Systems | vm-complete.pdf | 14 |
| 24 | Summary Dialogue on Memory Virtualization | vm-dialogue.pdf | 14 |
| Appendix | A Dialogue on Virtual Machine Monitors | dialogue-vmm.pdf | 17 |
| Appendix | Virtual Machine Monitors | vmm-intro.pdf | 17 |

All the file names above exist on the OSTEP site (each returned HTTP 200 on 2026-12-07). Lessons 15 and 16 have no row because they are not OSTEP chapters.

Site: [pages.cs.wisc.edu/~remzi/OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/).

## The OSTEP site's own pages (what they say, and how to use them)

| Page | What it says | Use |
|---|---|---|
| [Homework](https://pages.cs.wisc.edu/~remzi/OSTEP/Homework/homework.html) | Most homeworks are little simulators. A random seed makes a new problem; the `-c` flag prints the answer. Code is in the GitHub repo `ostep-homework`. For this part: `process-run.py` (process intro), `scheduler.py` (scheduling basics), `mlfq.py`, `lottery.py`, `multi.py`; "write some code" for the process API and direct execution | Try each one on paper first, then run with `-c`. For Part A I ran all five while writing these lessons (`process-run.py`, `scheduler.py`, `mlfq.py`, `lottery.py`, `multi.py`) |
| [Projects](https://github.com/remzi-arpacidusseau/ostep-projects) | A set of C/Linux and xv6 projects with tests. The `initial-utilities` project is a warm-up in C and UNIX | Not needed for the interview. Skim if you want C practice |
| [News (errata and book news)](https://pages.cs.wisc.edu/~remzi/OSTEP/combined.html) | Version history. The top entry says the chapters are slowly moving to version 1.10 | Nothing to study. Useful to know that chapter text can differ slightly between versions |
| For Teachers (the "INSTRUCTORS" note on the main page) | Link to the chapters directly rather than copy them. Class-preparation notes are available on request by email | Nothing to study |

## How to study this folder

1. Read the lesson. Run each script yourself with `python3 file.py`.
2. Do the MCQs without looking. Then read the answer.
3. Say the "Say it like this" box out loud.
4. Do the linked question files in [../../example-questions/00-index](../../example-questions/00-index.md).

Priority for the Rubrik system-coding round, by my reading of Rubrik's interview document and the SDE2 research pack: 07 (time-keeping, with logical clocks, clock functions and the idle-key purge) and 11 (paging and TLBs, with the shootdown and multi-level walk follow-ups) first, then 02, 03, 04, then 05 and 06. [GUESS: this order is my judgment; the documents list the topics but do not rank them.]

## Which simulators were run (Part B)

Read each lesson's text for the exact state; this is what I found when I wrote this note. Run: `relocation.py` and `segmentation.py` (lesson 09), `malloc.py` (lesson 10), `paging-policy.py`, `paging-multilevel-translate.py` and `mem.c` (lesson 13). Read only: `paging-linear-translate.py` (lesson 11) and `paging-multilevel-translate.py` in lesson 12 (it is run in lesson 13).
