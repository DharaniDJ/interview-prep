# Response round 3: fedkb

Short names: 01-1/01-2 = ingestion pipeline part 1/2, 02 = portal, 00 = context, G = glossary.

| ID | What changed | Where | Status |
|---|---|---|---|
| R3-01 | Normalization now runs only for a follow-up turn (conversation id present and more than one message); input is the message plus recent history; first turn uses the raw message. Retrieval still runs every turn. | 01-1 s9.5 intro and step 0; 00 s2 | resolved (live code wins, per the reviewer's read of the handler) |
| R3-02 | Step 8 states the empty context tag and the general prompt rules (say information is not enough, define acronyms only from context) | 01-1 s9.5 step 8 | resolved |
| R3-03 | Metadata file limit stated as 10 KB; public S3 data source page added to references | 01-1 s3, 01-2 s12, G | resolved |
| R3-04 | Override sentence replaced with the two time-window blockers on the prod stage | 01-2 s14 | resolved |
| R3-05 | Throttling row now says 10 concurrent calls plus a rate limit | G | resolved |
| R3-06 | S3 stated as lower priority (phase 2 spike) in the design, then main path; decision row updated | 01-1 s4, 01-2 s18 | resolved (reason for the priority change is not recorded in any source; the dates are given) |
| R3-07 | Timeline row says estimate 50 developer-days and no committed target date is held; coverage row fixed | 01-2 s20; coverage-map L4 | not recorded in any source (target date; the owner can settle) |
| R3-08 | "must cover a different window" inference dropped; 41% window stated as unknown | 01-2 s17 | not recorded in any source (needs workflow execution metrics for Jul 30 to Oct 28 with a daily split) |
| R3-09 | Sentence says the 98,101 (Oct 9) and 100,731 (later Monday listing) are different days, with new uploads between | 01-2 s12 | resolved in part; whether it is the same bucket needs the per-bucket sync log lines (not recorded in any source) |
| R3-10 | Date changed to April 2026 (research overview, tied to the bug bash) | 01-2 s16 | resolved |
| R3-11 | Mechanism stated as fact: status write needs an existing row; ingestion creates document rows for manual uploads only | 01-2 s16 | resolved; the measured split of the 14,509 by source needs a log query (not recorded in any source) |
| R3-12 | No DELIV change | - | not recorded in any source: 143,263 window query, flag ramp and second flag state, per-API counts with P90/P99, other buckets' counts and active-team definition, Oct 9 event count, workflow run counts, split of 14,509. Would be settled by: workflow and service metrics, Parker response metrics, sync log lines, listener metric, experiment console (read-only) |
| V3-01 | "Parker, the AI assistant" at first use | 00 s2 heading, G row, 01-2 first use | resolved |
| V3-02 | Grading sentences removed or reworded to neutral facts in section 22 and 17/18 | 01-2 s17, s18, s22; 02 s22 | resolved |
| V3-03 | "capabilities API" replaced by plain words | 01-2 s11, s14, s16 | resolved |
| V3-04 | T1/C tags replaced by treatment and control group | 01-1, 01-2, 02, G | resolved |
| V3-05 | Source notes replaced by facts and generic words | 01-2 s16, s17, s22 | resolved |
| V3-06 | February 2026 row moved to date order | 01-2 s20 | resolved |
| C3-01 | Same as R3-05 | G | resolved |
| C3-02 | Same as R3-08 | 01-2 s17 | not recorded in any source (see R3-08) |
| C3-03 | Same as R3-10 | 01-2 s16 | resolved |

Design details added: none (Amazon line; all from sources named by the reviewer). Skipped: none.
Lint: 0 violations. Label grep over DELIV: no output.

## Earlier items (carried from the review table)

| ID | What changed | Where | Status |
|---|---|---|---|
| R2-01 | no further change | see round 2 response | resolved |
| R2-02 | no further change | see round 2 response | resolved |
| R2-03 | no further change | see round 2 response | resolved |
| R2-04 | no further change | see round 2 response | resolved, see R3-01 |
| R2-05 | no further change | see round 2 response | resolved, see R3-02 |
| R2-06 | no further change | see round 2 response | resolved |
| R2-07 | no further change | see round 2 response | resolved |
| R2-08 | no further change | see round 2 response | resolved |
| R2-09 | no further change | see round 2 response | not recorded in any source: whether the orphan cleanup ran and the extra 42,621 objects (needs the repair run logs) |
| R2-10 | no further change | see round 2 response | resolved, see R3-03 |
| R2-11 | no further change | see round 2 response | not recorded in any source: needs live metrics or logs, see R3-08 |
| R2-12 | no further change | see round 2 response | resolved |
| R2-13 | no further change | see round 2 response | resolved |
| R2-14 | no further change | see round 2 response | resolved |
| R2-15 | no further change | see round 2 response | resolved |
| R2-16 | no further change | see round 2 response | resolved |
| R2-17 | no further change | see round 2 response | resolved |
| R2-18 | no further change | see round 2 response | resolved |
| R2-19 | no further change | see round 2 response | not recorded in any source: needs live metrics or logs, see R3-12 |
| R2-20 | no further change | see round 2 response | not recorded in any source: needs live metrics or logs, see R3-12 |
| R2-21 | no further change | see round 2 response | not recorded in any source: needs live metrics or logs, see R3-12 |
| R2-22 | no further change | see round 2 response | not recorded in any source: needs live metrics or logs, see R3-12 |
| R2-23 | no further change | see round 2 response | resolved |
| R2-24 | no further change | see round 2 response | not recorded in any source: needs live metrics or logs, see R3-11 |
| R2-25 | no further change | see round 2 response | resolved |
| R2-26 | no further change | see round 2 response | resolved |
| R2-27 | no further change | see round 2 response | resolved |
| R2-28 | no further change | see round 2 response | resolved |
| R2-29 | no further change | see round 2 response | resolved |
| R2-30 | no further change | see round 2 response | resolved |
| R2-31 | no further change | see round 2 response | not recorded in any source: needs live metrics or logs, see R3-12 |
| V2-01 | no further change | - | resolved |
| V2-02 | no further change | - | resolved |
| C2-03 | no further change | - | resolved |
| C2-04 | no further change | - | resolved |
| C2-05 | no further change | - | resolved |
| C2-01 | see R3-01 | 01-1 s9.5, 00 s2 | resolved |
| C2-02 | see R3-05 | G | resolved |
