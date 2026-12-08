# SQ-6 log

## Files written (R = /Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2)

- `R/system-coding/example-questions/A19-rate-limiter.md` (738 lines)
- `R/system-coding/example-questions/A20-delayed-and-periodic-task-scheduler.md` (874 lines)
- `R/system-coding/example-questions/A21-concurrent-sorted-list-hand-over-hand.md` (690 lines)
- This log. `00-index.md` was not touched.

Each file has the 16 sections in the requested order. Each has two code blocks (single-threaded, thread-safe), each a self-contained script with an `if __name__ == "__main__":` asserts block. The code in the files is the exact text of the scripts I ran (inserted by a script, not retyped). The "Test run" blocks are real output of run 1.

## Sources read

- Pack text (extracted with PDFKit): section 6 line "Rate limiter, design and implement. (older senior report)" (C9). No row for A20 or A21.
- `_review/review-rv-4a.md` section 7 (A19, A20 rows) and `_review/review-rv-4b.md` section 6 (concurrent linked list row).
- OSTEP chapter 29 `threads-locks-usage.pdf`, downloaded and extracted: the "Scaling Linked Lists" passage (hand-over-hand is hard to make faster than one lock; hybrid idea) and homework question 4. Cited in A21 section 14 and in the sources line.
- Existing files for format: A03 and S00 (read), lesson 12 and lesson 04 (headers only).
- Not opened: the public reports behind the A20 row (reviewer got HTTP 403 and read snippets only), the Rubrik doc PDF and the handoff file. All prompt wording is marked `[GUESS]`.

## Scripts run (Python 3.12.9, `perl -e 'alarm shift; exec @ARGV' <limit> python3 <file>`, in $KIROCREW_SCRATCH/code)

| Script | Runs | Result |
|---|---|---|
| a19_single.py | 10 | 10 pass (7 print lines, asserts for fixed, log, bucket, burst, key independence) |
| a19_threadsafe.py | 10 | 10 pass. Tests: ordering, edges, 3 one-key stress (exactly 100 of 4000), many-key stress (64 keys x exactly 50), cleanup, janitor, no leaked threads. The unsafe demo is printed, not asserted: it gave 100 to 103 |
| a20_single.py | 10 | 10 pass |
| a20_threadsafe.py | 10 | 10 pass. Tests: order, early task wakes timer (real clock, ran at 0.15 s), cancel, running one-shot cancel, catch up (10 runs) vs skip (2 runs), no overlap (max in flight 1), task uses scheduler, exceptions (4 errors), stress (400 tasks, 264 ran, 136 cancelled), heap compaction (14 items after 1000 cancels), real periodic (7 runs), shutdown, no leaks |
| a21_single.py | 1 | pass (single-threaded, deterministic) |
| a21_threadsafe.py | 10 | 10 pass. Tests: basic, pause ordering (hand-over-hand: front op finished True; coarse False; op behind the paused thread False in both), disjoint-key stress, shared-key stress (100 wins each), exception releases locks, benchmark printed (coarse 0.012-0.013 s, hand-over-hand 0.039-0.057 s), no leaked threads |

No run hit the alarm. The final scripts were not edited after these 10 runs, except a21's benchmark size, which I changed (300 to 500) before the 10 runs that I report.

## Checks

- Fence count is even in all three files. All relative links resolve to existing files. No non-inclusive terms.
- Thread code uses only Thread, Lock, Condition, deque, heapq, time.monotonic, plain containers. No queue, Event, Timer, Semaphore, concurrent.futures. No subagents. No git commands.

## What I skipped or did not check

- I did not open the public reports for A20, so the prompt wording (and the Java "catch up" comparison in A20 section 14) is `[GUESS]`.
- The distributed follow-up in A19 and the optimistic list in A21 are words only, with no code.
- Negative checks ("nothing more runs") in A20 wait 0.1 s, so they can only hide a bug, not invent one. The A20 early-task test and the A21 pause test use real short timeouts (0.3 s) and could flake on a very slow machine. They passed in all runs here.
- The GIL means the A21 benchmark cannot show a real parallel speed-up. I say that in the file. Numbers vary by machine.
- I did not run the scripts under load.
