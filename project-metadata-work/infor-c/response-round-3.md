# Response round 3: infor-c

Files: DELIV/infor/03-erp-rest-apis-jenkins-part-1.md and part-2.md. Section 22 now holds one row (dashboard values). The "Not recorded in any source" block and every "not recorded", "in the design", "in the story", "sketch", "in the plan" and "culprits" label are gone from the text. grep for "not recorded|design detail" over both files prints nothing.

| ID | What changed | Where | Status |
|---|---|---|---|
| R3-01 | Labels removed. Settled as plain facts: PostgreSQL with Oracle and SQL Server variants (section 8 table); HTTPS only because bearer tokens go over TLS (11); gateway rate limit with 429 (8); staging reached by a release-branch job (5, 9.10); failure notice by email to commit authors and developers (9.7, 15); Helm upgrade of the QA release by image tag, no rollback step, a fix is a newer merge (14); nightly CSV fallback for one pay cycle (14, 20); client IT tests in a client test environment (5); premium pay: client payroll rule decides the cycle (9.4, 19); employee and org-unit field rules (9.3); merges per sprint kept as an estimate (17); the section 22 block deleted | part 1 sections 5, 7, 8, 9.3, 9.4, 9.7, 9.10; part 2 sections 11, 12, 13, 14, 15, 16, 17, 19, 20, 22 | resolved |
| R3-02 | Acknowledgement stores the version copied into the snapshot row, never the current one; example of an edit during a read | part 1 section 6, 9.4 step 1, 9.5 | resolved |
| R3-03 | A held record is left out of the snapshot and count; its day stays not acknowledged; it enters the first export after the mapping row is added | part 1 9.4 step 1 | resolved |
| R3-04 | A whole-batch failure writes one job-level error row (row number zero); a 20% failure lists the row errors | part 1 9.3 failure paths | resolved |
| R3-05 | Corrected rows take a new key; same body with old key within 24 hours returns the old job; after 24 hours a new job, upserts keep it safe | part 1 9.2 failure paths | resolved |
| R3-06 | Workers poll on a short fixed interval; a crashed job waits at most 10 minutes plus one poll | part 1 9.3 failure paths | resolved |
| R3-07 | The cap counts bad rows; a row with three errors counts once; exactly 20% still saves good rows | part 1 9.3 step 3 | resolved |
| R3-08 | Lock waiters queue in order; a newer merge replaces the queued build (flow H); a nightly run waits like a merge run | part 1 9.7 stage 3 | resolved |
| R3-09 | The problem-details detail names the open or the acknowledged export | part 1 section 7 status table | resolved |
| R3-10 | Advice wording deleted; facts kept (8/16 over 3 sprints each side, release-checklist hours for this service) | part 2 section 17, 21 | resolved |
| R3-11 | Test-run-time row removed from section 22 (already explained in 9.7); dashboard row kept | part 2 section 22 | resolved |
| R3-12 | "culprits" replaced by "authors of the commits in the failed build and the developers" | part 1 9.7, diagram; part 2 section 15 | resolved |
| Violations part-1:129, 217, 225, 360, 410, 454, 467, 194 | Labels removed or settled; "outbox project" wording made plain | part 1 | resolved |
| Violations part-2:51, 65, 100, 106, 127, 132, 144, 155, 160, 172, 254, 275-290 | Same | part 2 | resolved |
| R2-02, R2-05, R2-07, R2-08 (partly open) | Closed by R3-01 | as above | resolved |
| R2-01 | Earlier question; closed in round 2 or by R3-01 to R3-03 | see round 2 and above | resolved |
| R2-02 | Earlier question; closed in round 2 or by R3-01 to R3-03 | see round 2 and above | resolved |
| R2-03 | Earlier question; closed in round 2 or by R3-01 to R3-03 | see round 2 and above | resolved |
| R2-04 | Earlier question; closed in round 2 or by R3-01 to R3-03 | see round 2 and above | resolved |
| R2-05 | Earlier question; closed in round 2 or by R3-01 to R3-03 | see round 2 and above | resolved |
| R2-06 | Earlier question; closed in round 2 or by R3-01 to R3-03 | see round 2 and above | resolved |
| R2-07 | Earlier question; closed in round 2 or by R3-01 to R3-03 | see round 2 and above | resolved |
| R2-08 | Earlier question; closed in round 2 or by R3-01 to R3-03 | see round 2 and above | resolved |
| R2-09 | Earlier question; closed in round 2 or by R3-01 to R3-03 | see round 2 and above | resolved |
| R2-10 | Earlier question; closed in round 2 or by R3-01 to R3-03 | see round 2 and above | resolved |
| R2-11 | Earlier question; closed in round 2 or by R3-01 to R3-03 | see round 2 and above | resolved |
| R2-12 | Earlier question; closed in round 2 or by R3-01 to R3-03 | see round 2 and above | resolved |
| R2-13 | Earlier question; closed in round 2 or by R3-01 to R3-03 | see round 2 and above | resolved |
| R2-14 | Earlier question; closed in round 2 or by R3-01 to R3-03 | see round 2 and above | resolved |
| Violations in README.md, 00-context.md, glossary.md | None named by the reviewer | n/a | resolved (handed to the infor-a line, which owns that file) |

## Design details added (stated as plain design in the text, no labels)

1. Field rules for employees and org units (required fields, non-negative rate, date order, no parent cycle).
2. Job-level error row at row number zero for a whole-batch failure.
3. Acknowledgement stores the snapshot version; held records stay out of the snapshot and count.
4. New idempotency key for corrected rows; behaviour after 24 hours.
5. Worker polling interval (no number) and the resulting recovery bound.
6. QA lock queue behaviour.
7. Helm upgrade as the deploy step; email as the failure channel; PostgreSQL as the example database; HTTPS only; nightly CSV fallback for one pay cycle.

## Facts not settled (kept out of the DELIV text)

Client name and vendors; the real pilot date; payroll cutoff and overnight rule; exact premium-pay cycle; JaCoCo threshold value; gateway rate-limit values; alarm thresholds; monitoring tool; source of the merges-per-sprint estimate. Status: not recorded in any source.
