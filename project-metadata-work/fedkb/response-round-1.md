# Response round 1: fedkb

Files: 00 = 00-context.md, 01 = 01-ingestion-pipeline.md, 02 = 02-self-service-portal.md, G = glossary.md. Live code was read (read-only) for the synchronizer, the table update code and Parker's retrieval service. The request path for the change history was the research store.

## Open questions

| ID | What changed | Where | Status |
|---|---|---|---|
| R1-01 | Four APIs everywhere. Change history says a check API was added in May 2026; the live service model, routes and website list four. Why it is absent is not in any source. | 01 s5, s7, s22; 02 s22 | resolved (the reason for its absence: not recorded in any source) |
| R1-02 | Added the state table of the ingestion status (value, writer, trigger, label). The code confirms the values pending, synced, error, deleting, deleted; no code writes "processing". | 01 s6, s22; 02 s9.5, s22 | resolved |
| R1-03 | Said what is and is not recorded: no run counts; a pass state counts as success; the two counts measure different things; 78.5% working not recorded. | 01 s17 | not recorded in any source (run counts and the 78.5% arithmetic); definition resolved |
| R1-04 | Added the freshness rule. | 01 s9.3a | resolved |
| R1-05 | Added the incident entry (date, what broke, cause, fix, result), normal latency math (300 / 2.5 = 120 ms), the delivery change (date, gate, test scope). Replay method and how the test-discovery bug showed are not recorded. | 01 s14, s15, s16, s20 | resolved (replay method and discovery symptom: not recorded in any source) |
| R1-06 | Showed the math: 900 / 75 = 12 batches = 120 documents upper bound; about 100 is a margin, not separately measured. | 01 s9.1, s12 | resolved |
| R1-07 | Added a retention and protection table for every store. TTL, point-in-time recovery, the old-version rule and processed-copy removal after delete are not recorded. | 01 s6 | not recorded in any source (TTL, recovery, old-version rule, processed-copy removal) |
| R1-08 | Described the 14-day expiry effects from the recorded logic. Whether the notification covers expiry events is not recorded. | 01 s6, s10 | not recorded in any source (whether the notification covers expiry events); the effects are described |
| R1-09 | The live update code requires the row to exist, so a failed condition means the row was missing. A race does not cause it. Likely source: bucket-synced files, whose status write targets a row that is never created. Not proven against the count. | 01 s16, s22 | resolved (cause match to 14,509 not proven) |
| R1-10 | Added the onboarding flow with who does each step; not measured how many teams worked alone. | 01 s9.3a | resolved |
| R1-11 | Added trigger, guardrail step, citation rule, empty-result behavior. Filter callers, prompt size and citation format are not recorded. | 01 s9.5 | not recorded in any source (callers, chunk and token counts in the prompt and citation format) |
| R1-12 | Explained the three counts, where each comes from, and candidate causes that fit the numbers. | 01 s17, s22 | resolved (the exact cause of the gap is not proven) |
| R1-13 | Gave the derived Oct 9 event count (about 164,000), noted it does not match the 189,775 re-copied objects, and wrote the October 9 repair as one story. | 01 s16, s17 | resolved (the two figures are not reconciled in any source) |
| R1-14 | Replaced the ownership sentence with roles; team size and the split of the 50 days are not recorded. | 00 s4 | not recorded in any source (team size, split of the estimate) |
| R1-15 | Added example rows and messages. Values are illustrative. | 01 s6 | resolved |
| R1-16 | Added the metadata file structure and the clash rule (team values win, including source type and document type). Attribute limits point to public documentation. | 01 s6, G | resolved |
| R1-17 | Added a row per Lambda. Preprocessor and ingestion manager memory and timeout are not recorded. | 01 s8 | not recorded in any source (those two Lambdas' settings) |
| R1-18 | Described overlapping runs and why a duplicate copy is harmless. Not tested. | 01 s9.3 | resolved (behavior not tested) |
| R1-19 | Added input, output and rule for both decision steps and the end states. | 01 s9.1 | resolved |
| R1-20 | Described the manager's input, validation, strategy choice and output in words. | 01 s9.1 | resolved |
| R1-21 | Added stages, gates and the shared shipping of infrastructure and code. In-flight run behavior and rollback steps are not recorded. | 01 s14 | not recorded in any source (in-flight runs, rollback steps) |
| R1-22 | Added the test date and coverage rules. Test steps, pass rule and timeout are not recorded. | 01 s13 | not recorded in any source (test steps, actual coverage) |
| R1-23 | Added what is not recorded: share, ramp, current state, switch-off. | 01 s14 | not recorded in any source |
| R1-24 | Region is sent and stored; the get API does not copy it back, so the column most likely shows a dash. | 01 s9.3; 02 s6 | resolved (the dash is inferred from the code, not observed) |
| R1-25 | Added a page-by-page table. Columns, default sort, empty and loading states and field lengths are not recorded. | 02 s5 | not recorded in any source (columns on the dashboard, sort order, empty states, length limits) |
| R1-26 | Added role to allowed actions in words. Network-level callers of the update API are not recorded. | 01 s11 | not recorded in any source (network-level access) |
| R1-27 | Stated the access path through the owning team's permission group and the 15-minute delay. The request process is not recorded. | 01 s11; 02 s11 | not recorded in any source (request process) |
| R1-28 | Added the proof of concept scope and result. Results for the other two options are not recorded as a test. | 01 s18, s20 | resolved (results for the other options not recorded) |
| R1-29 | Gave a date or range for every incident row. Merge date is October 7 in the code review record; October 6 listed in s22. Empty-tag guard merged October 21. | 01 s16, s20, s22; 00 s7 | resolved |
| R1-30 | Described the October 9 repair. Where the orphan and Kendra-format files are now is not recorded. | 01 s16 | not recorded in any source (location of the old files, repair count) |
| R1-31 | Wrote the proposal's parameters as "not specified" and said no quota request is recorded. | 01 s16 | not recorded in any source |
| R1-32 | Said the limits are in Bedrock's public documentation and linked the quotas page. Values are not recorded here. | 01 s12; G | resolved (values not recorded here) |
| R1-33 | Said what is missing: calls per API, higher percentiles, normal backend latency for these APIs. | 01 s12 | not recorded in any source |
| R1-34 | Added the path to Parker's handler and a note that retrieval share of answers is not measured. Tool details beyond retrieval are not recorded. | 00 s2; 01 s9.5 | not recorded in any source (share of answers using federated documents, not measured) |
| R1-35 | Stated that the other buckets' counts and the definition of an active team are not measured. | 01 s12 | not recorded in any source |
| R1-36 | Added the P1 and unprioritised counts and recorded themes. Their status and per-theme counts are not recorded. | 02 s16; 01 s13 | not recorded in any source (P1 status, theme counts) |
| R1-37 | Added 12 terms and 10 public links (links checked to resolve). | G | resolved |
| R1-38 | Said the 143,263 figure has no recorded window or method. | 01 s17 | not recorded in any source |
| R1-39 | Gave the stated reason (evaluation model cost) and listed what was not assessed. | 01 s12, s18 | resolved (daily-run cost not assessed in any source) |
| R1-40 | Added a manual recovery table by row status. | 01 s10 | resolved |

## Rule violations

| ID | What changed | Where | Status |
|---|---|---|---|
| V-01 | Reworded to a neutral two-count row | 01 s22 | resolved |
| V-02 | Reworded without naming a change log as the only source of the claim | 01 s22 | resolved |
| V-03 | Removed source notes | 01 s7 | resolved |
| V-04 | Replaced bullet-wording rows with neutral rows | 01 s22 | resolved |
| V-05 | Replaced with the permission facts | 02 s11 | resolved |
| V-06 | Rewrote the lesson as a project lesson | 02 s21 | resolved |
| V-07 | Reworded rows, no source notes | 02 s22 | resolved |
| V-08 | Removed the note | 02 s16 | resolved |
| V-09 | Rewrote the section as facts | 01 s17 | resolved |
| V-10 | Rewrote as a plain fact | 01 s4 | resolved |
| V-11 | Replaced key paths with words | 01 s5; 02 s9.2 | resolved |
| V-12 | Replaced folder names with "upload folder", "manifest folder", "ETag-map folder" | 01 s6, s9.1; 02 s9.2 | resolved |
| V-13 | "Knowledge base APIs" | 02 s20 | resolved |
| V-14 | Replaced ownership text with roles | 00 s4 | resolved |
| V-15 | First use reads "Parker, the AI assistant" | 02 s1 | resolved |
| V-16 | Removed the design-document remark | 00 s4 | resolved |
| V-17 | Rewrote lesson 5 as a project lesson | 01 s21 | resolved |

## Consistency findings

| ID | What changed | Where | Status |
|---|---|---|---|
| C-01 | Four APIs everywhere | 01 s5, s7; 02 s7 | resolved |
| C-02 | Region stored and sent, not shown back; timeline consistent | 01 s9.3; 02 s6, s20 | resolved |
| C-03 | State table and section 22 row for the labels | 01 s6, s22; 02 s9.5 | resolved |
| C-04 | October 7 used, October 6 in s22 | 01 s16, s20, s22; 00 s7 | resolved |
| C-05 | Arithmetic shown, bound 120, about 100 in practice | 01 s9.1, s12 | resolved |

## Design details added

Not applicable (Amazon line). Facts added come from live code (synchronizer status writes, the row-exists condition, Parker's retrieval and guardrail handling), the code review records (dates, alarm and deployment changes) and the research store. Derived values with math shown: 120 ms normal latency, 120 documents per run bound, about 164,000 events on October 9.
