# Response round 2: infor-c

Files: DELIV/infor/03-erp-rest-apis-jenkins-part-1.md (sections 1 to 9, 53,813 bytes) and part-2.md (sections 10 to 22 and Glossary, 38,775 bytes). The old single file was removed. Section numbers are unchanged. Lint: 0 violations.

| ID | What changed | Where | Status |
|---|---|---|---|
| R2-01 | Day version rule (a day is new or changed when its version is above the last acknowledged version); first export holds every approved day up to the period end; new entity "export snapshot row" (lines copied at creation); events that raise a version listed | part 1, sections 6 and 9.4 step 1 | resolved (added design detail, listed below) |
| R2-02 | One treatment for all ten items: body says "in the design", "in the plan", "in the story" or "the sketch"; section 9 intro lists the items stated as design; section 22 list extended (rate limits existed or not, fallback existed or not, release job to staging, hand-off stayed 1 hour, bank and national ids, deploy type, merges-per-sprint source now stated as an estimate in section 17) | part 1 sections 5, 9 intro, 9.4, 9.7, 9.10, 11, 14, 15, 17, 20, 22 | resolved |
| R2-03 | Check order stated: status first, then counts; four combinations with codes | part 1, 9.4 step 3 | resolved |
| R2-04 | Link to the forecasting daylight-saving fix; timecard tests cover both clock-change days | part 1 section 9.6; part 2 section 13 | resolved |
| R2-05 | Field-rules table by resource; the rest listed as not recorded | part 1 section 9.3; part 2 section 22 | resolved (rest: not recorded in any source) |
| R2-06 | First 6 chunks committed and readable while the job shows running; redo overwrites with the same values | part 1 9.3 failure paths; part 2 section 10 | resolved |
| R2-07 | Batch-group id: saved on the job record, no effect on processing, found by a support query, absent means unlinked | part 1 section 7 | resolved; the support tool is not recorded in any source |
| R2-08 | "Deploy steps (QA)" list; no rollback step in the pipeline, newer merge deploys on top | part 2 section 14; section 22 | resolved; manual rollback not recorded in any source |
| R2-09 | Column renamed "Risk"; each risk written as a general hazard | part 2 section 10 table | resolved |
| R2-10 | Removed rows 3 to 5 of section 22 (window, regression share, rows); their facts moved to section 17 text; coverage-map label fixed to "Scope of the numbers" | part 2 sections 17 and 22; coverage-map.md | resolved |
| R2-11 | 140 x 0.85 = 120 s, 40 x 3 = 120 s, total 240 s = 4 minutes | part 1 section 9.7 | resolved |
| R2-12 | Late premium paid with the cycle of the next export; client rule not recorded | part 1 section 9.4 | resolved |
| R2-13 | Added the planned release of the other team and the written follow-up | part 2 section 18 | resolved |
| R2-14 | Job status returns total row count only; error total comes from the error list | part 1 section 7 | resolved |
| V2-01 | Removed the architect and tech lead users row | part 1 section 4 | resolved |
| V2-02 | "The contract was agreed with client IT and written as an OpenAPI draft" | part 1 section 7 | resolved |
| V2-03 | "REST with JSON" with no decider | part 2 section 18 | resolved |
| V2-04 | Influencing remark replaced by a plain reason | part 2 section 18 | resolved |
| V2-05 | Pipeline-growth and concern sentences rewritten as design facts | part 2 section 18 | resolved |
| V2-06 | Removed the career timeline row | part 2 section 20 | resolved |
| V2-07 | Removed the two non-disagreement rows (and the window row) | part 2 section 22 | resolved |
| V2-08 | Same as R2-09 | part 2 section 10 | resolved |
| V2-09 | File split after section 9 | DELIV/infor | resolved |
| R1-01 | Closed by R2-09 | part 2 section 10 | resolved |
| R1-04 | Closed by R2-02 | see R2-02 | resolved |
| R1-06 | Personal-story and influencing sentences removed | part 2 section 18 | resolved |
| R1-19 | Closed by R2-10 | part 2 section 22 | resolved |
| R1-02 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-03 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-05 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-07 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-08 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-09 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-10 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-11 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-12 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-13 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-14 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-15 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-16 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-17 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-18 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-20 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-21 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |
| R1-22 | Already resolved in round 1; no change | see review-round-2 earlier-question table | resolved |

## Design details added beyond the prep

1. Day version, change marker and first-export rule (R2-01), and the export snapshot row entity.
2. Field-rules table: the batch worker applies the single-PUT rules per row (R2-05).
3. Batch-group id stored on the job record and found by a support query (R2-07).
4. Deploy steps list and "no rollback step" (R2-08), taken from the pipeline stages in the prep.
5. Check order for acknowledgement (R2-03), taken from the codes in the prep.

## Counts

resolved 14 questions, 9 violations and 22 earlier items; not recorded in any source 0 as a whole item (parts of R2-05, R2-07, R2-08 are listed in section 22); disagree 0.
