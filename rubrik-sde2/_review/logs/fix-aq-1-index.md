# Fix log: AQ-1 index (RV-8 section 7)

File changed: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2/algorithm-coding/example-questions/00-index.md` (only this file).

| RV-8 row | What I did |
|---|---|
| 1. Plan conflict (G vs N names) | Kept the G names, as the conductor decided. All six G links now resolve. |
| 2. Rows for N01 to N07 | G01 to G06 rows already existed; G07 row added. All G01 to G07 rows say "Rubrik doc topic, not a pack row; not rated in pack". N names ignored (N07 was folded into F06). |
| 3. F02, F05, F06 "[GUESS] representative" in Pattern; keep D04 to D07 "yes" | Done. D rows unchanged. |
| 4. LC numbers in Title cells | Added: F03 3072, F04 2366, T01 3207, T02 723, T03 528, T04 15 and 18, T05 621, T06 87, T07 301, T08 1202, T09 2502, T10 622. |
| 5. Honesty notes | Rewritten. Says the F, T and G files checked numbers against the doocs/leetcode GitHub mirror (not leetcode.com), names the files, says RV-8 re-checked eight numbers and lists the eleven it did not. F01 and the D files are not named as checked. |
| 6. Bit manipulation and math row | Points to G07 first, with light use in S00, F05, B04, B05. Status "G07 being written; partly covered until it exists" (not "full"). |
| 7. DFS and BFS row | G04 link kept. D07 and T07 now described as not plain BFS or DFS. Status "file on disk" (G04 exists now). |
| 8. Binary search row | Added T03 and F02. |
| 9. Practice order | Moved G01 to G07 after D07 and before the T files: rows are now 9 F set, 10 D05 to D07, 11 G01 to G07, 12 T breadth. This reverses my earlier "before the F-set" placement, because RV-8 is the later review. |
| Other topic rows | Sorting, hash, Dijkstra, A*, Trie statuses changed from "planned" to "file on disk". Intro line for G rows updated. |

Not done: the G files' content was not checked (not mine). The honesty note says the G files cite doocs because they mention it; I did not read their text for the claim.

## Link check

47 distinct links in `00-index.md`. 46 resolve on disk. Missing: `G07-bit-manipulation-classics.md` (AQ-4 is writing it; expected). No em dash.
