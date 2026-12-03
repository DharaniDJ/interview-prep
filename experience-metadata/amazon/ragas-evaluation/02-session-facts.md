# Parker RAGAS Evaluation Gate: Session Facts

Sources: session file ragas-evaluation.md (2026-11-02 to 2026-11-05), portfolio.md (2026-11-08), prep doc section 8 (CONFIRM list), memory projects.md, and checks against saved CRs and live code on 2026-12-02.

## Confirmed by the user

| Date | Session | Fact confirmed |
|---|---|---|
| 2026-11-04 | ragas-evaluation | You wrote the Nova findings doc (Quip QqaaAJ0b8DTl). |
| 2026-11-04 | ragas-evaluation | You wrote the approaches doc (BBZ9Akj5Vtun), the LA Response Quality 1-pager (bpnYAzzZDTDS) and the doc-sync metrics doc (sdtmAtBQXCZx). |
| 2026-11-04 | ragas-evaluation | During the 100-day red streak, deploys went out with two-person (2PR) overrides. |
| 2026-11-04 | ragas-evaluation | Cause of the streak: more knowledge bases were integrated through the federated KB self-service portal, the noise made queries fail, and the evaluation Lambda had no reranker. |
| 2026-11-04 | ragas-evaluation | The query count must come from the code (15). |
| 2026-11-04 | ragas-evaluation | You lowered the thresholds in the process; you did not change RAGAS weights or judge temperature. (The 0.75 change itself is aronlin's CR-250842632, which you approved.) |
| 2026-11-04 | ragas-evaluation | Early failures: you told stakeholders, asked for better ground truths, and the knowledge-base content was updated. This explains the roughly four-week slip from the 2025-09-30 launch. |
| 2026-11-04 to 11-05 | ragas-evaluation | Resume bullet drafts. Final wording given on 2026-11-05: an automated RAGAS release gate on AWS Lambda wired into the CI/CD pipeline as an approval step, using an LLM judge (Amazon Nova, later Claude) to score 15 golden RAG queries on 5 metrics and block prod releases below 0.75 answer correctness. You asked to drop the drift-diagnosis clause and to replace the Amazon-specific term Hydra with a generic term. |
| 2026-11-08 | portfolio | Portfolio site uses "RAGAS gate: 15 queries, not 30+" and "0.75 gate" as a hero number; internal names replaced with public wording (for example Parker becomes "the GenAI assistant"). |
| 2026-11-02 | ragas-evaluation | Requested AWS metrics read-only with role IibsAdminAccess-DO-NOT-DELETE; nothing modified. |

## Corrections made during prep (wrong, then right)

| Wrong (bullet or draft) | Right | Source |
|---|---|---|
| "30+ queries" | 15 golden queries in every dataset version; all 515 full runs used 15 rows | prep doc section 0; live CSV counted now: 15 rows |
| "Amazon Nova as critic" for the gate | Nova Micro was only the first judge (notebook 2025-08-27, first Lambda 2025-10-07). Claude 3.7 Sonnet replaced it on 2025-10-15, before the pipeline step merged on 2025-10-23. Later Sonnet 4.5 and Opus 4.6. | CR-217790660, CR-226178119, CR-228235015 |
| "mandatory quality gate before every production release" | Required Hydra step in Beta of the knowledge-base ingestion pipeline only. The Parker service pipeline has no RAGAS step. A 2PR override can skip it. | pipelineStages.ts; prep |
| Draft: the prompt bug caused the red streak by itself | The prompt gap existed from 2025-10-30 and the gate still passed 52 times; the trigger was the federated KB noise plus no reranker in the eval path | prep review round 1 and your answers |
| Draft: "you ran the 10-run tests and picked 0.75" | 0.8 came from Nitish's results doc; aronlin lowered it to 0.75. You wrote the Nova findings doc [you said later] and coded the rule. | CR-250842632; prep |
| Draft: "gate stopped two bad changes" | Cannot be proved. The Sonnet 4.6 move reached prod through the Parker pipeline, which has no gate. | prep |
| Draft: batches of 3 keep it under 5 requests per minute | Not true: a run makes about 110 to 140 judge calls in about 7 to 8 minutes. What fixed the errors was cutting workers from 32 to 4. | prep; code comment still says "respect 5 RPM" |
| Draft: "all KB content goes through this pipeline" | Console Registry content is loaded another way and is not covered | prep; doc bpnYAzzZDTDS comment by Prashant Brahme |
| Prep text treats 0.8 as the only recommended threshold | The Nova findings doc (Quip QqaaAJ0b8DTl) recommended a balanced 0.75 / 0.7; the code lowered correctness to 0.75 and kept relevancy at 0.8 | Quip QqaaAJ0b8DTl; CR-250842632 |
| Prep text: "Q7 correctness 0.20 to 0.71" | The CR states Q7 answer relevancy 0.00 to 0.82 (passes at 0.8) and Q9 correctness 0.26 to 1.00. The 0.20 to 0.71 correctness figure is from the prep run's logs and was not re-found in the CR. | CR-309363745 |
| Prep text: Hydra step "30 min, 3 retries" found in live pipelineStages.ts | Not in the live file; found in the generated workflow step in CR-229963391's pipeline diff (timeout=1800000, retries=3) | CR-229963391 |
| Prep guess: CR-315553243 removed the reranker weblab "most likely because it became the default" | The CR says weblab cleanup after treatment T1 ran at 100% for a month | CR-315553243 |

## Ownership facts

| Fact | Basis |
|---|---|
| nvchinta authored the spike, data Lambda, evaluation Lambda and infra, Hydra test and retry, pipeline step, timeouts and Python upgrades, Sonnet 4.5 judge, drift fix | CRs; 12 are saved in the store |
| nitsekar (Nitish Sekar) built the earlier notebook POC, wrote the evaluation strategy and first thresholds, and approved most of the CRs | docs; CR reviewers |
| aronlin lowered the correctness bar to 0.75 | CR-250842632 |
| sindhugi changed the Parker prompt, reranker gating, Sonnet 4.6, Opus 4.6 judge, weblab removal | CRs |
| vibhuvt wrote the reranker code and owns federated knowledge bases | CR-261179085; prep |
| The package owner is manager bisib on the DA-Launch-Acceleration team | store package files |
| The gate has no named owner and no alarm | prep; code shows no metric emission |

## Numbers the user gave or approved

| Number | Meaning | Basis |
|---|---|---|
| 15 | Golden queries | you said (use the code) |
| 0.75 | Correctness minimum (relevancy fallback 0.8) | CR; you approved CR-250842632 |
| 2PR | Override used during the streak (count unknown) | you said |
| about four weeks | Slip from the 2025-09-30 launch to the first gate run in late October | you said (told stakeholders, updated ground truths) |
| 100 days, 52 days, 30 days | Red streak lengths | prep AWS-log numbers, not typed by you; you confirmed the cause of the long one |
| Beta Titan embedding calls 12.2K (May 2026) to 79.7K (June 2026) | Evidence of the ingestion jump | memory note says "confirmed by nvchinta"; the figure itself is from AWS logs read by the prep run |
| About $2 per run | Judge cost with Opus | not approved: price still needs confirming (open item 10) |

## Open questions still unanswered

The prep doc's CONFIRM items 8 to 13 were still open when the session ended on 2026-11-05. No later session in the files I read answers them. One was answered by a saved CR.

| # | Question | Status |
|---|---|---|
| 8 | What did you do to push DC-6465 (separate docs pipeline)? | Open. DC-6465 only appears as a ticket id in doc bpnYAzzZDTDS and the prep doc. |
| 9 | A stronger "Have Backbone" story | Open. The only example so far is the reply to the automated reviewer about skipping failed batches. |
| 10 | Opus 4.6 Bedrock list price for the cost numbers | Open |
| 11 | Why the fix took until day 100: when you started looking, and whether someone asked you | Open |
| 12 | Why CR-315553243 removed the reranker weblab from the eval path | Answered by the CR: weblab cleanup after T1 100% for a month; the eval path call was updated at the same time. Not asked of you. |
| 13 | Is there a ticket for gate alarms or a parity test | Open. No ticket found in saved sources. |
| New | Cause of the 30-day streak (2026-02-25 to 03-27) | Not found in saved sources |
| New | Whether the retry `failed_indexes` refer to subset positions (inferred from code) | Not tested |
| New | Whether the 2025-10-23 pipeline step merge or the 2025-10-27 first run is the right "gate went live" date | Merge date is in CR-229963391; first run date is from logs only |

## Session log

| Date | Asked | Produced |
|---|---|---|
| 2026-11-02 | Full explanation of the RAGAS bullet as STAR speech with lessons, question bank, critic review loops, AWS metrics read-only, scan commits of nvchinta, nitsekar, sindhugi, vibhuvt, save all docs, packages and pipelines | 7 read-only helpers; draft, three round-1 critics, v2, two round-2 critics; final doc ragas-evaluation-gate.md; memory index in projects.md |
| 2026-11-04 | Answers to CONFIRM items 1 to 7 | Doc updated (STAR result, 100-day streak story, thresholds, deadline slip) |
| 2026-11-04 | One resume bullet with action verbs and numbers, one sentence | Bullet starting "Engineered" with 15 queries, 5 metrics, 0.75 |
| 2026-11-04 | Upload of the action verbs PDF | Re-written bullet |
| 2026-11-05 | 3 more bullet options | Options starting "Instituted", "Diagnosed", "Integrated" |
| 2026-11-05 | One technically strong bullet that includes everything | Bullet with drift diagnosis |
| 2026-11-05 | Remove the drift clause; replace Hydra with a generic term | Bullet with "CI/CD pipeline as an approval step" |
| 2026-11-08 | Portfolio site update using the pinned chats | RAGAS gate content with 15 queries and the 0.75 gate as a hero number |
| 2026-12-02 | Metadata folder for this project (this task) | 00-overview.md, 01-flows.md, 02-session-facts.md |
