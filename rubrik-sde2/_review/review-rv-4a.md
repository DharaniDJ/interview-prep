# Review RV-4a: S00, A01, A02, A05, A06, A07, A08 and the questions index

Reviewer: RV-4a. Date: 2026-12-07. Python 3.12. Paths below are under `R/system-coding/example-questions/` unless stated. I changed no prep file.

## 1. Verdict

1. Every pasted script runs and passes (16 blocks; thread scripts 10 of 10 runs). The files follow the 16-section shape, use only Thread, Lock and Condition, and have no banned imports or buzzwords.
2. Four real bugs are in the code, each reproduced by me: A08 lost wake-up (`notify()` wakes the wrong sleeper), A06 duplicate id with `wait=True`, A07 hang on a malformed link, S00 out-of-order buckets. A08 also hangs on `SystemExit`. A05 passes all of the pack's practice spec 1 tests, but `shutdown(wait=False)` blocks.
3. The two leads are partly wrong. Public search snippets say `finished_jobs` means all jobs finished so far, and that each backup carries its own end time and retention. A01 and A02 must be reworked on those two points. The authors' fix list is in section 3.

## 2. Run table

Method: blocks extracted to my own scratch with a script, run as `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`. Thread blocks ran 10 times. Judged by asserts. Scratch files are small and kept at `$KIROCREW_SCRATCH/rv4a`.

| File | Blocks | Runs per block | Passes |
|---|---|---|---|
| S00 | 3 (brute, buckets, thread-safe) | 1, 1, 10 | 1/1, 1/1, 10/10 |
| A01 | 3 (brute, single, thread-safe) | 1, 1, 10 | 1/1, 1/1, 10/10 |
| A02 | 3 (brute, single, thread-safe) | 1, 1, 10 | 1/1, 1/1, 10/10 |
| A05 | 2 (single, thread-safe) | 1, 10 | 1/1, 10/10 |
| A06 | 1 | 10 | 10/10 |
| A07 | 1 | 10 | 10/10 |
| A08 | 3 (brute, single, thread-safe) | 1, 1, 10 | 1/1, 1/1, 10/10 |

Extra checks I wrote:

| Check | Result |
|---|---|
| A01 `JobGraph` vs brute on 300 random DAGs, fed both ways (new jobs only, and the full finished list each call) | 600 of 600 agree, no job released twice |
| A02 `BackupGraph` vs an independent reference (cycle test, chain = all ancestors in valid order, expire = fixpoint of young + needed) on 400 random graphs | 400 of 400 agree |
| A02 `expire_backups` on a 3,000 backup chain, all young | 3.05 s (quadratic) |
| A05 pack spec 1 list (FIFO, put blocks, get blocks, results, shutdown drains and rejects, exceptions, no leaked threads) | all present in the A05 script (tests 1 to 8) and pass |
| Probes for the bugs in section 3 | all reproduced, see each finding |

Banned-name grep: no `queue`, `concurrent.futures`, `Semaphore`, `Barrier`, `Event`, `Timer` or `multiprocessing` imports. The word `RLock` appears only in prose (A02:263, A06:284). Buzzword and em-dash grep: no hits.

## 3. Findings per file

### A08-submit-work-block-until-complete.md

| # | Sev | Finding | Evidence | Exact fix |
|---|---|---|---|---|
| A08-1 | high | Lost wake-up. Idle workers and `block_until_complete` waiters sleep on the same Condition. `submit_work` calls `notify()`, which wakes the oldest sleeper. If that is a waiter, it re-checks `pending == 0`, sleeps again, and the idle worker never wakes. The new task sits in the queue until a busy worker finishes. Probe: Worker(2); task A spins until task C sets a flag; B finishes so worker 2 idles; a thread waits in `block_until_complete`; main submits C. C never ran in 2 s, A timed out. 3 of 3 runs. | `A08:204-205` (`notify()`), `A08:470` (spoken claim "`notify` is enough") | Use two conditions on one lock: `self._work = Condition(self._lock)` for workers, `self._idle = Condition(self._lock)` for waiters. `submit_work` calls `self._work.notify()`. Zero pending calls `self._idle.notify_all()`. `close` calls `self._work.notify_all()`. Or just use `notify_all()` in `submit_work`. Rewrite the answer at `A08:470` (the same trap is already explained correctly in A05, "Why not `notify`"). Add a test: the probe above. |
| A08-2 | high | A task that raises `SystemExit` or `KeyboardInterrupt` kills the worker thread. `pending` is never decremented, so `block_until_complete` hangs forever. A01 catches `BaseException` for this reason, A08 does not. Probe: Worker(1), task raises `SystemExit`, `block_until_complete` still blocked after 2 s. | `A08:243` and `A08:132` (`except Exception`), `A08:478` row "Forgetting to decrement" | Catch `BaseException` in `_loop`, or decrement in a `finally`. Add the probe as a test. |
| A08-3 | medium | Timing asserts: `submit_time < 0.1` and `total < 0.6` can fail on a slow machine. | `A08:271`, `A08:277` | Keep the "returns at once" check but compare against the task length (`submit_time < 0.2 * 0.2`) or assert that `len(done) < 4` only. Drop the 0.6 bound. |
| A08-4 | low | A task that calls `block_until_complete` waits for itself and hangs. The file says "not allowed" but gives no guard. | `A08:` section 3 row "Can a task call `blockUntilComplete`?" | Add `threading.current_thread() in self._threads` check that raises `RuntimeError`. One line. |
| A08-5 | low | Header says "I treat it as Tier 1 practice", the index says "not tiered". Fine, but say the same in both places. | `A08:3`, `00-index.md:25` | Keep "not tiered" in both and move the "I treat it" remark to the practice-order table. |
| A08-6 | low | `ExceptionGroup` note says "from my memory". It is settled by the Python 3.11 release notes and by the script run. | `A08:` last bullet | Remove the doubt, or cite the docs page you open. |

### A06-parking-lot-car-truck.md

| # | Sev | Finding | Evidence | Exact fix |
|---|---|---|---|---|
| A06-1 | high | Duplicate-id check is outside the retry loop. Two threads call `park("x", CAR, wait=True)` on a full lot. Both pass the check. When a spot frees, both succeed. The second overwrites `_where["x"]`, so one spot is owned by "x" twice and the invariant breaks. Probe result: `spots ['x','x']`, `where {'x': (1, 1)}`, `check_invariant` fails. | `A06:141` (check), `A06:143` (`while True`) | Move the `if vid in self._where: raise ValueError` inside the loop, as the first line after `while True:`. Add a test with two waiting threads using the same id (one must get `ValueError`). |
| A06-2 | medium | The starvation claim and its fix (FIFO line of waiters) are spoken only. No test shows a truck waiting while cars keep taking single gaps, and no code shows the fix. Rule: starvation and fairness claims need a test. | `A06:` section 9 "Starvation", follow-up "Fairness" | Either add a short ticket-line variant (same idea as A05's `_put_line`) with a test, or change the text to "this can starve; I did not build the fix". |
| A06-3 | low | Stress threads use bare `assert` inside the thread, so a failure prints a traceback but the main thread only sees it through the final `free_count` check. `join(30)` has no `is_alive` check. | `A06:` stress block | Collect errors in a list, and assert `not t.is_alive()` after join. |
| A06-4 | low | Trailing comments break the "comment on the line above" rule. | `A06:209-215` | Move each comment to its own line above. |

### A07-web-crawler-multithreaded.md

| # | Sev | Finding | Evidence | Exact fix |
|---|---|---|---|---|
| A07-1 | high | A link without `//` (for example `mailto:x`) makes `hostname()` raise `IndexError` inside the locked bookkeeping block. That block is outside the `try`, so the worker dies with `in_flight` still counted. Every other worker waits forever, and `crawl` hangs in `join`. Probe: 3 workers, one `mailto:x` link, still running after 3 s. | `A07:103` (`hostname`), `A07:195` (call inside the lock, no `try`) | Make `hostname` safe: `parts = url.split("/"); return parts[2] if len(parts) > 2 else ""`, and skip links whose host is empty. Also wrap the bookkeeping in `try/finally` so `in_flight -= 1` and `notify_all` always run. Add the probe as a test. |
| A07-2 | medium | The follow-up says "stores the first error". The code overwrites, so it keeps the last error. | `A07:191` vs `A07:363` | `if self._error is None: self._error = e`. |
| A07-3 | low | The file marks the LC numbers as unchecked. The pack states 1242 and 1236 (bank A7), and the handoff lists the 1242 page. Those two facts are settled. Only the problem wording is open (the LeetCode page returned 403 to me too). | `A07:5`, `A07:399` | Say "numbers: pack A7 and handoff; statement wording not checked". Keep `[GUESS]` only on the wording. |
| A07-4 | low | Politeness assert is a lower bound (`>= 0.2`), so it is safe. The 0.26 s timing printed is machine dependent (the file says so). No action. | `A07:` tests | none |
| A07-5 | medium | A pool-based answer is spoken only. LC 1242 answers often use a pool. | `A07:` follow-up "Why not a thread pool?" | Add a 15-line variant that reuses the A05 `ThreadPool` with a pending counter, with its own assert (same result set, once-only fetch). |

### A05-bounded-queue-and-thread-pool.md

Pack practice spec 1 (section 11): all seven tests present and passing (FIFO, put blocks, get blocks, pool results, shutdown drains and rejects, exception propagation, no leaked threads), and all three stretch goals exist. The queue and future code is correct: every wait is in a loop, every state change is followed by `notify_all`, locks are released by `with`.

| # | Sev | Finding | Evidence | Exact fix |
|---|---|---|---|---|
| A05-1 | medium | `shutdown(wait=False)` joins every worker, so it blocks until running tasks end. Probe: a 1.0 s task, `shutdown(wait=False)` took 0.90 s. The handoff (its section D) says `wait=False` returns promptly without joining. The comment in the code says "let running tasks finish", which is true, but the call blocks. | `A05:295-304`, test at `A05:433` | `if wait: join all`. Adjust test 9: assert `shutdown(wait=False)` returns in under 0.2 s while the first task sleeps 0.3 s, then join through the future and a final `shutdown()`. |
| A05-2 | medium | The fairness claim ("stretch goal covered: ticket line for producers") and the "trap I fixed" (ticket leaves the line on timeout) have no test. My probe shows the order is correct (5 producers, order 0 to 4), so the code is right. The test is missing. | `A05:526`, `A05:` section 9 "One trap I fixed" | Add: 5 producers start 50 ms apart on a full queue of 1; consumers drain; assert completion order equals start order. Add: producer 2 with `timeout=0.1` times out; producers 3 and 4 still finish. |
| A05-3 | medium | Missing hard follow-ups: (a) a task that calls `submit(...).result()` on a 1-thread pool deadlocks (probe: `Timeout`); (b) `shutdown()` called from inside a worker raises `RuntimeError: cannot join current thread` (probe confirmed); (c) a full queue plus a task that submits blocks forever. | `A05:` section 14 | Add three spoken answers with a one-line fix each: (a) do not wait on a child inside the same pool, or run the child inline; (b) skip joining the current thread; (c) use `put(timeout=)` or an unbounded queue for nested submits. Add a test for (b). |
| A05-4 | medium | "Thread reclaim" is the pack's follow-up name with no definition. The file offers a spoken idle-timeout idea and marks it `[GUESS]`. A strict interviewer would want 10 lines of code. | `A05:560` | Add a variant: workers call `get(timeout=idle)`, catch `Timeout`, and exit when `alive > core`. Needs a worker count under `_lock`. Add a test: 4 idle workers shrink to 1. |
| A05-5 | low | `submit` takes `_lock` for `_accepting`, and the queue also raises `QueueClosed`. The first check is a duplicate, and the race window (submit passes the check, then close) is handled only by the second. Explain this in one line, or drop `_accepting`. | `A05:` `ThreadPool.submit` | One line in section 9. |
| A05-6 | low | Test 9 assumes the worker took the first task within 50 ms. On a slow machine `first` could still be queued and then cancelled, and `first.result` would raise. | `A05:423` | Wait on a started marker (a list appended by the task) instead of `sleep(0.05)`. |
| A05-7 | low | `[GUESS]` that the interviewer wants 45 minutes. The pack says "45 min + 15 review" for its own practice spec, not for the interview. Reword. | `A05:42` | "The pack's practice spec uses 45 + 15. The real round length is not in the pack." |

### A01-dependency-job-scheduler.md (lead: meaning of `finished_jobs`)

| # | Sev | Finding | Evidence | Exact fix |
|---|---|---|---|---|
| A01-1 | high | The default meaning is probably the wrong way round. A public 2025 SWE L4 report (leetcode.com/discuss/post/6730864, read through the search snippet; the page itself returned 403) says to assume `get_next_jobs(finished_jobs)` returns all jobs whose dependencies are fully satisfied, based on the currently finished jobs. That reads as: input is the cumulative finished set, output is every ready job. The file defaults to "newly finished only" and returns only newly released jobs. | `A01:32` (`[GUESS]` row), `A01:150` and `A01:254` (stateful `get_next_jobs`) | Make the stateless reading the first default: `get_next_jobs(finished_set) -> all jobs not in finished_set whose prerequisites are all in finished_set`. Add a runner that works with that supplied function: it keeps a `started` set under the lock and queues only `ready - started`. Show the cost (O(V+E) per call, so O(V x (V+E)) overall) as the brute force, and the in-degree class as the "large scale" answer. Keep the stateful class. My test shows it already tolerates cumulative input (repeats are ignored), so one extra line of text says so. Update the spoken script at `A01:530` ("What does finished_jobs mean?") with the evidence. |
| A01-2 | medium | `[GUESS]` for the 100,000 jobs scale stays a guess: the handoff says "a large-scale requirement" and gives no number. | `A01:41` | Keep, but reword to "the report says large scale, no number". |
| A01-3 | low | `peak == 2` and `peak == 4` depend on thread start times inside a 50 ms sleep. | `A01:363`, `A01:369` | Use `peak >= 2` and `peak >= 2` (parallelism happened), or lengthen the sleep. |
| A01-4 | low | Row name: the handoff calls this scheduler "A2" and the pack calls it A1. The file says "handoff ... A2"? It uses the pack row correctly. No action except to avoid mixing the two numberings in the sources line. | `A01:` section 17 | Say "handoff list item, not the pack id". |
| A01-5 | medium | A hard follow-up is missing: another public report (2024 SSE, round 3) asks for a "PipelineManager" where many jobs are submitted over time, each depending on one or more earlier jobs. That is a dynamic variant. The file has a spoken `add_job` answer only. | public search snippet (post 6112143) | Add a short coded `add_job` that raises `ValueError` for an unknown prerequisite and handles "prerequisite already done". Test it while workers run. Name the variant "dynamic submit". |

### A02-dependency-graph-with-retention.md (lead: retention rules)

| # | Sev | Finding | Evidence | Exact fix |
|---|---|---|---|---|
| A02-1 | high | The retention model differs from the only public hint. A 2026 G6 report (leetcode.com/discuss/post/8026140, search snippet; page 403) says "Design a backup system with dependency graph (each backup has end time + retention)". The pack also says "retention and expiry". So each backup has its own `end_time` and `retention`, and it is due to expire at `end_time + retention`. A02 uses one global `retention` argument and a `created_at`. | `A02:35` (`expire_backups(now, retention)`), `A02:58`, `A02:600` (per-backup is only a follow-up) | Make per-backup the main model: `add_backup(bid, end_time, retention)`, `expire_backups(now)`; a backup is due when `now >= end_time + retention` (ask `>` or `>=`). Keep the "still needed by a kept backup stays" rule. Keep the global-retention form as the simple variant in one table row. Update the dry run, the tests and the spoken script. |
| A02-2 | medium | `expire_backups` is O(Y x (V+E)): it calls the chain walk for every young backup. My probe: 3,000 backup chain, all young, 3.05 s. The text admits the shared-DFS fix but does not code it. For a "Hard" prompt with a scale question, show the single multi-source DFS. | `A02:197-198`, `A02:359-360`, `A02:` section 12 | Replace with one DFS from all young nodes sharing a `seen` set (about 8 lines). Add an assert on the 3,000 chain finishing in a bounded time (for example under 1 s). |
| A02-3 | medium | The rules are all `[GUESS]` (edge direction, keep rule, deletion of edges). Only the keep rule has a loose public echo (a secondary page says "sets still needed for retained recovery points"). Edge direction has no source. | `A02:12`, `A02:31`, `A02:47` | Keep the guess tags. Add one question to ask the interviewer: "does an expired backup that is still needed count as deleted or as pinned?" And add the codemia-style variant to the add list (section 6). |
| A02-4 | low | `_chain` sorts parents by `created` to get a stable order. Ties give an order that changes between runs (set order of strings). The order is still valid. | `A02:` `find_recovery_chain` | Sort by `(created, bid)`. |
| A02-5 | low | The random test shows no logic bug in the single-threaded code: 400 of 400 cases agree with an independent reference. Record this so authors do not re-check. | my run | none |

### S00-request-counter-by-ip-time-window.md

| # | Sev | Finding | Evidence | Exact fix |
|---|---|---|---|---|
| S00-1 | medium | `record` reads the clock before taking the stripe lock. A thread that is slow to get the lock can append an older bucket after a newer one, so the deque is out of order, and the "stop at the first old bucket" scan and left eviction assume sorted order. Probe (clock moved while one thread was delayed): buckets `[[101,1],[100,1]]`. Rare with real time, but it is a check-then-act on the clock. | `S00:317` (clock read), `S00:324` (lock) | Read the clock inside the lock: `with stripe.lock: cur_id = self._cur_id(); ...`. Add the delay probe as a test. |
| S00-2 | medium | The exact variant (deque of timestamps) is described in one paragraph but not coded or tested. An interviewer may say "exact, not approximate". | `S00:` section 6.2 | Add a 25 line `ExactRequestCounter` with an assert comparing it to the bucket one on the fake clock, and a note on memory (one entry per request). |
| S00-3 | low | `[GUESS]` fairness note: you can settle it with a test instead of a guess, or leave it. No source exists. | `S00:451` | Reword: "not measured". |
| S00-4 | low | Thread-safe block prints `stripes=1 0.11s` and `stripes=16 0.13s`. The file already says not to promise a speed-up. Good. No action. | `S00:` section 11 | none |
| S00-5 | low | The 50 reader calls in `_stress` happen before the writers have run much. | `S00:` `_stress` | Run the reader in its own thread until the writers finish. |

### 00-index.md

| # | Sev | Finding | Evidence | Exact fix |
|---|---|---|---|---|
| IDX-1 | medium | The pack's D ids that live in other files are not shown: D1 is in A06, D3 in A16, D8 in A17. A reader who looks for D1 finds nothing. | `00-index.md` table | Add a short row group or a note "Pack ids D1 = A06, D3 = A16, D8 = A17; B11 holds B11, B12, B14". |
| IDX-2 | low | The practice order says "A08 first, after M01". That is fine, but A08 as written has the lost wake-up bug (A08-1), so it teaches the wrong thing until it is fixed. | `00-index.md` practice table row 2 | No index change; fix A08. |
| IDX-3 | low | The index states difficulty for A07 as "Medium" and A06 as "Hard". Checked against the pack layout: correct. All 20 rows and all tiers match the pack. | pack section 3 and 4 | none |
| IDX-4 | low | Rule 4 of "Rules that apply to every file" says to ask which classes are allowed. Add the Rubrik doc line "libraries are not allowed; use basic thread constructs" as the source. | `00-index.md` rules | One clause. |

## 4. Facts and style (checks 3 and 5)

| Check | Result |
|---|---|
| Prompts vs pack rows A1, A2, A5, A6, A7, A8 | match |
| Prompt of S00 vs Rubrik doc | match, word for word in meaning, and "libraries are not allowed" is quoted |
| LC numbers | 1236 and 1242 come from the pack, 1242 also from the handoff. They are settled. Wording is not |
| 16 sections | every file has them (A05, A06, A07 head their notes "Sources and honesty notes" without a number; others say "17. Sources and notes". Pick one) |
| Comments above code | trailing comments in `A01:334`, `A06:209-215` |
| Titles | A01, A02, A08, S00 use `A01:`; A05, A06, A07 use `A05.`. Pick one |
| Header block | A05, A06, A07 lack the "Family / Source / Difficulty / Tier" line that A01, A02, A08, S00 have |
| Inclusive terms, buzzwords, em-dash chains | none |
| Invented URLs | none. All links point at manifest names (see section 8) |
| Spoken scripts | simple English, short sentences. A08 script repeats the `notify` claim that is wrong (A08-1) |

Interview-quality gaps beyond the findings above: the A05 and A08 answers do not say what happens to a task that is running at shutdown (A05 covers it, A08 does not); A07 has no "what if `getUrls` hangs" code (spoken only, acceptable).

## 5. Coverage matrix (my files)

| Source row or Rubrik topic | File | Status |
|---|---|---|
| Rubrik doc: thread-safe request counter by IP over a window, plus other attributes | S00 | full (exact variant spoken only, S00-2) |
| Rubrik doc: use basic thread constructs, no libraries | all seven | full |
| Pack A1 dependency job scheduler | A01 | full, wrong default meaning (A01-1) |
| Pack A2 dependency graph with retention and expiry | A02 | full, wrong retention model (A02-1) |
| Pack A5 bounded queue + pool, exception, timeout, reclaim follow-ups | A05 | full, reclaim is spoken only (A05-4) |
| Pack practice spec 1 | A05 | full, all tests pass |
| Pack A6 and D1 parking lot, best fit | A06 | full, one bug (A06-1) |
| Pack A7 web crawler 1242 and 1236 | A07 | full, one hang (A07-1) |
| Pack A8 submitWork / blockUntilComplete | A08 | full, two bugs (A08-1, A08-2) |
| Pack Tier 1 item 1 "fail-fast on exception, own thread pool" | A01 | full |
| Pack C9 rate limiter (older senior report) | none | missing (add A19) |
| Public reports: periodic or delayed task scheduler | none | missing (add A19b) |
| Public reports: dynamic "PipelineManager" job submission | A01 follow-up | merged (spoken only) |
| Public hint: restore plan with full, differential and log backups; expire in middle of an incremental chain | A02 | merged (partly), missing as its own question |
| Rubrik doc: OS concepts (scheduling, time-keeping, memory) | not in my files | belongs to lessons and M01 |

## 6. Guess and confirm table

All tags are in the seven files. Lines are in the `.md` file.

| File:line | Claim | Settled by a source? |
|---|---|---|
| S00:45 | An event may stay up to one bucket too long; the interviewer accepts this | No source. The Rubrik doc says nothing. Ask in the round |
| S00:451 | Python `Lock` fairness is not a problem for short sections | No. Could be settled by measuring |
| A01:32 | `finished_jobs` means only newly finished jobs | Partly against it: the public report snippet reads as the cumulative set (A01-1). Not fully settled, the page is 403 |
| A01:41 | About 100,000 jobs is "large scale" | No number in any source. Handoff says only "large-scale requirement" |
| A02:12 | All retention rules in the file | Partly: pack says "retention and expiry"; the 2026 G6 snippet says each backup has end time + retention (A02-1) |
| A02:31 | `add_dependency(a, b)` means a needs b | No source |
| A02:47 | A backup is kept if young or needed by a young one | A secondary page (websitehosting.com, "Backup retention and restore dependencies") echoes "sets still needed for retained recovery points". Weak, but consistent. Not a candidate report |
| A02:631 | Same as A02:12 | Same |
| A05:42 | The interviewer asks for 45 minutes | No. The pack's 45 + 15 is for its own practice spec |
| A05:486 | The OS wakes consumers roughly in turn | No source. Test needed (A05-2 style test for consumers) |
| A05:560 | "Reclaim" means shrinking idle workers | No source. The pack and handoff say "reclaiming threads" only. Ask in the round |
| A07:5, A07:399 | LC 1236 and 1242 wording | Numbers: settled by pack and handoff. Wording: not settled (LeetCode page returned 403) |
| A07:361 | The interviewer only wants "fetch robots.txt once, cache, check" | No source |

Unmarked claims that need a mark: `A02:` "I did not run a lock-free version" is honest and fine; `A06:` "Q9 of handoff" topic list is stated as a lead, fine.

## 7. Add list

| File name (manifest style) | Scope, one line | Source row or topic | Owner |
|---|---|---|---|
| `A19-rate-limiter` | Token bucket and sliding-window limiter per key, thread-safe, with an injected clock | Pack C9 (rate limiter, older senior report); near S00 | SQ-1 |
| `A20-delayed-and-periodic-task-scheduler` | Run a task after a delay and every N seconds, with one timer thread and a heap, no `Timer` class | Public report "Rubrik System coding interview question" (post 1125380) and the task-scheduler phone round (post 1938910), both read through search snippets only. Not in the pack: mark `[GUESS]` on wording | SQ-1 (A08 is the nearest file) |
| `A21-backup-restore-plan-and-expiry-in-chain` | Full, differential and log backups: restore plan with least replay, gap detection, expiring a backup in the middle of an incremental chain, tiered retention | Pack Tier 1 item 1 ("retention and expiry"); public hint from codemia.io practice page (secondary, not a candidate report) | SQ-1 (A02 is the nearest file) |
| Section inside A01: `add_job` (dynamic submit) with code | A coded `add_job` and a "PipelineManager" style test | Public 2024 SSE round 3 snippet (post 6112143) | SQ-1 |
| Section inside A05: idle-worker reclaim, `shutdown(wait=False)` not blocking, worker self-shutdown | Code and tests for the three | Pack A5 follow-ups | SQ-3 |
| Section inside A07: pool-based crawler | 15 lines on the A05 pool | Pack A7 | SQ-3 |
| Section inside S00: exact timestamp variant | Code plus a cross-check test | Rubrik doc sample | SQ-1 |

## 8. Links (check 6)

All link targets in the seven files and the index are manifest names. No typos. Targets not written yet (`E01-debug-barber-shop.md`, `E02-debug-buggy-concurrent-code.md`, `M01-os-and-threading-mcqs.md`) are ignored.

## 9. Index rows the index owner must add or change

| Row | Change |
|---|---|
| A01 | After the rework, add to the Title cell: "(supplied `get_next_jobs`, then in-degree)" so the reader knows both readings are covered |
| A02 | Difficulty cell stays "Hard (2026 variant)"; Title: "Dependency graph with per-backup retention" |
| A08 | Tier cell: keep "not tiered". Practice-order step 2: add "(after the notify fix)" only if the fix is not in yet; remove the note afterwards |
| New: A19 | `A19-rate-limiter`, family "Counters, time windows", difficulty "n/a (pack C9: older senior report)", tier "not tiered", owner SQ-1 |
| New: A20 | `A20-delayed-and-periodic-task-scheduler`, family "Schedulers", difficulty "n/a (public report, not in the pack)", tier "not tiered", owner SQ-1 |
| New: A21 | `A21-backup-restore-plan-and-expiry-in-chain`, family "Schedulers, graphs", difficulty "n/a (secondary source)", tier "not tiered", owner SQ-1 |
| Note under the table | "Pack ids that live in another file: D1 = A06, D3 = A16, D8 = A17" |
| Practice order | Insert A19 after step 7 (S00), A20 after A08 (step 2), A21 after A02 (step 8) |

## 10. What I did not check

I could not open the three LeetCode posts (HTTP 403); their wording comes from search snippets. I did not run A03, A04, A09 to A18 or the other reviewers' files. Timing-sensitive asserts were judged only by 10 passing runs, not by a loaded machine.
