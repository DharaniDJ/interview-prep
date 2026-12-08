# Fix log: AQ-2 applies review RV-7 (B08-B18)

Files changed (all in algorithm-coding/example-questions/): B08, B09, B10, B11, B16. B13, B15, B17, B18 had no high or medium finding and are unchanged. No 00-index edited. No git. No subagents. G05 and G06 skipped as told.

## Findings
| Finding | Level | Result |
|---|---|---|
| B08: infinite loop on impossible input (`abc`) | medium | Fixed. Odd-count check returns -1. Asserts for `abc` and empty string. Clarifying row, assumptions, follow-up and "Say it" updated. |
| B08: Fenwick O(n log n) not coded | medium | Fixed. New section 9B with `b08_fenwick` script. Checked against the O(n^2) greedy on 300 random valid strings. Complexity table has a new row. |
| B09: `num_ways(0, k)` wrong | low | Fixed. `n == 0` returns 0, assert added, assumption added. |
| B11: B12 representative invented | medium | Fixed. Added second representative (LC 2547 shape), brute force and O(n^2) DP, checked on 300 random inputs. Marked [GUESS] (pack does not tie B12 to it). Complexity table row added. Squared-sum version kept. |
| B11: B14 matches LC 933 | low | Fixed. Added "[GUESS] same shape as LC 933" in the table and Part 3. |
| B11 thread follow-up | low | No change needed (review says correct). |
| B16: sorted-list multiset is O(n) per shift | medium | Fixed. New section 7B: heap with lazy delete (`b16_heap`), asserted equal to the sorted-list version on 500 random inputs. Text in sections 10 and 12 updated. |
| B10: add LFU follow-up | low | Fixed. Spoken O(1) LFU answer added (count buckets, min_freq). |
| B13, B15, B17, B18 | none/low | No change. B18 sparse-array point already in follow-ups. |
| Trailing comments | rule | Checked all scripts: none trailing. |
| B03, B02, B01, 00-index findings | n/a | Not my files. |

## LeetCode numbers (rule 7)
LC 2547 and LC 933: I opened web search results (leetcode.com titles, leetcode.ca and algo.monster pages) and confirmed title, number and the 933 window `[t - 3000, t]`. The pack still does not tie B12 or B14 to them, so the [GUESS] markers stay. Other numbers (2193, 276, 146, 1146) remain "as written in the pack"; I did not open LeetCode for them.

## Script runs (perl alarm 60, python3 3.12.9). All 28 scripts pass.
b08_brute, b08_opt, b08_fenwick, b09_brute, b09_opt, b10_brute, b10_opt, b10_ordereddict, b11_edit_brute, b11_edit_opt, b11_lc2547_brute, b11_lc2547_opt, b11_ping_brute, b11_ping_opt, b11_split_brute, b11_split_opt, b13_brute, b13_opt, b15_brute, b15_opt, b16_brute, b16_heap, b16_merge, b16_opt, b17_brute, b17_opt, b18_brute, b18_opt: pass.
Random brute-vs-optimal checks exist in b08_opt (all arrangements), b08_fenwick (300), b09_opt, b11_lc2547_opt (300), b11_split_opt (200), b16_heap (500), b16_opt (500). Output in each md was regenerated from these runs.

## Link check
Every .md link in the nine files (lessons, 00-index, B07, A17) resolves to a file on disk now. Zero missing. No unfilled template markers or tracebacks in the files. No em dashes.

## Skipped
- Did not open LeetCode for 2193, 276, 146, 1146.
- Limits in clarifying tables stay [GUESS] (review says no source).
- B08 dry-run table still traces only `letelt` by hand.
