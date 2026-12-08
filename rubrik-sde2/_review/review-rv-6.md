# Review RV-6: algorithm lessons 01-23 and the lessons index

Reviewer: RV-6. Date: 2026-12-07. I edited no prep file. Scratch: `/Users/nvchinta/.kiro/crew/scratch/03b9c46f/` (blocks, `stress.py`, `s2.py`, `s3.py`, `s4.py`, `lint.py`).
Root for all paths: `R = /Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2`. Lessons are in `R/algorithm-coding/lessons/`.

## 1. Verdict

1. The code is sound. All 24 python blocks pass, and my own random tests (brute force vs optimal, 200 to 600 inputs each) found no wrong answer in the lesson logic. Two small code gaps are in 15 and 16 (findings 15-1, 16-1).
2. The content gaps are the main problem. Worked solutions are missing for: quickselect (09), Range Module style assign-lazy and inversion count (22), game DP, partition DP and LIS (20), path rebuild for Dijkstra (19), and a 30-45 minute time plan (01). Lessons 17-23 skip the Sources section, and 21-23 skip the analogy heading.
3. No lesson has follow-up questions with spoken answers or a talk track. Lessons 12 and 15 list follow-ups as [GUESS] bullets with no answers. Links are all good (no typo found). Two [GUESS] notes can now be settled (07:365 is wrong for T02, and the index map differs from the question files in 27 rows).

## 2. Run table

Command: `perl -e 'alarm shift; exec @ARGV' 60 python3 <block>.py`, one extraction per ```python block. No lesson has thread code, so 10x runs do not apply (23 only mentions a lock in prose; no banned thread names found in any file). "Pass" means exit 0 with all asserts holding. I also checked that each line the script prints appears in the pasted "Test run" in the .md (0 lines missing in all 24).

| File | Blocks | Runs | Passes | My stress test (brute vs optimal) |
|---|---|---|---|---|
| 00-index.md | 0 | 0 | n/a | n/a |
| 01-how-to-solve-in-the-interview.md | 1 | 1 | 1 | n/a (harness only) |
| 02-big-o-time-and-space.md | 1 | 1 | 1 | n/a |
| 03-arrays-strings-two-pointers-sliding-window.md | 1 | 1 | 1 | 600 random: min_subarray_len, longest_k_distinct, longest_unique_substring: ok |
| 04-prefix-sums-and-difference-arrays.md | 1 | 1 | 1 | 600 random: count_subarrays, longest_equal_01: ok |
| 05-hash-tables-and-hash-functions.md | 1 | 1 | 1 | own asserts only |
| 06-linked-lists.md | 1 | 1 | 1 | own asserts only |
| 07-stacks-queues-deques-monotonic.md | 1 | 1 | 1 | 600 random: largest_rectangle, sliding_max, days_until_warmer, is_valid: ok |
| 08-heaps-and-priority-queues.md | 1 | 1 | 1 | 600 random: merge_k_sorted, MedianFinder, KthLargest: ok |
| 09-sorting.md | 1 | 1 | 1 | 400 random: 7 comparison sorts, counting, radix: ok |
| 10-binary-search.md | 1 | 1 | 1 | 500 random: lower/upper_bound, search_rotated, rotated_min, ship_within_days, isqrt (0..1999): ok |
| 11-bit-manipulation.md | 1 | 1 | 1 | popcount, power of 2 (0..2999), two_singles, count_bits_upto: ok |
| 12-math-and-randomness.md | 1 | 1 | 1 | gcd, lcm, power_mod, sieve, is_prime, nCr, lattice_points vs grid brute (100 cases): ok |
| 13-recursion-and-backtracking.md | 1 | 1 | 1 | permutations_unique, subsets, combinations, n_queens n=1..7: ok |
| 14-trees-and-bst.md | 1 | 1 | 1 | own asserts only (BST ops not re-tested) |
| 15-lca-and-binary-lifting.md | 1 | 1 | 1 | 300 random trees, lca vs naive: ok. `kth` fails past the tree height (15-1) |
| 16-tries.md | 1 | 1 | 1 | 500 random with delete: search, count_prefix, starts_with: ok |
| 17-graphs-bfs-dfs.md | 1 | 1 | 1 | 500 random: components, undirected and directed cycle, bipartite, islands, bfs reach: ok |
| 18-topological-sort-and-union-find.md | 1 | 1 | 1 | 300 random: topo_kahn, topo_dfs vs all permutations; smallest_with_swaps vs closure brute: ok |
| 19-shortest-paths-dijkstra-and-a-star.md | 2 | 2 | 2 | 300 random: dijkstra, bellman_ford, zero_one_bfs vs Floyd-Warshall; A* with and without heuristic vs BFS on random grids: ok |
| 20-dynamic-programming.md | 1 | 1 | 1 | 300 random: coin_change, knapsack, lcs, edit_distance, LPS, rob, cooldown, Hamiltonian path vs brute: ok |
| 21-greedy-intervals-and-line-sweep.md | 1 | 1 | 1 | 500 random: max_non_overlapping, min_rooms (both), merge, can_jump: ok |
| 22-segment-tree-and-fenwick-tree.md | 1 | 1 | 1 | 200 random arrays x 40 ops: SegTree add/query, Fenwick add/prefix/range_sum: ok |
| 23-design-data-structures-lru-and-snapshots.md | 1 | 1 | 1 | 300 LRU runs vs OrderedDict; 200 SnapshotArray runs vs a history list: ok |

Dry runs I rechecked by hand: 09 (Lomuto `[3,6,2,5,1]`, merge, 3-way), 19 (Dijkstra table), 22 (lazy add, Fenwick walk). All correct.

## 3. Findings per file

Severity: high = wrong or misleading for the interview; medium = a needed topic or answer is missing; low = polish.

### 00-index.md
- 00-index-1 (medium). Section 4 maps 27 question files to lessons that differ from each question file's own "Related lessons" line. The index says "the question file wins", so update the rows. List in section 7 below.
- 00-index-2 (low). Line 37: "If a link to lesson 09 or later does not open yet, that lesson is not written yet." All 23 lessons exist. Fix: delete that sentence.
- 00-index-3 (low). Line 122 says [GUESS] for B11, F04, F06, T01. The question files now exist and settle them (B11 = edit distance DP and B12 split DP; F04 = greedy from the right; F06 = interval game DP on a problem the author picked; T01 = greedy). Fix: replace the [GUESS] sentence with "checked against the question files".
- 00-index-4 (low). Section 5 lists 11 lesson parts, but no lesson has follow-ups with spoken answers (add step "Follow-ups with spoken answers"). See 6-1 below.
- 00-index-5 (low). Section 3 says A* and Dijkstra have no question. Add the new question from the add list (A-1) after it is written.

### 01-how-to-solve-in-the-interview.md
- 01-1 (medium). `01-how-to-solve-in-the-interview.md:3` says 30-45 minutes but there is no minute-by-minute plan. A strict interviewer expects pacing. Fix: add a section "A 45-minute plan": 0-5 read and ask, 5-10 brute force and its cost, 10-15 plan the better way and agree, 15-35 code while talking, 35-42 test with 2 cases and 1 edge, 42-45 complexity and follow-ups. One line of spoken text per step.
- 01-2 (low). `:245` [GUESS] about UMPIRE origin. Nothing in the pack or doc settles it. Fix: drop the sentence or keep the tag.
- 01-3 (low). Worked example section is missing (heading search finds none). Section 6 does include a brute-force-then-better example, so only rename the heading "Worked example".

### 02-big-o-time-and-space.md
- 02-1 (low). `:255`, `:305`, `:306` have comments on the same line as code. Rule: line above. Fix: move them up.
- 02-2 (low). `:110` uses the word "Master-theorem" (a name, fine). Not an inclusivity issue; no change.
- 02-3 (low). No "signals" section, which is fine for a theory lesson. No change unless the index owner wants all 11 parts.

### 03, 04
- 03-1 (low). `03...:338` T04 row is tagged [GUESS]. The T04 file links only lesson 03 and uses sort and two pointers, so the [GUESS] can go.
- 04-1 (low). No Complexity heading (complexity is inside the code section). Fix: add a 3-line complexity table (build O(n), query O(1), difference array O(n+q)).
- 04-2 (low). `:265` and `:268` [GUESS] for B15 and B01. B15's file says 2D prefix sum, so settle `:265`. B01's file links 03 and 21, not 04, so remove the B01 row from 04 or keep the tag.

### 05-hash-tables-and-hash-functions.md
- 05-1 (low). `:331`, `:336`, `:351`, `:370`, `:376` have same-line comments. Fix: move above.
- 05-2 (medium). "Hash functions" is in the Rubrik doc. The lesson teaches a polynomial and FNV-style string hash and `__hash__`/`__eq__`, but has no word on hash flooding (attacker picks colliding keys) or Python's string hash randomization, and no consistent hashing. These are the usual follow-ups. Fix: add 3 follow-ups with spoken answers (hash flooding and `PYTHONHASHSEED`, why `hash(-1) == hash(-2)` in CPython is harmless [GUESS if not tested], consistent hashing in 4 sentences).
- 05-3 (low). `:446`, `:447` [GUESS] for D06 and D05. D05 is a tree walk and D06 is DFS with a cycle stack (read from the question files). Fix: change the notes to "see 17" and drop the tags.
- 05-4 (low). `:73` Java `HashMap` treeify is true in Java 8 and later, standard knowledge; no source in the folder. Keep the tag.
- No brute-force heading and no complexity table. Fix: add a short table (chain vs probing, average and worst).

### 06-linked-lists.md
- 06-1 (low). `:225`, `:226`, `:272` same-line comments.
- 06-2 (low). No Brute force or Complexity heading. Fix: add one line each for reverse, merge, cycle (Floyd O(1) space vs set O(n)).

### 07-stacks-queues-deques-monotonic.md
- 07-1 (medium). `07...:365` says candy crush uses "a stack of (value, count)". T02 is the 2D grid problem: find all runs, crush them together, apply gravity, repeat (`example-questions/T02-candy-crush.md:9`). The stack idea fits only the 1D string variant. Fix: change the row to "2D grid: simulate find, crush, drop. A stack of (value, count) is for the 1D string version", link lessons 03 and 13 as the question file does, and remove the tag.
- 07-2 (low). No Complexity heading. Add one table (monotonic stack O(n) amortized, deque window O(n)).

### 08-heaps-and-priority-queues.md
- 08-1 (low). `KthLargest.add` returns the smallest of fewer than k items when the heap has fewer than k elements. LeetCode 703 promises at least k, but the lesson never says so. Fix: add the sentence "assume at least k numbers after the first add; ask".
- 08-2 (low). `:363`, `:366` [GUESS]. T05's file uses a max-heap plus cooldown queue and the formula; T01's file is greedy (smallest enemy). Settle both and drop the tags.
- 08-3 (low). No Complexity heading.

### 09-sorting.md
- 09-1 (medium). The index promises quickselect (line 9 of the index table) and `:60`, `:366` mention it, but there is no quickselect function and no dry run. A strict interviewer asks "k-th largest in O(n) average" very often. Fix: add `quickselect(a, k)` (random pivot, 3-way) with asserts against `sorted`, a dry run on 5 numbers, and the O(n) average, O(n^2) worst note.
- 09-2 (low). `:361` [GUESS] for external sort follow-up. It is standard knowledge, but add the 4-sentence spoken answer (sort chunks that fit in RAM, write runs, k-way merge with a heap).
- 09-3 (low). No explicit "talk track". See 6-1.

### 10-binary-search.md
- 10-1 (low). Strong lesson. Missing follow-up: "binary search on a 2D sorted matrix" and "k-th smallest in a sorted matrix". Add as practice items only. Not required.
- 10-2 (low). No follow-up section (see 6-1).

### 11-bit-manipulation.md
- 11-1 (low). `:170` same-line comment.
- 11-2 (low). `:249` [GUESS] about bit tricks in system questions. A18's name does suggest a bitmap, but I did not open the file. Keep the tag or open `system-coding/example-questions/A18-thread-safe-memory-allocator.md` to settle it.
- 11-3 (medium). F05 (bitmask subset selection) and F03 are in the pack. The lesson has `submasks` and `all_subsets` but no "iterate all masks and check a condition" worked problem with n up to 20. F05's file already covers it, so the lesson only needs a pointer and the "n <= 20 means 2^n masks" signal. Verify the signal row exists; I did not find it.

### 12-math-and-randomness.md
- 12-1 (low). `:243`, `:265` same-line comments.
- 12-2 (low). `:352` follow-ups listed as [GUESS] with no answers. Fix: write each answer in 2 sentences (uniform proof by counting permutations: n! outcomes each with probability 1/n!; lazy Fisher-Yates with a dict for range 1e9).
- 12-3 (low). No Complexity heading and no talk track.

### 13-recursion-and-backtracking.md
- 13-1 (low). `:258` to `:265` same-line comments (inside pseudo-code, still comments). Move above.
- 13-2 (low). `:286`, `:290` [GUESS]. The N-Queens bound "roughly O(n!)" is standard. The recursion-limit crash claim is not tested. Fix: run a depth 100000 recursion once in a subprocess and paste the real result, or keep the tag.
- 13-3 (low). `:331` [GUESS] for D06: the question file confirms DFS with a name stack. Drop the tag.

### 14-trees-and-bst.md
- 14-1 (low). `:284` to `:300` same-line comments.
- 14-2 (medium). The Rubrik doc's own sample question (insert into a left-complete tree) has only prose in the lesson (`14...:328`); the code lives in `example-questions/S00-insert-left-complete-binary-tree.md`. That follows the "link, do not repeat" rule, so no change. But add the follow-up with a spoken answer: "Why is it O(log n)?" and "What if nodes can be deleted?" (then keep a size counter and use the bit path from n+1).
- 14-3 (low). `:371` [GUESS] B-tree follow-up. Standard knowledge. Keep the tag.

### 15-lca-and-binary-lifting.md
- 15-1 (medium). `BinaryLifting.kth(v, k)` ignores bits of `k` at or above `LOG`. Evidence: a chain of 16 nodes, `kth(15, 16)` returns 15 and should return the root 0 (I ran it; `kth(15,15)` returns 0 correctly). `lca` never calls it that way, but "k-th ancestor" is a listed follow-up (`:217`). Fix: in `kth`, add `if k >= self.depth[v]: return root` (return 0 or -1, and say which), plus an assert for it.
- 15-2 (low). `:166` and `:217` [GUESS] are general knowledge (Tarjan offline, Euler tour with sparse table). The follow-up bullets have no spoken answers. Fix: add 2-sentence answers for "k-th ancestor", "distance between nodes = depth[u] + depth[v] - 2 * depth[lca]".

### 16-tries.md
- 16-1 (low). `Trie.starts_with("")` is True and `count_prefix("")` is 0 even after inserting "ab" (I ran it; the root's pass_count is never set). For an empty prefix the answer should be the number of words. Fix: in `count_prefix`, if `prefix == ""` return the total word count (keep a `self.size`), or say in Common mistakes that the empty prefix is not supported. My random test passed for non-empty prefixes, including delete.
- 16-2 (low). `:71`, `:72`, `:140` same-line comments.
- 16-3 (low). `:55`, `:259`, `:260` [GUESS] about D02, B11 and D06. B11's file is edit distance DP (no trie) and D06 uses DFS. Fix: remove the B11 and D06 lines from the trie "How it shows up" list, and settle D02 by opening `system-coding/example-questions/D02-in-memory-file-system.md`.
- 16-4 (low). No memory trade-off table with real numbers (dict per node vs array of 26). The index promises "memory trade-offs". Fix: check the lesson has a `count_nodes` table; if it is only prose, add the 3-line table.

### 17-graphs-bfs-dfs.md
- 17-1 (medium). No Sources section, and no "Real-life analogy" heading (the analogy is in the idea text). Fix: add `## Sources` (Rubrik doc topic list; no web page) and keep the same heading pattern as lessons 01-16.
- 17-2 (low). `:148` comment on the same line as code (`continue  # shortcut: wrong on parallel edges`). The note is useful: move it above the line. The code is right for simple graphs (500 random tests).
- 17-3 (low). Multi-source BFS appears only as a practice item (`:333`). Add a 6-line template and the "start with all sources in the queue" sentence, since "rotting oranges" and "walls and gates" are standard.
- 17-4 (low). No follow-ups with spoken answers (BFS vs DFS memory, recursion limit 1000, shortest path in a 0/1 grid).

### 18-topological-sort-and-union-find.md
- 18-1 (medium). No Sources section.
- 18-2 (low). Union-find: confirm path compression and union by size are both shown and the amortized bound is named (inverse Ackermann). I saw both in the class; add one line on "near-constant".
- 18-3 (low). T08 (smallest string with swaps) is mapped here; correct (verified against a closure brute force on 200 strings).

### 19-shortest-paths-dijkstra-and-a-star.md
- 19-1 (medium). No path rebuild. Every "return the route" follow-up needs a `parent` map. grep for `parent` finds 0 hits. Fix: add `dijkstra_path(adj, src, dst)` that stores `prev[v] = u` on each improvement and walks back, with an assert on a small graph. Also add early exit when the popped node equals the goal.
- 19-2 (medium). A* claim `:` "if h never overestimates, the first time A* pops the goal, the path is cheapest" is right only with the stale-skip code if h is also consistent, or if you reopen nodes. The code reopens nodes (the `best` check), so it is safe; say so in one sentence so a strict interviewer sees you know admissible vs consistent.
- 19-3 (low). No Sources section.
- 19-4 (low). `:267` [GUESS] that a routing prompt could appear. The pack has no Dijkstra row, so this stays [GUESS]. Rubrik doc lines 41-44 do name Dijkstra and A*, so keep the lesson and add the question A-1 below.
- 19-5 (low). The pasted run prints "popped 92 / 82" and "46 / 10"; I reran and the numbers match.

### 20-dynamic-programming.md
- 20-1 (medium). The pack names "DP on strings" (B11), "partition DP" (F02), "two-player game" (F06), "LC 276 Paint Fence" (B09) and the hard set "DP, trees, intervals, bitmask". The lesson has code for stairs, rob, knapsack, coin change, grid paths, LCS, edit distance, interval DP (LPS), state machine, bitmask. It has no code for LIS (only a practice line, `:314`), partition DP (split into m parts), min-max game DP, or paint fence. The question files cover F06, B11 and the 3 DP ones, so the lesson is allowed to link. Fix: add a short second script block with `lis_nlogn` (with `bisect`), `paint_fence` (two states), and `can_split_min_cost` or the `score_diff(i, j)` game. Pointers to F06, B11, F02 already exist; check each file's own solution before copying.
- 20-2 (low). No Sources section.
- 20-3 (low). `:302` ties B09 to "LC 276, secondary" from the pack. That matches the pack row (B9 LC 276). Good.

### 21-greedy-intervals-and-line-sweep.md
- 21-1 (medium). The pack's B16 says "interval merge + line sweep + multiset". The lesson gives the idea in prose (`:211`) but no code for "max of the active set" with removals. Fix: add a function using `heapq` with lazy deletion (link lesson 08's `HeapWithRemove`) or `bisect.insort` plus remove, with asserts against brute force. Say "Python has no multiset; I use a sorted list or a heap with lazy deletion".
- 21-2 (medium). No Sources section and no analogy heading.
- 21-3 (low). The `merge` here treats touching intervals as merged (`[1,4],[4,5]` becomes `[1,5]`). The text says to ask. Good. Add a one-line assert for `[1,2],[3,4]` staying separate.
- 21-4 (low). `:213` [GUESS] for T01 is settled by the question file (greedy: the cheapest enemy first). Drop the tag.

### 22-segment-tree-and-fenwick-tree.md
- 22-1 (medium). B03 is "Range Module style" (add range, remove range, query "fully covered"). The lesson's `SegTree` does range add and range sum only. Assign-lazy and a dynamic tree appear only as practice items (`:237`, `:239`, `:240`). Tier 2 of the pack lists "segment-tree range updates (LC 715 style)". Fix: add a second script `RangeModule` with a sorted list of disjoint intervals (bisect) as the simple answer, and a short note on an assign-tag segment tree (how two tags combine). Check what `B03` already solves to avoid repeating it (the question file covers it, so link and add only the combine-tag explanation).
- 22-2 (medium). Count inversions is the standard Fenwick example and is only a practice item (`:239`). Also F03 (LC 3072, ordered counting) needs it. Fix: add `count_inversions` with coordinate compression and an assert against an O(n^2) loop.
- 22-3 (medium). No Sources section; no analogy heading.
- 22-4 (low). `:46` [GUESS] sparse table not in the pack: general knowledge, keep the tag.

### 23-design-data-structures-lru-and-snapshots.md
- 23-1 (medium). No Sources section and no analogy heading. The 11 parts in the index are not all present.
- 23-2 (low). "Hash map plus binary search" (pack Tier 2) is covered through SnapshotArray and the time-based store, with an `bisect_right` dry run at `:269`. Good. Add one asserted `TimeMap` (practice item 6, `:305`) since it is the exact LeetCode form.
- 23-3 (low). `:287` thread-safety note is correct (one lock per method). No thread code, so nothing to run.
- 23-4 (low). D04 leaderboard (add_score, get_rank, top_k) is mapped here. The question file links 08, 22, 23. Say in 23 that a Fenwick tree on scores gives rank in O(log n).

## 4. Coverage matrix

Status: full = taught from zero with a worked example and code; merged = taught inside another file; missing = no teaching.

| Source row or Rubrik topic | File | Status |
|---|---|---|
| Rubrik: CS fundamentals, Big-O | 02, 03, 05 to 08 | full |
| Rubrik: QuickSort | 09 | full |
| Rubrik: MergeSort | 09 | full |
| Rubrik: Binary search | 10 | full |
| Rubrik: Hash tables and hash functions | 05 | full (flooding and consistent hashing missing, 05-2) |
| Rubrik: DFS | 17 (also 13, 14) | full |
| Rubrik: BFS | 17 | full (multi-source only as practice, 17-3) |
| Rubrik: Dijkstra | 19 | full (no path rebuild, 19-1) |
| Rubrik: A* | 19 | full |
| Rubrik: Trie | 16 | full |
| Rubrik: Dynamic programming | 20 | merged (LIS, partition, game DP, paint fence missing, 20-1) |
| Rubrik: Recursion | 13, 02 | full |
| Rubrik: Bit manipulation | 11 | full |
| Rubrik: Math | 12 | full |
| Rubrik sample: insert into left-complete tree | 14 (prose), S00 (code) | merged |
| Rubrik: timed solving, assumptions | 01 | merged (no minute plan, 01-1) |
| Pack tier: segment trees (LC 715 style) | 22 | merged (range add and sum only; assign-lazy and range module missing, 22-1) |
| Pack tier: interval merge and line sweep | 21 | full (multiset part missing, 21-1) |
| Pack tier: DP on strings | 20 | full (LCS, edit distance) |
| Pack tier: binary lifting | 15 | full (kth bug, 15-1) |
| Pack tier: hash map plus binary search | 23, 10 | full |
| Pack tier: geometry counting, large limits (B1) | 12 (`lattice_points`) | full |
| B2 min abs difference, last K | 03, 08, 10 | merged (sorted list with bisect; no heap lazy delete code for it) |
| B4, B5 random without repeat, custom shuffle | 12 | full |
| B6 BST and inorder | 14 | full |
| B7 overlapping intervals and memory | 21 | merged |
| B8 min moves to make palindrome (LC 2193) | 03 | merged (two pointers; the Fenwick speed-up is not taught) |
| B9 paint fence (LC 276) | 20 | missing code (pointer only) |
| B10 LRU (LC 146) | 23, 06 | full |
| B11 DP on strings OA | 20 | full |
| B12 min-cost array splitting | 20 | missing code (partition DP, 20-1) |
| B13 LCA binary lifting | 15 | full |
| B15 stamping the grid | 04 | full (2D prefix sum in `Matrix2D`) |
| B16 interval merge + line sweep + multiset | 21 | merged (multiset missing, 21-1) |
| B17 smallest-difference pair | 03, 09 | full |
| B18 snapshot array (LC 1146) | 23 | full |
| F1 min swaps binary palindrome | 03, 11 | merged |
| F2 trees, partition DP, arrays | 14, 20 | merged (partition DP missing) |
| F3 ordered counting (LC 3072), greedy split (LC 2366), bitmask subset, two-player game | 22, 21, 11, 20 | merged (inversion count and game DP missing) |
| D4 leaderboard | 08, 22, 23 | merged |
| D5 directory tree sizes | 14, 17 | merged |
| D6 template variable expansion | 17, 13 | merged |
| D7 install order and cycles | 18 | full |
| Candy Crush, Task Scheduler, Scramble String, 3Sum/4Sum, Remove Invalid Parentheses, Smallest String With Swaps, Memory Allocator, Circular Queue | 03, 08, 21, 20, 13, 18, 23, 07 | merged (all have a question file) |

## 5. [GUESS] and [CONFIRM] table

No [CONFIRM] tag appears in lessons 00 to 23. Line numbers are in the .md file named.

| File:line | Claim | Settled by |
|---|---|---|
| 00-index.md:122 | B11, F04, F06, T01 mapping by name | Yes: the four question files now exist. B11 = edit distance (DP on strings), F04 = greedy, F06 = interval game DP, T01 = greedy |
| 01:245 | UMPIRE comes from a coding bootcamp | No source in the folder |
| 02:114 | 10^7 simple Python steps per second | No (rule of thumb; mark as estimate) |
| 02:309 | CPython may optimize `s += x` in place | General knowledge, true for CPython refcount 1 case; not tested |
| 02:355 | per-second estimates | Same as 02:114 |
| 03:338 | T04 approach from name | Yes: T04 question file (sort plus pointers) |
| 04:265 | B15 uses 2D prefix sums | Yes: B15 file says so |
| 04:268 | B01 uses per-row ranges | Partly: B01 file links lessons 03 and 21, not 04 |
| 05:73 | Java HashMap treeifies long chains | No source here; standard Java 8 fact |
| 05:446 | D06 lookup table with cycles | Yes: D06 file (DFS with a stack of names) |
| 05:447 | D05 map from path to children | Yes: D05 file (tree walk, O(n * depth) text) |
| 07:365 | T02 candy crush is a stack of (value, count) | Yes, and it is wrong for the grid: T02 file is a 2D simulation (07-1) |
| 08:363 | T05 heap with cooldown queue | Yes: T05 file |
| 08:366 | T01 greedy next-best item | Yes: T01 file |
| 09:361 | external sort follow-up | General knowledge |
| 11:249 | bit tricks in system questions | Open A18 to settle |
| 12:352 | follow-ups to expect | No source; add answers |
| 13:286 | N-Queens bound about O(n!) | General knowledge |
| 13:290 | deep recursion can crash the interpreter | Not tested; test once |
| 13:331 | D06 recursion for nesting | Yes: D06 file |
| 14:371 | B-tree follow-up | General knowledge |
| 15:166 | Tarjan offline LCA | General knowledge |
| 15:217 | follow-ups (link-cut, k-th ancestor, distance) | General knowledge |
| 16:55 | D02 uses a trie-like tree | Open D02 to settle |
| 16:259 | B11 may include strings | Yes: B11 is edit distance DP, so no trie |
| 16:260 | D06 may use a trie | Yes: D06 uses DFS, no trie |
| 19:267 | a cheapest-path prompt could appear | No: pack has no Dijkstra or A* row; the Rubrik doc does name both |
| 21:213 | T01 greedy | Yes: T01 file |
| 22:46 | sparse table for static min or max | General knowledge |

## 6. Cross-file findings

- 6-1 (medium). No lesson 01-23 has a "Follow-ups with spoken answers" section or a talk track. The author rules ask for follow-ups with spoken answers. Lessons 09, 12, 14 and 15 list follow-up questions but give no answers. Fix: add a section 12 "Follow-ups" to each lesson with 3 hard follow-ups and a 2 to 3 sentence spoken answer each. Priority order: 19, 20, 22, 21, 17, 18, 23, 09, 15, 05. I list the key follow-ups per lesson in the add list.
- 6-2 (low). Same-line comments (rule: comment on the line above) appear in: 02 (3), 05 (5), 06 (3), 11 (1), 12 (2), 13 (5), 14 (5), 16 (3), 17 (1). Total 28. Fix per list above.
- 6-3 (low). Printed output in every "Test run" is one line ("all tests pass"), so the "real output" tells the reader little. Fix: print one or two real numbers per block (for example 09: sorted result of the dry-run list; 22: the two query values).
- 6-4 (medium). Lessons 17-23 have no "## Sources" section and 21-23 have no analogy heading. This is the style gap the leads warned about; the author did not read `00-ai-rules.md`. Everything else in 17-23 follows the rules: no banned words, no em dash, comments on the line above (except 17:148), Python only, simple English, links valid.
- 6-5 (low). Language: no banned word (leverage, robust, seamless, synergy, cutting-edge, delve), no em dash, no inclusivity term found (`master` appears only in "Master-theorem" in 02, a name). LeetCode numbers printed (1, 3, 11, 15, 19, 20, 21, 23, 25, 49, 76, 84, 143, 146, 155, 206, 209, 215, 217, 232, 234, 238, 239, 242, 295, 303, 347, 355, 394, 503, 525, 560, 621, 703, 739, 1046, 1094, 2249, 715, 1146, 276, 2193) all match the titles I know and the pack's numbers (146, 715, 1146, 276, 2193, 2249). I could not open leetcode.com; I rely on my knowledge, not a web check. The practice lists in 01 to 08 use titles with numbers; keep them.
- 6-6 (low). Links: I checked every relative link in 00 to 23. All targets exist (manifest names, now written). I found no typo.

## 7. Add list

| # | File name (manifest style) | Scope (one line) | Source row or topic | Proposed owner |
|---|---|---|---|---|
| A-1 | example-questions/N01-cheapest-path-dijkstra-and-a-star | One prompt (weighted grid or flight routes) solved with Dijkstra, then A*, with path rebuild | Rubrik doc topic "Dijkstra's, A*" has no question file | AQ-4 (nearest: D07), content from AL-3 lesson 19 |
| A-2 | lessons/09-sorting (add section) | `quickselect` with asserts, dry run, O(n) average | Index promise; Rubrik "QuickSort"; k-th largest follow-up | AL-2 |
| A-3 | lessons/19-shortest-paths-dijkstra-and-a-star (add section) | `dijkstra_path` with `prev` map and early exit | Rubrik "Dijkstra" | AL-3 |
| A-4 | lessons/20-dynamic-programming (add block) | LIS with bisect, paint fence, split into m parts, interval game DP | Pack B9, B12, F2, F3 | AL-3 |
| A-5 | lessons/22-segment-tree-and-fenwick-tree (add block) | `count_inversions` with Fenwick; Range Module with a sorted interval list; assign-tag note | Pack B3, F3 (LC 3072) | AL-3 |
| A-6 | lessons/21-greedy-intervals-and-line-sweep (add block) | Active-set max with a heap and lazy deletion ("multiset") | Pack B16 | AL-3 |
| A-7 | lessons/17-graphs-bfs-dfs (add block) | Multi-source BFS template | Rubrik "BFS"; standard follow-up | AL-3 |
| A-8 | lessons/01-how-to-solve-in-the-interview (add section) | 45-minute plan with spoken lines | Rubrik: "30-45 minutes, edge cases, assumptions" | AL-1 |
| A-9 | lessons/05-hash-tables-and-hash-functions (add follow-ups) | Hash flooding, seed randomization, consistent hashing, each with a 2-sentence answer | Rubrik "Hash functions" | AL-1 |
| A-10 | lessons/15-lca-and-binary-lifting (fix and add) | Clamp `kth` past the root; distance between nodes; k-th ancestor spoken answer | Pack B13 | AL-2 |
| A-11 | lessons/23-design-data-structures-lru-and-snapshots (add block) | `TimeMap` with asserts and bisect | Pack Tier 2 "hash map plus binary search" | AL-3 |
| A-12 | Each lesson 09 to 23 (new section "Follow-ups") | 3 hard follow-ups with spoken answers per lesson | Author rules; strict interviewer | Each lesson's author |

Hard follow-ups to include (per file): 09 "Sort 100 GB with 4 GB RAM", "Why is quick sort faster than merge sort in practice?"; 10 "Search in a rotated array with duplicates"; 17 "Detect a cycle in a directed graph and print it"; 18 "What if edges arrive online?" (union-find); 19 "Why does Dijkstra fail with a negative edge?", "Is Manhattan distance admissible with diagonal moves?"; 20 "Print the actual LCS, not only its length", "Reduce space to O(n)"; 21 "Meeting rooms II with a heap vs sweep, which is faster?"; 22 "Why does the lazy tag need pushing before descending?", "Fenwick vs segment tree: when each?"; 23 "Make LRU thread safe", "Add TTL expiry".

## 8. Index rows the index owner must add or change (`lessons/00-index.md`)

1. Delete the sentence "If a link to lesson 09 or later does not open yet..." (line 37).
2. Replace the [GUESS] sentence at line 122 with: "Checked against the question files on 2026-12-07; where a row differs, the question file wins."
3. Section 4 rows to change (index says X, the question file links Y). Update to the union of both, and keep the question file's lessons first:

| Question | Index now | Change to |
|---|---|---|
| B01 | 02, 12 | 03, 12, 21 |
| B02 | 03, 08, 10 | 08, 09, 10 |
| B03 | 22 | 21, 22 |
| B04 | 05, 12 | 12 (drop 05 or note why) |
| B07 | 04, 21 | 21 |
| B08 | 03, 21 | 03 |
| B10 | 05, 06, 23 | 06, 23 (keep 05 only if the file uses the dict) |
| B11 | 20 | 07, 20 |
| B13 | 15 | 14, 15 |
| B16 | 04, 08, 21 | 21 (keep 08 for the heap multiset note) |
| B18 | 10, 23 | 23 (keep 10 for bisect) |
| D04 | 05, 08, 23 | 08, 22, 23 |
| D06 | 05, 17 | 05, 13, 17 |
| D07 | 18 | 08, 17, 18 |
| F01 | 03, 11 | 01, 03 |
| F02 | 14, 20 | 04, 14, 20 |
| F03 | 22 | 05, 22 |
| F04 | 21 | 12, 21 |
| F05 | 11 | 11, 20 |
| F06 | 20 | 13, 20 |
| S00 | 01, 02, 14 | 14 |
| T02 | 07 | 03, 13 (07 only for the 1D version) |
| T03 | 04, 10, 12 | 10, 12 |
| T04 | 03, 05, 09 | 03 (keep 09 for the sort step) |
| T06 | 13, 20 | 20 |
| T09 | 06, 23 | none linked in the file; keep 06, 23 and ask AQ-4 to add the link |
| T10 | 06, 07 | 07 |

4. Add a row to section 3 or 4 for the new question N01 once written (A-1), and change "Dijkstra" and "A*" rows in section 3 to link it.
5. Section 5 ("How each lesson is built"): add "Follow-ups with spoken answers" and "Sources" as required parts, so 17-23 follow the same pattern.
6. Section 3, "Trees" row: add 16 (tries) only if the Rubrik doc's "Graphs & Trees" line should list the Trie there; the Trie row already links 16, so no change needed.

## 9. What I did not check

- I did not open `Rubrik_System_Coding_From_Scratch_Handoff.md` (it is for system coding, not the algorithm lessons).
- I did not test BST ops in 14, list code in 06, hash code in 05, or the 02 harness with my own random tests; those blocks rely on their own asserts.
- I did not open leetcode.com (blocked for the authors too). LeetCode numbers were judged from my own knowledge and the pack.
- I did not read all prose of lessons 02 to 08, 10 to 16 and 18 to 23; I read 09, 19 in full and 14, 20, 21, 22, 23 in part, and scanned the rest with scripts (headings, links, banned words, tags).
- Mermaid diagrams were not rendered.
