# Fix log: SQ-1 (S00, A01, A02, A08, 00-index), round 3

Reviews applied: RV-4a (sections 3, 7, 9), RV-4b (section 7 index rows), and two steering notes: conductor decisions on the add lists, and the RV-3 lock bug class for A02. Python 3.12.9. No git commands, no subagents.

## Findings and what I did

### A08
| # | Finding | Result |
|---|---|---|
| A08-1 high | Lost wake-up with one shared Condition | Fixed. Two Conditions on one lock (`_work` for idle workers, `_idle` for waiters). New test 6 reproduces the bug: I ran the same script with one shared Condition and it failed (`idle worker was not woken`). My first version of test 6 did not fail on the buggy code (wrong sleeper order), so I fixed the test order until it did |
| A08-2 high | `SystemExit` in a task hangs the waiter | Fixed. Worker catches `BaseException`. Errors raised as `BaseExceptionGroup` (it returns `ExceptionGroup` when all are `Exception`; `ExceptionGroup` itself cannot hold `SystemExit`, I hit that `TypeError`). Test 7 |
| A08-3 medium | Timing asserts | Fixed. `submit_time < 0.05`, `total < 0.75` (about 4x margin on 0.2 s tasks vs 0.8 s serial) |
| A08-4 low | Task calling `block_until_complete` hangs | Fixed. `RuntimeError` if the caller is a worker thread. Test 8 |
| A08-5 low | Tier wording differs from index | Fixed. Header says "not tiered" |
| A08-6 low | `ExceptionGroup` "from my memory" | Fixed. I opened the [Python docs](https://docs.python.org/3/library/exceptions.html) and cited them. The spoken answer about `notify` was rewritten |

### A01
| # | Finding | Result |
|---|---|---|
| A01-1 high | Default meaning of `finished_jobs` | Fixed. Reading A (all finished so far, function returns every ready job) is the first default. Brute force is now the stateless function. New 8.1 `SuppliedRunner` with a `started` set. The stateful in-degree class stays, with a new assert that it also works with reading-A input. Spoken script updated. The LeetCode post returned HTTP 403 for me, so the report's wording stays [GUESS] |
| A01-2 medium | "100,000 jobs" guess | Fixed. Reworded: the report gives no number, 100,000 is my own example |
| A01-3 low | Exact peak asserts | Fixed. `peak >= 2` and `2 <= peak <= 4` |
| A01-4 low | Numbering A1 vs A2 | Fixed. Sources say "handoff list item A2, not the pack's A1" |
| A01-5 medium | Dynamic variant | Fixed. New 8.3 `PipelineManager` with code and tests (late submit, done prerequisite, bad input, 6 submit threads x 100 chained jobs, failure, clean close) |

### A02
| # | Finding | Result |
|---|---|---|
| A02-1 high | Retention model | Fixed. Per-backup `end_time` + `retention`, due at `end_time + retention` (`>=`, boundary tested). Global retention is described as the same code with equal retention. Wording from the public snippet stays [GUESS] (post returned 403) |
| A02-2 medium | `expire` O(Y x (V+E)) | Fixed. One DFS from all roots with a shared keep set. The 3,000 chain takes about 0.001 s; asserted under 1 s |
| A02-3 medium | Rules all [GUESS] | Kept the markers. Added the question "deleted or pinned?" and the secondary-source note |
| A02-4 low | Unstable order on ties | Fixed. Sort key `(end_time, id)` |
| A02-5 low | No action | none |
| Conductor: A21 content | Extra sections in A02 | Done (section 11b): backup kinds, `restore_plan`, `orphans`, `cheapest`, expiry in the middle of a chain, tiered retention. Four extras with asserts. [GUESS] marked |
| Steering: RV-3 lock bug | Expiry must respect locks, chains and retention | Done (section 11a). `lock_backup`; a locked backup is a root, so its chain is kept. Repro test; randomized check, 2,000 trials: every survivor restores, only due and unlocked backups removed, survivors equal an independent model. The same check on the wrong version fails in 216 of 2,000 trials. Thread-safe class locks in `lock_backup`, adds a locker thread to the stress test, and `check_invariants` asserts every backup restores. I read only the RV-3 review, I did not open lesson 15 |

### S00
| # | Finding | Result |
|---|---|---|
| S00-1 medium | Clock read before the lock | Fixed (clock read inside the lock). Two ordering tests. The 8-thread test did not catch the old version in 3 runs. The slow-clock test does: on the old version it failed with `[2, 1]` |
| S00-2 medium | Exact variant not coded | Fixed. `ExactRequestCounter` with random compare against brute force on 2,000 queries, window edge test, memory count, thread test |
| S00-3 low | Fairness `[GUESS]` | Fixed. Reworded to "I did not measure fairness, no claim" |
| S00-4 low | No action | none |
| S00-5 low | Reader ran before writers | Fixed. Reader thread runs until the writers finish |
| Style | Header said "treat as Tier 1" | Changed to "not tiered" |

### Index
| Item | Result |
|---|---|
| RV-4a IDX-1 and conductor: D1, D3, D8 note | Added once under the table: D1 = A06, D3 = A16, D8 = A17. Row cells for A06, A16, A17, D02 also say so |
| RV-4a section 9: A01, A02 titles | Done. A08 stays "not tiered" |
| New rows A19, A20, A21 | Added (family, "n/a, added in review", "not tiered", owner "new author"). Files exist on disk already |
| Practice order | A20 after A08, A21 after A03, A19 after S00. The step list is renumbered and "steps 2 to 11" replaces "2 to 8" |
| IDX-4 | Added the Rubrik doc clause "libraries are not allowed" |
| RV-4b item 5 (A14, A15, A18 difficulty cells [CONFIRM]) | Not marked [CONFIRM]. I re-read those rows from the PDF page layout: A14 Medium-hard, A15 Hard, A18 Hard. The index says so in one line |
| RV-4b items 1-4 (A16, A17, A06, D02 notes) | Done in the row cells |
| IDX-2, IDX-3 | no action needed |
| Practice-order "A08 ... not tiered, early because" | Note moved into the practice table row |
| Left out | Index rows from RV-5 (A03, A04, A09, A10, A13, E01, E02, M01): not received |

## Run results (10 runs each, `perl -e 'alarm shift; exec @ARGV' 60 python3 file.py`)

All 15 scripts: 10 of 10 pass.

| Script | Pass |
|---|---|
| s00_brute, s00_buckets, s00_exact, s00_threadsafe | 10/10 each |
| a01_brute, a01_single, a01_supplied, a01_threadsafe, a01_dynamic | 10/10 each |
| a02_brute, a02_single, a02_threadsafe | 10/10 each |
| a08_brute, a08_single, a08_threadsafe | 10/10 each |

The files embed the real output of one run per script (the build step ran each script and pasted its output).

## Link check
Every relative link in the five files resolves to a file on disk now (script checked all `](path)` links, skipping http). No typos found. Rows A19 to A21 point to files that exist. No em dashes, no banned imports in the five files. Code comments are on the line above the code in all scripts (grep for trailing comments: none).

## Skipped or not checked
- The three LeetCode posts (6730864, 6112143, 8026140) returned HTTP 403, so the report-based claims keep [GUESS].
- I did not open lesson 15; I used the RV-3 review's description.
- Timing asserts were checked only by 10 passing runs on this machine, not under load.
- The `cheapest` and `orphans` methods are not in the thread-safe class (the file says how they would be wrapped).
- Mermaid not rendered.
