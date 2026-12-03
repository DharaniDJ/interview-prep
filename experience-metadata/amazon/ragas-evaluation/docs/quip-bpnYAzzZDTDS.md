# LA Response Quality : RAGAS Integration Strategy - 1 Pager

| Field | Value |
|---|---|
| Type | Quip document |
| ID | bpnYAzzZDTDS |
| Project | RAGAS gate |
| Words | 1771 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Objective
- Scope & Non-Goals
- Proposed Solution
  - 1.  Integrate into Hydra Tests
  - 2. Oncall Manual Step
- Hydra Evaluation Execution: Lambda vs Fargate \(Pros/Cons\)
- References
- Meeting Notes
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}
  - Comment Thread 5 {#comment-5}
  - Comment Thread 6 {#comment-6}
  - Comment Thread 7 {#comment-7}
  - Comment Thread 8 {#comment-8}
  - Comment Thread 9 {#comment-9}
  - Comment Thread 10 {#comment-10}
  - Comment Thread 11 {#comment-11}
  - Comment Thread 12 {#comment-12}
  - Comment Thread 13 {#comment-13}
  - Comment Thread 14 {#comment-14}
  - Other Comments

## Content

## Objective
The purpose of this document is to define a lightweight guardrail that preserves Parker response quality pertaining to the launch domain [💬](#comment-1)when new service documents are ingested into the knowledge base from DigitalAccelerationDocuments Package. This strategy uses fixed set of LA questions (15 question as of now) and Retrieval-Augmented Generation Assessment Suite (RAGAS) [💬](#comment-2)metrics for evaluation(faithfulness, answer_correctness, answer_relevancy, context_precision, context_recall).
## Scope & Non-Goals
**In scope:  **Maintaining Parker response quality for the test dataset as new documents from the **DigitalAccelerationDocuments Package** are ingested.
​
**Out of scope: Evaluating the quality or content of the service documents being ingested**. This document **does not** grade those service docs; it **only** verifies that LA answers remain stable (or improve) against the dataset.
## Proposed Solution
Assuming the product has finalized the thresholds and selected which of the five RAGAS metrics (faithfulness, answer_correctness, answer_relevancy, context_precision, context_recall) are in‑scope, each evaluation run will produce a simple pass/fail decision.
### 1.  Integrate into Hydra Tests
Any code change to the [💬](#comment-3)DigitalCentralDataIngestionJavaLambda pipeline triggers an automated RAGAS (Retrieval Augmented Generation Assessment System) evaluation. This evaluation:
* Runs as part of the hydra test suite
* [💬](#comment-4)Tests against the established dataset
* Generates results in CSV format
* Stores results in S3 at:
 * Bucket: parker-evaluation-results-148761638044-us-west-2
 * Path: [💬](#comment-5)local_evaluations/<file_name>.csv
To achieve a PASS, each question in the dataset must [💬](#comment-6)meet or exceed the defined thresholds for all selected RAGAS metrics (chosen from faithfulness, answer correctness, answer relevancy, context precision, and context recall). If any question falls below the threshold for any of the selected metrics, the evaluation receives a FAIL status and requires manual review before the changes can proceed.
### 2. Oncall Manual Step
[💬](#comment-7)When a run fails, [💬](#comment-8)oncall first verify the set of changed packages to confirm whether actual modifications occurred in the Documentation Package. Second, they check if the system is picking up the wrong documents by mistake. For example, when someone asks about Launch Acceleration (LA), the system might incorrectly pull in general documents just because they contain words like 'digital' or 'central', instead of using actual LA documentation.
​
[💬](#comment-9)Potential remediation strategies might include adjusting **the number of chunks retrieved,** revisiting thresholds and deduplication, or ask the team who uploaded the document to revisit or make changes. Once metrics recover to within thresholds, oncall approves promotion to production.
​
## Hydra Evaluation Execution: Lambda vs Fargate \(Pros/Cons\)
[💬](#comment-10)**Use case:** Hydra-triggered RAGAS evaluation that runs a small batch (15–30 queries). Current timing for 15 queries is ~6 min 40 sec. If timing scales roughly linearly, 30 queries is ~13 min—still within Lambda’s 15‑minute limit.
​
**Lambda**
* **Pros**
 * Much faster startup time (seconds vs minutes)
 * Simpler manual reproduction steps when tests fail
 * [💬](#comment-11)Earlier access in new regions compared to Fargate
 * With better language models, we don’t need to worry about the **5 RPM criteria**, and can use Lambda with larger batch sizes (currently batching at 3 queries).
* **Cons**
 * [💬](#comment-12)15-minute max runtime
 * [💬](#comment-13)Runtime bundle ≤ 250 MB
* **Cost Estimate**
 * 15 queries ≈ **400 s** (6m40s), memory = **1 GB**
 * Duration cost: 1 × 400 × **$0.0000166667** ≈ **$0.0067**
 * Request cost: ~1 invocation → ~**$0.0000002**
 * **Total ≈ $0.0067** per run
**Fargate**
* **Pros**
 * Long-running tests (up to 48 hours)
 * Large test closures (>250 MB)
 * More flexible execution setup (custom bootstrap/entrypoint)
* **Cons**
 * **Slower startup \(minutes\)**
 * **More setup and pipeline/test-package changes**
 * **[💬](#comment-14)Not available in all regions**
* **Cost Estimate**
 * CPU: 2.0 × 400/3600 × 0.04048 ≈ **$0.008996**
 * Mem: 4.0 × 400/3600 × 0.004445 ≈ **$0.001976**
 * **Total = $0.008996 + $0.001976 = $0.010972 per run**
## References
* Digital Central: Model Evaluation Pre-requisites \(WIP\) [Quip doc VYrkAOBc8Lg3: Digital Central Model Evaluation Pre requisites Work in Progress]
* Fargate setup [internal link removed: docs.hub]
* Lambda vs Fargate - which to pick? [internal link removed: docs.hub]
* Hydra region support [internal link removed: docs.hub]
​
## Meeting Notes
09/10
​
**Key Decisions**
* Agreed to use **Lambda** for Hydra-triggered RAGAS evaluations.
**Action Items**
* **Separate ****DigitalAccelerationDocumentation** [package DigitalAccelerationDocumentation]** package** from DigitalCentralDataIngestionJavaLambda [pipeline DigitalCentralDataIngestionJavaLambda] pipeline (**SIM Link [SIM DC-6465]**).
* Add these RAGAS guardrail tests into the **DigitalCentralGenAIAssistant [pipeline DigitalCentralGenAIAssistant] pipeline **in addition to the ingestion pipeline.
* Add a Hydra test for RAGAS by creating a Lambda handler in **DigitalCentralGenAIAssistant** [pipeline DigitalCentralGenAIAssistant]** Package **that runs the RAGAS logic and exposes it through an API. This avoids refactoring into a shared commons class, which we don’t have time for before the 9/30 deadline. The handler should let Hydra tests call RAGAS, save results as CSV files, and store them in the S3 bucket.


## Comments

### Comment Thread 1 {#comment-1}

> when new service documents are ingested into the knowledge base from DigitalAccelerationDocuments Package.

Prashant Brahme: Is this a hypothesis or do we have data already which suggests that quality will be compromised once new service docs are added?

Dharani Chinta: we don't have any data suggesting the quality will degrade. we are just being proactive as our knowledge base grows

Nitish Sekar: Hypothesis, but very much possible. Take the LA use case vs LA document instance as an example.

### Comment Thread 2 {#comment-2}

> metrics for evaluation

Vaibhav Tyagi: curious: don't have much context but does RAGAS provide any other metrics for evaluation? if yes, on what basis did we choose these metrics for Parker Evaluation?

Nitish Sekar: These are the main metrics RAGAS provides. Refer to: https://quip.com/5QnhAJ6NOVET

### Comment Thread 3 {#comment-3}

> DigitalCentralDataIngestionJavaLambda

Prashant Brahme: It would help to explain why this pipeline? What changes go through this pipeline? Do we cover all possible updates to KB when we choose this pipeline?
👍 1

Dharani Chinta: This is where we have our DigitalAccelerationDocumentation package. And all the service documents gets ingested.

 [pipeline DigitalCentralDataIngestionJavaLambda]

Prashant Brahme: What about console registry documents?

### Comment Thread 4 {#comment-4}

> Tests against the established dataset

Sachin Kariyattin: May be I need to understand the flow better. 

New service docs might be different(domain) when compared to our existing data set (which I believe is LA). How does this flow work for new docs?

Dharani Chinta: As new service docs gets ingested, the system might pick the wrong documents by mistake based on keywords. In order to prevent this, we want to run this evaluation as approval workflow and based on the metrics we want to promote to prod

### Comment Thread 5 {#comment-5}

> local_evaluations

Nitish Sekar: NIT: We can have a separate directory for automated evaluations via Hydra. I'd created the local_evaluations dir for the notebook.
👍 1

### Comment Thread 6 {#comment-6}

> meet or exceed the defined thresholds for all selected RAGAS metrics

Nitish Sekar: NIT: It might be a more nuanced combination of metrics. For instance, let's assume the threshold for correctness is 90%. An answer with very high correctness (~98%) will definitely PASS. But an answer with a lower correctness rating (let's say 80%), could still be valid if other metrics like answer relevance are high.

Prashant Brahme: yeah, but this combination would be relevant for all types of evaluation runs be it local or remote?

so we do not need to establish anything different for a remote run

### Comment Thread 7 {#comment-7}

> When a run fails

Daniel Saw: This is more of an operational question - For emergency deploys, should we be able to bypass these tests regardless of the result?

How strict is RAGAS result enforcement?

Nitish Sekar: It'll be a workflow step, which we can always bypass with 2PR

### Comment Thread 8 {#comment-8}

> oncall first verify

Vaibhav Tyagi: once we have the Thresholds defined from product why are we not thinking of automating this step? why do we need this manual step?

### Comment Thread 9 {#comment-9}

> Potential remediation strategies might include adjusting the number of chunks retrieved, revisiting thresholds and deduplication

Prashant Brahme: Would this be categorized as a big change within parker configurations?

Should we update chunking configurations based on certain failures?
👍 1

Nitish Sekar: Chunking might not be the right example here. But we can update the relevance threshold, number of chunks we retrieve and include in the context window etc on the basis of noisy chunks retrieved.

### Comment Thread 10 {#comment-10}

> Use case: Hydra-triggered RAGAS evaluation that runs a small batch (15–30 queries). Current timing for 15 queries is ~6 min 40 sec. If timing scales roughly linearly, 30 queries is ~13 min—still within Lambda’s 15‑minute limit.

Sachin Kariyattin: Will this grow? Do we want to go with fargate now?
👍 1

Nitish Sekar: To start with, we want to keep the evaluation dataset as small as possible, while having he required breadth to evaluation our documents. This is because in addition to the evaluation runtime and service quotas enforced by Bedrock, the critic model also incurs a cost. So larger the dataset, higher the cost, in more than one way.

Phyllis Jin: curious: even if query size increased, we can create multiple groups with smaller batch size?

### Comment Thread 11 {#comment-11}

> Earlier access in new regions compared to Fargate

Prashant Brahme: Is this relevant to our use case?
👍 2

### Comment Thread 12 {#comment-12}

> 15-minute max runtime

Prashant Brahme: Sounds like a risk if we increase number of queries?

Nitish Sekar: We ideally wouldn't increase the queries beyond a certain point. But we can discuss this further.

### Comment Thread 13 {#comment-13}

> Runtime bundle ≤ 250 MB

Vaibhav Tyagi: is this a con for our use case?

Nitish Sekar: +1. does this matter?

### Comment Thread 14 {#comment-14}

> Not available in all regions

Prashant Brahme: Can you elaborate? which regions? Would we not just set this up to run in a single region?

Vaibhav Tyagi: +1, we should just run this in us-west-2 region


### Other Comments

> Thread 1

Prashant Brahme: Parker?

Nitish Sekar: Ya. "Parker response quality pertaining to the launch domain."
👍 1

Prashant Brahme: Not necessarily to the launch domain though right? In general the response quality would deteriorate?

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | VYrkAOBc8Lg3 |
| Package | DigitalAccelerationDocumentation |
| Pipeline | DigitalCentralDataIngestionJavaLambda |
| Pipeline | DigitalCentralGenAIAssistant |
| SIM | DC-6465 |
