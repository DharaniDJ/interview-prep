# Plan review: rounds 2 and 3

Reviewer only. Nothing changed. R = `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2`.
Link scan of the files now on disk: 62 distinct link targets do not exist yet (20 in `algorithm-coding/example-questions`, 10 in `system-coding/lessons/2-concurrency`, 8 in `1-virtualization`, 8 in `algorithm-coding/lessons`, 7 in `behavioral`). Several are `behavioral/19..27` and `00-start-here.md`.

1. **High. A reviewer can start before its links can resolve.**
   Evidence: `_review/logs/sq-1.md:52`, `sq-3.md:42`, `sq-4.md:49`, `al-1.md:46` all say links use manifest names and were not checked. `2-concurrency/` does not exist yet. RV-4 reviews S00, A01, A02, A08 and others that link to it. RV-9 links to `00-start-here.md`, which BEH owns.
   Change: add a "link pass" after all round 1 logs exist. One script lists dead links per file. Reviewers only judge a dead link if the target exists or the manifest has no such name.

2. **High. Round 3 can have two writers per file and orphan files.**
   Evidence: RV-4 and RV-5 both review one `00-index.md` (`system-coding/example-questions/00-index.md`, owned by SQ-1). SQ-2 and SQ-5 will get findings on A-rows that SQ-1 indexes. B11 covers B11, B12 and B14 in one file (`aq-2.md:4`), and A06 covers D1, A16 covers D3, A17 covers D8 (`sq-3.md:7`, `sq-4.md:13`). A finding about "D3" has no file name.
   Change: reviewers must name the exact existing file for each finding. New files get a manifest name and a column "proposed owner = author of the nearest file". Index changes go to a separate `R/_review/index-rows-rv-<n>.md`, never as edits. The conductor merges them per index owner.

3. **High. The plan skips the person's "update or add questions" ask beyond a list.**
   Evidence: reviewers only "list questions or topics to add". The logs show real gaps: Rubrik topics in `al-3.md:28` (no Dijkstra or A* question in the bank), `aq-1.md:44` (F, D, T rows are labels from titles only), `al-1.md:40` (T01 to T05, D05, D06 guessed).
   Change: give each reviewer a coverage matrix to fill. Rows are the Rubrik PDF topics and every pack bank row (A1-A18, B1-B18, D, E, F, M, T). Columns are file, status (full, merged, missing). Missing rows become the add list. RV-6 and RV-7 should also check the Trie and DP topics against the Rubrik PDF topic list.

4. **High. Thread-code check needs a concrete method.**
   Evidence: tests passed from one to eight runs (`sq-2.md:28-36`, `sq-3.md:41`: "not run repeatedly for flakiness"). `sq-2.md:51` says the A03 starvation stress "can pass by luck". The thread count asserts rest on real timing.
   Change: each thread-code reviewer runs each script 10 times (limit 60 s each, so 600 s per file) and reports pass count. Also grep the code for banned names: `queue`, `concurrent`, `Semaphore`, `Event`, `Barrier`, `Timer`, `multiprocessing`. My grep of the current files found none, but the check must be repeated after round 3. Check every `Condition.wait` is in a `while`, and every `notify` has a matching state change.

5. **Medium. RV-4 is too big.**
   Evidence: 15 files plus an index, almost all with thread code, 3 authors, about 600 lines each (`A05` is 604 lines). The 15 files at 10 runs each is the heaviest job in the plan.
   Change: split into RV-4a (S00, A01, A02, A05-A08) and RV-4b (A11, A12, A14-A18, D02), index to RV-4a. That makes 10 reviewers. RV-6 (23 lessons, 3 authors) is also large but has fewer threads; keep it, and put B10/B18-related lesson 23 with RV-8 only if time is short.

6. **Medium. RV-2 starts late and may block round 3.**
   Evidence: `2-concurrency/` has no files and SC-L2 also owns `system-coding/lessons/00-index`, which lists 1 and 3. The index needs RV-1 and RV-3 results too.
   Change: RV-2 reviews `system-coding/lessons/00-index.md` last, after RV-1 and RV-3 finish. Or give the index to the conductor as a final merge step.

7. **Medium. Source checks differ by author, so facts are uneven.**
   Evidence: `al-3.md:9` and `al-3.md:31` did not read the rules file. `aq-1.md:44` did not check the pack's difficulty rows. `sq-4.md:24` did not open the Rubrik PDF. LeetCode numbers came only from the pack (`aq-2.md:7`, `sq-3.md:38`).
   Change: add a rule check list to every reviewer: rules sections 3, 4, 10 and 11, the Python override, no em-dash chains, no teammate names, simple English. Tell reviewers to print only LeetCode numbers they can confirm, and mark the rest `[GUESS]`. Do not require every number to be verified online, because leetcode.com was blocked (`al-1.md:31`).

8. **Medium. Unverified [GUESS] text is not tracked.**
   Evidence: guesses in every log (`sq-1.md:41-43`, `sq-2.md:49`, `aq-2.md:28-32`). They guide the interview answers.
   Change: each reviewer lists every `[GUESS]` and `[CONFIRM]` in its files in one table: file, line, claim, can it be checked in a source (yes or no). Round 3 then removes the ones a source settles.

9. **Medium. Wrong premise: "re-run every code block in its own scratch" is safe, with exceptions.**
   Evidence: `sq-4.md:30` A11 makes a 50 MB file, and `aq-1.md:33` B01 worst case takes 2.6 s. Output is "pasted by a build step", so the md block equals the script (`sq-3.md:11`).
   Change: tell reviewers to check that the md code equals the output run by diffing, to use their own scratch dir, and to delete test files. Also tell them the pasted output can differ by run, so compare asserts, not numbers.

10. **Medium. Round 3 reviving closed chats is unproven.**
   Evidence: plan says "revived if closed". Author memory of its rules and scratch scripts lives in `$KIROCREW_SCRATCH` (`al-3.md:23`).
   Change: the fix item message must carry the file list, the review path, the rules, and the scratch path from the author's log. If a chat cannot be revived, a new author gets the log plus the files. Test one revive before round 2 ends.

11. **Low. Behavioral facts cannot be checked by the reviewer alone.**
   Evidence: RV-9 checks against "the person's prep files". The plan review (`_review/00-plan-review.md`) already warned about modelled numbers.
   Change: RV-9 reads each project's SAFE MODE layer and reports every number that is not in it. `[CONFIRM]` marks go to one table.

12. **Low. The scan for style is by eye only.**
   Evidence: `al-1.md:50` ("by eye only").
   Change: one grep script run by the conductor before round 2 for em-dashes, banned words, teammate names, "Java" and `leverage|robust|delve`.

Verdict: sound shape, but add a link pass, a coverage matrix, a 10-run flake check, split RV-4, and rule that reviewers never touch index files.
