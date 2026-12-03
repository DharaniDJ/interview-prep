# The RAGAS evaluation gate for Parker, the AI assistant (part 2 of 2: sections 10 to 22)

Part 1 holds sections 1 to 9. Section numbers continue here.

## 10. Reliability and error handling

| Topic | Behavior |
|---|---|
| Judge throttling and errors | The judge client has no retries on purpose, so failures are clear and no batch is silently skipped. A reviewer's automated comment asked to skip failed batches; it was declined because skipping hides missing data and validation would fail anyway. The cost: one throttle fails the whole run and the pipeline re-runs everything, which is the most expensive kind of retry. A small retry for throttling only would be cheaper |
| Concurrency | In December 2025 "service unavailable" errors from Bedrock were fixed by cutting workers from 32 to 4. Judge read timeouts were fixed with a separate judge client and a 90-second timeout. The assistant's shared client was not changed, because a longer timeout there would hurt users. In December 2025 the scoring Lambda also timed out 27 times while Claude 3.7 was slow |
| Pacing | The batch padding comment cites 5 requests per minute. That came from the notebook days, when the Beta Claude quota was very small. Each batch still makes about 20 judge calls, so the pacing does not keep traffic under 5 per minute. What fixed the errors was cutting workers to 4. The pacing should be removed or based on the real quota |
| Retries | In-test retry of failed queries once (cap 6), plus up to 3 pipeline step retries. One gate attempt can be up to 4 full runs. Most blocked attempts used all 4. That hides noise and costs more. Better: 0 or 1 pipeline retries and fix noise at the source |
| Timeouts | The test runs on Lambda compute with a limit of about 15 minutes. A full run often takes 10 to 12 minutes, and a retry adds more, so 1 in 7 test runs timed out. The assistant's other integration tests run on Fargate with a one-hour limit. Fix options: move this test to Fargate, or start the evaluation and check S3 for the result later |
| Idempotency and overlap | The fixed S3 key means overlapping runs (pipeline retries, manual runs) can overwrite each other. A run id in the key is the right fix |
| Partial data | The data file is written only when every selected query succeeded |
| Sync errors before the gate | In production on 28 October 2026, 79.3% of synchronizer step runs ended in error from Bedrock throttling (10 concurrent ingestion jobs allowed), and the workflow does not retry them. The same behavior in Beta would leave documents out of the knowledge base when the gate runs. The gate does not read sync status (section 5.1) |
| Bedrock outage | The run fails and the gate blocks, which is the safe side. In an emergency, a two-person override |
| Error returns | The handlers catch exceptions and return status 500 with a message. The Lambda platform then records success, so Lambda error metrics do not count them. 35 real Lambda errors were recorded in the year, 27 of them 900-second timeouts in December 2025 |
| Unmeasured assumption | The retry logic uses failed positions, and on a retry those positions refer to the retried subset. The test only checks success, so this has not been tested |

## 11. Security and access control

- Data stays in AWS because the judge is a Bedrock model. No personal data.
- The results bucket blocks public access, requires SSL, and uses S3-managed encryption.
- A code scanner flagged the use of eval in the CSV parsing. It was replaced with a safe literal parser.
- All configuration values are required, so a missing one fails at start.
- Known wildcards in IAM: Bedrock invoke on all models (flagged by a scanner and not changed); the metrics permission on all resources (not even used); the integration-test role may invoke any Lambda. The fix is to scope each to the exact model and function.
- Prompt injection: chunks from other teams' documents go into the judge's prompt for some metrics. Guardrails cover the assistant's answer, not the judge. There is no control for this today. A fix would mark chunks as quoted data in the judge prompt and alert if scores suddenly jump to perfect.
- Results hold the questions, Parker's answers and the five scores. The bucket uses S3-managed encryption, not a customer-managed key. The code logs stage messages and failed positions.
- The golden set is a trust input: changing a ground truth changes the verdict. It sits in source control, so edits need a code review, and no further control exists (section 13).
- The guardrail applies on the evaluation path as in production. If it intervenes, the streamed answer is the guardrail's message and it is scored like any answer. No such case is recorded.
- Production isolation: no evaluation permissions or buckets exist in the production account.
- Emergency override needs two people.

## 12. Performance, scale and cost

| Item | Value |
|---|---|
| Full run time | Median about 8 minutes, 90th percentile about 12.5 minutes. Opus median about 7 minutes. Sonnet 4.5 median about 10 minutes. A retry run median about 1.3 minutes |
| Early estimate | In September 2025 the design notes estimated 6 minutes 40 seconds (400 seconds) for 15 queries and about $0.0067 of Lambda cost per run |
| Judge calls per full run | About 112 (about 7.5 per query), about 182K input and 42K output tokens with Opus |
| Judge cost per full run | About $2 with Opus 4.6 at the public price of $5 per million input tokens and $25 per million output tokens (global endpoint; regional endpoints are listed at 10% more, about $2.16): 182K input tokens is $0.91 and 42K output tokens is $1.05, so $1.96. About $1.1 with Sonnet 4.5 at the public $3 and $15 per million tokens (low confidence on the token counts). Nova Micro would be about $0.015 |
| Data-generation Lambda run time | About 44 to 56 seconds on average per invocation, measured in the logs. The scoring Lambda waits for it, so it is part of the 8-minute median |
| Compute cost per run | About $0.04 as logged (scoring Lambda, test Lambda and data Lambda together); only the two Lambdas below are rebuilt, about $0.014. Check: the scoring Lambda at 2 GB for the median 480 s is 960 GB-seconds, about $0.013 at the public Arm price of about $0.0000133 per GB-second; the data Lambda at 1 GB for 50 s adds about $0.0007. The test Lambda runs for the full test time of about 8 to 15 minutes and adds the rest; its memory size is not stated in any source, so its share is not rebuilt |
| Early compute estimate | 400 s at 1 GB at the x86 price of about $0.0000167 per GB-second gives $0.0067, the early figure |
| Monthly judge spend | About $100 to $150 in October 2026, which is about 50 to 75 full runs a month at about $2 (the full history averages about 43 full runs a month: about 515 runs in 12 months) |
| Cost of one gate decision | Up to 4 full runs, so up to about $8 to $10 on a bad day |
| Moving off Nova | Nova costs one or two cents a run and Claude one to two dollars, but a false failure costs an engineer's time |
| Why a small golden set | Each question costs about 7 or 8 judge calls, and runs already take 7 to 10 minutes |
| Why Lambda and not Fargate | Fast start, simple and cheap. The cost is the 15-minute limit. 15 queries is already near it, so growth needs fan-out |
| Production volume (context) | About 17K to 30K model responses a month (20.7K in October 2026), mostly the automatic summary on the launch dashboard (95.4% of user queries over 3 months in usage data), with about 25 organic monthly users. The summary is generated without a person typing a question |

The team did not estimate judge cost before shipping. It was estimated later from Bedrock token metrics.

## 13. Testing and quality

| Area | Facts |
|---|---|
| Unit tests | The scoring Lambda has unit tests for configuration, client setup (including timeouts), selective query evaluation and failure messages. Line coverage 100% (185 of 185 lines) in October 2025; the review required 90%. The assistant's package had 295 tests at 98.10% coverage in October 2026 |
| Local run | The scoring Lambda container is built with Docker buildx for ARM64 under QEMU, run on port 9000 and invoked with curl. A README guide covers it. The stop timeout and function timeout are set to 900 s |
| Gate test | A JUnit integration test, tried first by cloning the test run in the pipeline |
| Golden set quality | 15 question and answer pairs written by the team from the launch guide, reviewed by a product manager and subject-matter experts. Ground truths were edited in 11 commits (section 6) |
| Golden set coverage | Only the launch-workflow domain. Getting expert answers for every domain was not practical; this domain was the main use case, and its documents use the same templates as others, so it is a fair sample. The risk is blind spots. In October 2026 an ingestion bug failed 58 documents whose tags were stored as empty lists (section 16), and the gate did not catch it: the failed group was application documents, which none of the 15 questions target. 13 Beta documents had failed too, so the Beta knowledge base the gate queries was affected in part. An earlier account places a similar tag-related bug in early 2026 (section 22). Questions from more domains would help |
| Ground-truth change control | None formal. One commit says an edit was made to unblock the pipeline, which is a warning sign. Some edits were real fixes, for example the Mexico answer missed two seller names. A process is wanted: every change links the source document and gets a reviewer who is not trying to ship |
| Judge check against humans | Only informal. Experts reviewed ground truths; correct-looking answers that failed were read by eye, which is how the bar moved from 0.8 to 0.75. No labeled set exists. A plan: label about 50 answers right or wrong and measure judge agreement. Until then the score is a smoke alarm, not a measurement. |
| Judge stability | Measured by repeat runs: 10 runs of 15 queries with Nova (two queries failed almost every run); correctness standard deviation 0.0995 for one query over 10 runs in the baseline; live standard deviation median about 0.07, maximum about 0.20 |
| Parity | No automated parity test between the evaluation path and production |
| Doc-sync test | The saved report re-evaluated all 15 queries after the latest service documents were synced into the knowledge base. It is undated (likely Oct 2025), gives no judge or environment, and compares one run before with one run after. Result:  mean correctness fell from 0.884 to 0.833 and one query from 0.791 to 0.473. This is the best evidence that the risk is real. No bad document is known to have been stopped by the gate; this cannot be proved, because blocked runs may be noise, timeouts or the team's own drift |

## 14. Build, CI/CD, deployment and rollout

- The CDK for the assistant defines the two Lambdas, two buckets and IAM, in two stacks, deployed only when the stage is not production.
- The ingestion pipeline's CDK creates the integration-test resources, lets the test role invoke the scoring Lambda, then adds a JUnit step on Java 21 with a 30-minute timeout and 3 retries. The step is set to require consistent revisions, meaning it runs against the same package revisions that the stage deployed. It runs beside an end-to-end ingestion test and a file-upload test. A runtime-coverage step in non-production stages waits for all three tests so it can collect coverage; it only reports and does not change the gate's result.
- The 30-minute timeout and 3 retries are the values shown in the generated pipeline structure for the step. The pipeline helper sets the run definition (runtime, compute engine, test class pattern) and the platform, but passes no timeout or retries. The generated step shows a timeout of 1,800,000 ms and 3 retries with no auto-retry setting. So both values come from the defaults of the approval-step construct.
- Rollout order in 2025: data-generation Lambda (29 Sep to 1 Oct), scoring Lambda and infrastructure (3 to 7 Oct), architecture fix to ARM64 (13 Oct), judge change to Claude 3.7 (15 Oct), selective query evaluation and failed-position reporting (22 Oct), pipeline step (23 Oct), first gate run (27 Oct), retry test (28 Oct).
- The assistant's own pipeline builds and deploys the two Lambdas. It has no RAGAS step.
- The documentation-ingestion step had been turned off and was re-enabled so service documents flow into the knowledge base.
- Rollback: revert the change, or use a two-person override at the pipeline. There is no separate off switch.
- Launch: the assistant launched 30 September 2025 using notebook results of 11 September 2025. The gate went live about four weeks later. The data-generation Lambda was ready on 29 September. The scoring Lambda shipped on 7 October and the first gate run was 27 October. To ship sooner the scope was cut to the ingestion pipeline only.
- Early failures were reported to stakeholders, better ground truths were requested, and knowledge-base content was updated. That, plus the judge change, took the extra weeks. Dated steps in the record: ground truths changed on 15 Oct, 27 Oct, 30 Oct and 3 Nov 2025; the judge changed on 15 Oct 2025; the first gate run was 27 Oct 2025, and 12 of the first 14 attempts passed. November was worse: 11 of 21 attempts passed.
- Cut or deferred: the standard-deviation check, a gate in the assistant's own pipeline, CloudWatch metrics and a cost estimate.
- Stakeholder acceptance of a blocking gate: showing the runtime and the Lambda cost, agreeing on a two-person override for emergencies, and a CSV that makes failures easy to debug.

## 15. Monitoring, alarms and operations

- There are no alarms on the gate in either account. The IAM role allows the metrics API but the code never sends metrics.
- A wanted fix: after each run send the pass result and the mean of each metric, then alarm after two red days, with the on-call as owner. No ticket for this is recorded.
- On-call procedure: see section 4.
- Logs: Lambda logs for one year; test logs without expiry.
- The gate has no named owner.
- A separate-pipeline idea for the documentation package (so a bad document cannot block a code deploy) was filed as a ticket and is still in the backlog. The concern behind it, raised early in design review, is that a document change in the shared package can block code deploys.
- With a gate that stays red for months, the override becomes normal and the gate is mandatory on paper only.

## 16. Incidents, bugs and fixes

| Date | What broke | Cause | Fix | Result |
|---|---|---|---|---|
| 13 Oct 2025 | Scoring Lambda failed with an entry-point error | No architecture set, so Lambda used x86 (Intel), but the pipeline builds on ARM64 | Set ARM64 | Deployed |
| 15 Oct 2025 | Nova judge scores unstable; Claude 3.7 with 12K tokens timed out under the shared 15 s Bedrock timeout | Judge noise; shared client timeout | Switch to Claude 3.7, add a separate judge client (50 s read timeout, one attempt) | 14 of 15 queries at 0.79 or higher on the first run |
| 30 Oct 2025 | Prompt drift begins | Production prompt got a context placeholder that the evaluation path never filled | Fixed on 30 Sep 2026 | See 9.7 |
| Dec 2025 | 27 Lambda timeouts at 900 s while Claude 3.7 was slow; "service unavailable" errors with 32 workers | Too many concurrent Bedrock calls | Workers 32 to 4, read timeout 90 s, Python upgrade to 3.10, clearer error messages | Fewer errors |
| 9 Dec 2025 to 30 Jan 2026 | 52-day red streak; product-types query failed 52 of 56 runs, Mexico query 38 | Correct answers missing small ground-truth details | Correctness threshold 0.8 to 0.75 | Gate recovered that day |
| 23 Feb 2026 | Old-versus-new record-keeping query failing (relevancy 0.521, correctness 0.668) | Ground-truth wording | Ground truth rewritten (locally relevancy 0.996, correctness 0.746) | Passing locally |
| 25 Feb to 27 Mar 2026 | 30-day red streak | Several assistant prompt and retrieval changes landed in the window (section 9.7) | None single change identified | |
| 24 Jun to 1 Oct 2026 | 100-day red streak | See 9.7 | Prompt and reranker parity, two ground truths, Python 3.12 build | Passed 2 Oct 2026 |
| 30 Sep to 1 Oct 2026 | Packaging failed on the assistant's pipeline | Dockerfile pinned Python 3.10 but the dependency set default moved to 3.12 | Python 3.12, numpy 1.26.4, pandas 2.2.3 | Fix could deploy |
| 3 to 19 Oct 2026 | Gate passed 3 of 54 runs | Model change to Sonnet 4.6, older judge, stale ground truths | Opus 4.6 judge and three ground truths rewritten | 14 passes 20 to 23 Oct |
| 19 to 21 Oct 2026 | The weekly refresh of the production knowledge base failed for 58 documents of one external application-document group; Bedrock gave an empty status reason | The documents' metadata stored tags as a list with no items, and Bedrock requires at least 1 item in a list attribute. All 55 readable metadata files of the failed documents had empty tags; 0 of 22 sampled indexed files did | Ingestion skips empty list attributes when it writes the metadata file (556 tests passed). In Beta, one failed document re-ingested without the empty tags went from failed to indexed, and 13 more Beta documents were expected to index at the next refresh | Found by reading the empty status reason against Bedrock's attribute rules. The 15 golden questions did not show it because they cover launch-workflow documents |
| Oct 2026 | Overlapping runs overwrote the fixed data key (4 errors) | Fixed key by design | Not fixed | Open |
| Oct 2026 | Red again on 26 Oct and 28 to 29 Oct | Changes in the window are listed in section 9.7 | | Open |

## 17. Metrics and results

| Number | Meaning | How measured | Period |
|---|---|---|---|
| 15 | Golden queries, in every version of the dataset; 515 of 515 full runs scored 15 rows | The dataset file and the evaluation logs ("starting evaluation on 15 rows") | Nov 2025 to Oct 2026 |
| 5 metrics, 75 scores per run | Metrics per query times queries | Result CSV columns | All |
| Correctness at least 0.75 or relevancy at least 0.8 per query | Pass rule | Code | Since 30 Jan 2026 (0.8 and 0.8 before) |
| About 515 full runs, about 454 retry runs, about 1,141 Lambda calls | Usage | Evaluation logs; CloudWatch invocations | Nov 2025 to Oct 2026 (calls from Oct 2025) |
| About 207 gate attempts, about 82 passed (about 40%); 575 test runs: 82 passed, 412 failed, 81 timed out | Gate history. "Attempt" means one pipeline try, which can be up to 4 test runs. Attempt grouping is by time, so it is an estimate; the run counts are exact | Test logs | 27 Oct 2025 to 29 Oct 2026 |
| First week 12 of 14 attempts passed; November 2025 11 of 21 | Early health | Same | Oct to Nov 2025 |
| 52, 30 and 100 days | Red streaks | Test logs | 2025 to 2026 |
| 117 test runs: 66 score failures, 4 data-file failures, 47 timeouts | Composition of the 100-day streak | Test and evaluation logs | Jun to Oct 2026 |
| Mexico query failed 112 of 112, payment-preference query 110 of 112 | The two stuck queries, counted over the 112 full 15-row evaluations the scoring Lambda logged in the streak | Same | The 100-day streak |
| Median 8 min, 90th percentile 12.5 min | Full run time | Lambda duration per run | Nov 2025 to Oct 2026 |
| 81 of 575 (14%) | Test runs that hit the 900-second limit | Test logs | Full history |
| 35 | Lambda errors (27 of them 900 s timeouts in Dec 2025) | CloudWatch errors | Oct 2025 to Oct 2026 |
| About 112 judge calls, 182K input and 42K output tokens | Per full run with Opus | Bedrock token metrics divided by rows evaluated | 15 to 29 Oct 2026 |
| About $2 per run, $0.04 compute, $100 to $150 a month | Cost estimates at assumed list prices | Tokens times price | Oct 2026 |
| About 15% of rows fail the full rule (17% with Sonnet 4.5, 13% with Opus) | Row failure rate | Result CSVs from 81 runs | Oct 2026 |
| 38% of rows pass only through relevancy; 53% have correctness below 0.75 | Fallback reliance | Result CSVs | Oct 2026 |
| 6% of first runs fully clean (31 of 515); 19% with Opus (9 of 48) | First-try pass | Evaluation logs | Full history; Oct 2026 |
| In-test retry fully passed 44 of 454 (about 10%) | Retry rescue | Evaluation logs | Full history |
| Mean failing rows per first run 1.0 (Nov 2025) to 3.3 (streak); never above 6 | Retry cap check | Evaluation logs | Full history |
| Payment-preference query: correctness 0.20 to 0.71, relevancy 0.00 to 0.82. Mexico query: correctness 0.26 to 1.00 | Effect of the parity fix on the two stuck queries, all five metrics in section 9.7 | One notebook run before and one after | 30 Sep 2026 |
| 11 | Commits that edited the golden set after the first version | Git history of the dataset | 15 Oct 2025 to 20 Oct 2026 |
| 0.0995 | Standard deviation of correctness for one query over 10 runs | Baseline report | Sep 2025 |
| Median 0.07, maximum about 0.20 | Standard deviation of correctness across queries | Result CSVs | Oct 2026 |
| Nova 10-run test | India query failed 10 of 10, Mexico 9 of 10, others 0.05 to 0.10 under 0.8 | Findings write-up | Oct 2025, undated |
| 14 of 15 at 0.79 or higher, one at 0.561 | First run after the Claude 3.7 switch (single run) | Code review text | Oct 2025 |
| Correctness mean 0.884 to 0.833; one query 0.791 to 0.473 | After a service-document sync | Doc-sync report, undated, likely Oct 2025 | 2025 |
| Baseline 11 Sep 2025: faithfulness 0.957, context precision 0.963, context recall 1.0, relevancy 0.725, correctness 0.852 | Notebook baseline on 15 queries | Baseline report | Sep 2025 |
| Latest scores: correctness 0.69 (Sonnet 4.5 judge 0.667; Opus 0.703), faithfulness 0.94, context precision 0.91, context recall 0.82, relevancy 0.79 | Mean over runs | Result CSVs | Oct 2026 |
| Weakest queries: digital launch org onboarding dependencies 0.37; product types 0.47; accounting artifacts 0.52 | Mean correctness | Result CSVs | Oct 2026 |
| 100% line coverage (185 of 185) | Scoring Lambda unit tests | Coverage report | Oct 2025 |
| 12.2K to 79.7K Titan embedding calls; 0.7M to 14.2M input tokens | Beta ingestion before the streak | Bedrock metrics by model | May to Jun 2026 |
| 58 | Documents that failed ingestion in the production refresh of 19 October 2026 (tags stored as empty lists) | Change description of the ingestion fix | Oct 2026 |
| No alarms | Gate monitoring | Alarm listing | Now |

Figures the data does not give: a count of queries above 15; a percent improvement in assistant accuracy; a count of bad releases prevented; a zero Lambda error count (the handler returns errors as a 500 response, and 35 real errors were counted).

## 18. Decisions and trade-offs

| Decision | Options | Chosen | Why | Trade-off |
|---|---|---|---|---|
| Framework | RAGAS, Bedrock Evaluations | RAGAS | RAG metrics, used by another internal team, Bedrock evaluation was in preview | The team owns upgrades |
| Where to run | Notebook, production runtime, pipeline | Pipeline, plus the notebook for manual runs | Automatic block | Adds 7 to 15 minutes to Beta |
| Compute | Zip Lambda with layers, integration-test run on Fargate, container-image Lambda, ECS service | Container-image Lambda | 345 MB exceeds 250 MB, fast start, reusable by ingestion workflows. Fastest to ship for the launch. This option was favored for speed | 15-minute limit, already close |
| Shape | One Lambda, two | Two | Keep RAGAS out of the Lambda that serves users, reuse the assistant's code | Lambda-to-Lambda call; fixed S3 key can race |
| Pipeline mechanism | Integration-test approval step, custom approval Lambda | Integration-test approval step | It is the standard way to run tests as approval steps in the CI/CD pipeline and gives logs, run history and retries | Tied to the pipeline's step limits (timeout, retry count) |
| Invoke path | API Gateway, direct Lambda invoke | Direct invoke | Simpler, not required | None |
| Gate metric | All 5, correctness only, correctness plus fallback | Correctness plus relevancy fallback | Grounded in truth, fewer false failures | 38% of rows pass on relevancy only |
| Aggregation | Average, per query | Per query, all must pass | One bad answer cannot hide | Flaky: 6% clean first runs |
| Threshold | 0.8, 0.75 | 0.75 (from 0.8) | Correct answers failed on missing ground-truth detail | Lower bar; ended a 52-day red streak |
| Judge | Nova Micro, Claude Sonnet, Claude Opus | Nova, then Claude 3.7, then Sonnet 4.5, then Opus 4.6 | Stability, token limit, avoid Sonnet judging Sonnet | Cost about 100 times Nova; still Claude |
| Flakiness handling | Standard-deviation gate, more runs, retry | One retry of failed queries, cap 6, plus 3 step retries | Cheap | Up to 4 runs per attempt; retry rescues about 10% |
| Rate limits | More quota, pacing, fewer workers | Batches, pacing, 4 workers | "Service unavailable" at 32 workers | Slower runs |
| Gate location | Ingestion pipeline, assistant pipeline, both; a separate documentation pipeline; a post-ingestion workflow step | Ingestion pipeline first | Documents flow there, and it is fastest. The assistant's pipeline already had functional tests, and model or prompt changes are checked by the notebook | Assistant changes are not gated; a bad document can block code (ticket in backlog) |
| Review on failure | Manual on-call review, full continuous delivery with no manual step | Gate blocks automatically; on-call reads the CSV and fixes or overrides | The design docs proposed manual review; the stated long-term goal is full continuous delivery | Removing the override is what is left |
| Results store | S3 CSV, DynamoDB, CloudWatch metrics | S3 CSV | Easy for humans | No trend, no alarm |
| Golden set | Expert answers for all domains, launch-domain sample | Launch-domain sample, 15 queries | Practical, low cost | Missed the tagged-documents bug |
| Shared library | Build a shared evaluation library first, ship a Lambda others can call | Lambda | Deadline | Refactor later |
| Judge client | Share the assistant's client, separate client | Separate | Longer timeout must not affect users | More code |
| Judge temperature | Set to 0, leave the default | Default (not set) | Only the output token limit was set | Adds noise to every score |
| Embedding model for the judge | Titan V2 (the knowledge base's model), another model | Titan V2 | Same embedding space as retrieval | None recorded |
| RAGAS version | 0.2.13, newer | 0.2.13 pinned | The libraries are pinned so the container builds repeatably | Upgrades are manual |
| Judge output cap | 10,000, 12,000 tokens | 12,000 | The Nova write-up recommended a higher token limit; 10,000 was the first value | Longer runs, higher cost |
| Chunks retrieved and used | 10 retrieved, 4 used | 10 retrieved, 4 used | 4 is production's setting; 10 gives the reranker candidates. | Fewer chunks than a judge might like |
| Mandatory gate with override | Hard block, soft alert | Hard block with two-person override | Stops bad changes; emergencies possible | If red for months, override becomes normal |

Reasons for the gate's design in short: it runs before production so nothing in production needs it, it uses per-query rules so one bad answer cannot hide, and it uses a fallback so short ground truths do not cause false failures.

## 19. Known limits and future work

1. No parity test between the evaluation prompt and retrieval and production.
2. Judge temperature is not set (wanted: 0).
3. No metrics, alarms or named owner for the gate.
4. The test runs on Lambda compute (900 s) and times out; move to Fargate or make it asynchronous.
5. Pipeline step retries stack on top of the test retry.
6. The fixed S3 key can race; add a run id.
7. IAM wildcards (Bedrock, metrics, Lambda invoke).
8. No gate in the assistant's own pipeline, so model and prompt changes go to production unchecked. For example the move to Sonnet 4.6 went through that pipeline.
9. The golden set covers one domain, and there is no review rule for ground-truth edits.
10. The judge's prompt receives other teams' text with no injection control.
11. The relevancy fallback lets wrong but on-topic answers pass; wanted: an average floor plus a per-query floor.
12. The judge is the same family as the generator; wanted: another family or two judges.
13. No labeled set to measure judge agreement with humans.
14. Failed positions on a retry are relative to the retried subset; untested.
15. Multi-turn: use the RAGAS multi-turn metrics once available; tools: check that the assistant called the right tool with the right inputs.
16. Federated knowledge-base check (section 9.10) and coverage of registry content are not built.
17. The judge cost uses the public list price for Opus 4.6; the real Bedrock invoice was not read.
18. A quota-based replacement for the stale pacing comment.

## 20. Timeline

| Date | Milestone |
|---|---|
| 2024 | RAGAS proof of concept with a Claude 3 Sonnet judge |
| Jul 2025 | Evaluation strategy document: RAGAS, launch-domain sample |
| 27 Aug 2025 | Notebook uses Nova Micro as judge |
| 10 Sep 2025 | Meeting chooses the integration test plus Lambda approach |
| 11 Sep 2025 | Baseline results on 15 queries |
| 26 Sep 2025 | Design decision: two container Lambdas |
| 29 Sep to 1 Oct 2025 | Data-generation Lambda and its infrastructure |
| 30 Sep 2025 | Assistant launches (notebook results used) |
| 3 to 7 Oct 2025 | Scoring Lambda, infrastructure, Nova judge, rule 0.8 and 0.8 |
| 13 Oct 2025 | ARM64 fix |
| 15 Oct 2025 | Judge to Claude 3.7 Sonnet, separate judge client; six golden-set rows edited |
| 22 Oct 2025 | Selective query evaluation and failed-position reporting |
| 23 Oct 2025 | Pipeline step added |
| 27 Oct 2025 | First gate run |
| 28 Oct 2025 | Retry test |
| 30 Oct 2025 | Production prompt gets its first placeholder (drift begins) |
| Oct 2025, undated | Nova Micro 10-run stability test; first service-document sync test (likely Oct 2025) |
| 9 Dec 2025 | Start of 52-day streak; 10 Dec workers 32 to 4 |
| 30 Jan 2026 | Threshold 0.75; streak ends |
| 13 Feb 2026 | Judge to Sonnet 4.5 |
| 23 Feb 2026 | Record-keeping ground truth fixed |
| 25 Feb to 27 Mar 2026 | 30-day streak |
| 9 to 19 Mar 2026 | First reranking code written (9 Mar) and merged (19 Mar), off by default |
| 15 Apr 2026 | Reranker behind a feature flag |
| 12 May 2026 | Date added to the prompt |
| 24 Jun 2026 | Start of the 100-day streak |
| 30 Sep to 1 Oct 2026 | Parity fix and Python 3.12 build fix |
| 2 Oct 2026 | Gate passes again |
| 3 to 19 Oct 2026 | Gate passed 3 of 54 runs |
| 5 to 7 Oct 2026 | Assistant moves to Sonnet 4.6; five golden-set rows aligned with the launch guide (5 Oct) |
| 14 to 16 Oct 2026 | Opus 4.6 judge in Beta, 20 of 20 runs failed |
| 19 to 21 Oct 2026 | Empty-tags ingestion fix written and merged |
| 20 to 23 Oct 2026 | Opus 4.6 judge and ground-truth fixes shipped (20 to 21 Oct); 14 passes |
| 22 Oct 2026 | Reranker flag removed |
| 26 to 29 Oct 2026 | Red again |

## 21. Lessons learned

1. The evaluation harness is production code. It drifted from production, and it worked until new knowledge bases added noise. A test that checks the evaluation uses production's prompt and retrieval would have caught it.
2. A gate needs its own health checks: an alarm after a few red days and a named owner. A gate red for 100 days with no page teaches people to work around it.
3. Design for judge noise. All 15 queries must pass, so a little noise on each adds up. Set judge temperature to 0, write fuller ground truths, and use a rule that fits the noise.
4. Measure a judge's stability before shipping it (about 10 runs).
5. Lowering a threshold is a quick fix; fuller ground truths are the better one.
6. The number of bad releases the gate stopped is not known and cannot be shown from the logs.
7. Keep the heavy scoring code apart from the code that serves users.
8. Ground-truth changes need a linked source and an independent reviewer.
9. A required step that can be overridden is only mandatory if overrides stay rare.
10. Judge cost should be estimated before shipping.
11. Recoveries must be attributed carefully: when ground truths, thresholds, the judge and the generator all change in the same window, a single cause cannot be claimed.

What would be done differently: a parity test, judge temperature 0, an average floor plus a per-query floor, metrics and alarms, the test on Fargate, the gate in the assistant's pipeline too, questions from more domains, and reviews of ground-truth changes.

## 22. Where sources give different figures

| Topic | Figure used in this file | Other figure |
|---|---|---|
| Payment-preference query after the parity fix | Relevancy 0.00 to 0.82 and correctness 0.20 to 0.71, from one notebook run (section 9.7) | None. They are two metrics of the same run |
| First recommended threshold | Baseline report: correctness 0.8, relevancy 0.8 | The later findings write-up recommended 0.75 and 0.7. The code lowered only correctness to 0.75 |
| Pipeline step timeout and retries | 30 minutes and 3 retries, seen in the generated workflow step | The pipeline helper passes neither value; they come from the defaults of the approval-step construct |
| Judge change on 13 February 2026 | Claude Sonnet 4.5 (the merged code) | The change description says "Sonnet 4" |
| Date the gate went live | First test run 27 October 2025 | The pipeline step merged on 23 October 2025 |
| Reason the reranker flag was removed | Flag cleanup after the treatment arm ran at 100% for a month | An assumption, not confirmed, that the reranker had become the default |
| Judge calls per run | About 112 per full run (about 7.5 per row), from the logs | 110 to 140 in other notes; up to 13 per row (about 195 per run) derived from the RAGAS defaults (section 9.3) |
| Full run time | Median 8 minutes, 90th percentile 12.5 minutes | "7 to 10 minutes" and "10 to 12 minutes" in other notes |
| Date of the first reranking code | Merged 19 March 2026 | Authored 9 March 2026 (the commit date). Both dates describe one change |
| Bedrock RAG evaluation status at the decision | Public announcements: generally available since 20 March 2025 | Design notes: in preview |
| Run-time statements | Median 8 minutes (section 12) | Section 9.3 says 7 to 8 minutes, section 10 says 10 to 12 minutes for some runs (Sonnet 4.5 median about 10 minutes) |
| Streak counts 112 and 117 | 117 test runs in the streak; 112 full 15-row evaluations logged by the scoring Lambda | 66 + 47 = 113 test runs that produced scores or timed out, within one of 112 (section 9.7) |
| Noise on the run average | About 0.018 to 0.026, divided from the two measured per-query spreads (0.07 and 0.0995) by the square root of 15; smallest detectable drop about 0.05 | Another estimate gives about 0.03 and about 0.06 (it used a larger per-query spread) |
| Date of the tag-related ingestion bug | 19 to 21 October 2026, from the change description | Early 2026 in an earlier account. No source gives an earlier event |
| Rate-limit pacing | Cut workers from 32 to 4 fixed the errors | Code comment says pacing keeps traffic under 5 requests per minute |
| Nova 10-run test date | Oct 2025, undated | Some notes place it near 15 October |
| Retried-run position meaning | Positions are relative to the retried subset (read from code, untested) | |
