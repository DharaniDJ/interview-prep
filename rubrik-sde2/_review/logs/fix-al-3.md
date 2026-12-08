# Log: fix-al-3 (apply RV-6 to lessons 17-23)

Read first: `00-ai-rules.md` (sections 3, 4, 10, 11) and all of `_review/review-rv-6.md`.
Scripts and sources are in `$KIROCREW_SCRATCH/c` (`/Users/nvchinta/.kiro/crew/scratch/45c27a32/c`). The lessons were rebuilt from them, and the "Test run" blocks are the real output of the final run.

## Findings and what I did

| Finding | Result |
|---|---|
| 17-1 Sources, analogy heading | Fixed. Added "Real-life analogy" heading and `## 14. Sources`. |
| 17-2 same-line comment | Fixed. Comment now on the line above. |
| 17-3 multi-source BFS | Fixed. Added `multi_source_bfs` and `rotting_oranges`, with text. |
| 17-4 follow-ups | Fixed. Section 13, four spoken answers (print the cycle, BFS vs DFS memory, recursion limit, multi-source). Added `find_cycle_directed`. |
| 18-1 Sources | Fixed (section 13). |
| 18-2 near-constant line | Fixed (one sentence in the complexity text; follow-up on rank plus compression). |
| 18 follow-ups (6-1, A-12) | Fixed. Online edges, smallest order (`topo_smallest`, Kahn with a min-heap), rank plus compression, no edge removal. |
| 19-1 path rebuild, early exit | Fixed. `dijkstra_path` with `prev` map and early exit. |
| 19-2 admissible vs consistent | Fixed. One paragraph that says the code reopens a node when it finds a cheaper cost. |
| 19-3 Sources | Fixed (section 14). |
| 19-4 [GUESS] routing prompt | Kept the [GUESS] (the pack has no Dijkstra row; the review says it stays). Added the G01 and G02 links. |
| 19-5 numbers | Rechecked: the pasted run still shows 92/82 and 46/10. |
| 19 follow-ups | Fixed. Negative edge, Manhattan with diagonals, route, when A* equals Dijkstra. |
| 20-1 LIS, paint fence, partition DP, game DP | Fixed. Added `lis_nlogn`, `paint_fence`, `split_min_largest`, `game_diff`, `lcs_string`, with 4 worked examples. B12's exact problem is not known, so my split example is marked as my own example. |
| 20-2 Sources | Fixed. |
| 20 follow-ups | Fixed. Print the LCS, O(n) space, memo vs table, DP vs greedy. One [GUESS] kept (Hirschberg named from general knowledge). |
| 21-1 multiset | Fixed. `max_active_at_events` (heap, lazy deletion) with a random check. |
| 21-2 Sources, analogy heading | Fixed. |
| 21-3 touching intervals assert | Fixed (`merge([[1,2],[3,4]])`). |
| 21-4 T01 [GUESS] | Settled: I opened T01 (greedy, LC 3207 per its own file) and removed the tag. |
| 21 follow-ups | Fixed (heap vs sweep, sort by end, multiset, touching). |
| 22-1 assign tag, Range Module | Partly. Added `SegTreeAssign` and the "assign tag vs add tag" text, and linked B03, which already has both Range Module solutions (sorted list and dynamic tree). I did not copy B03's code. |
| 22-2 inversions | Fixed. `count_inversions` with a Fenwick tree and compression, random check. |
| 22-3 Sources, analogy heading | Fixed. |
| 22-4 [GUESS] sparse table | Kept (general knowledge). |
| 22 follow-ups | Fixed. Also settled the F03 note: I opened F03 and it uses a Fenwick tree over ranks. |
| 22 [GUESS] kept | Two-Fenwick range add trick (named, not coded). |
| 23-1 Sources, analogy heading | Fixed. |
| 23-2 TimeMap | Fixed. `TimeMap` with a random check. |
| 23-3 thread note | Kept; the follow-up section says the lock guards both dict and list, and no thread code was written. |
| 23-4 D04 | Fixed. D04 link with the Fenwick rank note. |
| 23 follow-ups | Fixed. Thread-safe LRU, TTL (`TTLCache`), doubly linked list, snapshot memory. |
| 6-3 test output prints real values | Fixed in all 8 scripts (BFS distances, orders, popped counts, LIS, game value, and so on). |
| Prev/Next/Index line | Added to each lesson (matches lessons 16 and earlier). |
| A-3 to A-7, A-11, A-12 for 17-23 | All done as above. |
| Low items skipped | None skipped. |

I also fixed the line in lesson 23 that said "Rubrik-style walkthrough" (it was an overclaim). I corrected my own earlier text: 20 example 8 first had a wrong number (228 in my draft script); the brute force and the code both give 222, so the lesson and assert use 222.

## Run results (final run, `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`)

| Script | Lesson | New random brute-vs-optimal check | Result |
|---|---|---|---|
| g17.py | 17 | multi-source BFS vs per-source BFS, directed cycle (and the printed cycle) vs reachability, 300 cases | pass, exit 0 |
| t18.py | 18 | Kahn, DFS and min-heap order vs all permutations; union-find vs a component count, 200 cases | pass, exit 0 |
| d19.py | 19 | Dijkstra, path cost, 0-1 BFS vs Floyd-Warshall, 300 cases | pass, exit 0 |
| a19.py | 19 | A* and Dijkstra vs plain BFS on random grids, 300 cases | pass, exit 0 |
| dp20.py | 20 | LIS, paint fence, split, game, LCS string vs brute force, 200 cases | pass, exit 0 |
| g21.py | 21 | non-overlapping, rooms (3 ways), merge, active max, jump vs brute force, 300 cases | pass, exit 0 |
| s22.py | 22 | inversions vs double loop; assign tree vs list, 500 ops | pass, exit 0 |
| d23.py | 23 | LRU vs `OrderedDict`; snapshot vs copies; TimeMap vs log scan, 300 runs | pass, exit 0 |

## Link check

Every relative link in lessons 17-23 resolves to a file on disk, except three to question files that do not exist yet:
- `../example-questions/G04-bfs-dfs-grid-and-graph.md` (lesson 17)
- `../example-questions/G01-dijkstra-shortest-path.md` and `../example-questions/G02-a-star-grid-pathfinding.md` (lesson 19)

I used the names that the other index files already use. They will resolve when those files are written. Banned-word and em dash scan of 17-23: none found.

## Not done or not checked

- No 00-index edits (AL-1 owns it).
- Mermaid blocks not rendered.
- LeetCode numbers: only those in the pack, plus T01's LC 3207 as stated in its own file. No new numbers were added from memory.
- No thread code, so no 10x thread runs apply.
