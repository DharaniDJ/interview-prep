# fix-aq-3: apply review RV-8 to F01-F06 and D04-D07

Files in `R/algorithm-coding/example-questions/` were regenerated from my scratch build (`$KIROCREW_SCRATCH/aq3`). No index edited. No git. No subagents.

## Findings

| Finding | Result | What I did |
|---|---|---|
| F01-1 wrong mistake bullet | fixed | Bullet now says returning `bad` is wrong because two bad pairs share one swap |
| F01-2 neighbours-only claim unchecked | fixed (marked) | Follow-up now says the formula does not apply, points to B08 method, and marks O(n^2) as [GUESS] (no check run) |
| F01-3 "no case" noise | fixed | Deleted |
| F01-4 adjacent-swap warning | fixed | Added to section 1 |
| F02-1 124 and 132 not coded | fixed | `max_path_sum` and `min_cut` added with brute forces (`F02_brute.py` and `_slow_*`) and 300 random checks each; dry runs added |
| F02-2 binary search for 410 | fixed | `split_binary_search`, checked against DP and brute on 200 random cases |
| F02-3 10 vs 20 minutes | fixed | One number (20 min, from pack item F3), says F2 gives no time [GUESS] |
| F02-4 iterative diameter | fixed | `diameter_iter`, tested on a 100000-node chain and 300 random trees |
| F03-1 pasted time differs | fixed | Text says "fraction of a second, trust the asserts" |
| F03-2 missing follow-ups | fixed | Added negatives/floats and no-Fenwick (bisect.insort) follow-ups |
| F04-1 brute exponential in values | fixed | Section 5 says it works only for small value sums (about 20, my estimate) |
| F04-2 empty/one-item follow-up | fixed | Added |
| F05-1 KeyError | fixed | `best.get(full)` returns None; skills not required are ignored; 3 new edge asserts |
| F05-2 missing follow-ups | fixed | Added "why no person twice" and "array instead of dict" |
| F05-3 settle GUESS | fixed | I opened the doocs README_EN for 1125: skills <= 16, people <= 60, "guaranteed a sufficient team exists". Markers removed; NP-hard note kept as a plain fact (Karp 1972) |
| F06-1 other game shapes | fixed | Section 15: Nim with XOR, subtraction game, memoised win/lose DP. Code `nim_first_wins`, `subtraction_game_wins`, `subtraction_game_memo`, each checked against a full search. LC numbers 292, 877, 1510 (also 486) opened and matched in doocs README_EN. Nim has no LC number |
| F06-2 even-length proof | fixed | Parity proof written in follow-ups; [GUESS] removed |
| F06-3 486 limit | fixed | Opened README_EN: 1 <= nums.length <= 20; marker removed. The OA size stays [GUESS] |
| D04-1 thread test passes without lock | fixed | Test now: 6 threads, 8 players, `sys.setswitchinterval(1e-6)`, checks total points and tree count. Locked: 5/5 pass. With `contextlib.nullcontext()` as lock: fails 20/20 in my runs, and the test asserts at least 1 failure. Failing run pasted once (section 15 of the file: 11808 of 18000 points stored). Locked version kept |
| D04-2 hidden range | fixed | Range question is first in clarifying questions and the 0-5 minute row; `SortedLeaderboard` (bisect, no range) added with 2000-step random check |
| D04-3 unknown player | fixed | Edge bullet and spoken follow-up |
| D04-4 section order | no change | Checked: section 6 = thought process, 13 = mistakes, as intended |
| D05-1 size type | fixed | Clarifying row |
| D05-2 file path follow-up | fixed | Added |
| D06-1 error order | fixed | Edge bullet and two new asserts (left-to-right order) |
| D06-2 blow-up number | fixed | New assert: 26 variables give 33,554,432 characters; number printed in output |
| D07-1 self-dependency assert | already done | `{"a": ["a"]}` was already asserted in the original file |
| D07-2 unit time | fixed | Text says "if each install takes one unit" |
| Conductor: N01-N06 | not written | Linked G01 (D07, weighted edges) and G04 (D05, D06, D07) |
| Conductor: N07 | done | Added into F06 as section 15 (above) |

Skipped: nothing from the high/medium list. The timing figure in F03 and D04 is not asserted.

## Runs (`perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`)
- All 20 scripts (brute and opt for F01-F06, D04-D07): exit 0.
- D04_opt (thread script) run 10 times: 10 of 10 exit 0.
- `race_demo.py` (no lock): AssertionError, as intended.
- Random brute vs optimal, `xcheck.py`: D05 300, D06 500 (success cases must match; error type may differ when both problems exist), D07 300 (order equal to brute), F03 300, F04 100, F01 300, F06 300, F05 200. All pass. Changed files also carry their own random checks inside the opt script (F02 300+300+200+300, F05 300, F06 300+200+200, D04 2000+2000).

## Link check
49 links in the 10 files, 0 missing on disk (anchors not checked). Banned-name grep: "queue" only in prose and file names; no thread classes other than `threading.Thread` and `threading.Lock`. No em-dash. Typo check was a read of the changed text and the grep above, not a spell checker.

## Not checked
- Behaviour of the D04 race with the default switch interval (not tested).
- F01 neighbours-only O(n^2) claim (marked [GUESS]).
- Other authors' files and the index.
