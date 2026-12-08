# Log: SQ-3 (A05, A06, A07, A14, A15)

## Files written (under /Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2/system-coding/example-questions/)

- A05-bounded-queue-and-thread-pool.md
- A06-parking-lot-car-truck.md (also covers the pack's D1; D1 has no file of its own)
- A07-web-crawler-multithreaded.md
- A14-atomic-stack-cas.md
- A15-ticket-booking.md

Each has the 16 sections in the requested order. Code in each .md is pasted from the script that was run (a build step inlined the script and its real output).

## Sources read

- Pack PDF (SDE2_Interview_Prep_Resources): extracted and read the tier list, bank A5/A6/A7/A14/A15, D1 note, practice spec 1. Fully extracted; I read the relevant sections, not every line.
- Handoff md: read lines about stack/CAS (lesson on stack), parking Q9, crawler Q17, lesson 9-10 follow-ups. Used as topic leads only.
- Rules file 00-ai-rules.md: sections 3, 4, 10, 11 (section 10 Java overridden by Python per the brief).
- OSTEP (https://pages.cs.wisc.edu/~remzi/OSTEP/): listed links with the grep command; downloaded and extracted threads-locks.pdf, threads-cv.pdf, threads-bugs.pdf. Cited in files: threads-cv (A05), threads-locks (A14). threads-bugs was downloaded and only skimmed (deadlock section heading), not cited.
- Not opened: the Rubrik interview PDF, leetcode.com, any other URL.

## Scripts run (python3 3.12.9, perl alarm 60 or 90 s)

| Script | Result |
|---|---|
| a05_single.py | pass |
| a05_pool.py (queue, future, pool, 11 test groups incl. stress) | pass, 0 leaked pool threads |
| a06_parking.py (incl. stress, both strategies) | pass |
| a07_crawler.py (incl. 1600-page stress) | pass |
| a14_atomic_stack.py (stress, ABA demo, stamped fix) | pass |
| a15_ticket_booking.py (fake clock + stress) | pass |

Each script was run once for the doc output after fixing; the stress tests use fixed seeds in A06/A15 per-thread but real thread timing, so reruns may differ in counts.

## Notes and skipped

- Python only. Used only threading.Thread/Lock/Condition, deque, heapq, time.monotonic. No queue, concurrent.futures, Semaphore, Event, Timer. Test helper `FakeWeb` and `FakeClock` are mine.
- A14 CAS is a lock-guarded stand-in and the file says so at the top.
- LC 1236 / 1242 numbers come from the pack; I did not open LeetCode, so exact problem wording is marked [GUESS] in A07.
- A15 hold/expiry rules are my reading of a one-line prompt; marked [GUESS].
- Hazard pointers claim in A14 is from general knowledge, marked as not checked.
- Not run repeatedly for flakiness (one passing run each, plus one earlier run for A14 after a message fix). Timing-based tests (sleep 0.2 s) could flake on a very slow machine.
- Links to other manifest files (e.g. A08, A10, A16, A18, lessons, algorithm lesson 17) were not checked because those files may not exist yet.
- No git commands. No subagents.
