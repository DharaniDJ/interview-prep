# AQ-4 log (Tier-3 breadth, T01-T10)

## Files written
All in `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2/algorithm-coding/example-questions/`:
T01-maximum-points-after-enemy-battles, T02-candy-crush, T03-random-pick-with-weight, T04-3sum-and-4sum, T05-task-scheduler, T06-scramble-string, T07-remove-invalid-parentheses, T08-smallest-string-with-swaps, T09-design-memory-allocator, T10-design-circular-queue (all `.md`). I did not write 00-index (AQ-1 owns it).
Each file has the 14 sections in the requested order. Code and "Test run" output were inserted by a build script from the real scripts, so the pasted output is real.

## Sources read
- Pack: `/Users/nvchinta/.kiro/crew/uploads/4143434bf88644b7b11d2e7ddfc29444_SDE2_Interview_Prep_Resources.pdf`, text extracted with PDFKit. Only the Tier 3 list (lines ~174-180) was read. It names the 10 questions with no LeetCode numbers for them.
- Rules file `00-ai-rules.md`: sections 3, 4, 10, 11 (and the template list). Python overrides Java.
- LeetCode numbers/titles checked through doocs/leetcode on GitHub (leetcode.com is blocked for me): folder names via the GitHub contents API for 3207 and 0723; `README_EN.md` fetched (HTTP 200) for 0015, 0018, 0087, 0528, 0621, 0622, 0301, 1202, 2502. I read the problem text for 3207, 2502 and 622. For 723, 621, 87, 301, 1202 and 528 I confirmed the title and number only and wrote the rules from my own knowledge of the problems.
- Numbers printed: 3207, 723, 528, 15, 18, 621, 87, 301, 1202, 2502, 622.
- OSTEP: no OSTEP links were opened (not needed for these breadth questions).
- Not opened: the Rubrik interview PDF, the handoff file.

## Script runs (perl alarm 60 or 120 s, python3 3.12.9), all exit 0
| Script | Result |
|---|---|
| t01_brute, t01_best | pass (best: 300 random cases vs brute) |
| t02_brute, t02_best | pass (300 random boards vs reference) |
| t03_brute, t03_best | pass (shares 0.199/0.506/0.295, seed 7) |
| t04_brute, t04_best | pass (300 random vs combinations) |
| t05_brute, t05_best | pass (formula = simulation = exhaustive, 150 cases) |
| t06_brute, t06_best | pass (300 random vs brute, n=30 under 5 s) |
| t07_brute, t07_best | pass (300 random vs 2^n brute) |
| t08_brute, t08_best | pass (300 random vs search brute) |
| t09_brute, t09_best | pass (LeetCode example; 200 random runs vs array) |
| t10_brute, t10_best | pass (200 random runs vs deque in test only) |

Bugs found while testing: T02 first expected grid (from memory of the LeetCode example) was wrong, so I replaced it with a reference check. T08 first brute ("swap if left is bigger") was wrong; I replaced it with a search, and the file explains why.

## Skipped / caveats
- Problem limits (array sizes, value ranges) are marked [GUESS]; I did not copy them.
- T06 says the brute force is exponential [GUESS on the exact rate]; I did not time it.
- T03 statistical test uses a fixed seed with a 0.02 margin; another seed could fail.
- T09 `free_memory` rebuilds the whole free list (a shortcut, noted in the file).
- Links to A16, A18, A05, B04, B05, B07 and lesson files follow manifest names and may not exist yet. They were not checked.
- No thread code in these files. T09 and T10 point to A18 and A16.
