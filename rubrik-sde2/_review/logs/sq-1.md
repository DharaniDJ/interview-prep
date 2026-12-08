# Log: SQ-1 (S00, A01, A02, A08, 00-index)

Date: 2026-12-07. Python 3.12.9. Every script was run with `perl -e 'alarm shift; exec @ARGV' 60 python3 <file>.py` in the scratch dir. The files embed the real output.

## Files written (all under `R/system-coding/example-questions/`)

- `00-index.md`
- `S00-request-counter-by-ip-time-window.md`
- `A01-dependency-job-scheduler.md`
- `A02-dependency-graph-with-retention.md`
- `A08-submit-work-block-until-complete.md`

## Script runs (12 scripts, all PASS)

| Question | Script | Result |
|---|---|---|
| S00 | brute force (list of events) | PASS |
| S00 | per-key time buckets, single-threaded | PASS |
| S00 | lock striping, 8 threads x 5,000 records, 1 and 16 stripes | PASS (40,000 events each; 16 stripes was not faster under the GIL, stated in the file) |
| A01 | brute force | PASS |
| A01 | in-degree graph, single-threaded | PASS |
| A01 | parallel runner: order, parallelism peak, failure, cycle, 30 random DAGs x 200 jobs on 8 workers, thread count | PASS |
| A02 | brute force | PASS |
| A02 | graph + expiry, single-threaded | PASS (the first run found a bug in `expire_backups`, a KeyError when deleting; fixed before writing the file) |
| A02 | one-lock version: 8-thread random edges (acyclic at end), 1-second mixed readers/writers/expirer, thread count | PASS |
| A08 | brute force | PASS |
| A08 | queue + run loop, single-threaded | PASS |
| A08 | Worker: timing, exception, nested submit, 8 producers, submit during wait, close, thread count | PASS |

## Sources read

- Rubrik interview doc (PDF, text extracted with PDFKit): the System coding sample question (S00).
- SDE2 research pack (PDF, extracted): sections 1-4, 8, 11. Difficulty for the A rows was read by extracting text row by row from page 5, because the plain text layout scrambles the difficulty column.
- Handoff (md): grep of the scheduler lines, Lesson 6, Q5, Q6, section A. Its claims are used only as leads. I did not open the LeetCode links it cites.
- 00-ai-rules.md (all).
- OSTEP, downloaded and text-extracted: [threads-cv.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf) (Mesa semantics, always use `while`, broadcast), [threads-bugs.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf) (four deadlock conditions, lock ordering), [threads-locks-usage.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks-usage.pdf) (hash table with a lock per bucket, "more concurrency isn't necessarily faster"), [threads-sema.pdf](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf) (opened, only skimmed for starvation text; not cited for claims). I listed the OSTEP index links with the curl/grep command from the brief. I did not read the other OSTEP chapters.
- No other web pages were fetched.

## Marked guesses in the files

- A01: meaning of `finished_jobs`, and who writes `get_next_jobs` (the pack does not say). "Large scale" taken as about 100,000 jobs.
- A02: the retention rules and edge direction are my reading. The pack gives only the three method names.
- S00: the bucket error tolerance is an assumption to confirm.

## Skipped or not checked

- No LeetCode numbers are printed.
- I did not open the LeetCode reports the handoff links to.
- The 45-minute plans are my own timing, not from a source.
- Lock-fairness claims for Python `Lock` are stated as "no promise", not measured.
- A02: I did not run a lock-free version to show the cycle race happening.
- The links to lesson and question files owned by other authors (for example `../lessons/2-concurrency/05-condition-variables.md`, `A04-reader-writer-lock.md`, `A17-snapshot-map.md`) use manifest names. I did not check that those files exist yet.
- The index links `../../00-start-here.md` (manifest: R/00-start-here).
- I did not run the markdown through a Mermaid renderer.
- Run times in the S00 output vary by run (about 0.1 to 0.2 s).
- No git add, commit or push. No subagents.
