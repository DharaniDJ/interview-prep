# Fix log: AQ-1 (apply review RV-7 to S00, B01-B07 and the index)

Files changed (all in `algorithm-coding/example-questions/`): `00-index.md`, `B01-count-lattice-points-in-circles.md`, `B02-min-abs-difference-last-k-stream.md`, `B03-range-module-segment-tree.md`, and the pack-difficulty line of `B04`, `B05`, `B06`, `B07`. `S00` was rebuilt with no change (no finding).

## Findings

| Finding (RV-7) | Result |
|---|---|
| B01 medium: worst-case "30 s or more, did not time" is wrong | Fixed. Replaced with the review's timing table (marked as RV-7's numbers) and my own run (11.8 s and 13.4 s). Spoken line added: about 12 s in Python, should be under 1 s in C++ or Java [GUESS, not run]. |
| B01 medium: pasted run only had radius up to 300 | Fixed. Script now also runs 1,000 equal circles, radius 20,000, none nested (kept 1000). Printed as "timing only", not an assert. It shows in the Test run. |
| B01 low: keep the [GUESS] on the faster-method answer | Kept as is, as the review says. |
| B03 medium: node growth untested | Fixed. I checked `_update`: it merged states up but never freed children, so ids were never reused. Measured before the fix: 100,000 random add and remove calls made 4,510,115 nodes. Added a free list (`_release`, reuse in `_new`), a `live_nodes()` method and a test. After: the same range repeated gives 1 live node; random ranges give 787 live of 1,397 ids made. Follow-up answer and section 6 text updated. The random test against the point-set model still passes. |
| B03 low: method names and half-open rule [GUESS] | Kept. No source opened. |
| B02 low: missing follow-ups | Fixed. Added duplicates (gap 0), K larger than the stream (with a test), and the `list.insert` O(K) vs ordered tree note. |
| B04, B05, B06, B07, S00 | No finding. Nothing changed besides item below. |
| B07 low: [GUESS] on the memory-discussion meaning | Kept. No source settles it. |
| Index medium: delete the B12 and B14 "not in this file set" note | Fixed. Note deleted. |
| Index: add rows B12 and B14, retitle B11 | Fixed. Both rows point to B11. |
| Index: change "[GUESS on the row match]" to the counting wording | Fixed in the index and in the pack-difficulty line of B01 to B07. I did not re-count the pack myself; I relied on RV-7's count (17 ratings for B2 to B18) and said so in the index. Per-file markers on size guesses stay. |
| Index medium: add the "Rubrik doc Algo topics" section | Fixed. Table of topics, files and status. G files are marked planned. |
| Index: add G01 to G06 rows and the practice-order row | Fixed. Rows added before T01. Practice row "9 | G01 to G04, G05, G06" added; F set is now 10, breadth is 11. |
| Index low: D1, D3, D8 mapping and B11 holds B12 and B14 | Fixed in the one-problem-one-file paragraph. |
| Index: B01 row title gets the 12 s note | Fixed. |
| RV-8 index rows (F, D, T) | Not yet received. Nothing done. |
| Review rows for B08 to B18 (Fenwick, heap, LC 2547 etc.) | Not mine (AQ-2). |

## Run results

Command: `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py` (b01 needs about 13 s, b03 about 6 s).

| Script | Exit |
|---|---|
| s00.py | 0 |
| b01.py | 0 |
| b02.py | 0 |
| b03.py | 0 |
| b04.py | 0 |
| b05.py | 0 |
| b06.py | 0 |
| b07.py | 0 |

Random brute-vs-optimal checks stay in the scripts: B01 (300 cases), B02 (300 plus the new K-large case), B03 (200 runs of 40 ops against a point set, list and tree), B04 and B05 (round and fairness checks), B06 (3,000 ops against a set, both styles), B07 (200 free-list runs against a bitmap), S00 (1..40 against BFS). Real output is pasted in each file under "Test run" (files rebuilt from the scripts after the final run).

## Link and style check

- Every `.md` link in `00-index.md`, S00 and B01 to B07 was checked against disk. All resolve except the six G files (G01 to G06), which the conductor said another author writes.
- No em dash, no buzzword from the rules, no trailing comment in any code block (checked by script).

## Skipped or not checked

- I did not re-count the pack's rating list; I used the review's count.
- C++ and Java timing for B01 is a [GUESS], not run.
- The LeetCode pages were not opened. No LeetCode number was added.
