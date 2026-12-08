# Review RV-8: algorithm questions F01-F06, D04-D07, T01-T10

Reviewer: RV-8. Report only. I edited no prep file or index.
Root R = `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2`. Question files are in `R/algorithm-coding/example-questions/` (called QD below).
My scratch: `$KIROCREW_SCRATCH/rv8` (extracted blocks, testers `t1.py`, `t2.py`, `t3.py`).

## 1. Verdict

1. All 20 files are sound. 40 of 40 code blocks run with exit 0 (60 s alarm). My own random testers (brute vs optimal, 300 to 2000 cases each) found no wrong answer in any file. All pasted outputs match a real re-run, ignoring timings.
2. No high-severity finding. The medium findings are: the D04 thread test passes even with the lock removed (so it proves nothing), F02 names four problems but codes two, F05 crashes on an uncoverable skill set, and F01 has one wrong follow-up sentence.
3. Dijkstra, A* and Trie (and QuickSort/MergeSort, hash table from scratch) are practised by NO question in S00, B, F, D or T. Only lessons 16 and 19 cover them. The add list in section 6 proposes N01 to N07. The index already plans G01 to G06 for the same gap, with names that are not in the manifest. The conductor must pick one scheme.

## 2. Run table

Command: `perl -e 'alarm shift; exec @ARGV' 60 python3 <block>.py`. Each file has 2 python blocks: block 0 = brute force, block 1 = optimal with asserts.

| File | Blocks | Runs (exit 0) | Thread code | My random check (brute vs optimal) |
|---|---|---|---|---|
| F01 | 2 | 2/2 | no | 300 strings len 0-9: pass |
| F02 | 2 | 2/2 | no | 300 trees (diameter) and 300 splits: pass |
| F03 | 2 | 2/2 | no | 300 arrays: pass |
| F04 | 2 | 2/2 | no | 300 + 300 arrays (BFS brute, values <= 6): pass |
| F05 | 2 | 2/2 | no | about 400 skill sets, size and coverage checked: pass |
| F06 | 2 | 2/2 | no | 400 games: pass |
| D04 | 2 | 2/2 | yes, 10 runs: 10/10 pass | not mine to redo (file has 2000 random steps); see finding D04-1 |
| D05 | 2 | 2/2 | no | 300 random trees: pass |
| D06 | 2 | 2/2 | no | 2000 random templates: pass (when both raise, the error type can differ, see D06-1) |
| D07 | 2 | 2/2 | no | 400 random graphs, cycle path checked edge by edge: pass |
| T01 | 2 | 2/2 | no | 400 cases vs bitmask search: pass |
| T02 | 2 | 2/2 | no | 500 boards: pass, input not mutated |
| T03 | 2 | 2/2 | no | `pick_from(r)` for every r equals the expanded pool, 300 weight lists: pass |
| T04 | 2 | 2/2 | no | 500 arrays, 3Sum and 4Sum, no duplicates, input not mutated: pass |
| T05 | 2 | 2/2 | no | 500 task lists, formula = simulation = exhaustive: pass |
| T06 | 2 | 2/2 | no | 400 string pairs: pass |
| T07 | 2 | 2/2 | no | 500 strings: pass, no duplicate answers |
| T08 | 2 | 2/2 | no | 400 cases: pass |
| T09 | 2 | 2/2 | no | file's own 200-run check; I did not add mine (see T09-1) |
| T10 | 2 | 2/2 | no | file's own 200-run check vs deque |

Banned-name grep over the 20 files (queue, concurrent, Semaphore, Event, Barrier, Timer, multiprocessing, RLock): no code hit. "queue" appears only in prose and in `collections.deque` use. Only D04 has thread code: one `threading.Lock`, always taken with `with`, no wait/notify, threads joined. Buzzword grep (leverage, robust, seamless, synergy, cutting-edge, delve): none. Em-dash: none. Trailing code comments: none. Inclusive terms: no hit. No URL anywhere in the 20 files.

## 3. Findings per file

Severity: high = wrong or misleading for the interview, medium = weak or unproven claim, low = polish.

### F01 `QD/F01-min-swaps-binary-palindrome.md`
- **F01-1 (medium).** Line 251 says "Returning `bad` instead of `ceil(bad / 2)` (that is the neighbours-only idea)". This is wrong. With neighbour swaps the answer is not `bad`. Fix: replace the bullet with "Returning `bad` (counting one swap per bad pair). Two bad pairs share one swap."
- **F01-2 (medium).** Line 233 says the neighbours-only version is "match outside letters greedily like B08, O(n^2)" with no check. Fix: either add a short script with a BFS check over adjacent swaps (the BFS in section 7 needs only `j == i + 1`), or mark the sentence [GUESS] and say it needs the B08 two-pointer method.
- **F01-3 (low).** Line 38 "case does not matter (there is no case)" is noise. Delete it.
- **F01-4 (low).** The prompt statement is [GUESS] (lines 3, 14, 31, 32). That is honest and correct. Keep. Add one line to section 1: "If the interviewer says adjacent swaps, the formula changes. Ask first." (The question is in section 3 but the consequence is not.)
- Verified: formula equals BFS on all strings up to length 10 (file) and on my 300 random strings.

### F02 `QD/F02-oa-trees-and-partition-dp-patterns.md`
- **F02-1 (medium).** The table (lines 11-18) names 543, 124, 410, 132 but only 543 and 410 have code. 124 (max path sum) and 132 (palindrome cuts) are the ones with real traps (negatives; building the palindrome table). Fix: add a third python block with `max_path_sum` and `min_cut`, each with a brute force and a random check, and paste real output. Or move 124 and 132 to their own small files and say so (see N-list note).
- **F02-2 (medium).** Line 121 and 258 mention binary search on the answer for 410 but the file has no code for it. A strict interviewer expects the O(n log S) version for n up to 10^5. Fix: add `split_binary_search(nums, k)` (greedy count of parts for a given cap) and the 200 random check against `split_min_largest`.
- **F02-3 (low).** Line 269 contradicts itself: "about 10 minutes per problem" and then "about 20 minutes each". 75-90 minutes for four is about 20. Fix: write "about 20 minutes per problem (pack, item F3: 75 to 90 minutes for four)". Also, the pack's item F2 is a different set from F3, so say the timing is borrowed from F3.
- **F02-4 (low).** Recursion depth: the 500-node chain test passes, but the 10^5 case in the follow-up (line 273) has no code. Fix: add an iterative post-order `diameter_iter` of about 15 lines, since this is a likely follow-up.
- Verified: 543 and 410 code agree with their brute forces on my 300 + 300 random cases.

### F03 `QD/F03-distribute-elements-two-arrays-ii.md`
- **F03-1 (low).** The pasted time `0.50s` (line 205) differs from the author log (0.3 s). Judge by asserts, so fine. Fix: say "about half a second on a laptop, your time will differ".
- **F03-2 (medium).** Follow-up missing: "what is the answer if values can be negative or floats?" (rank compression still works). Add one follow-up: "Can you do it without a Fenwick tree?" (`bisect.insort` is O(n) per insert but a fast C memmove; say so; a `SortedList` is not allowed).
- LC 3072 title, example `[2,1,3,3] -> [2,3,1,3]` and the tie order (greater count, then shorter, then arr1) match the problem. Number confirmed in the doocs mirror (my own check of folder list; constraints 3 <= n <= 10^5 match my memory of the problem).

### F04 `QD/F04-minimum-replacements-to-sort.md`
- **F04-1 (medium).** The brute force (BFS over arrays) is exponential in the VALUES, not only in n. My tester hung on n=6 with values up to 9 and had to be cut to n <= 4, values <= 6. The file says nothing about this. Fix: in section 5, state "this BFS only works for sum of values below about 20" and keep the test inputs that small.
- **F04-2 (low).** Add a follow-up with a spoken answer: "Why is the greedy right going from the right?" is there, but "What if the array is empty or has one item?" is not. Add it (answer 0).
- Verified: optimal equals BFS on 300 + 300 small arrays; `[3,9,3] -> 2` matches the problem example.

### F05 `QD/F05-bitmask-subset-selection.md`
- **F05-1 (medium).** `return best[full]` (md line 115) raises `KeyError` when the people cannot cover the skills. `bit[s]` (line 105) raises `KeyError` for a skill that is not in `req_skills`. A strict interviewer asks. Fix: `return best.get(full)` with the comment "None means impossible", and say in section 3 that LC 1125 guarantees a team exists and every person skill is listed (confirmed in the problem constraints, doocs mirror).
- **F05-2 (medium).** Follow-up missing: "How would you pick the team in O(2^s * m) with an array instead of a dict?" and "Why is the first-person-order DP correct (no person used twice)?" The mistake list (line 211) names the double-use trap but the follow-ups do not explain why the snapshot `list(best.items())` prevents it. Add both with spoken answers.
- **F05-3 (low).** The representative is [GUESS] (line 3). Constraints [GUESS] at lines 28-29 are now settled: the doocs README_EN says `1 <= req_skills.length <= 16` and `1 <= people.length <= 60`. Remove the [GUESS] on both and cite "doocs/leetcode README_EN for 1125".
- Verified: team size equals the combination brute force and the team covers all skills on my ~400 random cases.

### F06 `QD/F06-two-player-game.md`
- **F06-1 (medium).** The pack says only "two-player game". LC 486 is a [GUESS] (line 3), correct. But the file practises one game shape. The same OA slot could be Nim, a stone game with 1 to 3 piles, or a subtraction game. Fix: add N07 (see add list) and link from the follow-up at line 204.
- **F06-2 (low).** Lines 156 and 205 flag "even length: first player never loses" as [GUESS]. A short proof settles it, so the guess can go: sum the even-indexed piles and the odd-indexed piles. The first player picks the bigger group and can force taking every pile of that group (always take the end of that parity). Add these three lines and drop the [GUESS].
- **F06-3 (low).** LC 486 `nums.length <= 20` is confirmed (doocs mirror); the line 14 [GUESS] can be removed.
- Verified: 400 random games match the full game tree.

### D04 `QD/D04-leaderboard.md`
- **D04-1 (medium).** The thread test (md lines 209-223) does not prove the lock is needed. I replaced the lock by `contextlib.nullcontext()` and the test passed 10 of 10 runs. The file says (item 6, line 91) that the update is "not atomic, even with the GIL". The test must be able to fail. Fix: (a) many players, not one, and after the threads finish assert `tree` count equals `len(score)` and rank/top_k equal a replay; (b) call `sys.setswitchinterval(1e-6)` at the start of the thread section; (c) in the text, run the unlocked version once and paste the failing assert, or say honestly "on CPython 3.12 this race is rare, and I show the invariant check instead".
- **D04-2 (medium).** The Fenwick tree forces `max_score` (default 100000). The prompt (pack D4) gives no range. A strict interviewer may call this a hidden assumption. The file does say it (line 27, follow-up at line 280). Fix: state it in the 45-minute row "0-5" as one of the first questions, and add the `bisect` sorted-list version as a 15-line second block so the answer works without a range. Or reduce the claim: "if scores are unbounded I use `bisect.insort` on a list of (score, name), O(n) insert, O(log n) rank".
- **D04-3 (low).** `get_rank` on an unknown player raises `KeyError` (md line 54, 144). Add one edge test and one spoken line ("I raise KeyError; the interviewer may prefer None").
- **D04-4 (low).** Section 13 list (lines 84-92) is numbered 1-6 and reads like the thought process, while section 6 holds the common mistakes. Check that the headings and bodies of sections 6 and 13 are not swapped. (I read the file by line and the numbered list at lines 84-92 sits under the thought-process heading, so this is probably fine. Please re-check.)
- Verified: 10 of 10 thread runs pass; no banned names; lock released by `with`.

### D05 `QD/D05-directory-tree-sizes.md`
- No wrong answer. Iterative post-order, chain of 5000 deep passes (file), my 300 random trees pass.
- **D05-1 (low).** `isinstance(child, dict)` treats `bool` or `float` sizes as files. Add one clarifying row: "sizes are non-negative ints".
- **D05-2 (low).** Follow-up list is good (symlinks, hard links, huge tree, update one file). Add "What do you return for a path that is a file, not a folder?" Answer: the file size, from the same dict walk (not stored now; say so).

### D06 `QD/D06-template-variable-expansion.md`
- **D06-1 (low).** Brute force and optimal raise different errors on a template that has both an undefined variable and a cycle (the brute checks undefined first, the optimal hits the cycle first). Both are valid. Add one sentence in section 9: "when both problems exist, which error comes first is my choice; I say it out loud."
- **D06-2 (low).** The expansion-size blow-up follow-up exists (line 262 area). I confirmed it: 25 levels of `${next}${next}` give a 33,554,432-character result in 0.03 s. Add this number to the spoken answer; it makes the risk concrete.
- Recursion limit follow-up exists (line 266). I confirmed `RecursionError` at depth 2000.

### D07 `QD/D07-app-install-order-cycles.md`
- No wrong answer. Cycle path printed is a real cycle: I checked every edge `u -> v` of the reported path against `deps` on 400 random graphs.
- **D07-1 (low).** The `UnknownDependency` check is before the sort (good). Add an edge test for a self-dependency `{"a": ["a"]}` (the code raises CycleError `a -> a`, which I ran; the file does not assert it).
- **D07-2 (low).** Line 250: "the number of levels is the shortest install time with unlimited workers" is true only with unit install time. Add "if each install takes one unit".

### T01 `QD/T01-maximum-points-after-enemy-battles.md`
- No wrong answer: formula equals the bitmask search on 400 random cases. Constraints confirmed in the doocs mirror (1 <= n <= 10^5, energies 1 to 10^9, currentEnergy 0 to 10^9), so the [GUESS] at line 28 can be settled.
- **T01-1 (low).** Line 201 follow-up is [GUESS] ("attack only once"). Keep it as a guess. It is not a LeetCode variant I can confirm.

### T02 `QD/T02-candy-crush.md`
- No wrong answer: 500 random boards, input not mutated.
- **T02-1 (low).** The [GUESS] at line 217 can be removed. Each round turns at least 3 non-zero cells to 0 and a cell never becomes non-zero again, so rounds <= m*n/3. State the proof in one line.
- **T02-2 (low).** The brute force scans each run with a nested loop. Say once that the "mark with negatives" trick needs candy values > 0 (0 is empty). Check the file says it in section 3 (it does for the empty cell; add the positive-value sentence to the common mistakes).

### T03 `QD/T03-random-pick-with-weight.md`
- No wrong answer. `pick_from(r)` equals the expanded pool for every r in 300 weight lists, so the mapping is exact; the statistical test is only a smoke test.
- **T03-1 (low).** The shares test uses `random.seed(7)` with margin 0.02 on 20,000 draws. It is deterministic for this seed. Say "a different seed can fail 1 time in about 100" or widen the margin to 0.03.

### T04 `QD/T04-3sum-and-4sum.md`
- No wrong answer; no duplicates; input is not mutated (I checked).
- **T04-1 (low).** Limits [GUESS] at line 26 are right (3Sum about 3000, 4Sum 200 in the LC problems) but not checked in the mirror by the author. I did not open those two READMEs either. Keep the [GUESS] until someone opens them.

### T05 `QD/T05-task-scheduler.md`
- No wrong answer: formula = simulation = exhaustive on 500 cases (n from 0 to 4).
- **T05-1 (low).** Line 220 says "I did not check the LeetCode number, so I do not print it" for Reorganize String. That is the right handling. Keep.

### T06 `QD/T06-scramble-string.md`
- No wrong answer on 400 pairs. Limit "about 30" at line 25 is confirmed (doocs mirror: `1 <= s1.length <= 30`). Remove [GUESS] there. The brute-force rate [GUESS] at line 65 can stay.

### T07 `QD/T07-remove-invalid-parentheses.md`
- No wrong answer on 500 strings. Limit at line 29 ("about 25") is confirmed: `1 <= s.length <= 25`, at most 20 parentheses. Remove [GUESS].

### T08 `QD/T08-smallest-string-with-swaps.md`
- No wrong answer on 400 cases.
- **T08-1 (low).** Line 197 [GUESS] "swaps along edges reach any order" is a standard fact (adjacent-edge transpositions generate every permutation of a connected component). Replace [GUESS] with a two-line proof: swap along a spanning tree path to bring any element to any place, and repeat.

### T09 `QD/T09-design-memory-allocator.md`
- **T09-1 (low).** Both classes use 0 as "free" or "no owner". LC 2502 has `mID >= 1`, so this is fine, but the file does not say it. Add to section 3: "mID is at least 1; 0 means free."
- **T09-2 (medium).** `free_memory` rebuilds the free list with a full merge pass, `O(f)` per free (md line 123 area). The author calls it a shortcut. A strict interviewer asks for neighbour merge by `bisect` only. Fix: add the `bisect` neighbour-merge version as a follow-up answer in words, and mark the cost.
- LC limits (`n, size, mID <= 1000`) are [GUESS] in the file. I did not open the README, so I leave it as is.

### T10 `QD/T10-design-circular-queue.md`
- **T10-1 (low).** Line 22 "Can values be negative? Yes, so -1 from front is ambiguous" contradicts its own [GUESS] that LC values are 0..1000 (confirmed in the mirror: `0 <= value <= 1000`, `1 <= k <= 1000`). Fix: "In LC values are 0..1000, so -1 is a safe signal. If they could be negative I would raise or return a tuple."
- No wrong answer; 200 random runs vs deque; no thread code.

## 4. Coverage matrix (my area)

Status: full = a file practises it with brute force, optimal, tests. merged = covered inside another file. missing = no question.

| Source row (pack section) or Rubrik topic | File | Status |
|---|---|---|
| F1 min swaps to binary palindrome | F01 | full |
| F2 four DSA: trees, partition DP, array | F02 | merged (2 of 4 named problems coded; 124 and 132 only in a table) |
| F3 ordered counting (LC 3072) | F03 | full |
| F3 greedy array splitting (LC 2366) | F04 | full |
| F3 bitmask subset selection | F05 | full ([GUESS] representative 1125) |
| F3 two-player game | F06 | full ([GUESS] representative 486; other game shapes missing) |
| F4 ten MCQs + one DSA | M01 (outside my area) | not reviewed |
| D4 leaderboard | D04 | full |
| D5 directory-tree total sizes | D05 | full |
| D6 template variable expansion | D06 | full |
| D7 install order and cycles | D07 | full |
| Tier 3: Maximum Points After Enemy Battles | T01 | full |
| Tier 3: Candy Crush | T02 | full |
| Tier 3: Random Pick with Weight | T03 | full |
| Tier 3: 3Sum / 4Sum | T04 | full |
| Tier 3: Task Scheduler | T05 | full |
| Tier 3: Scramble String | T06 | full |
| Tier 3: Remove Invalid Parentheses | T07 | full |
| Tier 3: Smallest String With Swaps | T08 | full |
| Tier 3: Design Memory Allocator | T09 | full (links A18) |
| Tier 3: Design Circular Queue | T10 | full (links A16) |
| Tier 3 names owned by others (Stamping the Grid, LRU, Count Lattice, Snapshot Array, Web Crawler, Range Module, Paint Fence) | B15, B10, B01, B18, A07, B03, B09 | not reviewed here |
| Rubrik: Dijkstra | none | **missing** (lesson 19 only) |
| Rubrik: A* | none | **missing** (lesson 19 only) |
| Rubrik: Trie | none | **missing** (lesson 16 only) |
| Rubrik: QuickSort, MergeSort | none | **missing** (lesson 09 only) |
| Rubrik: hash tables and hash functions | B10 (dict inside LRU), D06, F03 use dicts | missing as a "build it" question (lesson 05 only) |
| Rubrik: DFS, BFS | D07 (topological), T07 (BFS) | merged; no plain grid/graph BFS-DFS file |
| Rubrik: binary search | B17, B18, T03 | merged |
| Rubrik: DP and recursion | F02, F06, T06, B09, B11 | full |
| Rubrik: bit manipulation and math | F05, S00, B04, B05 | full (no pure bit trick question: single number, power of two, popcount) |

Answer to the lead: **no question in S00, B, F, D or T practises Dijkstra, A* or Trie.** I grepped all 38 question files for `dijkstra`, `trie`, `A*`, `shortest`; the only hits are an unrelated sentence in D07 (line 250) and F04 (line 93).

## 5. GUESS and CONFIRM table

Only the files in my area. `Settled?` says whether a source settles it.

| file:line | Claim | Settled? |
|---|---|---|
| F01:3, 14, 31, 32 | Exact statement; n about 10^5; empty string returns 0 | No source. Pack says only "swap any two characters; -1 if impossible". Keep [GUESS] |
| F01:237 | More than two letters: harder, think of cycles | No source. Keep [GUESS] |
| F02:3, 11 | The four representatives (543, 124, 410, 132) | No source (pack row F2 is unnamed). Numbers and titles settled by doocs README_EN as the author says. I checked 543 and 410 titles by memory only. Keep [GUESS] |
| F02:43 | n up to 1000 for the partition DP | No source. Keep |
| F02:121, 258 | Binary search on the answer for 410 | Known standard method; settle by adding code (F02-2) |
| F02:269 | 10 vs 20 minutes per problem | Contradiction inside the line (F02-3). Pack F3 gives 75-90 min for four |
| F03:240 | Online values: balanced tree or dynamic segment tree | General knowledge; keep as [GUESS] |
| F05:3 | LC 1125 as the representative | No source. Number and title match; keep [GUESS] for "it is the asked one" |
| F05:16 | Any smallest group is fine | No source. Keep |
| F05:28, 29 | At most 16 skills, about 60 people | **Settled**: doocs README_EN for 1125 says `req_skills.length <= 16`, `people.length <= 60`. Remove the [GUESS] |
| F05:221 | Set cover is NP-hard | Known result (Karp, 1972); [GUESS] label can go |
| F06:3 | LC 486 as the representative | No source. Keep |
| F06:14 | About 20 piles in LC | **Settled**: doocs README_EN 486 `nums.length <= 20` |
| F06:31 | n up to a few thousand for O(n^2) | No source. Keep |
| F06:156, 205 | Even length: first player at least ties | **Settled** by a 3-line proof (section 3, F06-2) |
| D04:3, 27, 36 | Tie rule, range, thread safety are the author's choice; bounded scores | No source (pack row is secondary). Keep |
| D04:89 | top_k by `nsmallest` is fine | Judgement. Keep |
| D04:298 | Shard by hash for many servers | Design talk. Keep |
| D05:3, 27 | Input format; depth unknown | No source. Keep |
| D06:3 | `${name}` syntax and error choices | No source. Keep |
| D07:3 | Inputs, tie rule, error types | No source. Keep |
| D07:262 | Listing all cycles via SCC | Standard; keep as spoken answer |
| T01:28 | Energies >= 1 | **Settled**: doocs README_EN 3207 `1 <= enemyEnergies[i] <= 10^9`, `0 <= currentEnergy <= 10^9` |
| T01:201 | Attack-once variant: two pointers | No source. Keep |
| T02:217 | Rounds bound m*n/3 | **Settled** by a one-line proof (T02-1) |
| T03:24, 177 | Static weights; float weights | No source; design answers. Keep |
| T04:26 | Limits 3000 and 200 | Not opened by me. Keep until checked |
| T05:220 | Reorganize String number not checked | Correct handling. Keep |
| T06:25 | n about 30 | **Settled**: doocs README_EN 87 `1 <= s1.length <= 30` |
| T06:65 | Brute rate unproven | Keep |
| T07:29 | About 25 characters | **Settled**: doocs README_EN 301 `1 <= s.length <= 25`, at most 20 parentheses |
| T08:197 | Swaps along edges reach any order | Standard fact; a proof settles it (T08-1) |
| T09:23 | Small n | Not opened. Keep |
| T10:22 | Values 0..1000 | **Settled**: doocs README_EN 622 `0 <= value <= 1000`. Fix the contradicting sentence (T10-1) |

LeetCode number and title spot check (my own, against the doocs/leetcode GitHub mirror, `README_EN.md` fetched with HTTP 200): 3207 (Medium, Greedy), 2502 (Medium, Design), 723 (Medium), 1125 (Hard, Bit Manipulation), 87, 486, 2366, 622. All eight folder names match the numbers and titles in the files. I did not open leetcode.com. Numbers 3072, 543, 410, 132, 124, 528, 15, 18, 621, 301, 1202 I know from memory and match the files; they are not checked in the mirror by me. The index (`QD/00-index.md` lines 105-108) still says "I did not verify them on LeetCode" and lists only the pack's numbers, which now contradicts the F and T files.

## 6. Add list

Proposed names follow the N-scheme from the brief. The index already plans `G01` to `G06` (see section 7); the conductor merges the schemes.

| Proposed file | Scope (one line) | Source | Proposed owner |
|---|---|---|---|
| `N01-dijkstra-shortest-path.md` | Weighted graph, `heapq` Dijkstra with lazy deletion, brute force Bellman-Ford, path rebuild, negative-edge follow-up | Rubrik doc: "Graphs & Trees (DFS, BFS, Dijkstra's, A*, Trie)" | AQ-3 (nearest: D07) |
| `N02-a-star-grid-pathfinding.md` | Grid A* with Manhattan heuristic, brute force BFS, why the heuristic must not overestimate, tie-breaking | Rubrik doc: A* | AQ-3 (nearest: D07) |
| `N03-trie-prefix-search-and-autocomplete.md` | Insert, search, starts_with, delete, top-k autocomplete, memory trade-off vs a dict of prefixes | Rubrik doc: Trie | AQ-3 (nearest: D05, a tree walk) |
| `N04-quicksort-mergesort-from-scratch.md` | Write both sorts, in-place partition, pivot choice, stability, quickselect, a 10^6-element timing note | Rubrik doc: "Sorting & Searching (QuickSort, MergeSort, Binary Search)" | AQ-4 (nearest: T04, sort-based) |
| `N05-hash-table-from-scratch.md` | Open addressing or chaining, resize, hash function for strings, collision test, link to lesson 05 | Rubrik doc: "Hash Tables & Hash Functions" | AQ-4 (nearest: T03/T10 design-style) |
| `N06-bfs-dfs-grid-and-graph.md` | Islands, shortest steps in a grid, connected components, iterative DFS to avoid the recursion limit | Rubrik doc: DFS, BFS (feeds N01 and N02) | AQ-3 (nearest: D07) |
| `N07-stone-game-and-nim-variants.md` | Take 1 to 3 piles, Nim with XOR, subtraction game; memoised win/lose DP; link to F06. Mark LeetCode numbers [GUESS] until opened | Pack item F3 "two-player game" (unnamed) | AQ-3 (nearest: F06) |

Edits to existing files (not new files), owner AQ-3 unless noted:

| File | Edit |
|---|---|
| `F02` | Add code and tests for 124 and 132, the binary-search version of 410, and an iterative diameter (F02-1, F02-2, F02-4) |
| `F05` | Return `None` for an uncoverable set; two more follow-ups (F05-1, F05-2) |
| `D04` | Replace the thread test so it can fail; add the unbounded-score `bisect` version (D04-1, D04-2) |
| `T09` (AQ-4) | Describe the `bisect` neighbour-merge follow-up (T09-2) |

## 7. Index rows the index owner must add or change (`QD/00-index.md`)

1. **Plan conflict.** Lines 94-100 ("Rubrik doc Algo topics") link to `G01-dijkstra-shortest-path`, `G02-a-star-grid-pathfinding`, `G03-trie-prefix-search`, `G04-bfs-dfs-grid-and-graph`, `G05-quicksort-mergesort-from-scratch`, `G06-hash-table-from-scratch`. None is in the manifest, and the manifest has no G files. After the conductor's choice, either rename these links to `N01` to `N06` or tell the authors to use G names. Do not leave links to files that will not exist.
2. Add rows to the main table for N01 to N07 (ID, title, pattern, "Rubrik doc topic, not a pack row", file). Pack difficulty cell: "not rated in pack".
3. Rows F02, F05, F06: put "[GUESS] representative" in the Pattern cell. Rows D04 to D07: the "Secondary? yes" cell is correct; keep it.
4. Rows T01 to T10 and F03, F04: add the LeetCode number to the Title cell (3207, 723, 528, 15 and 18, 621, 87, 301, 1202, 2502, 622, 3072, 2366). These are confirmed or known; the author files already print them.
5. Lines 105-108 "Honesty notes": change "I did not open LeetCode ... only numbers printed come from the pack ... did not verify" to say that the F, D and T files checked their numbers against the doocs/leetcode GitHub mirror (not leetcode.com), and which files did. The current text contradicts those files.
6. "Bit manipulation and math" row (line 102): status "full" is generous. S00, F05, B04, B05 use bits only lightly. Either set status to "partly" or add a pure bit question (single number, power of two, count bits) to the add list for AL-2/AQ-2.
7. "DFS and BFS" row (line 97): D07 and T07 are not plain BFS/DFS questions. Keep the G04/N06 link and set status "planned, new file".
8. "Binary search" row (line 95): add T03 (prefix sums + binary search) and F02 (binary search on the answer, after F02-2 is applied).
9. Practice order section (line 66 onward): place N01 to N03 after D07 and before the T files, since they are Rubrik-doc topics.

## 8. Not checked

- I did not open the Python system-coding handoff links (outside my files) and did not check the system-coding files that D04, T09 and T10 link to; links in my 20 files all resolve to existing files on disk (no typo found, anchors not checked).
- I did not open the doocs READMEs for 3072, 543, 410, 132, 124, 528, 15, 18, 621, 301, 1202 (see section 5).
- T09 and T10 random tests are the authors' own; I wrote none for them.
- D04 timing and the F03 0.5 s pasted time were not judged, by instruction.
