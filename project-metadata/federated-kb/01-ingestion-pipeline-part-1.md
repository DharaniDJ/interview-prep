# Federated KB: ingestion pipeline and architecture (part 1: sections 1 to 9)

This file covers the whole system: the pipeline, the data model, the shared parts, reliability, metrics and decisions. File 02 covers the portal and points back here for shared parts.

## 1. Summary

Federated KB lets teams across the digital launch org contribute their own documents to Parker, the AI assistant, without asking the platform team. A team registers a knowledge base in the admin console, then uploads files or connects its own S3 bucket. Every file lands in one raw S3 bucket. An S3 event wakes a small listener Lambda, which puts a clean message on an SQS queue. The ingestion Lambda reads 10 messages at a time, builds metadata from the knowledge base and document rows, copies the file bytes and writes a manifest. It then calls the existing ingestion workflow in Step Functions. The workflow's last step sends documents straight to Amazon Bedrock, 10 per call, and checks each one for about 75 seconds. An indexed document is marked synced.

"Federated" describes ownership, not storage. Each team owns and manages its content, but every file is copied into one Parker-owned S3 data source on one Bedrock knowledge base. A Bedrock knowledge base allows only 5 data sources, and the project had 20 team buckets.

As of October 28, 2026: 19 knowledge bases from 18 teams in 9 domains, 20 cross-account buckets. The front half of the pipeline (S3, listener, SQS, ingestion Lambda) had zero Lambda errors and nothing in its dead-letter queue. The weak step was the Bedrock call. Bedrock allows only 10 concurrent ingest and delete calls, the workflow did not retry throttling, and 79.3% of sync-step runs failed under bulk loads. A person re-synced by hand with five full ingestion jobs. The fix (throttle-aware retries and a concurrency cap) had not shipped by October 28.

## 2. Context and problem

**Before.** Parker's knowledge base had two data sources (app registrations and service documentation). To add anything, a team asked the platform team, who loaded it by hand. Teams such as accounting, payments and marketing kept useful documents in their own S3 buckets that Parker could not search. Parker could not answer domain questions such as accounting or payments rules.

**After.** Any team can add, replace, delete and sync its documents. Deletes remove content from Parker. Metadata (domain, team, tags, source link) travels with each document. Existing Parker sources stay untouched, because the pipeline only touches the federated data source.

**The existing workflow.** An ingestion workflow already existed. It was designed in February 2025 for the two original sources. It takes new raw files, cleans them and loads them into the knowledge base. A weekly job re-reads the original sources every Monday at 16:00 UTC. Before federation it ran 15,566 times (February to July 2026) with 99.97% success. Federated KB reused it and added a new document type, "federated KB".

## 3. Goals, requirements and constraints

**Functional**
- Self-service for non-engineers: register a knowledge base, add sources, see status, delete.
- Two ways in: manual file upload and registration of a team S3 bucket (cross-account, with KMS-encrypted buckets supported).
- Metadata on every document: domain, team, tags, source link, plus a team's own metadata file.
- Deletes that really remove content from Parker.
- No impact on Parker's existing sources.

**Non-functional**
- Handle bursty loads: bulk days of 100 thousand or more events.
- Per-message retry and a dead-letter queue.
- Low cost: skip unchanged files in the weekly sync.

**Constraints**
- A Bedrock knowledge base allows 5 data sources.
- Bedrock's ingest-documents API accepts up to 25 documents per call (10 in its console). The pipeline's own batch size is 10 documents per call. Bedrock also caps concurrent ingest and delete requests at 10 per account, shared with every other caller in the same account and Region (so two pipelines in one account share the cap), and has a rate limit. A file for knowledge base ingestion can be up to 50 MB, and a metadata file must not exceed 10 KB (public Amazon Bedrock S3 data source page).
- One ingestion job can run per data source at a time.
- Cross-account access depends on each team adding a bucket policy (and a key policy for KMS).

**Out of scope for phase 1:** a team workspace product as a source (the proof of concept found no export API), wiki crawling, editing a knowledge base, per-knowledge-base authorization on the server, scanning for PII or malware.

## 4. Users and use cases

| User | Use case |
|---|---|
| Content owner | Register a knowledge base, upload files, connect a bucket, check status, delete a file, press Sync Now |
| Parker user | Ask a question and get an answer with source links built from federated documents |
| Platform engineer | Re-run or repair stuck documents, watch alarms, adjust the workflow |
| Product | Make Parker useful across domains without the platform team as the bottleneck (finance teams such as tax and accounting were the first users in mind) |

Why manual upload came first: it was the fastest way to unblock the first teams, and it also covered teams whose files were stuck in a team workspace product. In the design, manual upload was the first-priority story in phase 1, while registering S3 buckets was a lower-priority story with a spike planned for phase 2. S3 sync came next and became the main path once teams with buckets onboarded (S3 sync work started in June 2026 and Sync Now was added on July 29, 2026): 18 of 19 knowledge bases have a bucket, and only 2 sources use manual upload.

An engineering productivity team in the org keeps its own developer knowledge base (wiki pages, code, operational metrics). In the design it was only an example of a team that already keeps documents in S3. It did not ask for S3 sync, and nothing records that it onboarded.

## 5. Architecture

### Components

| Component | Role | Technology |
|---|---|---|
| Admin console pages | Register, upload, connect a bucket, status, delete (see file 02) | React, TypeScript |
| Knowledge base service | Four APIs: register, update, get and list | Java service, Smithy-modeled API |
| Knowledge base table | One DynamoDB table holding knowledge base, document and bucket rows | DynamoDB |
| Raw bucket | Landing place for every file; versioned; CORS for browser PUTs from allowed origins; objects expire after 14 days | S3 |
| Listener Lambda | Turns an S3 event into a small clean message | Lambda (30 s, 512 MB) |
| Ingestion queue and dead-letter queue | Buffer, batching, per-message retry | SQS standard, KMS-managed encryption, 14-day retention |
| Ingestion Lambda | Builds metadata, writes tracking rows, writes a manifest, starts the workflow | Lambda, Java 21, ARM64, 1024 MB, 120 s |
| Ingestion manager Lambda | Validates the manifest event and starts the workflow | Lambda, Java 21, ARM64, 1024 MB, 30 s, with provisioned concurrency |
| Ingestion workflow | Preprocess, two decision steps, sync | Step Functions Standard |
| Preprocessor Lambda | Copies the file to the processed bucket and writes its metadata file | Lambda, Java 21, ARM64, 1024 MB, 900 s, with provisioned concurrency |
| Synchronizer Lambda | Calls Bedrock to ingest or delete documents and checks status | Lambda, Java 21, ARM64, 1024 MB, 900 s, with provisioned concurrency |
| Processed bucket | The only bucket Bedrock indexes | S3, SSE-S3 |
| ETag-map bucket | Holds per-bucket ETag maps | S3 |
| Bucket sync Lambda | Weekly or on-demand copy of changed files from team buckets | Lambda, EventBridge schedule |
| Ingestion tracking table | The workflow's own table, one row per tracked file; source of truth for ingestion | DynamoDB |
| Bedrock knowledge base | Chunking, embedding, hybrid retrieval | Bedrock Knowledge Bases, Titan Text Embeddings V2, OpenSearch Serverless |
| Parker | Retrieves, reranks and answers | Python service, Cohere Rerank 3.5, Claude |
| Permission service | Tenant-level Can View and Can Delete (see file 02) | Corporate authorization service |
| Alarms and metrics | Dead-letter queue and error alarms on some Lambdas; API metrics | CloudWatch |

Infrastructure is defined in CDK (TypeScript) in separate stacks for buckets, each Lambda, the workflow and the service. A separate integration-test package runs an end-to-end file upload test.

### Text diagram

```
Team (admin console, behind feature flags)
  |-- register / update / get / list knowledge base
  v
Knowledge base service  --> knowledge base table (DynamoDB: knowledge base row, document rows, bucket rows)
  |-- returns pre-signed PUT (60 min); key = kb id, upload folder, file name
  v
Browser PUT ----------------------------+
Team S3 bucket (cross-account, KMS)     |
  --> bucket sync Lambda (EventBridge weekly / Sync Now; ETag diff; 1 invoke per bucket)
                                        v
                        raw bucket (S3)
                                        | ObjectCreated / ObjectRemoved
                                        v
                        listener Lambda
                                        v
                        SQS queue (visibility 720 s, 3 receives then dead-letter queue)
                                        v
                        ingestion Lambda (batch of 10, partial batch failure)
                          - reads metadata rows
                          - writes a tracking row; upload status pending -> success
                          - writes one manifest per batch
                                        v
                        ingestion manager Lambda -> ingestion workflow (Step Functions)
                          preprocess -> decide (delete?) -> decide (documents?) -> synchronizer
                          retries: Lambda service errors 2 s, retryable exception 5 s, 6 tries, x2
                          ends: synced | no documents to sync | fail
                                        v
                        synchronizer -> Bedrock ingest / delete documents
                          10 docs per call, 10 concurrent calls max; status check 5 x 15 s
                          -> synced or error in both tables
                                        v
                        Bedrock knowledge base (federated data source; hierarchical chunks 800/300;
                        Titan Embeddings V2; OpenSearch Serverless)
                          -> Parker retrieval (hybrid search 10 -> Cohere Rerank 3.5 -> top 4 above 0.41)
```

### Environments

Beta and prod stages exist, each with its own queue, dead-letter queue, buckets and federated data source. Prod runs in us-east-1. The metrics in section 17 were read from prod.

## 6. Data model

### Knowledge base table (one table, DynamoDB)

Partition key: the knowledge base id (a random UUID made at registration). Sort key: a "source" string with a prefix.

| Sort-key prefix | Holds |
|---|---|
| knowledge base row | Team name, knowledge base name, description, domain, team reference link, who created and last updated it, version (starts at "1"), created and updated dates (yyyy-MM-dd) |
| document row (one per file) | Tags, file-level source link, upload status, Parker ingestion status, upload-requested time, version, last updated by |
| bucket row (one per registered S3 bucket) | Bucket name, region, description, tags, source link, KMS key info, sync status, last sync time, last sync file count, error message |

- Reading one knowledge base is a single partition query. Listing all knowledge bases is a scan with a filter, which is fine for tens of knowledge bases. At scale a sparse global secondary index would replace it.
- Re-uploading the same file name overwrites the row's fields and increments its version.
- Upload status values: pending, success, deleted, deletion pending. A pending row older than 2 minutes is shown as "Upload Failed" by the portal, which computes it in the browser. The backend never writes that value.
- Ingestion status values in this table: pending, synced, error, deleting, deleted.

**State machine of a document row's ingestion status**

| Value | Written by | Trigger | Shown in the portal as |
|---|---|---|---|
| pending | The knowledge base service | The row is created or re-uploaded, before the upload URL is returned | pending (stays so through the fetched and processed steps, because the pipeline does not touch this table until the synchronizer finishes) |
| synced | The synchronizer | Bedrock reports the document as indexed within the 75 s check | synced |
| error | The synchronizer | The document is not indexed after 5 checks, or a Bedrock delete call failed | error |
| deleting | The knowledge base service | A remove-source request | deleting |
| deleted | The synchronizer | A Bedrock delete call succeeded | deleted |

No component writes a "processing" value to this table. An earlier description of the portal lists the labels synced, processing and error; see section 22. The write to this table is conditional on the row existing (see section 16, status drift).

**Example rows (field names in words, values illustrative)**

| Row | Example |
|---|---|
| Knowledge base row | team name "Payments"; name "Payments policies"; domain "payments"; description one sentence; team link; created by a role; version 1; created and updated dates 2026-07-20 |
| Document row (manual) | source "document plus file name"; tags list of two words; file-level source link; upload status success; ingestion status synced; version 2; upload-requested time 2026-07-20T10:00Z |
| Bucket row | bucket name; region us-east-1; description; tags; sync status active; last sync time; last sync file count 1,204; error message empty |
| Queue message | bucket: raw bucket; key: kb id, upload folder, file name (URL-decoded); event name: object created; event time |
| Manifest | batch id; assets to process: 10 entries (raw key, processed key, metadata key); assets to delete: 0 entries; counts 10 and 0 |
| Metadata file (as Bedrock receives it) | a JSON object with one attributes map: source type (string), document type (string), domain (string), team (string), source link (string), tags (list of strings) |
| Upload URL response | per file: source name, the pre-signed PUT URL, the raw-bucket path, the expiry time |

### Ingestion tracking table (the workflow's own table)

One row per tracked file. Fields include asset type (federated KB), the raw-bucket key, status, document metadata and batch id. Statuses: fetched (ingestion Lambda done), processed (preprocessor done), synced, error, deletion pending. It is the source of truth for ingestion. The write of the same result into the knowledge base table is best effort.

### Document metadata sent to Bedrock

| Source | Fields |
|---|---|
| Knowledge base row | domain, team, source link |
| Document row (or bucket row for synced files) | tags, file-level source link (file level first, knowledge base level as fallback) |
| Added by the pipeline | source type (manual upload or S3 bucket), document type "federated KB" |
| A team's own metadata file next to a document | merged last; the team's keys win |

Each document in the processed bucket has a companion metadata file with the same key plus a metadata suffix.

**Metadata file structure and clash rules.** The file holds one map of attributes. Each value is typed: a string, a number, a boolean or a list of strings. Tags typed as a comma-separated text in the portal are split into a list of strings. An empty list is left out, because Bedrock rejects it. A team's own metadata file may use four shapes (typed, simple, a search-product shape and a bare map); the pipeline reads all four, converts values (numbers wider than a 64-bit integer fall back to strings) and merges them last, so on any clash, including source type and document type, the team's value wins. Bedrock's own limits on attribute count and value size are in its public documentation (see the glossary); the pipeline does not check them.

### Key layouts

- Manual upload: the raw key starts with the knowledge base id, then an upload folder, then the file name.
- Synced file: the raw key starts with the knowledge base id, then the source bucket name, then the file's path in that bucket.
- Manifests are written under a manifest folder in the raw bucket, one folder per batch id.
- ETag maps live in the ETag-map bucket under an ETag-map folder per knowledge base and bucket.

### Retention and protection

| Store | Retention and protection |
|---|---|
| Raw bucket | Versioned; objects expire after 14 days; SSE-S3; public access blocked; TLS enforced. A stuck upload must be re-run within two weeks. |
| Processed bucket | Versioned; SSE-S3; no lifecycle rule, so old versions of a replaced file are kept for good. A re-upload writes a new version under the same key. The preprocessor's delete step removes the processed file, its metadata file and the extra metadata copy for each asset on the delete list (it runs before the synchronizer). The delete flow also removes the document from the Bedrock index. |
| ETag-map bucket | SSE-S3; one ETag map per knowledge base and bucket, overwritten each run. |
| Queue and dead-letter queue | 14-day retention; SQS-managed encryption. |
| Knowledge base table and tracking table | Both tables use on-demand billing and have point-in-time recovery on (the construct default, not overridden). Neither has a time-to-live attribute, so rows do not expire. A row of a deleted document stays with status deleted. The tracking table has a global secondary index on asset type; in beta it is replicated to a second Region. The knowledge base table has a DynamoDB stream with old and new images switched on; no consumer of the stream was found in the stacks. |

**What the 14-day raw expiry does.** The raw bucket is versioned, so an expiry removes the current version (S3 adds a delete marker). The bucket sends only the object-created and object-removed event types to the listener. Public S3 documentation lists lifecycle expiration as separate event types, so an expiry raises no event: no delete message, no tracking-row change and no Bedrock delete follow it, and the raw copy just disappears. What this means: a manual-upload row stays at success; the processed copy and the Bedrock document are separate and stay; for a team bucket, the ETag map still says "synced", so the weekly sync does not copy the file again unless its content changes. A later delete in the team bucket makes the sync delete the raw key; S3 accepts a delete of a key that no longer exists, so the delete path runs as usual (this behavior is S3's, and was not tested).

## 7. Interfaces

### Portal APIs (served by the knowledge base service)

| API | Job |
|---|---|
| Register knowledge base | Create (random id, validates team name, knowledge base name, description, domain and source link), update (increments version) or delete (removes the table rows only) |
| Update knowledge base | One call with an action: generate upload URLs (a list of files in one call returns one URL per file), remove source, add S3 bucket, sync S3 bucket |
| Get knowledge base | Returns the header and every source with its statuses |
| List knowledge bases | Returns all knowledge bases for the dashboard |

The caller's alias comes from a request header set by the portal's routing layer. Errors map to invalid input, not found and internal server exceptions. The APIs publish success, failure and latency metrics.

The service model lists only these four APIs, and no route or activity for a bucket-access check exists. A May 2026 commit message names a bucket-access check class, but that change contains no such class: it adds the add-bucket action and the sync fields on the bucket row, and removes two earlier fields (the bucket's account id and region). No later commit removes anything of that name and a code search finds nothing, so the check was never built. The first real access check is therefore the weekly sync (or Sync Now).

### Events and messages

| Message | Content |
|---|---|
| S3 event | ObjectCreated or ObjectRemoved on the raw bucket |
| Queue message | Bucket, URL-decoded key, event name, event time |
| Manifest | Batch id, assets to process, assets to delete, counts |
| Ingestion manager event | An S3-event-shaped JSON naming the manifest key, invoked asynchronously |

### Bedrock calls

- Ingest documents: up to 25 documents per call by the API (the pipeline sends 10), content location in the processed bucket and a metadata location.
- Delete documents: batches of 10.
- Get document status: used to check progress.
- The pipeline never starts a full ingestion job. The five full jobs seen in the audit log were started by a person.

### Auth

- Portal pages need the tenant permission Can View. Delete actions need Can Delete (file 02).
- Cross-account reads use the pipeline's role, granted in each team's own bucket policy.
- The backend service does not check permissions or knowledge base ownership inside an API call.

## 8. Configuration, flags and environments

| Setting | Value |
|---|---|
| Listener Lambda | 30 s timeout, 512 MB, no dead-letter queue or on-failure destination |
| Queue | Standard; visibility timeout 720 s (6 times the ingestion Lambda timeout); 14-day retention; KMS-managed encryption; 3 receives then dead-letter queue |
| Ingestion Lambda trigger | Batch size 10 or 1-second window; partial batch failure reporting on |
| Ingestion Lambda | Java 21, ARM64, 1024 MB, 120 s |
| Synchronizer, preprocessor and ingestion manager Lambdas | See the per-Lambda table below. Triggers: the workflow starts the preprocessor and the synchronizer; the ingestion Lambda invokes the manager asynchronously. |
| Bucket sync Lambda | Java 21, 15 min timeout, 2048 MB, reserved concurrency 10; triggered by the weekly schedule, by Sync Now and by itself (fan-out) |
| Workflow type | Standard (the CDK default); a run can last longer than the 5 minutes of Express because the synchronizer can run up to 15 minutes |
| Workflow retries | Lambda service errors every 2 s; a retryable-exception type every 5 s; each 6 attempts with a backoff factor of 2; any other error goes to fail |
| Bedrock batch size | 10 documents per call |
| Status check | 5 checks, 15 s apart (75 s total) |
| Bucket sync schedule | EventBridge, Mondays 09:00 UTC |
| Original-source refresh | Separate job, Mondays 16:00 UTC |
| Sync dispatcher worker limits | Reserved concurrency 10; asynchronous retries 2; maximum event age 6 hours; on-failure SQS dead-letter queue with 14-day retention; 32 parallel S3 copies per worker; ETag checkpoint every 500 objects |
| Encryption | Raw, processed and ETag-map buckets use SSE-S3, block all public access and enforce TLS in the bucket policy |
| Feature flags | Two flags gate the portal (see file 02). Turning the main flag off hides the UI and the pipeline keeps running. |

**Per-Lambda settings (read from the infrastructure code).**

| Lambda | Runtime and architecture | Memory | Timeout | Provisioned concurrency and scaling | Trigger |
|---|---|---|---|---|---|
| Listener | Java 21, ARM64 | 512 MB | 30 s | None | S3 events |
| Ingestion | Java 21, ARM64 | 1024 MB | 120 s | None | SQS, batch of 10 or 1 s |
| Ingestion manager | Java 21, ARM64 | 1024 MB | 30 s | Alias with 5 provisioned, auto scaling 2 to 20 at 50% utilization | Asynchronous call from the ingestion Lambda |
| Preprocessor | Java 21, ARM64 | 1024 MB | 900 s | Same as the ingestion manager | Workflow task |
| Synchronizer | Java 21, ARM64 | 1024 MB | 900 s | Same as the ingestion manager | Workflow task |
| Bucket sync | Java 21, ARM64 | 2048 MB | 900 s | None; reserved concurrency 10 | Weekly schedule, Sync Now, fan-out |

The shared Lambda construct sets 512 MB, 900 s, Java 21 and ARM64 as defaults and creates the provisioned-concurrency alias only when a stack turns scaling on; the manager, preprocessor and synchronizer stacks do.

Prod and beta each have their own federated data source. The Parker side reads the knowledge base id and data source ids from configuration.

## 9. End-to-end flows

Flows for registration, manual upload (the browser side), the status shown in the portal, access control and feature-flag gating are in file 02. This section has the pipeline flows.

### 9.1 Ingestion (S3 event to synced)

**Trigger:** an object is created or removed in the raw bucket, from a pre-signed PUT, from the bucket sync Lambda, or from a delete.

1. **S3 to listener.** The raw bucket sends ObjectCreated and ObjectRemoved notifications to the listener Lambda. Input: the S3 event. Output: an asynchronous invocation.
2. **Listener.** For each S3 record it sends one message (bucket, URL-decoded key, event name, time) to the SQS queue. A send error is rethrown, so S3 retries the asynchronous invoke (twice). The listener has no dead-letter queue, so an event can be lost after those retries. The bucket sync path reuses the same queue.
3. **SQS.** Standard queue. After 3 receives a message goes to the dead-letter queue.
4. **Ingestion Lambda trigger.** Batches of up to 10 messages or 1 second, whichever comes first, with partial batch failure reporting.
5. **Per message** (each message has its own try/catch):
   a. Skip keys under the manifest folder and the ETag map files (these never become documents).
   b. Skip keys that end with the metadata-file suffix. The code logs that the customer metadata file is merged into its document's metadata instead.
   c. Parse the key. If it has the upload folder: the knowledge base id is the prefix, the document row is the file name, source type manual upload. Otherwise the key is knowledge base id, bucket, path: the document row is bucket plus path, source type S3 bucket. Empty file names are skipped. The service id is "federated KB" plus the knowledge base id.
   d. For create events, read the knowledge base row (domain, team, source link) and the document row (or bucket row for synced files) for tags and source link. Add source type and document type. Merge the team's own metadata file last.
   e. Write a tracking row: asset type federated KB, raw key, status fetched, document metadata, batch id.
   f. For manual uploads only, set the upload status in the knowledge base table to success.
   g. Return the asset to the batch result for the manifest (for deletes see 9.2).
6. **After the batch.** If anything is to process or delete, write one manifest to the raw bucket and invoke the ingestion manager asynchronously. One manifest per batch means one workflow run per batch, not per file. The manifest is the contract the ingestion manager already expected. Errors here are logged, not thrown, because the table writes are already committed. Failed message ids go back in the batch response and return to the queue.
7. **Ingestion manager.** Input: the S3-event-shaped JSON that names the manifest key. It validates the event, picks a processing strategy for each record by the asset type (here, the federated KB strategy), retries a retryable exception 3 times with exponential wait (500 ms base), and on exhaustion sends one message per record to its own dead-letter queue. It then starts the workflow with the manifest as input. Output: a workflow run.
8. **Workflow.** Input: the manifest. The preprocessor returns, per asset, the service id, source, processed key and metadata key, plus counts of successful and failed documents. Decision 1 tests whether the list of assets to delete has at least one entry. If yes, the synchronizer runs. If not, decision 2 tests whether the count of successfully processed documents is above zero. Zero ends in a pass state "no documents to sync". Otherwise the synchronizer runs, then the synced end state. A pass state counts as a successful run in Step Functions, so "no documents to sync" is a success. A document that fails preprocessing is counted as failed and left out of the list; it does not stop the other documents in the batch. Both tasks retry only the retryable exception (6 attempts, 5 s, factor 2). Any other error, including Bedrock throttling, goes to fail.
9. **Preprocessor.** For a federated KB asset it copies the file bytes from the raw bucket to the processed bucket with a server-side S3 copy (the first version read files as strings, which broke PDF and DOCX with a malformed-input error; a byte copy handles up to 5 GB in one call), sets the processed key, and writes the document's metadata file next to it.
10. **Synchronizer.**
    a. Reads the bucket and data-source settings from configuration.
    b. Runs deletes first (9.2), then ingests if there are good documents.
    c. Looks up each asset's tracking row and sends federated KB assets to the federated data source, service docs to theirs, everything else to the default one.
    d. Splits into batches of 10.
    e. For each batch, calls Bedrock ingest, then checks status 5 times, 15 s apart (75 s), until no document is starting or in progress.
    f. Indexed documents set both tables to synced. Anything else is written as error. The write to the knowledge base table is wrapped in try/catch and only logged on failure.
    One 900 s run handles about 100 documents. Arithmetic: each batch of 10 waits up to 75 s for status checks, so 900 s allows at most 12 batches, which is 120 documents, before the time for the ingest calls and setup. "About 100" is that bound with a margin; it was not measured separately.
11. **Result.** The portal reads the knowledge base table. Parker can retrieve the document (9.5).

**Failure paths**
- Bedrock throttling or any exception in the ingest call becomes a runtime exception that nothing catches. The task fails, the workflow goes to fail (the exception is not in the retry list), and the documents stay processed. Details in section 16.
- A document still in progress after 75 s is written as error even if Bedrock finishes later.
- If the Bedrock call raises after earlier batches succeeded, those earlier batches keep their synced status and the remaining batches stay processed.
- A metadata file in a format Bedrock cannot parse makes Bedrock reject the whole document. Empty string-list tags are also rejected, with an empty reason; the metadata converter now guards against them.
- If writing the manifest or calling the ingestion manager fails, the rows stay at fetched and there is no retry, because the SQS message was already acknowledged.
- The raw bucket expires objects after 14 days.
- S3 events are at least once and not always in order. Writes are keyed by the S3 URI, so a duplicate overwrites the same document.

```
S3 raw -> listener -> SQS -> ingestion Lambda (batch 10)
   per message: skip manifest / metadata files; read table rows; tracking row = fetched; upload = success
   per batch: write manifest; async invoke ingestion manager
ingestion manager -> workflow
   preprocessor (copy + metadata file) -> decide(delete?) -> decide(docs?) -> synchronizer
   synchronizer -> Bedrock ingest (10) -> check 5 x 15 s
                -> synced | error in tracking table + knowledge base table
```

**Longest a run can take.** The workflow has no execution timeout. Both tasks catch every error into the fail state. A retryable error is retried 6 times with waits of 5, 10, 20, 40 and 80 s (155 s in total), and each attempt can run up to 900 s. Per task that is 6 x 900 s + 155 s = 5,555 s, about 1.5 hours. The preprocessor and the synchronizer together give about 3 hours as the worst case.

### 9.2 Delete

**Trigger:** a user with Can Delete confirms a delete on a source row in the portal, or the bucket sync finds a file gone from a team bucket.

1. Portal: the delete link shows only for manual sources that are not already deleted or pending deletion and whose ingestion status is synced. A confirmation modal appears.
2. The portal calls the update API with the remove-source action.
3. The backend rejects a blank source or the knowledge base row, loads the document row (not found if missing), sets ingestion status "deleting" and upload status "deletion pending", and deletes the object from the raw bucket.
4. S3 sends ObjectRemoved. It follows the same path to the ingestion Lambda (steps 1 to 4 above).
5. For a delete event the ingestion Lambda sets the tracking row to deletion pending (existing fields kept), sets the upload status to deleted for manual sources, reads the stored processed key and adds it to the manifest's assets-to-delete list.
6. The workflow takes the "assets to delete" branch to the synchronizer. The synchronizer deletes first: batches of 10 through Bedrock's delete-documents call, then sets ingestion status "deleted".
7. If the Bedrock delete fails, ingestion status becomes error for each document in the batch. There is no automatic retry, and the document can still be retrieved. On October 28, 2026, 708 documents sat in deletion pending.

Notes: a registered S3 bucket source cannot be deleted from the portal. Deleting a whole knowledge base (the register API with action delete) removes only the table rows. It does not delete S3 objects or Bedrock documents, so already-ingested documents stay.

**Replace:** the same file name writes the same S3 key, so Bedrock overwrites the same document and the version increments.

```
user -> detail page -> update(remove source) -> row: deleting / deletion pending -> S3 deleteObject
S3 ObjectRemoved -> listener -> SQS -> ingestion (deletion pending; upload = deleted) -> manifest assets-to-delete list
-> workflow -> synchronizer -> Bedrock delete documents -> deleted | error
```

### 9.3 S3 bucket integration and sync

**Registration (portal)**
1. The S3 tab (behind a second feature flag) shows setup instructions: a bucket policy for the pipeline's role, and a key policy template for SSE-KMS buckets. It has a bucket region selector. The region is sent with the add-bucket call and stored on the bucket row, and the sync worker reads it to pick an S3 client. The get API does not copy it back to the portal, so the Region column of the sources table always shows a dash.
2. The form calls the update API with the add-S3-bucket action: bucket name, region, description, tags, source link.
3. The backend requires bucket name and description, makes the bucket row, rejects a bucket already registered for that knowledge base, and writes it with sync status active. It does not call S3 or the bucket to test access.
4. The team's side: a bucket policy that grants s3:GetObject and s3:ListBucket to the pipeline's role. If the bucket uses SSE-KMS the team also adds kms:Decrypt for that role in the key policy. The sync Lambda's own role also got kms:Decrypt. Cross-account and cross-region both work. Teams grant the access in their own policy, so they can remove it at any time.

**Weekly sync**
1. An EventBridge schedule runs the bucket sync Lambda on Mondays at 09:00 UTC with no knowledge base id.
2. With no bucket in the event, the Lambda acts as a dispatcher. It lists all bucket rows. For each one with a bucket name it calls itself asynchronously with the knowledge base id, source, bucket name and region. A bad row is logged and counted as skipped without stopping the loop. The result reads "dispatch complete: N dispatched, M skipped".
3. Reserved concurrency of 10 limits how many workers run together. Extra invocations queue.
4. Each worker syncs one bucket (steps below). On success it records sync status active, time and file count. On failure it records status error with the message and rethrows, so Lambda retries, the dead-letter queue and the Errors alarm work.

**Sync Now**
1. A user presses Sync Now on an S3 source row. Any user who can view sees it (it is not limited to Can Delete). The portal shows "Sync initiated. This may take a few minutes."
2. The update API (sync-bucket action) loads the source, checks it is a bucket source, and invokes the sync Lambda asynchronously with that one bucket. It then sets sync status active and clears the error message. If the invoke fails, it returns an internal server error.

**Worker: ETag diff and cross-account copy**
1. Destination prefix: knowledge base id plus bucket name. The ETag map is stored in the ETag-map bucket (moved there from DynamoDB so Bedrock does not index it; it cannot live in the processed bucket either, since Bedrock indexes everything there).
2. List the team bucket with ETags, using an S3 client for the bucket's region (cached per region).
3. Read the last ETag map. Objects with an unchanged ETag go straight into the new map. The rest go on the copy list. The log line reads "N objects listed, M unchanged, K to copy".
4. Copy in batches of 500 on a pool of 32 threads, each as a server-side S3 copy (bytes never pass through the Lambda). An ETag is recorded only after its copy succeeds. After each batch except the last, the ETag map is written as a checkpoint, so a worker that times out resumes where it stopped.
5. Keys in the last map but gone from the bucket: delete the object from the raw bucket. That raises ObjectRemoved events (the delete path, 9.2).
6. Write the final ETag map and return the number of listed objects.
7. Every copied object raises ObjectCreated in the raw bucket, so 9.1 runs for it.

**Overlapping runs.** The Monday run and a Sync Now click (or two clicks) can work on the same bucket together. No lock exists in the recorded design. Both read the same ETag map and may copy the same file twice. A copy to the same raw key overwrites the same object, so the extra copy is harmless work, and the last ETag-map write wins. This behavior follows from the design and was not tested.

**Fan-out history.** The first version looped over all buckets in one run, so one big bucket could starve the rest. In early August 2026, after launch, it changed to one asynchronous invocation per bucket with a concurrency cap, a dead-letter queue and Sev-3 alarms in prod.

**ETag facts.** For a multipart upload the ETag is not the MD5 of the file, but it still changes when content changes. The same content uploaded with a different part size gets a new ETag and is copied again, which is harmless extra work. A lost S3 event is not recovered by the weekly sync, because the ETag map already says "synced". Only a reconciler or a re-upload recovers it. Customer metadata files are copied too and handled by step 5b of 9.1. Repairing already-synced files needs the checkpoint file deleted (deleting from the processed bucket does nothing).

```
EventBridge (Mon 09:00 UTC) -> sync Lambda (dispatcher) -> list bucket rows -> async invoke sync Lambda x N
Portal Sync Now -> update API (sync bucket) -> async invoke sync Lambda (1 bucket)
worker: list team bucket (ETag) -> diff vs ETag map -> server-side copy x K (32 threads, batches of 500, checkpoint)
        -> delete removed -> write ETag map -> update sync status, time, file count
raw bucket events -> 9.1
```

**What protects the sync from deleting too much.** The delete step compares the ETag map saved by the last run with the current listing of the team bucket, and deletes the raw copy of every key that is in the map but missing from the listing. The listing is read before that loop; if the list call fails (for example after a team revokes the grant), the call raises an error and the run stops before the delete step, because S3 does not return an empty page for a failed list. The loop itself has no separate check for an empty listing, so a bucket that really is empty makes the sync delete every raw copy of that bucket. The ETag map is overwritten at the end of each run and also checkpointed every 500 objects. If two runs of the same bucket overlap, the later writer's map wins. A map with missing entries only causes extra copies, which are harmless because the content is the same. It never causes a delete, since a delete needs the key to be in the old map.

### 9.3a Content freshness and onboarding a new content owner

**Freshness rule.** The owning team keeps its content fresh. For a team bucket, the weekly sync (or Sync Now) picks up changes and deletes. Manual uploads stay until the team deletes or replaces them. Nothing else refreshes them.

**Onboarding a new content owner (who does each step)**

| Step | Who | What |
|---|---|---|
| 1 | The owner | Gets the tenant permission Can View (and Can Delete if it will delete) through the owning team's permission group, and is in the feature flag treatment group. The grant is requested through the owning team's permission group; a denied user is sent to the portal platform's access-request page. |
| 2 | The owner | Registers a knowledge base in the portal (team, name, description, domain, team link). |
| 3a | The owner | Manual path: adds sources by uploading files with tags and a source link. |
| 3b | The owner's account team | Bucket path: adds the bucket policy (read and list for the pipeline's role) and, for KMS-encrypted buckets, the key policy (decrypt), then registers the bucket in the portal. |
| 4 | The pipeline | First sync on the next Monday 09:00 UTC or when the owner presses Sync Now. This is the first real check that access works. |
| 5 | The owner | Reads the status column and the sync result on the detail page. |

How many teams set up bucket access without help was not measured.

### 9.4 Direct ingest versus ingestion job

The pipeline uses Bedrock's per-document ingest call, not a data-source ingestion job. A job re-scans the whole data source, and only one job can run per data source at a time. Direct ingest is per document and returns per-document status, which fits an event-driven pipeline. The code has a helper that starts a job, but the synchronizer does not call it.

### 9.5 How Parker retrieves federated documents

**Trigger:** every question that reaches Parker's websocket handler. Retrieval is not a tool the model chooses. For each message the handler loads the conversation history, rewrites the query when the turn is a follow-up (step 0), then calls retrieval once, keeps the top chunks, and only then runs the answer-generation loop, where a tool call can follow. Retrieval runs on every user turn, with either the rewritten query or the raw message. No counter exists for the share of answers that used federated documents; the handler logs the metadata of each retrieved chunk, so a log query over those lines could measure it.

0. Query normalization: runs only for a follow-up turn, meaning the message comes with a conversation id and that conversation already holds more than one message. A small, fast Amazon model receives the incoming message plus the recent conversation history and returns a standalone search query (output: the normalized query that retrieval uses). For a first message, or when no conversation id comes with the message, history and normalization are skipped and the raw message is the search query.
1. Parker calls Bedrock Retrieve on the knowledge base with 10 results and a hybrid search type (vector search matches meaning; keyword search matches exact words, which helps with names, IDs and acronyms).
2. If a retrieval filter is set (key and value, or a bare value with the default key "source type"), it applies an equals metadata filter and does not rerank.
3. Otherwise it reranks with Cohere Rerank 3.5, 10 results, using a selective metadata field. Federated documents carry no value for that field, since the pipeline does not write one. Reranking and the source-type filter never run together.
4. Results are kept only if the score is above 0.41. Chunks whose source type is glossary are multiplied by 1.16 first. Results sort by score and the top 4 are used.
5. Parker reads three attributes from federated metadata: source link (the citation URL; a citation is emitted only when it is present), source type (the filter key) and domain (the citation category).
6. Hierarchical chunking lets small child chunks (300 tokens) match a question precisely while the model receives the larger parent chunk (800 tokens) for context. The trade-off is a longer prompt.
7. All federated documents live in one data source of the shared knowledge base. Filtering by domain and tags is planned, not live.
8. The source-type filter value comes from the client's query context. The only caller found is the "Ask Parker" button on a failed launch task in the launch workflow dashboard, which sets the value "runbooks", so reranking is skipped for those questions. Retrieval asks for 10 chunks and the answer uses the top 4. Their text is joined with spaces and put into the system prompt under one placeholder, together with the asker's alias and the current date. The last 3 turns go in as messages. Output is capped at 1000 tokens by default, with temperature 0.5. If no chunk scores above 0.41, the retrieval returns an empty list and the prompt gets an empty context: the context tag holds an empty string and the prompt has no separate branch for it. Its general rules tell the model to answer briefly, to say that it does not have enough information when the context is not enough, and to define an acronym only when the context defines it.
9. Parker checks the incoming question and the model output with Bedrock Guardrails (guardrail id and version are passed on the model call). The guardrail result can block a message or mask personal data (an anonymize action); it runs on the model call, not on retrieval. When a guardrail blocks or masks, no source cards are sent.
10. A source card (the citation on screen) is built only for a chunk that has a source link. It has the action "external redirect", the resource type "source document", a title from the chunk (default "Relevant Source") and a category from the chunk's domain; cards are de-duplicated by URL.

```
user query -> Parker -> Bedrock Retrieve(hybrid, 10, [filter by source type] or [rerank])
          -> keep score > 0.41 -> top 4 chunks + source link -> Claude answer with citations
```

**Models and tools in the answer path.**

| Step | Model or tool | Purpose |
|---|---|---|
| Query normalization | A small, fast Amazon model | Rewrite the message into a search query |
| Embedding | Amazon Titan Text Embeddings V2 | Vectors for chunks and queries in the knowledge base |
| Reranking | Cohere Rerank 3.5 | Reorder the 10 retrieved chunks |
| Answer | Claude Sonnet 4.6 | Write the answer with the 4 chunks as context |
| Evaluation | A separate critic model | Scores answers in the evaluation gate (see the RAGAS project) |

Parker builds its tool list from a registry of capabilities at request time and runs tool calls in a loop with the retrieved context. The tool modules include a launch-data client and a ticket-query client. Federated documents reach Parker only through retrieval; no tool reads them.

### 9.6 Why one shared knowledge base

1. A Bedrock knowledge base allows only 5 data sources and there are 20 buckets.
2. One search call and one reranker give scores that compare. Querying many knowledge bases and merging adds latency, and scores from different knowledge bases do not compare well.
3. It is one thing to operate. Splitting would make sense only if teams needed hard data isolation.

