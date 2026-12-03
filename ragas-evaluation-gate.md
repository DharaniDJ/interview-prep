# Interview Prep: Parker RAGAS Evaluation Gate (final)

Resume bullet under review:

> Built RAGAS evaluation pipeline with Amazon Nova as critic model, enforcing answer correctness ≥ 0.75 across 30+ queries as a mandatory quality gate before every production release.

Speaker: Dharani Chinta (nvchinta), SDE, Digital Central team (ClientX, Digital Acceleration org).

Items marked **[CONFIRM]** need your answer before the interview. They are listed together in section 8.

---

## 0. Read this first: the bullet vs the evidence

| Part of the bullet | What the evidence says | Status |
|---|---|---|
| "Built RAGAS evaluation pipeline" | You built the automated pipeline: the Evaluation Data Lambda (CR-224720447), the RAGAS Evaluation Lambda package and infra (CR-226178119), the Hydra test package with retry (CR-230983954) and the pipeline step (CR-229963391). About 20 of your CRs touch this path. Nitish Sekar built the earlier RAGAS notebook, wrote the evaluation strategy, and wrote the first threshold recommendation (0.8). | TRUE |
| "Amazon Nova as critic model" | You used `us.amazon.nova-micro-v1:0` as the judge in the notebook (Aug 27 2025, CR-217790660) and in the first Lambda (Oct 7 2025, CR-226178119). You replaced it with Claude 3.7 Sonnet on Oct 15–21 2025 "to stabilize" scores (CR-228235015). The gate's first Hydra run was Oct 27 2025, so the gate most likely never ran with Nova. Later judges: Claude Sonnet 4.5 (you, Feb 2026) and Claude Opus 4.6 (Sindhu, Oct 2026). | PARTLY TRUE (first judge only) |
| "answer correctness ≥ 0.75" | True in code today, but a query also passes if answer relevancy ≥ 0.8. Your first version used 0.8 for both. Aaron Lin lowered correctness to 0.75 on Jan 30 2026 (CR-250842632), and you approved. In Oct 2026, 38% of rows passed only through the relevancy rule. | TRUE, with a fallback you must mention |
| "across 30+ queries" | 15 golden queries in every version of `datasets/evaluation_dataset.csv`. All 515 full runs in the logs since Nov 2025 used 15 rows. You confirmed the number should come from the code. | WRONG: use 15 |
| "mandatory quality gate before every production release" | It is a required Hydra step in the Beta stage of the `DigitalCentralDataIngestionJavaLambda` pipeline. That pipeline deploys the service docs package and the ingestion code. The Parker service pipeline (`DigitalCentralGenAIAssistant`) has no RAGAS step. The step can be skipped with a two-person (2PR) override. | PARTLY TRUE |

**Suggested accurate bullets (pick one):**

1. *Built Parker's RAGAS release gate on AWS Lambda and Hydra: an LLM judge (first Amazon Nova Micro, then Claude) scores 15 golden queries on 5 metrics, and blocks prod promotion of the knowledge-base pipeline unless every query passes answer correctness ≥ 0.75 (with a relevancy fallback).*
2. *Automated RAGAS evaluation for an Amazon Bedrock RAG chatbot as a required pre-prod approval step; about 500 full evaluations in a year; found and fixed a missing reranker and prompt drift in the eval path, which ended a 100-day red streak after federated knowledge bases were added.*

---

## 1. The 60-second version (about 150 words)

"Parker is our AI assistant on Digital Central. It is a RAG chatbot on Amazon Bedrock. Many teams write docs into its knowledge base, so one bad doc could make its answers worse. Quality checks were a notebook that someone ran by hand.

I turned that into an automatic gate. One Lambda asks Parker 15 golden questions, using the same code as prod. Another Lambda scores the answers with RAGAS, with an LLM as the judge. It runs as a Hydra test in our knowledge-base pipeline. Every query needs answer correctness 0.75, or high relevancy as a backup. If any query fails, the change can't go to prod.

I started with Amazon Nova Micro as the judge. Its scores were not stable, so I moved to Claude. The hardest part came later. The gate stayed red for 100 days. While fixing it, I found that our eval path no longer matched prod. New knowledge bases had added noise, and only prod had a reranker to filter it."

---

## 2. Main STAR speech (about 700 words, about 5 minutes)

### Situation (about 40 seconds)

"I work on Digital Central. It is a self-service portal that helps Amazon's digital businesses launch new products. My team owns Parker, an AI assistant in the portal.

Parker is a RAG chatbot on Amazon Bedrock. It searches a knowledge base, and Claude writes the answer. Many teams write docs into one shared package. Our ingestion pipeline loads those docs into the knowledge base. So one team's doc could change Parker's answers.

My teammate Nitish had built a RAGAS notebook to measure quality. But someone had to run it by hand. Nothing stopped a bad change from reaching prod."

### Task (about 30 seconds)

"My task was to turn that notebook into an automatic gate in the pipeline. It had to run with no human and block prod when quality dropped. It also had to score the real Parker answer, with prod's prompt and retrieval.

I owned the design, the code, the infra and the pipeline step. The goal was Parker's launch on September 30, 2025. I missed it by about four weeks. For launch we used the notebook results."

### Action (about 1 minute 40 seconds)

"I did three main things.

**First, the design.** A zip Lambda was too big. RAGAS needed about 345 MB, and the limit is 250. So I used container-image Lambdas, and I split the work into two. One Lambda lives in the Parker package. It answers the 15 golden questions with Parker's own code. The other Lambda runs RAGAS and returns pass or fail. This keeps the heavy RAGAS code away from the Lambda that serves users.

**Second, the judge and the rule.** RAGAS uses an LLM as a judge. I started with Amazon Nova Micro, because it is cheap and fast. Then I ran the same questions 10 times and wrote up the results. Two questions failed almost every time. But Parker's answers barely changed. So the judge was adding noise. I moved the judge to Claude 3.7 Sonnet. On my first run after that, 14 of 15 questions scored 0.79 or higher.

For the pass rule, I coded Nitish's recommendation. Each query must pass on its own. We gate on answer correctness. It is the one metric that checks the answer against a human-written answer. Our ground truths are short. So if correctness is low, a high relevancy score can still pass the query.

**Third, the pipeline step.** I wrote a Java test for Hydra, Amazon's pipeline test runner. I added it to the Beta stage of the ingestion pipeline, so prod waits for it. Judges are not fully stable, so the test re-runs the failed queries once."

### Result (about 1 minute)

"The gate went live at the end of October 2025. It has run about 500 full evaluations, for one to two dollars of judge cost each.

But I want to be honest about the hard part. Only about 40% of gate attempts passed. From late June to October 1, 2026, it did not pass once.

While it was red, we shipped with two-person overrides. I found two questions failing in almost every run. Then I looked at what had changed. In June, many new knowledge bases joined through our federated self-service portal. More docs meant more noise in what we retrieved. Prod used a reranker to filter that noise. The eval path did not. So the eval pulled the wrong chunks, and those two questions failed.

I also found that the eval never filled in the prompt's knowledge-base placeholder. And two ground truths were out of date. I fixed all three: the reranker, the prompt and the ground truths, plus a Docker build issue. The gate passed again on October 2."

### Lessons learned (about 40 seconds)

1. "**The eval harness is production code.** Ours drifted from prod, and it worked until new knowledge bases added noise. Then the missing reranker broke it. I would add a test that checks the eval uses prod's prompt and retrieval."
2. "**A gate needs its own health checks.** Ours was red for 100 days, and nobody was paged. I would alarm after a few red days and name an owner."
3. "**Design for judge noise.** All 15 queries must pass, so a little noise on each one adds up. I would set the judge temperature to 0 and write fuller ground truths."

---

## 3. Deep-dive notes (use these when they ask for more)

### 3.1 The two Lambdas

- **EvaluationDataLambdaFunction**: package DigitalCentralGenAIAssistant (`evaluation_handler`). Python 3.12, ARM64, 1 GB, 15 min. Reads `datasets/evaluation_dataset.csv` (15 rows). For each query: Bedrock KB retrieve (10 chunks, keep 4), prod prompt, Bedrock guardrail, ConverseStream with the Parker model (now Claude Sonnet 4.6). Writes `evaluation_data.csv` to `parker-evaluation-data-<acct>-<region>`. Average run 44–56 s.
- **EvaluationLambdaFunction**: package DigitalCentralGenAIEvaluationLambda. Docker image on the public Lambda Python 3.12 base, ARM64, 2 GB, 15 min, ragas 0.2.13 with langchain-aws ChatBedrock. Reads and deletes the data CSV, runs 5 metrics in batches of 3 with 4 workers, saves `evaluations/eval_metrics_<ts>.csv` to `parker-evaluation-results-<acct>-<region>` (versioned, 30-day expiry), applies the pass rule, returns `statusCode`, `evaluation_successful`, `failed_indexes`.
- Both are deployed only in Beta (`if (!pipelineStage.isProd)`), account 148761638044, us-west-2.

### 3.2 The judge timeline

| Date | Judge | Who | Why |
|---|---|---|---|
| 2024 POC | Claude 3 Sonnet | Nitish | notebook POC |
| Aug 27 2025 | Amazon Nova Micro | you (CR-217790660, notebook) | cheap, fast |
| Oct 7 2025 | Amazon Nova Micro, 10K max tokens | you (CR-226178119, Lambda) | first Lambda |
| Oct 15–21 2025 | Claude 3.7 Sonnet, 12K tokens | you (CR-228235015) | "stabilize" scores |
| Feb 13 2026 | Claude Sonnet 4.5 | you (CR-253674620; the CR text says "Sonnet 4", the code is 4.5) | upgrade |
| Mid-Oct 2026 (first used in Beta Oct 14; CR shipped Oct 20–21) | Claude Opus 4.6 | Sindhu (CR-314912629), you approved | Parker moved to Sonnet 4.6; avoid a Sonnet judge on Sonnet answers; Sonnet 4.5 near deprecation |

Note: Opus and Sonnet are both Claude. Opus is a bigger tier, not a different family. Nova was the only judge from a different family.

### 3.3 The pass rule, in code

```python
def validate_evaluation_metrics(df, min_correctness_score=0.75, min_relevancy_score=0.8):
    for idx, row in df.iterrows():
        if row["answer_correctness"] >= min_correctness_score: continue   # primary
        if row["answer_relevancy"] >= min_relevancy_score: continue       # fallback
        failed_indexes.append(str(idx))
```
All queries must pass. Faithfulness, context precision and context recall are saved but do not gate.

### 3.4 The retry logic, in code

```java
EvaluationResult result = invokeEvaluationLambda(payload);   // payload {} = all 15
if (result.isEvaluationSuccessful()) return;
if (failedCount > 6) Assertions.fail("Too many failures ... retry not attempted");
payload.put("query_indexes", result.getFailedIndexes());
Assertions.assertTrue(invokeEvaluationLambda(payload).isEvaluationSuccessful(), ...);
```
On top of this, the pipeline step itself has 3 retries. So one gate attempt can be up to 4 Hydra runs.

### 3.5 The 100-day red streak, step by step

- Last pass before it: 2026-06-23. Next pass: 2026-10-02.
- 117 Hydra runs in the streak: 66 failed on scores, 4 failed to read the data file, 47 timed out. About 30 pipeline attempts, all blocked.
- Two queries failed every time: Q9 (Mexico seller of record) failed 112 of 112 runs, and Q7 (payment preference name) 110 of 112. In June before the streak, Q9 failed 0 of 38 and Q7 1 of 38.
- What I found: the eval path built the prompt differently from prod. Both use the same prompt constant. On Oct 30 2025 the prod prompt got its first placeholder, `{kb_context}` (CR-231404216), and prod started filling it with `.format()`. The eval path kept adding the context at the end and sent `{kb_context}` as literal text. Three more placeholders came in Apr–May 2026. A May 2026 change filled only `{current_date}` in the eval. The eval also did not send the reranker setting that prod got in Mar–Apr 2026 (CR-261179085, CR-267617455).
- The fix (CR-309363745, Sep 30 2026): build the prompt the same way as prod, use the reranker setting, and update the Q7 and Q9 ground truths. Plus CR-309431578, a Python 3.12 Docker build fix that the Parker pipeline needed before the fix could deploy.
- Effect: Q7 correctness 0.20 → 0.71 (it passes through the relevancy fallback, 0.82). Q9 0.26 → 1.00 (mostly because its ground truth was rewritten to match the answer Parker is meant to give).
- What started it (your account, backed by AWS data): in late June 2026, more teams' knowledge bases joined through the Federated KB self-service portal. Beta Titan embedding calls jumped from about 12K in May to about 80K in June (0.7M → 14.2M input tokens), which fits a large ingestion. More docs meant noisier retrieval. Prod had the reranker since Mar–Apr 2026 to filter that noise. The eval path did not, so Q7 and Q9 pulled the wrong chunks and failed every run.
- Why the older gaps did not break it sooner: the `{kb_context}` gap was there from Oct 30 2025, and the reranker gap from spring 2026. The gate still passed 52 times between November and June. The gaps only hurt once the knowledge base got noisy.
- During the streak: prod deploys went out with 2PR overrides.
- Caveat: the link between the federated KBs and the streak is your knowledge. AWS shows the embedding spike, not which docs caused which failure.

### 3.6 After the fix

- Oct 5 2026: Parker moved to Claude Sonnet 4.6 (Sindhu, CR-310646237), through the Parker pipeline, which has no RAGAS step.
- Oct 3–19: the ingestion gate passed only 3 of 54 runs. The model change, the older Sonnet 4.5 judge and stale ground truths were all in this window.
- Oct 14–16 2026: the Opus 4.6 judge was already in use in Beta, but 20 of 20 runs still failed.
- Oct 20–21 2026: CR-314912629 shipped the Opus judge with ground-truth fixes. 14 passes from Oct 20 to 23. So the passes followed the ground-truth fixes, not the judge change alone.
- Oct 26 and 28–29: red again. The gate is still flaky.

### 3.7 Other red streaks

- Dec 9 2025 – Jan 30 2026 (52 days): Q1 (product types) failed in 52 of 56 full runs, and Q9 (Mexico seller of record) in 38. It ended the day the threshold went from 0.8 to 0.75.
- Feb 25 – Mar 27 2026 (30 days).

---

## 4. Question bank with spoken answers

### A. RAGAS and LLM-as-judge basics

**A1. What is RAGAS?**
"It is an open-source Python library for testing RAG apps. You give it the question, the answer, the retrieved chunks and a ground truth. It uses an LLM as a judge, plus embeddings, to score the answer. We pinned version 0.2.13."

**A2. Explain the five metrics.**
- "Faithfulness: the judge splits the answer into claims and checks how many are backed by the retrieved chunks. Low means the model made things up."
- "Answer relevancy: the judge writes a few questions that the answer would answer. We compare them to the real question with embeddings. Low means the answer went off topic."
- "Context precision: are the useful chunks near the top?"
- "Context recall: how much of the ground truth is covered by the chunks? Low means retrieval missed something."
- "Answer correctness: compares the answer to the ground truth. It has two parts. Most of it is a fact check by the judge. The rest is how similar the two answers are, using embeddings."

**A3. How is answer correctness computed?**
"The judge breaks the answer and the ground truth into claims. It sorts them into correct, extra and missing claims. From that it makes an F1 score. Then it mixes that with embedding similarity. By default the fact part is 75% and the similarity part is 25%. We kept the defaults. We never changed the weights or the judge temperature. When scores were too strict, we lowered the threshold instead."

**A4. Why gate on correctness and not faithfulness?**
"Faithfulness only says the answer matches the chunks. If retrieval pulls the wrong chunk, the answer can be faithful and still wrong. Correctness compares to a human answer, so it catches bad retrieval and bad generation."

**A5. Why the relevancy fallback?**
"Our ground truths are short. If Parker leaves out a small detail, or says it in a different way, correctness drops even when the answer is fine. Nitish recommended relevancy as a backup check. It is a trade-off: fewer false failures, but relevancy does not check facts."

**A6. So a wrong answer that stays on topic can pass?**
"Yes. That is the weak spot. In one Opus run, a row passed with correctness 0.33 because relevancy was high. In October 2026, 38% of rows passed only through relevancy. A safer rule would keep a correctness floor, like 0.5, even when relevancy is high. The real fix is fuller ground truths."

**A7. Why does relevancy need an embedding model?**
"It compares the judge's questions to the real question by cosine similarity. We use Amazon Titan Text Embeddings V2, the same model as our knowledge base."

**A8. Why RAGAS and not Amazon Bedrock Evaluations?**
"When we chose, Bedrock's RAG evaluation was in preview and had fewer retrieval metrics. Other Amazon teams, like PayStation's Ada, already used RAGAS. It runs on Bedrock models, so the data stays in our account. Bedrock has toxicity checks, but our Bedrock Guardrails cover that."

**A9. What are the known problems with LLM judges?**
"They are not fully stable. They can favor answers from their own model family. They can favor longer answers. And they depend on the ground truth being good. We measured noise with repeat runs, used a bigger judge than the generator, retried failed queries, and reviewed ground truths. We did not measure self-preference directly."

**A10. What temperature does your judge run at?**
"The code sets only max tokens. Temperature is the model's default, which is not zero. That adds noise to every score. Setting it to 0 is the first cheap fix I would make."

**A11. How do you know the judge is right? Did you compare it with humans?**
"Only informally. SMEs like Prashant, Hesham and Muralikrishnan reviewed the ground truths. When correct-looking answers failed, we read them by eye. That is how the bar went from 0.8 to 0.75. We never built a labeled set. My plan: label about 50 answers as right or wrong, then check how often the judge agrees. Until then, I treat the score as a smoke alarm, not a measurement. **[CONFIRM: was this ever measured?]**"

**A12. When you change the judge, scores change. How do you tell judge drift from Parker drift?**
"Hold one side still. Save the answers and score them with both the old and new judge. Then any difference is the judge. In October 2026 the Parker model and the judge changed in the same month, so the two effects are mixed in our data."

**A13. Why did you start with Nova? And why does your resume say Nova?**
"Nova Micro is very cheap and fast, and it does not use our small Claude quota. It was the judge I designed and shipped first. But after we measured it, I replaced it with Claude one to two weeks after the Lambda launch. Today the judge is Claude Opus 4.6. I should say that clearly."

**A14. Why Opus 4.6 now? Isn't Opus the same family as Sonnet?**
"Sindhu made that change, and I reviewed it. Parker now answers with Sonnet 4.6, and a Sonnet judge might score Sonnet answers too kindly. Opus is a bigger model, but you are right, it is still Claude. So it reduces the risk, it does not remove it. A judge from another family, or a panel of two judges, would be better."

**A15. What would have told you earlier that Nova was a bad choice?**
"A 10-run stability test before shipping, not after. Our 2024 POC already used a Claude judge, so I had a baseline and picked the cheaper option without measuring it first."

### B. Design and architecture

**B1. Walk me through the architecture.**
"The pipeline runs a Hydra test in Beta. The test calls my Evaluation Lambda. That Lambda asks the Data Lambda to answer the 15 questions the way Parker does. Then it scores them with RAGAS and saves a CSV to S3. It returns pass or fail, and the test retries the failed ones once."

**B2. Why two Lambdas?**
"Answering needs Parker's code, the knowledge base and the guardrail. Scoring needs RAGAS, pandas and LangChain, which are big. Keeping RAGAS out of the Parker package keeps the user-facing Lambda small. And we can change the scoring without redeploying Parker."

**B3. Why a container image?**
"RAGAS and its libraries were about 345 MB unzipped. The zip limit is 250 MB. Images can be 10 GB."

**B4. Why Lambda and not Fargate?**
"It starts fast, it is simple, and it is cheap. The trade-off is the 15-minute limit. A full run takes about 7 to 10 minutes, so we are already near that limit with 15 queries. Growing the set needs a fan-out."

**B5. Why ARM64?**
"Graviton Lambda costs less and works fine for Python. It was a small change."

**B6. Why only in Beta?**
"The gate runs before prod, so nothing in prod needs it. That also keeps judge cost and extra permissions out of the prod account."

**B7. How do you make the eval match prod?**
"The Data Lambda uses the same model service, prompt and knowledge base as Parker. I added a shared streaming method so both use the same code. But we learned the hard way that 'same code' is not enough. The prompt was built differently, and a retrieval setting was missing. Now I would add a test that compares the eval prompt with the prod prompt."

**B8. Why S3 CSV, not CloudWatch metrics?**
"A CSV is easy to open and share with PMs. The IAM role allows PutMetricData, but the code never sends metrics. That is a gap. I would send the pass result and the mean of each metric after every run, so we can graph and alarm."

**B9. You use a fixed S3 key and delete it after reading. What if two runs overlap?**
"They can step on each other. We saw 4 'Failed to retrieve evaluation file details' errors. We chose a fixed key because it was Beta only and simple. Since the pipeline retries and people also run it by hand, a run ID in the key is the right fix."

**B10. The Bedrock client has no retries. Why?**
"I wanted failures to be clear, and I did not want to skip batches with missing data. But with no retry, one throttle fails the whole run. Then the pipeline re-runs everything. That is the most expensive kind of retry. A small retry for throttling only would be cheaper."

**B11. Is there a parity test between the eval and prod today?**
"Not as an automated test yet. Today the eval uses the same prompt constant and model service as prod. My fix in CR-309363745 made it fill the prompt and send the reranker setting the same way. But nothing fails the build if they drift again. The test I want builds the prompt on both paths for the same input and checks that they match, plus the retrieval settings. **[CONFIRM: Sindhu's CR-315553243 (Oct 21 2026) removed the reranker weblab from the eval path. Know why. Most likely the weblab was removed everywhere when the reranker became the default.]**"

### C. Threshold and gate logic

**C1. Why 0.75?**
"Nitish first set 0.8. Correct answers kept failing when they missed a small detail from the ground truth. In January 2026, Aaron lowered it to 0.75, and I approved. The noise on one query is about 0.1, so a very tight bar just makes the test flaky."

**C2. Is it the average or per query?**
"Per query. An average can hide one very bad answer, and one wrong launch answer is what hurts a user."

**C3. If each query has a 5% chance of a noisy failure, what is the chance a good build passes?**
"All 15 must pass, so the chances multiply. 0.95 to the power of 15 is about 46%. In our real data about 1 in 7 rows (15%) fail the rule in a typical run. So a clean first run is rare: 6% overall, and 19% with the Opus judge. That is why it needs retries, and why I would change the rule."

**C4. What rule would you use instead?**
"Two levels. A floor on average correctness catches a general drop. A hard floor per query, like 0.5, catches one really bad answer. It is less flaky and still catches the dangerous case."

**C5. Can 15 queries detect a small drop?**
"For the average, a drop of about 0.06 is the smallest we can tell apart from noise. For one query, no, because its noise is bigger. So this is a gate for big breaks, not a way to measure small changes."

**C6. Why retry only failed queries?**
"Re-running all 15 costs time and quota. Retrying only the failed ones is cheaper."

**C7. Did the retry hide real problems?**
"The data says no. The in-test retry fully passed only about 1 in 10 times, because failing queries usually fail again. About 4 in 10 passes came only after the pipeline re-ran the whole test."

**C8. Why the limit of 6?**
"I expected 1 or 2 noisy failures. More than 6 would mean a real drop, so the test fails fast. In practice, the first run never had more than 6 failures, so that branch never fired."

**C9. You have a test retry and 3 pipeline retries. Isn't that too many?**
"Yes. One gate attempt can be up to 4 full runs. Most blocked attempts used all 4. That hides noise and costs more. I would set the pipeline retries for this step to 0 or 1 and fix the noise at the source."

**C10. Why no standard deviation check?**
"Nitish recommended standard deviation under 0.1. Checking it needs 5 to 10 runs per query, which multiplies cost and time, and we are already near the time limit. We use it when tuning, not on every run."

**C11. Did you just lower the bar to make it pass?**
"Partly, yes, and I own that. We lowered thresholds instead of changing the scoring. The January change ended a 52-day red streak on the same day. The reason was real: correct answers failed on missing ground-truth details. But the better fix would have been fuller ground truths. Lowering the bar was the quick fix."

### D. Data and golden set

**D1. What is in the golden set?**
"15 question and answer pairs about launching digital subscriptions. They cover launch steps, product types, tax, accounting, payments, Mexico, India and finance onboarding."

**D2. Who wrote the ground truth?**
"The team wrote it from the Digital Subscription Launch Guide, mainly Nitish. Prashant Brahme, our PM, and SMEs like Hesham Darwish and Muralikrishnan reviewed it. I fixed several ground truths later when docs changed."

**D3. Why only 15?**
"Each question costs about 7 or 8 judge calls. Runs already take 7 to 10 minutes. A small but broad set kept cost and time low."

**D4. Why only the Launch Acceleration domain?**
"Getting SME answers for every DA domain was not practical. Launch Acceleration was our main use case, our team knows it, and the service docs use the same templates. So it was a fair sample. The risk is blind spots."

**D5. Did the blind spot ever hurt you?**
"Yes. In early 2026, an ingestion bug skipped docs for apps that had tags. Our gate did not catch it, because the Launch Acceleration docs were not affected. I would add questions from more domains."

**D6. Any PII?**
"No. The data is internal docs: service docs, app registrations and launch guides. It runs in our Beta account with Bedrock models, so data stays in AWS."

**D7. How do you keep ground truth fresh?**
"We update the CSV in a CR when docs change. It was edited about 10 times. I would require a link to the source doc and a reviewer for every change."

**D8. You edited ground truth to make the test pass. Isn't that cheating?**
"It is a fair worry. Some edits were real fixes, like the Mexico answer missing two seller names. But one commit says 'to unblock pipeline,' and that is a warning sign. The fix is a process: every change links the source doc and gets a reviewer who is not trying to ship."

**D9. Faithfulness is 0.94 but correctness is 0.69. What does that tell you?**
"Parker sticks to what it retrieves, and the right chunks are near the top. But context recall is 0.82, so some ground-truth facts are not retrieved. Low correctness with high faithfulness points me at the ground truths and the docs, not the model."

### E. Pipeline and CI/CD

**E1. Where does the gate run?**
"In the Beta approval workflow of the DigitalCentralDataIngestionJavaLambda pipeline, next to an end-to-end ingestion test and a file-upload test. Prod waits for all of them."

**E2. Why the ingestion pipeline and not the Parker pipeline?**
"The first goal was bad docs, and docs go through the ingestion pipeline. Parker's own pipeline already had functional tests. For model or prompt changes, the team runs the notebook by hand and pastes the results into the CR. We planned a gate there too in September 2025, but it is not built yet."

**E3. So what release did your gate actually protect?**
"Every prod deploy of the ingestion pipeline: the service docs and the ingestion code. It did not protect Parker code or model changes. For example, the move to Sonnet 4.6 went to prod through the Parker pipeline."

**E4. Name one bad change your gate stopped.**
"I can't prove one. It blocked many runs, but I can't show any of them was a truly bad doc, not noise or our own bug. The best evidence that the risk is real is the doc-sync test where one answer fell from 0.79 to 0.47. I would rather say that than claim a save I can't prove."

**E5. A Parker change in Beta can block ingestion deploys. Did that happen?**
"Yes. The Data Lambda uses whatever model Parker has in Beta. Around the move to Sonnet 4.6, the ingestion gate was mostly red for about two and a half weeks. The model change, an older judge and stale ground truths were all in that window, so I can't pin it on one. The point is the coupling: a change in one pipeline blocked a different one."

**E6. How is it wired in CDK?**
"In the ingestion pipeline CDK, I create the Hydra test resources. I let the role invoke the Lambda. Then I add a Hydra JUnit step on Java 21, with a 30-minute timeout and 3 retries."

**E7. What happens when it fails?**
"Promotion stops. The on-call opens the results CSV, checks which queries failed, and checks if the change touched docs. Then they fix the doc, the ground truth or the retrieval settings, or use a two-person override in an emergency."

**E8. It was red for 100 days. What happened to prod deploys? How many overrides?**
"We shipped with two-person (2PR) overrides. I don't have the exact count. But that is the lesson: a gate that stays red teaches people to work around it. That is why I want alarms and a clear owner."

**E9. Is it really mandatory if you can skip it?**
"It is a required step, so nothing goes out without a pass or a two-person override. But if it stays red for months, the override becomes normal. Then it is mandatory on paper only."

**E10. Doesn't this let another team's bad doc block your code fix?**
"Yes, that is the main downside. Daniel Saw raised it early. We filed DC-6465 to give the docs package its own pipeline. It is still in the backlog. **[CONFIRM: what you did to push it.]**"

**E11. Why Hydra and not a custom approval Lambda?**
"Hydra is the standard way to run tests as approval steps in Amazon Pipelines. It gives logs, history and retries."

**E12. Why did it take 100 days to fix? Who owned the gate?**
"That is a fair hit, and it is the main thing I learned. The gate had no alarm and no named owner. A red Beta step only shows up when someone opens the pipeline. About 40% of the red runs were timeouts, so it looked like infrastructure noise. We kept shipping with 2PR overrides, which made it easy to wait. When I dug in, I found the two failing questions. I matched the start to the new federated knowledge bases. Then I found the eval had no reranker. Now I would give the gate an owner and an alarm from day one. **[CONFIRM: when you started looking, and whether someone asked you to.]**"

### F. Reliability and scaling

**F1. Why did 1 in 7 gate runs time out?**
"The Hydra test runs on Lambda, so it has a 15-minute limit. A full run often takes 10 to 12 minutes, and the retry takes more, so the test hits 15 minutes. Parker's other Hydra tests run on Fargate with a one-hour limit. I would move this test to Fargate, or start the eval and check S3 for the result later."

**F2. What other reliability problems did you fix?**
"Bedrock 'service unavailable' errors, fixed by cutting workers from 32 to 4. Judge read timeouts, fixed with a separate judge client and a 90-second timeout. I did not change Parker's shared client, because a longer timeout there would hurt users. In December 2025 the Lambda also timed out 27 times while Claude 3.7 was slow."

**F3. Your code says the pacing is for 5 requests per minute, but a run makes about 110 calls in 7 minutes. Explain.**
"Good catch. The 5-per-minute comment came from the notebook days, when our Claude quota in Beta was very small. Each batch still makes about 20 judge calls, so the pacing does not keep us under 5 per minute. What really fixed the errors was cutting workers from 32 to 4. I should either remove the pacing or base it on our real quota."

**F4. What if the golden set grows to 100, or to 30 teams for federated knowledge bases?**
"Lambda's 15 minutes would not fit. I would split the work with a Step Functions Map, a few queries per Lambda, and ask for more judge quota. For federation, the team planned a weekly check. It alerts the team that owns the docs instead of blocking. A failure could just be an old ground truth."

**F5. What if Bedrock is down?**
"The run fails and the gate blocks. That is the safe side. In an emergency, a two-person override."

**F6. You said you'd add alarms. Did you?**
"Not yet. There are still no alarms on the gate in either account. The IAM role already allows PutMetricData. So the first step is to send pass or fail and the mean of each metric after every run. Then alarm after two red days, with the on-call as owner. **[CONFIRM: name the ticket if one exists.]**"

### G. Cost

**G1. How much does it cost?**
"About two dollars of judge tokens per full run with Opus, at the list price, which I still need to confirm. Compute is a few cents. Storage is tiny. Lately that is about $100 to $150 a month. The judge is almost all of the cost."

**G2. What does one gate decision cost?**
"Up to 4 full runs because of pipeline retries, so up to about $8 to $10 on a bad day."

**G3. How did cost shape the design?**
"It made me start with Nova, keep the set small, run only in Beta, and use Lambda. But I did not estimate the judge cost before shipping. I said I would add it after review. I only estimated it later, from Bedrock token metrics. **[CONFIRM: had you measured it before this prep?]**"

**G4. Was moving off Nova worth the cost?**
"Nova would cost about one or two cents per run. Claude costs about one to two dollars. But a false failure costs an engineer's time. So yes, a few dollars a run is small."

### H. Security

**H1. Any security concerns?**
"Data stays in AWS because the judge is a Bedrock model. The results bucket blocks public access, uses SSL only and is encrypted. A scanner flagged `eval()` in the CSV parsing, and I replaced it with `ast.literal_eval`. All config values are required, so a missing one fails at start."

**H2. Name every wildcard in your IAM.**
"Three. Bedrock invoke on all models. CloudWatch PutMetricData on all, which we do not even use. And the Hydra role can invoke any Lambda. A scanner flagged the Bedrock one, and we did not change it. I would scope them to the exact model and function ARNs."

**H3. Could a doc inject instructions into the judge?**
"In theory, yes. Retrieved chunks from other teams go into the judge's prompt for some metrics. Guardrails cover Parker's answer, not the judge. We have no control for that today. I would mark chunks as quoted data in the judge prompt, and alert if scores suddenly jump to perfect."

### I. Requirements and stakeholders

**I1. Who asked for this?**
"It came from our evaluation strategy and my 1-pager. Hesham and Prashant reviewed the ground-truth answers. Leaders like Rainy Jain and Phyllis Jin pushed for full CD with no manual steps."

**I2. Did you have proof quality was dropping?**
"At first, no. I said so in the 1-pager: it was a proactive guardrail. Then I ran a test after a service-doc sync in Beta. One answer fell from 0.79 to 0.47."

**I3. Who decided 0.8, and did product sign off?**
"Nitish recommended it in the results doc, and wanted Hesham aligned. In the QA test plan, the accuracy bar was still an open product question. So it came from engineering, with product review. **[CONFIRM: did Hesham formally sign off?]**"

**I4. What was out of scope?**
"Grading the docs themselves, multi-turn chats and tool calls. QA tests multi-turn by hand, because the multi-turn RAGAS metric was not in our internal library. Tool calls are checked by functional Hydra tests."

**I5. What did the PM ask for that you did not build?**
"Prashant asked about covering Console Registry content too. That content is loaded at runtime, not through this pipeline. It is still open."

### J. Deadlines

**J1. What was the deadline?**
"Parker's launch on September 30, 2025. In the September 10 meeting we picked the Lambda approach because it was fastest to ship."

**J2. Did you hit it?**
"No, I missed it by about four weeks. The Data Lambda was ready on September 29. For launch we used the notebook results from September 11. The RAGAS Lambda shipped October 7, and the gate's first run was October 27. To ship sooner, I cut scope to the ingestion pipeline only. We were seeing frequent failures in the early runs. So I told the stakeholders, asked for better ground truths, and we updated the knowledge-base content. That, plus the judge change, took the extra weeks."

**J3. What did you cut?**
"The standard deviation check, the Parker pipeline gate, CloudWatch metrics and the cost estimate."

### K. Team

**K1. Who did what?**
"Nitish: the RAGAS POC, the strategy, the first thresholds and the results bucket. Me: the spike, both Lambdas, the test package, the pipeline step, the judge changes before Opus, the timeouts and the drift fix. Aaron: lowered the threshold to 0.75. Sindhu: Parker model upgrades and the Opus judge. Vaibhav: reviewed the pipeline step and owns federated knowledge bases."

**K2. Any disagreement?**
"Yes. In my design docs I proposed a manual on-call review when the gate fails. On the approaches doc, Phyllis said full CD is the goal, and Rainy agreed. On the 1-pager, Vaibhav asked why not automate it. They were right for the long term. Today the gate blocks automatically, and the on-call checks the CSV and fixes or overrides. Removing the override is what is left."

**K3. How did you get people to accept a gate that blocks their deploys?**
"I showed the runtime and the Lambda cost. We agreed on a two-person override for emergencies. And I made failures easy to debug with the CSV."

### L. Behavioral (Leadership Principles)

**L1. Dive Deep.**
"The 100-day red streak. I looked at which queries failed and saw the same two in nearly every run. I matched the start of the streak to new federated knowledge bases. More docs meant noisier retrieval. Then I compared the eval path with prod. I found three gaps: a missing reranker, an unfilled prompt placeholder, and two old ground truths. The reranker was the one that mattered once the noise came in. I fixed all three, and the gate went green on October 2."

**L2. Are Right, A Lot / a mistake.**
"Picking Nova Micro without a stability test. I fixed it fast, but a 10-run test first would have saved a cycle."

**L3. Frugality.**
"Lambda over Fargate, a cheap judge first, 15 questions, Beta only, a 30-day expiry on results."

**L4. Insist on the Highest Standards.**
"100% line coverage on the Evaluation Lambda, config that fails fast, and no silent skipping of failed batches."

**L5. Earn Trust.**
"I ran a 10-run test on Nova and wrote up the findings. Then I replaced it in a CR titled 'Stabilize RAGAS evaluation'. In this interview I also tell you the gate's real pass rate."

**L6. Have Backbone.**
"I pushed back on an automated review comment that wanted me to skip failed batches. Skipping hides missing data, and validation would fail anyway. **[CONFIRM: any stronger example, like pushing back on the threshold drop or on 'unblock pipeline' edits.]**"

**L7. Bias for Action.**
"We had a deadline. Instead of building a shared evaluation library first, we shipped a Lambda that others can call. We can refactor later."

**L8. Ownership.**
"A year after I built it, I was still fixing it: timeouts, Python upgrades, ground truths and the drift fix."

**L9. A failure.**
"I did not add alarms. When the gate stayed red for 100 days, nobody was paged. I would add an alarm and an owner from day one."

### M. Hard follow-ups on the bullet

**M1. Your resume says 30+ queries. Your dataset has 15.**
"You are right. It is 15. The code is the source of truth, and it has 15. I am fixing the bullet."

**M2. Your resume says Nova, but your code uses Claude.**
"Nova Micro was the first judge. I replaced it with Claude after measuring it. I should have written 'started with Nova, moved to Claude'."

**M3. Is the gate before every production release?**
"Every prod deploy of the ingestion pipeline. Not the Parker service pipeline."

**M4. Your gate passed only 40% of attempts. How is that a quality gate?**
"That number is why I now see the gate's design as the next problem to solve. Some blocks were real, many were noise, timeouts or our own drift. A gate people trust needs fewer false failures. That means judge temperature 0, fuller ground truths, a rule that fits the noise, and the test on Fargate."

**M5. When did the prompt bug start? Were your early decisions made on a broken path?**
"It started on October 30, 2025. That day the prod prompt got a `{kb_context}` placeholder, and the eval never filled it. The move from Nova to Claude was on October 15, so it was measured on a path that matched prod. But the 0.75 change in January and the Sonnet 4.5 judge in February were made on the drifted path. That is one more reason I want a parity test."

**M6. What would you do differently?**
"A parity test between eval and prod. Judge temperature 0. A rule with an average floor plus a per-query floor. CloudWatch metrics and alarms. The Hydra test on Fargate. The gate in the Parker pipeline too. Questions from more domains. Reviews for ground-truth changes."

### N. Future

**N1. How does this extend to federated knowledge bases?**
"Teams bring their own content. The plan is 10 to 15 ground-truth questions per team and a check after each weekly sync. The team decided it should alert, not roll back, because a failure might be an old ground truth, not a bad doc."

**N2. Multi-turn and tools?**
"Use the RAGAS multi-turn metrics once we have them, and add tool checks: did Parker call the right tool with the right inputs."

---

## 5. Technical notes, decisions and tradeoffs

### Architecture

```
DigitalCentralDataIngestionJavaLambda pipeline (7437491)
  Beta -> approval workflow "Hydra Tests"
    Step "Digital Central Evaluation Test"  (HydraJavaJUnit, java21, Lambda compute 900 s, step 30 min, 3 retries)
      DigitalCentralEvaluationLambdaTests :: EvaluationIntegrationTest.testEvaluationLambdaWithRetry
        -> EvaluationLambdaFunction (Beta 148761638044 us-west-2; Docker, ARM64, 2 GB, 900 s; ragas 0.2.13)
             -> EvaluationDataLambdaFunction (Python 3.12, ARM64, 1 GB, 900 s)
                  15 rows -> KB retrieve (10, keep 4) -> prod prompt -> guardrail -> ConverseStream (Parker model)
                  -> s3://parker-evaluation-data-.../evaluation_data.csv
             -> RAGAS 5 metrics, batches of 3, 4 workers, >= 60 s per batch
                  judge: CRITIC_LLM_MODEL_ID (now us.anthropic.claude-opus-4-6-v1), max tokens 12000
                  embeddings: amazon.titan-embed-text-v2:0
             -> s3://parker-evaluation-results-.../evaluations/eval_metrics_<ts>.csv (30-day expiry)
             -> per query: correctness >= 0.75 OR relevancy >= 0.8
        if fail and <= 6 failed: re-run failed indexes once; must pass
  Beta -> Prod waits for the step (override: 2PR)
```

### Components

| Component | Package | Job |
|---|---|---|
| EvaluationLambdaFunction | DigitalCentralGenAIEvaluationLambda | Runs RAGAS, saves scores, applies the rule |
| EvaluationDataLambdaFunction | DigitalCentralGenAIAssistant (`evaluation_handler`) | Gets Parker answers and chunks for the golden set |
| EvaluationStack, EvaluationDataStack | DigitalCentralGenAIAssistantCDK `lib/evaluation/` | Lambdas, buckets, IAM; Beta only |
| Golden set | DigitalCentralGenAIAssistant `datasets/evaluation_dataset.csv` | 15 query and ground-truth pairs |
| Gate test | DigitalCentralEvaluationLambdaTests | JUnit Hydra test with retry |
| Pipeline step | DigitalCentralDataIngestionJavaLambdaCDK `lib/pipeline/pipelineStages.ts` | Adds the Hydra step to Beta |
| RAGAS notebook | DigitalCentralGenAIAssistant `test/evaluation/ragas.ipynb` | Manual runs for prompt or model changes |

### Decisions and tradeoffs

| Decision | Options | Chosen | Why | Cost of the choice |
|---|---|---|---|---|
| Framework | RAGAS, Bedrock Evaluations | RAGAS | RAG metrics, used by other Amazon teams, Bedrock eval in preview | We own upgrades |
| Where to run | Notebook, prod runtime, pipeline | Pipeline, plus notebook | Automatic block | Adds 7–15 min to Beta |
| Compute | Zip Lambda, Hydra Fargate, container Lambda, ECS | Container Lambda | 345 MB > 250 MB, fast start, reusable | 15-min cap, already close |
| Shape | One Lambda, two | Two | Keep RAGAS out of the user-facing Lambda | Lambda-to-Lambda call, fixed S3 key race |
| Gate metric | All 5, correctness only, correctness + fallback | Correctness + relevancy fallback | Grounded in truth, fewer false fails | 38% of rows pass on relevancy only |
| Aggregation | Average, per query | Per query, all must pass | One bad answer cannot hide | Flaky: 6% clean first runs |
| Threshold | 0.8, 0.75 | 0.75 (from 0.8) | Correct answers failed on missing GT detail | Lower bar; ended a 52-day red streak |
| Judge | Nova Micro, Claude Sonnet, Claude Opus | Nova → Claude 3.7 → Sonnet 4.5 → Opus 4.6 | Stability, token limit, avoid Sonnet judging Sonnet | ~100x Nova's cost; still Claude |
| Flakiness | Std-dev gate, more runs, retry | One retry of failed queries, cap 6, plus 3 step retries | Cheap | Up to 4 runs per attempt; retry rescues ~10% |
| Rate limits | More quota, pacing, fewer workers | Batches, pacing, 4 workers | 'Service unavailable' at 32 workers | Slower runs |
| Gate location | Ingestion, Parker, both | Ingestion first | Docs flow there; deadline | Parker changes not gated |
| Docs coupling | Separate docs pipeline, keep | Keep for now | Fast | Bad doc can block code (DC-6465) |
| Results | S3 CSV, DynamoDB, CloudWatch | S3 CSV | Easy for humans | No trend, no alarm |
| Golden set | SME for all domains, LA sample | LA sample, 15 | Practical | Missed the tagged-doc bug |

### Known gaps (good "what would you improve" material)

1. No parity test between the eval prompt/retrieval and prod.
2. Judge temperature not set.
3. No CloudWatch metrics or alarms for the gate.
4. Hydra test on Lambda (900 s) times out; move to Fargate or async.
5. Pipeline step retries stack on the test retry.
6. Fixed S3 key can race.
7. IAM wildcards (Bedrock, PutMetricData, Lambda invoke).
8. No gate in the Parker pipeline.
9. Golden set covers one domain; no review rule for ground-truth edits.
10. Judge prompt receives other teams' text with no injection control.

---

## 6. Metrics with justification

All AWS numbers were read on 2026-11-02 with role `IibsAdminAccess-DO-NOT-DELETE` (ReadOnly persona). Nothing was changed. Beta = 148761638044 us-west-2. Prod = 329599655856 us-east-1. "Run" means one call of the Evaluation Lambda. "Hydra run" means one test run. "Attempt" means one pipeline try, which can be up to 4 Hydra runs.

### Metrics to use in the interview

| # | Metric | Value | Window | Source / method | Confidence | How to say it |
|---|---|---|---|---|---|---|
| 1 | Golden queries | 15 | all dataset versions; 515/515 full runs | `evaluation_dataset.csv`; eval logs "Starting evaluation on 15 rows" | High | "15 golden queries" |
| 2 | Metrics per query | 5 (75 scores per run) | all | `evaluation_utils.py`; result CSV columns | High | "5 RAGAS metrics" |
| 3 | Pass rule | correctness ≥ 0.75 or relevancy ≥ 0.8, every query | since 2026-01-30 (0.8/0.8 before) | code; CR-250842632 | High | "0.75 per query, relevancy fallback" |
| 4 | Full evaluations | ~515 full 15-query runs (plus ~454 retry runs); ~1,141 Lambda calls in total | Nov 2025 – Oct 2026 (calls: Oct 2025 – Oct 2026) | eval logs; CloudWatch Invocations | High | "about 500 full evaluations in a year" |
| 5 | Gate attempts and pass rate | ~207 attempts, ~82 passed (~40%); 575 Hydra runs: 82 passed, 412 failed, 81 timed out | 2025-10-27 – 2026-10-29 | Hydra test logs (never-expire retention); attempts grouped by time (inferred grouping) | High (runs); Medium (attempt grouping) | "about 40% of attempts passed" |
| 6 | Early health | first week: 12 of 14 attempts passed; Nov 2025: 11 of 21 | Oct 27–31 2025; Nov 2025 | same | Medium | "it started healthy" |
| 7 | Red streaks | 100 days (2026-06-24 – 10-01), 52 days (2025-12-09 – 2026-01-30), 30 days (2026-02-25 – 03-27) | 2025–2026 | Hydra logs | High | "it once stayed red for 100 days" |
| 8 | Streak detail | 117 Hydra runs: 66 score failures, 4 data-file failures, 47 timeouts; Q9 failed 112/112, Q7 110/112 | 100-day streak | Hydra + eval logs | High | "two questions failed every run" |
| 9 | Fix | first pass 2026-10-02 after CR-309363745 + CR-309431578; Q7 0.20 → 0.71, Q9 0.26 → 1.00 | Sep–Oct 2026 | logs; CR | High (timing); Medium (cause) | "after my fix it went green" |
| 10 | Full run time | p50 ~8 min, p90 ~12.5 min; Opus p50 ~7 min; Sonnet 4.5 p50 ~10 min; retry run p50 ~1.3 min | Nov 2025 – Oct 2026 | Lambda REPORT duration per run | High | "7 to 10 minutes" |
| 11 | Timeouts | 81 of 575 Hydra runs (14%) hit the 900 s Hydra limit | full history | Hydra logs (`TimeoutException` at ~897 s) | High | "about 1 in 7 runs timed out" |
| 12 | Lambda errors | 35 (27 were 900 s timeouts in Dec 2025) | Oct 2025 – Oct 2026 | CloudWatch Errors | High | only if asked |
| 13 | Judge calls per full run | ~112 calls (~7.5 per query), ~182K input / ~42K output tokens (Opus) | Oct 15–29 2026 | AWS/Bedrock by ModelId ÷ rows evaluated by the Lambda | Medium (derived) | "about 110 judge calls" |
| 14 | Judge cost per full run | ~$2 Opus (assumed $5/$25 per 1M); ~$1.1 Sonnet 4.5 (assumed $3/$15, low confidence); Nova Micro would be ~$0.015 | derived | tokens × assumed list price | Medium (verify Opus price) | "about two dollars a run" |
| 15 | Compute cost per run | ~$0.04 (eval Lambda + Hydra Lambda + data Lambda) | derived | GB-seconds × assumed Lambda price | Medium | "a few cents" |
| 16 | Monthly judge spend | ~$100–150 | Oct 2026 | Bedrock tokens × assumed price | Medium | "about $100 to $150 a month" |
| 17 | Rows failing the full rule | ~15% of rows (17% Sonnet 4.5 judge, 13% Opus) | Oct 2026, 81 runs | result CSVs | High | "about 1 in 7 rows fail" |
| 18 | Fallback rescue | 38% of rows pass only through relevancy ≥ 0.8; 53% of rows have correctness < 0.75 | Oct 2026 | result CSVs | High | "the fallback carries 4 in 10 rows" |
| 19 | First-try clean runs | 6% overall (31 of 515); 19% with Opus (9 of 48) | full history / Oct 2026 | eval logs | High | "a clean first run is rare" |
| 20 | Retry rescue | in-test retry fully passed ~10% (44 of 454); 0 of 112 in the streak | full history | eval logs | High | "the retry rarely saves a run" |
| 21 | First-run failing rows | mean 1.0 (Nov 2025) to 3.3 (streak); never more than 6 | full history | eval logs | High | ">6 cutoff never fired" |
| 22 | Judge noise per query | correctness std dev median ~0.07, max ~0.20 (live); 0.0995 for one query over 10 runs (Nitish's doc) | Oct 2026; Sep 2025 | CSVs; VYrkAOBc8Lg3 | High | "about 0.1" |
| 23 | Nova Micro 10-run test | India query failed 10/10, Mexico 9/10; others 0.05–0.10 under 0.8 | ~Oct 2025 (undated) | QqaaAJ0b8DTl (your doc) | High (your doc; undated) | "two queries failed almost every run" |
| 24 | After switching to Claude 3.7 | 14 of 15 queries ≥ 0.79 correctness, one at 0.561 (single run) | Oct 2025 | CR-228235015 | High (one run) | |
| 25 | Doc-sync impact | mean correctness 0.884 → 0.833; one query 0.791 → 0.473 | undated (likely Oct 2025) | sdtmAtBQXCZx (your doc) | Medium (undated) | "one answer fell from 0.79 to 0.47" |
| 26 | Baseline (Sept 11 2025) | faithfulness 0.957, context precision 0.963, context recall 1.0, relevancy 0.725, correctness 0.852 | Sep 2025 | VYrkAOBc8Lg3 | High | |
| 27 | Latest score levels | correctness mean 0.69 (Sonnet 4.5 judge 0.667; Opus 0.703); faithfulness 0.94; context precision 0.91; context recall 0.82; relevancy 0.79 | Oct 2026 | result CSVs | High | |
| 28 | Weakest queries | DA onboarding dependencies 0.37; product types 0.47; accounting artifacts 0.52 | Oct 2026 | result CSVs | High | |
| 29 | Prod volume | ~17–30K model responses a month (Oct 20.7K), mostly the LA summary card; ~25 organic monthly users | May–Oct 2026 | custom metric `generate_response` SampleCount; usage doc Ae6fA4Qrb2v8 | Medium | "about 20K responses a month, mostly an embedded summary card" |
| 30 | Unit test coverage | 100% lines (185/185) | Oct 2025 | CR Coverlay | High | |
| 31 | Gate alarms | none in either account | now | `describe-alarms` | High | gap |
| 32 | Beta ingestion spike before the streak | Titan embedding calls ~12.2K (May) → ~79.7K (Jun 2026); input tokens 0.7M → 14.2M | May–Jun 2026 | AWS/Bedrock by ModelId, Beta | High (spike); Medium (link to federated KBs, from you) | "ingestion grew about 20x in June" |

### What a 15-query set can and cannot show

- It can catch a big break on a specific question.
- On the run average, the noise is about 0.03, so a drop smaller than about 0.06 looks like noise.
- One query's noise is about 0.07 to 0.2, so a per-query drop of 0.05 is invisible.
- If about 1 in 7 rows (14–15%) fail by chance, all 15 passing happens only about 10% of the time. So a red gate is a noisy signal.
- Ground-truth edits and threshold changes happened in the same windows as recoveries, so "fix → recovery" claims must name every change.

### Do not claim

- "30+ queries".
- "Improved Parker accuracy by X%".
- "Prevented N bad releases" or "stopped the Sonnet 4.6 change".
- "0 Lambda errors" (the handler returns errors as a 500 response, and there were 35 real errors).

---

## 7. Review log

| Round | Critic | Found | Fixed in v2 |
|---|---|---|---|
| 1 | Fact-checker | 39 issues (6 high). Prompt bug was not the sole cause of the 100-day streak; "stopped two changes" false; 10-run work and 0.1 noise wrongly credited to you; 5 RPM math; Console Registry not in this pipeline | All 6 high fixed; credit moved to Nitish/Aaron; causal claim softened |
| 1 | Bar raiser | STAR grades 3/3/4/2/3. Hidden pass rate; same-family judge; relevancy fallback; deadline slip; speech 9–10 min | Speech cut from ~9 to ~6 min; pass rate stated; 35 new questions added; slip stated |
| 1 | Metrics auditor | 20 of 38 metrics fixed. Full gate history 575 runs / ~207 attempts; 35 Lambda errors; run time 7–10 min; ~112 judge calls; ~$2 per run; 38% fallback rescue | Metrics table rebuilt |
| 2 | Fact-checker | 0 high, 5 med, 18 low. Placeholder gap confirmed to start Oct 30 2025 (CR-231404216), so the Nova→Claude switch was measured on a matching path; Opus dates; 'most passes came from re-runs' was wrong (49 of 82 passed on the first try); L5 credit; speech still ~6.5 min | All fixed in this final |
| 2 | Fresh interviewer | Grade 3/5, 'inclined to hire'. Speech too long; '100 days, who owned it?' not prepared; parity test and alarms today not covered; 13 small number conflicts; 16 hard-to-say sentences | Speech cut to ~640 words; E12, B11, F6 added; conflicts and sentences fixed |
| 3 | Your answers (Nov 4) | You wrote the Nova findings, approaches, 1-pager and doc-sync docs; 2PR overrides during the streak; streak cause = federated KB noise + no reranker in eval; 15 queries from code; no weight/temperature change, thresholds lowered; early failures told to stakeholders | STAR Result, §3.5, A3, C11, E8, E12, I2, J2, K2, L1, L5, M1 and metrics #23, #25, #32 updated |

---

## 8. Things only you can answer [CONFIRM]

Answered on Nov 4:

| # | Question | Your answer |
|---|---|---|
| 1 | Wrote the Nova findings doc? | Yes |
| 2 | Wrote approaches, 1-pager, doc-sync docs? | Yes |
| 3 | Deploys during the streak? | 2PR overrides |
| 4 | What changed in late June? | Federated KBs added noise; eval had no reranker |
| 5 | Source of "30+"? | Use the code: 15 |
| 6 | Changed weights or temperature? | No; lowered thresholds |
| 7 | Told stakeholders? | Yes, about early failures; asked for better ground truths; updated KB content |

Still open:

8. Anything you did to push DC-6465 (separate docs pipeline)?
9. A stronger "Have Backbone" story, if you have one.
10. Opus 4.6 Bedrock list price, to confirm the cost numbers.
11. Why did the fix take until day 100? When did you start looking, and did someone ask you to? (E12)
12. Why did Sindhu's CR-315553243 remove the reranker weblab from the eval path? (B11)
13. Is there a ticket for gate alarms or a parity test? (F6, B11)

---

## 9. Sources

Quip: sdtmAtBQXCZx, SbgKAtVAPVgw, H2A2AS00PUKZ, VYrkAOBc8Lg3, BBZ9Akj5Vtun, QqaaAJ0b8DTl, bpnYAzzZDTDS, fhrNAUV6PIPH, 5QnhAJ6NOVET, CxkzApg98aGw, Ae6fA4Qrb2v8, c9XWAcuSIP6h.
CRs: CR-217790660, CR-224720447, CR-226178119, CR-227748688, CR-228235015, CR-229657460, CR-229963391, CR-230983954, CR-240352209, CR-250842632, CR-253674620, CR-256030606, CR-274060314, CR-309363745, CR-309431578, CR-310646237, CR-314912629, CR-231404216, CR-261179085, CR-267617455, CR-315553243. Ticket DC-6465.
Pipelines: DigitalCentralDataIngestionJavaLambda (7437491), DigitalCentralGenAIAssistant (7583510), DigitalCentralRegistry (7437352).
Research notes and raw AWS outputs: `$KIROCREW_SCRATCH/ragas/`.
