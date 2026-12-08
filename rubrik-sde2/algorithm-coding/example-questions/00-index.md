# Algorithm questions: index and practice order

Part of the Rubrik SDE2 prep. Back to [start here](../../00-start-here.md). Lessons for these patterns are in [algorithm-coding/lessons](../lessons/00-index.md).

## How to read this page

- **ID** is the file name prefix. `B`, `F` and `D` IDs follow the numbers in the SDE2 research pack (sections 5, 6 and 7). `T` is a Tier 3 practice problem from the pack's Tier 3 list. `S00` is the sample question in the Rubrik interview doc.
- **Difficulty** is what the pack reports. The pack's DSA table lost its row layout when I extracted the PDF text. B1 has its rating next to the row, and 17 more ratings follow as a list for B2 to B18. The count matches (17 ratings for 17 rows), so I matched them by order. The review RV-7 checked the same count. The F, D and T rows have no rating in the pack.
- **Secondary** = the pack marks the source as secondary (not a direct candidate report). The pack says only LC 1242, 2249, 715, 146, 1146, 2193 and 276 were corroborated by a candidate report. Tier 3 items are breadth only.
- Pattern names are my labels.

## All algorithm questions

| ID | Title | Pattern | Pack difficulty | Secondary? | File |
|---|---|---|---|---|---|
| S00 | Insert a node in a left-complete binary tree | tree shape, bit path | sample question (not rated) | no (Rubrik doc) | [S00](S00-insert-left-complete-binary-tree.md) |
| B01 | Count lattice points inside circles (1e3 circles, coords to 1e5; about 12 s in Python for 1,000 big circles) | geometry, column sweep, merge intervals | Medium | no | [B01](B01-count-lattice-points-in-circles.md) |
| B02 | Min absolute difference in the last K items of a stream | sorted window, bisect, lazy-delete heap | Medium-hard (two reports) | no | [B02](B02-min-abs-difference-last-k-stream.md) |
| B03 | Range Module (LC 715 style) | interval list, segment tree | Hard | no | [B03](B03-range-module-segment-tree.md) |
| B04 | Random 1..N with no repeat | array swap, Fisher-Yates | Medium | no | [B04](B04-random-1-to-n-no-repeat.md) |
| B05 | Random generator for a range with a custom shuffle | Fisher-Yates, bias | Not rated | no | [B05](B05-random-range-custom-shuffle.md) |
| B06 | BST: insert, search, delete, inorder | BST, recursion vs iteration | Easy-medium | no | [B06](B06-bst-implementation-inorder.md) |
| B07 | Merge overlapping intervals + memory management | intervals, free list, coalescing | Easy | no | [B07](B07-overlapping-intervals-memory.md) |
| B08 | Minimum moves to make a palindrome | two pointers, greedy | Hard | yes | [B08](B08-min-moves-make-palindrome.md) |
| B09 | Paint Fence | 1-D DP | Medium, DP | yes | [B09](B09-paint-fence.md) |
| B10 | LRU Cache | hash map + doubly linked list | Medium | no | [B10](B10-lru-cache.md) |
| B11 | Unnamed OA patterns: DP on strings (B11), B12 and B14 representatives, all [GUESS] | DP on strings | Medium-hard | no | [B11](B11-unnamed-oa-patterns.md) |
| B12 | Minimum-cost array splitting (OA, representative) | DP over split points | Medium DP (secondary) | yes | [B11](B11-unnamed-oa-patterns.md) |
| B14 | "Ping Log" (named only, representative) | sliding window, deque | Not rated | no | [B11](B11-unnamed-oa-patterns.md) |
| B13 | LCA with binary lifting | trees, binary lifting | Hard (senior loop) | no | [B13](B13-lca-binary-lifting.md) |
| B15 | Stamping the grid | 2-D prefix sums | Hard | yes | [B15](B15-stamping-the-grid.md) |
| B16 | Interval merge + line sweep + multiset | sweep line | Medium-hard | no | [B16](B16-interval-merge-line-sweep.md) |
| B17 | Smallest-difference pair from two arrays | sort + two pointers | Medium | yes | [B17](B17-smallest-difference-pair.md) |
| B18 | Snapshot Array | version list + binary search | Medium | yes | [B18](B18-snapshot-array.md) |
| F01 | Min swaps to make a binary string a palindrome | counting, greedy | not rated in pack | no | [F01](F01-min-swaps-binary-palindrome.md) |
| F02 | OA trees and partition DP patterns | trees, partition DP [GUESS] representative | not rated in pack | no | [F02](F02-oa-trees-and-partition-dp-patterns.md) |
| F03 | Distribute elements into two arrays II (LC 3072) | ordered counting (BIT or sorted structure) | not rated in pack | no | [F03](F03-distribute-elements-two-arrays-ii.md) |
| F04 | Minimum replacements to sort (LC 2366) | greedy array splitting | not rated in pack | no | [F04](F04-minimum-replacements-to-sort.md) |
| F05 | Bitmask subset selection | bitmask [GUESS] representative | not rated in pack | no | [F05](F05-bitmask-subset-selection.md) |
| F06 | Two-player game | game DP [GUESS] representative | not rated in pack | no | [F06](F06-two-player-game.md) |
| D04 | Leaderboard: add_score, get_rank, top_k | design, heap or tree | not rated in pack | yes | [D04](D04-leaderboard.md) |
| D05 | Directory tree total sizes | tree, DFS | not rated in pack | yes | [D05](D05-directory-tree-sizes.md) |
| D06 | Template variable expansion | recursion, cycle detection | not rated in pack | yes | [D06](D06-template-variable-expansion.md) |
| D07 | App install order and cycles | topological sort | not rated in pack | yes | [D07](D07-app-install-order-cycles.md) |
| G01 | Dijkstra shortest path | weighted graph, heap | Rubrik doc topic, not a pack row; not rated in pack | no | [G01](G01-dijkstra-shortest-path.md) |
| G02 | A* grid pathfinding | heuristic search | Rubrik doc topic, not a pack row; not rated in pack | no | [G02](G02-a-star-grid-pathfinding.md) |
| G03 | Trie prefix search | trie, autocomplete | Rubrik doc topic, not a pack row; not rated in pack | no | [G03](G03-trie-prefix-search.md) |
| G04 | BFS and DFS on grids and graphs | BFS, DFS, cycle detection | Rubrik doc topic, not a pack row; not rated in pack | no | [G04](G04-bfs-dfs-grid-and-graph.md) |
| G05 | Quicksort and mergesort from scratch | sorting, quickselect | Rubrik doc topic, not a pack row; not rated in pack | no | [G05](G05-quicksort-mergesort-from-scratch.md) |
| G06 | Hash table from scratch | hashing, chaining, open addressing | Rubrik doc topic, not a pack row; not rated in pack | no | [G06](G06-hash-table-from-scratch.md) |
| G07 | Bit manipulation classics | bits, math | Rubrik doc topic, not a pack row; not rated in pack | no | [G07](G07-bit-manipulation-classics.md) |
| T01 | Maximum points after enemy battles (LC 3207) | greedy | not rated in pack | Tier 3 breadth | [T01](T01-maximum-points-after-enemy-battles.md) |
| T02 | Candy Crush (LC 723) | simulation | not rated in pack | Tier 3 breadth | [T02](T02-candy-crush.md) |
| T03 | Random pick with weight (LC 528) | prefix sums + binary search | not rated in pack | Tier 3 breadth | [T03](T03-random-pick-with-weight.md) |
| T04 | 3Sum and 4Sum (LC 15 and LC 18) | sort + two pointers | not rated in pack | Tier 3 breadth | [T04](T04-3sum-and-4sum.md) |
| T05 | Task scheduler (LC 621) | greedy, counting | not rated in pack | Tier 3 breadth | [T05](T05-task-scheduler.md) |
| T06 | Scramble string (LC 87) | memoised recursion | not rated in pack | Tier 3 breadth | [T06](T06-scramble-string.md) |
| T07 | Remove invalid parentheses (LC 301) | BFS or backtracking | not rated in pack | Tier 3 breadth | [T07](T07-remove-invalid-parentheses.md) |
| T08 | Smallest string with swaps (LC 1202) | union-find + sort | not rated in pack | Tier 3 breadth | [T08](T08-smallest-string-with-swaps.md) |
| T09 | Design memory allocator (LC 2502) | simulation, free list | not rated in pack | Tier 3 breadth | [T09](T09-design-memory-allocator.md) |
| T10 | Design circular queue (LC 622) | ring buffer | not rated in pack | Tier 3 breadth | [T10](T10-design-circular-queue.md) |

The G rows are the Rubrik doc's Algo topics, not pack rows. G01 to G07 are all on disk.

One problem lives in one file. B11 holds B11, B12 and B14. The pack's design numbers map to system-coding files: D1 is in A06, D3 is in A16 and D8 is in A17. B18 links to the system-coding A17 (snapshot map), T09 links to A18 (memory allocator), and T10 links to A16 (two queues in one array). Those system-coding files are in [../../system-coding/example-questions/00-index.md](../../system-coding/example-questions/00-index.md).

The pack's Tier 1 and Tier 2 lists put the "last-K minimum difference" (B02) and the DSA patterns (segment-tree range updates, interval merge with line sweep, DP on strings, geometry counting with large limits, hash map plus binary search) in the "very likely" tier. The pack's own advice: practise medium-hard problems under stricter limits than the public version, state and defend the complexity, and build a data structure by hand when libraries are not allowed.

## Practice order

I order by: first the questions the pack puts in Tier 2 or that the Rubrik doc names, then by how much each one teaches the next. Do each in a 45-minute timer. Run the code, then explain it out loud with the "Say it like this" script.

| # | Questions | Why this order |
|---|---|---|
| 1 | S00, B06 | Named in the Rubrik doc. Trees. Warm-up for recursion and loops. |
| 2 | B07, B16 | Intervals. B07 also gives the memory-management talk. |
| 3 | B02, B17, B18 | Sorting, bisect, and version lists. B02 is in the pack's "very likely" list. |
| 4 | B04, B05, T03 | Randomness: Fisher-Yates, bias, weighted picks. |
| 5 | B01, B15 | Large limits: change the loop from points to columns, and prefix sums in 2-D. |
| 6 | B03 | Segment tree. Hard. Do it after intervals (B07) because the list version comes first. |
| 7 | B10, D04, T10 | Design-style data structures. |
| 8 | B13, B08, B09, B11 | Binary lifting, palindromes, DP. |
| 9 | F01 to F06 | OA-style sets. Time yourself at 20 minutes each. |
| 10 | D05, D06, D07 | Design-style questions from the secondary sources. |
| 11 | G01 to G07 | Dijkstra, A*, tries, BFS and DFS, sorting, hashing, bit tricks. The Rubrik doc names these topics; they come after D07 and before the T files. |
| 12 | T01, T02, T04 to T09 | Breadth only (Tier 3). Read the solution, then code from memory once. |

The pack says to spend about 50% of the time on System Coding, then debugging, then algorithms and OA. So keep this list short and steady: a few questions per week, not a full day each. The pack's own practice sequence ends with "timed long-statement tree, interval and DP sets; hard trees including binary lifting", which matches items 2, 8 and 9 (item 9 is the OA sets). I did not copy the pack's week-by-week plan here. See [start here](../../00-start-here.md) for the combined plan.

## Rubrik doc Algo topics

The Rubrik doc lists these Algo Coding topics: data structures and algorithms; sorting and searching (QuickSort, MergeSort, Binary Search); hash tables and hash functions; graphs and trees (DFS, BFS, Dijkstra's, A*, Trie); dynamic programming and recursion; bit manipulation and math. Where each one is practised:

| Topic | Question files | Status |
|---|---|---|
| Sorting: QuickSort, MergeSort | [G05](G05-quicksort-mergesort-from-scratch.md) | file on disk |
| Binary search | [B17](B17-smallest-difference-pair.md), [B18](B18-snapshot-array.md), [T03](T03-random-pick-with-weight.md) (prefix sums + binary search), [F02](F02-oa-trees-and-partition-dp-patterns.md) (binary search on the answer) | inside other files |
| Hash tables and hash functions | [G06](G06-hash-table-from-scratch.md), plus a dict in [B10](B10-lru-cache.md) | G06 file on disk |
| DFS and BFS | [G04](G04-bfs-dfs-grid-and-graph.md). [D07](D07-app-install-order-cycles.md) and [T07](T07-remove-invalid-parentheses.md) touch graphs and BFS, but they are not plain BFS or DFS questions | G04 file on disk |
| Dijkstra | [G01](G01-dijkstra-shortest-path.md) | file on disk |
| A* | [G02](G02-a-star-grid-pathfinding.md) | file on disk |
| Trie | [G03](G03-trie-prefix-search.md) | file on disk |
| Dynamic programming and recursion | [B09](B09-paint-fence.md), [B11](B11-unnamed-oa-patterns.md), [F02](F02-oa-trees-and-partition-dp-patterns.md), [F06](F06-two-player-game.md), [T06](T06-scramble-string.md) | full |
| Bit manipulation and math | [G07](G07-bit-manipulation-classics.md), plus light use in [S00](S00-insert-left-complete-binary-tree.md) (bit path), [F05](F05-bitmask-subset-selection.md), [B04](B04-random-1-to-n-no-repeat.md), [B05](B05-random-range-custom-shuffle.md) | G07 file on disk, plus the light use in the other files |
| Complexity analysis | every question file, section "Complexity" | full |

## Honesty notes

- Titles and patterns for F, D and T rows come from the manifest and the pack's one-line descriptions.
- The pack itself names LC 2249, 715, 146, 1146, 2193, 276, 1242, 3072 and 2366. I did not open leetcode.com for any number.
- The F, T and G files say they checked their LeetCode numbers and titles against the doocs/leetcode GitHub mirror (README_EN files), not leetcode.com. F02, F03, F04, F05, F06 and T01 to T10 state this in their first lines. The D files print no LeetCode number.
- G07 prints six LeetCode numbers in its first lines: 136 "Single Number", 231 "Power of Two", 338 "Counting Bits", 190 "Reverse Bits", 191 "Number of 1 Bits", 78 "Subsets". It says it checked them in the doocs/leetcode GitHub mirror, not on leetcode.com. The review did not re-check them.
- The reviewer RV-8 re-checked eight of those numbers against the same mirror (3207, 2502, 723, 1125, 87, 486, 2366, 622). The others (3072, 543, 410, 132, 124, 528, 15, 18, 621, 301, 1202) were not re-checked by the review.
- F02, F05 and F06 name representative problems that the pack does not name. They are marked [GUESS].
