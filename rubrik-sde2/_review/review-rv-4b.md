# Review RV-4b: A11, A12, A14, A15, A16, A17, A18, D02

Reviewer: RV-4b. Authors: SQ-3 (A14, A15), SQ-4 (A11, A12, A16, A17, A18, D02).
Root: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2`. Files are under `system-coding/example-questions/` (called E below).
I changed no prep file and no index. My scratch files are in my own `$KIROCREW_SCRATCH/rv4b` (1.3 MB; the 50 MB A11 file was made in a temp dir by the script and the script deleted it; `/tmp` and scratch hold no big file now).

## 1. Verdict

1. All 8 files run clean and pass their asserts 10 of 10 times. My own random model tests (about 300 seeds each) found no wrong answer in A15, A16, A17, A18 or D02. The code is sound.
2. The gaps are in interview depth, not correctness. Main ones: A16 has no plain ring buffer with read/write (D3 is half done), A17 reuses snapshot ids after rollback, D02 has no `rm`/`mv`/`..`/`cd`, A12 never shows the race it claims to fix, A15 has no limit on how many seats one user can hold.
3. Facts are mostly honest. One GUESS can be settled (A16 notify order), LC 1146 is confirmed, and two files still need small wording fixes. No banned library, no missing link, no em-dash chain. Trailing comments in code break the "comment on the line above" rule in all files except A15.

## 2. Run table

Each file has exactly 1 Python block (the whole script). Run: `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`, 10 times each.

| File | Blocks | Runs | Passes |
|---|---|---|---|
| E/A11-parallel-file-copy-pread-pwrite.md | 1 | 10 | 10 |
| E/A12-file-read-write-at-offset.md | 1 | 10 | 10 |
| E/A14-atomic-stack-cas.md | 1 | 10 | 10 |
| E/A15-ticket-booking.md | 1 | 10 | 10 |
| E/A16-two-queues-one-array.md | 1 | 10 | 10 |
| E/A17-snapshot-map.md | 1 | 10 | 10 |
| E/A18-thread-safe-memory-allocator.md | 1 | 10 | 10 |
| E/D02-in-memory-file-system.md | 1 | 10 | 10 |

Extra checks I wrote (all in `$KIROCREW_SCRATCH/rv4b`):

| Tester | What it compared | Result |
|---|---|---|
| `t17.py` | SnapshotMap vs a plain model with put, delete, snapshot, rollback (400 seeds) | pass |
| `t17.py` | single writer does `x=i; y=i`, snapshotter takes 627 snapshots; each must see `x==y` or `x==y+1` | 0 bad |
| `t18.py` | first-fit `Allocator` vs `ScanAllocator` (same ids and starts, free list sorted, no touching blocks, sizes add up to N) (300 seeds) | pass |
| `t18.py` | best fit picks the smallest block that fits (300 seeds) | pass |
| `t16.py` | TwoQueues vs two deques sharing N slots (300 seeds), per-producer FIFO with 3 producers and 1 consumer, close then drain | pass |
| `t15.py` | TicketBooking vs a model with fake clock, holds, expiry, confirm, release (300 seeds) | pass |
| `t02.py` | FS, CoarseFS, FineFS vs a dict model (250 seeds each) | pass, but see D02 finding 4 |
| `t12.py` | unlocked `pread`/`pwrite` on one 64 KiB block, 4 writers and 4 readers, 3 runs | 0 torn reads each run |
| `t12.py` | `SeekFile` (lseek + read), 8 threads on 8 different blocks, 3 runs | 958 to 2616 wrong reads each run |

## 3. Findings per file

Severity: high = wrong or would fail a strict interviewer; medium = missing depth or misleading claim; low = polish.

### E/A11-parallel-file-copy-pread-pwrite.md

1. **medium. No cancel in code.** When one worker fails, the other workers keep copying to the end. Evidence: `A11...md:284` (the follow-up admits "I did not add it to the code"). Fix: add a `stop` list or flag read by `worker` between chunks (guarded by `err_lock`), set it in the `except` branch, and add an assert that a failing worker stops the others early (patch `os.pread` to fail on the first call for range 0 and count the calls of the others).
2. **medium. `dst` is left half written after an error.** `copy_parallel` has no cleanup. Fix: write to `dst + ".tmp"`, `fsync`, then `os.rename`, in the code (the file only talks about it at line 284). Remove the temp file in `finally` when an error happened. This also fixes low finding 3.
3. **low. `src == dst` destroys the source.** `O_TRUNC` on `dst` runs before `fstat` of `src`. Add one line to "Common mistakes" and a `os.path.samefile` check that raises `ValueError`.
4. **low. Missing follow-up.** `os.copy_file_range` / `os.sendfile` (kernel copy, no user buffer) is the answer a strict interviewer may want after "how would the real `cp` do it". Add as a spoken follow-up marked [GUESS] unless checked in the Python `os` docs (`copy_file_range` is Linux only; I did not verify the version it appeared in).
5. **low. `pread_full` short-read loop is never tested.** Add a test that patches `os.pread` to return at most 3 bytes per call and checks the sha. Same for `pwrite_full`.
6. **low. Style.** 4 trailing comments in the code block. Find them with `grep -nE "^[^#]*\S+\s+# " A11_block.py`; move each to the line above.

### E/A12-file-read-write-at-offset.md

1. **high (interview quality). The race the file is built on is never shown.** Line 252: "I did not show a failing run without the lock ... may be flaky". I measured it: `SeekFile` returns wrong bytes 958 to 2616 times in a 8-thread test (3 of 3 runs). Fix: add the `SeekFile` test from `t12.py` (8 threads, each reads its own 4 KiB block 3000 times, count wrong reads) and assert `wrong > 0` only after a retry loop, or print the count and not assert. Replace line 252 with the measured result.
2. **medium. The second claim is not shown either, and my test says the opposite on this Mac.** Lines 47-49 say overlapping `pwrite` and `pread` can mix bytes. In `t12.py` unlocked `pwrite`/`pread` of 64 KiB gave 0 torn reads in 3 runs. So the lock test in the file passes with or without the lock. Fix: say plainly in section 7 and 11: "On macOS APFS I saw no torn read without the lock. POSIX does not promise that for large writes, so the lock is for safety, not proven by my test" and mark the claim [GUESS] already used at line 49. Also add a test that the lock is real: while thread A holds `hold(0, 10)`, thread B `hold(5, 15)` must not enter (use a flag list and a short `cond.wait` handshake, no sleeps beyond 0.05 s).
3. **medium. Readers are exclusive, so many readers on one range serialise.** Fine as a first answer, but a strict interviewer asks for shared readers. Add a small `RangeLocks` mode (readers share, writers exclusive) or point to [A04](../system-coding/example-questions/A04-reader-writer-lock.md) with a one-line code diff. Starvation of big writers (line 143-144) is described but not tested; add a test or say "untested".
4. **low. `read_at` with `n=0` and `write_at(off, b"")`** are not tested. `hold(off, off)` with an empty range never overlaps; assert it returns at once.
5. **low. Style.** 5 trailing comments (lines about holes, EOF, `# 8 threads` style). Move each to the line above.

### E/A14-atomic-stack-cas.md

1. **medium. `stress()` can pass when a thread is stuck.** `t.join(60)` is not followed by an `is_alive()` assert. Fix: after the joins add `assert not any(t.is_alive() for t in ts)`.
2. **medium. Missing follow-up the handoff names.** "Changing agreed API (empty stack returns `None` → raises)" and a blocking `pop` (wait until an item exists) are not covered. Add a `BlockingStack` (one Lock, one Condition, `while head is None: wait`) as a short code block and a spoken answer: "empty pop: return None, raise, or block; I fixed `None` in the first version and I do not change it in the middle of the round".
3. **low. `CasStack.pop` returns `old.value`; a stored value that is `None` looks like empty** (stated in section 3). Add a test that `push(None)` raises `ValueError`, or say in the file that it is not checked.
4. **low. Hazard pointers claim** (line 468) is marked, good. Settle it or keep the marker. No source I opened covers it.
5. **low. Style.** 6 trailing comments (ABA demo lines such as `# thread 2 pops A`). Move each to the line above.
6. No concurrency bug found: only `Lock` is used, no `Condition`, no `RLock`; the CAS stand-in is stated as not lock-free at the top of the file.

### E/A15-ticket-booking.md

1. **medium. The hold rules are the author's own reading (line 5, line 378).** The pack gives only "Ticket-booking system with concurrency constraints" (pack text, bank row A15). The file says so and tags [GUESS]. It misses a second reading: "concurrency constraints" may mean "at most K bookings at a time" or "one seat, many buyers, first wins". Fix: add one line in section 3: "If the interviewer means a plain `book(seat)` race (no hold), the answer is the same lock around `if seat free: mark`. State it first, then add holds." Add a 6-line `book(user, seat)` wrapper test.
2. **medium. One user can hold every seat.** I confirmed: `hold("evil",[1,2])` leaves `available() == []`. Fix: add a follow-up "per-user hold limit and a total-holds limit" with a 5-line code change and a test using the fake clock.
3. **medium. Double confirm and payment retry.** `confirm` twice raises "hold expired or unknown" (I checked). A strict interviewer asks for idempotent confirm (same user, same hold id returns the same seats). Add as follow-up with the one-line change (keep a `confirmed[hold_id]` dict) or say "not built".
4. **low. Stress test proves little about expiry.** Result line says "50 seats sold" (all seats). Add an assert that at least one `confirm` failed or one `hold` failed by expiry (count `BookingError` texts) so the 0.05 s hold path is hit, or lower the hold time.
5. **low. `hold` accepts a non-int seat and fails with `TypeError`** (I saw it). Say "input validation: ints only" in section 3 or wrap in `BookingError`.
6. **low. Section 2 table says "Cleaning expired holds: lazy or a background thread"; the code is lazy only and the file explains why.** Good. No change.
7. Style is clean: no trailing comments in code, no banned word (`Timer` appears only as "no Timer" at line 81).

### E/A16-two-queues-one-array.md

1. **high (coverage). The plain circular buffer (pack D3, handoff Q14, T10) is not coded.** `RingOverwrite` has only `push` and `snapshot`. No `pop`, no `isEmpty`/`isFull`, no explanation of the empty-versus-full trap (head == tail), no blocking version. T10 (`../../algorithm-coding/example-questions/T10-design-circular-queue.md`, line 3) says the pack's system-coding version lives in A16, so A16 must hold the base ring. Fix: add class `RingBuffer(cap)` with `put` (block when full, `Condition`), `get` (block when empty), `try_put`, `try_get`, a `count` field to tell full from empty, `close()`; plus `RingOverwrite.pop_oldest()`; add asserts and a stress with 2 producers and 2 consumers; add a short "empty vs full: count, or one spare slot" paragraph and a dry run with wrap-around. Keep the D3 section header as is.
2. **medium. Per-producer FIFO is not tested in the stress test.** It only compares sorted multisets (lines about `sorted(got[qi])`). I wrote the check in `t16.py` (3 producers, 1 consumer, per-producer order) and it passes. Add it.
3. **medium. Starvation and fairness claims have no test.** Line 295 says wake order is the wait order [GUESS]. This is settled by CPython 3.12 `threading.py`: `Condition._waiters` is a `deque` and `notify` wakes from the front, so wake-up order is FIFO; but after the wake each thread still races for the lock, so a new caller can overtake. Replace the [GUESS] with that fact and the file path of the stdlib (`threading.py`, `Condition.notify`). Add a small test or say "not tested".
4. **low. Invalid queue id** `q=2` raises `IndexError` after taking the lock; `TwoQueues(0)` blocks every enqueue forever when no timeout. Add `ValueError` checks at the top of `enqueue`/`dequeue` and in `__init__`.
5. **low. `counts()` walks the free list; a `free_count` field would be O(1)** and gives the test a cheap invariant check. Optional.
6. **low. Style.** 6 trailing comments (`self.head = 0   # index of oldest`, `# full: 4 used by queue 0`, `# frees 2 slots`, ...). Move each to the line above.

### E/A17-snapshot-map.md

1. **high (D8). Snapshot ids are reused after rollback.** I ran: ids 0 and 1, `rollback(0)`, put, `take_snapshot()` returns 1 again with different data. Anyone holding the old id 1 now reads the new data without an error. The file says "ids continue after the rollback point" (line 24, GUESS) but never says the old id comes back. Fix: either (a) keep a monotonic `next_id` and mark rolled-back ids dead (raise `KeyError`), or (b) say plainly in section 3 and in the follow-ups: "ids are reused after a rollback; a caller must drop old ids". Show it in a test. I recommend (a): it is 3 lines and avoids the surprise.
2. **medium. Rollback semantics need one more spoken answer.** Pack D8 says "snapshot and rollback". Interviewers usually mean `rollback(id)` that keeps later snapshots (branching) or one that restores the last snapshot. Add a short table: drop later snapshots (built), keep them as a branch (not built, needs a tree of versions), rollback to latest only. Mark [GUESS] where it is a product choice (already done for the first row).
3. **medium. The thread test does not prove snapshot atomicity.** Stress 1 only checks values are non-decreasing. I added a stronger test (`t17.py`): one writer does `put x=i` then `put y=i`, a snapshotter takes snapshots; each snapshot must have `x==y` or `x==y+1`. 627 snapshots, 0 bad. Add it to the script.
4. **medium. No model test for rollback.** The file says a rollback bug was found by a test (line 163). Add a random model test like mine (400 seeds, compares to a dict model) so the claim "rollback undoes exactly the writes" is backed.
5. **medium. LC number.** Line 3 says "the pack lists it as LC 1146 Snapshot Array; I did not open LeetCode". It is confirmed by the LeetCode page [Snapshot Array](https://leetcode.com/problems/snapshot-array/) and the title list on [algo.monster](https://algo.monster/liteproblems/1146). Replace with "LeetCode 1146, Snapshot Array (checked on leetcode.com)". Add the difference: LC 1146 is an index array with values 0; A17 is a key map with delete.
6. **low. Memory growth.** `touched` keeps one set per version forever. Say so in the memory follow-up and mention dropping `touched[v]` when no rollback to v is possible.
7. **low. Style.** 9 trailing comments. Move to the line above.

### E/A18-thread-safe-memory-allocator.md

1. **medium. The pack-adjacent public version frees by id differently.** T09 is LeetCode 2502, Design Memory Allocator: leftmost block, and `freeMemory(mID)` frees every block with that id (checked on [leetcode.com](https://leetcode.com/problems/design-memory-allocator)). A18 gives each `allocate` its own id and frees one block. Fix: add one follow-up "same id for many blocks" with a 6-line `dict[id] -> list of blocks` change, and a link to T09 saying which rule each uses.
2. **medium. Starvation is declared real (line 293 area) but not built or tested.** Add a test that shows a large waiter starving (stream of 1-cell allocate/free while a 6-cell waiter has `timeout=0.5`; assert the waiter times out), then say "ticket queue fixes it" with a 12-line code option, or keep "not built" and name it as an untested claim.
3. **medium. `allocate(size, timeout=0)` default fails fast; the pack says "thread-safe memory allocation".** A strict interviewer may want the blocking default and the spoken reason. The file explains both. Add one sentence in "Say it like this": "Fail-fast is the default; with a timeout it waits."
4. **low. Stamp collision.** `aid % 251 + 1` makes ids 1 and 252 look the same, so an overlap between those two would pass. Use a 2-byte stamp or `aid & 0xFF` with a per-thread check of the owner list. Low risk.
5. **low. `notify_all` vs `notify`** reason is given (waiters want different sizes). Good. No change.
6. **low. Style.** 9 trailing comments. Move to the line above.

### E/D02-in-memory-file-system.md

1. **medium. Missing the commands the pack and handoff name.** Pack D2: "Linux-like ... multi-part implementation". Handoff Q12 follow-ups: path validity, duplicate names, atomic file mutations, lock granularity. The file covers `mkdir`, `ls`, `add_content`, `read_content`. Not covered: `rm`, `mv`, `cd`/`pwd`, `..`, `touch`, `find`/size. Fix: add `rm(path)` (parent lock + child lock, remove) and `mv` (two parents in sorted-path order, refuse a move into own subtree) in both `CoarseFS` and `FineFS`, with tests, or say clearly "next part" with the code skeleton. At minimum add `cd`/`pwd` and `..` as a clarifying-question row ("supported by `FS` only, not locked").
2. **medium. The per-node lock does not speed anything up and OSTEP says so.** The file says the stress ran at the same speed [GUESS] (line 55). OSTEP's lock-based data structures chapter (`threads-locks-usage.pdf`, section on concurrent linked lists; text near "hand-over-hand ... hard to make such a structure faster than the simple single lock approach") says exactly that. Replace the [GUESS] with this fact and cite the file name. This also gives the strongest spoken answer to "which would you ship": the big lock.
3. **medium. No test that proves the fine lock is correct under conflicting operations.** The stress mixes appends and mkdir, which touch different parts. Add a `rm`/`mkdir` conflict test (needs rm), or at least an `ls` on a dir while another thread creates entries (already there) plus a check that two threads creating the same file get one node (check `len(fs.ls(...))` and the content length, done for the log; add a direct "same new file, two creators" case).
4. **low. Different errors in the two classes.** `FS.read_content("/a/f/x")` (f is a file) raises `NotADirectoryError`; `FineFS.read_content` raises `FileNotFoundError`. I ran it. Fix `FineFS.read_content` and `add_content` so the error matches (check `d.is_dir` before `d.children.get` and raise `NotADirectoryError`), and add the case to `run_suite`.
5. **low. String `+=` claim.** Line 48 says `+=` on a string is not atomic and the GIL does not help. True for the read-add-write sequence on an attribute. Keep, but add that the author's own stress test (8 threads appending to one file) passes even without a lock under CPython because the switch rarely happens there [GUESS] (I did not test this), so a no-lock demo would be flaky. Optional.
6. **low. Time of stress is 0.01 s** (lines 405-406 area). Too short to be convincing; raise `M` to 2000 so the run takes about 0.1 s.
7. **low. Style.** 12 trailing comments (the biggest count). Move to the line above.

## 4. Coverage matrix

Rows are the pack's rows and Rubrik doc topics that these files should cover. Status: full / merged / missing / partial.

| Source row or topic | File | Status |
|---|---|---|
| Pack A11 parallel file copy pread/pwrite | E/A11 | full (cancel and temp-file rename only in words) |
| Pack A12 file read/write with offset, then threads | E/A12 | full (race not demonstrated) |
| Pack A14 atomic stack, CAS follow-up | E/A14 | full (CAS is a stand-in, stated) |
| Pack A15 ticket booking | E/A15 | full for holds; partial for other readings of "constraints" |
| Pack A16 two queues in one array | E/A16 | full |
| Pack D3 circular buffer, overwrite on full | E/A16 | partial (overwrite push only; no read side, no blocking ring) |
| Pack A17 snapshot map, version list + binary search | E/A17 | full |
| Pack D8 key-value store with snapshot and rollback | E/A17 | partial (rollback built; id reuse and branching not covered) |
| Pack A18 thread-safe memory allocation | E/A18 | full (T09 `mID` rule only as add item) |
| Pack D2 Linux-like in-memory file system, multi-part | E/D02 | partial (mkdir, ls, content; no rm, mv, cd, `..`) |
| Pack B18 / LC 1146 Snapshot Array | link only | merged into E/A17 (B18 links to A17) |
| Pack T09 / T10 | link only | merged into E/A18 and E/A16 (T10 needs the plain ring in A16) |
| Handoff Q1 thread-safe stack follow-ups (head not tail, lock peek/size, two pops, CAS, ABA) | E/A14 | full |
| Handoff Q1 "do not change API in follow-up" | E/A14 | missing (add blocking/raise discussion) |
| Handoff Q12 file system follow-ups | E/D02 | partial |
| Handoff Q14 fixed-size circular buffer | E/A16 | missing as code (see A16 finding 1) |
| Rubrik doc: threads, mutex, condition variables, no libraries | all 8 | full (only Thread, Lock, Condition; no banned name) |
| Rubrik doc: memory management (heap, paging) | E/A18 | partial (heap only; paging is in lessons) |
| Rubrik doc: I/O | E/A11, E/A12 | full |
| Rubrik doc: starvation, deadlock reasoning | all 8 | full in text; tests missing in A12, A16, A18 |

## 5. GUESS / CONFIRM table

No `[CONFIRM]` tags appear in these 8 files. All `[GUESS]` tags and the unmarked claims I found:

| File:line | Claim | Settled by a source? |
|---|---|---|
| A11:284 | directory `fsync` need after `rename` | No. Python `os` / POSIX docs not opened. Keep [GUESS]. |
| A11:302 | short-read handling is standard POSIX behaviour | Partly. OSTEP `file-intro.pdf` covers `read` and offsets but I did not find a short-read sentence. Keep [GUESS]. |
| A12:49 | a large `pwrite` can be split so a reader sees half old, half new | No. My test on macOS saw 0 torn reads in 3 runs. Keep [GUESS] and add the measured result. |
| A12:252 | torn read demo may be flaky | Settled the other way: the `SeekFile` race is easy to show (958 to 2616 wrong reads, `t12.py`). |
| A12:280 | `fcntl` for many processes | No. Not opened. Keep [GUESS]. |
| A14:438 | scale answer "backoff, per-thread stack" | No. Keep [GUESS]. |
| A14:468 | hazard pointers | No source opened. Keep the marker. |
| A15:5, A15:61, A15:378 | hold and expiry rules; interviewer may prefer a reaper thread | No. The pack row has only the title. Keep [GUESS]. |
| A16:295 | `Condition.notify` wakes in wait order | Yes. CPython 3.12 `threading.py`: `_waiters` is a `deque`, `notify` takes from the front. Replace the tag with this fact (lock re-acquire after wake is not FIFO). |
| A16:357 | cap each queue at N-1 | No (product choice). Keep. |
| A17:24 | rollback drops later snapshots, ids continue | No (design choice). Keep and add the id-reuse warning. |
| A17:333 | sharded snapshot design | No. Keep [GUESS]. |
| A17:3 | "LC 1146" (no tag) | Yes, confirmed on [leetcode.com](https://leetcode.com/problems/snapshot-array/). Write "checked". |
| A18:366 | size-class allocators in real allocators | No. Keep [GUESS]. |
| A18:~30 | OSTEP says first fit "pollutes" the front of the list | Yes. `vm-freespace.pdf` has the sentence (I read it). Fine. |
| D02:55 | per-node locks no faster in my stress | Yes. OSTEP `threads-locks-usage.pdf` says hand-over-hand is hard to make faster than one lock. Replace the tag. |
| D02:354 | CPython may append strings in place | No. Keep [GUESS]. |
| A14:6 | OSTEP `threads-locks.pdf` has a "Compare-And-Swap" section | Yes (section 28.9). Fine. |
| A12/A11 | OSTEP `lseek` is not a disk seek | Yes (`file-intro.pdf`). Fine. |
| Handoff candidate-report links (LeetCode discuss 1458035 and 7228330) | prompt wording for the stack and file-system rounds | Not settled: both returned HTTP 403 for me. Do not quote them. |

## 6. Add list

| Proposed file | Scope (one line) | Source row | Owner |
|---|---|---|---|
| `A16-two-queues-one-array.md` (extend, new section `D3 base ring`) | Plain blocking ring buffer with `put/get/try_put/try_get/close`, empty-vs-full rule, wrap-around dry run, 2x2 stress | Pack D3; handoff Q14; T10 link | SQ-4 |
| `A17-snapshot-map.md` (extend) | Monotonic snapshot ids after rollback; branch-versus-drop table; atomic-snapshot test; model test | Pack D8 | SQ-4 |
| `D02-in-memory-file-system.md` (extend) | `rm`, `mv` (two-parent lock order, no move into own subtree), `cd`/`pwd`/`..`, same errors in both classes | Pack D2; handoff Q12 | SQ-4 |
| `A12-file-read-write-at-offset.md` (extend) | `SeekFile` race demo with a count; shared-reader range lock | Pack A12 | SQ-4 |
| `A11-parallel-file-copy-pread-pwrite.md` (extend) | Cancel flag and temp-file rename in code; `copy_file_range` follow-up | Pack A11 | SQ-4 |
| `A15-ticket-booking.md` (extend) | Per-user hold limit; idempotent confirm; plain `book(seat)` reading | Pack A15 | SQ-3 |
| `A14-atomic-stack-cas.md` (extend) | `BlockingStack` and the "do not change the API mid-round" answer | Handoff Q1 | SQ-3 |
| `A18-thread-safe-memory-allocator.md` (extend) | LeetCode 2502 rule (same `mID` for many blocks); starvation test | T09; pack A18 | SQ-4 |
| `A19-concurrent-linked-list-hand-over-hand.md` (new) | Sorted singly linked list with per-node locks, insert/delete/search; links A03 and D02 | Pack note on secondary sources ("concurrent linked lists", handoff line 70) [GUESS: not a pack bank row] | SQ-3 (nearest file A14) |
| `A20-group-access-synchronization.md` (new, optional) | Group-at-a-time access; nearest files A09 and A10 already cover it, so only add if SQ-2 does not | Handoff line 70 ("group-access synchronization") | SQ-2 |

Items 9 and 10 are leads from the handoff's "secondary source" sentence, not pack rows. Add them only if time remains.

## 7. Index rows the index owner (SQ-1) must add or change

File: `system-coding/example-questions/00-index.md`.

1. Row A16 (line 36): change the note "LLD list item D3" to "covers pack D3 (circular buffer); T10 links here". Keep the file name.
2. Row A17 (line 37): add "also pack D8 (rollback)". The index has no D8 mention.
3. Row A06: add "also pack D1" if not already there (pack D1 = A06); I did not review that file.
4. Row D02 (line 39): keep, add "pack D2". The file is named `D02` and the pack ID is D2; say so once.
5. Rows A14, A15, A18 (lines 34, 35, 38): the difficulty column comes from a pack table whose rows are scrambled in the text export (the index says so at line 46). Mark those three cells [CONFIRM] against the PDF page, or write "not confirmed".
6. Row A12 and A16/A17 "Not rated": keep. Row A15 "Hard" may be wrong for the same reason as item 5.
7. Study order row 13 (line 66): A14, A15, A16, A18 are listed as "not tiered". Keep, and add D3 (A16) and D8 (A17) to the pack-ID cross list at the bottom, if the index has one.
8. Add the new rows A19 and A20 only if the authors accept the add list.

## Not checked

- LeetCode discuss posts from the handoff (403 for me), so prompt wording was not compared with candidate reports.
- Time numbers in pasted outputs (judged by asserts only, as asked).
- Links to files other authors own: all links in these 8 files point to files that exist (my link check found none missing).
- A06 and T09/T10 content (not my files); I read only the T10 header.
- Risk: my random testers use fake clocks and single threads for the model part; thread races were covered only by the authors' stress tests and my two extra checks (A17 atomicity, A12 SeekFile).
