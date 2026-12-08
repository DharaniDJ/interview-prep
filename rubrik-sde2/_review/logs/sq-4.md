# SQ-4 log: files, arrays and memory

## Files written (under `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2/system-coding/example-questions/`)

- `A11-parallel-file-copy-pread-pwrite.md`
- `A12-file-read-write-at-offset.md`
- `A16-two-queues-one-array.md` (includes the D3 ring-buffer follow-up)
- `A17-snapshot-map.md` (includes the D8 rollback follow-up)
- `A18-thread-safe-memory-allocator.md`
- `D02-in-memory-file-system.md`

Each has the 16 sections in the requested order. Each code block is the full script, pasted from the file that was run. The "Test run" blocks hold the real output from the final run.

## Sources read

- SDE2 research pack (PDF text extracted): System Coding bank (A11-A18), LLD bank (D2, D3, D8).
- Prep rules: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/00-ai-rules.md` (sections 3, 4, 10, 11 applied).
- Handoff md: grepped for topics only (allocator, circular buffer); not used as fact.
- OSTEP PDFs downloaded and text-extracted (links from the OSTEP index, listed with grep):
  - https://pages.cs.wisc.edu/~remzi/OSTEP/vm-freespace.pdf (split, coalesce, best/worst/first fit; checked)
  - https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf (lseek is not a disk seek; open file table with a current offset; checked)
  - https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks-usage.pdf (hand-over-hand locking named; checked)
- Listed but not opened: `file-implementation.pdf`, `threads-locks.pdf`, others in the index.
- Not opened: the Rubrik interview doc PDF, ostep-code, ostep-homework, any web page.

## Scripts run (python3.12, `perl -e 'alarm shift; exec @ARGV' <secs>`)

| Script | Result | Notes |
|---|---|---|
| A11 `a11.py` | PASS | 50 MB checksum match, edge sizes, error cases; test files deleted. 4 threads were not faster (page cache). |
| A12 `a12.py` | PASS | 0 torn reads with range lock. |
| A16 `a16.py` | PASS | 12-thread stress on 5 slots; shutdown; ring overwrite. |
| A17 `a17.py` | PASS | A rollback bug (pop order) was found by the test and fixed (newest version first). |
| A18 `a18.py` | PASS | Stress with stamps, first and best fit. |
| D02 `d02.py` | PASS | Suite on 3 classes; stress on Coarse and Fine. |

One earlier shell call (a12 heredoc) was blocked by a host safety rule; I wrote the files with the file tool instead. No effect on results.

## Marked [GUESS] in the docs

Directory fsync need, fair wake order of `Condition.notify`, torn-read behaviour of plain writes, fcntl for many processes, per-node lock speed-up in CPython, rollback semantics for later snapshots, size-class allocators.

## Skipped / not done

- No failing demo without locks (could be flaky).
- No fair (ticket) lock, no reader-writer mode in code: described in follow-ups only.
- A11 has no cancel flag in code (described).
- No LeetCode numbers checked; A17 only repeats the pack's "LC 1146".
- Links point to manifest files owned by others (B18, T09, T10, D05, lessons, A04, A05, A06); they may not exist yet.
- Review rounds with critics were not run (no subagents allowed).
- No git actions.
