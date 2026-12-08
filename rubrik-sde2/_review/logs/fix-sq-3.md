# Fix log: SQ-3 (A05, A06, A07, A14, A15), round 2 reviews RV-4a and RV-4b

Files changed (only these): `system-coding/example-questions/` A05, A06, A07, A14, A15. No index edited. No git. No subagents.
Read in full: review-rv-4a.md, review-rv-4b.md (the parts for my files).

## Findings

| ID | Sev | What I did |
|---|---|---|
| A05-1 | med | Fixed. `shutdown(wait=False)` no longer joins; test 9 asserts it returns in under 0.2 s while a task runs, then a later `shutdown()` joins. |
| A05-2 | med | Fixed. Test 12 (5 producers, arrival order) and test 13 (timed-out producer leaves the line). |
| A05-3 | med | Fixed. Tests 14 (child task in 1-thread pool times out) and 15 (`shutdown()` from a worker, current thread skipped in join). Third case (full queue plus nested submit) is a spoken answer only, no test. |
| A05-4 | med | Fixed. `ThreadPool(min_workers, idle_timeout)`; test 16: 4 idle workers shrink to 1. The meaning of "reclaim" stays `[GUESS]` and is said so. |
| A05-5 | low | Fixed (one paragraph in section 9). |
| A05-6 | low | Fixed. Test 9 waits on a started marker, not `sleep(0.05)`. |
| A05-7 | low | Fixed. 45-minute line reworded. |
| A06-1 | high | Fixed. Duplicate-id check is inside the wait loop. New test: two waiters with one id give one `ok` and one `ValueError`, invariant holds. |
| A06-2 | med | Fixed with code. `fair=True` ticket line; test shows unfair truck starves (`{'car': 0, 'truck': None}`) and fair truck wins (`{'truck': 0, 'car': None}`). |
| A06-3 | low | Fixed. Worker errors collected; `is_alive()` assert after join. |
| A06-4 | low | Fixed. Trailing comments moved above the line. |
| A07-1 | high | Fixed. `hostname` returns `""` for links without `//`; those links are skipped; bookkeeping in try/finally. New test with `mailto:` and `javascript:` links. |
| A07-2 | med | Fixed. First error kept. Test with two failing fetches checks the first is raised. |
| A07-3 | low | Fixed. Text now says numbers settled (pack and handoff), wording `[GUESS]`. |
| A07-4 | low | No action (review says none). |
| A07-5 | med | Fixed. `PoolCrawler` (shared job queue, pending counter) with a test. It is a small version of the A05 idea, not an import (scripts are self-contained). It does not stop early on an error; said in the file. |
| A14-1 | med | Fixed. `is_alive()` assert after joins. |
| A14-2 | med | Fixed. `BlockingStack` with `pop_wait(timeout)`, test, and the spoken "do not change the API mid-round" answer. |
| A14-3 | low | Fixed. `push(None)` raises `ValueError` on all stacks, tested. |
| A14-4 | low | Skipped on purpose. Hazard pointers: no source opened, marker kept. |
| A14-5 | low | Fixed. Trailing comments moved. |
| A15-1 | med | Fixed. Section 3 asks what "constraints" means; `book(user, seat)` plain reading with a test. |
| A15-2 | med | Fixed. `max_user_held`, `max_total_held`; tested with the fake clock. |
| A15-3 | med | Fixed. Idempotent confirm (same user, same hold id); other user refused; tested. |
| A15-4 | low | Fixed. About 30 percent of buyers wait past the hold; test asserts the expiry path ran. |
| A15-5 | low | Fixed. Non-int seats raise `BookingError`; tested. |
| Style (4a section 4) | low | Titles now `# A05: ...`; header line "Family / Source / Difficulty / Tier" added; sources section numbered 17. Trailing comments: none left in my code blocks (checked by script). |
| Difficulty cells for A14, A15 | low | Marked `[CONFIRM against the PDF page]` in the file header (4b). Not edited in the index. |
| A19-concurrent-linked-list-hand-over-hand | n/a | Skipped as instructed. |
| `[GUESS]` swaps | n/a | None swapped: no review named a source I could open and read. The LC 1236/1242 numbers are marked settled by the pack and the handoff, which I had already opened. Kept: wording of the LeetCode statement, A15 hold rules, "reclaim" meaning, hazard pointers, consumer wake order. |

## Runs (python 3.12.9, `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py`, 10 times each)

| Script | Passes |
|---|---|
| a05_single | 10/10 |
| a05_pool | 10/10 |
| a06_parking | 10/10 |
| a07_crawler | 10/10 |
| a14_atomic_stack | 10/10 |
| a15_ticket_booking | 10/10 |

The "Test run" blocks in the files are the output of run 1 of these 10. Scripts live in the scratch dir `$KIROCREW_SCRATCH/x/code`.

## Link check

Every `.md` link in the five files was resolved against the disk by script: 0 missing (index, A01, A08, A10, A18, lesson files and the algorithm lesson 17 all exist now). No URLs were added; the only external links are the two OSTEP PDFs already opened in round 1. Em-dash and buzzword grep: 0 hits.

## Not done or not checked

- The "full queue plus nested submit" case in A05 has no test (spoken answer only).
- Timing tests use sleeps (0.05 to 0.5 s). They passed 10 of 10 here; on a very slow or loaded machine they could flake.
- The fair mode in A06 makes non-waiting `park` return `None` while others wait in line; stated in the code comment, not tested separately.
