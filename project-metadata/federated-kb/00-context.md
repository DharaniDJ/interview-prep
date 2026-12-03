# Federated KB: context

## 1. The company and the org

- The company is Amazon. The work sits in the digital launch org, which runs the services behind digital products such as media, devices and subscriptions.
- Launching a digital product used to take more than 5 months and involve more than 20 teams (for example tax, accounting and payments). The org owns more than 150 services and more than 40 consoles.
- The self-service launch portal puts those services and consoles in one place, so a digital business can launch on its own. It is built by the portal platform team, an engineering team inside the digital launch org.
- Each team's app plugs into the portal as a "tenant app". Tenant apps share the portal's login, navigation and permission model.
- The portal is served at one corporate hostname behind the portal's front-door routing layer. The front end runs on the company's static-site hosting platform and uses the company's React design system.

## 2. The product: the portal and Parker, the AI assistant

- The portal's AI assistant is Parker, the AI assistant. It launched on September 30, 2025.
- Parker is a RAG chatbot (retrieval-augmented generation). Before the model answers, the system searches a Bedrock knowledge base and puts the best chunks into the prompt. The answer is then grounded in company documents, not only in what the model learned.
- A question reaches Parker through its websocket handler. Parker also has tools, for example a tool that reads launch status from the launch workflow platform and a pricing agent.
- Parker answers with Claude Sonnet 4.6 since October 5, 2026.
- Retrieval settings: a hybrid search (vector plus keyword) returns 10 chunks, Cohere Rerank 3.5 reranks them, and the answer uses the top 4 chunks whose relevance score is above 0.41.
- Models in the answer path: a small fast Amazon model rewrites a follow-up question, together with the recent conversation, into a standalone search query (a first question is searched as written), Titan Text Embeddings V2 embeds, Cohere Rerank 3.5 reranks and Claude Sonnet 4.6 answers (file 01, section 9.5). Retrieval runs on every user message before the answer is generated, using the rewritten or the raw query.
- Knowledge base setup: hierarchical chunking with 800-token parent chunks, 300-token child chunks and 50 tokens of overlap, the same on all three data sources. Embeddings come from Amazon Titan Text Embeddings V2. Vectors are stored in OpenSearch Serverless. The search type is hybrid.
- Before Federated KB, the Parker knowledge base had two data sources: approved app registrations (with their wiki and design-doc links) and service documentation from one documentation package. Together they held fewer than 800 documents (273 and 496 in the last full scan).
- Teams such as accounting, payments and marketing kept useful documents in their own S3 buckets, but Parker could not see them. Adding content meant asking the platform team, which did not scale.

## 3. Users

| User group | What they do |
|---|---|
| Content owners | Teams such as accounting, payments, marketing, commerce, catalog and pricing, data and analytics, customer experience, royalty and contracts. They register a knowledge base, upload files or connect an S3 bucket, check status and delete content. |
| Parker users | Portal users who ask Parker questions. Most Parker traffic came from an embedded launch-summary card. Organic chat was smaller, about 25 users a month in early 2026. |
| Platform engineers | Run the pipeline, repair stuck documents and read alarms. |

## 4. The team and the work

- The portal platform team builds the portal, Parker and the ingestion pipeline. Federated KB roles: engineers for the pipeline, the knowledge base service and the portal pages; a product manager who set priorities; a senior engineer who reviewed the design (for example "anyone can upload, only admins can delete"); testers in the bug bash. Later work covered metadata handling, alarms, dead-letter queue permissions and a per-bucket sync change. The number of engineers is not stated in the design; 10 people took part in the bug bash, and each code review needed 2 approvals (1 required).
- A bug bash on April 16, 2026 had 10 testers. The shared table lists 31 bugs.
- The estimate for the whole project was 50 developer-days, including a 10-day buffer. The design's task list splits it like this:

| Area | Days |
|---|---|
| Infrastructure stacks (listener and ingestion stack, knowledge base table, raw and processed buckets) | 3 |
| Backend Lambdas and the registration handler (registration handler 2, ingestion Lambda 3, S3 listener 1, ingestion manager 2, preprocessor 1, sync 1) | 10 |
| Service model and APIs (Smithy model 2; get, list, register and update APIs 3) | 5 |
| Portal pages and forms (data sources form 4, console adjustments 1, knowledge base table 2, registration form 2, plus a 3-day spike on access control) | 12 |
| Integration tests | 3 |
| Alarms, metrics and dashboard | 2 |
| Bug fixes and end-to-end testing | 5 |
| Buffer | 10 |
| Total | 50 |

## 5. Tech environment

| Area | Technology |
|---|---|
| Pipeline | S3, SQS, Lambda (Java 21 on ARM64), Step Functions (Standard), Amazon Bedrock Knowledge Bases, DynamoDB, EventBridge, KMS, CloudWatch |
| Infrastructure | AWS CDK in TypeScript |
| Backend for the knowledge base APIs | A Java service built on the internal service framework, with the API modeled in Smithy |
| Portal | React 18, TypeScript, the company's React design system, react-hook-form, react-router v6, small data hooks with a TTL cache, Jest and React Testing Library, Cypress and Nightwatch set-up |
| Parker | Python service, Bedrock Retrieve API, Cohere Rerank 3.5, Claude |
| Delivery | The company's CI/CD pipelines and deployment system, with an integration-test approval step |
| Prod region | us-east-1 for the pipeline. The portal site is a static site in us-west-2. |

## 6. How the pipeline and the portal fit together

The pipeline and the portal are one system.

1. The pipeline is the ingestion pipeline: S3 to SQS to Lambda to Step Functions to a Bedrock knowledge base, with full document lifecycle (add, replace, delete, sync) and no platform-team step for normal uploads. File 01 covers the whole architecture and the pipeline.
2. The portal is the self-service portal: a React/TypeScript app in the admin console, with pre-signed S3 upload, ingestion status and access control. File 02 covers the portal and points to file 01 for the shared parts.
3. The portal and the pipeline only meet through S3 and DynamoDB. The portal writes rows and obtains pre-signed URLs from the backend service. The pipeline reacts to S3 events and writes status back. Neither calls the other, so they deploy on their own.
4. The quality plan for federated content reuses the RAGAS evaluation gate that Parker already had (see the separate RAGAS project).

## 7. Timeline of the project

| Date | Milestone |
|---|---|
| February 2025 | The existing ingestion workflow was designed for two sources |
| Early March 2026 | Federated KB low-level design and proof of concept |
| March 14-26, 2026 | Listener, ingestion Lambda and workflow changes written |
| April 16, 2026 | Portal bug bash |
| June 2026 | S3 bucket sync work |
| July 16, 2026 | First knowledge base registered in prod |
| July 30, 2026 | First federated traffic |
| Early August 2026 | Sync changed to one asynchronous invocation per bucket |
| August 3, 2026 | Bulk day: 130,612 S3 events in one day |
| August 17, 2026 | Full ingestion job with a metadata bug (38% of documents failed) |
| October 7, 2026 | Metadata fix merged |
| October 9, 2026 | Bulk repair day |
| October 21, 2026 | Alarm and dead-letter queue fixes |
| October 28, 2026 | Production metrics read (read-only) |
