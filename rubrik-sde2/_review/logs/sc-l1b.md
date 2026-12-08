# Log: SC-L1b (OSTEP memory virtualization, Python memory, CPU caches)

Date: 2026-12-07. Owner: SC-L1b. Python 3.12.9. No git commands run. No subagents.

## Files written (all under `R/system-coding/lessons/1-virtualization/`)

| File | OSTEP chapters | Script run | Result |
|---|---|---|---|
| 08-address-spaces-and-memory-api.md | 12, 13, 14 | toy address space, toy heap with leak/double-free checks, real libc malloc via ctypes | pass |
| 09-address-translation-and-segmentation.md | 15, 16 | base/bounds, segmentation, asserts cross-checked with relocation.py and segmentation.py output | pass |
| 10-free-space-management.md | 17 | free list (first/best/worst/next, split, coalesce), buddy, slab-style cache | pass |
| 11-paging-and-tlbs.md | 18, 19 | linear page table, LRU TLB with ASID, AMAT, 70% array example | pass |
| 12-advanced-page-tables.md | 20 | two-level table, size math, inverted table | pass |
| 13-swapping-mechanisms-and-policies.md | 21, 22 | OPT/FIFO/LRU/RAND/CLOCK, Belady, AMAT with disk, dirty pages, working set | pass |
| 14-complete-vm-systems.md | 23, 24 | demand zero, COW fork, segmented FIFO, x86-64 and huge page math | pass |
| 15-python-memory-heap-stack-gc.md | none (links 13, 14, 17) | refcount, cycle GC, recursion limit, getsizeof, list growth, tracemalloc | pass |
| 16-cpu-caches-locality-false-sharing.md | none (links 19, 22, 24) | set-associative cache sim, 2-core MSI sim, AMAT; two timing lines printed, not asserted | pass |
| 17-virtual-machines-appendix.md | VMM appendix (dialogue + B.1 to B.6) | trap-and-emulate, shadow page table, PID namespace toy | pass |

Each lesson has: chapter names at top, plain words, analogy, diagram (ASCII and Mermaid), OSTEP ideas, worked numbers, one runnable script with asserts and its real output pasted under "Test run", common mistakes, interview section (question links by manifest name, 5 MCQs with answers, follow-ups) and a "Say it like this" box. Output in each file was produced by running the script with `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py` (exit code shown in the file; all 0). Final re-run of all ten scripts after building: all exit 0.

Script issues found and fixed while running: l15 first failed because a constant string `"x"*1000` is one shared object (fixed with distinct strings); l17 first failed on a wrong trap count (4, not 5). l08 to l14 passed first time.

## Sources read

OSTEP PDFs (downloaded with curl from https://pages.cs.wisc.edu/~remzi/OSTEP/, text extracted with PDFKit; I read the parts used and skimmed the rest):
- dialogue-vm.pdf (ch. 12)
- vm-intro.pdf (ch. 13)
- vm-api.pdf (ch. 14)
- vm-mechanism.pdf (ch. 15)
- vm-segmentation.pdf (ch. 16)
- vm-freespace.pdf (ch. 17)
- vm-paging.pdf (ch. 18)
- vm-tlbs.pdf (ch. 19)
- vm-smalltables.pdf (ch. 20)
- vm-beyondphys.pdf (ch. 21)
- vm-beyondphys-policy.pdf (ch. 22)
- vm-complete.pdf (ch. 23)
- vm-dialogue.pdf (ch. 24 summary dialogue)
- dialogue-vmm.pdf (VMM appendix dialogue)
- vmm-intro.pdf (VMM appendix)

Code and simulators (cloned github.com/remzi-arpacidusseau/ostep-code and ostep-homework, depth 1):
- ostep-code: the only vm-* folder is vm-intro (Makefile, README.md, va.c); I read va.c. There is no other ostep-code folder for chapters 15 to 22.
- ostep-homework: vm-mechanism/relocation.py (ran), vm-segmentation/segmentation.py (ran), vm-paging/paging-linear-translate.py (ran, printed header only), vm-beyondphys-policy/paging-policy.py (ran with LRU), vm-freespace/malloc.py (README read, not run), vm-smalltables/paging-multilevel-translate.py (README listed, not run), vm-beyondphys/mem.c (source read, not run).

Other pages opened:
- https://gist.githubusercontent.com/jboner/2841832/raw (latency numbers; used in lesson 16)
- https://gist.githubusercontent.com/hellerbarde/2843375/raw (same table, shorter)
- https://man7.org/linux/man-pages/man7/namespaces.7.html (lesson 17)
- https://docs.python.org/3.12/library/sys.html (getsizeof, getrefcount, getrecursionlimit; lesson 15)
- https://docs.python.org/3.12/library/gc.html (generations, collect; lesson 15)
- /Users/nvchinta/.kiro/crew/workspace/interview-prep/00-ai-rules.md (rules)

## Facts checked against sources (examples)
- 70% TLB hit rate, VA 21 to PA 117, 4 MB page table per process, 192 B vs 1 KB two-level table, 34920 and 27 KB segmentation examples, base/bounds 19384 example, strategy example 10/30/20 request 15, OPT 54.5%, FIFO 36.4%, Belady 9 vs 10 faults, AMAT 1 ms and 10.1 us, x86-64 4 levels and 48 bits, 2Q active list about two thirds: all from the chapters.
- Simulator cross-checks asserted in code: relocation.py -s 1 (VA 261 to 14145), segmentation.py -a 128 -p 512 -b 0 -l 20 -B 512 -L 20 -s 0 (VA 108 to 492, four violations).
- List growth sizes (56, 88, 120, 184, 248, 312, 376) measured on this machine; growth formula fits those numbers and is labeled an observation, not a promise.

## Marked as general knowledge or guess in the lessons (not from a source I opened)
- 64-byte cache line size, MSI/MESI details, cgroups, container start time, nested page tables, JVM comparison table, pymalloc arenas, `__del__` behaviour after 3.4.
- Lesson 16 analogy scale (0.5 ns = 1 second) is my own arithmetic from the gist numbers.
- Lesson 17 backup follow-up and server consolidation numbers are marked [GUESS].
- No invented names, no URLs invented, no LeetCode numbers printed.

## Links to files by manifest name (may not exist yet)
A18, A06, T09, B10, B18, A17, A05, A14, A16, D02, M01, plus lessons 2-concurrency/03-locks and 04-lock-based-data-structures, and 00-index of this folder.

## Skipped or not checked
- Did not run malloc.py, paging-multilevel-translate.py, mem.c, va.c; read READMEs or source only.
- Did not read every page of every chapter; used the sections named above and grep for numbers.
- No threaded code in my lessons (false sharing is simulated; I say why Python threads cannot show it). So the thread-library rule was not exercised.
- No hardware vendor manual opened for cache sizes or real latencies; lesson 16 uses the 2012-era table with a warning.
- MCQ answers were worked by hand; the Python scripts do not test the MCQs.
- Did not check that other authors' files exist or that relative links resolve.
