# AQ-5 log (2026-12-07)

## Files written (all in `R/algorithm-coding/example-questions/`)
- G01-dijkstra-shortest-path.md
- G02-a-star-grid-pathfinding.md
- G03-trie-prefix-search.md
- G04-bfs-dfs-grid-and-graph.md
- G05-quicksort-mergesort-from-scratch.md
- G06-hash-table-from-scratch.md

`00-index.md` was not touched. Each file has the 14 sections in the order asked. Each has two code blocks (brute force, optimal), each a self-contained script with a `__main__` assert block. Real output is pasted under "Test run".

## Sources read
- `R/_review/review-rv-7.md` section 6 and 7, `R/_review/review-rv-6.md` row A-1.
- `R/algorithm-coding/example-questions/B10-lru-cache.md` for the file format.
- doocs/leetcode folder listings on GitHub (API), to check numbers and titles: 743 Network Delay Time, 1091 Shortest Path in Binary Matrix, 208 Implement Trie (Prefix Tree), 200 Number of Islands, 215 Kth Largest Element in an Array, 912 Sort an Array, 706 Design HashMap, 994 Rotting Oranges.

## Scripts run (python3 3.12, `perl -e 'alarm shift; exec @ARGV' 60 python3 file.py`, in the scratch dir `/Users/nvchinta/.kiro/crew/scratch/cd9d6519/g`)
| Script | Result |
|---|---|
| g01_brute, g01_opt (300 random graphs vs Bellman-Ford) | pass |
| g02_brute, g02_opt (500 random grids A* = Dijkstra = BFS; 500 eight-way grids) | pass |
| g03_brute, g03_opt (300 random word sets vs set) | pass |
| g04_brute, g04_opt (300 + 300 random tests) | pass |
| g05_brute, g05_opt (500 random arrays vs sorted) | pass |
| g06_brute, g06_opt (100 random runs per map vs dict) | pass |

Bugs found and fixed while testing:
- G01: first negative-edge demo used my lazy version, which gave the right answer. Added the closed-set version to show the real failure (2 vs 1).
- G02: the brute-force assert for cell (3,0) was 8; the real answer is 7. The dry run first missed the dead-end cell (0,3); fixed after checking the expanded count (8).
- G03: `starts_with("")` on an empty trie returned true. Fixed.
- G05: first worst-case demo did not go quadratic with a 3-way swap partition; replaced with a naive first-pivot counter (1,124,250 = n(n-1)/2 for n = 1500). Quickselect rewritten in a simpler form.
- One shell call was blocked by a safety rule (false match on heredoc text; no data left the host). I wrote files with the file tool instead.

## Skipped or not checked
- LeetCode pages were not opened. Only numbers and titles were checked on the doocs listing; statements are my own words.
- Difficulty and input-size guesses are marked [GUESS]. No pack row exists for these topics.
- Octile distance (G02), median-of-medians, DAWG, 0-1 BFS, k-way merge, hash flooding and Timsort remarks are explained from general knowledge and not run or sourced; the files say so where relevant.
- Python `dict` internals and per-process string hash salting were not re-read in the docs for this task.
- Lesson links use manifest names; I only checked that the linked lesson files exist.
- No threads in any script, so the repeated-run check did not apply. No git commands. No subagents.
