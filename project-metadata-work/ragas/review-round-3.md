# Review round 3: ragas

Reviewer read: the whole prep file (all sections and the question bank A1 to N2), all five DELIV files (part 1 and part 2 in full), coverage-map.md, term-map.md, extra-terms.txt, review-round-1.md, response-round-1.md, review-round-2.md, response-round-2.md and stamp-r2.txt. Lint: 0 violations. number_coverage.py: 5 of 304 figures missing ("700 words", "80K", "39 issues", "6.5 min", "640 words"). All five are speech length, review-log counts, or 79.7K written in full. No question needed.

Sources used for spot-checks, all read-only, no AWS call, no sign-in: the research store (`experience-metadata/amazon/_store/crs`, `_store/docs`, `ragas-evaluation/`), `memory/projects.md`, the local checkout of the assistant package at origin/mainline (22 Oct 2026, commit 6d1e7cd), the saved code reviews, and public pages (Claude Opus 4.6 price search; the RAGAS 0.2.13 download was not possible offline, so the per-metric call table was not re-derived).

## Counts

| Item | Count |
|---|---|
| Open questions, must | 3 (R3-01 to R3-03) |
| Open questions, should | 6 (R3-04 to R3-09) |
| Open questions, total | 9 |
| Rule violations | 5 (V3-01 to V3-05) |
| Earlier questions (R2-01 to R2-17, V-01 to V-08) | resolved 21, partly 1, held by owner 3 |
| Writer "not recorded" items reopened | 1 of 4 (R2-11 price part only; see below). 3 stay closed: they need live logs, quotas or pipeline history |

Overall: round 2 fixes are real. Both part files are under the size limit (61.7 KB and 34.8 KB), README names both, every section number is kept, no "not recorded" or "design detail" label sits in the DELIV text, the timeline is in date order, and the facts I re-checked match their sources (list below). What is left is small: one unit contradiction on the 112 figure, one contradiction on where the doc-sync test ran, one stale "price not confirmed" line, a missing reason for the approval-step choice, one unsupported cause, and first-use wording of "Parker, the AI assistant".

## Open questions

| ID | Sev | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R3-01 | must | part 1 s9.7 "Counts in the streak" and s9.4; part 2 s17, s22 | 3.5, metric 8, metric 20 | The reconciliation of 112 with 66 + 47 = 113 says a test run that timed out "can still let the scoring Lambda finish and write scores". The scoring Lambda's own limit is 900 s and the test waits up to 15 minutes (s9.3 edge cases: a 900 s Lambda timeout is a Lambda-level error and writes no results). A run killed at the limit cannot write a result file, so it cannot give per-query pass or fail. Yet s9.7 says the Mexico query "failed in all 112" and the payment query "in 110 of them". Which is true: (a) 112 counts "starting evaluation on 15 rows" log lines, so it includes runs that never finished, and "failed in all 112" is a looser statement; or (b) 112 counts runs that finished and scored? Also the figure 112 now has three meanings in the file: evaluations in the streak (s9.7), "about 112 judge calls per full run" (s9.3, s12, s17) and the 0-of-112 retry figure (s9.4). A reader cannot tell them apart. | Reword s9.7 to say which log line is counted and drop the "can still finish" sentence unless a source shows it. State once, in s9.7, that the two uses of 112 (evaluations; judge calls per run) are unrelated and equal by coincidence of 15 x 7.5. If the exact count needs the evaluation logs, say so in the hand-over, not in the DELIV text. |
| R3-02 | must | part 1 s2 table row "Evidence of a problem" (says "in Beta") vs part 2 s13 row "Doc-sync test" (says the report "gives no judge or environment") and part 1 s6 ("no judge name and no environment") | I2, metric 25 | Part 1 s2 says the later test after a service-document sync was "in Beta". Part 2 s13 and part 1 s6 say the saved report has no environment. The prep (I2) says Beta. Which is the fact, and which source says it? The saved report itself has no environment line (confirmed: its header lists only type, project and word count). | Keep "in Beta" only if a source other than the report gives it (the prep says it; name it as the project account of the prep, not as the report). Otherwise write "the environment is not stated in the report" in s2 as well. Make s2, s6 and s13 say the same thing. |
| R3-03 | must | part 2 s19 item 17 vs part 2 s12 "Judge cost per full run", glossary public references | G1, metric 14, open item 10 | s19 item 17 says "Cost per run was not confirmed against a price list for Opus 4.6". s12 states the public price ($5 and $25 per million tokens) and the glossary links a pricing page. These contradict each other. A public search this round shows the same $5 input and $25 output per million tokens for Claude Opus 4.6 on several price pages. So the "not confirmed" item can be closed. | Reopen R2-11's price part as resolved. Remove or reword s19 item 17 (for example: "the price is the public list price; the real Bedrock invoice was not read"). Check the glossary link opens a pricing page for Opus 4.6 (it is a Claude platform page; an AWS Bedrock pricing page is the safer public reference). |
| R3-04 | should | part 2 s12 row "Compute cost per run" | G1, metric 15 | The row says about $0.04 per run, then rebuilds only $0.013 (scoring Lambda) plus $0.0007 (data Lambda) and says the rest "is not rebuilt here". About 65% of the figure has no arithmetic. Can the test Lambda's share be shown? The test Lambda runs up to the full test time (about 8 to 15 minutes) and its memory is not stated anywhere. | State the test Lambda's memory and duration source, or rewrite the row as "about $0.014 for the two Lambdas that are rebuilt; the test Lambda adds an amount that is not rebuilt, and the logged total was about $0.04". |
| R3-05 | should | part 1 s5 or part 2 s18 (decision table), coverage-map row E11 | E11 | The prep answer to E11 (why an integration-test approval step and not a custom approval Lambda) gives a reason: it is the standard way to run tests as approval steps in the pipeline and gives logs, history and retries. The DELIV has no row or sentence for it. The coverage map marks E11 "covered, F1 section 18", but section 18 has no such row. | Add a decision row "Pipeline mechanism: integration-test approval step vs custom approval Lambda" to s18 with the reason and trade-off, and correct the coverage-map row. |
| R3-06 | should | part 2 s13 row "Golden set coverage" | D5 | The row says the 15 golden questions did not catch the October 2026 empty-tags failure "because launch-workflow documents were not affected". The saved code review says only that 58 production documents of one external application-document group failed (all 55 readable metadata files had empty tags) and that 13 Beta documents were expected to index later. It does not say anything about launch-workflow documents. Which source says the launch-workflow documents were unaffected? | Cite the source, or reword to "the failed group was application documents, which none of the 15 questions target" (the golden topics are in s6). Keep the Beta fact: 13 Beta documents had failed too, so the Beta knowledge base the gate queries was affected in part. |
| R3-07 | should | part 1 s9.2 step 8, s8 | B7, 3.1 | The data-generation Lambda's answer token limit is not stated. The assistant's configuration default is 1,000 maximum tokens (read at origin/mainline, 22 Oct 2026); s9.9 says the notebook sets 3,000 "to match the deployed value". Which limit does the gate's data Lambda use? A limit of 1,000 would cut long answers (the ground truths run to 298 words) and affect correctness. | Read the data stack and the handler's environment (read-only) and state the value in s8 and s9.2 step 8, with the snapshot date. If the deployed value is 3,000, say where it is set. |
| R3-08 | should | part 1 s9.3 per-metric table | A2, A3, G1 | The derived judge calls (up to 13 per row, about 195 per run) are 73% above the logged mean of 7.5 per row. s22 lists the difference but nothing explains it. A row whose judge call fails or returns NaN makes fewer calls, and a 90 s timeout with one attempt would do that. Is 7.5 vs 13 explained by failed calls, by a different library setting, or by the token-metrics method (tokens divided by rows)? | Add one or two sentences in s9.3 naming the most likely cause from the code (for example the answer-relevancy sampling setting or the failure paths in the table above it), marked as derived, or say that the gap is not explained. |
| R3-09 | should | part 1 s9.7 "Streak facts" and s9.1 step 10; part 2 s15 | E8, E9, E12 | The retained gap: the number of overrides and who approved them (R2-10) stays with the owner. A smaller point is open: s9.1 says "production deploys went out while the step was red", s15 says "the override becomes normal". Neither gives how many of the about 30 blocked attempts ended in an override. Is "about 30 attempts, all blocked" in s9.7 meant to mean "none passed", and was every one overridden? | Reword s9.7 "About 30 pipeline attempts were all blocked" to "none of about 30 attempts passed" if overrides are unknown, so the text does not suggest 30 blocks and 30 overrides. |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| 01-ragas-evaluation-gate-part-2.md:1 and first use of Parker in part 2 (line 29, "Parker") | Part 2 never writes "Parker, the AI assistant". The title says "for Parker" and the body says "Parker" only | Section 4.6 table: on first use in each file write 'Parker, the AI assistant' (V3-01) |
| 00-context.md:9 | "an AI assistant named Parker" is the first use; the full phrase comes one line later on line 10 | Same rule (V3-02). Move the phrase to line 9 |
| glossary.md:5 | The first use of the name is the term cell "Parker" with the definition "The AI assistant of..." | Same rule (V3-03). Write "Parker, the AI assistant" in the term cell or first definition |
| 01-ragas-evaluation-gate-part-2.md:63 and :276; 00-context.md:10; part-2:51 | "Project notes date a similar tag-related bug to early 2026" (also "Early 2026 in the project notes"); "in a usage note" | 3.7 source notes. "Project notes" means the prep file. Say "an earlier account places a similar bug in early 2026" and "in usage data" (V3-04) |
| 01-ragas-evaluation-gate-part-1.md:173 | "the scores come from the notebook run attached to that fix" | 3.7 source note naming an internal item (V3-05). Say "the scores come from one notebook run after the fix" |

Lint finds none of these. A full read for lowercase internal names, people, code identifiers, URLs (outside glossary), IDs, tags, authorship and coaching text found nothing else. No "I", "you", "the user", no owner or credit text, no "[CONFIRM]" items (the prep's section 8 is covered as plain open facts in s19 and s22). The earlier "intake console", "not available to read" and "prep material" phrases are gone.

## Earlier questions

| ID | Status | Note |
|---|---|---|
| R2-01 | resolved | Two part files (61,667 and 34,778 bytes), section numbers kept, README lists both, coverage-map header names both |
| R2-02 | resolved | Dates now agree (authored 9 March, merged 19 March 2026; flag off by default, A/B flag 15 April, flag removal 22 October). I confirmed the off-by-default setting in the first reranker commit and the A/B change and removal commits at origin/mainline. The June share of requests that reranked stays held by the owner: only the flag's dial-up history can give it, and no saved source or code holds it |
| R2-03 | partly | Defined, but the explanation of 112 vs 113 contradicts the 900 s limit: see R3-01 |
| R2-04 | resolved | The generated step shows no dependencies; confirmed in the saved pipeline-step review (timeout 1,800,000 ms, 3 retries, no auto-retry setting, empty dependency list) |
| R2-05 | resolved | Snapshot date of the evaluation stack code (19 November 2025) matches the local checkout. I did not re-read the stack environment this round |
| R2-06 | resolved | 58 documents, 55 of 55 readable metadata files with empty tags, 0 of 22 sampled indexed, 556 tests, 13 Beta documents expected to index: all match the saved code review. One cause sentence is unsupported: R3-06 |
| R2-07 | held by owner | Failing query positions for 25 Feb to 27 Mar and 26 to 29 Oct need the test and evaluation logs. I searched the research store for failed-position lines and found none. DELIV text is clean of the "not recorded" label |
| R2-08 | resolved | Table present and labelled as derived. Not re-derived by me; gap to 7.5 now R3-08 |
| R2-09 | resolved | Inference stated with its two supports |
| R2-10 | held by owner | Override count and recorded fields need the pipeline approval history. Related wording point: R3-09 |
| R2-11 | held by owner (quota) / resolved (price) | The account quota needs a quota read. The price part is settled by public price pages: R3-03 |
| R2-12 | resolved | 79.3%, 10 concurrent jobs, no retry, 28 Oct 2026 match the saved note; scope stated |
| R2-13 | resolved | 19 knowledge bases, 18 teams, 9 domains, 20 buckets, about 112K documents match the saved note |
| R2-14 | resolved | I recomputed from the dataset at origin/mainline (22 Oct 2026): 15 rows, 66 to 298 words, mean 168.9. Matches |
| R2-15 | resolved | Timeline is in date order; duplicates merged |
| R2-16 | resolved | The 0.7914 to 0.4729 answer and the mean 0.884 to 0.833 match the saved doc-sync report (I recomputed both means: 0.8839 and 0.8325). Environment wording conflicts: R3-02 |
| R2-17 | resolved | 0.0995 and 0.07 divided by the square root of 15 give 0.026 and 0.018; two times 0.026 is about 0.05 |
| V-01 to V-08 | resolved | I searched for each phrase: none remain |

All R1 questions were closed in round 2 except R1-06, R1-22 and R1-32, which map to R2-07, R2-10 and R2-11 (held by owner).

## Spot-check of facts added in fix round 2

| Fact in DELIV | Source read | Result |
|---|---|---|
| Golden-set edit dates (11 edits) and their order | `git log` of the dataset at origin/mainline | Match: 15 Oct, 27 Oct, 30 Oct, 3 Nov 2025; 9 Dec 2025; 23 Feb, 1 Apr, 15 Jun, 30 Sep, 5 Oct, 20 Oct 2026 |
| Reranker first merge off by default; A/B flag 15 April; flag removed 22 October | Commits ff28150, c0a422d, 6d1e7cd; saved code reviews | Match. The first commit title says "Reranker to all responses" but its code defaults the setting to off; the DELIV is right |
| Parity fix passes the reranker treatment and the guardrail version moves | Commit bc8ba65 | Match (guardrail version 7 to 12) |
| Retrieval settings 10 / 4 / 0.41 / 1.16 / temperature 0.5 | Assistant configuration at origin/mainline | Match |
| Pipeline step timeout 1,800,000 ms, 3 retries, no dependencies | Saved pipeline-step review | Match |
| Beta embedding calls 12.2K to 79.7K | Saved notes; the figure was read from AWS metrics in the prep run | Match; the DELIV already says the link to the federated portal is the team's own knowledge |
| 79.3%, 112K documents, 19 knowledge bases | memory note of 28 Oct 2026 | Match |
| Empty-tags incident figures | Saved code review of the ingestion fix | Match; cause sentence in s13: R3-06 |
| Doc-sync means and the 0.7914 to 0.4729 row | Saved doc-sync report | Match |
| $5 and $25 per million tokens for Opus 4.6 | Public price pages | Match: R3-03 |
| Arithmetic: 82+412+81=575; 66+4+47=117; 47/117=40%; 81/575=14%; 49+33=82; 31/515=6%; 9/48=19%; 0.95^15=46%; 182K x $5 + 42K x $25 = $1.96; 100 days from 24 June to 1 October; 52 days from 9 December to 30 January | Recomputed | All correct |

## Full walk of the prep file

Every section of the prep (0 to 9) and every question (A1 to A15, B1 to B11, C1 to C11, D1 to D9, E1 to E12, F1 to F6, G1 to G4, H1 to H3, I1 to I5, J1 to J3, K1 to K3, L1 to L9, M1 to M6, N1, N2) was walked against the DELIV text. Each can be answered from the metadata alone except E11 (R3-05). Coverage-map rows checked against the DELIV text: 34 (title and bullet; 0; 1; STAR parts; 3.1 to 3.7; A1 to A3, A5 to A7; A8; B2 to B4, B7 to B11; C1 to C11; D5, D7, D8; E5, E6, E11; F1 to F4; G1, G3; H2; I2 to I5; J2, J3; M5). 33 are covered where the map says; E11 is not (R3-05). Skipped prep material is only ownership and coaching (speaker line, K1, who-did-what columns, review log, confirm items, how-to-say column, sources list), which matches RULES section 3.3.

## Consistency

| Where | Issue |
|---|---|
| part 1 s2 vs part 2 s13 vs part 1 s6 | Where the doc-sync test ran: R3-02 |
| part 2 s19 item 17 vs part 2 s12 | Price confirmed or not: R3-03 |
| part 1 s9.3, s9.7, s12, s17 | Three meanings of 112: R3-01 |
| s9.3 "7 to 8 minutes", s10 "10 to 12 minutes", s12 "median 8" | Listed in s22; acceptable |
| Every other figure | Agrees across both part files and with s22 (counts, dates, scores, thresholds, costs) |

## Design details beyond the prep files

Amazon line: every added fact traces to a source (code, saved reviews, saved docs, memory notes or public pages). None contradicts the prep file. Two statements still carry a source gap: the "launch-workflow documents were not affected" cause (R3-06) and the "can still let the scoring Lambda finish" reading of 112 (R3-01).
