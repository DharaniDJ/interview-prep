# Glossary

| Term | Meaning |
|---|---|
| Parker, the AI assistant | The AI assistant of the self-service launch portal. A RAG chatbot on Amazon Bedrock |
| RAG | Retrieval-augmented generation. Retrieve document chunks, then let an LLM write an answer from them |
| RAGAS | An open-source Python library that scores RAG applications with an LLM judge and embeddings |
| Judge (critic) | The LLM RAGAS uses to score answers |
| Ground truth | The human-written expected answer to a golden question |
| Golden set | The fixed list of 15 questions with ground truths |
| Faithfulness | Share of the answer's claims that the retrieved chunks support |
| Answer relevancy | How close the questions an answer would answer are to the real question (cosine similarity of embeddings) |
| Context precision | Whether useful chunks rank near the top |
| Context recall | How much of the ground truth the retrieved chunks cover |
| Answer correctness | How well the answer matches the ground truth: a claim-level fact check (75% by default) mixed with embedding similarity (25%) |
| Fallback | The rule that passes a query with correctness below 0.75 if answer relevancy is at least 0.8 |
| Gate | A required pipeline step that blocks promotion when it fails |
| Attempt | One pipeline try of the gate step. It can contain up to 4 test runs |
| Test run | One invocation of the integration test, which can include one in-test retry |
| Two-person review override | An emergency bypass of a pipeline approval step approved by two people |
| Red streak | Days in a row that the gate failed |
| Reranker | A model that reorders retrieved chunks by relevance (Cohere Rerank 3.5) |
| Hybrid search | Keyword plus vector search in the knowledge base |
| Guardrail | A Bedrock safety filter applied to the assistant's answer |
| Federated KB | A self-service portal where other teams bring their own knowledge bases into Parker |
| App registry | A registry of portal apps; its content is loaded at runtime and is not covered by this gate |
| Container-image Lambda | A Lambda function packaged as a container image (up to 10 GB) |
| Seller of record | The legal entity that sells a product to the customer (a golden question covers it for Mexico) |
| Parity | Evaluation and production using the same prompt and retrieval settings |
| Prompt placeholder | A marked spot in the prompt text that the code fills with context, date or other values |
| Bake time | A wait in the production stage before promotion continues |

## Public references

| Title | Public link |
|---|---|
| RAGAS documentation | https://docs.ragas.io |
| RAGAS metrics list | https://docs.ragas.io/en/stable/concepts/metrics/ |
| Amazon Bedrock Knowledge Bases | https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html |
| Amazon Bedrock Evaluations | https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html |
| AWS Lambda container images | https://docs.aws.amazon.com/lambda/latest/dg/images-create.html |
| AWS Lambda quotas | https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html |
| Amazon Nova models | https://aws.amazon.com/ai/generative-ai/nova/ |
| Amazon Titan Text Embeddings | https://docs.aws.amazon.com/bedrock/latest/userguide/titan-embedding-models.html |
| Bedrock reranking | https://docs.aws.amazon.com/bedrock/latest/userguide/rerank.html |
| Amazon Bedrock RAG evaluation generally available (20 March 2025) | https://aws.amazon.com/about-aws/whats-new/2025/03/amazon-bedrock-rag-evaluation-generally-available/ |
| RAGAS 0.2.13 package (source of the per-metric call counts) | https://pypi.org/project/ragas/0.2.13/ |
| Claude Opus 4.6 model overview and pricing | https://platform.claude.com/docs/en/models/opus-4-6/overview |
| Amazon Bedrock pricing | https://aws.amazon.com/bedrock/pricing/ |
