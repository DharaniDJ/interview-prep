# Parker: Knowledge Base’s Federation and Evaluation Strategy

| Field | Value |
|---|---|
| Type | Quip document |
| ID | fhrNAUV6PIPH |
| Project | Federated KB / RAGAS gate |
| Words | 3786 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- 1. Overview
- 2. Why We Built the Federated Knowledge Base Portal
  - 2.1 The Problem
  - 2.2 [💬](#comment-4)Why Not Quick Suite Spaces Directly?
  - 2.3 [💬](#comment-7)Why Metadata Matters - Contextual Retrieval
- 3[💬](#comment-11). How Federation Works
  - 3.1 Team Onboarding Flow
  - 3.2 [💬](#comment-13)Weekly Sync Cadence
- 4. Evaluation Strategy
  - 4.1 Current State \(Pipeline-Only\)
  - 4.2 Long-Term Vision — Evaluation as a Quality Gate for Federation
  - 4.3 Ground Truth — Team Responsibility
  - 4.5 Rollback Mechanism
  - 4.6 Notification to Teams
- [💬](#comment-16)5. Long-Term Vision — Parker KB as a Shared Knowledge Layer via MCP
  - 5.1 The Opportunity
  - 5.2 MCP Server for Parker KB
  - 5.3 How This Works
  - 5.4. Different clients can provide different answers
- 6. Cost Considerations
- 7. [💬](#comment-17)Short term vs Long Term Strategy for AI KB for PM Goal [Kingpin goal 1104980]
  - Short-Term Strategy \(Now\):
  - Long-Term Strategy \(Post Parker Team Evaluation Work\):
- 8. Open Questions
- Appendix
  - Meeting Notes \(07/23\)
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
  - Comment Thread 15 {#comment-15}
  - Comment Thread 16 {#comment-16}
  - Comment Thread 17 {#comment-17}
  - Comment Thread 18 {#comment-18}
  - Comment Thread 19 {#comment-19}
  - Comment Thread 20 {#comment-20}
  - Other Comments

## Content

## 1. Overview
This document outlines the strategy for Parker's Federated Knowledge Bases Self-Service Portal and the associated evaluation framework.
​
**Parker** is Digital Central's AI chatbot that answers queries about Amazon's digital businesses using Retrieval-Augmented Generation (RAG). Parker's knowledge base (KB) today is populated through two mechanisms:
* Service documentation ingested via the Service Documentation Ingestion Pipeline
* UI application documents ingested through Console Registry
As Digital Acceleration (DA) grows and teams within DA and outside DA (Tax, Accounting, Payments) want Parker to answer questions about their domains we need a scalable way for teams to contribute their knowledge while maintaining Parker's response quality.
​
The **Federated Knowledge Bases Self-Service Portal** solves this. It is an application built within the Admin Console of Digital Central that allows teams (within DA or external) to:
* Register their Knowledge Bases with Parker
* [💬](#comment-1)Upload domain-specific documents
* [💬](#comment-2)Provide ground truth datasets for quality evaluation
> **Note: **
> While we use the term "federated" to describe the team ownership model \(teams independently manage and contribute their knowledge\), the underlying architecture is a centralized aggregated KB all documents are copied into Parker's single Bedrock Knowledge Base rather than queried in place across distributed KBs.​
The **Evaluation Strategy** ensures that every time Parker syncs with federated KBs, the response quality is validated using the RAGAS (Retrieval Augmented Generation Assessment) framework. RAGAS evaluates Parker's responses across five key metrics: **faithfulness** (can claims be traced to retrieved context), **answer correctness** (does the response match ground truth), **answer relevancy** (is the response relevant to the question), **context precision** (are top-ranked chunks relevant), and **context recall** (are relevant documents being retrieved). If data quality degrades below defined thresholds, Parker automatically [💬](#comment-3)rolls back (Needs alignment) and notifies the team. More details on Parker's existing evaluation methodology can be found [Quip doc H2A2AS00PUKZ: Digital Central Parker Evaluation Strategy].
## 2. Why We Built the Federated Knowledge Base Portal
### 2.1 The Problem
Teams across Amazon maintain domain-specific knowledge in various formats and locations: S3 buckets, Quick Suite Spaces, wikis, and internal documentation sites. This distributed knowledge is not accessible through Parker, limiting its utility beyond the launch domain.
​
Without a structured onboarding mechanism:
- Parker's coverage remains limited to service documentation and console registry data.
- Teams have no self-service way to make their knowledge discoverable
- There is no quality control over externally contributed data
- There is no standardized metadata for effective retrieval
### 2.2 [💬](#comment-4)Why Not Quick Suite Spaces Directly?
We evaluated integrating directly with Quick Suite Spaces ([💬](#comment-5)where many teams store documents), but found it is not viable:
||Consideration|Quick Suite Spaces|Self-Service Portal|
|---|---|---|---|
|1|Programmatic export|Not supported: no API for bulk export|Full control via S3 + presigned URLs|
|2|Manual uploads|Files uploaded to Spaces cannot be transferred to S3 programmatically|Direct upload to Parker's S3 data source|
|3|Metadata control|No way to attach structured metadata during ingestion|Portal collects domain, tags, capability name at upload time|
|4|Quality gating|No evaluation hook possible|Ground truth upload + automated RAGAS evaluation|
|5|Document formats|Limited to what Spaces supports|Supports PDF, DOCX, TXT, MD, MDX, JSON, XML|

**[💬](#comment-6)Conclusion:** Quick Suite Spaces lacks the programmatic capabilities needed for federation. The Self-Service Portal gives teams a structured, metadata-rich ingestion path with built-in quality gates.
### 2.3 [💬](#comment-7)Why Metadata Matters - Contextual Retrieval
Parker uses Amazon Bedrock Knowledge Bases with metadata-based filtering and reranking to improve retrieval relevance. When teams onboard via the portal, they provide structured metadata:
* **Domain** (e.g., "Tax", "Payments", "Accounting")
* **Capability Name** (maps to the specific service/application)
* **Tags** (e.g., "compliance", "onboarding", "billing")
* **Source Type** (identifies ingestion method: manual upload vs. S3 bucket)
This metadata is attached to every document chunk during ingestion. Here's how it enables better retrieval:
**Currently Implemented:**
* **Reranking with ****`capabilityName`** — Parker's Cohere reranker uses the [💬](#comment-8)`capabilityName` metadata field to boost relevant chunks when the user is chatting from a specific capability context (e.g., within Launch Acceleration).
* **Filtered retrieval with ****`sourceType`** — Parker can filter retrieval to specific source types (e.g., only glossary documents) when the frontend passes a [💬](#comment-9)`retrievalFilter` parameter.
**Planned \(to be covered in LLD task breakdown\):**
* [💬](#comment-10)**Tag-based filtered retrieval**— Tags are already stored as metadata on KB chunks during ingestion. We can extend Parker's retrieval logic to filter by tags, enabling more precise context retrieval. For example, if a user asks a "compliance" question, Parker could filter to only chunks tagged with "compliance" before running similarity search — reducing noise from unrelated domains.
* **Domain-based filtering** — Similar to tags, the `domain` metadata field is already attached during ingestion. Parker's retrieval can be extended to filter by domain when the user's context indicates a specific domain.
**Why this matters:** Without metadata, all documents are treated equally during retrieval. A user asking about Tax compliance would get chunks from Tax, Launch, and Payments mixed together. With metadata-driven filtering and reranking, Parker retrieves domain-relevant context first, resulting in more accurate, focused responses.
​
For reference, LLD for Federated KB’s: Federated Knowledge Bases - Low Level Design [Quip doc lUZ4AWbZuZ1P]
## 3[💬](#comment-11). How Federation Works
### 3.1 Team Onboarding Flow
[image: mermaid-diagram-2026-07-22-154938.png][EDIT [internal link removed: mermaid-live-editor.harmony]]
### 3.2 [💬](#comment-13)Weekly Sync Cadence
Parker currently syncs with federated KBs on a **weekly cadence**. This is a deliberate choice:
* Each sync triggers a full evaluation run (LLM calls for RAGAS metrics)
* More frequent syncs = higher IMR cost from critic model invocations
* Weekly provides a good balance between freshness and cost
## 4. Evaluation Strategy
### 4.1 Current State \(Pipeline-Only\)
Today, evaluation runs only within the `DigitalCentralDataIngestionJavaLambda` pipeline:
* Triggered when a commit ([💬](#comment-14)new service documentation) goes through the pipeline
* Runs RAGAS evaluation against the launch domain ground truth dataset
* Generates metrics: faithfulness, answer correctness, answer relevancy, context precision, context recall
* Results uploaded to S3
**Limitation:** This only covers data that flows through the pipeline. Federated KB’s self service portal data (ingested via weekly sync) has no quality gate.
### 4.2 Long-Term Vision — Evaluation as a Quality Gate for Federation
Every time Parker ingests data from a federated KB, the following happens:
[image: mermaid-diagram-2026-07-21-134559.png][EDIT [internal link removed: mermaid-live-editor.harmony]]
### 4.3 Ground Truth — Team Responsibility
Each team that federates their KB with Parker is responsible for providing and maintaining their own ground truth dataset. This dataset:
* Contains representative questions users would ask about their domain
* Contains the expected correct answers
Parker uses this ground truth to evaluate whether its responses after ingesting the team's documents meet quality thresholds. This puts data quality ownership where it belongs: with the domain experts.
### 4.5 Rollback Mechanism
Before every sync, the current state of Parker's processed S3 bucket is snapshotted. If evaluation fails:
* The snapshot is restored (overwriting the newly synced data)
* Bedrock KB re-ingestion is triggered from the restored state
* The team's data is marked as "EVAL_FAILED" in the portal
* The team receives an email notification with failure details
This ensures Parker never serves degraded responses to end users due to poor-quality federated data.
### 4.6 Notification to Teams
When evaluation fails, the team receives:
* Which KB failed and which metrics were below threshold
* What action was taken (automatic rollback)
* Detailed evaluation results (link to CSV in S3)
* Next steps: review documents, improve data quality, re-upload
This creates a feedback loop where teams are incentivized to maintain high-quality documentation.
## [💬](#comment-16)5. Long-Term Vision — Parker KB as a Shared Knowledge Layer via MCP
### 5.1 The Opportunity
Once teams register their Knowledge Bases through the Self-Service Portal, Parker's KB becomes a **unified, curated, metadata-rich knowledge layer** spanning all of Digital Acceleration and beyond (Tax, Accounting, Payments, etc.). This creates an opportunity to expose Parker's KB as a shared resource not just for Parker's chatbot, but for any AI-powered client that needs DA domain knowledge.
### 5.2 MCP Server for Parker KB
By building an **MCP \(Model Context Protocol\) server** on top of Parker's unified KB, we can expose retrieval capabilities to external AI clients in a standardized way.
### 5.3 How This Works
* **Teams register KBs via the portal** — Documents are ingested with structured metadata (domain, capability name, tags, source type)
* **Parker KB becomes the single source of truth** — All federated knowledge, quality-gated via evaluation, lives in one indexed KB
* **Any MCP-compatible client can consume** — Kiro, Quick Suite Spaces AI features, other internal AI assistants, or any future client that speaks MCP.
### 5.4. Different clients can provide different answers
Because each client configures its own retrieval parameters (k, p, threshold) and may apply different filters (domain, tags), **the same question asked to different clients can yield different answers** even though they all query the same Parker KB.
​
This is not a bug — it's contextual retrieval working as intended. Each client tailors the retrieval to its UX and use case. The underlying KB data and quality guarantees (via evaluation) remain the same for all consumers.
## 6. Cost Considerations
> **Note:**
> The cost indicated here is only based upon the current state of Parker. Parker Team is further planning of updating the model to a newer Model which will have higher cost.​
**Assumptions:**
- 30 federated Knowledge bases registered with Parker
- 15 ground truth queries per team
- Weekly evaluation cadence
- Response generation model: Claude Sonnet 4 (`us.anthropic.claude-sonnet-4-20250514-v1:0`)
- Critic model: Claude Sonnet 4.5 (`us.anthropic.claude-sonnet-4-5-20250929-v1:0`)
- Embedding model: Amazon Titan Embed V2 (`amazon.titan-embed-text-v2:0`)
​
**Bedrock Pricing \(per million tokens\):**
||Model|Role|Input|Output|
|---|---|---|---|---|
|1|Claude Sonnet 4|Response generation|~$3|~$15|
|2|Claude Sonnet 4.5|RAGAS critic/judge|~$3|~$15|
|3|Amazon Titan Embed V2|Embeddings (answer relevancy)|~$0.02|N/A|

**Per-Team Breakdown \(15 queries\):**
​
For each query, the evaluation pipeline first generates a Parker response, then RAGAS evaluates it across 5 metrics:
_Step 1 — Response Generation \(Claude Sonnet 4\):_
- 15 queries × 1 generation call each = 15 calls per team
- Average per call: ~2K input tokens (prompt + context) + ~500 output tokens (response)
​
_Step 2 — RAGAS Evaluation \(Claude Sonnet 4.5\):_
- 15 queries × 5 metrics = 75 critic calls per team
- Average per call: ~3K input tokens + ~1K output tokens
||Item|Calculation|Cost|
|---|---|---|---|
|1|Response generation input|15 × 2K = 30K tokens|~$0.09|
|2|Response generation output|15 × 500 = 7.5K tokens|~$0.11|
|3|Critic input|75 × 3K = 225K tokens|~$0.68|
|4|Critic output|75 × 1K = 75K tokens|~$1.13|
|5|Embeddings|Negligible|~$0.01|
|6|Per-team total|​|~$2.02|

**Total Weekly Cost \(30 teams\):**
||Item|Calculation|Cost|
|---|---|---|---|
|1|Response generation input|450 calls × 2K = 900K tokens|~$2.70|
|2|Response generation output|450 calls × 500 = 225K tokens|~$3.38|
|3|Critic input|2,250 calls × 3K = 6.75M tokens|~$20.25|
|4|Critic output|2,250 calls × 1K = 2.25M tokens|~$33.75|
|5|Embeddings|Negligible|~$0.10|
|6|**Weekly total**|​|**~$60**|
|7|**Monthly**|$60 × 4|**~$240**|
|8|**Annually**|$60 × 52|**~$3,120**|

## 7. [💬](#comment-17)Short term vs Long Term Strategy for AI KB for PM Goal [Kingpin goal 1104980]
### Short-Term Strategy \(Now\):
Teams onboard their Knowledge Bases via the Self-Service Portal registering metadata, uploading documents, and [💬](#comment-18)providing their ground truth datasets. Evaluation is manual: teams run RAGAS locally (using the existing notebook or Evaluation Lambda) against their own ground truth to validate data quality before and after ingestion (More details to be covered later in the LLD). This gives teams immediate value (their knowledge is discoverable in Parker) while we build the automated quality gates. The ground truth collection happening now is critical it's the foundation for the long-term automated evaluation.
### Long-Term Strategy \(Post Parker Team Evaluation Work\):
Once the Digital Central (Parker) team completes the automated evaluation infrastructure: Orchestrator, snapshot/rollback mechanism, and notification system — the quality gate becomes fully automated. Teams no longer run evaluation manually. Every weekly sync automatically evaluates, rolls back on failure, and notifies the team. Ground truths collected during short-term become the input to this automated pipeline. This also unlocks the MCP vision — once we have quality-gated, KBs with automated evaluation, we can confidently expose them to external clients (Kiro, Quick Suite Spaces) knowing the data quality is continuously enforced.
## 8. Open Questions
* **Per-team vs. consolidated evaluation: **Should we evaluate each team's GT independently or against a consolidated dataset of all GTs?
* **Minimum and Maximum ground truth size:** What's the minimum number of query/answer pairs we require from teams? (Proposed: 10 minimum, 15 maximum)
* **Opt-out policy:**[💬](#comment-19)Can teams federate KB without providing ground truth?
* **Granular rollback vs Carry-Forward:**[💬](#comment-20) If one team's data fails, do we roll back only their data or the entire sync? vs should we simply carry forward and let the team and Parker Team be notified stating the evaluation has failed but we always carry forward all the ingested documents rather than rollback.
* **First-time approval:** Should Parker team manually review a team's first GT submission for quality?
* **Manual Evaluation****for Short Term:** Can teams actually do manually evaluation? rather than RAGAS evaluation? where they manually ask Parker the queries and then validate on its own?
* **Evaluation for S3 and Manual Uploaded documents**? Do we need to run evaluation for both S3 buckets as well as manually uploaded documents? Or only s3 buckets?
## Appendix
### Meeting Notes \(07/23\)
Below is a summary of the key decisions and action items from our alignment meeting on the Parker Knowledge Federation and Evaluation Strategy.
​
**Attendees:** Shashank Agarwal, Rainy Jain, Nitish Sekar, Jeeva SG, Zack Colman, Vaibhav Tyagi
​
**Key Decisions:**
​
** 1. Short-Term: KB Registration**
- Teams will register their Knowledge Bases via the Self-Service Portal within the Admin Console.
- Teams are expected to provide their Ground Truth (GT) datasets to the Parker team at the time of KB registration.
​
**2. Short-Term: Evaluation Ownership**
- Teams own the evaluation of their domain data.
- After syncing their KB with Parker, teams can validate quality by directly asking their ground truth questions to Parker and manually verifying responses.
- Digital Central (Parker) team recommends using the RAGAS evaluation notebook that we will provide, which teams can run against their domain GTs to get objective metric scores.
- Parker team will provide:
>A GT template (format and guidelines)
>Instructions on where and how to submit GTs
>The evaluation notebook for teams who want to run RAGAS locally
​
**3. Long-Term: Evaluation as an Auditing Mechanism \(not a Guardrail\)**
- Evaluation will no longer act as a guardrail (i.e., no automatic rollback on failure).
- Instead, evaluation will serve as an auditing mechanism, if evaluation fails after a sync, we will carry forward the data (not roll back) and notify the team that their evaluation has failed.
- Teams will then decide whether they want to improve their data quality or take other action.
- This shifts ownership to teams while keeping Parker team informed of quality trends.
​


## Comments

### Comment Thread 1 {#comment-1}

> Upload domain-specific documents

Rainy Jain: We are not supporting uploads as part of federation strategy although portal supports it

Jeeva SG: is this in addition to registering the KB ? or this is an option when they dont have a KB and can directly ingest the documents to parker ?

Vaibhav Tyagi: yes, via the portal we support two options: 

1: upload documents manually in the portal

2: register S3 bucket as the KB

Rainy Jain: In Federation golden path this is not a solution as we want teams to own KBs
👍 2

### Comment Thread 2 {#comment-2}

> Provide ground truth datasets for quality evaluation

Shashank Agarwal: do we support providing ground truth in DC?
👍 1

Nitish Sekar: Let's not include a proposal under the background section

Jeeva SG: if this is a feature then this makes it easier for owning product domain teams to refresh the eval data set

Vaibhav Tyagi: we don't support it atm. This is the plan. More details can be found in next sections.

### Comment Thread 3 {#comment-3}

> rolls back

Jeeva SG: what does the experience after a roll back look like ? not sure if we would magically get a good response , rather find a way for graceful degradation . Other use case is that the response is correct but the eval data set is not updated

A ticket might be a good start , as we dont serve real customer for a drastic rollback action

### Comment Thread 4 {#comment-4}

> Why Not Quick Suite Spaces Directly?

Zack Colman: Is QuickSuite Spaces the only alternative addressed?

### Comment Thread 5 {#comment-5}

> where many teams store documents

Zack Colman: Do they then retrieve through their own chat agents?

### Comment Thread 6 {#comment-6}

> Conclusion

Shashank Agarwal: It took me a little while to understand this section, but I believe we are saying why did we have to build this self-service portal instead of directly integrating with QuickSuite : but this is all from Parker's perspective. QuickSuite in itself does support federation.

### Comment Thread 7 {#comment-7}

> Why Metadata Matters -  Contextual Retrieval

Jeeva SG: do we explicitly ask for this when teams register their KB ? sorry I did not go through the onboarding steps

Vaibhav Tyagi: yes, we collect metadata while registering a KB through the portal

Rainy Jain: Onboarding form has domian and tags

Jeeva SG: Thank you, found it once i got to the flow diagram below

### Comment Thread 8 {#comment-8}

> capabilityName

Rainy Jain: This is defined by DC and not DA

### Comment Thread 9 {#comment-9}

> retrievalFilter

Rainy Jain: how this is relevant to sources like DocGen

Vaibhav Tyagi: Its not. I am adding it here, just to explain how Parker contextual retrieval works. And why portal collects the metadata fields.

### Comment Thread 10 {#comment-10}

> Tag-based filtered retrieval

Jeeva SG: Nice , looking forward to see on how this will work out on the design , please include me :)
👍 1

### Comment Thread 11 {#comment-11}

> . How Federation Works

Jeeva SG: do we see any use case where a team will choose Option A ? Option B through other mechanism might have capabilities to integrate with other sources and sync mechanisms, while we open a easier path we might get them to a stuck obsolete state introducing this

Rainy Jain: As part of federation strategy we should not expose Option A to teams as we will have no granularity, tracking and ownership boundaries to hold teams accountable if doc goes stale
👍 1

### Comment Thread 12 {#comment-12}

> 

Rainy Jain: The knowledge federation strategy does not recommend document uploads so lets not have it here
👍 1

Zack Colman: Is this done at a domain level so that not all KBs are rolled back?

Rainy Jain: yes

Jeeva SG: as stated before, lets not call rollback as the default action for failure , the customer impact here is less, and it could be a false failure too due to older eval set

### Comment Thread 13 {#comment-13}

> Weekly Sync Cadence

Zack Colman: I like weekly but could there still be a manual update option in the case of an impactful launch or something like OP2?

### Comment Thread 14 {#comment-14}

> new service documentation) g

Shashank Agarwal: Tangential questions: What happens to Service documentation once we have the new KBs?

Vaibhav Tyagi: Service Documentation KB will still remain and is in sync with Parker KB. But can bring this up to product though

### Comment Thread 15 {#comment-15}

> 

Nitish Sekar: (Maybe it's covered below) Are we suggesting either/or? Or both? And what's the rationale?

Wouldn't we need a snapshot after each iteration? Let's say I have Data sources D1, D2 and D3. If I snapshot the KB prior to the sync, I'd expect to evaluate each data source by syncing it and running RAGAS, before proceeding to the next one. As opposed to blanket syncs and rollbacks.

Vaibhav Tyagi: yes, we will need a snapshot after each iteration of each Data source.

### Comment Thread 16 {#comment-16}

> 5. Long-Term Vision — Parker KB as a Shared Knowledge Layer via MCP

Rainy Jain: Already planned and implementation in progress

Zack Colman: Short-term, right?

Rainy Jain: MCP

### Comment Thread 17 {#comment-17}

> Short term vs Long Term Strategy

Nitish Sekar: A more granular breakdown of what is P0 and what isn't would help. For instance, I would consider automating the collection of ground truth and the notification systems as not P0, given the effort involved and the corresponding ROI. But others might disagree. Having the breakdown would help with that discussion.

### Comment Thread 18 {#comment-18}

> providing their ground truth datasets

Nitish Sekar: If teams are expected to run local evaluations using the notebook, we wouldn't need to automate the collection of ground truth via the console.

### Comment Thread 19 {#comment-19}

> Can teams federate KB without providing ground truth?

Jeeva SG: depends on what we promise on parker, but for access outside parker i assume its upto the owing product team 

this should be for parker PM owner

### Comment Thread 20 {#comment-20}

> If one team's data fails, do we roll back only their data or the entire sync? vs should we simply carry forward and let the team and Parker Team be notified stating the evaluation has failed but we always carry forward all the ingested documents rather than rollback.

Jeeva SG: thank you, looks like you have covered a concern here


### Other Comments

> Thread 1

Rainy Jain: Lets also add a dimesnion of why this is important
👍 1

---

> Thread 2

Zack Colman: I think this table would be more compelling if it was true pros and cons for each with subsequent weights. It could be that despite the considerations Quick Suite would still win out because it beats out the federated model in other ways (such as familiarity)
👍 1

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | H2A2AS00PUKZ |
| Quip doc | lUZ4AWbZuZ1P |
| Kingpin goal | 1104980 |
