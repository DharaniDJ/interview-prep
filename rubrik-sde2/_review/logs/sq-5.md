# SQ-5 log

## Files written
- system-coding/example-questions/E01-debug-barber-shop.md (buggy 161 lines with 7 planted bugs; fixed 168 lines)
- system-coding/example-questions/E02-debug-buggy-concurrent-code.md (buggy 172 lines with 6 planted bugs; fixed 180 lines)
- system-coding/example-questions/M01-os-and-threading-mcqs.md (40 MCQs, 9 topics, answer key, check script)
- this log

## Sources read
- SDE2 research pack PDF (text extracted): sections 7 (E1, E2, F4), 8, 9. Facts used: E1 is 170-180 lines, 3 of 21 customers stuck; E2 is 50 min, compile failure after a deadlock fix; F4 is ten MCQs.
- Rubrik interview doc PDF (extracted and searched for debugging/MCQ): nothing relevant.
- Handoff markdown, section 7 (drills D1-D8) and the debugging workflow: used as leads for bug types, not stated as fact.
- 00-ai-rules.md sections 3, 4, 10, 11.
- OSTEP index page https://pages.cs.wisc.edu/~remzi/OSTEP/ (link list via grep). PDFs downloaded and extracted, read in parts:
  - https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf (97% atomicity/order bugs, four deadlock conditions)
  - https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf (Mesa semantics, spurious wakeups)
  - https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf (negative value = number of waiters)
  - https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf (priority inversion aside)
  - https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched.pdf (turnaround, convoy effect, SJF)
- Not opened: other OSTEP PDFs (vm-*, file-*, cpu-intro, mlfq), ostep-code and ostep-homework repos.

## Scripts run (python3 3.12.9, perl alarm limit)
| Script | Result |
|---|---|
| E01 buggy | fails as documented (stuck customers, then alarm kill, exit 142) |
| E01 staged fixes 1..7 (20 s each) | stages 1-6 fail or hang as in the doc table; stage 7 (the fixed file) prints OK |
| E01 fixed, 10 repeat runs | 10/10 OK |
| E01 repeat runs of two variants (12 each) | bug 2 (if vs while) fired 0/12; bug 4 (counter race) fired 1/12 |
| E01 faulthandler run on stage 3 | thread dump shown in doc |
| E02 buggy and 6 staged fixes (6 runs each, 30 s) | counts in the doc table; stages 5 and 6 are 6/6 OK |
| E02 fixed, 10 repeat runs | 10/10 OK |
| E02 py_compile demo (SyntaxError; NameError that py_compile misses) | outputs shown in doc |
| M01 check.py | all checks passed |

## Notes and skipped
- The timing bugs in the buggy code use added `time.sleep(0)` or short sleeps to widen the window; the docs say so. E01 bug 2 and E02 bugs 4 and 6 never failed in my runs; the docs say they are found by reading.
- The buggy programs are my invented drills, not the interviewer's code. E01 buggy is 161 lines; the pack's real round is 170-180.
- Run on macOS Python 3.12.9 only, not Linux.
- MCQ facts on fork/exec/copy-on-write/TLB/O_APPEND/fsync/rename are standard OS knowledge not re-checked in the OSTEP vm and file chapters (stated in M01).
- No LeetCode numbers printed. No git add, commit or push. No subagents.
- Links to other manifest files (lessons, A05, A08, A11, 00-index) use manifest names; they may not exist yet.
