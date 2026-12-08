# fix-al-1 log: RV-6 applied to lessons 01-08 and the index

Date: 2026-12-07. Python 3.12.9. Files changed: `algorithm-coding/lessons/00-index.md` and `01` to `08` only. Read in full first: `_review/review-rv-6.md`.

## Findings

| Finding | Result | What I did |
|---|---|---|
| 00-index-1 (27 rows differ) | Fixed | Section 4 rows set to the review's "change to" list, question file's lessons first. Extra notes line for the rows that keep a lesson (B04, B10, B16, B18, T02, T04). T09 stays 06, 23 and is marked [GUESS] (its file links no lesson) |
| 00-index-2 | Fixed | Deleted the "link may not open" sentence |
| 00-index-3 | Fixed | [GUESS] sentence replaced by "Checked against the question files on 2026-12-07; where a row differs, the question file wins" |
| 00-index-4, index row 5 | Fixed | Section 5 now lists "Follow-ups with spoken answers" and "Sources" |
| 00-index-5, A-1 | Done with G01/G02 instead of N01 (as told) | Section 3 Dijkstra and A* rows link G01 and G02. Rows for sorting, hashing, DFS, BFS, trie link G05, G06, G04, G03. Section 4 has rows G01 to G06. Lesson numbers in those G rows are my plan [GUESS], since the files do not exist yet |
| 01-1, A-8 | Fixed | New section "A 45-minute plan": minute table with a spoken line per step, plus a "if the clock runs out" table |
| 01-2 | Skipped | UMPIRE origin: no source named in the review, so the [GUESS] stays |
| 01-3 | Fixed | Heading is now "Worked example with code" |
| 02-1 | Fixed | The same-line comments in 02 (one in the script, two in the text block) moved above the line. The review said 3 and the file had 3 |
| 02-2, 02-3 | Skipped | Review says no change |
| 03-1 | Fixed | T04 [GUESS] removed. Row cites the T04 file's own "Sort plus two pointers" |
| 04-1 | Fixed | Added a "Complexity" heading over the table |
| 04-2 | Partly | B15 row now says the B15 file uses 2D prefix sum plus difference array, and that the file marks its own prompt as [GUESS]. B01 row removed from 04 |
| 05-1 | Fixed | 5 same-line comments moved above |
| 05-2, A-9 | Fixed | New section "Follow-ups with spoken answers" and a second script: hash flooding (counts equality calls, 4950 vs 19900), `PYTHONHASHSEED` (run in new processes), `hash(-1) == hash(-2)`, consistent hashing ring. The reason for -1 to -2 is from my knowledge of CPython and is labelled so; the script checks only the values |
| 05-3 | Fixed | D05 and D06 rows read from their files, tags dropped |
| 05-4 | Skipped | Java HashMap treeify: no source named, tag stays |
| 05 "no brute-force heading, no complexity table" | Fixed | New section "Brute force, better, and the cost table" |
| 06-1 | Fixed | 3 comments moved above |
| 06-2 | Fixed | New "Brute force, then better" table; complexity table already existed |
| 07-1 | Fixed | T02 row now says 2D grid simulation, stack only for the 1D string version, tag removed |
| 07-2 | Fixed | "Complexity" heading added |
| 08-1 | Fixed | Comment in `KthLargest` says to assume at least k numbers and ask |
| 08-2 | Fixed | T05 and T01 rows read from their files, tags dropped (T01 needs no heap) |
| 08-3 | Fixed | "Complexity" heading added |
| 6-1 Follow-ups | Fixed for 01 to 08 | Section "Follow-ups with spoken answers", 5 questions each |
| 6-2 same-line comments (my files) | Fixed | 02, 05, 06 (11 lines). Other lessons are not mine |
| 6-3 real values printed | Fixed | 01, 03, 04, 06, 07, 08 now print 4 to 5 real values before "all ok". 02 and 05 already did |
| 6-4 Sources | Already present in 01 to 08 | No change |
| Rows for B11, D07 added | Fixed | 07 links B11 (Ping Log queue), 08 links D07; 01 links F01; 03 links T02; 05 links F03; 08 and 07 link G05 and G04 |

## Not changed on purpose

- No [GUESS] was turned into a fact without opening the named source. Remaining tags: 02 (speed estimate, `+=` optimization), 01 (UMPIRE), 05 (Java), 04 (B15 form), index (T09, G rows).
- I did not open leetcode.com or the other lessons. I did not re-open the question files beyond the heads and greps listed in my notes (T04, B15, B01, T05, T01, B11, D07, F01, F03, B04, T02).

## Run results

Command: `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`. Output pasted under "Test run" in each lesson.

| Lesson | Script | Result |
|---|---|---|
| 01 | 1 | PASS |
| 02 | 1 | PASS |
| 03 | 1 | PASS |
| 04 | 1 | PASS |
| 05 | 1 (hash maps) | PASS |
| 05 | 2 (follow-ups: flooding, seed, ring) | PASS. Printed: eq calls 4950 and 19900; hash(-1), hash(-2) = -2 -2; seed 1 vs 2 differ True; ring moved 477 of 2000 keys, hash mod N moved 1488 |
| 06 | 1 | PASS |
| 07 | 1 | PASS |
| 08 | 1 | PASS |

## Link check

223 relative links in the 9 files were checked against disk. All resolve, except 9 links to the 6 files `G01` to `G06` in `../example-questions/` (in 00-index, 05, 07, 08). Those files do not exist yet, as expected.
Names used: G01-dijkstra-shortest-path, G02-a-star-grid-pathfinding, G03-trie-prefix-search, G04-bfs-dfs-grid-and-graph, G05-quicksort-mergesort-from-scratch, G06-hash-table-from-scratch (taken from `example-questions/00-index.md`).
No em dash and no banned word was found in the nine files. No git add, commit or push. No subagents.
