# Response round 3: ragas

| ID | What changed | Where | Status |
|---|---|---|---|
| R3-01 | Streak count reworded: 112 = evaluations logged by the scoring Lambda; per-query counts called log counts; "can still finish" sentence removed; 900 s limit writes no result file; 112 (evaluations) stated as unrelated to 112 judge calls per run (15 x 7.5) | part 1 s9.7 | resolved. Exact count of finished runs needs the evaluation logs: not recorded in any source |
| R3-02 | "in Beta" removed from the doc-sync test row; s2, s6, s13 now agree (no environment stated) | part 1 s2 | resolved |
| R3-03 | s19 item 17 now says list price used, invoice not read; Bedrock pricing link added to glossary | part 2 s19, glossary | resolved |
| R3-04 | Compute row: $0.014 rebuilt, rest is the test Lambda, whose memory is not in any source | part 2 s12 | resolved (test Lambda memory: not recorded in any source; needs the pipeline test code or Lambda config) |
| R3-05 | Decision row "Pipeline mechanism" added; coverage-map E11 row fixed | part 2 s18, coverage-map | resolved |
| R3-06 | Cause reworded to the saved fact: application documents, none targeted by the 15 questions; 13 Beta documents also failed | part 2 s13 | resolved |
| R3-07 | Read data stack and config (checkout of 19 Nov 2025): data Lambda sets no token limit, so default 1,000 applies; 3,000 is the assistant service deployment setting and the notebook value | part 1 s8, s9.2 step 8 | resolved |
| R3-08 | Cause of 7.5 vs 13 given as derived: failure paths and token-metric method | part 1 s9.3 | resolved (derived; exact cause needs logs) |
| R3-09 | "None of about 30 pipeline attempts passed" | part 1 s9.7 | resolved. Override count: not recorded in any source (needs pipeline approval history) |
| V3-01 | "Parker, the AI assistant" in both part titles | parts 1, 2 | resolved |
| V3-02 | Phrase moved to first use | 00-context line 9 | resolved |
| V3-03 | Glossary term cell reworded | glossary | resolved |
| V3-04 | "project notes", "usage note" reworded | part 2 s13, s22; 00-context | resolved |
| V3-05 | Notebook-run wording reworded | part 1 s6 | resolved |
| R2-01 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | resolved |
| R2-02 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | resolved (June reranker request share needs the flag dial-up history and stays out of the text) |
| R2-03 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | resolved |
| R2-04 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | resolved |
| R2-05 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | resolved |
| R2-06 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | resolved |
| R2-07 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | not recorded in any source (needs test and evaluation logs) |
| R2-08 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | resolved |
| R2-09 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | resolved |
| R2-10 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | not recorded in any source (needs pipeline approval history) |
| R2-11 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | not recorded in any source (account quota needs a quota read; price part resolved, see R3-03) |
| R2-12 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | resolved |
| R2-13 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | resolved |
| R2-14 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | resolved |
| R2-15 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | resolved |
| R2-16 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | resolved |
| R2-17 | Reviewer marked resolved or held in round 3; no new change except as noted | see R3 rows | resolved |
| V-01 | Reviewer confirmed no phrase remains | none | resolved |
| V-02 | Reviewer confirmed no phrase remains | none | resolved |
| V-03 | Reviewer confirmed no phrase remains | none | resolved |
| V-04 | Reviewer confirmed no phrase remains | none | resolved |
| V-05 | Reviewer confirmed no phrase remains | none | resolved |
| V-06 | Reviewer confirmed no phrase remains | none | resolved |
| V-07 | Reviewer confirmed no phrase remains | none | resolved |
| V-08 | Reviewer confirmed no phrase remains | none | resolved |

Design details added: none beyond the facts above. Earlier held items (R2-07, R2-10, R2-11 quota) stay not recorded in any source: they need live logs, approval history or a quota read.
