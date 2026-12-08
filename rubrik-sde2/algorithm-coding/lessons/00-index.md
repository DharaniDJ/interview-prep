# Algorithm coding lessons: index

This is the lesson set for the Rubrik Algo Coding round (SDE2). All code is Python 3.12. Every code block is a script with asserts and a real test run.

The Rubrik doc lists these Algo Coding topics: Computer Science fundamentals (data structures and algorithms), sorting and searching (QuickSort, MergeSort, binary search), hash tables and hash functions, graphs and trees (DFS, BFS, Dijkstra, A*, trie), dynamic programming and recursion, bit manipulation and math. It asks for LeetCode medium/hard practice, Big-O analysis, 30-45 minute timed solving, and clear assumptions. The SDE2 pack says the round is one medium-hard problem with stricter limits than the public version.

Question files live in [../example-questions/00-index.md](../example-questions/00-index.md). Each lesson links to the questions where it shows up.

## 1. All 23 lessons

| # | Lesson | One line |
|---|---|---|
| 01 | [How to solve in the interview](01-how-to-solve-in-the-interview.md) | Scope a vague prompt, ask questions, UMPIRE, brute force then better, test, talk, take hints, say if you have seen it |
| 02 | [Big-O: time and space](02-big-o-time-and-space.md) | Growth rates, amortized cost, recursion cost, call-stack space, input size to complexity table |
| 03 | [Arrays, strings, two pointers, sliding window](03-arrays-strings-two-pointers-sliding-window.md) | Replace nested loops with pointers that only move forward |
| 04 | [Prefix sums and difference arrays](04-prefix-sums-and-difference-arrays.md) | O(1) range sums, subarray-sum counting, many range updates in O(1) each |
| 05 | [Hash tables and hash functions](05-hash-tables-and-hash-functions.md) | Chaining vs open addressing, load factor, resize, how Python dict works, `__hash__` and `__eq__` |
| 06 | [Linked lists](06-linked-lists.md) | Reverse, merge, slow/fast pointers, cycles, dummy head, doubly linked list |
| 07 | [Stacks, queues, deques, monotonic stack](07-stacks-queues-deques-monotonic.md) | Brackets, next greater element, window max with a deque, circular queue |
| 08 | [Heaps and priority queues](08-heaps-and-priority-queues.md) | Top-k, merge k lists, median of a stream, lazy deletion |
| 09 | [Sorting](09-sorting.md) | QuickSort, MergeSort, stability, counting sort, quickselect, when to sort first |
| 10 | [Binary search](10-binary-search.md) | Search a sorted array, first/last position, search on the answer |
| 11 | [Bit manipulation](11-bit-manipulation.md) | AND/OR/XOR/shifts, masks, bitmask subsets, XOR tricks |
| 12 | [Math and randomness](12-math-and-randomness.md) | GCD, primes, modular math, fast power, random with no repeats, weighted pick, shuffles |
| 13 | [Recursion and backtracking](13-recursion-and-backtracking.md) | Subsets, permutations, pruning, state and undo |
| 14 | [Trees and BST](14-trees-and-bst.md) | Traversals, BST operations, left-complete tree insert, recursion vs iteration |
| 15 | [LCA and binary lifting](15-lca-and-binary-lifting.md) | Lowest common ancestor, jump pointers, O(log n) queries |
| 16 | [Tries](16-tries.md) | Prefix trees for words, prefix search, memory trade-offs |
| 17 | [Graphs: BFS and DFS](17-graphs-bfs-dfs.md) | Graph storage, traversal, components, shortest path in an unweighted graph, grids |
| 18 | [Topological sort and union-find](18-topological-sort-and-union-find.md) | Order with dependencies, cycle detection, merging groups |
| 19 | [Shortest paths: Dijkstra and A*](19-shortest-paths-dijkstra-and-a-star.md) | Weighted shortest paths with a heap, heuristics for A* |
| 20 | [Dynamic programming](20-dynamic-programming.md) | State, transition, memo vs table, 1D/2D/partition/string DP |
| 21 | [Greedy, intervals and line sweep](21-greedy-intervals-and-line-sweep.md) | Merge intervals, overlap counts, sweep events, greedy proofs |
| 22 | [Segment tree and Fenwick tree](22-segment-tree-and-fenwick-tree.md) | Range query and range update with point/range changes in O(log n) |
| 23 | [Design data structures: LRU and snapshots](23-design-data-structures-lru-and-snapshots.md) | LRU cache, snapshot array and map, leaderboards, API design |

Lessons 01-08 are written by AL-1. Lessons 09-16 are by AL-2. Lessons 17-23 are by AL-3.

## 2. Study order

| Step | Lessons | Why this order |
|---|---|---|
| 1 | 01, 02 | Learn the routine and the cost language first. Everything else uses them |
| 2 | 03, 04, 05 | Arrays, prefix sums and hashing solve many easy-to-medium problems |
| 3 | 06, 07, 08 | Core structures: lists, stacks, queues, heaps |
| 4 | 09, 10, 11, 12 | Sorting, binary search, bits, math. Named in the Rubrik doc |
| 5 | 13, 14, 15, 16 | Recursion, trees, LCA, trie. Needed before graphs and DP |
| 6 | 17, 18, 19 | Graphs, topological sort, union-find, Dijkstra, A* |
| 7 | 20, 21 | DP, greedy, intervals. Medium-hard problems live here |
| 8 | 22, 23 | Segment tree, Fenwick, and design problems. Last, because they use earlier lessons |

If you have a short time (see the 4-week plan in the SDE2 pack), do this first: 01, 02, 05, 08, 10, 17, 20, 21, 23, then the Tier 1 and Tier 2 questions.

## 3. Map from the Rubrik doc's topic list to lessons

| Rubrik doc topic | Lessons |
|---|---|
| Computer science fundamentals (data structures and algorithms) | 02, 03, 05, 06, 07, 08 |
| Sorting (QuickSort, MergeSort) | [09](09-sorting.md); practice file [G05](../example-questions/G05-quicksort-mergesort-from-scratch.md) |
| Searching (binary search) | [10](10-binary-search.md) |
| Hash tables and hash functions | [05](05-hash-tables-and-hash-functions.md); practice file [G06](../example-questions/G06-hash-table-from-scratch.md) |
| Graphs | [17](17-graphs-bfs-dfs.md), [18](18-topological-sort-and-union-find.md), [19](19-shortest-paths-dijkstra-and-a-star.md) |
| Trees | [14](14-trees-and-bst.md), [15](15-lca-and-binary-lifting.md), [22](22-segment-tree-and-fenwick-tree.md) |
| DFS | [17](17-graphs-bfs-dfs.md), [13](13-recursion-and-backtracking.md), [14](14-trees-and-bst.md); practice file [G04](../example-questions/G04-bfs-dfs-grid-and-graph.md) |
| BFS | [17](17-graphs-bfs-dfs.md); practice file [G04](../example-questions/G04-bfs-dfs-grid-and-graph.md) |
| Dijkstra | [19](19-shortest-paths-dijkstra-and-a-star.md) (heap from [08](08-heaps-and-priority-queues.md)); practice file [G01](../example-questions/G01-dijkstra-shortest-path.md) |
| A* | [19](19-shortest-paths-dijkstra-and-a-star.md); practice file [G02](../example-questions/G02-a-star-grid-pathfinding.md) |
| Trie | [16](16-tries.md); practice file [G03](../example-questions/G03-trie-prefix-search.md) |
| Dynamic programming | [20](20-dynamic-programming.md) |
| Recursion | [13](13-recursion-and-backtracking.md), [02](02-big-o-time-and-space.md) (recursion cost) |
| Bit manipulation | [11](11-bit-manipulation.md) |
| Mathematical problems | [12](12-math-and-randomness.md) |
| Big-O time and space analysis | [02](02-big-o-time-and-space.md) |
| Timed solving, assumptions, clarifying questions | [01](01-how-to-solve-in-the-interview.md) |

Other things the pack lists that are not in the Rubrik doc's short list: segment tree, interval merge and line sweep, two pointers, sliding window, prefix sums, bitmask subset selection, LRU, snapshot array. They are in lessons 03, 04, 21, 22, 11, 23.

## 4. Map from the pack's question bank to lessons

Names are the manifest names under `../example-questions/`.

| Question file | Main lessons |
|---|---|
| [S00-insert-left-complete-binary-tree](../example-questions/S00-insert-left-complete-binary-tree.md) | 14 |
| [B01-count-lattice-points-in-circles](../example-questions/B01-count-lattice-points-in-circles.md) | 03, 12, 21 |
| [B02-min-abs-difference-last-k-stream](../example-questions/B02-min-abs-difference-last-k-stream.md) | 08, 09, 10 |
| [B03-range-module-segment-tree](../example-questions/B03-range-module-segment-tree.md) | 21, 22 |
| [B04-random-1-to-n-no-repeat](../example-questions/B04-random-1-to-n-no-repeat.md) | 12 |
| [B05-random-range-custom-shuffle](../example-questions/B05-random-range-custom-shuffle.md) | 12 |
| [B06-bst-implementation-inorder](../example-questions/B06-bst-implementation-inorder.md) | 14 |
| [B07-overlapping-intervals-memory](../example-questions/B07-overlapping-intervals-memory.md) | 21 |
| [B08-min-moves-make-palindrome](../example-questions/B08-min-moves-make-palindrome.md) | 03 |
| [B09-paint-fence](../example-questions/B09-paint-fence.md) | 20 |
| [B10-lru-cache](../example-questions/B10-lru-cache.md) | 06, 23, 05 |
| [B11-unnamed-oa-patterns](../example-questions/B11-unnamed-oa-patterns.md) | 07, 20 |
| [B13-lca-binary-lifting](../example-questions/B13-lca-binary-lifting.md) | 14, 15 |
| [B15-stamping-the-grid](../example-questions/B15-stamping-the-grid.md) | 04 |
| [B16-interval-merge-line-sweep](../example-questions/B16-interval-merge-line-sweep.md) | 21, 08 |
| [B17-smallest-difference-pair](../example-questions/B17-smallest-difference-pair.md) | 03, 09 |
| [B18-snapshot-array](../example-questions/B18-snapshot-array.md) | 23, 10 |
| [F01-min-swaps-binary-palindrome](../example-questions/F01-min-swaps-binary-palindrome.md) | 01, 03 |
| [F02-oa-trees-and-partition-dp-patterns](../example-questions/F02-oa-trees-and-partition-dp-patterns.md) | 04, 14, 20 |
| [F03-distribute-elements-two-arrays-ii](../example-questions/F03-distribute-elements-two-arrays-ii.md) | 05, 22 |
| [F04-minimum-replacements-to-sort](../example-questions/F04-minimum-replacements-to-sort.md) | 12, 21 |
| [F05-bitmask-subset-selection](../example-questions/F05-bitmask-subset-selection.md) | 11, 20 |
| [F06-two-player-game](../example-questions/F06-two-player-game.md) | 13, 20 |
| [D04-leaderboard](../example-questions/D04-leaderboard.md) | 08, 22, 23 |
| [D05-directory-tree-sizes](../example-questions/D05-directory-tree-sizes.md) | 14, 17 |
| [D06-template-variable-expansion](../example-questions/D06-template-variable-expansion.md) | 05, 13, 17 |
| [D07-app-install-order-cycles](../example-questions/D07-app-install-order-cycles.md) | 08, 17, 18 |
| [T01-maximum-points-after-enemy-battles](../example-questions/T01-maximum-points-after-enemy-battles.md) | 21 |
| [T02-candy-crush](../example-questions/T02-candy-crush.md) | 03, 13, 07 |
| [T03-random-pick-with-weight](../example-questions/T03-random-pick-with-weight.md) | 10, 12 |
| [T04-3sum-and-4sum](../example-questions/T04-3sum-and-4sum.md) | 03, 09 |
| [T05-task-scheduler](../example-questions/T05-task-scheduler.md) | 08, 21 |
| [T06-scramble-string](../example-questions/T06-scramble-string.md) | 20 |
| [T07-remove-invalid-parentheses](../example-questions/T07-remove-invalid-parentheses.md) | 07, 13 |
| [T08-smallest-string-with-swaps](../example-questions/T08-smallest-string-with-swaps.md) | 18 |
| [T09-design-memory-allocator](../example-questions/T09-design-memory-allocator.md) | 06, 23 |
| [T10-design-circular-queue](../example-questions/T10-design-circular-queue.md) | 07 |
| [G01-dijkstra-shortest-path](../example-questions/G01-dijkstra-shortest-path.md) | 19, 08 |
| [G02-a-star-grid-pathfinding](../example-questions/G02-a-star-grid-pathfinding.md) | 19, 17 |
| [G03-trie-prefix-search](../example-questions/G03-trie-prefix-search.md) | 16 |
| [G04-bfs-dfs-grid-and-graph](../example-questions/G04-bfs-dfs-grid-and-graph.md) | 17, 07 |
| [G05-quicksort-mergesort-from-scratch](../example-questions/G05-quicksort-mergesort-from-scratch.md) | 09, 08 |
| [G06-hash-table-from-scratch](../example-questions/G06-hash-table-from-scratch.md) | 05 |

The G rows are new question files written for the Rubrik doc's topic list. The lesson numbers in them are my plan, not read from the files [GUESS]. This map is built from the question names and the pack's one-line descriptions. It is a guide. Where a lesson author reads the question file and finds a different main technique, the question file wins. Notes: B04 uses no hash set on purpose (pack: array-based). B10 keeps 05 for the key-to-node dict. B16 keeps 08 for the heap with lazy deletion. B18 keeps 10 for `bisect`. T02 keeps 07 for the 1D string version only. T04 keeps 09 for the sort step. T09 has no lesson link in its file, so 06 and 23 stay as my suggestion [GUESS]. Checked against the question files on 2026-12-07; where a row differs, the question file wins.

## 5. How each lesson is built

1. The idea in plain words.
2. A real-life analogy.
3. A diagram (Mermaid or ASCII).
4. Signals in a problem that point to the lesson.
5. Python template code with asserts, and a pasted test run.
6. Time and space complexity.
7. Worked examples with dry runs.
8. Common mistakes.
9. How it shows up in the interview (links to question files).
10. 5-8 practice problems.
11. Follow-ups with spoken answers.
12. A "Say it like this" box to practise out loud.
13. Sources.

## 6. House rules for the code

- Python 3.12 only. Comments sit on the line above the code.
- Each script ends in `if __name__ == "__main__":` with asserts, and runs on its own.
- Brute force first, then the better way, with time and space.
- LeetCode numbers are printed only after they were checked against the file list of the [doocs/leetcode](https://github.com/doocs/leetcode) repository.
- System Coding and thread questions are covered in [../../system-coding/lessons/00-index.md](../../system-coding/lessons/00-index.md).

## Sources

- Rubrik interview preparation doc and the SDE2 research pack (Dharini's files).
- [doocs/leetcode](https://github.com/doocs/leetcode) (problem number checks).
