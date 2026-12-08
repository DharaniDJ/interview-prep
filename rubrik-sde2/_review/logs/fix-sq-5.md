# fix-sq-5 log

Files (all in `system-coding/example-questions/`): E01-debug-barber-shop.md, E02-debug-buggy-concurrent-code.md, E03-debug-deadlock-two-locks.md (new), M01-os-and-threading-mcqs.md. No git, no subagents, no index files edited.

Method: each drill program is made from one template with a flag per bug. For every bug I ran a one-bug program (all other bugs fixed), 10 runs, `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`. "Fires" in the docs is that count. Fix ladders are also 10 runs per step. Exit code -14 in my driver = alarm kill (142 in a shell).

## Findings from review-rv-5.md

| Finding | Result |
|---|---|
| E01 #1 (high) bug 2 never fires | Fixed. `arrive` uses `notify_all` in the buggy code, fixed keeps `notify`. Bug 2 fires 10 of 10 (IndexError traceback; the run can still end OK because other barbers carry on, doc says so). |
| E01 #2 (medium) `failed` also unlocked | Fixed. Bug 4 now covers both counters. `failed` cannot race with one failing customer: doc says so, marked as not shown to fire. |
| E01 #3 (medium) bug 4 fires 1 in 12 | Fixed. Sleep 0.001 in the read-write, third barber. Fires 9 of 10 (one run did not overlap). |
| E01 #4 (low) 161 lines vs 170-180 | Fixed in text. Buggy 164 lines, fixed 168. Stated against the pack's 170-180. |
| E01 #5 (low) faulthandler in Say script | Fixed. |
| E02 #1 (high) bug 4 unreachable | Fixed by making it real: added `drain()` as a third waiter on one condition, plus test `check_drain`. Fires 10 of 10. Doc explains the old flaw. Deviation: `shutdown` does not call `drain()` (that would hide bug 5); the test calls it. |
| E02 #2 (high) bug 6 latent | Fixed. Test no longer joins threads; it asserts no worker alive right after `shutdown()`. Fires 10 of 10. |
| E02 #3 (medium) bug 3 fires 1 in 6 | Fixed. `time.sleep(0.001)` between the two locks in both methods. Fires 10 of 10. |
| E02 #4 (low) line numbers | Recomputed from the new code by script. |
| M01 #1 (medium) Q19 | Fixed. I measured: plain `box.n += 1` lost 0 updates in 5 rounds of 300,000 per thread (CPython 3.12.9); read-call-write lost updates in 5 of 5. Reason text says so honestly. New script `incr.py`. |
| M01 #2 (medium) Q27 | Fixed. Q27a (hold-and-wait, all locks at once) and Q27b (trylock, back off, no preemption), checked against the OSTEP threads-bugs text. Later numbers unchanged. |
| M01 #3 (low) pick-10 | Added, marked [GUESS]. |
| M01 #4 (low) Q32 wording | Fixed. |
| M01 #5 (low) Q5 | Fixed ("and its own registers"). |
| M01 gaps and add list (3 SQ-5 rows) | Done. Q41-Q45 time-keeping, Q46-Q49 heap/stack/caches, linked to lessons 07, 15, 16 (all exist). Q47 and Q48 are checked by `check2.py` (RecursionError, 4096 vs 65,536 cache misses). Total: 49 numbered questions, Q27 has two parts. |
| E03 new file | Written. 80-line buggy program, pure lock-order deadlock, faulthandler dump read line by line, fix by lock order, wrong-fix test (remove the sleep). Same sections as E01/E02, links to both. |

Skipped: none of the high, medium or low items for my files. Not changed: the answers of Q1-Q40 other than the ones above.

Answer-key note: new questions use mixed answer letters (B C B A B; B C A D).

## Run results (10 runs each, alarm 60)

E01 (buggy 164 lines, fixed 168 lines):

| Program | Result |
|---|---|
| buggy | 0 of 10 OK; 10 of 10 "customers still waiting" |
| fixed | 10 of 10 OK |
| only bug 1 | 10 of 10 fire (ValueError + stuck) |
| only bug 2 | 10 of 10 IndexError (runs still end OK) |
| only bug 3 | 10 of 10 fire |
| only bug 4 | 9 of 10 fire |
| only bug 5, only bug 6 | 10 of 10 hang each |
| only bug 7 | 10 of 10 thread left over |
| fix ladder 1; 1-2; 1-3; 1-4; 1-5; 1-6 | in the doc, 10 runs each |

E02 (buggy 224 lines, fixed 232 lines):

| Program | Result |
|---|---|
| buggy | 0 of 10 OK; 10 of 10 "producers stuck in submit" |
| fixed | 10 of 10 OK |
| only bug 1, 2, 3, 4, 5, 6 | each 10 of 10 fire |
| ladder (fix 3, 2, 1, 6, 5, 4) | each step 10 of 10 shows the next failure |
| py_compile demo | SyntaxError caught; typo `err` passes py_compile and fails at run |

E03 (buggy 80 lines, fixed 83 lines): buggy 10 of 10 hit the 3 s faulthandler dump (exit 1), no OK; no-sleep variant 10 of 10 OK (shown as "hides it, not a fix"); fixed 10 of 10 OK.

M01 scripts: check.py 10 of 10 pass; check2.py 10 of 10; incr.py 10 of 10. Break tried: `check2.py` also runs the restarting-timeout version, which took 0.81 s against a 0.35 s limit (asserted); `incr.py` asserts the read-call-write version loses updates.

## Link check
Every `.md` link in E01, E02, E03 and M01 resolves to a file on disk (script check, 0 missing).

## Not checked
macOS only, not Linux. The 125 ms NTP step number (Q43) is quoted from lesson 07; I did not re-open RFC 5905. E01 bug 4 `failed` race not shown to fire. Index rows (M01 count 49, E01 line count, new E03 row) are left to the index owner.
