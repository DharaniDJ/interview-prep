# fix-sq-4: apply review RV-4b to A11, A12, A16, A17, A18, D02

Files changed (only these, in `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2/system-coding/example-questions/`): `A11-parallel-file-copy-pread-pwrite.md`, `A12-file-read-write-at-offset.md`, `A16-two-queues-one-array.md`, `A17-snapshot-map.md`, `A18-thread-safe-memory-allocator.md`, `D02-in-memory-file-system.md`. No index edited. No git. No subagents.

## Runs (10 each, `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`, script = the one code block in the md)

| File | Passes |
|---|---|
| A11 | 10/10 |
| A12 | 10/10 |
| A16 | 10/10 |
| A17 | 10/10 |
| A18 | 10/10 |
| D02 | 10/10 |

The "Test run" blocks in the docs are the output of run 10. Numbers that change per run (A11 timings and cancel count, A12 wrong-read count, D02 timings) are described as "changes every run" in the text.

## Link check

24 relative links in the six files, all resolve to a file on disk (includes B18, T09, T10, A04, A05, A06, lessons 03/04/06/09/10, AL lesson 23, index). 0 missing. No em-dash in any file. Each file has exactly 1 python block.

## Findings

### A11
| # | Finding | Result |
|---|---|---|
| 1 medium | No cancel | Fixed. `stop` list guarded by `err_lock`, checked between chunks. Test: range 0 fails after 20 ms, healthy workers did 27 of 300 chunks (assert < 150). |
| 2 medium | Half-written dst | Fixed. Write `dst.tmp`, fsync, `os.rename`; remove tmp on error. Tests: no tmp left, old dst untouched. |
| 3 low | src == dst | Fixed. `os.path.samefile` check raises `ValueError`; test; added to common mistakes. |
| 4 low | copy_file_range follow-up | Done, kept [GUESS] for Linux-only claim and version. I checked locally: `os.sendfile` exists on this Mac, `os.copy_file_range` does not. Did not open the Python docs. |
| 5 low | short-read loops untested | Fixed. `os.pread`/`os.pwrite` patched to 3 bytes per call; checksum matches. |
| 6 low | trailing comments | Fixed (0 left). |

### A12
| # | Finding | Result |
|---|---|---|
| 1 high | Seek race never shown | Fixed. `SeekFile` test, 8 threads on own blocks: 3,721 of 16,000 wrong in the pasted run (1,485 in an earlier run). Printed, not asserted. `OffsetFile` gives 0, asserted. Old "may be flaky" line replaced. |
| 2 medium | Torn-read claim not shown; lock test passes without lock | Fixed in text: says plainly I saw no torn read on this Mac (the review's 3 runs), claim stays [GUESS]. Added lock check 1 (overlapping writer must wait, 0.05 s handshake) and check 2 (readers share, writer waits). |
| 3 medium | Exclusive readers | Fixed. `shared` flag on ranges; readers share, writers exclusive; link to A04 kept. Starvation named as untested. |
| 4 low | n=0 / empty range | Fixed and tested (`hold(7, 7)` returns at once). |
| 5 low | trailing comments | Fixed. |

### A16
| # | Finding | Result |
|---|---|---|
| 1 high | No plain ring (D3) | Fixed. Added `RingBuffer` (put, get, try_put, try_get, close, `count` for full vs empty), `RingOverwrite.pop_oldest`, a section "D3 base ring" with the empty-versus-full paragraph and a wrap-around dry run, a 2x2 stress, wrap-around asserts. |
| 2 medium | Per-producer FIFO untested | Fixed (3 producers, 1 consumer per queue; also checked in the ring stress). |
| 3 medium | notify order [GUESS] | Settled. Opened CPython 3.12.9 `threading.py` on this Mac: `Condition.notify` wakes `_waiters[0]`, `_waiters` is a deque. Text says lock re-acquire is not FIFO; wake order itself marked untested. |
| 4 low | invalid queue id, capacity 0 | Fixed (`ValueError`), tested. |
| 5 low | `free_count` | Done, `counts()` is O(1). |
| 6 low | trailing comments | Fixed. |

### A17
| # | Finding | Result |
|---|---|---|
| 1 high | Snapshot ids reused after rollback | Fixed, option (a): `cur` never moves back, rolled-back ids go in a `dead` set and raise `KeyError`; tests; new "Common mistakes" line. |
| 2 medium | Rollback semantics | Added a table: drop (built), branch (not built), latest-only (not built). [GUESS] kept for what the interviewer means. |
| 3 medium | Atomicity not proven | Added the x/y test: 300 snapshots, 0 torn. |
| 4 medium | No model test for rollback | Added 400 seeded runs against a plain model; all match. |
| 5 medium | LC number | Settled with a source I opened: algo.monster 1146 (leetcode.com gave HTTP 403 to me). Added the difference from LC 1146. |
| 6 low | `touched` growth | Added to memory follow-up. |
| 7 low | trailing comments | Fixed. |

### A18
| # | Finding | Result |
|---|---|---|
| 1 medium | LC 2502 `mID` rule | Added `MultiIdAllocator` (allocate_mid leftmost, free_mid frees all), test, spoken follow-up, link to T09. Opened algo.monster 2502 to confirm the API (leetcode.com gave 403). |
| 2 medium | Starvation not tested | Added a test: 200 small cycles succeed while a 6-cell waiter times out. Fix (ticket queue) described, not built; said so. |
| 3 medium | Fail-fast default | Added a sentence to "Say it like this". |
| 4 low | Stamp collision | Fixed: cells hold the full id. |
| 5 low | notify_all | No change (review said good). |
| 6 low | trailing comments | Fixed. |

### D02
| # | Finding | Result |
|---|---|---|
| 1 medium | Missing rm, mv, cd, `..` | Added `rm`, `mv` (sorted-path lock order, no move into itself), `isdir`, pure `resolve`, `Session` with `cd`/`pwd`; in all of FS, CoarseFS, FineFS (Session over any). `touch`, `find`, copy not built. |
| 2 medium | OSTEP fact | Settled. Opened `threads-locks-usage.pdf`: "hard to make such a structure faster than the simple single lock approach". Replaced the [GUESS], and added "ship the big lock" answer. |
| 3 medium | No conflict test | Added: same-file creators, mkdir vs rm, six threads of opposite and cross-directory mv. All joins checked with `is_alive()`. |
| 4 low | Different errors | Fixed in `FineFS.read_content`; added to the suite for all three classes. |
| 5 low | `+=` GUESS | Kept as is (optional, not tested). |
| 6 low | Stress too short | `M` raised to 2000 (about 0.06 s; the review asked for about 0.1 s, the machine is fast). |
| 7 low | trailing comments | Fixed. |

## Add-list rows owned by SQ-4 (section 6 of the review)
A16 base ring, A17 monotonic ids and tests, D02 rm/mv/cd, A12 SeekFile demo and shared readers, A11 cancel and temp-file rename and copy_file_range, A18 LC 2502 rule and starvation test: all built.

## Not done / still marked
- Ticket-queue fair lock: described only (A12, A16, A18, D02).
- A16 wake order: read in the source, not tested.
- D02 `touch`, `find`, copy; "branch" rollback: not built.
- [GUESS] kept: directory fsync, short-read as POSIX, torn-read on big writes, `fcntl`, `copy_file_range` details, size classes, string `+=` in place, sharded snapshot design, rollback meaning.
- LeetCode pages returned HTTP 403; the problem numbers rest on algo.monster pages.
- The A11 "4 threads not faster" result stays (page cache).
- An earlier shell call was refused twice by a host rule (long heredoc); I used the file-write tool instead. No effect on results.
