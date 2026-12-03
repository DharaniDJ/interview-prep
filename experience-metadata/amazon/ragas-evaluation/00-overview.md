# Parker RAGAS Evaluation Gate: Overview

Basis labels used in this file: **[code]** read in live code on 2026-12-02 (branch mainline), **[CR]** read in a saved CR, **[doc]** read in a saved Quip/Chorus doc, **[prep]** taken from the prep doc without re-checking, **[you said]** stated by nvchinta in a chat, **[AWS-prep]** AWS or log numbers the earlier prep run read on 2026-11-02 (not re-read now), **[inferred]** my own inference.

## Header

| Field | Value |
|---|---|
| Company / org / team | Amazon / Digital Acceleration org / Digital Central team (ClientX). Package owner team DA-Launch-Acceleration, owning manager bisib [store package files]. |
| Product | Parker, the Digital Central GenAI assistant (a RAG chatbot on Amazon Bedrock). This project is the automated RAGAS quality gate for Parker answers, wired into the knowledge-base ingestion pipeline. |
| nvchinta's role | Built the gate end to end: design spike (Quip SbgKAtVAPVgw), evaluation data Lambda (CR-224720447), RAGAS evaluation Lambda and infra (CR-226178119, CR-227748688, CR-228235015, CR-229657460, CR-240352209, CR-309431578), Hydra test with retry (CR-230983954), pipeline step (CR-229963391), judge upgrade to Sonnet 4.5 (CR-253674620), and the eval prompt and reranker parity fix (CR-309363745). 12 CRs authored by nvchinta are saved in the store for this project [CR]. The prep doc says "about 20" and memory says "about 25 CRs"; those larger counts were not re-counted here. nvchinta confirmed on 2026-11-04 that they authored the Nova findings doc, the approaches doc, the LA 1-pager and the doc-sync metrics doc [you said]. |
| Main authors (alias and area) | nvchinta: gate Lambdas, tests, pipeline step, judge changes until Sonnet 4.5, drift fix. nitsekar (Nitish Sekar): RAGAS notebook POC, evaluation strategy, first thresholds, ground-truth edit CR-256030606, reviewer on most CRs. aronlin: lowered correctness bar to 0.75 (CR-250842632). sindhugi (Sindhu): Parker prompt changes, reranker weblab, Sonnet 4.6 migration, Opus 4.6 judge, weblab removal. vibhuvt (Vaibhav Tyagi): reranker code (CR-261179085), reviewer of the pipeline step, owner of federated KBs. jainrain: re-enabled documentation ingestion (CR-227755254). Full names come from doc comments and the prep doc; alias-to-name pairs are [inferred]. |
| Dates | Strategy doc Jul 2025 [doc H2A2AS00PUKZ]. Notebook with Nova judge 2025-08-27 [CR-217790660]. Baseline results 2025-09-11 [doc VYrkAOBc8Lg3]. Spike decision 2025-09-26 [memory]. Data Lambda merged 2025-09-29 and 2025-10-01 [CR-224720447]. Evaluation Lambda merged 2025-10-03 to 2025-10-07 [CR-226178119]. Pipeline step merged 2025-10-23 [CR-229963391]. Retry test merged 2025-10-28 [CR-230983954]. Threshold to 0.75 on 2026-01-30 [CR-250842632]. Drift fix merged 2026-10-01 [CR-309363745]. Opus 4.6 judge merged 2026-10-21 [CR-314912629]. |
| Status | Runs in Beta only: account 148761638044, us-west-2 [code: `if (!pipelineStage.isProd)` in DigitalCentralGenAIAssistantCDK lib/pipeline/pipelineStages.ts]. Gate step lives in the Beta stage of the DigitalCentralDataIngestionJavaLambda pipeline [code]. Still flaky as of 2026-10-29 [AWS-prep]. |
| Packages | DigitalCentralGenAIEvaluationLambda, DigitalCentralEvaluationLambdaTests, DigitalCentralGenAIAssistant (evaluation_handler, dataset, notebook), DigitalCentralGenAIAssistantCDK (lib/evaluation), DigitalCentralDataIngestionJavaLambdaCDK (lib/pipeline/pipelineStages.ts), DigitalCentralGenAIAssistantTests, DigitalCentralChatbotApplication (2024 POC), DigitalAccelerationDocumentation (the docs that feed the KB) |
| Pipelines | DigitalCentralDataIngestionJavaLambda 7437491 (holds the gate step "Digital Central Evaluation Test"); DigitalCentralGenAIAssistant 7583510 (builds and deploys the two Lambdas, no RAGAS step); DigitalCentralRegistry 7437352 (no RAGAS step) [memory, prep] |
| Stages and AWS accounts | Beta 148761638044 us-west-2. Prod 329599655856 us-east-1. The evaluation stacks are not deployed to prod [code, prep]. |

## 1 What it is

Parker is a RAG chatbot in the Digital Central portal. It retrieves chunks from a Bedrock knowledge base (KB) and a Claude model writes the answer. Many teams write documents into the KB, so one change to the docs can change Parker's answers. The RAGAS gate asks Parker 15 fixed launch questions with the same code path as production, scores each answer with five RAGAS metrics using an LLM as judge, and returns pass or fail. It runs as a required Hydra test step in the Beta stage of the knowledge-base ingestion pipeline, so promotion to prod waits for it. A failed gate can be bypassed with a two-person (2PR) override [doc bpnYAzzZDTDS comment by nitsekar; you said 2PR overrides were used]. The judge was Amazon Nova Micro at first and is Claude Opus 4.6 now [code].

## 2 Problem and goals

| | Before | After |
|---|---|---|
| Quality check | A RAGAS notebook (test/evaluation/ragas.ipynb) that a person ran by hand [doc VYrkAOBc8Lg3] | Automatic run on every ingestion-pipeline deploy; no human needed to start it [CR-229963391] |
| Blocking | Nothing stopped a bad doc or config change from reaching prod | Pipeline stops at the Beta step when any query fails the rule [code] |
| Parity with prod | Notebook, separate prompt copy | Data Lambda reuses Parker's KB service, model service and prompt constant [code] |
| Goal stated in docs | Proactive guardrail. The 1-pager says there was no data yet that quality would drop; "we are just being proactive as our knowledge base grows" (nvchinta) [doc bpnYAzzZDTDS] | Keep Parker's answers to the 15 launch questions stable as new service docs are ingested |
| Out of scope | Grading the service docs themselves, multi-turn chats, tool calls [doc bpnYAzzZDTDS; prep] | Same |

## 3 Users and use cases

| User | Use case | Basis |
|---|---|---|
| Developers of the ingestion pipeline | See pass or fail before prod; open the results CSV when it fails | [doc bpnYAzzZDTDS, prep] |
| On-call | Check which queries failed, whether the docs package changed, whether retrieval picks wrong docs; fix doc, ground truth or retrieval settings, or use a 2PR override | [doc bpnYAzzZDTDS] |
| Parker developers | Run the same Data Lambda and RAGAS notebook locally when changing prompt or model, and paste results into the CR | [CR-310646237, CR-314912629] |
| Doc-writing teams (DA service teams) | Their documentation commits flow through the same pipeline and can fail the gate | [doc BBZ9Akj5Vtun] |
| PM and SMEs (Prashant Brahme, Hesham Darwish, Muralikrishnan) | Review ground-truth answers | [prep; Prashant seen in doc comments] |

## 4 Architecture

| Component | Package | Language | Job |
|---|---|---|---|
| Gate Hydra test `EvaluationIntegrationTest.testEvaluationLambdaWithRetry` | DigitalCentralEvaluationLambdaTests | Java 21 (JUnit, Hydra runtime java21, compute Lambda) | Invokes the evaluation Lambda with an empty event, retries once with failed indexes, fails the pipeline step if still failing [code] |
| Pipeline step "Digital Central Evaluation Test" | DigitalCentralDataIngestionJavaLambdaCDK, `lib/pipeline/pipelineStages.ts` | TypeScript (CDK) | Builds the HydraJavaJUnit step, adds it to the Beta "Hydra Tests" approval workflow, grants the Hydra role `lambda:InvokeFunction` on `*` [code]. Step generated with timeout 1800000 ms and retries 3 [CR-229963391 diff]. |
| `EvaluationLambdaFunction` | DigitalCentralGenAIEvaluationLambda | Python 3.12 container image (public Lambda base python:3.12), ARM64, 2048 MB, 900 s | Gets data, runs RAGAS (5 metrics), saves CSV, applies pass rule [code] |
| `EvaluationDataLambdaFunction` | DigitalCentralGenAIAssistant, `src/digital_central_gen_ai_assistant/evaluation_handler` | Python (DEFAULT_PYTHON_RUNTIME), ARM64, 1024 MB, 900 s | Reads the 15 questions, retrieves KB chunks, builds the Parker prompt, streams the Parker model answer, writes the data CSV to S3 [code] |
| `EvaluationStack`, `EvaluationDataStack` | DigitalCentralGenAIAssistantCDK, `lib/evaluation/` | TypeScript (CDK) | Lambdas, two S3 buckets, IAM; deployed only when `!isProd` [code] |
| Golden set | DigitalCentralGenAIAssistant, `datasets/evaluation_dataset.csv` | CSV (columns query, ground_truth) | 15 question and ground-truth rows [code] |
| Notebook | DigitalCentralGenAIAssistant, `test/evaluation/ragas.ipynb` | Jupyter | Manual runs for prompt or model changes [CR-217790660, CR-310646237] |
| Parker services reused | DigitalCentralGenAIAssistant `websocket_handler/services/knowledge_base.py`, `model.py`, `constants.py` | Python | KB retrieval with reranker, `converse_stream_events`, `RESPONSE_GENERATION_PROMPT` [code] |

```
DigitalCentralDataIngestionJavaLambda pipeline (Beta stage, approval workflow "Hydra Tests")
  step "Digital Central Evaluation Test"  (HydraJavaJUnit, java21, Lambda)
    EvaluationIntegrationTest  --invoke {}-->  EvaluationLambdaFunction (Docker, ragas 0.2.13)
                                                  --invoke {query_indexes?}-->  EvaluationDataLambdaFunction
                                                       read datasets/evaluation_dataset.csv (15 rows)
                                                       per row: KB retrieve (rerank) -> prompt -> guardrail -> ConverseStream (Parker model)
                                                       write evaluation_data.csv  -> S3 parker-evaluation-data-<acct>-<region>
                                                  <-- {s3_key}
                                               read + delete evaluation_data.csv
                                               RAGAS: faithfulness, context_precision, context_recall, answer_relevancy, answer_correctness
                                                      batches of 3, 4 workers, judge = Bedrock (Opus 4.6), embeddings = Titan v2
                                               write evaluations/eval_metrics_<ts>.csv -> S3 parker-evaluation-results-<acct>-<region>
                                               rule per row: correctness >= 0.75 OR relevancy >= 0.8
                                          <-- {statusCode, message, evaluation_successful, failed_indexes?}
    if failed and <= 6 failed: invoke again with {query_indexes: "<failed>"}; retry must pass
  Prod stage waits for all Beta approval steps
```

## 5 Data model

| Item | Where | Keys and columns | Example |
|---|---|---|---|
| Golden set | `datasets/evaluation_dataset.csv` in DigitalCentralGenAIAssistant | Columns `query`, `ground_truth`. Index = zero-based row position, used as `query_indexes`. 15 rows [code, counted by reading the file]. | Row 0 query: "how do I launch a new digital subscription?" |
| Evaluation data file | S3 bucket `parker-evaluation-data-<account>-<region>`, fixed key `evaluation_data.csv`, overwritten on each run [code constants.py] | Columns `question`, `answer`, `contexts` (JSON list of strings), `ground_truth` | One row per query; contexts = up to 4 chunk texts |
| Results file | S3 bucket `parker-evaluation-results-<account>-<region>`, key `evaluations/eval_metrics_<iso timestamp>.csv`; versioned, 30-day expiry for current and old versions, SSL only, block public access, RETAIN [code] | Columns `user_input`, `response`, `faithfulness`, `context_precision`, `context_recall`, `answer_relevancy`, `answer_correctness` | 15 rows per full run (batch frames are concatenated) |
| Data Lambda event | Lambda payload | Optional `query_indexes`: comma-separated integers as a string, for example "2,5" [code, CR-229657460] | `{}` for a full run |
| Data Lambda response | Lambda return | `{statusCode: 200, body: {"s3_key": "evaluation_data.csv"}}`; 404 if dataset missing, 400 for bad indexes, 500 for other errors [code] | |
| Evaluation Lambda event | Lambda payload | Optional `query_indexes` (string) [code] | `{"query_indexes": "7,9"}` |
| Evaluation Lambda response | Lambda return | `statusCode`, `message`, `evaluation_successful` (bool), `failed_indexes` (comma string, only when rows failed) [code] | `{"statusCode":200,"message":"Failed criteria for 2 queries","evaluation_successful":false,"failed_indexes":"7,9"}` |
| Ground-truth question order (index: topic) | derived from the CSV | 0 launch steps; 1 product types; 2 tax process; 3 accounting artifacts; 4 steps before launch; 5 GLPG vs GLPL; 6 time to set up GLPG; 7 payment preference name; 8 standard vs non-standard launch; 9 Mexico seller of record; 10 India standard marketplace; 11 TRD for IAP; 12 ARK vs Axon; 13 onboard to Axon or ARK; 14 DA onboarding dependencies [code] | The prep doc's Q7 (payment preference name) and Q9 (Mexico seller of record) match these zero-based positions |

## 6 APIs and contracts

| Operation | Caller | Input | Output | Package and file |
|---|---|---|---|---|
| Invoke evaluation Lambda | Hydra test (`LambdaClient`, socket and API timeouts 15 min) | `{}` or `{"query_indexes": "..."}` | JSON above | DigitalCentralEvaluationLambdaTests `EvaluationIntegrationTest.java`, `BaseLambdaIntegrationTest.java`, `TestConstants.java` (function name `EvaluationLambdaFunction`) |
| Invoke data Lambda | Evaluation Lambda (`boto3 lambda.invoke`, RequestResponse) | `{}` or `{"query_indexes": "..."}` | `{statusCode, body.s3_key}` | DigitalCentralGenAIEvaluationLambda `utils/lambda_utils.py` |
| Bedrock Retrieve | Data Lambda | KB id, query, `numberOfResults` 10, search type HYBRID, reranking config | Retrieval results | DigitalCentralGenAIAssistant `knowledge_base.py` |
| Bedrock ConverseStream | Data Lambda (via `ModelService.converse_stream_events`) | system prompt, user message, guardrail config, `inferenceConfig` (maxTokens, temperature 0.5) | Stream events | `model.py` |
| Bedrock InvokeModel (judge, embeddings) | RAGAS through langchain-aws `ChatBedrock` and `BedrockEmbeddings` | judge model id, max tokens 12000; embeddings Titan v2 | Scores | `evaluation_utils.py` |
| S3 GetObject, DeleteObject, PutObject | Evaluation Lambda | data bucket and results bucket | CSV | `s3_utils.py` |

## 7 Config, flags and environments

| Name | Value | Where | Basis |
|---|---|---|---|
| `CRITIC_LLM_MODEL_ID` | `us.anthropic.claude-opus-4-6-v1` | Evaluation Lambda env in `lib/evaluation/evaluationStack.ts`; also Parker AppConfig default | [code] |
| `EVALUATION_CRITIC_MAX_TOKENS` | 12000 | same | [code] |
| `EMBEDDING_MODEL_ID` | `amazon.titan-embed-text-v2:0` | same | [code] |
| `EVALUATION_RESULTS_BUCKET`, `EVALUATION_DATA_BUCKET`, `EVALUATION_DATA_LAMBDA`, `AWS_REGION` | set by the stack | same. `AppConfig` raises a configuration error (statusCode 500) if any of the seven variables is missing [code config.py] | [code] |
| `BEDROCK_GUARDRAIL_ID`, `BEDROCK_GUARDRAIL_VERSION` | imported from the guardrail stack export `<stage>-bedrock-guardrail-id` and `...-version-v6`; code default version 12 | Data Lambda env | [code; CR-309363745 moved the default 5 to 12] |
| `POWERTOOLS_LOG_LEVEL` | from `getEnvironmentConfig` | both Lambdas | [code] |
| Parker retrieval and model config used by the Data Lambda | `NO_OF_CHUNKS_RETRIEVED` 10, `NO_OF_CHUNKS_USED` 4, `KB_SEARCH_TYPE` HYBRID, `RETRIEVAL_RELEVANCE_THRESHOLD` 0.41, `GLOSSARY_RERANK_COEFF` 1.16, `RERANKER_MODEL_ID` `cohere.rerank-v3-5:0`, `MODEL_ID` `us.anthropic.claude-sonnet-4-6`, `TEMPERATURE` 0.5, `MAX_TOKENS` default 1000 | `websocket_handler/config.py` defaults | [code]. The deployed MAX_TOKENS is 3000 per CR-310646237 (env.ts); not re-read in env.ts. |
| Weblab `DIGITAL_CENTRAL_PARKER_RERANKER_1396467` | Removed on 2026-10-22; reranking now always runs when no retrieval filter | CR-267617455 added it, CR-315553243 removed it | [CR] |
| Pass rule defaults | `min_correctness_score` 0.75, `min_relevancy_score` 0.8 | `validate_evaluation_metrics` | [code] |
| RAGAS runtime | `ragas==0.2.13`, `langchain-aws==0.2.25`, `datasets==2.19.1`, `pandas==2.2.3`, `numpy==1.26.4`, `pyarrow==14.0.2`, `aws-lambda-powertools==3.20.0` | `configuration/requirements.txt` | [code] |
| Judge client | `read_timeout=90`, `total_max_attempts=1` (standard mode); Lambda client `read_timeout=900`, `connect_timeout=10`; `RunConfig(max_workers=4)`; batch size 3; each batch padded to at least 60 s | `utils/evaluation_utils.py` | [code] |
| Stages | Beta (account 148761638044, us-west-2) only. Prod account 329599655856 us-east-1 has no evaluation stacks. | pipeline files | [code, prep] |
| ACS tables, weblabs for the gate itself | none found | | not found |
| Personal stacks | `DigitalCentralGenAIAssistant-EvaluationData-personal`, `...-Evaluation-personal` in `lib/personalStacks.ts` | | [code search] |

## 8 Metrics and numbers

Run counts and AWS figures were read by the earlier prep run on 2026-11-02 with a read-only role. They were not re-read for this file. Code and CR numbers were checked now.

| Number | Meaning | Source | Date |
|---|---|---|---|
| 15 | Golden queries; 5 metrics per query (75 scores per run) | [code] dataset; prep logs "Starting evaluation on 15 rows" for 515 of 515 full runs | 2026-12-02; Nov 2025 to Oct 2026 |
| 0.75 / 0.8 | Correctness minimum, then relevancy fallback minimum, per query | [code]; CR-250842632 | since 2026-01-30 |
| 0.8 / 0.8 | Earlier rule | CR-226178119; doc VYrkAOBc8Lg3 | Oct 2025 to Jan 2026 |
| 6 | Maximum failed queries for which the test retries | [code] | 2025-10-28 |
| 3 plus 1 | Pipeline step retries (3) on top of the in-test retry (1) | CR-229963391 diff; [code] | |
| 345 MB vs 250 MB | Unzipped bundle size vs Lambda zip limit; reason for the container image | [doc SbgKAtVAPVgw] | Sep 2025 |
| ~515 full runs, ~454 retry runs, ~1,141 Lambda calls | Evaluation Lambda usage | [AWS-prep] | Nov 2025 to Oct 2026 |
| 575 Hydra runs: 82 passed, 412 failed, 81 timed out | Full gate history | [AWS-prep] | 2025-10-27 to 2026-10-29 |
| ~207 attempts, ~82 passed (~40%) | Attempt grouping is the prep run's inference | [AWS-prep] | same |
| Red streaks 52 days, 30 days, 100 days | 2025-12-09 to 2026-01-30; 2026-02-25 to 2026-03-27; 2026-06-24 to 2026-10-01 | [AWS-prep] | |
| 117 Hydra runs in the 100-day streak: 66 score failures, 4 data-file failures, 47 timeouts | Streak composition | [AWS-prep] | |
| Q9 failed 112 of 112, Q7 110 of 112 in the streak | The two stuck queries | [AWS-prep] | |
| Q7 relevancy 0.00 to 0.82, Q9 correctness 0.26 to 1.00 | Effect of the drift fix on the notebook run | [CR-309363745 description] | 2026-09-30 |
| ~8 min p50, ~12.5 min p90 full run; 81 of 575 Hydra runs (14%) timed out at ~900 s | Duration | [AWS-prep] | |
| ~112 judge calls per full run; ~$2 per run with Opus (assumed list price, unconfirmed); ~$100 to $150 per month | Cost estimate | [AWS-prep] | Oct 2026 |
| ~15% of rows fail the rule; 38% of rows pass only via the relevancy fallback; 6% of first runs fully clean (19% with Opus) | Row-level quality | [AWS-prep] | Oct 2026 |
| 100% line coverage (185 of 185 lines) of the Evaluation Lambda; CR required coverage 90% | Test coverage | [prep]; CR-226178119 (90% threshold) | Oct 2025 |
| 0.957 / 0.963 / 1.0 / 0.725 / 0.852 | Sep 11 2025 baseline: faithfulness, context precision, context recall, relevancy, correctness (prep's summary) | [prep from doc VYrkAOBc8Lg3] | 2025-09-11 |
| Correctness std dev about 0.1 for one query over 10 runs (0.0995) | Judge noise | [prep from doc VYrkAOBc8Lg3] | Sep 2025 |
| Nova Micro 10-run test: India query failed 10 of 10, Mexico SOR 9 of 10 | Reason the bar looked too strict | [doc QqaaAJ0b8DTl] | undated, Oct 2025 |
| Beta Titan embedding calls 12.2K (May 2026) to 79.7K (Jun 2026) | Evidence for the late-June ingestion jump | [AWS-prep; memory projects.md] | May to Jun 2026 |
| 6 min 40 s for 15 queries, 400 s, about $0.0067 Lambda per run | Early estimate for the Lambda vs Fargate choice | [doc bpnYAzzZDTDS] | Sep 2025 |

## 9 Testing, rollout and operations

| Topic | Facts | Basis |
|---|---|---|
| Unit tests | Evaluation Lambda tests cover config, clients (`test_initialize_clients` checks timeouts), selective query evaluation, failure messages; coverage threshold 90% in CR-226178119; Parker package 295 tests at 98.10% coverage in Oct 2026 | [CR-226178119, CR-228235015, CR-310646237] |
| Local testing | Docker buildx on ARM64 with QEMU, `docker run` on port 9000, `curl` invoke, README guide; `--stop-timeout 900` and `AWS_LAMBDA_FUNCTION_TIMEOUT=900` | [CR-227748688, CR-240352209] |
| Gate test | `EvaluationIntegrationTest`; Hydra run tested with `hydra clone` on pipeline DigitalCentralDataIngestionJavaLambda step "Digital Central Evaluation Test" | [CR-230983954] |
| Rollout order | Data Lambda first (Sep 29 to Oct 1 2025), evaluation Lambda (Oct 3 to 7), ARM64 fix (Oct 13), Claude 3.7 judge (Oct 15), pipeline step (Oct 23), retry test (Oct 28) | [CRs] |
| Launch use | Parker launched 2025-09-30 using notebook results of 2025-09-11; the gate shipped about four weeks later [you said, prep] | [prep] |
| Alarms and dashboards | None on the gate in either account; the IAM role allows `cloudwatch:PutMetricData` but the code does not emit metrics [code: no PutMetricData call in the evaluation package files read; prep: `describe-alarms` returned none] | [code, AWS-prep] |
| Rollback | Revert the CR; or use a 2PR override at the pipeline; no separate off-switch for the gate | [CR-309363745 risk note; doc bpnYAzzZDTDS] |
| On-call procedure | Check changed packages (did the docs package change), check whether retrieval picked wrong docs, adjust chunk count, thresholds or dedup, or ask the owning team to fix the doc; on-call approves promotion once metrics recover | [doc bpnYAzzZDTDS] |
| Not deployed to prod | `!isProd` guard in CDK | [code] |

## 10 Incidents, bugs and fixes

| Date | What broke | Cause | Fix CR | Who |
|---|---|---|---|---|
| 2025-10-13 | Evaluation Lambda failed with an entry point error in the console | No architecture set, so Lambda used x86_64, but the pipeline uses AL2_AARCH64 | CR-227748688 | nvchinta |
| 2025-10-15 | Nova Micro judge gave unstable scores; Claude 3.7 with 12K tokens timed out under the shared 15 s Bedrock timeout | Judge noise; shared client timeout | CR-228235015 (separate critic client, read timeout 50 s) | nvchinta; nitsekar objected to raising the shared timeout |
| 2025-10-30 | Eval prompt drift begins: prod prompt got `{kb_context}`, eval path kept appending context and sent the placeholder as literal text | Prompt change in the service not mirrored in the eval path | fixed later by CR-309363745 | introduced by CR-231404216 (sindhugi); fixed by nvchinta |
| Dec 2025 | 27 Lambda timeouts at 900 s while Claude 3.7 was slow; "service unavailable" errors with 32 workers | Too many concurrent Bedrock calls | CR-240352209 (workers 32 to 4, read timeout 90 s, Python 3.10) | nvchinta |
| 2025-12-09 to 2026-01-30 | 52-day red streak; Q1 (product types) and Q9 failed repeatedly | Correct answers missing small ground-truth details | CR-250842632 (0.8 to 0.75) | aronlin, nvchinta approved |
| 2026-02-23 | ARK vs Axon row failing (relevancy 0.521, correctness 0.668) | Ground-truth wording | CR-256030606 (relevancy 0.996 and correctness 0.746 locally after) | nitsekar |
| 2026-02-25 to 2026-03-27 | 30-day red streak | cause not found in saved sources | none identified | |
| 2026-06-24 to 2026-10-01 | 100-day red streak; Q9 and Q7 failed in nearly every run | You said: more KBs joined through the federated KB self-service portal and added retrieval noise, and the eval path had no reranker. Code facts: eval prompt placeholders unfilled since 2025-10-30; eval did not send the reranker treatment that prod had since Mar to Apr 2026 | CR-309363745 (prompt `.format`, reranker on, Q7 and Q9 ground truths), CR-309431578 | nvchinta |
| 2026-09-30 to 2026-10-01 | Packaging step failed on the Parker pipeline | Dockerfile pinned Python 3.10 but the version set default moved to 3.12 | CR-309431578 (Python 3.12, numpy 1.26.4, pandas 2.2.3) | nvchinta |
| 2026-10-05 to 2026-10-19 | Gate passed 3 of 54 runs after Parker moved to Sonnet 4.6 | Model change, older judge, stale ground truths all in the window | CR-314912629 (Opus 4.6 judge, 3 ground truths) | sindhugi; nvchinta approved |
| Oct 2026 | Fixed S3 key `evaluation_data.csv` can collide when runs overlap (4 "Failed to retrieve evaluation file details" errors) | Fixed key by design (CR-224720447 review) | not fixed | [AWS-prep] |

## 11 Decisions and trade-offs

| Decision | Chose | Rejected | Why | Source |
|---|---|---|---|---|
| Framework | RAGAS 0.2.13 with Bedrock models | Bedrock Evaluations | RAGAS used by other teams; Bedrock RAG eval was in preview with fewer retrieval metrics [prep]; RAGAS recommended in the 2024 POC doc | doc 5QnhAJ6NOVET, prep |
| Compute | Lambda container image (up to 10 GB) | Zip Lambda with layers (345 MB over the 250 MB limit); Lambda + Hydra on Fargate (approach 2); ECS service (approach 4, no POC) | Fast to ship for the Sep 30 launch, reusable by the ingestion step functions, serverless cost | doc SbgKAtVAPVgw (Phyllis Jin and Rainy Jain pushed option 3; nitsekar wanted a design the registry ingestion could reuse) |
| Two Lambdas | Data Lambda in the Parker package, scoring Lambda in its own package | One Lambda | Keep heavy RAGAS libraries out of the user-facing package; reuse Parker code | CR-224720447 reply by nvchinta |
| Invoke path | Direct Lambda invoke from the Hydra test | API Gateway | Not required; direct invoke is simpler | doc SbgKAtVAPVgw comment by nvchinta |
| Where to gate | Beta approval step in the ingestion pipeline | Separate docs pipeline (approach 1), post-ingestion Step Functions step with desync (approach 3), manual approval | Fastest; docs flow through this pipeline; the Daniel Saw concern that a bad doc blocks code deploys was raised and filed as DC-6465 | doc BBZ9Akj5Vtun; prep |
| Pass rule | Per query: correctness at least 0.75 or relevancy at least 0.8 | Averages; all five metrics must pass | One bad answer cannot hide in an average; relevancy as fallback for short ground truths | doc VYrkAOBc8Lg3; code |
| Threshold | 0.75 (from 0.8) | keep 0.8; the findings doc suggested 0.75 / 0.7 | Correct answers failed on missing ground-truth detail | CR-250842632; doc QqaaAJ0b8DTl |
| Judge | Nova Micro, then Claude 3.7, Sonnet 4.5, Opus 4.6 | keep Nova | Stability, token limit, avoid a Sonnet judge on Sonnet answers | CRs 228235015, 253674620, 314912629 |
| Retry | Retry only failed indexes once; skip retry above 6 failures | Retry all 15; std-dev check | Cheaper; nvchinta expected 1 or 2 noisy failures | CR-230983954 |
| Parallelism | 4 workers, batches of 3, 60 s pacing | 32 workers | Fewer Bedrock errors and timeouts | CR-240352209; code comment "respect 5 RPM" |
| Golden set | 15 questions from the launch domain | SME questions for every domain | Sampling is practical; each question costs judge calls | doc H2A2AS00PUKZ; comment by nitsekar in doc bpnYAzzZDTDS |
| Results store | S3 CSV | DynamoDB, CloudWatch metrics | Easy to read by people | prep |

## 12 Known gaps and limits

| Gap | Basis |
|---|---|
| No parity test that compares the eval prompt and retrieval settings with prod; the drift can come back | [prep; code shows only the same constant is reused] |
| Judge temperature is not set (`model_kwargs` has only `max_tokens`) | [code] |
| No alarms and no emitted metrics, no named owner | [prep, code] |
| Hydra test runs on Lambda, so its limit is about 15 minutes; 14% of runs timed out | [AWS-prep] |
| Pipeline step retries (3) multiply the in-test retry, so one gate attempt can mean up to 4 full runs | [CR-229963391, code] |
| Gate guards only the ingestion pipeline. The Parker service pipeline (model and prompt changes) has no RAGAS step | [prep, memory] |
| Fixed S3 key can race when two runs overlap | [code, AWS-prep] |
| IAM wildcards: Bedrock invoke on all models, PutMetricData on `*`, Hydra role Lambda invoke on `*` | [code] |
| Judge and generator are both Claude | [code] |
| Golden set covers only the Launch Acceleration domain; ground truths were edited about 10 times, one commit says "to unblock pipeline" | [prep; CR-256030606] |
| The relevancy fallback lets a row pass with low correctness (38% of rows pass only that way) | [AWS-prep] |
| `failed_indexes` come from DataFrame positions after `reset_index`; on a retry run those positions are relative to the retried subset, not the 15-row list | [inferred from code in `validate_evaluation_metrics` and the Data Lambda subset logic; the test only checks success] |
| Federated KB content has no gate (weekly sync path) | [doc fhrNAUV6PIPH 4.1] |

## 13 Who did what

| Alias | Area | Evidence |
|---|---|---|
| nvchinta | Spike, both Lambdas, infra, test package, pipeline step, timeouts, Python upgrades, Sonnet 4.5 judge, drift fix; authored Nova findings, approaches, LA 1-pager, doc-sync docs | CRs listed above; [you said] 2026-11-04 |
| nitsekar | POC and strategy, thresholds, ground-truth edit, approver of most CRs, objected to raising the shared Bedrock timeout | CR-217790660, CR-228235015, CR-256030606; docs H2A2AS00PUKZ, VYrkAOBc8Lg3 |
| aronlin | 0.8 to 0.75 | CR-250842632 |
| sindhugi | `{kb_context}` prompt change, reranker weblab, date in prompt, Sonnet 4.6, Opus 4.6 judge, weblab removal; asked "why ARM64" in review | CR-231404216, CR-267617455, CR-274060314, CR-310646237, CR-314912629, CR-315553243 |
| vibhuvt | Reranker code, reviewer of the pipeline step and ARM64 CR, federated KB owner | CR-261179085, CR-229963391 |
| jainrain | Re-enabled doc ingestion so service docs flow into the KB | CR-227755254 |
| sawdan, dbalam, skariyat, jinzhaof, jianyume, siyizhan, khshort | Reviewers and approvers | CR reviewer lists |
| Phyllis Jin, Rainy Jain, Daniel Saw, Prashant Brahme, Sachin Kariyattin | Doc commenters (design review, PM, leadership) | docs SbgKAtVAPVgw, BBZ9Akj5Vtun, bpnYAzzZDTDS |

## 14 Timeline

| Date | Event | Source |
|---|---|---|
| 2024 | RAGAS proof of concept with a Claude 3 Sonnet judge | [doc 5QnhAJ6NOVET line "Anthropic Claude v3 Sonnet"; prep] |
| Jul 2025 | Parker Evaluation Strategy doc: RAGAS, launch-domain sample | doc H2A2AS00PUKZ |
| 2025-08-27 | Notebook uses Nova Micro as critic; ModelService `converse_stream_events` added | CR-217790660 |
| 2025-09-10 | Meeting: Hydra plus Lambda approach chosen | doc bpnYAzzZDTDS (per memory index) |
| 2025-09-11 | Baseline results: 15 queries | doc VYrkAOBc8Lg3 |
| 2025-09-26 | Spike decision: two container Lambdas | memory projects.md |
| 2025-09-29 | Data Lambda merged (service package); CDK 2025-10-01 | CR-224720447 |
| 2025-09-30 | Parker launch (notebook results used) | prep, you said |
| 2025-10-03 to 10-07 | Evaluation Lambda package, infra, Nova Micro judge, 0.8 rule | CR-226178119 |
| 2025-10-13 | ARM64 fix | CR-227748688 |
| 2025-10-15 | Judge to Claude 3.7 Sonnet, 12000 tokens, separate critic client | CR-228235015 |
| 2025-10-22 | Selective query evaluation and failed index reporting | CR-229657460 |
| 2025-10-23 | Hydra step added to the pipeline | CR-229963391 |
| 2025-10-27 | First Hydra gate run (prep, from logs) | [AWS-prep] |
| 2025-10-28 | Retry test merged | CR-230983954 |
| 2025-10-30 | Prod prompt gets `{kb_context}` placeholder | CR-231404216 |
| 2025-12-10 | Workers 32 to 4, read timeout 90 s, Python 3.10 | CR-240352209 |
| 2026-01-30 | Threshold 0.75 | CR-250842632 |
| 2026-02-13 | Judge to Sonnet 4.5 | CR-253674620 |
| 2026-02-23 | ARK vs Axon ground truth fixed | CR-256030606 |
| 2026-03-19 | Reranker code added (flag off) | CR-261179085 |
| 2026-04-15 | Reranker behind weblab 1396467 | CR-267617455 |
| 2026-05-12 | Date in prompt; eval uses `.replace` for current_date only | CR-274060314 |
| 2026-06-24 | Start of the 100-day red streak | [AWS-prep] |
| 2026-09-30 to 10-01 | Drift fix and Python 3.12 build fix; gate passes again 2026-10-02 | CR-309363745, CR-309431578; [AWS-prep] |
| 2026-10-05 to 10-07 | Parker to Sonnet 4.6 | CR-310646237 |
| 2026-10-20 to 10-21 | Opus 4.6 judge and ground-truth fixes | CR-314912629 |
| 2026-10-22 | Reranker weblab removed; eval path always reranks | CR-315553243 |

## 15 Glossary

| Term | Meaning |
|---|---|
| Parker | The Digital Central chatbot |
| RAG | Retrieval-augmented generation |
| RAGAS | Open-source RAG evaluation library; faithfulness, answer relevancy, context precision, context recall, answer correctness |
| Judge / critic | The LLM that RAGAS uses to score |
| Hydra | Internal test runner used as pipeline approval steps |
| 2PR | Two-person review, used to bypass an approval step |
| Ground truth | Human-written expected answer |
| KB | Bedrock knowledge base |
| LA | Launch Acceleration, the launch console |
| SOR | Seller of record |
| GLPL, GLPG | General Ledger product line and product group |
| ARK, Axon | New and old financial record keeping systems |
| Reranker | Bedrock reranking model (`cohere.rerank-v3-5:0`) that reorders retrieved chunks |
| Weblab | Experiment flag; 1396467 gated the reranker |
| Federated KB | Self-service portal where other teams bring their KBs into Parker |
| Red streak | Days in a row the gate failed |

## 16 Source map

| Section | CRs | Docs | Packages | Session |
|---|---|---|---|---|
| Header, 1 to 3 | 217790660, 224720447, 226178119, 229963391 | Quip H2A2AS00PUKZ, VYrkAOBc8Lg3, bpnYAzzZDTDS, BBZ9Akj5Vtun | all listed | ragas-evaluation 2026-11-02 to 11-05 |
| 4 Architecture | 224720447, 226178119, 229963391, 230983954 | SbgKAtVAPVgw | EvaluationLambda, EvaluationLambdaTests, GenAIAssistant, GenAIAssistantCDK, DataIngestionJavaLambdaCDK | |
| 5 to 7 | 226178119, 228235015, 240352209, 309431578, 310646237 | | live code read 2026-12-02 | |
| 8 Metrics | 309363745 | QqaaAJ0b8DTl, VYrkAOBc8Lg3, sdtmAtBQXCZx | | prep doc section 6; memory projects.md |
| 9 to 10 | 227748688, 228235015, 231404216, 240352209, 250842632, 256030606, 309363745, 309431578, 314912629 | | | |
| 11 | 230983954, 250842632 | SbgKAtVAPVgw, BBZ9Akj5Vtun, QqaaAJ0b8DTl | | |
| 12 to 14 | all in the store | fhrNAUV6PIPH | | portfolio.md (resume wording) |
| Linked but not read in full | CR-227696166, CR-227787904, CR-291807043 (libffi precedent for Lambda builds) | Chorus d6lazKqA7yuO (Sonnet 4 vs 4.6 results), Quip 9PD9AYj1UFem, 5QnhAJ6NOVET | | |
