# fix-sq-2: applying review RV-5 to A03, A04, A09, A10, A13

Date: 2026-12-07. Python 3.12.9. Every run: `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`.
Files changed (only these): the five `A*.md` files in `R/system-coding/example-questions/`. No index file touched. A21 not edited.

## Findings

| File | # | Sev | What I did |
|---|---|---|---|
| A03 | 1 | high | **Fixed.** New `run_ordering_scenario` and `test_rule_matters`: same steps with the rule on and off. Rule on: late search stays out (`False`). Rule off: it enters (`True`). Same in all 10 runs, because the test waits for the real state (delete registered as waiting). Stress tests relabelled "smoke test only" in code and text. |
| A03 | 2 | med | **Fixed.** New section 14A `FairGate` (script `a03_fair.py`): ticket queue, `_Ticket` objects, 4 tests. |
| A03 | 3 | med | **Fixed.** One sentence and a link to A21; no A21 code copied. |
| A03 | 4 | low | **Fixed.** `[GUESS]` removed, replaced by the GIL/one-store fact and "checked by my stress runs, not a source". |
| A03 | 5 | low | **Fixed.** Added to common mistakes (nested search deadlock). |
| A03 | 6 | low | **Fixed.** Return-value assumptions added to section 4. |
| A04 | 1 | low | **Fixed.** Comment above `self._queue.remove(entry)`; common-mistakes row updated. |
| A04 | 2 | low | **Fixed.** Thread-id reuse sentence added. Source opened: the Python `threading` docs say identifiers may be recycled when a thread exits (`get_ident` entry). |
| A04 | 3 | med | **Fixed.** `downgrade()` method, `test_downgrade` for all 3 policies, follow-up question with spoken answer, spec table row. |
| A09 | 1 | none | No change needed. |
| A09 | 2 | med | **Fixed.** `bypass_limit` K added to `Playground` (K = 0 is the old behavior), `test_bypass_limit`, follow-up answer, section 14A. |
| A09 | 3 | low | **Fixed.** Section 11 says the 10-limit is proven by the burst test, not the stress test. |
| A09 | 4 | low | **Fixed.** `[GUESS]` kept only on the "head of the queue only" sentence. |
| A10 | 1 | med | **Fixed.** `release` must match a held `(group, people)` pair; releasing 1 of 2 now raises; test and common-mistakes row added. `[GUESS]` on the reading kept (the pack has one line). |
| A10 | 2 | med | **Fixed.** Simulator now has `shortest` and `priority` (with aging), asserted. Batching and round-robin are stated as explained only. |
| A10 | 3 | low | **Fixed.** Batching bound N added to the follow-up answer (explained, not simulated). |
| A13 | 1 | high | **Fixed.** New section 14A `OrderedSink` (script `a13_ordered.py`): sequence numbers, bounded buffer, abort wakes waiting writers. 4 tests. |
| A13 | 2 | med | **Fixed.** Second reading (shared value, see A04) added to the clarifying questions, marked `[GUESS]`. |
| A13 | 3 | low | **Fixed.** `os.unlink(dst_path)` on error; test asserts the file is gone. |
| A13 | 4 | low | **Partly.** Opened the `threading` docs. They say the GIL lets one thread run Python code at a time and that threads suit I/O-bound work. They do not say "the GIL is released during a file write" in that page. I quoted what they say and kept `[GUESS]` on the overlap claim. |
| Add list | A03 FairGate, A13 OrderedSink, A04 downgrade | | **Fixed** (three sections above). |

Not done: nothing from my files was skipped. Note: the A10 `a10_facility.py` block still carries its own copy of the old two-policy simulator in its test; the new policies are in the single-thread block.

## Break tests (each new block has a test that fails when its rule is broken)

| Block | What I broke | What failed |
|---|---|---|
| A03 delete-first rule | `_search_ok` ignores waiting deletes | `test_ordering_rules`: `assert got == [] and started == []` (also `test_rule_matters` would assert the same) |
| A03 FairGate | removed the "compatible with every earlier waiting ticket" loop | `test_order`: "request never waited: it was let in ahead of the queue" |
| A04 downgrade | release then acquire (two steps) | `test_downgrade`: `([1], [2])`, the other writer ran in the gap |
| A09 bypass limit | removed `_bypassed < _bypass_limit` | `test_bypass_limit` timed out waiting for A4 to queue (A4 got in) |
| A10 aging | simulator ignores aging | assert failed: low started at 16, same as no aging |
| A10 release | release accepts part of an allocation | `test_errors`: "expected RuntimeError" |
| A13 OrderedSink | wait loop replaced by `while False:` | "bytes differ or are out of order" |
| A13 partial file | removed `os.unlink` | "partial destination file was left behind" |

Each mutated copy was a temp file in `/tmp`; the delivered scripts are unchanged by them.

## Runs (10 runs each, pass counts)

| Script | Used in | Passes |
|---|---|---|
| a03_single.py | A03 | unchanged, ran once earlier: pass |
| a03_threadsafe.py | A03 | 10/10 |
| a03_fair.py | A03 | 10/10 |
| a04_rwlock.py | A04 | 10/10 |
| a09_single.py | A09 | unchanged, ran once earlier: pass |
| a09_playground.py | A09 | 10/10 |
| a10_single.py | A10 | 10/10 |
| a10_facility.py | A10 | 10/10 |
| a13_single.py | A13 | unchanged, ran once earlier: pass |
| a13_pipeline.py | A13 | 10/10 |
| a13_ordered.py | A13 | 10/10 |

After writing the `.md` files, I extracted every python block that has a `__main__` section from each delivered file and ran it once: 11 of 11 exit 0.

Banned names check: imports in all blocks are only `threading`, `time`, `os`, `tempfile`, `collections.deque`. No `queue`, `Semaphore`, `Event`, `Barrier`, `Timer`, `RLock`, `concurrent`, `multiprocessing`. Every `Condition.wait` sits in a `while` loop.

## Link check

All relative `.md` links in the five files point to files that exist now (A03 10 links, A04 8, A09 7, A10 7, A13 10; none missing). External link: the Python `threading` docs page in A13 (I opened it).

## Skipped or not checked

- Test output numbers (max parallel searches, final size) change from run to run; asserts do not.
- Prompt readings for A09, A10, A13 are still the authors' readings (`[GUESS]`); I did not find original reports.
- I did not run on Linux.
