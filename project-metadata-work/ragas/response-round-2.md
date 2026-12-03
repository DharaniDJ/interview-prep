# Response round 2: ragas

Sources read this round, read-only: the saved code reviews (reranker first merge, reranker flag, flag removal, pipeline step, empty-tags fix), the saved docs (doc-sync comparison, memory note of 28 Oct 2026), the assistant, evaluation Lambda and assistant CDK checkouts (origin mainline snapshots named in the DELIV text), the dataset at origin mainline, and the public RAGAS 0.2.13 package source. No AWS call and no sign-in. Items that only live logs, quotas or pipeline history settle stay "not recorded in any source".

Design details added: none. All additions come from the sources above. The derived items are labelled in the DELIV text as derived (calls per metric from RAGAS defaults; the 112 versus 113 reading; the step defaults inference).

| ID | What changed | Where | Status |
|---|---|---|---|
| R2-01 | Split the 92 KB file at the section 10 boundary into part 1 (sections 1 to 9, 59 KB) and part 2 (sections 10 to 22, 33 KB); removed the unsplit file; README and coverage map name both parts | 01 part-1, part-2; README; coverage-map | resolved |
| R2-02 | Date conflict settled: written 9 March, merged 19 March 2026 (one change); added that it shipped off by default; 15 April flag; 100% for the month before 22 Oct; claim about production reranking limited to the treatment arm; s20 and s22 fixed. The dial-up share between 15 April and late September is not in any saved source; the flag dial-up history would settle it | part-1 s8, s9.7 steps 3 and 5, s9.7 window text; part-2 s20, s22 | resolved (dial-up share: not recorded in any source) |
| R2-03 | Defined 112 as full 15-row evaluations logged by the scoring Lambda in the streak window; reconciled with 66 + 47 = 113 (a derived reading); same wording in s9.4, s9.7, s17, s22. The exact log filter would settle it: count the "starting evaluation on 15 rows" lines from 24 June to 1 October 2026 | part-1 s9.4, s9.7; part-2 s17, s22 | resolved (derived; exact log count needs an account read) |
| R2-04 | Read the saved pipeline-step review: the generated step has an empty dependency list and no auto-retry setting; stated that nothing orders it after the end-to-end test and what that means for the gate | part-1 s5.1 | resolved |
| R2-05 | Read the evaluation data stack (snapshot 19 Nov 2025, last changed 15 Oct 2025): environment has only log level, guardrail id and version, data bucket. Knowledge base comes from the assistant configuration default. Tool code returns an empty list with no gateway address, so no tool call can happen | part-1 s5.1, s9.2 | resolved |
| R2-06 | Added the 19 to 21 Oct 2026 incident row (58 documents, empty tag lists, fix, Beta check, why golden questions missed it); early-2026 date from the project notes listed as the other figure; s13 reworded | part-2 s13, s16, s17, s22 | resolved (an early-2026 event has no source of its own) |
| R2-07 | Added what falls near the window (22 Oct flag removal changed nothing on the evaluation path; 21 Oct ingestion fix could change Beta documents). Failing query positions for 25 Feb to 27 Mar and 26 to 29 Oct 2026 need the test and evaluation logs (failed-position lines per run), which need an account read | part-1 s9.7 | not recorded in any source |
| R2-08 | Added per-metric table derived from the public RAGAS 0.2.13 source (13 judge calls and about 6 embedding requests per row at most) and the gap to the logged 7.5; public link added; difference listed in s22 | part-1 s9.3; part-2 s22; glossary | resolved |
| R2-09 | Stated the inference: the pipeline helper passes neither timeout nor retries and the generated step shows both, so they are defaults of the step construct; s22 row reworded | part-2 s14, s22 | resolved |
| R2-10 | DELIV keeps the confirmed facts: the step can be bypassed by a two-person review and overrides were used in the streak. The count and the recorded fields need the pipeline approval history, which needs an account read | part-1 s9.1 step 10 | not recorded in any source |
| R2-11 | Removed the unsupported quota statement; the pacing code assumption of 5 requests per minute stays. The account quota needs a service-quota read | part-1 s3 | not recorded in any source |
| R2-12 | Added sync error share (79.3%, production, 28 Oct 2026, 10 concurrent ingestion limit, no retry) with scope and the point that the Beta share was not measured | part-1 s5.1; part-2 s10 | resolved |
| R2-13 | Added production scale (about 112K documents, 19 knowledge bases, 18 teams, 9 domains, 20 buckets, 28 Oct 2026) and that the gate queries a Beta knowledge base | 00-context | resolved |
| R2-14 | (a) Added ground-truth length range 66 to 298 words, mean about 169, from the dataset as of 22 Oct 2026; (b) the "own copy of the prompt" claim had no source, reworded to "run by hand" | part-1 s2, s6 | resolved |
| R2-15 | Timeline rebuilt in date order; duplicates merged; March row fixed | part-2 s20 | resolved |
| R2-16 | Added one real before and after answer (onboarding-dependencies query, correctness 0.7914 to 0.4729) from the saved doc-sync comparison; stated it has no date, judge or environment. Chunk text is not in any saved source (the notebook has no saved outputs) | part-1 s6 | resolved |
| R2-17 | Dropped the undefined 0.12; used the two measured spreads (0.07, 0.0995): 0.018 and 0.026, smallest detectable drop about 0.05; the earlier 0.03 and 0.06 listed in s22 | part-1 s9.6; part-2 s22 | resolved |
| V-01 | part-1 s9.7 text: "intake console" replaced by "a request form page" | see change | resolved |
| V-02 | same phrase in the 20 March change description | see change | resolved |
| V-03 | README: "The project explains this resume bullet:" | see change | resolved |
| V-04 | part-1 s3: sentence removed | see change | resolved |
| V-05 | part-1 s5.1: sentence removed | see change | resolved |
| V-06 | part-1 s9.1 step 10: sentence removed | see change | resolved |
| V-07 | part-1 s9.2: sentence removed | see change | resolved |
| V-08 | part-1 s9.7 window row and part-2 s22: replaced by facts from the saved code review | see change | resolved |
| R1-01 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-02 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-03 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-04 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-05 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-06 | Same as R2-07 | part-1 s9.7 | not recorded in any source |
| R1-07 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-08 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-09 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-10 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-11 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-12 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-13 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-14 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-15 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-16 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-17 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-18 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-19 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-20 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-21 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-22 | Same as R2-10 | part-1 s9.1 | not recorded in any source |
| R1-23 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-24 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-25 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-26 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-27 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-28 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-29 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-30 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-31 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-32 | Same as R2-11 | part-1 s3 | not recorded in any source |
| R1-33 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-34 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-35 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-36 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-37 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-38 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-39 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
| R1-40 | Closed by round 1 fixes or by the round 2 item named in the review | see R2 rows | resolved |
