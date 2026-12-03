# Context

## Company and organization

Amazon is a large technology company. The project sits in an organization that helps the company's digital businesses launch products, such as subscriptions and in-app purchases. A platform team in that organization runs a self-service launch portal. Businesses use the portal to onboard, configure and launch new digital products without raising many manual requests.

## Product and users

- The self-service launch portal is a web application with an admin console, a launch workflow platform and Parker, the AI assistant.
- Parker, the AI assistant, is a RAG chatbot built on Amazon Bedrock. It launched on 30 September 2025. It searches a Bedrock knowledge base and a Claude model writes the answer. In 2026 it also answered many requests as an embedded summary card on the launch pages: about 17K to 30K model responses a month, and about 25 organic monthly users. The launch summary is a block on the launch dashboard that calls Parker automatically, with no person typing; it made 95.4% of user queries over 3 months in usage data, and it is counted in the monthly responses.
- Many teams write documents (service documents, app registrations, launch guides) into one shared documentation package. An ingestion pipeline loads them into the knowledge base. From mid-2026 a Federated KB self-service portal lets other teams bring their own knowledge bases into Parker.
- Users of the gate: the pipeline's developers, the on-call engineer, assistant developers, documentation teams, a product manager and subject-matter experts.

## Team

Software development engineers on the portal platform team built and ran the project. Roles around it: a first RAGAS notebook and an evaluation strategy document already existed, plus a product manager, subject-matter experts who reviewed ground truths, and design reviewers and leaders who commented on the approach. Scale facts: 15 golden queries. In production on 28 October 2026 the knowledge bases held about 112K documents, in 19 federated knowledge bases from 18 teams in 9 domains, stored in 20 S3 buckets (the strategy aimed at about 30 knowledge bases). The gate queries the Beta knowledge base, so these production figures do not carry over to it. The shared documentation package covers many service teams. The role title for the work is software development engineer. The gate was built from September to October 2025 and maintained until at least October 2026.

## Tech environment

| Area | Technology |
|---|---|
| Cloud | AWS: Lambda (container image and zip), S3, Bedrock (knowledge base, guardrails, model invocation), CloudWatch, IAM, CDK |
| Evaluation | RAGAS 0.2.13, LangChain AWS, pandas, Python 3.12 |
| Models | Parker's model: Claude Sonnet 4.6 (earlier Sonnet 4). Judges: Nova Micro, Claude 3.7 Sonnet, Claude Sonnet 4.5, Claude Opus 4.6. Embeddings: Titan Text Embeddings V2. Reranker: Cohere Rerank 3.5 |
| Pipeline test | Java 21 and JUnit in the CI/CD pipeline's integration-test approval step |
| Infrastructure code | CDK in TypeScript |
| Stages | Beta in one AWS account (us-west-2). Production in another (us-east-1). The gate exists only in Beta |

## How the project fits

The gate sits between the ingestion pipeline's Beta and production stages. It reuses the assistant's retrieval, prompt and model code so that it scores what users would see. The notebook is the manual twin of the gate and is used when the assistant's prompt or model changes. The Federated KB portal feeds more documents into the same knowledge base, which is what made retrieval noisier in June 2026. The long red streak was caused by that noise combined with an evaluation path that did not match production.
