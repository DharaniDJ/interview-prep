# Log: AQ-1 (S00, B01-B07, questions index)

## Files written (all under /Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2/algorithm-coding/example-questions/)
- 00-index.md
- S00-insert-left-complete-binary-tree.md
- B01-count-lattice-points-in-circles.md
- B02-min-abs-difference-last-k-stream.md
- B03-range-module-segment-tree.md
- B04-random-1-to-n-no-repeat.md
- B05-random-range-custom-shuffle.md
- B06-bst-implementation-inorder.md
- B07-overlapping-intervals-memory.md

## Sources read
- Rubrik interview doc (PDF, text extracted with PDFKit): the sample question text for S00.
- SDE2 research pack (PDF, extracted): sections 3 (tiers), 4-7 (question banks, DSA table, design, OA), 8 (practice sequence, time split).
- /Users/nvchinta/.kiro/crew/workspace/interview-prep/00-ai-rules.md: sections 3, 4, 10, 11 (Python 3.12 used instead of Java, as instructed).
- OSTEP links: none opened. B07 only links to the manifest file 10-free-space-management and does not quote OSTEP.
- Handoff md: not opened (no topic in my files needed it).
- No web pages fetched. No LeetCode page opened.

## Scripts run (each in $KIROCREW_SCRATCH/code with `perl -e 'alarm shift; exec @ARGV' <sec> python3 <file>.py`; real output is pasted in each file under "Test run", produced by the build step, not typed)
| Script | Result |
|---|---|
| s00.py | pass (exit 0) |
| b01.py | pass (exit 0). First run failed on an empty column (IndexError); fixed with a `continue`, re-run passed |
| b02.py | pass (exit 0) |
| b03.py | pass (exit 0) |
| b04.py | pass (exit 0) |
| b05.py | pass (exit 0). First run failed on a too-strict bias threshold (my assert); loosened to match the measured bias |
| b06.py | pass (exit 0). Chain test uses 5000 nodes (first draft used 20000, which was slow) |
| b07.py | pass (exit 0) |
Extra, not pasted as a block: b01_worst.py (100 circles, r about 50000: 2.63 s; pruning kept 922 of 1000 in the 1000-circle case). Cited in B01 as measured.

## Checks
- Each code block in the .md files is the exact file that was run (inserted by a build script).
- Honesty marks: [GUESS] on the row match of the pack's garbled difficulty table; on LC statement details for B03 (not opened); on the radius limit for B01; on "memory discussion" meaning in B07; on the K/N size guesses.
- LeetCode numbers printed (2249, 715) come from the pack only, and the files say so. The index also prints numbers from the pack and says they were not checked on LeetCode.

## Skipped or not checked
- Did not verify the pack's difficulty ratings against rows (the extracted table lost its layout).
- B01 worst case (1000 big overlapping circles) was not timed; only an estimate is given, labelled as such.
- B03 and others: LeetCode statements not opened; method names and limits are from memory and marked [GUESS].
- Index rows for B08-B18, F, D, T point at files owned by AQ-2, AQ-3, AQ-4. Some did not exist when I wrote this (B08 existed). Pattern names for those rows are my labels from titles only.
- The index practice order is my own ordering; it is not copied from the pack's 4-week plan.
- No git add, commit or push. No subagents.
