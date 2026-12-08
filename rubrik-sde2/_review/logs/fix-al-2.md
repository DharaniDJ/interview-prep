# fix-al-2: RV-6 applied to lessons 09-16

Files: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2/algorithm-coding/lessons/09-sorting.md` to `16-tries.md`. No index touched. Scripts: `/Users/nvchinta/.kiro/crew/scratch/1b5c1a40/al2/`.

## Findings

| Finding | Result |
|---|---|
| 09-1 (medium) quickselect | Fixed. `quickselect` (random pivot, 3-way) in the script, table row, dry run on `[3,2,1,5,6,4]`, test vs `sorted` on 300 random lists for every k. |
| 09-2 (low) external sort | Fixed. Spoken answer in section 12. Still tagged [GUESS] (standard idea, no source). |
| 09-3, A-12 | Fixed. Section 12 Follow-ups: 100 GB sort, quick vs merge in practice, k-th largest in O(n), stability. |
| G05 link in 09 | Link written by name. File not on disk yet (see link check). |
| 10-1, 10-2 (low) | Fixed. Section 12: rotated with duplicates, 2D matrix, overflow, monotone check. The 2D matrix practice item was not added as a separate item; it is a follow-up answer. |
| 11-1 (low) same-line comment | Fixed. |
| 11-2 (low) A18 [GUESS] | Fixed. I opened A18 and grepped bit, bitmap, mask: no hit. Guess removed and the lesson says so. |
| 11-3 (medium) n <= 20 signal | Fixed. Signal bullet added; F05 link already there. Section 12 added. |
| 12-1 (low) same-line comments (2) | Fixed. |
| 12-2 (low) follow-ups | Fixed. Section 12: uniform proof, lazy Fisher-Yates with dict for 1e9, reservoir proof, weighted pick with updates. |
| 12-3 (low) complexity, talk track | Already present (table in section 6, "Say it like this"). No change. |
| 13-1 (low) same-line comments in pseudo-code | Fixed (moved above). |
| 13-2 (low) recursion crash [GUESS] | Tested once (`deep.py`, Python 3.12.9, this Mac): limit 1e7, depth 1e4, 1e5, 1e6 worked; 1e7 gave RecursionError. No crash seen. Lesson says that and that other versions were not tested. N-Queens bound: kept as [GUESS] (the review says general knowledge). |
| 13-3 (low) D06 tag | Fixed. I opened D06: DFS with a stack of names. Tag dropped. |
| 14-1 (low) same-line comments (5) | Fixed. |
| 14-2 (medium) follow-ups | Fixed. Section 12: why O(log n), deletes with size counter, balance, B-tree, deep chain. S00 code is still only linked, as the review said. |
| 14-3 (low) B-tree [GUESS] | Kept as [GUESS]. |
| 15-1 (medium) kth past the height | Fixed. `k = min(k, depth[v])`. Test: 16-chain `kth(15,16)==0`, `kth(15,10**9)==0`; 100 random trees x 30 queries with k up to 2n vs climbing parent by parent. Text explains the bug. |
| 15-2, A-10 | Fixed. Section 12: k-th ancestor, distance (asserted: 5), changing tree, memory. Tarjan/Euler [GUESS] kept. |
| 16-1 (low) empty prefix | Fixed. `size` counter; `count_prefix("")` returns it. Random test with inserts and deletes on prefixes `""`, a, b, ab, ba, aab vs brute force, 200 runs. |
| 16-2 (low) same-line comments (3) | Fixed. |
| 16-3 (low) B11, D06, D02 tags | Fixed. Opened B11 (edit distance), D06 (DFS), D02 (dict of children per path part, a directory tree). B11 and D06 lines removed; D02 line now states what it is. |
| 16-4 (low) memory table | Already present. Added real node counts to the printed output. |
| G03 link in 16 | Link written by name, in "How it shows up" and in follow-up Q1. File not on disk yet. |
| A-2, A-10, A-12 (section 7) | Done as above. |
| 6-2 same-line comments in my files (11, 12, 13, 14, 16) | All moved. Final scan of every code block in 09-16 finds none. |
| 6-3 one-line "Test run" | Fixed. Each block prints 2 to 3 real values; pasted under "Test run". |
| 6-1 follow-ups | Fixed for 09-16. |

[GUESS] tags left: 09 (2), 13 (1), 14 (2), 15 (2): standard knowledge, no source named by the review. No tag was replaced without opening a source.

## Run results (`perl -e 'alarm shift; exec @ARGV' 60 python3 file.py`)

| Script | Result | Time |
|---|---|---|
| c09_sort.py | PASS | 0.2 s |
| c10_bs.py | PASS | 0.1 s |
| c11_bits.py | PASS | 0.1 s |
| c12_math.py | PASS | 0.1 s |
| c13_rec.py | PASS | 0.1 s |
| c14_tree.py | PASS | 0.1 s |
| c15_lca.py | PASS | 0.2 s |
| c16_trie.py | PASS | 0.1 s |
| deep.py (recursion depth test) | ran; RecursionError at 1e7 as expected | n/a |

Real output was re-pasted into each lesson by the build script.

## Link check

Every relative `.md` link in lessons 09 to 16 resolves, except two:
- `../example-questions/G05-quicksort-mergesort-from-scratch.md` (in 09). Not on disk when I checked (twice, 60 s apart).
- `../example-questions/G03-trie-prefix-search.md` (in 16). Same.
I took the two names from `_review/review-rv-7.md` lines 194 and 196. Both files are being written by another author. Re-check after they land. If the names change, edit the links in 09 and 16.

## Skipped or not checked
- Old kth bug was not re-run on the old code; I rely on the review's evidence and the new tests.
- Memory numbers in 15 Q4 are an estimate, marked so.
- No git, no subagents. No LeetCode numbers added.
