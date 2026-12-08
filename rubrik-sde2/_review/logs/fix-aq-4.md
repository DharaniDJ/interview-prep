# fix-aq-4 log (review RV-8 applied to T01-T10, new G07)

Source: `_review/review-rv-8.md`, section 3 (T01-T10), section 5 rows, section 6 T09 row, and the conductor decision on section 7 item 6 (G07).

## Findings
| ID | Sev | What I did |
|---|---|---|
| T01 constraints [GUESS] | - | Fixed. Replaced with the doocs mirror limits (1..10^9 energies, 0..10^9 energy, up to 10^5 enemies), as the review gives them. I did not re-open the README myself; the values come from the review's section 5. |
| T01-1 | low | Kept [GUESS] (attack-once variant, no source). |
| T02-1 | low | Fixed. [GUESS] replaced with the one-line proof (rounds <= m*n/3). |
| T02-2 | low | Fixed. Added a common-mistake line: the negative-mark trick needs candy values > 0. |
| T03-1 | low | Fixed. Margin 0.02 to 0.03 in code and text. Text says a smaller margin could fail about 1 time in 100 [GUESS, not computed], and that the exact mapping test is the real proof. |
| T04-1 | low | Skipped on purpose. The limits stay [GUESS] until someone opens the 3Sum and 4Sum READMEs (review says keep). |
| T05-1 | low | Kept (correct handling of the unchecked Reorganize String number). |
| T06 limit | - | Fixed. [GUESS] replaced with `1 <= s1.length <= 30` (from review section 5). Brute-force rate [GUESS] kept. |
| T07 limit | - | Fixed. [GUESS] replaced with `1 <= s.length <= 25`, at most 20 parentheses (from review section 5). |
| T08-1 | low | Fixed. [GUESS] replaced with a short spanning-tree path argument. It is my own sketch, not a cited source. |
| T09-1 | low | Fixed. Added "mID >= 1, 0 means free" to the clarifying table. |
| T09-2 | medium | Fixed (in words, as the review asks). New follow-up row: neighbour merge with `bisect`, with its cost. Code still uses the full re-merge, and the file already says it is a shortcut. The n/size/mID <= 1000 [GUESS] kept (not opened). |
| T10-1 | low | Fixed. Replaced the contradicting sentence with the confirmed `0 <= value <= 1000` and a note on what I would do if values could be negative. |
| Section 5 row for T03 (static weights, float weights) | - | Kept as [GUESS] (no source). |
| Section 7 item 4 (LeetCode numbers in index) | - | Not mine. Index is AQ-1's. |

## New file
`algorithm-coding/example-questions/G07-bit-manipulation-classics.md`: single number, power of two, counting bits (Kernighan and DP), reverse bits, subsets by bitmask, and a table on Python unbounded and negative ints. Same 14 sections as the T files. Links lesson 11 and F05.
LeetCode numbers printed (136, 231, 338, 190, 191, 78) were each checked by fetching the doocs/leetcode `README_EN.md` heading this session. A follow-up on "appears 3 times" and "two singles" prints no number (not opened) and is marked [GUESS].

## Runs (perl alarm 60, python3 3.12)
- Rebuilt T01-T10 from templates plus scripts. All 20 earlier scripts re-ran, exit 0. Random brute-vs-optimal checks inside: T01 300, T02 300, T03 mapping + 20000 draws, T04 300, T05 150, T06 300, T07 300, T08 300, T09 200, T10 200.
- G07: `g07_brute.py` exit 0, `g07_best.py` exit 0 (500 random rounds vs brute and built-ins).
- Final check: I extracted every ```python block from the 10 T files and G07 and ran each one: all 22 blocks exit 0.

## Link check
Every relative link in T01-T10 and G07 resolves to a file on disk now (loop over all `](./..)` links, no MISSING). This includes the A16, A18, A05, B04, B05, B07 and lesson links.

## Not done / caveats
- T04 limits and T09 limits stay [GUESS] (README not opened).
- I did not edit any 00-index.md. AQ-1 must add the G07 row.
- T01 constants rely on the review's quoted values, not my own fetch.
- G07 big-int cost claim is marked [GUESS].
