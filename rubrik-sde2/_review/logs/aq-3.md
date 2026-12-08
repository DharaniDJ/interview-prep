# AQ-3 log

## Files written (R/algorithm-coding/example-questions/)
F01-min-swaps-binary-palindrome, F02-oa-trees-and-partition-dp-patterns, F03-distribute-elements-two-arrays-ii, F04-minimum-replacements-to-sort, F05-bitmask-subset-selection, F06-two-player-game, D04-leaderboard, D05-directory-tree-sizes, D06-template-variable-expansion, D07-app-install-order-cycles (all `.md`).
Each has 14 sections in the requested order. F01-F06 also have the three-line timed-OA summary.

## Sources read
- SDE2 research pack PDF (text extracted with PDFKit): section 6 (D4-D7), section 7 (F1-F3, OA advice "summarise inputs, rules and output in three lines before coding").
- 00-ai-rules.md sections 3, 4, 10, 11.
- doocs/leetcode README_EN on raw.githubusercontent.com (titles and constraints, not leetcode.com): 3072, 2366, 1125, 486, 410, 543, 132, 124. Numbers and titles match.
- B08 file, as a format reference.
- Not read: Rubrik interview PDF, handoff md, OSTEP (no OSTEP links used; this task is algorithm questions).

## Script runs (python3 3.12, `perl -e 'alarm shift; exec @ARGV' 120`). Each has a brute and an opt script; real output is pasted in the files.
| Script | Result |
|---|---|
| F01 brute / opt | pass / pass (opt matches BFS on all binary strings of length 0-10) |
| F02 brute / opt | pass / pass |
| F03 brute / opt | pass / pass (500 random; n=100000 in about 0.3 s) |
| F04 brute / opt | pass / pass (BFS check on small arrays) |
| F05 brute / opt | pass / pass (300 random) |
| F06 brute / opt | pass / pass (300 random) |
| D04 brute / opt | pass / pass (2000 random steps, 4 threads) |
| D05 brute / opt | pass / pass (chain 5000 deep) |
| D06 brute / opt | pass / pass |
| D07 brute / opt | pass / pass (200 random graphs) |
One early failure: my own wrong assert in F01 (`000111` should be -1, not 1). Fixed, and the formula was checked against BFS.

## Guesses and limits
- F02, F05, F06 problems are my picks, marked [GUESS]. The pack does not name them.
- F01 exact statement, and the D04-D07 rules (ties, ranges, syntax) are my choices, marked [GUESS].
- D04 uses one `threading.Lock` only. No forbidden thread classes.
- Constraint "about 20 piles" for 486 and "16 skills / 60 people" for 1125 are not checked; marked [GUESS].
- Links to lesson files and other question files use manifest names and were not checked on disk.
- Skipped: B12 and B11 were not read, so F02's link to B11 is by name only. No git commands. No subagents.
- Build scripts and scratch files are in $KIROCREW_SCRATCH/aq3 (not in the pack).
