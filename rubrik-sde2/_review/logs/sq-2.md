# SQ-2 log: exclusion and reader-writer family

Date: 2026-12-07. Python 3.12.9. All runs used `perl -e 'alarm shift; exec @ARGV' 90 python3 <file>.py`.

## Files written (under `R/system-coding/example-questions/`)

- `A03-search-insert-delete-exclusion.md`
- `A04-reader-writer-lock.md`
- `A09-shared-playground-one-team.md`
- `A10-resource-allocation-facility.md`
- `A13-single-reader-many-writers-pipeline.md`
- this log

Each question file has the 16 sections in the requested order. Code blocks are the exact scripts I ran (pasted by a script from my scratch folder), each ending in an `if __name__ == "__main__":` block of asserts. The "Test run" output is the real captured output.

## Sources read

- Pack (SDE2 Interview Prep Resources PDF, text extracted with PDFKit): section 4 (System Coding bank rows A3, A4, A9, A10, A13), section 11 (practice spec 1 and 2), section 12 (limits, daily bar).
- Rubrik interview doc PDF: extracted; it holds the DSA topic list and has nothing on these questions.
- Python handoff (grep only, used as leads): Lesson 5 reader-writer, Q5, drill D6, the line on search/insert/delete, complexity examples. Its claims were checked by running code.
- Rules file `00-ai-rules.md`: read fully (sections 3, 4, 10, 11 applied; Java line overridden by Python as instructed).
- OSTEP links opened (listing with `curl | grep -oE 'href=[^ >]+'`): `threads-sema.pdf` (section 31.5 reader-writer locks, Figure 31.13, starvation note, read in text), `threads-cv.pdf` (Mesa semantics, `while` loop, read by grep of the text). The listing also showed these links, which I did not open: threads-intro.pdf, threads-api.pdf, threads-locks.pdf, threads-locks-usage.pdf, threads-bugs.pdf, threads-events.pdf, threads-dialogue.pdf, threads-monitors.pdf.
- Not opened: ostep-code and ostep-homework on GitHub; LeetCode posts; Python docs.

## Scripts run

| Script | Used in | Result |
|---|---|---|
| a03_single.py | A03 | pass |
| a03_threadsafe.py | A03 | pass (4 runs after fixing a flaky test; stress asserts parallel searches > 1) |
| a04_rwlock.py | A04 | pass (3 runs) after fixing 2 test bugs of mine (same thread acquiring read then write) |
| a09_single.py | A09 | pass |
| a09_playground.py | A09 | pass (8 runs, all exit 0) |
| a10_single.py | A10 | pass |
| a10_facility.py | A10 | pass (4 runs) |
| a13_single.py | A13 | pass |
| a13_pipeline.py | A13 | pass (3 runs) |

## Bugs found and fixed while testing

- A09 first draft: waiting tickets were lists like `[team]`. `deque.remove` compares with `==`, so it removed another waiter's ticket, and that waiter slept forever. The stress test hung until the 90 s limit. Fixed with a `_Ticket` object. The same warning is in A09 section 15, A10 and A04.
- A03: stress test sometimes saw no overlapping searches. Fixed by holding each critical section 2 ms and adding 3 searches per round.
- A04: two tests had a thread take a read lock and then ask for a write lock (my code correctly raised). Rewrote them to use helper threads.
- A09: the stress assert `max inside > 1` was flaky under strict FIFO with five teams. Changed to `1 <= max <= 10` and added a one-team burst test that must reach 10.

## What I skipped or did not check

- No LeetCode numbers printed (none needed).
- Prompt wording for A03, A04, A09, A10, A13 comes only from the one-line pack entries. The readings (request = group + people in A10; file to file with offsets in A13; delete-starvation fix in A03) are my interpretations and are marked [GUESS] in the files. I did not find the original candidate posts.
- No performance measurements. The GIL and I/O overlap statement in A13 is marked [GUESS].
- The A03 starvation test can pass by luck even without the fix; the file says so. The ordering test is the deterministic proof.
- Output numbers (max parallel readers, final list size, max inside) vary from run to run; the asserts do not.
- Links to other authors' files use manifest names; I did not check that they exist or that their anchors match.
- No git add, commit or push. No subagents. No files outside my list were written (scratch files are in `$KIROCREW_SCRATCH`).
