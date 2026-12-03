# Response round 2: fedkb

Files: 00 = 00-context.md, 01-1 = 01-ingestion-pipeline-part-1.md (sections 1 to 9), 01-2 = 01-ingestion-pipeline-part-2.md (sections 10 to 22), 02 = 02-self-service-portal.md, G = glossary.md. 01 grew past 80 KB (89 KB), so it was split at section 10 and the unsplit file was removed; README.md and coverage-map.md name the parts.

Sources read this round, read-only: the ingestion infrastructure package (lambda construct, listener, ingestion, sync, preprocessor, manager and synchronizer stacks, bucket stack, table construct and stack, pipeline stages, workflow stack); a code search of the ingestion Lambda package for delete calls (sync delete loop, preprocessor delete step); the research store (design doc task table, access-control design, the metadata-repair analysis, the bug-bash test-case list); public AWS pages (ingest-documents quota, file size, S3 event types). Facts for R2-04, R2-05, R2-08, R2-14, R2-17, R2-23 and R2-25 come from the reviewer's reading of the Parker code, the service infrastructure package, the code-review records and the bug table; those sources were not re-read here. Nothing from AWS accounts was read (no calls, no sign-in).

Design details added: none (Amazon line).

## Open questions

| ID | What changed | Where | Status |
|---|---|---|---|
| R2-01 | Added a per-Lambda table (runtime, memory, timeout, provisioned concurrency, trigger). Read from the stacks: manager 30 s 1024 MB, preprocessor 900 s 1024 MB, synchronizer 900 s 1024 MB, all with a "latest" alias (5 provisioned, scaling 2 to 20 at 50%). The ingestion Lambda (120 s, 1024 MB) and the listener (30 s, 512 MB) have no scaling flag. The bucket sync Lambda is 900 s and 2048 MB. Reworded the cold-start row. | 01-1 s5, s8; 01-2 s12 | resolved |
| R2-02 | Replaced each "not recorded" in the retention table: on-demand billing, point-in-time recovery on, no time-to-live, the asset-type index (replicated in beta), the stream on the knowledge base table (no consumer found), the raw bucket rule, the processed bucket with no lifecycle rule. Status-drift row now names the existing stream. | 01-1 s6; 01-2 s16 | resolved |
| R2-03 | Stated that the bucket sends only created and removed events, so an expiry raises no event and nothing downstream follows. Added the public S3 event types page to G. | 01-1 s6; G | resolved |
| R2-04 | Rewrote the retrieval trigger (retrieval runs on every question, before the generation loop). Added step 0, query normalization (small fast Amazon model; input the incoming message, output the search query). Failure behavior of the normalization step was not part of what the reviewer reported. | 01-1 s9.5; 00 s2 | resolved |
| R2-05 | Added the filter caller (the "Ask Parker" button on a failed launch task sets "runbooks"), 10 retrieved and 4 used, prompt assembly, last 3 turns, 1000-token cap, temperature 0.5, guardrail effect on source cards and the source card fields. The wording of the prompt for an empty context was not read. | 01-1 s9.5 | not recorded in any source (what the prompt says when the context is empty; the review did not read it and no source read here holds it) |
| R2-06 | Replaced the pipeline row with a stage table: version-set approval; beta with three integration-test approvals then a 0% runtime-coverage check; prod with a bake-time value of 1 and two inbound time-window blockers; regions. The unit of the bake time is not in the config. | 01-2 s14 | resolved |
| R2-07 | Added the seven steps of the upload test, the pass rule, the wait budget (about 90 s plus 90 s), run frequency and the absence of a prod test. | 01-2 s13 | resolved |
| R2-08 | Added the three invoking roles, IAM authorization, the broad managed policies and why the header alias is trusted. | 01-2 s11 | resolved |
| R2-09 | Added the October 9 two-pass repair as one incident row (canary 20 entries, pass 1 98,101 objects in 22 minutes, the 49,224 / 24,658 / 24,569 split and the ordering race, pass 2 with 49,053 documents). Explained 98,101 = 49,053 documents + 49,048 metadata files. 98,101 + 49,053 = 147,154, so 189,775 is higher by 42,621; that remainder is stated as unexplained. The analysis lists deleting the 50,546 orphans as its last step and does not say it ran. | 01-2 s16, s17, s22 | not recorded in any source (what the other 42,621 re-copied objects are; whether the orphan cleanup ran) |
| R2-10 | Rewrote the constraint: API up to 25 documents per call (10 in the console), pipeline batch 10, cap of 10 concurrent calls per account and Region, 50 MB file limit, small metadata-file limit. Added two public pages to G and a row in s22. | 01-1 s3, s7; 01-2 s22; G | resolved |
| R2-11 | Named where the run counts live (the workflow's execution metrics and the synchronizer's invocation and error metrics). The counts need AWS credentials and were not read. | 01-2 s17 | not recorded in any source (workflow run counts for July 30 to October 28; they need the state machine metrics) |
| R2-12 | Added the worst-case duration: no execution timeout; 6 attempts with waits of 5, 10, 20, 40, 80 s (155 s) and 900 s per attempt, so 5,555 s per task, about 1.5 hours, about 3 hours for both. | 01-1 s9.1 | resolved |
| R2-13 | Kept "not specified" and put the existing retry numbers (6 attempts, 5 s, factor 2) and the cap of 10 beside it. | 01-2 s16 | resolved |
| R2-14 | Added the threshold source (about 30 days of data, about 4.4 million requests, P90 about 120 ms), the replay (27 days, 0 alarms), the discovery cause (class in a sub-package, selector on the parent, fixed February 13, 2026) and that the alarms cover the capabilities API. | 01-2 s14, s15 | resolved |
| R2-15 | Stated the check was never built: the May 2026 commit message names it, the change has no such class, no later commit removes it, no code of that name exists. | 01-1 s7; 01-2 s22; 02 s22 | resolved |
| R2-16 | Replaced "most likely" with the fact: the get API does not return the region, so the column always shows a dash. | 01-1 s9.3; 02 s6, s19 | resolved |
| R2-17 | Added status counts (P1: 4 fixed with the four items named, 9 without status, two notes; 4 unprioritised duplicates, 3 fixed), a theme table, and the test-case areas. Per-theme counts are not given. | 02 s16, s13; 01-2 s13 | resolved |
| R2-18 | Added the split of the 50 days (3, 10, 5, 12, 3, 2, 5, 10) and the bug-bash and review facts. The estimate's team size is not in the design. | 00 s4 | resolved |
| R2-19 | Said the per-API metrics exist under fixed names and can give counts and P90 or P99. The values need credentials and were not read. | 01-2 s12 | not recorded in any source (per-API calls, P90 and P99; they need the service metrics) |
| R2-20 | Said the sync logs one line per bucket per run, so other buckets' counts can be read there. The values need credentials. | 01-2 s12 | not recorded in any source (other buckets' file counts and the definition of an active team; they need the sync logs) |
| R2-21 | Said what the 143,263 figure counts (all Parker responses, 95.4% from the launch-summary card). Its window and query need Parker's metrics. | 01-2 s17 | not recorded in any source (window and counting query of 143,263; they need Parker's metrics) |
| R2-22 | Said the portal routes name one flag and treatment T1 and the allocation sits in the experiment system. No percentage was guessed. | 01-2 s14 | not recorded in any source (ramp, current allocation and the second flag's state; they need the experiment console) |
| R2-23 | Added the denial redirect, the planned admin and viewer roles against the two built tenant permissions, and the open point that any user with access can update other teams' knowledge bases. | 01-1 s9.3a; 01-2 s11; 02 s11 | resolved |
| R2-24 | Wrote the query that would settle it (group failed lines by source type or key prefix) and kept the likely cause as unproven. | 01-2 s16 | not recorded in any source (the measured split of the 14,509 failed writes; it needs the synchronizer logs) |
| R2-25 | Added the tool facts: registry-built tool list, loop, launch-data and ticket-query clients, and that federated documents reach Parker only through retrieval. | 01-1 s9.5 | resolved |
| R2-26 | Read the sync delete loop: it deletes the raw copy of every key in the old ETag map that is missing from the listing, with no separate empty-listing check; a failed list raises before the loop; overlapping runs and partial maps only cause extra copies. | 01-1 s9.3 | resolved |
| R2-27 | The sync delete pass removes raw copies only. The preprocessor's delete step removes the processed file, its metadata file and the extra metadata copy for each asset on the delete list. | 01-1 s6 | resolved |
| R2-28 | Added dashboard columns, sorting, filters, register button, empty text, the 9-column sources table with page sizes, and the S3 row texts. Removed the "field limits" gap sentence. | 02 s5 | resolved |
| R2-29 | Added a models-and-tools table (normalization, embedding, rerank, answer, evaluation critic) and a line in 00. | 01-1 s9.5; 00 s2 | resolved |
| R2-30 | Stated the cap is per account and Region, shared with every other caller, so two pipelines in one account share it. | 01-1 s3 | resolved |
| R2-31 | Kept the derived October 9 figure (about 164,000) with its arithmetic. The daily event count needs the listener metric. | 01-2 s17 | not recorded in any source (the real October 9 event count; it needs the listener's event metric) |

## Rule violations and consistency findings

| ID | What changed | Where | Status |
|---|---|---|---|
| C2-01 | Retrieval trigger rewritten (see R2-04). | 01-1 s9.5 | resolved |
| C2-02 | Batch size stated as the pipeline's choice (see R2-10). | 01-1 s3 | resolved |
| C2-03 | Cold-start row now matches provisioned concurrency (see R2-01). | 01-2 s12 | resolved |
| C2-04 | Role row now says the service role is broader (see R2-08). | 01-2 s11 | resolved |
| C2-05 | 189,775 compared with 147,154 and the gap stated (see R2-09). | 01-2 s17, s22 | resolved |
| V2-01 | Replaced every "sync-metadata bucket" with "ETag-map bucket" (6 places). | 01-1 s5, s6, s9.3; 01-2 s11 | resolved |
| V2-02 | Renamed the section and text so the bullets are named only in README. | 00 s6 | resolved |

## Earlier questions (round 1)

| ID | What changed | Where | Status |
|---|---|---|---|
| R1-01 | Closed by R2-15 | see R2-15 | resolved |
| R1-02 | No change | 01-1 s6 | resolved |
| R1-03 | Counts need metrics (R2-11) | 01-2 s17 | not recorded in any source (workflow run counts) |
| R1-04 | No change | 01-1 s9.3a | resolved |
| R1-05 | Closed by R2-14 | see R2-14 | resolved |
| R1-06 | No change | 01-1 s9.1 | resolved |
| R1-07 | Closed by R2-02 and R2-27 | see R2-02 | resolved |
| R1-08 | Closed by R2-03 | see R2-03 | resolved |
| R1-09 | Needs a log query (R2-24) | 01-2 s16 | not recorded in any source (measured split of the failed status writes) |
| R1-10 | No change | 01-1 s9.3a | resolved |
| R1-11 | Closed by R2-04 and R2-05 except the empty-context prompt text | 01-1 s9.5 | resolved |
| R1-12 | Closed by R2-09 | see R2-09 | resolved |
| R1-13 | Closed by R2-09 and R2-31 | see R2-09 | resolved |
| R1-14 | Closed by R2-18 | 00 s4 | resolved |
| R1-15 | No change | 01-1 s6 | resolved |
| R1-16 | No change | 01-1 s6 | resolved |
| R1-17 | Closed by R2-01 | see R2-01 | resolved |
| R1-18 | No change | 01-1 s9.3 | resolved |
| R1-19 | No change | 01-1 s9.1 | resolved |
| R1-20 | No change | 01-1 s9.1 | resolved |
| R1-21 | Closed by R2-06 | see R2-06 | resolved |
| R1-22 | Closed by R2-07 | see R2-07 | resolved |
| R1-23 | Needs the experiment console (R2-22) | 01-2 s14 | not recorded in any source (flag ramp and state) |
| R1-24 | Closed by R2-16 | see R2-16 | resolved |
| R1-25 | Closed by R2-28 | see R2-28 | resolved |
| R1-26 | Closed by R2-08 | see R2-08 | resolved |
| R1-27 | Closed by R2-23 | see R2-23 | resolved |
| R1-28 | No change | 01-2 s18, s20 | resolved |
| R1-29 | No change | 01-2 s16, s22 | resolved |
| R1-30 | Closed by R2-09 | see R2-09 | resolved |
| R1-31 | Closed by R2-13 | see R2-13 | resolved |
| R1-32 | Closed by R2-10 | see R2-10 | resolved |
| R1-33 | Needs service metrics (R2-19) | 01-2 s12 | not recorded in any source (per-API calls and P90 or P99) |
| R1-34 | Closed by R2-04 and R2-25 | see R2-04 | resolved |
| R1-35 | Needs sync logs (R2-20) | 01-2 s12 | not recorded in any source (other buckets' counts) |
| R1-36 | Closed by R2-17 | see R2-17 | resolved |
| R1-37 | Public links added (R2-03, R2-10) | G | resolved |
| R1-38 | Needs Parker metrics (R2-21) | 01-2 s17 | not recorded in any source (window of 143,263) |
| R1-39 | No change | 01-2 s12, s18 | resolved |
| R1-40 | No change | 01-2 s10 | resolved |
