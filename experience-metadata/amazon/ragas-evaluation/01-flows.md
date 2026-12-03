# Parker RAGAS Evaluation Gate: Flows

Read date for all live code: 2026-12-02, branch mainline. Basis labels: **[code]** read live, **[CR]** saved CR text or diff, **[doc]** saved Quip or Chorus doc, **[prep]** prep doc not re-checked, **[AWS-prep]** AWS or log numbers read on 2026-11-02 by the earlier prep run, **[you said]** nvchinta's chat answers, **[inferred]** my reading of the code.

Flow list: 0 end-to-end overview, 1 dataset and evaluation data Lambda, 2 RAGAS Lambda run, 3 Hydra gate in the ingestion pipeline, 4 judge model history, 5 threshold history, 6 where results are stored, 7 failure streaks and causes, 8 eval prompt and reranker parity fix, 9 manual notebook run (extra).

## Flow 0: One gate attempt end to end

**Trigger:** a deployment of the DigitalCentralDataIngestionJavaLambda pipeline reaches the Beta stage approval workflow "Hydra Tests" (any code change in that pipeline, including new documentation from DigitalAccelerationDocumentation) [doc bpnYAzzZDTDS; code pipelineStages.ts].

**Components:** pipeline step, Hydra JUnit test, evaluation Lambda, data Lambda, Bedrock KB, Bedrock model, S3 (two buckets), judge model, Titan embeddings.

| # | Step | Component and file | Data in and out | CR |
|---|---|---|---|---|
| 1 | Pipeline runs step "Digital Central Evaluation Test" in the Beta approval workflow, together with "End to End Hydra Test" and "KB File Upload Integration Test" | DigitalCentralDataIngestionJavaLambdaCDK `lib/pipeline/pipelineStages.ts` (`createHydraTestStep`, `addPipelineStages`) | in: version set with DigitalCentralEvaluationLambdaTests-1.0; out: test result | CR-229963391 |
| 2 | Hydra starts `EvaluationIntegrationTest.testEvaluationLambdaWithRetry` | DigitalCentralEvaluationLambdaTests `EvaluationIntegrationTest.java` | in: `TestConstants.EVALUATION_EVENT` (empty map) | CR-230983954 |
| 3 | Test invokes Lambda `EvaluationLambdaFunction` and waits (up to 15 min) | same | out: JSON with `evaluation_successful`, `failed_indexes` | CR-230983954 |
| 4 | Evaluation Lambda invokes the data Lambda, receives an S3 key | DigitalCentralGenAIEvaluationLambda `utils/lambda_utils.py` | out: `evaluation_data.csv` | CR-226178119 |
| 5 | Data Lambda answers the 15 questions (Flow 1) | DigitalCentralGenAIAssistant `evaluation_handler` | out: CSV in data bucket | CR-224720447 |
| 6 | Evaluation Lambda reads and deletes the CSV, runs RAGAS in batches of 3, writes the results CSV, applies the pass rule (Flow 2) | `handlers/handler.py`, `utils/evaluation_utils.py`, `utils/s3_utils.py` | out: results CSV, response JSON | CR-226178119, CR-229657460 |
| 7 | If the response says success, the test passes. If not, and 6 or fewer indexes failed, it re-invokes with `query_indexes` set to the failed indexes; the retry must pass | `EvaluationIntegrationTest.java` | | CR-230983954 |
| 8 | If the step still fails, the pipeline re-runs the step (retries=3 in the generated workflow step, timeout 1800000 ms) | pipeline definition | | CR-229963391 diff |
| 9 | When the step passes, the Beta workflow completes and the Prod stage can start (Prod has a 1 hour bake time and time-window blockers) | `PipelineStagesConfig` in pipelineStages.ts | | |
| 10 | If it never passes, the on-call investigates or two people override the step | [doc bpnYAzzZDTDS] | | |

**Failure paths and edge cases:** the test fails if the response has no `failed_indexes` (config error, missing file, internal error all return statusCode 500 without that field), if more than 6 queries fail, or if the retry fails. A Lambda that runs past the Hydra limit is reported as a timeout [AWS-prep: 81 of 575 runs].

```
Pipeline(Beta) -> Hydra test -> EvaluationLambda -> DataLambda -> KB + Parker model -> S3(data)
                                     |  <--- s3_key --------------|
                                     |-> S3(data) read+delete -> RAGAS(judge, embeddings) -> S3(results)
Hydra test <- {evaluation_successful, failed_indexes} <- EvaluationLambda
Hydra test: failed and <=6 -> EvaluationLambda({query_indexes}) -> must pass
Pipeline: retry step (3) -> else blocked / 2PR override
```

Verified in code: DigitalCentralDataIngestionJavaLambdaCDK mainline `lib/pipeline/pipelineStages.ts`, DigitalCentralEvaluationLambdaTests mainline `EvaluationIntegrationTest.java`, read 2026-12-02. Timeout 1800000 ms and retries 3 are not set in the live file; they appear in the generated workflow step in the CR-229963391 pipeline diff, so they are library defaults [inferred].

## Flow 1: Dataset and the evaluation data Lambda

**Trigger:** the evaluation Lambda invokes `EvaluationDataLambdaFunction` with `{}` (full run) or `{"query_indexes": "<comma list>"}` (retry) [code lambda_utils.py].

**Components:** `lambda_handler` and `prepare_evaluation_data` in `evaluation_handler/handlers/handler.py`; `generation_utils.py`; `io_utils.py`; `constants.py`; Parker's `KnowledgeBaseService`, `ModelService`, `ToolsManager`, `AppConfig`.

| # | Step | Component, file, function | Data in and out | CR |
|---|---|---|---|---|
| 1 | Parse `query_indexes`: split the string on commas into integers. A non-integer value returns 400 "Invalid query_indexes format" | `handler.py` `lambda_handler` | in: event; out: list of ints or None | CR-224720447, CR-229657460 |
| 2 | Build config and services: `AppConfig()`, `KnowledgeBaseService`, `ToolsManager`, `ModelService(config, tools_manager)` | `handler.py` `prepare_evaluation_data` | | CR-217790660 (ModelService refactor) |
| 3 | Locate `datasets/evaluation_dataset.csv` relative to the handler file; 404 if missing | `io_utils.build_dataset_path` | | CR-224720447 |
| 4 | Read rows with required headers `query`, `ground_truth`; each value stripped; missing header raises ValueError | `io_utils.read_eval_input_csv` | out: list of 15 dicts | CR-224720447 |
| 5 | If `query_indexes` given, keep rows at those zero-based positions; out-of-range indexes are logged and skipped | `handler.py` | out: filtered rows | CR-229657460 |
| 6 | For each row call `generate_answer_and_contexts` | `generation_utils.py` | in: query; out: (chunk list, answer text) | CR-224720447, CR-309363745 |
| 6a | Retrieve from the KB: `retrieve_knowledge(kb_id, query)`: 10 results, HYBRID search, Bedrock reranking with `cohere.rerank-v3-5:0` and the capability metadata field, glossary chunks scaled by 1.16, drop chunks with score at or below 0.41, sort by score | `websocket_handler/services/knowledge_base.py` | out: chunk dicts | CR-261179085, CR-310646237 (HYBRID), CR-315553243 (always rerank) |
| 6b | Keep the first `NO_OF_CHUNKS_USED` (4) chunk texts | `_extract_context_chunks` | out: list of 4 strings | CR-224720447 |
| 6c | Build the system prompt with `RESPONSE_GENERATION_PROMPT.format(kb_context=" ".join(chunks), current_date=today as "%B %d, %Y", user_alias="evaluation", thinking_instructions="")` | `generation_utils.py` | | CR-309363745 |
| 6d | Stream the answer: `model_service.converse_stream_events(prompt, messages)`; collect text from `contentBlockDelta` events. The call uses `MODEL_ID` (now `us.anthropic.claude-sonnet-4-6`), temperature 0.5, `MAX_TOKENS`, guardrail config, and tool config if the tools manager returns tools | `model.py` | out: answer string | CR-217790660 |
| 7 | Write `/tmp/evaluation_data.csv` with columns `question`, `answer`, `contexts` (JSON string), `ground_truth` | `io_utils.write_prepared_dataset_csv` | | CR-224720447 |
| 8 | Upload to S3 bucket `EVALUATION_DATA_BUCKET` under the fixed key `evaluation_data.csv` (overwrites the previous run) | `io_utils.upload_file_to_s3` | | CR-224720447 (nitsekar asked for a fixed name) |
| 9 | Return `{statusCode: 200, body: {"s3_key": "evaluation_data.csv"}}`; remove the temp file in `finally` | `create_success_response` | | CR-224720447 (skariyat asked for only s3_key) |

**Failure paths and edge cases:** any exception in steps 2 to 8 returns 500 "Error processing evaluation data". The CSV is written only after all selected queries succeed, so one failed query fails the whole call [CR-224720447]. A Bedrock throttle or timeout inside the loop fails the call. The eval path passes no conversation metadata, so weblab treatments are empty [inferred from `converse_stream_events` signature and handler call]. The handler collects only text deltas, so a tool call from the model would produce a partial or empty answer; no case of this is recorded [inferred]. Fixed key means two overlapping runs can overwrite each other [code, AWS-prep]. Query indexes are zero-based: Q7 is "what is a payment preference name?" and Q9 is the Mexico seller-of-record question [code, matches prep].

```
EvalLambda --{query_indexes?}--> DataLambda
DataLambda: CSV(15 rows) -> [for each] KB.retrieve(rerank) -> format prompt -> Bedrock ConverseStream(Parker model) -> answer
DataLambda: write /tmp/evaluation_data.csv -> S3 put evaluation_data.csv
DataLambda --{200, s3_key}--> EvalLambda
```

Verified in code: DigitalCentralGenAIAssistant mainline `src/digital_central_gen_ai_assistant/evaluation_handler/handlers/handler.py`, `utils/generation_utils.py`, `utils/io_utils.py`, `constants.py`, `websocket_handler/services/knowledge_base.py`, `model.py` (converse_stream_events), `websocket_handler/config.py`, and DigitalCentralGenAIAssistantCDK `lib/evaluation/evaluationDataStack.ts`, read 2026-12-02.

**Infrastructure** (CR-224720447 rev 2, `evaluationDataStack.ts`): bucket `parker-evaluation-data-<account>-<region>` (S3-managed encryption, SSL only, block public access, RETAIN); Lambda `EvaluationDataLambdaFunction`, ARM64, 1024 MB, 900 s, alias `api`, one-year log retention; permissions `bedrock:Retrieve` on KBs, `bedrock:ApplyGuardrail` and `UseGuardrail`, `InvokeModelWithResponseStream` and `ConverseStream` on `*`, `s3:PutObject` on the bucket, `cloudwatch:PutMetricData` on `*`. Guardrail id and version are imported from stack exports.

## Flow 2: The RAGAS Lambda run

**Trigger:** invoke of `EvaluationLambdaFunction` by the Hydra test, or by hand with Docker locally [code; CR-227748688 README steps].

**Inputs:** optional `query_indexes` string. **Judge:** `CRITIC_LLM_MODEL_ID` (now `us.anthropic.claude-opus-4-6-v1`, max tokens 12000). **Embeddings:** `amazon.titan-embed-text-v2:0`, normalized. **Metrics:** faithfulness, context precision, context recall, answer relevancy, answer correctness.

| # | Step | Component, file, function | Data in and out | CR |
|---|---|---|---|---|
| 1 | `lambda_handler` builds `AppConfig()`; if any of the seven required env vars is empty, return `{statusCode: 500, message: "Configuration error: ..."}` | `handlers/handler.py`, `config.py` | | CR-226178119 |
| 2 | Read `query_indexes` from the event | `handler.py` | | CR-229657460 |
| 3 | `initialize_clients`: Bedrock runtime client with `read_timeout=90`, `total_max_attempts=1` (judge client) and Lambda client with `read_timeout=900`, `connect_timeout=10` | `utils/evaluation_utils.py` | | CR-228235015 (50 s), CR-240352209 (90 s) |
| 4 | `get_evaluation_file_details`: invoke the data Lambda; return the S3 key or None on any error. None gives 500 "Failed to retrieve evaluation file details from evaluation-data lambda." | `utils/lambda_utils.py` | | CR-240352209 (messages) |
| 5 | `setup_ragas_components`: the five metrics, `ChatBedrock(model_id, model_kwargs={"max_tokens": 12000})`, `BedrockEmbeddings(normalize=True)`. Temperature is not set | `evaluation_utils.py` | | CR-226178119 |
| 6 | `get_evaluation_data_from_s3`: read CSV, build lists of questions, answers, contexts (parsed with `ast.literal_eval`), ground truths, `total`; delete the S3 object after parsing (expects HTTP 204). Failure returns None and 500 "Failed to retrieve data from evaluation data bucket" | `utils/s3_utils.py` | | CR-226178119 (eval replaced by ast.literal_eval) |
| 7 | `perform_evaluation`: loop in slices of 3 rows; build a HuggingFace `Dataset` with keys question, answer, contexts, ground_truth; call `ragas.evaluate` with `RunConfig(max_workers=4)`; keep columns user_input, response and the five metrics; pad each batch to at least 60 seconds with `pace_batch` (log says "respect 5 RPM") | `evaluation_utils.py` | out: concatenated DataFrame | CR-226178119, CR-240352209 |
| 8 | `save_results_to_s3`: write `/tmp/eval_metrics_<iso timestamp>.csv`, put to results bucket key `evaluations/eval_metrics_<...>.csv`, remove temp file. Failure returns 500 "Failed to store results in the evaluation results bucket" | `s3_utils.py` | | CR-226178119 |
| 9 | `validate_evaluation_metrics`: reset index; for each row, pass if `answer_correctness >= 0.75`, else pass if `answer_relevancy >= 0.8`, else add the row index to `failed_indexes` | `evaluation_utils.py` | out: (bool, message, comma string) | CR-226178119 (0.8), CR-250842632 (0.75), CR-229657460 (indexes) |
| 10 | Return `{statusCode: 200, message, evaluation_successful}` plus `failed_indexes` when there are failures. Message is "All queries passed evaluation criteria" or "Failed criteria for N queries" | `handler.py` | | CR-229657460 |
| 11 | Any unexpected exception returns `{statusCode: 500, message: "Internal error: ..."}` (the exception is caught, so the Lambda reports success to Lambda itself) | `handler.py` | | |

**Fallback rules:** correctness is the primary gate; relevancy 0.8 is the only fallback. Faithfulness, context precision and context recall are saved but do not gate [code]. Every row must pass.

**Edge cases:** a Lambda timeout (900 s) is a Lambda-level error, not a returned 500, so the Hydra test sees an invoke failure [inferred]. About 7 to 8 judge calls per query make a full run take around 8 minutes [AWS-prep]. The judge client has no retries, so one Bedrock throttle fails the run [code]. On a retry call the evaluated frame holds only the retried rows, so `failed_indexes` are positions inside that subset [inferred]. Judge temperature is the model default [code].

```
Hydra -> EvalLambda
EvalLambda -> DataLambda (invoke) -> s3_key
EvalLambda -> S3 get evaluation_data.csv, delete it
loop rows by 3: ragas.evaluate(llm=Opus 4.6, embeddings=Titan v2, 4 workers) ; sleep to 60 s per batch
EvalLambda -> S3 put evaluations/eval_metrics_<ts>.csv
EvalLambda: per row (corr>=0.75) or (rel>=0.8) else failed
EvalLambda -> Hydra {evaluation_successful, failed_indexes?}
```

Verified in code: DigitalCentralGenAIEvaluationLambda mainline `handlers/handler.py`, `utils/evaluation_utils.py`, `utils/lambda_utils.py`, `utils/s3_utils.py`, `config.py`, `configuration/Dockerfile`, `configuration/requirements.txt`, and DigitalCentralGenAIAssistantCDK `lib/evaluation/evaluationStack.ts`, read 2026-12-02.

**Infrastructure** (`evaluationStack.ts`): Docker image function `EvaluationLambdaFunction` from DigitalCentralGenAIEvaluationLambda-1.0 component `EvaluationLambda`, ARM64, 2048 MB, 900 s, alias `api`; results bucket `parker-evaluation-results-<account>-<region>`; permissions `lambda:InvokeFunction` on the data Lambda only, S3 get, delete and list on the data bucket, put and list on the results bucket, `cloudwatch:PutMetricData` on `*`, Bedrock invoke actions on `*`. Image: `public.ecr.aws/lambda/python:3.12`, `pip install --platform manylinux2014_aarch64 --only-binary=:all:`, handler `digital_central_gen_ai_evaluation_lambda.evaluation_handler.handlers.handler.lambda_handler`.

## Flow 3: The Hydra gate in the ingestion pipeline

**Trigger:** the DigitalCentralDataIngestionJavaLambda pipeline (id 7437491) deploys to Beta and starts the approval workflow "Hydra Tests" [code, memory].

**Components:** `PipelineStagesConfig`, `createHydraTestStep`, `HydraTestRunResources`, `EvaluationIntegrationTest`, `BaseLambdaIntegrationTest`, `TestConstants`, `EvaluationResult`.

| # | Step | Component, file | Detail | CR |
|---|---|---|---|---|
| 1 | Beta stage config lists `approvalSteps: ['Hydra Tests']`; Prod lists `['Bake Time']` with `bakeTime: 1` and time-window blockers (US working hours, Digital Availability NA) | `lib/pipeline/pipelineStages.ts` | Prod waits for Beta approvals | CR-229963391 |
| 2 | `createDeploymentStacks` builds `HydraTestRunResources(vpcStack, 'HydraTestResources', {bootstrapMode AUTO, hydraAsset targetPackage DigitalCentralEvaluationLambdaTests-1.0})` when the stage has 'Hydra Tests' | same | | CR-229963391 |
| 3 | Add `lambda:InvokeFunction` on `*` to the Hydra invocation role | same | wildcard flagged as a gap | CR-229963391 |
| 4 | `createHydraTestStep(hydraResources, 'Digital Central Evaluation Test', 'com.amazon.digitalcentralevaluationlambda')` builds a `HydraJavaJUnit` run definition: Runtime java21, ComputeEngine Lambda, package selector with class pattern `.*Test`, `versionSetPlatform AL2_x86_64` | same | | CR-229963391 |
| 5 | The step is pushed to `stageHydraApprovals`, then added to the workflow with `requiresConsistentRevisions: true`. Other steps in the same workflow: "End to End Hydra Test" (dataConnectorStack) and "KB File Upload Integration Test" (separate Hydra resources with S3, DynamoDB and Bedrock KB permissions). A CloudCover runtime coverage step depends on all of them in non-prod | same | | CR-229963391 and later federated-KB work |
| 6 | Pipeline diff in CR-229963391 shows the generated workflow step: `timeout=1800000` (30 min), `retries=3`, region us-west-2, account 148761638044 | CR diff | live code has no explicit timeout or retry, so these are defaults | CR-229963391 |
| 7 | Hydra starts the JUnit class on a Lambda compute (limit about 15 min) | | 81 of 575 runs timed out at about 900 s [AWS-prep] | |
| 8 | `setupAll` builds a `LambdaClient` with 15 minute socket, call and attempt timeouts, 30 s connect timeout, TCP keep-alive | `EvaluationIntegrationTest.java` | | CR-230983954 |
| 9 | Test builds payload from `TestConstants.EVALUATION_EVENT` (empty map), invokes function `EvaluationLambdaFunction` through `sendLambdaRequest`, parses `statusCode` (default 500), `message`, `evaluation_successful` (default false), `failed_indexes` (default null) into `EvaluationResult` | `EvaluationIntegrationTest.java`, `dto/EvaluationResult.java` | | CR-230983954 |
| 10 | If `evaluation_successful` is true: pass | | | |
| 11 | Else if `failed_indexes` is null: fail with "Evaluation Lambda failed without failed_indexes" and the message | | covers config errors and internal errors | |
| 12 | Else count failures by splitting on commas. More than 6: fail "Too many failures (N), retry not attempted" | | the cap 6 stays a literal in the test (dbalam asked for a constant `MAX_RETRY_FAILURES = 6` in review; the live code has the literal 6 [code]) | CR-230983954 |
| 13 | Put `query_indexes` = failed indexes into the payload, invoke again, and assert success. Failure message: "Evaluation should be successful after retry with failed indexes" | | the retry run re-asks only those questions | CR-230983954 |
| 14 | Pipeline: a failing step is retried by the pipeline up to 3 times; one gate attempt can mean 4 Hydra runs [CR-229963391 diff; prep] | | | |
| 15 | Pass: Beta approval complete. Fail after all retries: promotion blocked. Override: 2PR on the workflow step (nitsekar in doc bpnYAzzZDTDS; you said it was used) | | | |

**Failure paths and edge cases:** missing `failed_indexes` fails fast with no retry; the 6 cap never fired in prep numbers [AWS-prep: first-run failing rows never above 6]; the in-test retry fully passed about 10% of the time (44 of 454) [AWS-prep]; the docs package shares the pipeline, so another team's bad doc can block code deploys (Daniel Saw's concern, ticket DC-6465, still open per prep) [doc BBZ9Akj5Vtun comment, prep]. The review asked for retry count from Hydra test input parameters; nvchinta promised follow-up CRs (none found) [CR-230983954].

```
Pipeline(Beta) -> Hydra(Lambda, java21) -> EvaluationIntegrationTest
Test -> EvaluationLambda({}) -> result1
if ok: PASS
elif failed_indexes missing: FAIL
elif count>6: FAIL
else Test -> EvaluationLambda({query_indexes}) -> result2 ; ok ? PASS : FAIL
Pipeline: FAIL -> retry step up to 3 -> blocked / 2PR override -> Prod (after bake time)
```

Verified in code: DigitalCentralDataIngestionJavaLambdaCDK mainline `lib/pipeline/pipelineStages.ts` and DigitalCentralEvaluationLambdaTests mainline `src/main/java/com/amazon/digitalcentralevaluationlambda/EvaluationIntegrationTest.java`, `constants/TestConstants.java`, `dto/EvaluationResult.java`, read 2026-12-02.

## Flow 4: Judge model history

**Trigger:** each change of `CRITIC_LLM_MODEL_ID` (CDK env var) and the notebook default in Parker `config.py`.

| # | Date | Judge (model id) | Change and reason | CR and who |
|---|---|---|---|---|
| 1 | 2024 | Claude 3 Sonnet | RAGAS proof of concept [doc 5QnhAJ6NOVET] | nitsekar [prep] |
| 2 | 2025-08-27 | Amazon Nova Micro (`us.amazon.nova-micro-v1:0`) | Notebook switched to langchain-aws `ChatBedrock` and `BedrockEmbeddings`; Nova chosen as cheap, fast critic [prep] | CR-217790660, nvchinta; approved by nitsekar |
| 3 | 2025-10-03 to 10-07 | Nova Micro, 10000 max tokens | First evaluation Lambda; max_workers 32; rule 0.8/0.8 | CR-226178119, nvchinta |
| 4 | undated, Oct 2025 | Nova Micro | 10 iterations of the 15 queries: India query failed 10 of 10, Mexico SOR 9 of 10; recommends higher token limit and a balanced threshold 0.75 / 0.7 | Quip QqaaAJ0b8DTl, nvchinta wrote it [you said] |
| 5 | 2025-10-15 | Claude 3.7 Sonnet (`us.anthropic.claude-3-7-sonnet-20250219-v1:0`), 12000 tokens | "Stabilize": Nova scores unstable. Claude with 12K tokens timed out under the shared 15 s Bedrock read timeout, so a separate critic client with read timeout 50 s and one attempt was added. nitsekar objected to raising the shared timeout | CR-228235015, nvchinta |
| 6 | 2025-12-10 | Claude 3.7, read timeout 90 s, workers 4 | Too many concurrent Bedrock calls | CR-240352209 |
| 7 | 2026-02-13 | Claude Sonnet 4.5 (`us.anthropic.claude-sonnet-4-5-20250929-v1:0`) | Judge upgrade inside a CR titled "update LA tool invocation test message". The description says "Sonnet 4"; the diff and merged commit say 4.5 | CR-253674620, nvchinta; approved by skariyat |
| 8 | 2026-10-05 to 10-07 | (generator, not judge) Parker moves from Sonnet 4 to Sonnet 4.6 | Sonnet 4 end of life 2026-10-14; hybrid KB search added | CR-310646237, sindhugi |
| 9 | 2026-10-20 to 10-21 | Claude Opus 4.6 (`us.anthropic.claude-opus-4-6-v1`) | Judge is not the same model as the Sonnet 4.6 generator; Sonnet 4.5 near deprecation; three ground truths rewritten; notebook 15 of 15 passed | CR-314912629, sindhugi; nvchinta approved |

**Edge cases:** Nova was likely never the judge of a real gate run, because the Hydra step went live on 2025-10-23 and the switch to Claude 3.7 merged on 2025-10-15 [CR, prep]. Opus and Sonnet are both Claude [code]. The judge temperature has never been set; RAGAS weights never changed; thresholds were lowered instead [you said].

Verified in code: DigitalCentralGenAIAssistantCDK mainline `lib/evaluation/evaluationStack.ts` (Opus 4.6, 12000, Titan v2) and DigitalCentralGenAIAssistant mainline `websocket_handler/config.py` (same defaults), read 2026-12-02. Earlier steps: [CR].

## Flow 5: Threshold history

| # | Date | Rule | Reason | Source |
|---|---|---|---|---|
| 1 | 2025-09-11 | Recommended: correctness at least 0.8, fallback relevancy at least 0.8, std dev of correctness at most 0.1 | Notebook baseline for 15 queries; std dev gate was never built | Quip VYrkAOBc8Lg3 |
| 2 | 2025-10-07 | Coded: correctness at least 0.8, fallback relevancy at least 0.8, per query, all must pass | | CR-226178119 |
| 3 | Oct 2025 | Findings doc recommends "balanced threshold 0.75 / 0.7", fix the India and Mexico ground truths, use a judge with higher token limit | 10-run Nova test | Quip QqaaAJ0b8DTl |
| 4 | 2025-10-28 | Test retry cap 6, one retry of failed indexes only | Expected 1 or 2 noisy failures | CR-230983954 |
| 5 | 2026-01-30 | Correctness 0.75, relevancy stays 0.8 | Tests failed on missing ground-truth detail when answers looked accurate. Same day the 52-day streak ended [AWS-prep] | CR-250842632 (aronlin; approved by nitsekar and nvchinta) |
| 6 | Feb 2026 to Oct 2026 | Ground truths edited (about 10 edits in total [prep]) | CR-256030606 "to unblock pipeline" (relevancy 0.521 to 0.996 and correctness 0.668 to 0.746 locally); CR-310646237 (8 added, 16 removed lines); CR-309363745 (Q7, Q9); CR-314912629 (three rows) | CRs |

Note for the code: the rule is "correctness at least 0.75 OR relevancy at least 0.8"; the relevancy fallback minimum did not change between 2025-10-07 and now [code, CR-250842632]. Weights and judge temperature were not changed; thresholds were lowered [you said 2026-11-04].

Verified in code: DigitalCentralGenAIEvaluationLambda mainline `utils/evaluation_utils.py` `validate_evaluation_metrics` (defaults 0.75 and 0.8), read 2026-12-02.

## Flow 6: Where results are stored

| # | What | Where | Detail | CR |
|---|---|---|---|---|
| 1 | Evaluation input data | S3 `parker-evaluation-data-<account>-<region>`, key `evaluation_data.csv` | Written by the data Lambda, read and deleted by the evaluation Lambda after parsing | CR-224720447, CR-226178119 |
| 2 | Evaluation results | S3 `parker-evaluation-results-<account>-<region>`, key `evaluations/eval_metrics_<iso timestamp>.csv` | Seven columns; versioned; expiry rule "MetricsExpirationRule": 30 days for current and non-current versions; RETAIN on stack delete | CR-226178119 |
| 3 | Notebook results | `local_evaluations/` folder in the results bucket was created by nitsekar for the notebook; the 1-pager planned the Hydra results under the same name and nitsekar asked for a separate folder | Quip bpnYAzzZDTDS | |
| 4 | Gate pass or fail | Hydra test log and pipeline step state; Hydra logs are retained without expiry [AWS-prep] | | |
| 5 | Lambda logs | CloudWatch log groups, one-year retention | | CR-224720447, CR-226178119 |
| 6 | Metrics for graphs or alarms | Not emitted; permission exists | | |
| 7 | Reports | Quip doc VYrkAOBc8Lg3 (baseline), Quip doc sdtmAtBQXCZx (after doc sync), Chorus sheet d6lazKqA7yuO (Sonnet 4 vs 4.6, Sheets "Sonnet 4.6 Final" and others) | Manual copies | |

Verified in code: DigitalCentralGenAIAssistantCDK `evaluationStack.ts` and `evaluationDataStack.ts`, DigitalCentralGenAIEvaluationLambda `utils/s3_utils.py`, read 2026-12-02.

## Flow 7: The failure streaks and their causes

**Trigger:** the gate failing on consecutive days. Numbers come from Hydra logs read by the prep run on 2026-11-02 [AWS-prep]; causes combine code facts with nvchinta's answers.

| # | Window | Length | What failed | Cause (basis) | End |
|---|---|---|---|---|---|
| 1 | 2025-12-09 to 2026-01-30 | 52 days | Q1 (product types) in 52 of 56 full runs; Q9 (Mexico SOR) in 38 [AWS-prep] | Correct answers missing small ground-truth details; judge noise; the CR text says tests failed on missing information in the ground truth [CR-250842632] | Threshold lowered to 0.75 on the last day |
| 2 | 2026-02-25 to 2026-03-27 | 30 days | not recorded | Not found in saved sources | not found |
| 3 | 2026-06-24 to 2026-10-01 | 100 days | 117 Hydra runs: 66 score failures, 4 data-file failures, 47 timeouts. Q9 failed 112 of 112, Q7 110 of 112 [AWS-prep] | You said: more knowledge bases came in through the federated KB self-service portal, adding retrieval noise, and the eval Lambda had no reranker. Code facts: prompt placeholders unfilled since 2025-10-30; reranker was in prod since Mar to Apr 2026 (CR-261179085, CR-267617455) but not sent by the eval path [CR-309363745]. Beta Titan embeddings 12.2K in May to 79.7K in Jun 2026 [AWS-prep] | Passed 2026-10-02 after CR-309363745 and CR-309431578 |
| 4 | 2026-10-03 to 10-19 | | Gate passed 3 of 54 runs | Parker model moved to Sonnet 4.6 (2026-10-05), older judge, stale ground truths | 14 passes 2026-10-20 to 10-23 after CR-314912629 [AWS-prep] |
| 5 | 2026-10-26 and 10-28 to 10-29 | | red again | not found | open |

**Evidence chain for the 100-day streak (what is read vs what is you said):**

1. Prod prompt got `{kb_context}` on 2025-10-30; the eval path kept appending context and passed the placeholder as text [CR-231404216 diff; CR-309363745 description].
2. Three more placeholders were added between April and May 2026 and a May change filled only `{current_date}` using `.replace` [CR-274060314; CR-309363745 description].
3. Prod reranker was behind weblab 1396467 from 2026-04-15 and the eval path did not send the treatment [CR-267617455, CR-309363745].
4. The gate still passed 52 times between November 2025 and June 2026 with these gaps [AWS-prep]; so the gaps alone did not break it.
5. Late June 2026: federated KB documents were added to the same KB and retrieval became noisier [you said]; Beta ingestion volume jumped about 6.5 times [AWS-prep].
6. Fix in CR-309363745: `.format` with all four placeholders, reranker treatment passed to retrieval, Q7 and Q9 ground truths rewritten. In the notebook Q7 relevancy went 0.00 to 0.82 and Q9 correctness 0.26 to 1.00 [CR]. Q9 improved largely because its ground truth was rewritten [prep].
7. Python build failure on the Parker pipeline blocked deploy until CR-309431578 [CR].
8. During the streak, deploys shipped through 2PR overrides; the exact count is unknown [you said].

Caveat: the link between federated KBs and the streak is nvchinta's knowledge. AWS data shows the embedding spike, not which document caused which failure [prep].

Verified in code: the fixed prompt build and always-on reranking are in `generation_utils.py` and `knowledge_base.py` (see Flow 8), read 2026-12-02. Streak dates and counts: Not verified: the Hydra logs were not re-read; they come from the prep run.

## Flow 8: The eval prompt and reranker parity fix

**Trigger:** the gate failing on Q7 and Q9 for months; nvchinta compared the eval path with production code [prep, you said].

| # | Step | Component, file | Before and after | CR |
|---|---|---|---|---|
| 1 | Prod prompt constant `RESPONSE_GENERATION_PROMPT` gets the placeholder `{kb_context}`; prod fills it with `.format(**placeholders)` in `websocket.py` and the notebook | DigitalCentralGenAIAssistant `websocket_handler/constants.py`, `websocket.py` | prod prompt rewritten to avoid markdown; ground truths rewritten (+163 -125); a couple of queries regressed slightly in RAGAS | CR-231404216, sindhugi |
| 2 | Eval path in `generation_utils.py` keeps building the prompt without filling the placeholder | `generation_utils.py` | `{kb_context}` reaches the model as literal text | before CR-309363745 |
| 3 | `{current_date}` added to the prompt; eval path uses `.replace('{current_date}', ...)` for that placeholder only | `generation_utils.py` | `{kb_context}`, `{user_alias}`, `{thinking_instructions}` still literal | CR-274060314 |
| 4 | Prod reranker added behind flag, then weblab 1396467 (treatment T1) | `knowledge_base.py`, `websocket.py` | eval does not pass weblab treatments, so no reranking | CR-261179085, CR-267617455 |
| 5 | Fix: `RESPONSE_GENERATION_PROMPT.format(kb_context=" ".join(chunks), current_date=..., user_alias="evaluation", thinking_instructions="")` and `retrieve_knowledge(..., weblab_treatments={DIGITAL_CENTRAL_PARKER_RERANKER_1396467: "T1"})` | `generation_utils.py` | now both paths match | CR-309363745 (nvchinta) |
| 6 | Same CR: guardrail version default 5 to 12 (config.py) and 7 to 12 (resources/env/env.json); Q7 and Q9 ground truths rewritten | `config.py`, `env.json`, `datasets/evaluation_dataset.csv` | | CR-309363745 |
| 7 | Python 3.12 Dockerfile, numpy 1.26.4, pandas 2.2.3 | DigitalCentralGenAIEvaluationLambda `configuration/Dockerfile`, `requirements.txt` | Packaging step on the Parker pipeline had broken when the version set default moved to 3.12 | CR-309431578 |
| 8 | Reranker weblab removed after 100% T1 for a month; eval path calls `retrieve_knowledge(kb_id, query)` and always reranks | `knowledge_base.py`, `generation_utils.py`, `constants.py` | | CR-315553243 (sindhugi) |
| 9 | Also from CR-310646237: KB search type HYBRID (keyword plus vector) because exact terms like SOR names and payment preference name returned code docs under vector search | `knowledge_base.py` | applies to eval and prod alike | CR-310646237 |

**Edge cases:** CR-309363745 states the risk as limited to the eval path, not weblab-gated, rollback by revert, no schema or IAM change [CR]. There is no automated parity test; nothing fails the build if the two prompt paths drift again [prep]. The date in the prompt means the prompt text changes daily, so answers can differ across days [inferred].

Verified in code: DigitalCentralGenAIAssistant mainline `evaluation_handler/utils/generation_utils.py` (format call, no weblab argument), `websocket_handler/services/knowledge_base.py` (reranker applied when no retrieval filter), read 2026-12-02. The `.replace` and unfilled-placeholder history: [CR-309363745 description], not verified in older commits.

## Flow 9 (extra): Manual notebook run for prompt or model changes

**Trigger:** a developer changes Parker's prompt, model or retrieval and wants RAGAS numbers before merging.

1. Open `test/evaluation/ragas.ipynb` in DigitalCentralGenAIAssistant [code tree].
2. The notebook reuses `generate_answer_and_contexts` (CR-310646237) and passes `ToolsManager` to `ModelService`; `MAX_TOKENS` set to 3000 to match env.ts.
3. It runs RAGAS in batches of 3 with the judge from `AppConfig.CRITIC_LLM_MODEL_ID` (Opus 4.6 default after CR-314912629), so notebook results predict pipeline pass or fail.
4. The developer pastes results or links a Chorus sheet in the CR (for example Chorus d6lazKqA7yuO for the Sonnet 4.6 move).

Verified in code: file exists in the package tree; notebook cells were not read. Not verified: cell contents.
