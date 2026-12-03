# The RAGAS evaluation gate for Parker, the AI assistant (part 1 of 2: sections 1 to 9)

## 1. Summary

Parker, the AI assistant of the self-service launch portal, is a retrieval-augmented generation (RAG) chatbot on Amazon Bedrock. A Bedrock knowledge base holds documents written by many teams, and a Claude model writes each answer from the retrieved chunks. Because any team can change the documents, one change can lower the quality of answers for everyone. Before the gate existed, quality was measured by a notebook that a person ran by hand, and nothing stopped a bad change from reaching production.

The team turned that notebook into an automatic quality gate. One Lambda function asks Parker 15 fixed golden questions through the same code path as production. A second Lambda function scores the answers with the open-source RAGAS library, using an LLM as the judge and an embedding model. A Java integration test runs both in the Beta stage of the knowledge-base ingestion pipeline and returns pass or fail. Every query must pass its own rule: answer correctness at least 0.75, or answer relevancy at least 0.8 as a fallback. If any query fails after one retry, promotion to production is blocked, unless two people approve an override.

The judge started as Amazon Nova Micro and moved to Claude 3.7 Sonnet, then Claude Sonnet 4.5, then Claude Opus 4.6. The gate went live at the end of October 2025, about four weeks after the assistant launched. Since then it has run about 515 full evaluations. About 40% of gate attempts passed. It stayed red for 100 days in 2026, until the team found that the evaluation path no longer matched production in prompt construction and retrieval reranking. Fixing that parity made the gate pass again on 2 October 2026.

## 2. Context and problem

| | Before | After |
|---|---|---|
| Quality check | A RAGAS notebook, run by hand by an engineer | An automatic run on every deploy of the ingestion pipeline |
| Blocking | Nothing stopped a bad document or configuration change reaching production | The pipeline stops in Beta when any query fails the rule |
| Match with production | The notebook was run by hand | The data-generation Lambda reuses the assistant's own retrieval service, model service and prompt text |
| Evidence of a problem | None. The design notes call the gate a proactive guardrail while the knowledge base grows. A later test after a service-document sync showed one answer's correctness falling from 0.79 to 0.47 | Same gate, with a stored CSV of scores for every run |

Why it was needed:

- Many teams write documents into one shared documentation package. The ingestion pipeline loads those documents into one knowledge base. So one team's document can change Parker's answers for every user.
- The assistant was due to launch on 30 September 2025. For launch, the team used the notebook results of 11 September 2025 (15 queries, baseline in section 17). The automatic gate came about four weeks later.
- An earlier proof of concept in 2024 used RAGAS with a Claude 3 Sonnet judge. It showed the approach worked but was manual.

## 3. Goals, requirements and constraints

Functional goals:

- Run with no human, score the real assistant answer with production's prompt and retrieval, and block promotion to production when quality drops.
- Give people a CSV they can open to see which queries failed and why.
- Allow an emergency override by two people.

Non-functional goals and constraints:

| Constraint | Detail |
|---|---|
| Package size | The RAGAS libraries were about 345 MB unzipped. A zip Lambda is limited to 250 MB. A container-image Lambda allows up to 10 GB |
| Lambda time limit | 15 minutes per invocation. A full run takes about 8 minutes at the median, so it is close to the limit |
| Cost | Judge tokens dominate. The team kept the golden set small and ran only in Beta |
| Deadline | The assistant launched 30 September 2025. The team chose the fastest approach to ship, which was the Lambda approach |
| Judge quota | The Claude quota in Beta was small at first, which is why a cheaper judge was tried first. The pacing code was written for a limit of 5 requests per minute (section 10) |
| Data | Internal documents only. The evaluation runs inside the company's own AWS account, with Bedrock models, so data stays in AWS. No personal data |

In scope: documents that flow through the knowledge-base ingestion pipeline; the launch-workflow domain golden set; single-turn questions.

Out of scope: grading the source documents themselves; multi-turn conversations (QA tests these by hand, because the multi-turn RAGAS metric was not in the internal library); tool calls (checked by functional integration tests); content that the assistant loads at runtime from the app registry, which does not flow through this pipeline. A product manager asked whether the registry content could be covered too. That question is still open.

Where the requirement came from: the gate follows from the evaluation strategy document and a one-page proposal on response quality, with ground-truth answers reviewed by a product manager and subject-matter experts. The stated long-term goal was full continuous delivery with no manual step. The proposal said openly that there was no data yet showing quality would drop, and called the gate a proactive guardrail. Threshold ownership: the first threshold (0.8) was an engineering recommendation in the results report, written so that the product side could align. In the QA test plan the accuracy bar was still an open product question. So the threshold came from engineering with product review. The design documents planned between 15 and 30 queries plus 4 tool queries; the shipped set is 15, with no tool queries in the gate.

## 4. Users and use cases

| User | Use case |
|---|---|
| Developers of the ingestion pipeline | See pass or fail before production. Open the results CSV when it fails |
| On-call engineer | When the gate is red: check which queries failed, check whether the documentation package changed, check whether retrieval picked wrong documents. Then fix the document, the ground truth or the retrieval settings, or use a two-person override in an emergency. Promotion needs no manual approval: it continues when the step passes |
| Assistant developers | Run the same data-generation Lambda and the notebook locally when they change the prompt, the model or retrieval. They paste the results into the code review |
| Documentation-writing teams | Their documents flow through the same pipeline and can fail the gate |
| Product manager and subject-matter experts | Review the ground-truth answers |
| Leadership | Set the long-term goal of full continuous delivery with no manual step (see section 18) |

## 5. Architecture

| Component | Role | Technology |
|---|---|---|
| Integration test | Invokes the scoring Lambda with an empty event, retries once with the failed query positions, fails the pipeline step if it still fails | Java 21, JUnit, run by the CI/CD pipeline's integration-test approval step on Lambda compute |
| Pipeline step | Adds the test to the approval workflow of the Beta stage. Production waits for it | CI/CD pipeline defined in CDK (TypeScript) |
| Scoring Lambda | Fetches data, runs RAGAS with 5 metrics, saves a CSV, applies the pass rule, returns the verdict | Python 3.12 container image on the public Lambda base, ARM64, 2 GB memory, 900 s timeout, RAGAS 0.2.13 with the LangChain AWS Bedrock chat and embeddings classes |
| Data-generation Lambda | Answers the golden questions the way Parker does and writes the answers and retrieved chunks to S3 | Python 3.12, ARM64, 1 GB memory, 900 s timeout, lives in the assistant's own service package |
| Golden set | 15 question and ground-truth pairs | A CSV file in the assistant's package |
| Judge model | LLM used by RAGAS to score | Claude Opus 4.6 on Bedrock now; maximum 12,000 output tokens |
| Embedding model | Used by answer relevancy and the similarity part of answer correctness | Amazon Titan Text Embeddings V2, normalized |
| Data bucket | Holds the data file between the two Lambdas | S3 |
| Results bucket | Holds one CSV of scores per run | S3, versioned, 30-day expiry, SSL only, public access blocked, retained when the stack is deleted |
| Notebook | Manual runs when the prompt or model changes | Jupyter |
| Assistant services reused | Knowledge-base retrieval with reranking, model streaming, the production prompt text | Python services of the assistant |

```
CI/CD pipeline, Beta stage, approval workflow of integration tests
  step "evaluation test" (Java 21 JUnit, Lambda compute, 30 min step timeout, 3 step retries)
    test --invoke {}--> scoring Lambda (container, RAGAS 0.2.13)
                          --invoke {failed positions?}--> data-generation Lambda
                               read golden set (15 rows)
                               per row: KB retrieve (rerank) -> production prompt -> guardrail -> streamed answer (Parker model)
                               write data CSV -> S3 data bucket (fixed key)
                          <-- key of the data file
                        read and delete data CSV
                        RAGAS: 5 metrics, batches of 3, 4 workers, at least 60 s per batch
                               judge = Claude Opus 4.6, embeddings = Titan V2
                        write score CSV -> S3 results bucket (timestamped key)
                        rule per row: correctness >= 0.75 OR relevancy >= 0.8
                   <-- {status, message, success flag, failed positions?}
    if failed and at most 6 queries failed: run again for the failed positions only; must pass
  Production stage waits for every Beta approval step (override: two-person review)
```

Environments:

| Environment | Deployed? |
|---|---|
| Beta (one AWS account, us-west-2) | Yes. Both Lambdas, both buckets and the test run only here. The CDK deploys them only when the stage is not production |
| Production (another AWS account, us-east-1) | No evaluation stacks. The gate runs before production, so production needs none of it, and judge cost and extra permissions stay out of the production account |
| Personal developer stacks | Both evaluation stacks can be deployed to a personal stack for local work |

Why two Lambdas: answering needs the assistant's own code, the knowledge base and the guardrail. Scoring needs RAGAS, pandas and LangChain, which are large. Keeping RAGAS out of the assistant's package keeps the Lambda that serves users small and lets the team change scoring without redeploying the assistant. Why a container image: about 345 MB of libraries exceed the 250 MB zip limit. Why ARM64: Graviton Lambda costs less, Python runs fine on it, and the pipeline's build host is ARM64 (the first deploy failed with an entry-point error because the function had defaulted to x86 (Intel)).

### 5.1 What the gate protects: the knowledge-base ingestion pipeline

The gate guards the pipeline that puts documents into the knowledge base that Parker searches.

| Part | Facts |
|---|---|
| Sources | Many teams write service documents into one shared documentation package, a site of markdown pages grouped by domain (catalog and pricing, commerce, finance and others). Content from the app registry is loaded another way and does not flow through this pipeline |
| Trigger | A deploy of the ingestion pipeline. Any change in the packages of that pipeline (documentation content, ingestion code, infrastructure code) starts a run. A document-ingestion step had been turned off earlier and was switched on again so service documents reach the knowledge base |
| What a deploy contains | The documentation package and the ingestion Lambdas, queues, buckets and workflow definitions, one stack per part |
| Ingestion steps | Raw files are cleaned by a preprocessor, a workflow of decision steps (anything to delete, any good document) sends documents to the Bedrock knowledge base in batches of 10, and the synchronizer checks each batch until it is indexed |
| Knowledge base | One Bedrock knowledge base with hierarchical chunks (parent chunks of 800 tokens, child chunks of 300 tokens, 50 tokens of overlap), Titan Text Embeddings V2 and hybrid search. The assistant retrieves from it with reranking |
| Why a bad document matters | A new or changed document changes the chunks that retrieval returns, so the answer to a golden question can drop in quality |

The ingestion pipeline itself is described in full in the Federated KB metadata folder (ingestion pipeline file).

Which knowledge base the gate asks: the data-generation Lambda uses the assistant's own configuration, which names one knowledge base (the assistant's main knowledge base in Beta). The evaluation data stack sets only the log level, the guardrail id and version, and the data bucket in the Lambda's environment. It sets no knowledge-base id, so the Lambda uses the default id in the assistant's configuration (stack code as of 19 November 2025; the stack last changed on 15 October 2025). Retrieval uses hybrid search, 10 results and Bedrock reranking.

Ordering and completeness: in the Beta approval workflow the evaluation test sits beside an end-to-end ingestion test and a file-upload test. The generated step definition of the evaluation test lists no dependencies, so nothing orders it after the end-to-end ingestion test, and the tests are expected to start together. The evaluation test does not check that ingestion has finished, and nothing in the scoring path checks the knowledge-base sync status. It queries the knowledge base as it stands when the test runs. So a document that the end-to-end test uploads, or that is still being indexed, may or may not be in the knowledge base when the 15 queries run, and a later run can give a different result.

Sync reliability: in production on 28 October 2026 the synchronizer step of the ingestion workflow showed a 79.3% error share. The cause was Bedrock throttling under a limit of 10 concurrent ingestion jobs, and the workflow does not retry those errors. The same behavior in Beta would leave documents out of the knowledge base when the gate runs; the Beta error share was not measured.

### 5.2 Reused and evaluation-only pieces

| Piece | Shared with production | Evaluation only |
|---|---|---|
| Knowledge-base retrieval service (hybrid search, reranking, glossary boost, relevance cut-off) | Yes, the same code | |
| Model service (streamed conversation with the guardrail, temperature and token settings) | Yes. A streaming method that only yields raw stream events was added so that the gate and production share one code path | |
| Prompt text | Yes, the same constant | The filling of its four placeholders is separate code (section 9.2) |
| Tool manager | Yes, passed to the model service | |
| Golden set reader, data writer, handler | | Yes |
| Scoring Lambda (RAGAS, judge client, pass rule) | | Yes |

## 6. Data model

| Item | Where | Columns or shape | Retention |
|---|---|---|---|
| Golden set | CSV in the assistant's package | Two columns: query and ground truth. The row position (zero-based) is the query's index. 15 rows | In source control. Edited in 11 commits after the first version (see the edit history below) |
| Data file | S3 data bucket, one fixed key, overwritten each run | question, answer, contexts (a JSON list of up to 4 chunk texts), ground truth | Deleted by the scoring Lambda after it is read |
| Results file | S3 results bucket, key = a folder name plus a timestamp | user input, response, and the 5 metric scores. One row per query (15 for a full run) | Versioned. Current and older versions expire after 30 days |
| Scoring request | Lambda event | Optional list of query positions, written as a comma-separated string. Empty means all 15 | Not stored |
| Scoring response | Lambda return | status code, message, a success flag, and (only when rows failed) the failed positions as a comma-separated string | Not stored |
| Data response | Lambda return | status 200 and the key of the data file. 404 if the golden set is missing, 400 for bad positions, 500 for other errors | Not stored |
| Gate verdict | The test log and the pipeline step state | Pass or fail | Test logs have no expiry |
| Lambda logs | CloudWatch Logs | Both Lambdas log each stage | One year |

Golden questions, by position (topic only): 0 launch steps for a new digital subscription; 1 product types; 2 tax process; 3 accounting artifacts; 4 steps before launch; 5 general-ledger product group versus product line; 6 time to set up a product group; 7 payment preference name; 8 standard versus non-standard launch; 9 Mexico seller of record; 10 India standard marketplace; 11 a tax-related question for in-app purchase; 12 new versus old financial record-keeping system; 13 how to onboard to either system; 14 dependencies of onboarding to the digital launch org. Domain: launching digital subscriptions: launch steps, product types, tax, accounting, payments, Mexico, India and finance onboarding.

Golden-set edit history (positions are zero-based rows of the golden set; the reason is the commit title or the review text):

| Date | Positions changed | Reason |
|---|---|---|
| 29 Sep 2025 | First version, 15 rows | The data-generation Lambda was added with its dataset |
| 15 Oct 2025 | 6, 8, 9, 10, 13, 14 | Part of the change that stabilized RAGAS scores and moved the judge to Claude 3.7 Sonnet |
| 27 Oct 2025 | All 15 | Shipped with the assistant's move to Claude Sonnet 4; every row was edited |
| 30 Oct 2025 | 0 to 5, 7, 8, 10, 13, 14 | Shipped with a prompt change to avoid markdown in answers |
| 3 Nov 2025 | 1, 5, 6, 11 | Prompt and ground-truth updates |
| 9 Dec 2025 | 9 | The Mexico seller-of-record answer missed two seller-of-record acronyms |
| 23 Feb 2026 | 13 | Edit made to unblock the pipeline (relevancy 0.521 and correctness 0.668 before; 0.996 and 0.746 locally after) |
| 1 Apr 2026 | 6, 12 | Ground-truth update |
| 15 Jun 2026 | 1 | Fix of the ground truth of the product-types query |
| 30 Sep 2026 | 7, 9 | Aligned with what retrieval returns after the parity fix (section 9.7) |
| 5 Oct 2026 | 6, 7, 9, 11, 14 | Aligned with the current launch guide when the assistant moved to Claude Sonnet 4.6 |
| 20 Oct 2026 | 4, 6, 10 | Shipped with the Opus 4.6 judge |

That is 11 edits after the first version. About 5 were part of a prompt, model or judge change; 3 were made to make the pipeline pass (23 Feb, 30 Sep, 20 Oct).

Worked example of one golden row (shape, using the payment-preference-name query after the 30 Sep 2026 fix; the scores come from one notebook run after the fix):

| Field | Value |
|---|---|
| Question | What is a payment preference name? |
| Ground truth | A written answer. The 15 ground truths run from 66 to 298 words, mean about 169 (dataset as of 22 October 2026). This one says the name identifies a preset payment-method setup that is reused for later charges, refunds and disbursements, and gives the field names used by the payments API |
| Retrieved chunks | 4 chunks of text, kept after reranking |
| Answer | Parker's streamed answer built from those chunks |
| Scores | faithfulness 0.33, context precision 1.00, context recall 1.00, answer relevancy 0.82, answer correctness 0.71 |
| Rule | Correctness 0.71 is below 0.75, so the fallback applies. Relevancy 0.82 is at least 0.8. The row passes through the fallback |

A real answer, before and after a change of the knowledge base. After the latest service documents were synced into the knowledge base, the answer to the onboarding-dependencies question (position 14) changed. Before: four dependencies were listed (completing the tax requirement document, the launch requirements form, business requirements review and approval, and general-ledger creation with finance partners). After: two were listed (completing the tax requirement document and approval of the seller of record), plus a note on process flow. Its correctness fell from 0.7914 to 0.4729. The saved comparison covers all 15 queries with the five scores per query; it has no date, no judge name and no environment.

Three outcomes of the rule on real rows:

| Row | Correctness | Relevancy | Result |
|---|---|---|---|
| Payment-preference query before the fix | 0.20 | 0.00 | Fails both checks |
| Payment-preference query after the fix | 0.71 | 0.82 | Passes through the relevancy fallback |
| Mexico seller-of-record query after the fix | 1.00 | 0.00 | Passes through correctness |

Example result row (shape only): the question text, Parker's answer, then five numbers between 0 and 1. In October 2026 the typical mean scores were: correctness 0.69, faithfulness 0.94, context precision 0.91, context recall 0.82, answer relevancy 0.79.

## 7. Interfaces

| Interface | Caller | Input | Output |
|---|---|---|---|
| Invoke the scoring Lambda | The integration test (AWS SDK Lambda client with 15-minute socket and call timeouts and a 30-second connect timeout) | Empty event, or the failed positions | Status, message, success flag, failed positions |
| Invoke the data-generation Lambda | The scoring Lambda (synchronous invoke) | Empty event, or the positions | Status and data file key |
| Bedrock Retrieve | Data-generation Lambda | Knowledge-base id, query, 10 results, hybrid search (keyword plus vector), reranking | Retrieved chunks |
| Bedrock streaming conversation | Data-generation Lambda | System prompt, user message, guardrail settings, maximum tokens, temperature 0.5 | Streamed answer |
| Bedrock model invocation | RAGAS, through the LangChain AWS classes | Judge model with 12,000 maximum tokens; Titan V2 for embeddings | Scores |
| S3 get, put, delete | Scoring Lambda | Data bucket and results bucket | CSV files |

Auth: the Lambdas and the test use IAM roles. The scoring Lambda may invoke only the data-generation Lambda. The integration-test role can invoke any Lambda (a known wildcard, section 11).

Pass rule contract: per query, pass if correctness is at least 0.75; otherwise pass if answer relevancy is at least 0.8; otherwise fail. The whole run passes only if every query passes. Faithfulness, context precision and context recall are saved but do not decide the result. Failed positions are the row positions in the scored table after its index is reset. On a retry run the table holds only the retried rows, so those positions are relative to the retried subset, not to the 15-row list.

The test reads the response like this: success flag true means pass. Success false and no failed positions means a configuration, file or internal error, and the test fails at once with the message. More than 6 failed queries means the test fails without a retry. Otherwise it runs once more for the failed positions only, and that run must pass.

## 8. Configuration, flags and environments

| Setting | Value | Notes |
|---|---|---|
| Judge model | Claude Opus 4.6 | Set as an environment variable of the scoring Lambda. The assistant's own configuration has the same default for the notebook |
| Judge maximum tokens | 12,000 | Judge temperature is not set, so the model default applies |
| Embedding model | Titan Text Embeddings V2 | |
| Required settings | Seven environment variables (results bucket, data bucket, data Lambda name, region, judge model, judge tokens, embedding model) | If any is missing the Lambda returns a configuration error at start |
| Guardrail | Bedrock guardrail id and version imported from the guardrail stack | A newer guardrail version became the default in the parity fix |
| Retrieval settings the data Lambda uses | 10 chunks retrieved, 4 used, hybrid search, relevance threshold 0.41, glossary chunk boost 1.16, Cohere Rerank 3.5 | Same as production |
| Answer token limit | 1,000 maximum tokens | The data Lambda's environment sets no value, so it uses the default in the assistant's configuration. The 3,000 in the deployment settings belongs to the assistant's own service and is not set on the data Lambda (stack code as of 19 November 2025). The manual notebook sets 3,000 |
| Parker model | Claude Sonnet 4.6, temperature 0.5 | The data Lambda uses whatever model the assistant uses in Beta |
| Pass rule defaults | correctness 0.75, relevancy 0.8 | Function defaults |
| Libraries | RAGAS 0.2.13, LangChain AWS 0.2.25, datasets 2.19.1, pandas 2.2.3, numpy 1.26.4, pyarrow 14.0.2, Lambda Powertools 3.20.0 | Pinned |
| Judge client | Read timeout 90 s, one attempt (no retries) | Separate from the assistant's shared Bedrock client |
| Concurrency | 4 workers, batches of 3 rows, each batch padded to at least 60 s | The comment says "respect 5 requests per minute", which is out of date (section 18) |
| Pipeline step | Java 21, Lambda compute, 30-minute step timeout, 3 step retries | The 30 minutes and 3 retries are in the generated workflow step, not in the CDK source (section 22) |
| Production stage | One-hour bake time and time-window blockers | Waits for Beta approvals |
| Feature flag | The reranker first merged on 19 March 2026 as a static setting that was off by default. On 15 April 2026 it became an A/B feature flag. The evaluation path did not send the flag's treatment, so it never reranked until the parity fix of 1 October 2026 passed it. The flag was removed on 22 October 2026, and reranking now always runs when no retrieval filter is set | See section 9.7 |
| Gate alarms | None | The role may emit CloudWatch metrics, but the code does not |

## 9. End-to-end flows

### 9.1 One gate attempt, end to end

Trigger: a deploy of the knowledge-base ingestion pipeline reaches the approval workflow of its Beta stage. Any code change in that pipeline triggers it, including new documents from the shared documentation package.

| # | Component | Action | Data in and out |
|---|---|---|---|
| 1 | Pipeline | Runs the "evaluation test" step in the Beta approval workflow, beside an end-to-end ingestion test and a file-upload test | In: the build with the test package. Out: the test result |
| 2 | Integration test | Starts and builds a Lambda client with long timeouts | In: an empty event |
| 3 | Integration test | Invokes the scoring Lambda and waits up to 15 minutes | Out: success flag, failed positions |
| 4 | Scoring Lambda | Invokes the data-generation Lambda | Out: key of the data file |
| 5 | Data-generation Lambda | Answers the golden questions (flow 9.2) | Out: data CSV in S3 |
| 6 | Scoring Lambda | Reads and deletes the data CSV, scores with RAGAS, writes the results CSV, applies the pass rule (flow 9.3) | Out: results CSV, response |
| 7 | Integration test | If success, it passes. If not, and at most 6 queries failed, it invokes the scoring Lambda again for the failed positions only. That run must pass (flow 9.4) | |
| 8 | Pipeline | If the step still fails, retries the step up to 3 times, so one attempt can be up to 4 test runs, each with its own in-test retry | |
| 9 | Pipeline | When the step passes, the Beta workflow completes and the production stage can start after its bake time | |
| 10 | People | If it never passes, the on-call investigates, or two people override the step. There is no manual approval after a pass. The step description says the step can always be bypassed with a two-person review. Overrides were used during the 100-day streak, and production deploys went out while the step was red | |

What the test depends on: the evaluation queries the knowledge base as it stands (section 5.1). The test does not wait for ingestion and does not read sync status.

Failure paths: a configuration, file or internal error returns status 500 without failed positions, and the test fails without retry. A run longer than the test's 15-minute Lambda limit shows as a timeout. 81 of 575 test runs (14%) timed out at about 900 seconds.

```
Pipeline(Beta) -> test -> scoring Lambda -> data Lambda -> KB + Parker model -> S3(data)
                               |  <--- data key ------------|
                               |-> S3(data) read+delete -> RAGAS(judge, embeddings) -> S3(results)
test <- {success, failed positions} <- scoring Lambda
test: failed and <= 6 -> scoring Lambda({failed positions}) -> must pass
Pipeline: FAIL -> retry step (up to 3) -> blocked / two-person override -> Production (after bake time)
```

### 9.2 Data generation: the golden questions

Trigger: a call from the scoring Lambda with an empty event (all 15) or with a list of positions.

| # | Component | Action | Data in and out |
|---|---|---|---|
| 1 | Handler | Parses the position list: split on commas into integers. A non-integer returns status 400 | In: event. Out: list or none |
| 2 | Handler | Builds the assistant's own configuration, knowledge-base service, tools manager and model service | |
| 3 | Dataset reader | Finds the golden set CSV next to the handler. Returns 404 if missing. Reads rows with the two required headers; values are trimmed | Out: 15 rows |
| 4 | Handler | If positions were given, keeps only those rows. Out-of-range positions are logged and skipped | Out: filtered rows |
| 5 | Answer generator, per row | Retrieves from the knowledge base: 10 results, hybrid search, Bedrock reranking with Cohere Rerank 3.5, glossary chunks scaled by 1.16, chunks with a score at or below 0.41 dropped, sorted by score | Out: chunks |
| 6 | Answer generator | Keeps the first 4 chunk texts | |
| 7 | Answer generator | Builds the system prompt from the production prompt text with a format call that fills four placeholders (table below): the knowledge-base context (the 4 chunks joined by spaces), today's date, a fixed evaluation user name and an empty thinking-instructions field | |
| 8 | Answer generator | Streams the answer through the model service with the Parker model, temperature 0.5, the guardrail and the tool settings. It collects only the text pieces of the stream. The answer token limit is the configuration default of 1,000 tokens (section 8). | Out: answer text |
| 9 | Writer | Writes the data CSV (question, answer, contexts as a JSON string, ground truth) to a temporary file and uploads it to the data bucket under one fixed key, overwriting the earlier file. A fixed key was chosen for simplicity | |
| 10 | Handler | Returns status 200 with the key. The temporary file is removed in all cases | |

The four prompt placeholders:

| Placeholder | Added to the production prompt | Production fills it with | Evaluation path before the fix | Evaluation path after the fix |
|---|---|---|---|---|
| Knowledge-base context | 30 Oct 2025 | The retrieved chunks | Not filled. The chunks were added at the end of the prompt and the placeholder text was sent as is | The 4 chunks joined by spaces |
| Person name | 23 Apr 2026 | The signed-in person's login name | Not filled | A fixed value, "evaluation" |
| Thinking instructions | 8 May 2026 (prompt-based thinking status updates, behind a feature flag) | Instructions that depend on that feature flag | Not filled | Empty text |
| Current date | 12 May 2026 | Today's date | Filled by a plain text replace | Filled by the format call, with today's date |

Failure paths: any exception in steps 2 to 9 returns 500. The CSV is written only after every selected query has succeeded, so one failed query fails the whole call. A Bedrock throttle or timeout inside the loop fails the call. After the parity fix the evaluation path passes no conversation details, so no feature-flag treatments apply to tools. The model service asks the tool gateway for the tool list only when a gateway address is configured; with no address it returns an empty tool list. The data-generation Lambda's environment sets no gateway address (stack code as of 19 November 2025), so no tool call can happen on the evaluation path and every answer is built from the retrieved chunks. If a later change added an address, a tool call would be possible and only the text pieces of the stream would be collected, so the answer could be partial. Two overlapping runs can overwrite each other's data file: 4 errors saying the data file could not be retrieved were seen in October 2026.

```
scoring Lambda --{positions?}--> data Lambda
data Lambda: CSV(15) -> per row: KB.retrieve(rerank) -> format prompt -> streamed answer
data Lambda: write CSV -> S3 put (fixed key) --{200, key}--> scoring Lambda
```

### 9.3 Scoring with RAGAS

Trigger: an invoke of the scoring Lambda by the test, or by hand through a local container.

| # | Component | Action | Data in and out |
|---|---|---|---|
| 1 | Handler | Builds configuration. If any of the seven required settings is empty, returns status 500 "configuration error" | |
| 2 | Handler | Reads the optional position list | |
| 3 | Client setup | Creates the Bedrock client for the judge (read timeout 90 s, one attempt) and a Lambda client (read timeout 900 s, connect timeout 10 s) | |
| 4 | Data fetch | Invokes the data Lambda and gets the key. Any error returns none, and the handler answers 500 "failed to retrieve evaluation file details" | |
| 5 | RAGAS setup | Creates the 5 metrics, the judge chat client (maximum tokens 12,000, no temperature set) and the Titan V2 embeddings (normalized) | |
| 6 | S3 reader | Reads the data CSV, builds lists of questions, answers, contexts (parsed with a safe literal parser, not eval; a code scanner had flagged eval), and ground truths. Deletes the S3 object after parsing. Failure returns 500 | |
| 7 | Evaluator | Loops over rows in slices of 3. Builds a dataset, calls RAGAS with 4 workers, keeps the input question, response and the 5 scores. Pads each batch to at least 60 seconds | Out: one table of up to 15 rows |
| 8 | S3 writer | Writes a temporary CSV named with an ISO timestamp, uploads it to the results bucket, and removes the temporary file. Failure returns 500 | Out: results CSV |
| 9 | Validator | Resets the table index; for each row passes if correctness is at least 0.75, else passes if relevancy is at least 0.8, else records the row position as failed | Out: flag, message, failed positions |
| 10 | Handler | Returns 200 with the message "All queries passed" or "Failed criteria for N queries", the success flag, and the failed positions if any | |
| 11 | Handler | Any unexpected exception is caught and returned as status 500 "internal error". Because it is caught, Lambda itself records a success | |

Edge cases: a 900-second Lambda timeout is a Lambda-level error, not a returned 500, so the test sees an invoke failure. About 7 to 8 judge calls per query make a full run about 110 calls (about 112 on average; the range seen is 110 to 140) in 7 to 8 minutes. The judge client has no retries, so one Bedrock throttle fails the run, and the pipeline then re-runs everything.

When RAGAS cannot score a metric (read from the scoring code and the public RAGAS library defaults; the cases below were not seen in logs):

| Case | What happens |
|---|---|
| A judge call fails, times out after 90 s or returns output that cannot be parsed | The scoring code does not ask RAGAS to raise on errors, and the library's default is to continue and return an empty (NaN) value for that metric of that row. The library also has its own per-job timeout (default 180 s) and its own retries (default up to 10) inside each job; the Bedrock client itself makes one attempt |
| An empty or NaN score reaches the pass rule | A comparison with NaN is false, so the correctness check fails and the relevancy check fails, and the row is recorded as failed. The run still writes the results CSV |
| The answer is a guardrail message or a refusal | It is scored like any answer. A refusal-shaped answer gets answer relevancy 0 (seen for the Mexico query), so only correctness can pass it |
| Zero chunks survive the relevance cut-off | The contexts list is empty |
| The Lambda's own 900-second limit | The invoke fails at the Lambda level. The test's wait ends after about 15 minutes (a 897-second wait appears in logs as a timeout) |

Pacing: after each batch of 3 rows the code sleeps until at least 60 seconds have passed since that batch started. The wait is a floor per batch, not an addition. With 15 rows there are 5 batches and 4 waits (none after the last batch), so a run lasts at least about 4 minutes plus the time of the last batch. The median run of 8 minutes shows that most batches take longer than 60 seconds anyway.

Judge and embedding calls per row. The logs give a mean of about 7.5 judge calls per row. The table derives the calls per metric from the public RAGAS 0.2.13 source with its default settings (answer relevancy asks the judge 3 times; context precision asks once per retrieved chunk, up to 4 here). It is a derivation from library defaults, not a log count.

| Metric | Judge calls per row | Embedding requests per row |
|---|---|---|
| Faithfulness | 2: split the answer into statements, then check each against the chunks | 0 |
| Answer relevancy | 3: one question-generation call per strictness step (default 3) | 4 if the embeddings class makes one request per text: 1 for the real question, 3 for the generated questions |
| Context precision | Up to 4: one per retrieved chunk | 0 |
| Context recall | 1: all ground-truth sentences in one call | 0 |
| Answer correctness | 3: statements of the answer, statements of the ground truth, one classification | 2: the answer and the ground truth |
| Total | Up to 13 | About 6 |

The derived total of up to 13 judge calls is higher than the logged mean of 7.5 per row. The logged mean is the figure used in this file, and section 22 lists the difference. The likely cause is that rows lose calls on the failure paths in the table above: a judge call that times out after 90 s with one attempt, or returns output that cannot be parsed, ends that metric for the row. The token-metrics method (tokens divided by rows) may also differ from a per-call count. This cause is derived, not read from a log. Answer relevancy compares the judge's generated questions with the real question by embeddings, and answer correctness uses an embedding similarity of the answer and the ground truth. The embedding model is Titan Text Embeddings V2, the same family the knowledge base uses.

The two clients: the scoring Lambda's Lambda client waits up to 900 s with a 10 s connect timeout. The integration test's own Lambda client waits up to 15 minutes with a 30 s connect timeout. They are different clients.

The five RAGAS metrics (RAGAS is an open-source Python library for testing RAG applications; it takes the question, the answer, the retrieved chunks and a ground truth, and uses an LLM as judge plus embeddings):

| Metric | How it is computed | What a low value means |
|---|---|---|
| Faithfulness | The judge splits the answer into claims and checks how many are supported by the retrieved chunks | The model made things up |
| Answer relevancy | The judge writes a few questions that the answer would answer. Their embeddings are compared with the real question by cosine similarity | The answer went off topic |
| Context precision | Whether the useful chunks are near the top of the retrieved list | Ranking is poor |
| Context recall | How much of the ground truth is covered by the retrieved chunks | Retrieval missed facts |
| Answer correctness | The judge splits the answer and the ground truth into claims and sorts them into correct, extra and missing. An F1 score is formed from those. It is mixed with embedding similarity of the two answers. The default mix is 75% fact check and 25% similarity | The answer differs from the human answer |

The team kept the default weights and never changed the judge temperature. When scores looked too strict, the team lowered the threshold instead.

Why the gate uses correctness: faithfulness only says the answer agrees with the chunks. If retrieval pulls the wrong chunk, an answer can be faithful and still wrong. Correctness compares with a human-written answer, so it catches both bad retrieval and bad generation. Why the relevancy fallback: the ground truths are short. If the assistant leaves out a small detail or phrases it differently, correctness falls even when the answer is fine. The test plan recommended relevancy as a backup. The trade-off: fewer false failures, but relevancy does not check facts. A wrong answer that stays on topic can pass. In one run with the Opus judge a row passed with correctness 0.33 because its relevancy was high. In October 2026, 38% of rows passed only through the relevancy rule and 53% of rows had correctness below 0.75. A safer rule would keep a correctness floor (for example 0.5) even when relevancy is high; the lasting fix is fuller ground truths.

Why relevancy needs an embedding model: it compares the judge's generated questions with the real question by cosine similarity. The team used Titan Text Embeddings V2, the same embedding model as the knowledge base, so questions and chunks are compared in one space.

### 9.4 The test's retry logic

Trigger: the first scoring invoke returns success false.

1. If the response has no failed positions, fail at once with the message (this covers configuration errors, missing files and internal errors).
2. Count the failed positions by splitting on commas. If more than 6, fail with "too many failures, retry not attempted".
3. Otherwise put the failed positions into the request and invoke again. Assert success. A failure message says the evaluation should succeed after retry with the failed positions.

Reasons and numbers: only the failed queries are re-run because re-running all 15 costs time and judge quota. The limit of 6 was chosen because the expectation at design time was 1 or 2 noisy failures, and more than 6 would mean a real drop. In practice the first run never had more than 6 failing rows (mean failing rows per first run rose from 1.0 in November 2025 to 3.3 during the long streak), so that branch never fired. The cap stays a literal in the test; a reviewer had asked for a named constant. The in-test retry fully passed only about 10% of the time (44 of 454 retry runs), and never fully passed during the long streak, because queries that fail usually fail again. (The source figure for the streak is "0 of 112", where 112 counts the full 15-row evaluations in the streak; see section 9.7.) A review also asked for the retry count to come from the test's input parameters; follow-up work was promised and not found. A standard-deviation check was recommended (spread of correctness under 0.1) but needs 5 to 10 runs per query, which multiplies cost and time near the 15-minute limit, so it is used when tuning, not on every run. Among the 82 passed attempts, 49 passed on the first test run of the attempt (60%) and 33 passed only after the pipeline re-ran the whole test (40%, about 4 in 10). The count comes from the test logs grouped by time.

### 9.5 Judge model history

| Date | Judge | Reason |
|---|---|---|
| 2024 | Claude 3 Sonnet | Proof of concept notebook |
| 27 Aug 2025 | Amazon Nova Micro | Notebook switched to the LangChain AWS Bedrock classes; Nova chosen because it is cheap, fast and does not use the small Claude quota |
| 3 to 7 Oct 2025 | Nova Micro, 10,000 maximum tokens, 32 workers | First scoring Lambda, pass rule 0.8 and 0.8 |
| Oct 2025, undated | Nova Micro, 10 repeat runs of the 15 queries | The India query failed 10 of 10 and the Mexico query 9 of 10. Other queries were 0.05 to 0.10 below 0.8. The assistant's answers barely changed, so the judge added noise. Design of the test: 10 repeat runs of the 15 queries with Nova Micro at its default temperature, the same answers re-scored. The write-up recommended a higher token limit and a balanced threshold of 0.75 for correctness and 0.7 for relevancy |
| 15 Oct 2025 | Claude 3.7 Sonnet, 12,000 tokens, separate judge client with a 50 s read timeout | Stabilize scores. With 12K tokens Claude timed out under the shared 15-second Bedrock timeout, so a separate client was added. Raising the shared timeout was rejected because it would also hurt users. On the first run after the change, 14 of 15 queries scored 0.79 or higher on correctness and one scored 0.561 |
| 10 Dec 2025 | Same, read timeout 90 s, workers 4 | Too many concurrent Bedrock calls |
| 13 Feb 2026 | Claude Sonnet 4.5 | Upgrade. It shipped inside a change titled about a tool-invocation test message |
| 5 to 7 Oct 2026 | (generator, not judge) the assistant moves from Sonnet 4 to Sonnet 4.6 | Sonnet 4 reached end of life on 14 October 2026; hybrid search was added |
| Mid-Oct 2026 (first used in Beta 14 Oct; shipped 20 to 21 Oct) | Claude Opus 4.6 | Avoid a Sonnet judge scoring Sonnet answers; Sonnet 4.5 was near deprecation; three ground truths were rewritten at the same time. The notebook passed 15 of 15 |

The gate's first run was 27 October 2025, after the switch to Claude 3.7 on 15 October, so the gate most likely never ran with Nova as judge. Opus and Sonnet are both Claude, so the judge is a bigger tier, not a different family. Nova was the only judge from a different family. A judge from another family or a panel of two judges would reduce self-preference risk.

About LLM judges in general: they are not fully stable, can favor answers from their own model family, can favor longer answers and depend on good ground truth. The team measured noise with repeat runs, used a bigger judge than the generator, retried failed queries and reviewed ground truths. Self-preference was not measured directly. The code sets only maximum tokens, so the judge runs at the model's default temperature, which is not zero and adds noise to every score. When the judge changes, scores change. To tell judge drift from assistant drift, hold one side still: save the answers and score them with the old and the new judge. In October 2026 the generator and the judge changed in the same month, so the two effects are mixed in the data. A stability test of about 10 runs before shipping Nova would have shown earlier that it was a poor choice. The 2024 proof of concept already used a Claude judge, so a baseline existed.

Why RAGAS and not Amazon Bedrock Evaluations: the reasons recorded at design time were that Bedrock's RAG evaluation had fewer retrieval metrics and that it was seen as in preview. Public AWS announcements say RAG evaluation became generally available on 20 March 2025, which is before the design decision (August to September 2025), so the preview reason does not match the public record; the other reasons remain. Another internal team already used RAGAS. RAGAS runs on Bedrock models, so data stays in the account. Bedrock's toxicity checks were not needed because Bedrock guardrails cover that.

### 9.6 Threshold history

| Date | Rule | Reason |
|---|---|---|
| 11 Sep 2025 | Recommended in the baseline report: correctness at least 0.8, relevancy fallback at least 0.8, standard deviation of correctness at most 0.1 | Baseline on 15 queries. The standard-deviation gate was never built |
| 7 Oct 2025 | Coded: correctness at least 0.8, relevancy at least 0.8, per query, all must pass | |
| Oct 2025 | Findings write-up recommends 0.75 and 0.7 | 10-run Nova test |
| 28 Oct 2025 | Retry of failed queries only, cap 6 | |
| 30 Jan 2026 | Correctness 0.75, relevancy stays 0.8 | Correct answers failed because they missed small details of the ground truth. A 52-day red streak ended that same day. The evidence available then: the product-types query failed in 52 of 56 full runs and the Mexico query in 38 during the 52-day streak, and correct-looking answers were read by eye. The noise figure known then was the baseline standard deviation of correctness for one query, 0.0995 over 10 runs (Sep 2025), so a bar of 0.8 leaves almost no margin |
| Feb to Oct 2026 | Ground truths edited again in 6 of the 11 commits (section 6) | The streak causes are in section 9.7 |

The gate is per query, not an average, because an average can hide one very bad answer, and one wrong launch answer is what hurts a user. The weights of the RAGAS metrics and the judge temperature were never changed; the thresholds were lowered. Lowering the bar was a quick fix. The better fix would have been fuller ground truths.

Probability: if every query had a 5% chance of a noisy failure, a good build would pass all 15 with probability 0.95 to the power 15, about 46%. In real data about 1 in 7 rows (15%) fail the rule in a typical run, so a clean first run is rare: 6% overall (31 of 515) and 19% with the Opus judge (9 of 48). That is why retries exist and why a rule with an average floor plus a hard per-query floor (for example 0.5) would be less flaky and still catch a dangerous answer.

What 15 queries can show: the two measured per-query standard deviations of correctness, 0.07 (median, October 2026) and 0.0995 (baseline, September 2025), divided by the square root of 15 (about 3.9), if queries were independent, give about 0.018 and 0.026 on the run average. Two standard deviations of the larger value is about 0.05, so a drop smaller than about 0.05 looks like noise. This is a derived estimate, not a measured one. Noise on one query is about 0.07 to 0.2 (median standard deviation 0.07, maximum about 0.20), so a per-query drop of 0.05 is invisible. If 14% to 15% of rows fail by chance, all 15 pass only about 10% of the time. A red gate is a noisy signal. The gate catches big breaks on a specific question, and is not a way to measure small changes. Ground-truth edits and threshold changes happened in the same windows as recoveries, so any claim that a fix caused a recovery must name every change in that window.

### 9.7 The long red streak and the prompt and reranker parity fix

Trigger: the gate failing on the same two queries for months. Engineers compared the evaluation path with the production code path.

Streak facts: the last pass before it was 23 June 2026 and the next was 2 October 2026 (100 days, 24 June to 1 October). 117 test runs fell in it: 66 failed on scores, 4 failed to read the data file and 47 timed out. None of about 30 pipeline attempts passed. Two queries failed almost every time. The scoring Lambda logged 112 evaluations of the 15 rows in the streak window. The per-query counts below are out of those 112 logged evaluations; they are log counts, so they are looser than counts of saved result files. The Mexico seller-of-record query (position 9) failed in all 112, and the payment-preference-name query (position 7) in 110 of them. In June, before the streak, they had failed 0 of 38 and 1 of 38 runs. During the streak, production deploys went out with two-person overrides. The exact count of overrides is not known.

| # | Step | What happened |
|---|---|---|
| 1 | Production prompt gains a placeholder | On 30 October 2025 the production prompt got its first placeholder for the retrieved context, and production started filling it with a string-format call. The evaluation path kept appending the context at the end and sent the placeholder as literal text. Both used the same prompt constant |
| 2 | More placeholders | Three more placeholders came in April and May 2026. A change on 12 May 2026 added the current date to the prompt, and the evaluation path filled only that one with a plain replace. The other three stayed literal |
| 3 | Reranker in production | The first reranking code in the assistant was written on 9 March 2026 and merged on 19 March 2026 (the first date is the commit's authoring date, the second the merge date). It shipped switched off by default, until product managers reviewed reranked answers. On 15 April 2026 reranking moved behind an A/B feature flag, so only the treatment arm reranked. The review that removed the flag on 22 October 2026 says the treatment arm had run at 100% for a month. The evaluation path passes no feature-flag treatments, so it did not rerank |
| 4 | The gate still passed | Between November 2025 and June 2026 the gate still passed 52 times despite these gaps, so the gaps alone did not break it |
| 5 | Trigger in late June 2026 | More teams' knowledge bases joined through the Federated KB self-service portal, which added documents and made retrieval noisier. Beta Titan embedding calls rose from about 12.2K in May to about 79.7K in June 2026 (input tokens from 0.7M to 14.2M), which fits a large ingestion. Production reranked the requests in the treatment arm of the flag, which filtered part of that noise for those requests. The evaluation path had no reranker, so the two queries pulled wrong chunks and failed every run. The link between the federated knowledge bases and the streak is the team's own knowledge; AWS data shows the embedding spike, not which document caused which failure |
| 6 | Fix (30 Sep to 1 Oct 2026) | Build the prompt the same way as production (all four placeholders filled with a format call), pass the reranker treatment to retrieval, use a newer guardrail version as the default, and rewrite the ground truths of the two queries (Mexico query had missed two seller names) |
| 7 | Build fix | The assistant's pipeline could not package the scoring Lambda after the dependency set's default moved to Python 3.12, while the Dockerfile pinned 3.10. A second change moved to Python 3.12, numpy 1.26.4 and pandas 2.2.3 so the fix could deploy |
| 8 | Result | Gate passed on 2 October 2026. Before and after figures for the two queries are in the table below |
| 9 | Later reranker clean-up | On 22 October 2026 the feature flag was removed after the treatment arm had run at 100% for a month; the evaluation path now always reranks, as long as no retrieval filter is set |

Before and after the fix, from one notebook run per state that used the same helper as the data-generation Lambda:

| Metric | Payment-preference query before | after | Mexico query before | after |
|---|---|---|---|---|
| Faithfulness | 0.71 | 0.33 | 0.13 | 0.50 |
| Context precision | 0.00 | 1.00 | 0.00 | 1.00 |
| Context recall | 0.00 | 1.00 | 0.20 | 0.67 |
| Answer relevancy | 0.00 | 0.82 | 0.00 | 0.00 |
| Answer correctness | 0.20 | 0.71 | 0.26 | 1.00 |

What the evidence shows about the two queries: before the fix the retrieved chunks did not contain what the ground truth asked for (context precision and recall near 0). The payment-preference ground truth described an onboarding process that is not in the chunks that reranked retrieval surfaces. The Mexico ground truth required facts that are not in the retrieved chunks, and it scored Parker's accepted answer (a partial refusal that asks to confirm the marketplace and redirects to a request form page) at 0 relevancy. After the fix the chunks matched, and the ground truths were rewritten to match them. The fix changed three things at once (prompt, reranker, ground truths), so the improvement cannot be split between them.

Counts in the streak: the 117 test runs split into 66 that produced scores and failed on scores, 4 that could not read the data file and 47 that timed out. The figure 112 counts evaluations of the 15 rows logged by the scoring Lambda in the streak window; retry runs hold fewer rows and are not in it. It is within one of 66 + 47 = 113, so the two counts are close but not shown to be the same set of runs. A run that timed out at the Lambda's 900-second limit cannot write a result file. The 112 here is unrelated to the figure of about 112 judge calls per full run in sections 9.3, 12 and 17: the two are equal only because 15 rows times about 7.5 calls per row is about 112.

Other effects found while diagnosing: the evaluation path never filled the knowledge-base placeholder, and two ground truths were out of date. Why it took 100 days: the gate had no alarm and no named owner. A red Beta step only shows up when someone opens the pipeline. About 40% of red runs were timeouts, so it looked like infrastructure noise. Overrides made it easy to wait.

Evidence about older decisions: the switch from Nova to Claude on 15 October 2025 was measured on a path that matched production, because the first placeholder arrived on 30 October. The threshold change of January 2026 and the Sonnet 4.5 judge of February 2026 were decided while the evaluation path was already drifting. No automated parity test exists. The wanted test builds the prompt on both paths for the same input and compares them, plus the retrieval settings. Nothing fails a build if the two drift again. The date in the prompt means the prompt text changes daily, so answers can differ across days.

After the fix:

| Window | Events |
|---|---|
| 3 to 19 Oct 2026 | The ingestion gate passed only 3 of 54 runs. The model change, the older Sonnet 4.5 judge and stale ground truths were all in this window |
| 5 Oct 2026 | The assistant moved to Claude Sonnet 4.6 through its own pipeline, which has no RAGAS step |
| 14 to 16 Oct 2026 | The Opus 4.6 judge was already in use in Beta, but 20 of 20 runs still failed |
| 19 to 21 Oct 2026 | An ingestion fix for documents with empty tags was written and merged (section 16) |
| 20 to 23 Oct 2026 | The Opus judge shipped with ground-truth fixes. 14 passes. The passes followed the ground-truth fixes, not the judge change alone |
| 22 Oct 2026 | The reranker flag was removed. The evaluation path already reranked through a fixed treatment, so its behavior did not change |
| 26 Oct and 28 to 29 Oct 2026 | Red again. The gate is still flaky. In the code, the assistant package had one change in this window (a security fix to a feedback script) and the evaluation Lambda package had none. The empty-tags ingestion fix merged on 21 October was expected to let 13 more Beta documents index at the next refresh, so it could change which documents the 15 queries see |

Other red streaks: 9 December 2025 to 30 January 2026 (52 days): the product-types query failed in 52 of 56 full runs and the Mexico query in 38, because correct answers missed small ground-truth details. It ended the day the threshold went from 0.8 to 0.75. 25 February to 27 March 2026 (30 days): the assistant package changed in this window: the normalized-query prompt (2 March), the first reranking code, off by default, and multi-launch summary support (authored 9 March, merged 19 March), a change removing SLAs from the summary (11 March), and a prompt change to redirect users to a request form page when a question cannot be answered (20 March). The ground truth of position 13 was edited on 23 February.

Coupling between pipelines: the data Lambda uses whatever model the assistant has in Beta. Around the move to Sonnet 4.6 the ingestion gate was mostly red for about two and a half weeks, so a change in one pipeline blocked a different one.

### 9.8 Where results are stored and how a failure is read

| What | Where |
|---|---|
| Input data | S3 data bucket, fixed key, deleted after it is read |
| Scores | S3 results bucket, timestamped CSV, versioned, 30-day expiry. Seven columns |
| Gate verdict | Test log and pipeline step state. Logs have no expiry |
| Lambda logs | CloudWatch, one year |
| Metrics for graphs or alarms | Not emitted. The role may call the metrics API but the code never does |
| Reports | Manual documents: the baseline results, the results after a service-document sync, and a spreadsheet comparing Sonnet 4 with Sonnet 4.6. It holds one scored run per sheet of the 15 queries (the number of runs per model is not stated). Mean over the 15 rows, Sonnet 4 against Sonnet 4.6: correctness 0.698 against 0.599, relevancy 0.796 against 0.711, faithfulness 0.863 against 0.938, context recall 0.79 against 0.774, context precision 0.867 for both, answer length 1,064 against 900 characters. Two rows were scored for Sonnet 4 on older ground truths. The gate did not run on this comparison |

A CSV was chosen because it is easy to open and share with product managers. The notebook's results go into a separate folder of the results bucket, because the design review asked that notebook and pipeline results not share a folder name. When the gate fails the on-call opens the results CSV, checks which queries failed, checks whether the change touched documents, then fixes the document, the ground truth or retrieval settings. Reading scores: when faithfulness is about 0.94 but correctness is about 0.69, the assistant sticks to what it retrieves and the right chunks are near the top. Context recall of 0.82 shows that some ground-truth facts are not retrieved. Low correctness with high faithfulness points at the ground truths and the documents, not at the model.

### 9.9 Manual notebook run

Trigger: an engineer changes the assistant's prompt, model or retrieval and wants RAGAS numbers before merging.

1. Open the evaluation notebook in the assistant's package.
2. The notebook reuses the same answer-generation function as the data Lambda and passes the tools manager to the model service. Maximum tokens are set to 3,000 to match the deployed value.
3. It runs RAGAS in batches of 3 with the judge from the assistant's configuration (Opus 4.6 by default). It reads the same golden set, the same answer-generation helper and the same retrieval settings as the gate, so its numbers are expected to be close to a gate run. That expectation was not tested against paired runs; the notebook fix results on the two stuck queries and the later gate pass are the only observed match.
3b. Results are written to a separate folder of the results bucket.
4. The engineer pastes results, or links a spreadsheet, in the code review. This was done for the move to Sonnet 4.6.

Model and prompt changes to the assistant itself go to production through the assistant's pipeline, which has no RAGAS step. A gate there was planned in September 2025 and is not built.

### 9.10 Federated knowledge bases (planned extension)

The Federated KB portal lets other teams bring their own content into Parker. Federated content has no gate today, because it arrives through a weekly sync path. The plan: 10 to 15 ground-truth questions per team and a check after each weekly sync. The team decided it should alert the owning team rather than roll back, because a failure may be an old ground truth, not a bad document. No concrete design exists beyond the points above: where the questions would live, the per-team data model, who is alerted, the schedule and the cost are not designed. The strategy document aims at 15 ground-truth queries per team and about 30 registered federated knowledge bases; as of 28 Oct 2026, 19 knowledge bases from 18 teams were registered. If the golden set grew to 100 queries or to about 30 teams, a 15-minute Lambda would not fit; the work would be split with a Step Functions Map of a few queries per Lambda and a request for more judge quota.
