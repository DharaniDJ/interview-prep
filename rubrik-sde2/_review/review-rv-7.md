# Review RV-7: algorithm questions S00, B01-B18 and the questions index

Reviewer: RV-7. Authors: AQ-1 (S00, B01-B07, index) and AQ-2 (B08-B18). Root R = `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2`. Files are in `R/algorithm-coding/example-questions/`. I edited nothing in R.

## 1. Verdict

1. Good. All 32 code blocks run and pass. A 3,000-case random tester found no wrong answer in the optimal code.
2. No high findings. Medium: B01's worst-case timing is wrong (it is about 12 s, not "30 s or more"), the index denies B12 and B14 although B11 covers both, and the question set has no Dijkstra, A* or Trie question.
3. The authors should apply sections 3, 6 and 7. The five added files in section 6 are what matter most for the Rubrik doc's Algo list.

## 2. Run table

Command: `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`, Python 3.12, blocks extracted to my own scratch. No block imports `threading`, so each ran once (no thread runs needed). Pass means exit 0, so every assert held.

| File | Blocks | Runs | Passes |
|---|---|---|---|
| S00-insert-left-complete-binary-tree.md | 1 | 1 | 1 |
| B01-count-lattice-points-in-circles.md | 1 | 1 | 1 |
| B02-min-abs-difference-last-k-stream.md | 1 | 1 | 1 |
| B03-range-module-segment-tree.md | 1 | 1 | 1 |
| B04-random-1-to-n-no-repeat.md | 1 | 1 | 1 |
| B05-random-range-custom-shuffle.md | 1 | 1 | 1 |
| B06-bst-implementation-inorder.md | 1 | 1 | 1 |
| B07-overlapping-intervals-memory.md | 1 | 1 | 1 |
| B08-min-moves-make-palindrome.md | 2 | 2 | 2 |
| B09-paint-fence.md | 2 | 2 | 2 |
| B10-lru-cache.md | 3 | 3 | 3 |
| B11-unnamed-oa-patterns.md | 6 | 6 | 6 |
| B13-lca-binary-lifting.md | 2 | 2 | 2 |
| B15-stamping-the-grid.md | 2 | 2 | 2 |
| B16-interval-merge-line-sweep.md | 3 | 3 | 3 |
| B17-smallest-difference-pair.md | 2 | 2 | 2 |
| B18-snapshot-array.md | 2 | 2 | 2 |
| Total | 32 | 32 | 32 |

Banned-name grep (queue, concurrent, Semaphore, Barrier, Timer, multiprocessing, Event): no match in any file. Buzzword grep (leverage, robust, seamless, synergy, cutting-edge, delve): no match. Em dash count: 0 in all files. Comments sit on the line above the code (no trailing comments found).

Independent random tester (my own brute force, 200 to 3,000 cases each, optimal code imported from the extracted blocks):

| File | Compared against | Cases | Result |
|---|---|---|---|
| B02 | sort the last K items | 400 | pass |
| B03 | Python set model, list and tree versions | 300 x 40 ops | pass |
| B04, B05 | every value once per round, 3 rounds | 390 | pass |
| B07 | merge coverage; free list against a bitmap | 500 | pass |
| B08 | BFS over adjacent swaps (valid inputs only) | 300 | pass |
| B09 | enumerate all colourings, n 1-7, k 1-3 | 21 | pass |
| B11 | edit distance, my own DP | 300 | pass |
| B13 | walk the parent chain, plus distance | 3,000 queries | pass |
| B15 | try every stamp position | 500 | pass |
| B16 | per-coordinate max | 400 | pass |
| B17 | all pairs (return is the pair, not the gap) | 400 | pass |
| B18 | the brute class in B18 | 300 | pass |
| S00 | BFS insert against the heights insert, n 1-69 | 69 | pass |
| B01 | author's own brute, 300 cases in the block | 300 | pass (their assert) |

## 3. Findings per file

### B01-count-lattice-points-in-circles.md

- **Medium. The worst-case estimate is wrong, and the lead is now answered.** `B01-count-lattice-points-in-circles.md:210` says 1,000 circles "roughly 30 s or more" and "did not time". I timed the author's `count_lattice` (block at `:64`) on this Mac:

| Input (1,000 circles, centres in 0..1e5) | Circles kept after prune | Time |
|---|---|---|
| radius 500 to 1,000 | 998 | 0.5 s |
| radius 2,500 to 5,000 | 874 | 1.8 s |
| radius 10,000 to 20,000 | 431 | 5.8 s |
| radius 25,000 to 50,000 | 224 | 6.6 s |
| radius 50,000 to 100,000 | 145 | 8.5 s |
| equal radius about 20,000, none nested (worst I could build) | 1,000 | 11.7 s |

  Python fits if the limit is 15 s or more. It does not fit a 1 to 2 s limit. Fix: replace line 210 with these numbers, and replace the "30 s or more" estimate with "about 12 s in my worst test". Line 60 ("about 1e8 interval operations") can stay. Add a spoken line: "In Python this is about 12 s for 1,000 big circles. In C++ or Java it is under 1 s. I would say that and ask for the limit."
- **Medium. The pasted run uses radius up to 300 only** (`:164`, `:204`). That is the easy case. Fix: add the radius 20,000 case from the table to the script so the pasted output shows the slow case, with its time marked as a timing number, not an assert.
- **Low.** `:240` answer on "better than one pass per column" is marked [GUESS]. Fix: keep it. Add a safe concrete answer: "keep the active list sorted by span start so the per-column sort is cheaper" is not proven, so do not add it. Leave as is.

### B08-min-moves-make-palindrome.md

- **Medium. `min_moves` loops forever on input that cannot be a palindrome** (block at `:96`; for example `"abc"` runs until the alarm kills it). The file says "Input is valid" (`:30`), and the clarifying row at `:22` says "Yes" to "always possible". The pack row is LC 2193, whose public statement does guarantee a palindrome. Still, a strict interviewer will ask "what if it is not possible?". Fix: add at the top of `min_moves` a count of odd letters; return -1 if more than one; add `assert min_moves("abc") == -1`. Add one line to follow-ups: "How do I detect impossible input? Count letters with an odd count. More than one means -1."
- **Medium. The O(n log n) version is described, not coded** (author log, "B08 ... Fenwick version is described, not coded"). The pack rates B8 Hard. Fix: add a Fenwick version (positions per letter, a BIT of removed items) with an assert against `min_moves` on 200 random strings. Owner: AQ-2.

### B09-paint-fence.md

- **Low. `num_ways(0, k)` returns k*k** (example: `num_ways(0, 3)` is 9, wrong). Block at `:88`. Fix: add `if n == 0: return 0` and an assert, or add the line "n >= 1" to the assumptions at `:27`.

### B11-unnamed-oa-patterns.md

- **Lead answered: the [GUESS] representatives are honest and acceptable.** The file says at `:5` that these are not the real questions, and the pack row text matches (B11 "exact problem not shared", B12 "secondary summary", B14 "named only"). Two improvements:
  - **Medium. B12's representative (squared-sum cost, `:135`) is invented.** A public problem with this pack title exists: [Minimum Cost to Split an Array, LC 2547](https://leetcode.com/problems/minimum-cost-to-split-an-array/) (cost of a part is `k` plus the length of the part with unique numbers removed). I found it by search, but the pack does not tie B12 to it, so label it "[GUESS] same title as LC 2547". Fix: add a second representative in Part 2 with the O(n^2) DP over split points and a count array, with an assert against brute force. Keep the squared-sum version as the prefix-sum teaching case.
  - **Low. B14's representative matches [LC 933, Number of Recent Calls](https://leetcode.com/problems/number-of-recent-calls/)** (window `[t - 3000, t]`, inclusive). Fix: add "[GUESS] same shape as LC 933" at `:255`. The pack does not give the number, so keep the [GUESS].
- **Low. Part 3 follow-up on threads** ends in "The GIL does not make append then trim atomic". Correct. No change.

### B16-interval-merge-line-sweep.md

- **Medium. The multiset is a sorted list with O(n) shifts** (block 3, `:116`; author log says so). For the pack's "interval merge + line sweep + multiset" a strict interviewer will want the O(n log n) answer. Fix: code the heap with lazy delete as a third block (the follow-up exists in text at `:224` area but is not coded) and assert it equals `skyline` on 300 random inputs.

### B03-range-module-segment-tree.md

- **Medium. Memory growth of the dynamic tree is not tested.** Repeated add and remove of the same range creates nodes each time (`_new`, block `:80`). Fix: add a test that does 100,000 add/remove calls on a 1e9 range and prints the node count; add the spoken answer "collapse a node to state 0 or 1 when both children match" if the code does not already do it. I did not verify which; check `_update` and say it in the follow-ups.
- **Low.** Method names and half-open rule are [GUESS] (`:4`). I know of no source in the inputs that settles it. Keep the [GUESS].

### B02-min-abs-difference-last-k-stream.md

- **Low. Missing follow-ups.** Add: "duplicates (answer 0 as soon as two equal values are in the window)" and "K larger than the stream". Spoken answer for the first: the new gap 0 enters `gap_count[0]`, so the heap top is 0 until one of the two leaves. Also add a line that `bisect.insort` with a list is O(K) per item and that an ordered tree (no standard type in Python) would give O(log K).

### B10-lru-cache.md

- **Low. Thread-safe answer is spoken only** (`:311`). It is correct (a lock around get too). Add the hard follow-up "LFU cache in O(1)" and a one-line answer (frequency buckets of ordered dicts, with a min-frequency pointer).

### B13, B15, B17, B18, B04, B05, B06, B07, S00

- No high or medium finding. S00 matches the Rubrik doc's sample prompt (insert in a left-complete tree, linear first, then better) and has the `O(log^2 n)` and bit-path answers.
- **Low, B18.** Pack row is "secondary". Fine as short. Add one hard follow-up: "snapshot with a million `set` calls and few snaps: memory is O(sets)". It is already implied by "Sparse array" at the follow-ups; no change needed.
- **Low, B07.** `"memory discussion" read as free-list coalescing [GUESS]` (`B07-overlapping-intervals-memory.md:3`). No source settles it. Keep.

### 00-index.md

- **Medium. `:10` says B12 and B14 are "not in this file set, so they have no row here". This is wrong:** `B11-unnamed-oa-patterns.md` holds B11, B12 and B14. Fix: delete the note at `:10`; add rows B12 and B14 (see section 7).
- **Low. The difficulty column is correct.** I rebuilt the pack's list. The pack prints B1's "Medium" next to the row and then 17 ratings in order for B2 to B18: Medium-hard (two reports), Hard, Medium, Not rated, Easy-medium, Easy, Hard, Medium DP, Medium, Medium-hard, Medium DP, Hard (senior loop), Not rated, Hard, Medium-hard, Medium, Medium. That is 17 values for 17 rows, so the match by order is sound. Every B-row rating in the index equals the matching value (B9 "Medium, DP", B11 "Medium-hard", B13 "Hard (senior loop)", B15 "Hard", B16 "Medium-hard", B17 and B18 "Medium"). The secondary flags also match the pack's "(secondary)" marks for B8, B9, B12, B15, B17, B18. Fix: change `:8` from "[GUESS on the row match]" to "matched by counting: 17 ratings for B2 to B18, so the order is reliable". The same wording sits in the second line of every B01-B07 file (see GUESS table).
- **Medium. The index has no mapping to the Rubrik doc's Algo topics.** Add a section "Rubrik doc topics" (see section 7).
- **Low. No B-row prints the pack's "D1 lives in A06, D3 in A16, D8 in A17" mapping.** The sentence at `:30` covers B18, T09, T10 only. Fix: add D1 to A06, D3 to A16, D8 to A17 and the pack's section 6 D-numbers.

## 4. Coverage matrix

Pack rows (section 5, DSA) and Rubrik doc Algo topics. Status: full, merged (inside another file), missing.

| Row or topic | File | Status |
|---|---|---|
| Rubrik doc sample: insert in left-complete tree | S00 | full |
| B1 LC 2249 (1e3 circles, coords 1e5) | B01 | full (timing note needs fix) |
| B2 min abs difference, last K | B02 | full |
| B3 LC 715 Range Module | B03 | full |
| B4 random 1..N no repeat | B04 | full |
| B5 random range custom shuffle | B05 | full |
| B6 BST plus inorder | B06 | full |
| B7 intervals plus memory | B07 | full |
| B8 LC 2193 | B08 | full (Fenwick not coded) |
| B9 LC 276 | B09 | full |
| B10 LC 146 | B10 | full |
| B11 DP on strings | B11 | merged (guess) |
| B12 min-cost array splitting | B11 | merged (guess) |
| B13 LCA binary lifting | B13 | full |
| B14 Ping Log | B11 | merged (guess) |
| B15 stamping the grid | B15 | full |
| B16 interval merge, sweep, multiset | B16 | full (heap not coded) |
| B17 smallest-difference pair | B17 | full |
| B18 LC 1146 | B18 | full |
| Doc: sorting (quicksort, mergesort) | none in questions (lesson `09-sorting`) | missing |
| Doc: binary search | B17, B18 (inside) | merged |
| Doc: hash tables and hash functions | B10 uses a dict only (lesson `05-hash-tables-and-hash-functions`) | missing |
| Doc: DFS, BFS | D07, T07 (index rows, owned by AQ-3 and AQ-4) | merged |
| Doc: Dijkstra | none | missing |
| Doc: A* | none | missing |
| Doc: Trie | none (lesson `16-tries`) | missing |
| Doc: dynamic programming and recursion | B09, B11, F02, F06, T06 | full |
| Doc: bit manipulation and math | S00 (bit path), F05, B04, B05 | full |
| Doc: complexity analysis | every file section 10 | full |

Checked with a grep for "dijkstra", "trie", "a*", "quicksort", "mergesort" in all example-question files: only a lesson link in `F05` matched. The lessons `19-shortest-paths-dijkstra-and-a-star` and `16-tries` exist in the manifest, but no question practises them.

## 5. [GUESS] and [CONFIRM] table

No [CONFIRM] marks exist. "Source" is what in my inputs settles the claim.

| file:line | Claim | Settled? |
|---|---|---|
| 00-index.md:8 | Difficulty column matched by order [GUESS on the row match] | Yes. The pack lists 17 ratings for B2 to B18 (counted above). |
| B01:3 | Pack difficulty "Medium", row match | Yes, same count. |
| B01:24 | Max radius 1e5, non-negative coordinates | No. Pack gives only the 1e3 and 1e5 limits. |
| B01:240 | Faster than per-column sweep exists | No. |
| B02:3, B04:3, B05:3, B06:3, B07:3 | Difficulty row match | Yes, same count. |
| B02:24, B04:25, B05:26, B06:26, B07:27 | Input size guesses | No. The pack gives no sizes. |
| B03:3, B03:4 | Method names and half-open rule from memory | No source in my inputs. The public problem matches my knowledge; not opened. |
| B03:29, B03:30 | Value range 1e9, 1e4 to 1e5 calls | No. |
| B05:226 | Library shuffle is Fisher-Yates | No source opened. Python's `random.shuffle` is Fisher-Yates in practice; label stays. |
| B07:3 | "Memory discussion" means free-list coalescing | No. The pack row has no detail. |
| B08:23 | Length up to 2000 | No. |
| B11:5, :8, :20 | All three problems are representatives; sizes | The pack confirms the three are unnamed or named only. Representatives stay [GUESS]. Public problems of the same shape exist (LC 933, LC 2547) but the pack does not tie them. |
| B11:26, :135, :255 | Part titles B11, B12, B14 | Same. |
| B11:251 | The real B12 may need a faster algorithm | No. |
| B13:25 | n and q up to 1e5 | No. |
| B15:3, :6, :29 | Standard stamping rules; grid size | No. The pack says "variant". |
| B16:3, :10, :28 | Skyline-style second part; size | No. The pack lists only "multiset". |
| B17:30 | Sizes up to 1e5 | No. |
| B18:25 | Up to 5e4 snaps | No. |

Printed LeetCode numbers: 2249, 715, 2193, 276, 146, 1146 come from the pack text and the files say so. The pack's corroborated list is 1242, 2249, 715, 146, 1146, 2193, 276, which matches the index. No invented numbers found.

## 6. Add list

| File name | Scope | Source row or topic | Owner |
|---|---|---|---|
| G01-dijkstra-shortest-path | Weighted graph, `heapq` Dijkstra with lazy delete, brute force Bellman-Ford, path rebuild, negative edge follow-up; test against Bellman-Ford on 300 random graphs | Rubrik doc Algo topic "Dijkstra's" | AQ-3 (nearest file D07) |
| G02-a-star-grid-pathfinding | Grid with walls, A* with Manhattan heuristic against BFS and Dijkstra; why the heuristic must not overestimate; tie-breaking | Rubrik doc Algo topic "A* algorithm" | AQ-3 |
| G03-trie-prefix-search | Trie with insert, search, starts_with, autocomplete top-k; dict children vs array; memory follow-up; compare with sorted list plus bisect | Rubrik doc Algo topic "Trie" | AQ-3 |
| G04-bfs-dfs-grid-and-graph | Number of islands, shortest steps in a grid, iterative DFS (no recursion limit), level order; cycle detection | Rubrik doc "DFS, BFS"; today only D07 and T07 touch it | AQ-3 |
| G05-quicksort-mergesort-from-scratch | Both sorts, quickselect for k-th largest, stability, worst case and random pivot; test against `sorted` | Rubrik doc "Sorting and searching (QuickSort, MergeSort, Binary Search)" | AQ-2 (nearest file B17) |
| G06-hash-table-from-scratch | Chaining and open addressing, resize at a load factor, hash function choice, delete with tombstones; test against `dict` | Rubrik doc "Hash tables and hash functions" | AQ-2 (nearest file B10) |

Also apply inside existing files (not new files): B08 Fenwick code, B16 heap with lazy delete code, B11 second B12 representative (LC 2547 shape, [GUESS]), B03 node-count test.

## 7. Index rows the index owner (AQ-1) must add or change

`R/algorithm-coding/example-questions/00-index.md`

1. **Delete `:10`** (the B12 and B14 "not in this file set" note).
2. **Add row** `| B12 | Minimum-cost array splitting (OA, representative) | DP over split points | Medium DP (secondary) | yes | [B11](B11-unnamed-oa-patterns.md) |`
3. **Add row** `| B14 | "Ping Log" (named only, representative) | sliding window, deque | Not rated | no | [B11](B11-unnamed-oa-patterns.md) |`
4. **Change the B11 row** title to "Unnamed OA patterns: DP on strings (B11), B12, B14 representatives, all [GUESS]".
5. **Change `:8`** from "[GUESS on the row match]" to "matched by counting 17 ratings to B2 to B18, reliable". Make the same change in the Pack difficulty sentence of B01 to B07 (lines listed in section 5).
6. **Add rows** G01 to G06 once the owners write them (names in section 6), with pattern, "Rubrik doc topic" in the Pack difficulty column, and links.
7. **Add a new section "Rubrik doc Algo topics"** with the table from section 4 (topic, file, status), so Dharini can see Dijkstra, A*, Trie, sorting, hashing and BFS/DFS are covered.
8. **Add to the practice order table** a row "G01 to G04, G05, G06 | Graphs, tries, sorting, hashing | The Rubrik doc names them; do them before the F-set". Put it before item 9.
9. **Extend the one-problem-one-file sentence** (`:30`) with: pack D1 is in A06, D3 is in A16, D8 is in A17, and B11 holds B11, B12 and B14.
10. **Change B01's row title** to add "(about 12 s in Python for 1,000 big circles)" after the B01 fix.

Skipped or not checked: LeetCode pages were not opened (statement text for B03, B15, B16 not compared); the 10-run thread check did not apply because no block uses threads; B06 and S00 were tested only through their own asserts plus my S00 BFS comparison; I did not read every prose line of B04 to B07 and B10 to B18 beyond headings, follow-ups and greps.
