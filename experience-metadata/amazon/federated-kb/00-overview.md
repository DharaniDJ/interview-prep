# Federated KB pipeline and self-service portal: overview

Project: Parker Federated KB (event-driven document ingestion pipeline plus Admin Console portal).
Built from: the prep doc `federated-kb-pipeline-portal.md`, the pinned session, memory `projects.md` and dated notes, the local store (CRs, Quip and Chorus docs, package files) and live code read on 2026-12-02 (read-only, mainline unless noted).
Labels: "verified" = read in code or a doc on 2026-12-02. "prep" = taken from the prep doc, not re-read. "inferred" = my reading, not stated in a source. "not found" = looked and did not find it.

## Header

| Field | Value |
|---|---|
| Company / org / team | Amazon, Digital Acceleration (DA) org, ClientX team, product Digital Central (source: prep doc, memory projects.md) |
| Product | Parker, the Digital Central AI assistant (RAG chatbot on an Amazon Bedrock Knowledge Base, launched 2025-09-30 per prep doc). Federated KB lets other teams add their documents to Parker's KB. |
| nvchinta's role (evidence) | Bug-bash tester: bug #6 in Quip 0Vl8AW78xbnN ("sorting based on knowledge base name is not working as expected", Potential Bug, P1, Fixed, found by nvchinta). Approver and reviewer on CR-313242936 (author sindhugi). Owner of the Registry service continuous deployment (CR-253899062), its Hydra tests (CR-253633205) and its alarm rebuild (CR-309931708). The Registry service hosts the KB APIs. Code history shows no federated KB pipeline or portal code authored by nvchinta (not found). Whether nvchinta wrote any federated KB code is still unanswered (prep doc CONFIRM 1). |
| Main authors | vibhuvt (Vaibhav Tyagi): LLD, POC, all pipeline Lambdas, CDK, Smithy model, Registry KB APIs, portal pages, S3 sync. jianyume (Jane Jiang): metadata-file fix CR-309660807. sindhugi: CR-313242936, CR-313830825, CR-314994308, CR-310646237. jainrain: CR-296919939 (Quick Suite read on processed bucket). nitsekar (Nitish Sekar): design reviewer, approved CR-309660807, wrote key design comments. |
| Dates | LLD early March 2026 (Quip lUZ4AWbZuZ1P, meeting notes 03/02 and 03/09). Stub Lambdas merged 2026-03-14. Core pipeline merged 2026-03-18 to 2026-03-26. Delete flow 2026-04-08. Bug bash 2026-04-16. Hydra end-to-end test 2026-04-21. S3 sync Lambda 2026-06-18. Cross-region and Sync Now 2026-07-29. First traffic 2026-07-30 (prep). Fan-out fix 2026-08-05. Metadata fix merged 2026-10-07. Metrics snapshot 2026-10-28. |
| Status | Runs in prod (account 329599655856, us-east-1) and beta (account 148761638044, us-west-2). Throttling fix not shipped as of 2026-10-28 (prep doc). |
| Packages | DigitalCentralDataIngestionJavaLambda (Java 21 Lambdas), DigitalCentralDataIngestionJavaLambdaCDK, DigitalCentralDataIngestionJavaLambdaTests (Hydra), DigitalCentralRegistryService (Coral, Java), DigitalCentralRegistryServiceCDK, DigitalCentralRegistryModel (Smithy), DigitalCentralRegistryTests, DigitalCentralConsoleRegistryWebsite (React/TypeScript), DigitalCentralAppCoreComponents (permissions context, weblab gate), DigitalCentralService (tenant permissions), DigitalCentralGenAIAssistant (+CDK) (Parker). |
| Pipelines | 7437491 DigitalCentralDataIngestionJavaLambda, 7437352 DigitalCentralRegistry, 7437601 DigitalCentralConsoleRegistry (website), 7583510 DigitalCentralGenAIAssistant (all prep doc section 9). |
| Stages and accounts | Beta 148761638044 us-west-2. Prod 329599655856 us-east-1. DNS account 339712883278 and access-control account 058264097602 appear in memory projects.md. Quick Suite account 764946308314 (CR-296919939). |

## 1 What it is

Parker could only answer from two sources: approved app registrations and service documentation. Teams such as Tax, Accounting, Payments and Marketing kept useful documents elsewhere. Federated KB lets a team register a knowledge base in the Admin Console, then upload files or connect an S3 bucket. Each file is copied into one Parker-owned S3 bucket, which is one data source of one Bedrock KB. The pipeline is S3 event, listener Lambda, SQS, FederatedKbIngestion Lambda, manifest, IngestionManager Lambda, Step Functions AssetIngestionWorkflow, DataPreprocessor, DataSynchronizer, Bedrock IngestKnowledgeBaseDocuments, then a status poll. The word "federated" describes team ownership, not the architecture: the LLD says it is "an aggregated/multi-source KB" (verified, Quip lUZ4AWbZuZ1P). Nitish Sekar asked the team not to use "federated" with stakeholders (Quip x6JOAjhY5NOy comment).

## 2 Problem and goals

| Before | After |
|---|---|
| Parker KB had 2 sources. A team that wanted to add content asked the platform team. | Teams register a KB, upload files or connect a bucket, see status and delete, in the portal. |
| Quick Suite Spaces files could not be exported (POC, Quip JXN6ARMbfKbF). | Manual upload exists so Spaces-only teams can contribute (duplicate upload needed). |
| No metadata standard. | domain, teamName, sourceUrl, tags, sourceType, documentType on every document. |

Goals (LLD section 2.1, verified): integrate teams independently, keep team ownership, standardize metadata, expand Parker KB. Phase 1 scope was manual upload first, because Tax and Accounting needed it; S3 buckets came as P1 (LLD appendix and comments).

## 3 Users and use cases

| User | Use |
|---|---|
| Tax and Accounting teams (non-technical) | Manual upload of documents. LLD comment: non-tech teams cannot set up bucket access themselves. |
| Teams with S3 content (EP team named only as an example in the LLD) | Register bucket, add bucket policy, weekly sync or Sync Now. |
| Portal viewer | Read-only view of KBs. |
| Parker end users | Ask questions; answers cite sourceUrl. |
| Parker team | Owns the pipeline, repairs failures, runs the evaluation gate (see the RAGAS project). |

Production data (prep doc, 2026-10-28): 19 KBs, 18 teams, 9 domains, 20 cross-account buckets, 2 manual-upload sources.

## 4 Architecture

| Component | Package | Language | Job |
|---|---|---|---|
| Admin Console KB pages | DigitalCentralConsoleRegistryWebsite | TypeScript, React, Meridian | Dashboard, register form, add sources, KB detail |
| KB APIs RegisterKB, UpdateKB, GetKB, ListKBs | DigitalCentralRegistryService + DigitalCentralRegistryModel | Java (Coral on Lambda), Smithy | CRUD on FederatedKbDatabase, pre-signed URLs, delete, Sync Now |
| FederatedKbDatabase | DigitalCentralRegistryServiceCDK / DigitalCentralDataIngestionJavaLambdaCDK (table owner not re-checked) | DynamoDB | KB, document and bucket records |
| FederatedKbRawBucket | DigitalCentralDataIngestionJavaLambdaCDK `lib/stacks/s3/federatedKbBucketStack.ts` | TypeScript CDK | Landing bucket, 14-day expiry, versioned, CORS PUT |
| FederatedKbS3Listener | DigitalCentralDataIngestionJavaLambda `FederatedKbS3ListenerActivity.java` | Java 21 | S3 event to SQS message |
| SQS FederatedKbIngestion-SQS and DLQ | CDK `federatedKbS3ListenerStack.ts` | CDK | Buffer, 3 receives then DLQ |
| FederatedKbIngestion | `FederatedKbIngestionActivity.java` | Java 21 | Metadata, AssetIngestionDetails row, manifest, invoke IngestionManager |
| IngestionManager | `IngestionManagerActivity.java` | Java 21 | Reads manifest, starts Step Functions |
| AssetIngestionWorkflow | CDK `lib/stacks/workflow/assetIngestionWorkflowStack.ts` | Step Functions | DataPreprocessor, choices, DataSynchronizer |
| DataPreprocessor | `FederatedKbDocumentProcessingStrategy.java` is the federated strategy | Java 21 | Copy document, write metadata file |
| DataSynchronizer | `DataSynchronizerActivity.java`, `BedrockAgentProxy.java` | Java 21 | Bedrock ingest and delete, poll, status write |
| FederatedKbS3Sync | `FederatedKbS3SyncActivity.java`, CDK `federatedKbS3SyncStack.ts` | Java 21 | Weekly and on-demand bucket sync |
| Parker retrieval | DigitalCentralGenAIAssistant `websocket_handler/services/knowledge_base.py` | Python | Retrieve, filter or rerank, threshold |
| Tenant permissions | DigitalCentralAppCoreComponents, DigitalCentralService | TypeScript, Java | Can View, Can Delete |
| Hydra test | DigitalCentralDataIngestionJavaLambdaTests `KbFileUploadIntegrationTest.java` | Java | End-to-end upload test in the pipeline |

```
Admin Console (weblab REGISTER_KB_1384775 / REGISTER_KB_S3_1415732)
  -> RegisterKB / UpdateKB / GetKB / ListKBs (Registry service) -> FederatedKbDatabase
  -> pre-signed PUT -> FederatedKbRawBucket   <- FederatedKbS3Sync (weekly cron, Sync Now) <- team bucket
  -> ObjectCreated / ObjectRemoved -> FederatedKbS3Listener -> SQS -> FederatedKbIngestion (batch 10)
  -> manifest.json + async invoke IngestionManager -> AssetIngestionWorkflow
  -> DataPreprocessor -> Choice(delete?) -> Choice(docs?) -> DataSynchronizer
  -> Bedrock IngestKnowledgeBaseDocuments / DeleteKnowledgeBaseDocuments (federated data source)
  -> KB_SYNCED or ERROR in AssetIngestionDetails and FederatedKbDatabase
  -> Parker: HYBRID retrieve (10) -> filter by sourceType OR Cohere rerank -> score > 0.41
```

## 5 Data model

FederatedKbDatabase (verified in UpdateKBActivity, Smithy model, FederatedKbIngestionActivity, IngestionConstants): partition key `KbId`, sort key `Source`.

| Sort key value | Attributes (verified names) |
|---|---|
| `KB_METADATA` | TeamName, KbName, KbDescription, Domain, SourceUrl, UserAlias, LastUpdatedBy, Version, CreatedAt, UpdatedAt (LLD and Smithy `KnowledgeBaseMetadata`; exact stored names for KbName and KbDescription not read in the DAO) |
| `DOCUMENT#<fileName>` (manual upload) | SourceType=manual_upload, RawBucketS3Path (`<kbId>/manual-upload/<fileName>`), Tags, SourceUrl, UploadStatus (Pending, Success, Deleted, Deletion pending), IngestionStatus (Pending, KB_SYNCED, ERROR, Deleting, Deleted), UploadRequestedAt, UserAlias, LastUpdatedBy, Version (incremented on re-upload), CreatedAt, UpdatedAt |
| `S3_BUCKET#<bucket>` | SourceType=s3_bucket, S3BucketDescription, BucketName, BucketRegion, Tags, SourceUrl, SyncStatus (Active, Error), LastSyncTimestamp, LastSyncFileCount, ErrorMessage |

Example manual-upload record (LLD example, values illustrative): KbId 550e8400-e29b-41d4-a716-446655440000, Source `tax-guidelines-2026.pdf` (shipped form is `DOCUMENT#<file>`), Domain Tax, Tags tax and compliance, UploadStatus Pending.

AssetIngestionDetails (workflow table, verified in FederatedKbIngestionActivity): serviceId `FederatedKB#<kbId>`, source `DOCUMENT#<file>` or `DOCUMENT#<bucket>/<path>`, batchId, assetType FEDERATED_KB, rawDataS3Key, processedDataS3Key, ingestionStatus (FETCHED, DELETION_PENDING, KB_SYNCED, ERROR; PROCESSED appears in prep metrics), documentMetadata.

Bedrock metadata file per document: `<doc>.metadata.json` with `metadataAttributes` (typed values and includeForEmbedding). Attributes written by the pipeline: sourceType, documentType=FEDERATED_KB, domain, teamName, sourceUrl, tags (list), plus customer attributes merged last (CR-309660807).

Domain enum in Smithy (13): Catalog & Pricing, Commerce, Customer Experience, Data & Analytics, Finance Automation, Marketing, Quality Assurance, Royalty & Contracts, Accounting, Tax, Payments, Legal, Other. The bug bash dropdown listed a different set (Tax, Payments, Legal, Accounting, HR, Engineering, Operations, Other), so the list changed after April 2026.

Raw key shapes (verified): manual `<kbId>/manual-upload/<fileName>`; S3 sync `<kbId>/<bucket>/<path>`; manifests `manifests/<batchId>/manifest.json`; ETags `_sync-metadata/<kbId>/<bucket>/.sync-etags.json` in the sync-metadata bucket.

## 6 APIs and contracts

| Operation | Caller | Input | Output | Package and file |
|---|---|---|---|---|
| RegisterKB (POST /registry/register-kb) | Portal register form | action Create, Update or Delete; teamName, knowledgeBaseName, description, domain, sourceUrl | knowledgeBaseId | DigitalCentralRegistryService `activities/RegisterKBActivity.java` (not read in full), Model `operations/registerKb.smithy` |
| UpdateKB (POST /registry/update-kb) | Portal add-sources page, detail page | knowledgeBaseId, action GenerateUploadUrl, RemoveSource, AddS3Bucket or SyncS3Bucket; files, source, bucketName, bucketRegion, s3BucketDescription, tags, sourceUrl; header Amz-Mons-User | uploadUrls (source, uploadUrl, rawBucketS3Path, expiresAt), removedSource | `activities/UpdateKBActivity.java`, `operations/updateKb.smithy` (verified) |
| GetKB (GET /registry/get-kb) | Detail page | kb-id | metadata plus sources with sourceConfig | `activities/GetKBActivity.java` (not read) |
| ListKBs (GET /registry/list-kbs) | Dashboard | none | KB summaries | `activities/ListKBsActivity.java` (not read) |
| ValidateBucketAccess | none today | | | Not found on mainline (see 12). Model commit 5f8f2449 (CR-276562799) says it added it. |
| FederatedKbS3Sync invoke | EventBridge, Registry service (Sync Now), itself (fan-out) | `{kbId, source, bucketName, bucketRegion}` or empty schedule event | string result | `FederatedKbS3SyncActivity.java` (verified) |
| IngestionManager invoke | FederatedKbIngestion | S3Event-shaped JSON naming the manifest key | none | `FederatedKbIngestionActivity.invokeIngestionManager` (verified) |
| Bedrock IngestKnowledgeBaseDocuments, DeleteKnowledgeBaseDocuments, GetKnowledgeBaseDocuments | DataSynchronizer | 10 documents max per call, each with S3 content and S3 metadata location | per-document status | `BedrockAgentProxy.java` (verified) |
| Bedrock Retrieve | Parker | query, numberOfResults 10, filter or reranking | chunks with scores | `knowledge_base.py` (verified) |

Errors seen in code: InvalidInputException (blank KB id, bad file name `[\w.\-]+`, duplicate file names, missing bucketName or description), ResourceNotFoundException, InternalServerException. Pre-signed URL lifetime comes from `Constants.PRESIGNED_URL_EXPIRATION_MINUTES` (value 60 is from the prep doc, constant not opened).

## 7 Config, flags and environments

| Item | Value | Source |
|---|---|---|
| Weblab REGISTER_KB_1384775 | T1 sees `/admin/*` routes, C keeps `/onboard` | constants.ts verified; behavior from bug bash section 12 |
| Weblab REGISTER_KB_S3_1415732 | S3 tab | constants.ts verified |
| Tenant id and operations | tenant "Admin Console", operations "Can View", "Can Delete" | constants.ts verified |
| Allowed file extensions | .txt, .md, .pdf, .doc, .docx, .json, .log | constants.ts verified |
| Lambda env (ingestion) | STAGE, AWS_ACCOUNT_ID, FEDERATED_KB_TABLE_NAME, ASSET_INGESTION_TABLE_NAME, FEDERATED_KB_RAW_BUCKET, FEDERATED_KB_PROCESSED_BUCKET, INGESTION_MANAGER_FUNCTION_NAME | CDK federatedKbIngestionStack.ts verified |
| Lambda env (listener) | STAGE, FEDERATED_KB_INGESTION_QUEUE_URL, AWS_ACCOUNT_ID | CDK verified |
| Lambda env (sync) | STAGE, FEDERATED_KB_TABLE_NAME, FEDERATED_KB_RAW_BUCKET, FEDERATED_KB_SYNC_METADATA_BUCKET, SYNC_CONCURRENCY=32 | CDK verified |
| Static config keys | DataIngestion.FederatedKbRawDataStoreBucket, DataIngestion.FederatedKbProcessedDataStoreBucket, DataIngestion.FederatedKbDataSourceId, DataIngestion.TextKnowledgeBaseDC | IngestionConstants.java verified |
| Bedrock IDs | KB 7WJPS2ECVB, federated data source OEAYFXCNYJ (prod); beta federated data source QP4MJ7U7NV | prep doc, bug bash 13.11 |
| Lambda sizes | Listener 30 s, 512 MB. Ingestion 120 s, 1024 MB, SQS batch 10, window 1 s, partial batch failures on. Sync 15 min, 2048 MB, reserved concurrency 10, async retries 2, max event age 6 h, DLQ 14 days | CDK verified |
| SQS | `FederatedKbIngestion-SQS-<stage>`, visibility 720 s, retention 14 days, KMS managed, maxReceiveCount 3 to `FederatedKbIngestion-DLQ-<stage>` | CDK verified |
| Buckets | raw `federated-kb-raw-store-<account>-<region>-<stage>` (SSE-S3, versioned, 14-day expiry, CORS PUT), processed `federated-kb-processed-store-...` (SSE-S3, versioned), sync-metadata bucket (SSE-S3) | CDK verified |
| Sync schedule | EventBridge, every Monday 09:00 UTC | CDK comment verified; cron string from prep |
| Step Functions retry | RetryableLambdaException, 6 attempts, 5 s, backoff 2; any other error goes to FAIL | CDK verified |
| Bedrock call limits | 10 documents per call; poll 5 attempts x 15 s | IngestionConstants verified |
| Parker retrieval | numberOfResults 10 (env NO_OF_CHUNKS_RETRIEVED), KB_SEARCH_TYPE HYBRID, threshold 0.41, reranker `cohere.rerank-v3-5:0`, NO_OF_CHUNKS_USED 4, glossary boost 1.16 | config.py verified |

## 8 Metrics and numbers

All from prep doc section 6 (AWS read-only on 2026-10-28, prod account 329599655856) unless stated. I did not re-read AWS.

| Number | Meaning | Source | Date |
|---|---|---|---|
| 19 KBs, 18 teams, 9 domains | Registered KBs | DynamoDB KB_METADATA | 2026-10-28 |
| 20 buckets, 18 of 19 KBs have one, 2 manual sources | S3 integration is the main path | DynamoDB | 2026-10-28 |
| ~58K scanned docs vs 273 and 496 | Federated share of the corpus (scanned, not proven indexed) | Bedrock job stats | last full job |
| 111,819 tracked rows; 112,426 listed objects | Different counts, name which one | DynamoDB, logs | 2026-10-28 |
| 100,731 of 112,426 files from one bucket | Volume skew (~90%) | sync logs | window to 2026-10-28 |
| 358,906 S3 events sent = received = deleted; oldest message 18 s; DLQ 0 | Front half held up | AWS/SQS | 2026-02-01 to 2026-10-28 |
| 130,612 events on 2026-08-03; ~82% on Aug 3 and Oct 9 | Bursty traffic | SQS daily sums | Aug, Oct |
| 99.0 to 99.7% skipped, 459 to 2,993 copied on normal Mondays | ETag diff | Logs Insights | Jul to Oct |
| 189,775 objects re-copied | Repair re-sync | Logs Insights | 2026-10-09 |
| DataSynchronizer errors 31,537 of 39,747 (79.3%) | Bedrock ThrottlingException, quota 10 concurrent calls | AWS/Lambda, logs | 2026-07-30 to 2026-10-28 |
| Errors on 3 days: 11,275 (Aug 3), 14,682 (Oct 9), 2,068 (Oct 19) | ~89% of errors | AWS/Lambda | same |
| Workflow success 99.97% (15,566 runs) before, 39.5% after (78.5% without 3 bulk days) | AssetIngestionWorkflow | AWS/States | Feb-Jul, Jul 30-Oct 28 |
| 5 manual full ingestion jobs | aws-cli by a person | CloudTrail | Aug 17, Oct 9 |
| 21,689 of 56,594 failed (~38%) | Metadata-file bug | Bedrock job HHCYEL1KGQ; Chorus k2rT1i6F8S7B | 2026-08-17 |
| 50,546 orphan `.metadata.json.metadata.json` files; ~22,050 invalid-shape files | Side effects | Chorus k2rT1i6F8S7B | Oct 2026 |
| 16,469 IN_PROGRESS at poll cutoff, 40,536 INDEXED, 132 FAILED | 75 s window too short | Logs Insights | last 120 days |
| 90% PROCESSED, 9% KB_SYNCED | Status lag | DynamoDB | 2026-10-28 |
| 14,509 ConditionalCheckFailedException | Status write failures | Logs Insights | window |
| 708 DELETION_PENDING | Stuck deletes | DynamoDB | 2026-10-28 |
| Bug bash: 31 rows, 10 distinct reporters; counted from the table: 14 P0, 13 P1, 4 N/A priority | Pre-launch testing | Quip 0Vl8AW78xbnN (my count 2026-12-02) | 2026-04-16 |
| Hydra and tests: 538 tests (CR-309660807), 555 (CR-313242936), 556 (CR-313830825, CR-314994308) | Unit test counts per CR | store CRs | Oct 2026 |
| 4,829 files down to 1,036 deployed | Doc deploy filter | CR-313830825 | 2026-10-21 |
| 58 prod documents failed on empty tags | STRING_LIST bug | CR-314994308 | 2026-10-19 refresh |
| Estimate 50 dev-days incl. 10 buffer | LLD task table | Quip lUZ4AWbZuZ1P | March 2026 |
| ~$60 per week for 30 KBs (estimate, not measured) | Evaluation plan cost | Quip fhrNAUV6PIPH (prep) | July 2026 |

Not safe to claim (prep doc section 6): "zero intervention", "112K indexed", "1.7 s ingestion latency", Parker helpfulness gains, 143K responses.

## 9 Testing, rollout and operations

| Area | Fact | Source |
|---|---|---|
| Unit tests | Per activity; JaCoCo 90% minimum in the Registry service; 100% coverage rule in the Lambda package README | AGENTS.md and README (store packages) |
| Hydra | `KbFileUploadIntegrationTest` in DigitalCentralDataIngestionJavaLambdaTests, added 2026-04-21 (vibhuvt), approval step "End to End Hydra Test" | store package files, CDK commits 4e450020, 4935c65a |
| Cloud Cover | Lambda package onboarded 2026-06-12 (CR-281390242, himasagt) | commit log |
| Bug bash | 2026-04-16, 13 sections of test cases, override for REGISTER_KB_1384775 via the NeoWeblab extension | Quip 0Vl8AW78xbnN |
| Rollout | Weblab T1 and C; turning the weblab off hides the UI (prep doc). Pipeline touches only the federated data source. | prep doc |
| Alarms (sync) | `FederatedKbS3Sync-DlqNotEmpty-<stage>` and `FederatedKbS3Sync-Errors-<stage>`, SEV3 tickets in prod only | CDK verified |
| Alarms (ingestion) | DLQ and Lambda-error alarms rebuilt in CR-313830825 (QueueName dimension, Errors alarm, SEV3 prod only, Failures threshold 5 to 3, latency 30 s) | store CR |
| No alarm | DataSynchronizer errors and workflow failures had none as of 2026-10-28 | prep doc `describe-alarms` |
| Registry alarms | P90 TotalTime above 300 ms and fault rate above 0.2%, SEV3 (nvchinta, CR-309931708) | store CR |
| Rollback | No automatic rollback. Evaluation is an audit that notifies the team (Quip fhrNAUV6PIPH meeting notes 07/23). | Quip |
| Repair runbook | Deploy fix, clear sync checkpoint for the KB, re-run sync, run Bedrock ingestion, delete orphans. Canary of 10 documents on 2026-10-09. | Chorus k2rT1i6F8S7B |

## 10 Incidents, bugs and fixes

| Date | What broke | Cause | Fix CR | Who |
|---|---|---|---|---|
| 2026-04 (bug bash) | Edit left KB fields blank; KB unopenable | No validation on edit | Edit removed from phase 1 | vibhuvt (bug-bash reply) |
| 2026-04 | PDF and DOCX ingestion MalformedInputException | Files read as strings | Switched to S3 copyObject (`FederatedKbDocumentProcessingStrategy`); CR number not found | vibhuvt (prep doc Q35, bug bash test 10.5) |
| 2026-08-03 onward | Bedrock sync step failed in 79.3% of runs | ThrottlingException not retried; quota 10 concurrent | Not shipped | proposed in prep doc |
| 2026-08 (before 08-05) | One large bucket starved the others; errors swallowed | Serial loop in one 900 s run; sync returned a string | CR-294857363 | vibhuvt |
| 2026-08-17 | 21,689 of 56,594 documents rejected | Customer `.metadata.json` processed as a document; race on the same key | CR-309660807 (merged 2026-10-07) | jianyume |
| 2026-10-09 | Repair re-sync, 189,775 objects re-copied | Fix for the above needed a checkpoint reset | Procedure in Chorus k2rT1i6F8S7B | jianyume (author of doc); person-run jobs per CloudTrail |
| 2026-10-12 | Weekly DataRefresh failed in prod and beta; failure writes lost | Hard-coded us-west-2 schedule ARN; missing sqs:SendMessage; wrong JSON case in beta | CR-313242936 (merged 2026-10-15) | sindhugi (nvchinta approved) |
| 2026-10-19 | 58 prod documents failed with empty status reason | STRING_LIST tags attribute with empty list | CR-314994308 (merged 2026-10-21) | sindhugi |
| by 2026-10-20 | DLQ and Failures alarms never had data; IngestionManager DLQ sends dropped (30 beta, 6 prod in 14 days); retry waits of 4 ms and 8 ms; doc deploy copied 4,829 files incl. a manifest | Wrong alarm dimensions; no AspectJ weave; Joda DateTime serialization; ms vs s multiplier | CR-313830825 (merged 2026-10-21) | sindhugi |
| ongoing | 16,469 documents marked ERROR at 75 s poll cutoff | Poll window of 5 x 15 s | Not shipped; Wait loop proposed | prep doc |

## 11 Decisions and trade-offs

| Decision | Chose | Rejected | Why | Source |
|---|---|---|---|---|
| Content source | Manual upload first, S3 later | Quick Suite Spaces | Spaces has no export API; Tax and Accounting needed upload | Quip JXN6ARMbfKbF, lUZ4AWbZuZ1P |
| KB shape | One aggregated KB, one federated data source | One KB per team; query N KBs | Bedrock allows 5 data sources; one ranking scale | LLD, prep doc |
| New intake Lambda | FederatedKbIngestion | Extend DataConnector | Single responsibility, blast radius | LLD section 5 |
| Workflow | Reuse AssetIngestionWorkflow | New workflow | Saves weeks | prep doc |
| Upload | Pre-signed PUT, async | Base64 through API | Payload limit; March 02 meeting note | LLD |
| Upload mode | Async | Sync | Latency on large files; aligned in 03/09 meeting | LLD comments 17 and 18 |
| Intake event path | S3 to Listener Lambda to SQS | S3 direct to SQS | Clean message, reused by sync | prep doc |
| Bedrock API | IngestKnowledgeBaseDocuments per document | StartIngestionJob | Per-document status, no one-job lock | prep doc; code uses it |
| DDB design | One table, prefixed sort key | Many tables | Nitish Sekar comments 11 and 12 | LLD comments |
| Access | Tenant Can View and Can Delete | Per-KB roles, FederatedKBPortal bindle | Shelf life unknown; anyone uploads, only admins delete (Nitish Sekar) | Quip x6JOAjhY5NOy comments |
| Upload API | Reuse UpdateKB with GenerateUploadUrl | Separate create-presigned-url API | UpdateKB also writes DDB and deletes (Vaibhav Tyagi reply) | Quip x6JOAjhY5NOy comment 3 |
| Allowed formats | PDF, TXT, MD, DOC, DOCX, JSON, LOG | XML, CSV, WebP | Parsed badly; Nitish Sekar: textual content only | bug bash bug 9, LLD comment 2 |
| Sync | ETag diff, one invoke per bucket | Serial loop | Starvation, no retries | CR-294857363 |
| ETag store | Separate sync-metadata bucket | DynamoDB, processed bucket | Bedrock indexes everything in processed | CR-284961185, CDK |
| Evaluation | Audit and notify | Automatic rollback | Teams own quality | Quip fhrNAUV6PIPH meeting 07/23 |
| Sync cadence | Weekly | Daily | Evaluation LLM cost | Quip fhrNAUV6PIPH 3.2 |
| Customer metadata | Skip the file as a document and merge attributes | Trust it as is | Race and Bedrock rejection | CR-309660807 |

## 12 Known gaps and limits

| Gap | Evidence |
|---|---|
| Throttling not retried, no concurrency cap on the Bedrock step | `DataSynchronizerActivity.ingestDocuments` calls ingest then poll with no catch for ingest; workflow retries only RetryableLambdaException (CDK verified) |
| 75 s poll window | `IngestionConstants` POLL_ATTEMPT 5, POLL_INTERVAL 15; non-INDEXED documents written as ERROR (verified) |
| No per-KB authorization on the server | `UpdateKBActivity` takes the alias from a header and checks nothing else (verified) |
| ValidateBucketAccess not on mainline | Model service lists only 4 KB operations; Registry activities folder has no such file; website API list has no such route (all read 2026-12-02). The prep doc and session list it as an API. Treat as not shipped or removed. |
| Registering a bucket does not prove ownership or access | `handleAddS3Bucket` stores the record with SyncStatus ACTIVE and no S3 call (verified) |
| Listener has no DLQ on failure | Listener throws; no destination in the CDK stack I read (verified; prep doc agrees) |
| No upload size limit; disclaimer is text only | LLD comment 18; AddSourcesForm.tsx |
| S3 sources cannot be deleted from the portal | SourcesTable `isDeleteDisabled` includes `isS3Source` (verified) |
| Failed PUT is silent | `fetch` result is not checked; only the 2-minute stale rule catches it (verified) |
| Raw bucket expires files after 14 days | CDK verified |
| Reranker field capabilityName not set on federated documents | `buildDocumentMetadata` writes sourceType, documentType, domain, teamName, sourceUrl, tags only (inferred effect on reranking) |
| Status write for synced-bucket documents | The upload-status update runs only for manual uploads; the DataSynchronizer status update targets `source` which for bucket files is `DOCUMENT#<bucket>/<path>` (inferred: no such row, which may explain part of the 14,509 conditional failures; DAO not read) |

## 13 Who did what

| Alias | Area | Evidence |
|---|---|---|
| vibhuvt | LLD, POC, listener, ingestion, IngestionManager, sync, CDK, Smithy model, Registry KB APIs, portal pages | LLD task table (owner of every row), commit logs, CR-294857363 |
| jianyume | Metadata-file bug fix and analysis doc; bug-bash tester | CR-309660807, Chorus k2rT1i6F8S7B |
| sindhugi | DataRefresh, alarms, empty-tags fixes; Parker Sonnet 4.6 | CR-313242936, CR-313830825, CR-314994308, CR-310646237 |
| jainrain | Quick Suite read access on processed bucket | CR-296919939 |
| nitsekar | Design review, approvals, bug-bash reporter | LLD and UI-flow comments, CR-309660807 approval |
| jinzhaof, dbalam | Reviewers (CR-294857363, CR-296919939, CR-313830825), bug-bash reporters | CR headers |
| nvchinta | Bug-bash reporter (bug 6), approver of CR-313242936, Registry service CD, Hydra tests, alarms | Quip 0Vl8AW78xbnN, CR-313242936, CR-253899062, CR-253633205, CR-309931708 |
| Hesham (first name only in docs) | Product decisions on priorities | LLD comments |

## 14 Timeline

| Date | Event | Source |
|---|---|---|
| 2026-03-02 | Meeting: use pre-signed URLs, add sequence diagrams | LLD meeting notes |
| 2026-03-09 | Meeting: async vs sync upload to product | LLD meeting notes |
| 2026-03-10 | Smithy model for KB APIs (48287171) | Model commit log |
| 2026-03-12 to 2026-03-20 | Stub KB activities, DAO, APIs (CR-259879325, CR-260707593) | Registry commit log |
| 2026-03-14 | Stub Listener and Ingestion Lambdas (CR-260148471) | DICJL log |
| 2026-03-18 | Listener and Ingestion implemented (CR-261193330) | DICJL log |
| 2026-03-24 / 03-26 | Metadata building (CR-262564807); IngestionManager, DataSync, DataPreprocessor routing (CR-262832615) | DICJL log |
| 2026-03-25 | CORS PUT on raw bucket (2fb871c6) | CDK log |
| 2026-04-07 | KB portal pages (88da672c) | Website log |
| 2026-04-08 | Delete flow, ObjectRemoved (CR-265809604, CR-265783796) | logs |
| 2026-04-16 | Bug bash | Quip 0Vl8AW78xbnN |
| 2026-04-21 | Hydra KB upload test | CDK and Tests logs |
| 2026-05-22 | S3 bucket registration in UpdateKB (CR-276562799) | Registry log |
| 2026-06-12 | Cloud Cover onboarding (CR-281390242) | DICJL log |
| 2026-06-18 | S3 sync Lambda, ETag diff via DDB (CR-282980492) and cron stack (04948809) | logs |
| 2026-06-19 to 06-23 | Bucket-sync key pattern in ingestion (CR-283313982, CR-284171654) | DICJL log |
| 2026-06-22 | S3 registration UI (9efecced) | Website log |
| 2026-06-26 | ETags moved to a sync-metadata bucket (CR-284961185) | DICJL log |
| 2026-07-16 | First RegisterKB in prod | prep doc |
| 2026-07-23 | Alignment meeting on federation and evaluation | Quip fhrNAUV6PIPH |
| 2026-07-29 | Cross-region sync, Sync Now (CR-292848123, CR-292847427) | logs |
| 2026-07-30 | First production traffic | prep doc |
| 2026-08-03 | 130,612 S3 events in one day | prep doc |
| 2026-08-05 | Fan-out sync merged (CR-294857363) | store CR |
| 2026-08-13 | Quick Suite read on processed bucket (CR-296919939) | store CR |
| 2026-08-17 | Full ingestion job fails 21,689 of 56,594 | Chorus k2rT1i6F8S7B |
| 2026-10-01 | Metadata fix commit; merged 2026-10-07 | CR-309660807 |
| 2026-10-09 | Prod canary and repair | Chorus k2rT1i6F8S7B |
| 2026-10-15, 10-21 | DataRefresh fix; alarms and empty-tags fixes merged | store CRs |
| 2026-10-28 | Prod metrics snapshot; prep doc written | prep doc |
| 2026-11-02 | Prep doc finalised after 4 critic rounds | memory history |
| 2026-11-04, 11-05 | Resume bullets written | memory history |

## 15 Glossary

| Term | Meaning |
|---|---|
| Parker | Digital Central AI assistant |
| KB | Bedrock Knowledge Base; also a team's registered KB in the portal |
| Federated KB | Team-owned content copied into one shared KB |
| Raw bucket, processed bucket | Landing bucket and the bucket Bedrock indexes |
| Manifest | `manifest.json` listing documents to process and delete for one batch |
| AssetIngestionDetails | Workflow tracking table |
| FederatedKbDatabase | Portal and metadata table |
| Sync Now | Portal link that starts a bucket sync on demand |
| ETag diff | Copy only files whose S3 ETag changed since the last sync |
| Weblab | Amazon feature-flag experiment (T1 treatment, C control) |
| Tenant permission | Per-app action such as "Can Delete" granted through a bindle |
| Hydra | Amazon integration-test platform used as a pipeline step |
| Cloud Cover | Runtime coverage capture used in the Lambda package |
| Sev3 | Ticket severity cut by the alarms |
| Kendra shape | Metadata format `{"Attributes": {...}}` that Bedrock rejects |

## 16 Source map

| Section | CRs | Docs | Packages | Session |
|---|---|---|---|---|
| Header, 1 to 3 | CR-253899062, CR-253633205, CR-309931708, CR-313242936 | Quip lUZ4AWbZuZ1P, x6JOAjhY5NOy, JXN6ARMbfKbF, 0Vl8AW78xbnN, fhrNAUV6PIPH | all in header | federated-kb.md |
| 4 to 7 | CR-294857363, CR-309660807, CR-296919939 | LLD, UI flow | DataIngestionJavaLambda, CDK, RegistryService, Model, ConsoleRegistryWebsite, GenAIAssistant (code read 2026-12-02) | federated-kb.md |
| 8 | CR-309660807, CR-313830825, CR-314994308 | Chorus k2rT1i6F8S7B, bug bash | | federated-kb.md section 3 |
| 9 to 12 | CR-294857363, CR-313242936, CR-313830825, CR-314994308, CR-309660807 | Chorus k2rT1i6F8S7B, bug bash | CDK stacks, activities | |
| 13, 14 | commit logs for CR-259879325 to CR-292848123 | LLD task table | | memory history 2026-11-02, 2026-11-04, 2026-11-05 |
| Other docs linked but not read in full | | Quip MvvxAf7PooY4 (pipeline LLD), BPe4Ay4coRg1 (access control LLD), Chorus kVxsIIksCELR (backend authorization) | | |
