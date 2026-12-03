# Federated KB: glossary

| Term | Meaning |
|---|---|
| Parker | Parker, the AI assistant of the self-service launch portal. A RAG chatbot over a Bedrock knowledge base, answering with Claude. |
| RAG | Retrieval-augmented generation. The system searches a knowledge base first and puts the best chunks into the prompt, so answers are grounded in documents. |
| Bedrock knowledge base | A managed RAG store in Amazon Bedrock. It reads data sources such as an S3 bucket, splits files into chunks, turns chunks into vectors with an embedding model and finds the closest chunks at question time. |
| Data source | One content source of a Bedrock knowledge base. A knowledge base allows 5. |
| Federated | Ownership is spread across teams; storage is one shared data source. |
| Hierarchical chunking | Small child chunks (300 tokens) match a question; the larger parent chunk (800 tokens) goes to the model. 50 tokens overlap. |
| Hybrid search | Vector search (meaning) plus keyword search (exact words). |
| Reranking | A second model (Cohere Rerank 3.5) reorders retrieved chunks by relevance. |
| Relevance threshold | A score of 0.41; lower-scoring chunks are dropped. |
| Tenant app | An app plugged into the portal; it defines its own permission actions. |
| Tenant permission | A per-tenant action such as Can View or Can Delete, checked at login and cached in a 15-minute signed cookie. |
| Feature flag (A/B experiment) | Switches the portal pages on for a treatment group and off for control. |
| Pre-signed URL | A time-limited S3 URL that lets the browser upload straight to S3. Here the lifetime is 60 minutes. |
| Listener Lambda | Turns an S3 event into a small clean queue message. |
| Partial batch failure | Only failed messages of a batch return to the queue. |
| Dead-letter queue | A queue for messages that failed too many receives (3 here). |
| Visibility timeout | How long a received message stays hidden from other consumers (720 s here). |
| Manifest | A file listing the assets to process or delete in one batch. |
| Ingestion workflow | The Step Functions workflow: preprocess, decisions, synchronizer. |
| Synchronizer | The workflow step that calls Bedrock to ingest or delete documents and checks status. |
| ETag | An S3 object's change marker. The weekly sync copies only files whose ETag changed. |
| Sync Now | A portal button that syncs one bucket immediately. |
| Bulk day | A day with a very large number of S3 events, for example 130,612 on August 3, 2026. |
| Throttling | Bedrock rejecting calls above its quota: 10 concurrent ingest and delete calls per account and Region, plus a rate limit. |
| Reconciler | A planned scheduled job that finds stuck rows and re-queues or fixes them. |
| Bug bash | A group testing session; here 10 testers logged 31 bugs on April 16, 2026. |
| P90, p50 | The 90th and 50th percentile of latency. |
| Sev-3 | A medium-severity ticket raised by an alarm. |
| Kendra metadata format | A metadata layout from Amazon Kendra that Bedrock does not accept. |
| SSE-S3, SSE-KMS | S3 server-side encryption with S3-managed keys or with a KMS key. |
| Document row | One row of the knowledge base table for a manual file (sort key starts with the file name). Holds tags, source link, upload status and ingestion status. |
| Bucket row | One row of the knowledge base table for a registered team bucket. Holds sync status and last sync details. |
| Tracking row | One row of the ingestion tracking table per file, with the pipeline's own status (fetched, processed, synced, error, deletion pending). |
| Treatment and control groups | The two groups of a feature flag experiment. The treatment group sees the new pages; control keeps the old flow. |
| P0, P1 | Bug priorities. P0 must be fixed before launch; P1 is next. |
| CORS | A browser rule. The raw bucket lists which origins may send PUT requests directly from the page. |
| TTL cache | A small in-browser cache of API results that expires after a set time. |
| Cross-account | A team's bucket sits in another AWS account. The team grants read access to the pipeline's role in its own bucket policy. |
| ETag checkpoint | A copy of the ETag map saved every 500 objects, so a timed-out sync resumes where it stopped. |
| No documents to sync | The workflow end state when no document in a batch was processed successfully. It counts as a successful run. |
| Stale-upload rule | A row that is still pending after 2 minutes is shown as "Upload Failed" by the browser. |
| Pre-signed POST versus PUT | A PUT URL carries no size rule; a POST policy can set a content-length range. |

## Public references

| Title | Public link |
|---|---|
| Amazon Bedrock API reference: IngestKnowledgeBaseDocuments | https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_IngestKnowledgeBaseDocuments.html |
| SQS visibility timeout | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html |
| Lambda with SQS: partial batch response | https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html |
| Step Functions: Standard and Express workflows | https://docs.aws.amazon.com/step-functions/latest/dg/choosing-workflow-type.html |
| S3 pre-signed URLs | https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html |
| S3 object ETag | https://docs.aws.amazon.com/AmazonS3/latest/API/API_Object.html |
| Bedrock knowledge bases: chunking, including hierarchical chunking | https://docs.aws.amazon.com/bedrock/latest/userguide/kb-chunking-parsing.html |
| Bedrock reranking (Cohere Rerank) | https://docs.aws.amazon.com/bedrock/latest/userguide/rerank.html |
| S3 server-side encryption with KMS keys | https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html |
| S3 CORS | https://docs.aws.amazon.com/AmazonS3/latest/userguide/cors.html |
| Bedrock service quotas (knowledge base limits) | https://docs.aws.amazon.com/general/latest/gr/bedrock.html |
| Bedrock: ingest documents directly (up to 25 documents per API call, 10 in the console) | https://docs.aws.amazon.com/bedrock/latest/userguide/kb-direct-ingestion-add.html |
| Bedrock: prerequisites for knowledge base data (50 MB file limit) | https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-ds.html |
| S3 event notification types (including lifecycle expiration events) | https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-event-types-and-destinations.html |
| Amazon Bedrock: connect an S3 data source (metadata file limit) | https://docs.aws.amazon.com/bedrock/latest/userguide/s3-data-source-connector.html |
