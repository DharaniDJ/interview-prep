# AL-1 log: algorithm lessons 01-08 and index

Date: 2026-12-07. Python 3.12.9. Each script was run with `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>`.

## Files written (all under `algorithm-coding/lessons/`)

00-index.md, 01-how-to-solve-in-the-interview.md, 02-big-o-time-and-space.md, 03-arrays-strings-two-pointers-sliding-window.md, 04-prefix-sums-and-difference-arrays.md, 05-hash-tables-and-hash-functions.md, 06-linked-lists.md, 07-stacks-queues-deques-monotonic.md, 08-heaps-and-priority-queues.md.

## Script runs

| Lesson | Scripts | Result |
|---|---|---|
| 01 | 1 (two-sum brute vs fast, stress test) | PASS |
| 02 | 1 (step counts, doubling array, fib calls, recursion limit) | PASS |
| 03 | 1 (pointers, windows, stress tests vs brute force) | PASS |
| 04 | 1 (prefix sums, subarray sum k, difference array, 2D) | PASS |
| 05 | 1 (chained map, probing map with tombstones, hashes, `__hash__`/`__eq__`, dict growth) | PASS |
| 06 | 1 (list ops, Floyd, DList) | PASS |
| 07 | 1 (stack, queue, monotonic, deque, circular queue, stress tests) | PASS |
| 08 | 1 (heap, top-k, merge k, median, lazy delete, stress tests) | PASS |

The real output is pasted under each code block as "Test run". Scripts stored in my scratch `run/` folder.

## Sources read

- Rubrik interview doc PDF (text extracted with PDFKit): Algo Coding, How to Prepare, Dos and Don'ts.
- SDE2 research pack PDF (extracted): grep for DSA tiers, bank B, "How to practise DSA here". I did not read it end to end.
- 00-ai-rules.md: first 60 lines only (sections 1-5). Sections 10 and 11 were not re-read; I followed the task's rules instead.
- CPython `Objects/dictobject.c`, 3.12 branch, via raw.githubusercontent.com (selective fetch on USABLE_FRACTION): used for dict facts.
- Python data model page https://docs.python.org/3/reference/datamodel.html (selective fetch on `object.__hash__`, PYTHONHASHSEED).
- doocs/leetcode folder listings via the GitHub API, ranges 0000-0099, 0100-0199, 0200-0299, 0300-0399, 0500-0599, 0600-0699, 0700-0799, 1000-1099: used to check every LeetCode number printed (1, 3, 11, 15, 19, 20, 21, 23, 25, 49, 76, 84, 128, 141, 142, 143, 146, 155, 206, 209, 215, 217, 232, 234, 238, 239, 242, 295, 303, 347, 355, 394, 503, 525, 560, 621, 703, 739, 1046, 1094). leetcode.com itself was blocked by a Cloudflare page.
- OSTEP links: none opened. This item is algorithms, not OS.

## Observed facts used in the text

- `sys.getsizeof` of a growing int-key dict jumped at the 6th, 11th and 22nd key (224, 352, 632, 1168 bytes) on Python 3.12.9. This matches usable size 5, 10, 21 from the source comments.

## Marked [GUESS] in the lessons

- What some question files contain, where I only had the name or a one-line pack note: T04, T02, T05, T01, D05, D06, B01, B15 (2D difference array part), the B11/F04/F06/T01 rows of the index map.
- UMPIRE origin; Python-speed step estimate; Java HashMap treeifying.
- Not re-opened: CLRS, heapq docs, deque docs. Marked "from memory" where used.

## Skipped or not checked

- Question files do not exist yet, so I linked them by manifest names and did not check their contents.
- Lessons 09-23 are other authors' files. Index links to them by manifest name.
- Index map rows may differ from what the question files actually use.
- No critic review round, no subagents. No git add, commit or push.
- Lesson text was not run through a spell or style checker. Em-dash and buzzword check was by eye only.
