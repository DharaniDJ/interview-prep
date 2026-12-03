# Review round 2: ragas

Reviewer read: the whole prep file, all four DELIV files (01 file in full, 744 lines), coverage-map.md, term-map.md, extra-terms.txt, review-round-1.md, response-round-1.md and stamp-r1.txt. Lint: 0 violations. number_coverage.py: 5 of 304 figures missing ("700 words", "80K", "39 issues", "6.5 min", "640 words"). All five are speech length, review-log counts, or 79.7K written in full. No question needed.

Sources I used to test every "not recorded" item (read-only): the research store (`experience-metadata/amazon/_store/crs`, `_store/docs`, `ragas-evaluation/`), memory notes (`memory/projects.md`), the saved chat extract (`_sources/chats/ragas.md`), and live code in the local checkouts of the assistant package (origin/mainline as of 22 Oct 2026), the evaluation Lambda package (1 Oct 2026) and the assistant CDK package (origin/mainline as of 19 Nov 2025; its evaluation stacks last changed 15 Oct 2025). No AWS credentials were used. Public check: AWS announcement of RAG evaluation general availability on 20 March 2025 (confirms the writer's disagree on R1-27).

## Counts

| Item | Count |
|---|---|
| Open questions, must | 7 (R2-01 to R2-07) |
| Open questions, should | 10 (R2-08 to R2-17) |
| Open questions, total | 17 |
| Rule violations | 8 (V-01 to V-08) |
| Earlier questions (R1-01 to R1-40) | resolved 23, partly 13, not resolved 4 (table below) |
| Writer "not recorded" items reopened | 8 of 9 (one stays closed: R1-32 needs an account read) |
| Writer "disagree" items | 1 (R1-27): upheld, closed |

Overall: round 1 fixes were real. The file now answers what the gate protects, the failure path inside RAGAS, the before and after tables and the golden-set edit history. What is left falls in three groups. (1) The file is over the size limit. (2) The central causal story (production reranker versus evaluation path) has a gap the saved code reviews close: the reranker was off by default when first merged, and it ran for only part of production traffic until a month before 22 Oct 2026. (3) Four "not recorded" items can be answered from sources already on this laptop.

## Open questions

| ID | Sev | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R2-01 | must | 01 whole file | RULES section 2 (split over about 80 KB) | The main file is 91,865 bytes. Section 2 requires a split by sections into `01-...-part-1.md` and `-part-2.md`, with README listing the parts. Why is it still one file? | Split at the section 10 boundary: part 1 = sections 1 to 9 (about 54 KB, line 1 to 472), part 2 = sections 10 to 22 (about 38 KB). Keep the section numbers. Update README, the coverage map and the stamp. |
| R2-02 | must | 01 s9.7 steps 3 and 5, s8 feature flag, s20, s22 | 3.5, B11, 3.5 "reranker since Mar–Apr 2026" | The story says production's reranker filtered the noise that the evaluation path lacked. The saved code reviews say something narrower. (a) The first reranker code merged on 19 March 2026 (authored 9 March), with its flag off by default "until product reviews the reranked answers". (b) On 15 April 2026 it moved to an A/B flag: only the treatment arm reranks. (c) The removal review (22 Oct 2026) says the flag had been dialed up to 100% "for a month". So from 19 March to about 22 September, an unknown share of production requests reranked, and from 19 March to 15 April maybe none. Does the sentence "production's reranker filtered that noise" hold for June 2026? What share of requests reranked in June, and on which date did the dial-up reach 100%? Also s9.7 step 3 gives 9 March as the merge date and s22 lists 19 March as "prep material"; the review gives 19 March as the merge date and 9 March as the commit authoring date. Which is the date of the first reranking code in production? | Read the flag's dial-up history (read-only) for 15 April to 22 October 2026. Read the removal review and the first reranker review. Fix s9.7 step 3, s20, s22 (both dates are one fact: authored 9 March, merged 19 March) and qualify step 5 ("for the treated share of requests"). Add the "flag off by default" fact to s8 and s9.7. |
| R2-03 | must | 01 s9.4, s9.7 (last paragraph of the streak counts), s17, s22 | 3.5, metrics 8 and 20, open item 11 | Round 1 asked for the unit of 112 (R1-03). The answer is now self-contradicting. s9.4 says the unit is "not recorded". s9.7 says "The figures 112 of 112 and 110 of 112 count scored evaluations of the two queries in that period" and in the next sentence says how 112 relates to 66 "is not recorded". s22 says the unit "is not recorded". Which is it? Also the arithmetic: 66 score-failing test runs, each with at most one full run and one retry run, give at most 132 evaluations, and a retry run holds only the failed rows, so a query that failed in the first run is in the retry run too. 112 fits only if some of the 47 timed-out test runs also wrote scores. Is that what happened? | Count the evaluation Lambda's "Starting evaluation on 15 rows" and retry log lines between 24 June and 1 October 2026 (the evaluation Lambda logs are kept one year per the stack; the test logs never expire), and the failed-position lines per query. Then define 112 in one sentence and use it in s9.4, s9.7, s17, s22. The 30-day expiry means the score files for June to September are gone; the logs are the source. |
| R2-04 | must | 01 s5.1 "Ordering and completeness", s9.1 step 1 | 3.1, E1, B1 | The file says it is not recorded whether the three Beta tests run in sequence or at the same time. The generated workflow step in the saved pipeline-step review shows the evaluation step with an empty dependency list (and no auto-retry setting) beside the end-to-end test step. So does the evaluation test start at the same time as the end-to-end ingestion test, with no ordering? If so, a document uploaded by the end-to-end test or still being synced may or may not be in the knowledge base when the 15 queries run. | Read the pipeline-step review for the step definition (dependencies empty) and the pipeline CDK for the end-to-end step's own dependencies, then replace "not recorded" with the fact and state its consequence for the gate. |
| R2-05 | must | 01 s5.1 "Which knowledge base", s9.2 failure paths | B7, 3.1 | Two items marked "not recorded" can be read from the assistant CDK. The data Lambda's environment sets only the log level, the guardrail id and version, and the data bucket. It sets no tool-gateway address and no knowledge-base id. So (a) the knowledge base is the default in the assistant's configuration, and (b) the tool list the model service asks for is empty when no gateway address is set. Does the model service return no tools when the address is empty? If yes, no tool call can happen on the evaluation path, which closes R1-24. | Read the evaluation data stack environment and the model service's tool-list code, read-only. State the knowledge-base source and the tools result as facts, with the snapshot date of the stack code (19 Nov 2025; stack last changed 15 Oct 2025). If a later change added variables, say so. |
| R2-06 | must | 01 s13 "Golden set coverage", s16 row "Early 2026" | D5 | The tag-skipping ingestion bug is marked "date not recorded; cause not recorded". A saved code review records an ingestion failure with the same shape: on 19 October 2026 the weekly refresh failed for 58 documents of one application-document group in the production knowledge base, because their tags were stored as empty string lists; found by reading Bedrock's empty status reason; fixed 20 to 21 October 2026 by dropping empty list attributes (556 tests passed; one failed document re-ingested to indexed in Beta). Prep says "early 2026". Is it the same bug with a wrong date in the prep, or an earlier one? A separate saved report (October 2026) also describes 21,689 federated documents missing after a sync, for a different cause (metadata file shape). | Add an incident row for the October 2026 event (date, count, cause, fix, how found, why the 15 golden questions did not show it). If the prep's "early 2026" is a different event, say that no source records it, and list the date conflict in s22. |
| R2-07 | must | 01 s9.7 table row "26 Oct and 28 to 29 Oct", and the "Other red streaks" paragraph (30-day streak), s16 | 3.5, 3.6, 3.7 | Round 1 asked which queries failed in the 25 Feb to 27 Mar 2026 streak and in the red days of late October 2026 (R1-06). The writer listed code changes in each window but marks the failing queries "not recorded". The test logs have no expiry and the evaluation logs are kept for one year, so the failing positions are still readable. The 19 to 21 October 2026 ingestion failure (R2-06) and the 22 October removal of the reranker flag fall just before 26 to 29 October. Could either change the result? | Read the failed-position lines for both windows (read-only; the `IibsAdminAccess-DO-NOT-DELETE` ReadOnly persona was used for the prep). Name the failing query positions and the score gap for each window, and say whether the 22 October reranker change or the 19 to 21 October ingestion fix falls in the window. If the logs cannot be read, say "logs not read" once in the hand-over and not in the DELIV text. |
| R2-08 | should | 01 s9.3 "Judge and embedding calls" | A2, A3, A7, G1, metric 13 | The per-metric judge-call split and the embedding calls are "not recorded in any source". The RAGAS 0.2.13 library is public and its defaults fix them (for example, the number of questions generated for answer relevancy, claim extraction and verification calls for faithfulness, one call per retrieved chunk for context precision, one per ground-truth sentence for context recall, and the statement generation and classification calls for correctness). Can the split be derived and compared with the logged 7.5 calls per row? | Read the public RAGAS 0.2.13 source or documentation, write a per-metric table marked as derived from library defaults, and show that the sum is near 7.5 per row (with the 4 chunks and the ground-truth length range in R2-14). Add the embedding calls per row the same way. Add the public link to glossary.md. |
| R2-09 | should | 01 s14, s22 row "Pipeline step timeout and retries" | E6 | The pipeline helper in the saved step review passes neither timeout nor retries (it sets the run definition, the runtime, the compute engine and the platform). The generated step shows a timeout of 1,800,000 ms and 3 retries with no auto-retry setting. So the two values must come from the defaults of the approval-step construct. The file says "whether they are defaults is not recorded". Is the inference enough to say "defaults of the step construct, not set in the pipeline source"? | State the inference with its two supports (helper passes neither; generated step shows both). Name the construct's default values if its public or package docs list them. |
| R2-10 | should | 01 s4, s9.1 step 10, s15, s17 | E7, E8, E9 | The override is described only as "two people". The one source line says the step is a workflow step "which we can always bypass with a two-person review". Who approves, what the pipeline records, and the number of overrides during the 100-day streak are marked unknown. The pipeline's approval and intervention history exists. | Read the pipeline's approval and bypass events for 24 June to 1 October 2026 (read-only) and give the count and the recorded fields. If not readable, keep "not recorded" but state in s9.1 that the confirmed fact is "overrides were used", with no count. |
| R2-11 | should | 01 s3 "Judge quota" | F3, 3.1 | Current judge-model quota in Beta (requests and tokens per minute) is "not recorded". An account read of service quotas is the only source for the account value. The public default quota page for the judge model gives only the default. | Read the account's service quotas for the judge model (read-only) and give the values with the date, or state that only the public default is known and add the link. Closing as "not recorded" is acceptable if no account read is possible. |
| R2-12 | should | 01 s5.1 "Ordering and completeness", s9.1 | R1-01 follow-up, E1 | The file says nothing about how reliable the sync is when the gate runs. A memory note from 28 Oct 2026 records that the synchronizer step had a high error share (79.3%) from Bedrock throttling, with a limit of 10 concurrent ingestion jobs and no retry in the workflow. If the same holds in Beta, documents can be missing from the knowledge base at gate time. Does the gate's result depend on this? | Read the federated knowledge-base research (the ingestion pipeline notes) for the sync behavior and add 2 to 3 sentences to s5.1 and s10 with the figure, its scope (production, 28 Oct 2026) and its period. Say if the Beta figure is unknown. |
| R2-13 | should | 00-context "Team" and "Scale facts" | context template, R1-38 | The context says the number of documents in the main knowledge base is "not recorded". The memory note of 28 Oct 2026 gives about 112K documents, 19 knowledge bases, 18 teams, 9 domains and 20 S3 buckets in production. The gate queries a Beta knowledge base, so the figures do not apply one to one. | Add the production figures with their scope and date, and state that the Beta knowledge-base size is not recorded. |
| R2-14 | should | 01 s6 worked example; s2 table row "Match with production" | D1, D3, 3.1 | (a) The worked example says the ground truth is "one or two paragraphs". The live dataset (22 Oct 2026) has 15 rows with ground truths of 66 to 298 words (rows: 236, 131, 298, 154, 166, 196, 109, 83, 248, 99, 71, 66, 283, 175, 218 words). State the range and the mean, with the date. (b) The s2 table says "the notebook kept its own copy of the prompt". The prep says only that the notebook was run by hand. Which source says the notebook had its own prompt copy? | (a) Add the measured range to s6. (b) Cite the code review that moved the prompt and tool settings into a shared method, or reword to "run by hand". |
| R2-15 | should | 01 s20 Timeline, s9.7 | 3.2, 3.5, 3.6 | The timeline is not in date order: "20 to 21 Oct 2026" precedes "3 to 19 Oct", "5 Oct" and "14 to 16 Oct"; "5 to 7 Oct 2026" precedes "20 to 21 Oct" but follows "2 Oct". Two entries repeat (20 to 21 and 20 to 23 Oct). The "9 Mar 2026" row conflicts with R2-02. | Sort by start date, merge duplicates, and fix the March row after R2-02. |
| R2-16 | should | 01 s6 worked example, s9.7 before and after, s13 doc-sync row | R1-05, R1-14, I2, metric 25 | The chunk text and ranks "are not recorded". The research store holds the doc-sync report (a table of the 15 queries with the full answers, five scores per query, and old versus new answer relevancy and correctness) and the Nova findings report. The notebook in the package has no saved cell outputs, so the chunks are not there. The doc-sync report can supply one real answer per query shape (a launch-steps answer) to show what an answer looks like, and the per-query before and after for the one query that fell 0.791 to 0.473. | Add one short worked answer (internal names replaced) and the per-query before and after of the falling query from the doc-sync report. Say the doc has no date, no judge and no environment (confirmed: the saved report has none). |
| R2-17 | should | 01 s9.6, s17 | C1, C11, metrics 22 and 23 | Two derived numbers lack a source line: the "noise 0.02 to 0.03 on the run average" uses 0.07 to 0.12 for the per-query spread. 0.07 is the median of Oct 2026 and 0.12 is not defined anywhere else. What is 0.12 and where does it come from? | Define 0.12 (which run set and period) or drop it and use 0.07 and 0.0995 (the two measured values), giving 0.018 and 0.026. |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| V-01 01-ragas-evaluation-gate.md:422 | "redirects to the intake console" (also line 440 "redirect users to the intake console") | 4.6 internal tool name written as plain words. Say "a request form page" or "the page where requests are raised" |
| V-02 01-ragas-evaluation-gate.md:440 | same phrase, 20 March change description | 4.6, same fix |
| V-03 README.md:11 | "The prep material explains this bullet:" | 3.7 source note and process term. Say "The project explains this resume bullet:" |
| V-04 01-ragas-evaluation-gate.md:42 | "no account access was available to read it" | 3.7 writer-session note. Replace with "not recorded" and move the cause to the hand-over |
| V-05 01-ragas-evaluation-gate.md:124 | "(the pipeline package was not available for a live read in this round)" | 3.7, same |
| V-06 01-ragas-evaluation-gate.md:246 | "(the pipeline history was not available to read)" | 3.7, same |
| V-07 01-ragas-evaluation-gate.md:287 | "the evaluation logs were not available to search" | 3.7, same |
| V-08 01-ragas-evaluation-gate.md:438 and 738 | "The test logs were not available to read" and "19 March 2026 in the prep material" | 3.7, same. For line 738 use "the saved code review" |

Lint finds none of these. A read for lowercase internal names found only "intake console". No people, aliases, packages, code identifiers, URLs (outside glossary), IDs or tags were found in the four files. Ownership text was fixed in round 1 as claimed.

## Earlier questions

| ID | Status | Note |
|---|---|---|
| R1-01 | partly | Which knowledge base and the no-wait fact added. Order of tests is now R2-04 and sync reliability R2-12; default knowledge base source R2-05 |
| R1-02 | resolved | s5.1 table covers sources, trigger, deploy contents, steps and the knowledge base setup |
| R1-03 | not | Unit of 112 still undefined and now contradictory: R2-03 |
| R1-04 | not | Flag history and dial-up share still missing, and the new evidence shows a narrower story: R2-02 |
| R1-05 | partly | Before and after tables and the reason for each query added and match the code review. Chunk text not recorded: R2-16 |
| R1-06 | not | Failing queries in both windows unread: R2-07 |
| R1-07 | resolved | Failure-path table matches RAGAS defaults and the scoring code (evaluate call with 4 workers; no raise-on-error setting seen in the checked code) |
| R1-08 | resolved | s5.2 table |
| R1-09 | resolved | s12 |
| R1-10 | resolved | 49 of 82 and 33 of 82 are consistent (sum 82) |
| R1-11 | resolved | Both figures are two metrics of one run; matches the code review table |
| R1-12 | resolved | Rows added to s17 |
| R1-13 | partly | Summary block defined and counted. Query it sends not recorded; accepted |
| R1-14 | partly | Worked row and three outcomes added. Ground-truth length now in R2-14; example answer R2-16 |
| R1-15 | resolved | 11-edit table; counts add up (11) |
| R1-16 | resolved | Placeholder table complete |
| R1-17 | not | R2-08 (public source answers it) |
| R1-18 | resolved | $1.96 arithmetic checks; 182K x $5 = $0.91 and 42K x $25 = $1.05 |
| R1-19 | resolved | Floor of 4 waits at 60 s checks against the pacing code |
| R1-20 | partly | R2-09 |
| R1-21 | resolved | s14 |
| R1-22 | partly | Contradiction fixed. Procedure and count: R2-10 |
| R1-23 | resolved | s11 |
| R1-24 | partly | R2-05 |
| R1-25 | partly | Incident row added with no source. R2-06 |
| R1-26 | resolved | Setup and "undated" stated; the saved reports carry no date |
| R1-27 | resolved | Disagree upheld. The public record (20 March 2025 general availability) is correct and the DELIV states both |
| R1-28 | resolved | Evidence at decision time added |
| R1-29 | partly | Derivation added. R2-17 for the 0.12 input |
| R1-30 | resolved | 10-run design stated |
| R1-31 | resolved | Compute arithmetic added; test-Lambda memory unknown, stated |
| R1-32 | partly | Closed as "not recorded"; accepted only if no account read (R2-11) |
| R1-33 | resolved | Means for Sonnet 4 and 4.6 added |
| R1-34 | resolved | Prediction claim softened |
| R1-35 | resolved | "No design exists" stated; counts added (19 knowledge bases from 18 teams) |
| R1-36 | resolved | Dates added; two dates marked not recorded |
| R1-37 | partly | Events added but out of order: R2-15 |
| R1-38 | partly | R2-13 |
| R1-39 | resolved | Decision rows added |
| R1-40 | partly | Embedding model stated; counts: R2-08 |

Totals from the table: resolved 23, partly 13, not 4 (R1-03, R1-04, R1-06, R1-17). All 12 round 1 rule violations are fixed.

## Consistency

| Where | Issue |
|---|---|
| s9.4 vs s9.7 vs s22 | Unit of 112 (R2-03) |
| s9.7 step 3 and s20 vs s22 | 9 March versus 19 March (R2-02) |
| s9.7 step 5 vs step 3 | Step 5 says production's reranker filtered the noise; step 3 says the share is unknown |
| s9.3 "7 to 8 minutes", s10 "10 to 12 minutes", s12 "median 8" | s22 lists these but not the Opus median (7) and Sonnet 4.5 median (10) separately; acceptable |
| s16 "Early 2026" row vs R2-06 | Date conflict with the October 2026 source |
| s20 order | R2-15 |

Arithmetic checks that passed: 82 + 412 + 81 = 575; 66 + 4 + 47 = 117; 47 of 117 = 40%; 81 of 575 = 14%; 49 + 33 = 82; 31 of 515 = 6%; 9 of 48 = 19%; 44 of 454 = 10%; 0.95^15 = 46%; 515 over 12 months = 43 a month; $100 to $150 at $2 = 50 to 75 runs.

## Spot-check of coverage rows

I checked 36 rows of coverage-map.md against the DELIV text: title and bullet; 0 (all five bullet parts); 1; STAR Situation, Task, Action, Result, Lessons; 3.1; 3.2; 3.3; 3.4; 3.5; 3.6; 3.7; A2/A3; A8; A9 to A12; B4; B7/B11; B8; B9; B10; C3 to C5; C7 to C9; D4/D5; D7/D8; E5; E6; E8/E9; F1 to F3; G1 to G4; H2; I3; J2; K2; M5. All 36 are covered where the map says. One row needs a note: "E5 | Cross-pipeline blocking | 9.7" is covered only in the last paragraph of the "other red streaks" block; fine.

## Design details beyond the prep files

Amazon line. Facts not in the prep file that I could trace to a source: relevance cut-off 0.41, glossary boost 1.16, Cohere Rerank 3.5 and the chunk counts (live assistant code), the 19 March merge and flag-off default (saved review), the 22 October flag removal (saved review), the guardrail version move (saved review), results bucket settings (assistant CDK), the knowledge-base chunk sizes in s5.1 (research on the ingestion pipeline), public prices and the RAGAS GA date (public pages). No added fact contradicts the prep file. Two statements carry a source problem: "the notebook kept its own copy of the prompt" (R2-14) and "the first reranking code merged on 9 March" (R2-02).
