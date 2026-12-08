# RV-5 review: A03, A04, A09, A10, A13, E01, E02, M01

Reviewer: RV-5. Date: 2026-12-07. Python 3.12 on macOS. I edited no prep file. All paths below are under `R/system-coding/example-questions/` unless stated. Line numbers are line numbers of the `.md` file.

## 1. Verdict

1. All 8 files run clean: every correct program passed 10 of 10, and the buggy programs fail as the files say. No code bug found in A04, A09, A10, A13, and A04 meets every item of practice spec 2.
2. Three real gaps: A03's starvation test passes without the fix (checked: 5 of 6 runs), E02 bug 4 is not a bug in that code, and M01 Q19 shows 2000 every time in CPython 3.12 (checked: 200 of 200).
3. The authors should apply the exact fixes in section 3. They need no rewrites. The other findings are about missing code (ordered sink in A13, fair-gate in A03) and wording.

## 2. Run table

Blocks are the python fences in the file. Each file ran from my own scratch with `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`. "Buggy" programs are meant to fail.

| File | Blocks | Runs | Passes | Note |
|---|---|---|---|---|
| A03 | 3 (two are 4-line and 70-line single-thread code, one 326-line main) | block 2: 10, block 3: 10 | 10/10, 10/10 | blocks 1 has no asserts (4-line API stub) |
| A04 | 2 | block 2: 10 | 10/10 | block 1 is a 6-line API stub |
| A09 | 3 | block 2: 10, block 3: 10 | 10/10, 10/10 | block 1 is a 5-line stub |
| A10 | 3 | block 2: 10, block 3: 10 | 10/10, 10/10 | block 1 is a 4-line stub |
| A13 | 3 | block 2: 10, block 3: 10 | 10/10, 10/10 | block 1 is an 8-line stub |
| E01 buggy | 1 (161 lines) | 10 | 0/10 (expected). Fails on `assert not stuck`, exit 142 on the alarm | matches the doc output |
| E01 fixed | 1 (168 lines) | 10 | 10/10 prints OK | |
| E02 buggy | 1 (172 lines) | 3 | 0/3 (expected, exit 142) | |
| E02 fixed | 1 (180 lines) | 10 | 10/10 prints OK | |
| M01 check script | 1 (110 lines) | 10 | 10/10 | |

Banned names (`queue`, `concurrent.futures`, `Semaphore`, `Event`, `Barrier`, `Timer`, `multiprocessing`, `RLock`): none in any block. Every `Condition.wait` in the 5 A-files and the 2 fixed E-programs sits in a `while` loop (A04 line 61/66 also does). Every `with` or `try/finally` releases. Banned style words, em-dashes, non-inclusive terms: none found. Links: all link targets in the 8 files exist, so there are no typo links to report.

Extra controls I ran (for findings below): A03 starvation test with the fix switched off passed 5 of 6; E01 with `notify()` changed to `notify_all()` in `arrive` made `IndexError: pop from an empty deque` fire in 3 of 6 runs while bug 1 was still present; the `counter += 1` loop (2 threads, 1000 each, 200 rounds) gave min 2000, max 2000.

## 3. Findings per file

### A03-search-insert-delete-exclusion.md

| # | Sev | Evidence | Finding and exact fix |
|---|---|---|---|
| 1 | high | A03:471-490 (`test_delete_not_starved`), A03:566 | The starvation stress test uses only `delete_first=True`. With `delete_first=False` it still passed 5 of 6 runs (my control), because the GIL lets a search count reach 0 by chance. The file admits the test "can pass by luck" but offers no test that proves the fix is needed. Fix: add a deterministic negative control. Build `SearchInsertDeleteGate(delete_first=False)`, run the same steps as `test_ordering_rules` (2 searches in, a delete waiting) and assert the late search ENTERS (`got == [1]`) while `started == []`. Then the table shows both sides: fix off lets new searches pass, fix on blocks them. Keep the stress test but change its comment to "smoke test only". |
| 2 | medium | A03:594-619 (section 14) | The answer to "Now deletes starve searches. What next?" describes FIFO tickets but gives no code, while the pack says A3 is "Hard; starvation follow-up". Fix: add a third block, `FairGate` (ticket queue like A09's `_Ticket`, search allowed with searches/insert, insert allowed with searches, delete alone, and "no earlier incompatible ticket"). Add a test: a delete waits, searches behind it wait, searches ahead of it run; a stream of deletes cannot starve searches. Use `_Ticket` objects, not lists, for `deque.remove` (see A09 note). |
| 3 | medium | A03:603 (hand-over-hand answer), A03:590 | A21 now exists (`A21-concurrent-sorted-list-hand-over-hand.md`). Overlap: both use a singly linked list, but A03 is an unsorted list with one 3-mode gate (Condition, waiting, starvation) and A21 is a sorted list with one lock per node and no Condition. They teach different things, so keep both. Fix: in A03 line 603 add one sentence and a link: "The full code is in [A21](A21-concurrent-sorted-list-hand-over-hand.md)". Do not copy A21 code into A03. |
| 4 | low | A03:48 (`[GUESS]`) | The claim "attribute write is safe in CPython" is settled for this program by the GIL: a single store is one bytecode, and the new node is complete before it is linked. Fix: change the `[GUESS]` to a plain statement and keep the "other language needs a barrier" sentence. Source: Python docs on the GIL / my run (50 mixed stress rounds, no torn read). |
| 5 | low | A03 `begin_search` (block 3, `_search_ok`) | With `delete_first=True`, a thread that already holds a search and calls `search` again while a delete waits would block forever (nested search deadlock). Fix: add one line to section 15 "Common mistakes": "Do not call search inside search with this gate." |
| 6 | low | A03 `begin_delete` | `delete` returns False for a missing value, `insert` returns False for a duplicate. Both are assumptions the prompt does not give. Fix: add them to section 4 as one bullet each (the file already lists some). |

Single-thread model check: inserted and deleted 4 values in all positions (head, middle, tail) in `ConcurrentList`. The `_tail` pointer is reset correctly when the tail is deleted. No bug found.

### A04-reader-writer-lock.md

Practice spec 2 (pack section 11) has 7 asks. All have a test that I ran:

| Spec 2 ask | Test | Result |
|---|---|---|
| Many readers or one writer, never both | `test_readers_share_and_writer_excludes`, stress counts overlaps | pass |
| Writer preference, no starvation | `test_policy_difference`, `test_writer_not_starved_by_reader_stream` | pass |
| Context managers for both modes, released on exception | `test_context_and_errors` (`raise ValueError` inside `with lock.write()`) | pass |
| Releasing a lock you do not hold raises | same test, also a release from another thread | pass |
| Stretch: timed try-acquire | `test_timeout_and_cleanup`, `test_timeout_unblocks_readers_behind` | pass |
| Stretch: fair FIFO | `test_fair_fifo_batches_readers` | pass |
| Stretch: re-entrant reads | `test_reentrant_read` | pass |

| # | Sev | Evidence | Finding and exact fix |
|---|---|---|---|
| 1 | low | A04:168 `self._queue.remove(entry)` | `deque.remove` compares with `==`. `entry` is a list `[kind, thread_id]`, which is safe only because one thread has one queue entry at a time. The same file family (A09, A10) warns about this exact trap and uses `_Ticket`. Fix: add one comment line above A04:168: "safe: one thread has one entry; A09 uses ticket objects". |
| 2 | low | A04 `_acquire` with `get_ident()` | Thread ids can be reused after a thread dies while holding a read lock. Mention under "A thread dies while holding the lock?" (A04:698) as one sentence. |
| 3 | medium | A04 section 14 | Missing hard follow-up: "Downgrade write to read without letting a writer in". Fix: add the question with a spoken answer ("In `release_write`, set `_readers[me]=1` and `_writer=None` in one lock hold, then `notify_all`") and a 10-line test. The file only covers upgrade (A04:692). |

### A09-shared-playground-one-team.md

| # | Sev | Evidence | Finding and exact fix |
|---|---|---|---|
| 1 | none | A09:231 `_queue.remove(entry)` | The `deque.remove` hang fix is correct. `_Ticket` objects compare by identity. I checked the 10 runs, none hung. Also check the same risk in A04 (finding 1 above). |
| 2 | medium | A09 `_can_enter` (code), A09:405 | Strict cross-team order lowers throughput: queue `[B, A2, A3]` with A inside and room left makes A2 and A3 wait behind B. The file says "only fair across teams" but does not say this cost. Fix: add one follow-up: "Fairness costs throughput. Fix: let team A admit up to K more players while B waits (K bound), then close the gate." Spoken answer plus 10-line test. |
| 3 | low | A09 stress test output `max inside=1` | The stress run reaches max 1 (5 teams, strict order), so it does not test the 10-player limit. The burst test does (max 10). Fix: say in section 11 that the limit is proven by the burst test, not the stress test. |
| 4 | low | A09:405 `[GUESS]` | The claim about order inside a team is true for the code (all same-team entries pass the check). It is a statement about this code, not a guess. Fix: drop the `[GUESS]` on the first sentence and keep it only on the "head only" sentence. |

### A10-resource-allocation-facility.md

| # | Sev | Evidence | Finding and exact fix |
|---|---|---|---|
| 1 | medium | A10:11 `[GUESS]` and A10 `release` (A10:252) | The reading "request = group + n people, whole request enters or waits" is a fair reading of the pack line "single facility, max 3 people, one group at a time, queue". It is still a guess. Also `release(group, n)` accepts any `n <= used` for the group, so releasing 1 of a request of 2 passes silently. Fix: say so in section 15 ("release must match an allocation") or return a handle from `allocate` and release the handle. |
| 2 | medium | A10 simulator vs section 14 | Pack says "explain allocation policies, implement FIFO". The simulator covers FIFO and backfill only. The table lists 5 policies. Fix: add `shortest` and `priority with aging` to `simulate` or say in section 13 that they are explained only. |
| 3 | low | A10 section 14 "Fairness between groups" | Answer is one sentence. Add the batching rule with a bound ("serve the same group at most N requests in a row"). |

### A13-single-reader-many-writers-pipeline.md

| # | Sev | Evidence | Finding and exact fix |
|---|---|---|---|
| 1 | high | A13:3, A13:11, A13:509-510 | The pack gives one line, "Single reader, several writers, source to sink data movement". The file reads it as file to file with `os.pwrite`. The ordered-sink case (socket, log, stdout) is only a spoken answer. A strict interviewer would ask for it. Fix: add a block `OrderedSink` (sequence number per chunk; writers take chunks from the buffer; a `Condition` with `next_seq`; a writer waits in `while seq != next_seq`; buffer bound is by chunk count so the writer holding seq N+1 cannot block the writer that holds N). Add a test: 4 writers, random delays, the sink receives bytes equal to the source; assert the buffer never exceeds capacity. |
| 2 | medium | A13 (reading) | A second reading is possible: one shared value, one reader and several writers (a reader-writer problem like A04). Fix: add one clarifying question to section 3 ("Do writers write different chunks of a stream, or update one shared value?") with the default answer. |
| 3 | low | A13 `copy_pipeline` after an error | A failed copy leaves a partial destination file. Fix: one sentence in section 14 ("on error I delete the partial file") and a line in the test list, or `os.unlink(dst_path)` inside the `errors` branch. |
| 4 | low | A13:490 `[GUESS]` | The GIL release for file I/O is documented: Python docs say the interpreter releases the GIL around blocking I/O calls (threading and `os` module notes) [GUESS: I did not reopen the docs for the exact sentence]. Fix: the author should open the Python `threading` docs and either quote the sentence or keep `[GUESS]`. |

### E01-debug-barber-shop.md

All 7 planted bugs are real (I traced each against the buggy code lines in the table at E01:248-256, all line numbers match). The fixed program: 10 of 10. Planted bug 2 never fired.

| # | Sev | Evidence | Finding and exact fix |
|---|---|---|---|
| 1 | high | E01:45, E01 table row 2 (line 63 of the buggy block) | Bug 2 (`if` instead of `while`) never fires, so the drill has a bug the candidate cannot see by running. The reason: `arrive` uses `notify()` (one barber wakes per customer). Make it visible. Change the buggy `arrive` to `self.not_empty.notify_all()` (one word). I ran this: `IndexError: pop from an empty deque` fired in 3 of 6 runs. Keep `notify()` in the fixed version, and change the fix for bug 2 to say both: "`while`, and notify_all is then safe". Update the stage table (a new first symptom `IndexError`). |
| 2 | medium | E01 buggy block line 90 (`self.failed += 1`) | `failed` is also updated with no lock. This is an unplanned 8th bug. The fixed program does lock it, but the table does not list it. Fix: add it to bug 4 ("both counters"). |
| 3 | medium | E01 table, stage `1-4` | Bug 4 fires 1 in 12. Make it fire every time: change `time.sleep(0)` at buggy line 87 to `time.sleep(0.001)` and add a third barber. |
| 4 | low | E01 length | The buggy program is 161 lines, the pack says about 170-180 and 3 of 21 stuck. Say so in section 1 (the file already says 21 customers). |
| 5 | low | E01 section 2, step 5 | Add the one-line `faulthandler` command to the "Say it like this" script, so the candidate says it out loud. |

### E02-debug-buggy-concurrent-code.md

| # | Sev | Evidence | Finding and exact fix |
|---|---|---|---|
| 1 | high | E02:270 (bug 4) | Bug 4 ("one condition for two jobs") is not reachable in this code. Producers wait only when `len(tasks) >= capacity` and workers wait only when `tasks` is empty. With capacity 2 these two states cannot be true together, so `notify()` never picks the wrong kind. That is why it never failed. Fix: make it real by adding a third kind of waiter on the same `cv`: a `drain()` method that waits `while self.tasks` and is called by `shutdown`. Then a worker's `notify()` can wake `drain` instead of a producer. Add a test that calls `drain()` while 2 producers are blocked. Or remove bug 4 from the table and say "not a bug here". |
| 2 | high | E02:272 (bug 6), E02 test line 223 `for t in pool.threads: t.join(2)` | Bug 6 is latent because the test joins the threads itself. Fix: delete the join loop in the test and, right after `pool.shutdown()` returns and the queued futures finish, assert `not any(t.is_alive() for t in pool.threads)`. Without the join in `shutdown`, this fails every run. Also change the stage table so stage "1-5" fails with `workers still alive`. |
| 3 | medium | E02:269 (bug 3, 1 in 6) | Lock inversion fires only 1 in 6. Make it fire every time: put `time.sleep(0.001)` between taking the first lock and the second one in both `submit` (line 66) and `note_finished` (line 89). |
| 4 | low | E02 table | The doc says bug 1 is at line 80 and the code matches. All other line numbers match the buggy block (I checked 28, 32-34, 61-66, 76-77, 92-96). |

### M01-os-and-threading-mcqs.md

I checked every answer by hand or with OSTEP text (opened `cpu-sched.pdf`, `threads-locks.pdf`, `threads-cv.pdf`, `threads-sema.pdf`, `threads-bugs.pdf` from pages.cs.wisc.edu/~remzi/OSTEP, text extracted). All 40 keys are correct as written. Confirmed in OSTEP text: convoy effect (cpu-sched), Mars Pathfinder aside (threads-locks), 97% of non-deadlock bugs (threads-bugs), spurious wakeups (threads-cv), four deadlock conditions (threads-bugs). Numbers Q8, Q9, Q10, Q11, Q13, Q14, Q15 recomputed by the file's script: pass 10 of 10.

| # | Sev | Evidence | Finding and exact fix |
|---|---|---|---|
| 1 | medium | M01:172 (Q19) | Answer B ("never more than 2000, can be less") is right in theory, but in CPython 3.12 two threads with 1000 increments always gave 2000 (200 of 200 rounds). A candidate who runs it will doubt the key. Fix: add to the reason: "With only 1000 iterations a thread finishes before a switch, so you often see 2000. Use 1,000,000 or look at the bytecode: `LOAD`, `ADD`, `STORE` are separate steps." Add this run to the check script. |
| 2 | medium | M01:246 (Q27) | In OSTEP (threads-bugs, "Hold-and-wait" and "No Preemption") taking all locks at once breaks hold-and-wait, while `trylock` with back off is the answer to no preemption. Option B joins both. Fix: split into two questions: Q27a "all locks at once under a prevention lock" (hold-and-wait) and Q27b "trylock and back off" (no preemption). |
| 3 | low | M01:5, M01 intro | The pack row F4 says ten MCQs with one DSA problem, experienced variant. The file says it is wider (40). Add a "pick 10" line: which 10 of the 40 are the most likely (Q2, Q9, Q10, Q13, Q18, Q19, Q24, Q25, Q31, Q36). Mark it `[GUESS]`. |
| 4 | low | M01 Q32 | "Release and sleep happen as one step" is true as seen by `notify` (no lost wakeup), but CPython does it in two steps. Fix: add "so a notify cannot be missed" in place of "one step". |
| 5 | low | M01 Q5 | Option D ("Stack") is right, add "and registers". |

Gaps in M01 topics: no question on **time-keeping** (the Rubrik doc line 2 lists "Scheduling, Time-Keeping") and none on **heap vs stack / caching**. See the add list.

## 4. Coverage matrix

Pack rows (section 4 and 7) and Rubrik doc topics (page "System coding" and its sample question).

| Source row or topic | File | Status |
|---|---|---|
| A3 search/insert/delete, linked-list variant | A03 (unsorted list, gate); A21 (sorted, per-node locks) | full (A03), merged with A21 for the lock-coupling follow-up |
| A4 reader-writer lock, "various cases" | A04 | full |
| A9 shared playground, one team, max 10, avoid starvation | A09 | full |
| A10 resource allocation: explain policies, implement FIFO | A10 | full (policies partly: 2 of 5 simulated) |
| A13 single reader, several writers, source to sink | A13 | full for file-to-file; ordered sink is spoken only (partial) |
| E1 barber shop, 170-180 lines, find bugs | E01 | full (161 lines; one planted bug never fires) |
| E2 buggy concurrency code, 50 min, must compile | E02 | full (two planted bugs never fire) |
| F4 ten OS/thread MCQs | M01 | full (40 questions) |
| Rubrik doc: processes vs threads | M01 Q1-Q6 | full |
| Rubrik doc: mutex, semaphores, condition variables | M01 Q18-Q35 | full |
| Rubrik doc: memory management (heap, stack, paging, virtual memory, caching) | M01 Q7-Q12 | merged (heap/stack and caching missing) |
| Rubrik doc: I/O | M01 Q36-Q40 | full |
| Rubrik doc: scheduling | M01 Q13-Q17 | full |
| Rubrik doc: time-keeping | none in my files | missing |
| Rubrik sample: thread-safe request counter by IP over a time window | S00 (not my area) | out of my area |
| Rubrik: "use basic thread construct, no libraries" | all 5 A-files use Thread, Lock, Condition only | full |

## 5. GUESS and CONFIRM table

No `[CONFIRM]` tags exist in my 8 files.

| File:line | Claim | Settled by a source? |
|---|---|---|
| A03:16 | "delete starvation" part is the author's reading of the usual follow-up | The pack row says "Singly-linked-list variant" only, and A3 is marked "Hard; starvation follow-up" in the pack bank. So starvation is settled by the pack. The exact prompt is not. |
| A03:48 | A single attribute write is safe to read from another thread in CPython | Settled for this code by the GIL and my stress runs. Remove the `[GUESS]` (see A03 finding 4). |
| A09:405 | Strict order inside one team would need "head of the queue only" | Settled by the code: the first sentence is a fact about the code, the second is a design remark. Keep `[GUESS]` on the second only. |
| A10:11 | Request = group + n people, enters whole | Not settled. Pack gives one line only. Keep. |
| A13:3 | Design choices are the author's | Not settled. Keep. |
| A13:39 | Single reader means one thread reads one file in chunks | Not settled. See A13 finding 2 for the second reading. |
| A13:490 | File system calls release the GIL while waiting, so writers overlap their I/O | Python docs state the GIL is released around blocking I/O. The author did not open them. Open the `threading` docs and quote it, or keep `[GUESS]`. |
| A13:525 | Number of writers depends on the sink | Not settled, and says so. Keep. |

## 6. Add list

| File name (manifest style) | Scope (one line) | Source row or topic | Proposed owner |
|---|---|---|---|
| A03 (new section, same file) `FairGate` block | Ticket-queue version of the 3-mode gate with a no-starvation test | Pack A3 "starvation follow-up" | SQ-2 |
| A13 (new section, same file) `OrderedSink` block | Sequence-numbered writers for a stream sink (socket or log), bounded buffer | Pack A13 "source to sink" | SQ-2 |
| A04 (new section, same file) | Write-to-read downgrade with test | Pack A4 "various cases" | SQ-2 |
| M01 (new section, same file) | 5 time-keeping questions: `time.monotonic` vs wall clock, clock jumps, timer wheel idea, timeouts with `wait(remaining)`, sleep granularity | Rubrik doc "Time-Keeping" | SQ-5 |
| M01 (new section, same file) | 4 questions on heap vs stack and CPU caches (cache line, false sharing) | Rubrik doc "Memory Management (Heap, Stack ... Caching)" | SQ-5 |
| E03-debug-deadlock-two-locks | A short (80-line) debug drill with a pure lock-order deadlock and a `faulthandler` dump, 15 minutes | Pack E2 "fixed the deadlock, then code failed to compile" | SQ-5 |

I did not propose A21 again. I also did not propose new manifest files outside the pattern: only E03 is a new file, the rest are sections of existing files.

## 7. Index rows for SQ-1 (`00-index.md`)

| Row | Change |
|---|---|
| A13 | Change "Not rated" to the pack's difficulty word if SQ-1 can read it: the pack bank puts the difficulty words in one block after A4 (A3 "Hard; starvation follow-up"), so the mapping of the other words to A9, A10, A13 is not certain. Mark it `[GUESS]` or leave "not rated". |
| A03 | Add "see also A21" in the related column (A21 row already says "Comes after A03" at index line 67; also mention it in the A03 row). |
| E01 | Note "buggy program is 161 lines" next to "about 170-180 lines". |
| M01 | After the author adds time-keeping and cache questions, change "40 questions" to the new count. |
| E03 | New row only if the owner accepts the add list. Status "not yet written". |
| Reading order | Row 5 and 6 (A04 then A03) are right. Add that A09 and A10 reuse the A09 `_Ticket` idea (identity, not `==`) so readers do not use lists in `deque.remove`. |

Skipped or not checked: I did not open the public candidate-report links in the handoff (no browser fetch of LeetCode/Glassdoor), so prompt wording for A09, A10, A13 stays as the authors' reading. I ran on macOS only, not Linux. Scratch files are in `$KIROCREW_SCRATCH/rv5` (small, no large test files).
