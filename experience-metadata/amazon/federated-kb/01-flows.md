# Federated KB: end-to-end flows

All code was read read-only on 2026-12-02 on branch mainline unless a flow says otherwise. Paths in the Lambda package are shortened: `LAMBDA` = `src/main/java/com/amazon/digitalcentraldataingestionjavalambda/lambda`. `REG` = `src/main/java/com/amazon/digitalcentralregistry` in DigitalCentralRegistryService. `WEB` = `src` in DigitalCentralConsoleRegistryWebsite.
CR numbers come from commit messages (live commit logs) or the store CR files. Dates are commit dates (UTC).

Flow index: F1 KB registration. F2 manual upload. F3 ingestion pipeline. F4 delete. F5 S3 bucket integration (registration, weekly sync, Sync Now, ETag diff, cross-account, KMS). F6 status in the portal. F7 access control. F8 weblab gating and routes. F9 how Parker retrieves federated documents.

---

## F1 KB registration

**Trigger:** a user with "Admin Console: Can View" opens the Register New KB page and submits the form.

**Components:** `WEB/components/admin-console/register-kb/RegisterKbForm.tsx` (not read in full), `WEB/api/DigitalCentralRegistryFacade.ts`, route `/api/registry/register-kb`, `REG/activities/RegisterKBActivity.java`, `FederatedKbDao`, table FederatedKbDatabase.

**Steps**
1. Browser opens `/admin/home/knowledge-base/register-kb` (route in `WEB/components/routes.tsx`, needs weblab REGISTER_KB_1384775 = T1 and tenant permission Can View on "Admin Console"). Built by portal commit 88da672c (2026-04-07, vibhuvt) and dfceec3b (2026-03-25, dashboard and weblab route filtering).
2. The form collects team name, KB name, domain (dropdown), description and team reference link (sourceUrl). Client rules in the Website log: letters-only checks on team and KB names, duplicate KB name check, whitespace check, Create button disabled until valid (commit 4995898a, ba0b32f3, bug bash bug 22).
3. The Facade posts `RegisterKBRequest` to `/api/registry/register-kb` with action Create.
4. `RegisterKBActivity.registerKB` routes by action: DELETE, UPDATE or else create. Create calls `validateRequiredFields`: teamName, knowledgeBaseName, knowledgeBaseDescription, domain and sourceUrl must be present, else `InvalidInputException` (server-side check added by CR-269541747, 2026-04-23).
5. `handleCreate` makes `kbId = UUID.randomUUID()` and writes one record with sort key `KB_METADATA` (TeamName, KnowledgeBaseName, Description, Domain, SourceUrl, UserAlias, LastUpdatedBy, Version "1", CreatedAt, UpdatedAt as yyyy-MM-dd, per CR-263138720). Returns knowledgeBaseId and action Created.
6. The UI then navigates to the Add Sources page with the kb id (bug bash test 3.3).

**Update and delete:** UPDATE needs a KB id, loads `KB_METADATA`, replaces fields and increments Version. In the UI, Edit was removed from phase 1 after the bug bash (bugs 12, 13, 18, 19, 24 replies). DELETE calls `federatedKbDao.deleteAllRecords(kbId)` only. No S3 delete and no Bedrock delete happen in this code (verified). Documents already ingested are not removed by KB delete (gap).

**Failure paths:** blank field gives `InvalidInputException` (toast in UI); unknown KB id on update or delete gives `ResourceNotFoundException`; anything else becomes `InternalServerException("Failed to register knowledge base")`. Metrics RegisterKB success, failure, latency (CR-269570851).

**Sequence**
```
User -> Website form -> Registry RegisterKB(Create) -> validate -> FederatedKbDatabase.put(KbId, KB_METADATA)
     <- knowledgeBaseId <- navigate to Add Sources
```
Verified in code: DigitalCentralRegistryService mainline `REG/activities/RegisterKBActivity.java`, DigitalCentralConsoleRegistryWebsite mainline `WEB/components/routes.tsx`, read 2026-12-02. Not verified: `RegisterKbForm.tsx` field rules (taken from commit messages and bug bash).

---

## F2 Manual upload

**Trigger:** user selects files on the Add Sources page and clicks Upload Files.

**Components:** `WEB/components/admin-console/add-sources/AddSourcesForm.tsx`, `FileEntriesList`, `REG/activities/UpdateKBActivity.java` (action GenerateUploadUrl), S3Presigner, FederatedKbRawBucket, FederatedKbDatabase.

**Steps**
1. The page shows a red disclaimer: do not upload sensitive or confidential information (AddSourcesForm.tsx, verified).
2. Client checks: file name characters A-Z, a-z, 0-9, `_`, `.`, `-`; allowed extensions `.txt .md .pdf .doc .docx .json .log` (`WEB/constants.ts`); same-name files in one request rejected (bug bash 4.4 to 4.6; Website commits ba0b32f3 and 4995898a, 2026-04-23 and 2026-04-28; XML, CSV and WebP removed after bug 9).
3. `onSubmit` builds `files: [{fileName, sourceUrl?, tags?}]` (tags split on commas) and calls `updateKB` with action `GENERATE_UPLOAD_URL` once for all files.
4. `UpdateKBActivity.updateKB` checks the KB id is not blank and that `KB_METADATA` exists (`validateKbExists`).
5. `handleGenerateUploadUrl` loops over files: rejects blank names, names not matching `[\w.\-]+`, and duplicates in the same request. For each file it sets `source = "DOCUMENT#" + fileName` and `s3Key = kbId + "/manual-upload/" + fileName`.
6. If a record already exists for that source: sets UploadStatus Pending, IngestionStatus "Pending", Version + 1, LastUpdatedBy, Tags, SourceUrl, UpdatedAt, UploadRequestedAt = now, and saves. If not: creates a new record with those fields and Version "1". The row exists before the URL is returned.
7. It presigns a PUT for the raw bucket and key (`S3Presigner.presignPutObject`, lifetime `PRESIGNED_URL_EXPIRATION_MINUTES`; 60 minutes per prep doc, constant not opened). The response carries `uploadUrls[{source, uploadUrl, rawBucketS3Path, expiresAt}]`.
8. The browser `fetch(uploadUrl, {method: "PUT", body: file})` for each entry and awaits `Promise.all`. A thrown error is logged only; `response.ok` is not checked (verified). Then it navigates to the KB detail page.
9. The PUT lands in the raw bucket. CORS allows PUT from the configured origins (CR-built commit 2fb871c6, 2026-03-25). The S3 ObjectCreated event starts F3.
10. After F3 step 6 the Upload Status becomes Success and Ingestion Status later becomes KB_SYNCED (F6).

**Edge cases:** re-uploading the same file name overwrites the file and metadata and increments Version (bug bash 10.4; UI helper text on the detail page says the same). Closing the tab mid-upload leaves Pending, which the UI shows as "Upload Failed" after 2 minutes (F6). No size limit and no file-count cap (LLD comments 17, 18).

**Sequence**
```
Browser -> Registry UpdateKB(GenerateUploadUrl, files[]) -> put DOCUMENT# rows (Pending) -> presign PUT x N
Browser <- uploadUrls
Browser -> S3 raw bucket  PUT <kbId>/manual-upload/<file>   (awaited with Promise.all)
Browser -> navigate to detail page
S3 raw bucket -> ObjectCreated -> F3
```
Built by: LLD CR task rows (UpdateKB), commit f10a826e "Implementing Federated Kb's API's" (CR-260707593, 2026-03-20), CR-262353196 (sourceUrl), CR-262856466 (ingestionStatus field).
Verified in code: DigitalCentralRegistryService mainline `REG/activities/UpdateKBActivity.java`, DigitalCentralConsoleRegistryWebsite mainline `WEB/components/admin-console/add-sources/AddSourcesForm.tsx` and `WEB/constants.ts`, read 2026-12-02.

---

## F3 Ingestion pipeline (S3 event to KB_SYNCED)

**Trigger:** an object is created or removed in the FederatedKbRawBucket (from a pre-signed PUT, from the sync Lambda, or from a delete).

**Components:** FederatedKbS3Listener, SQS queue and DLQ, FederatedKbIngestion, IngestionManager, Step Functions AssetIngestionWorkflow, DataPreprocessor, DataSynchronizer, Bedrock.

**Steps**
1. **S3 to Listener.** `federatedKbBucketStack.ts` registers ObjectCreated and ObjectRemoved notifications to the Listener Lambda (verified). Built by CR-260148471 (stub, 2026-03-14) and CR-261193330 (implementation, committed 2026-03-18).
2. **Listener.** `LAMBDA/activity/FederatedKbS3ListenerActivity.java`: for each S3 record it sends `{bucket, key (URL-decoded), eventName, eventTime}` to the SQS queue URL in env `FEDERATED_KB_INGESTION_QUEUE_URL`. Any send error is rethrown, so S3 retries the async invoke. Timeout 30 s, 512 MB. No DLQ on the listener.
3. **SQS.** `FederatedKbIngestion-SQS-<stage>`: visibility 720 s, 14-day retention, KMS managed. `maxReceiveCount` 3 then `FederatedKbIngestion-DLQ-<stage>` (CDK `federatedKbS3ListenerStack.ts`).
4. **FederatedKbIngestion trigger.** SQS event source with batch size 10, batching window 1 s, `reportBatchItemFailures` true (CDK `federatedKbIngestionStack.ts`). Lambda: 120 s, 1024 MB.
5. **Per message** (`LAMBDA/activity/FederatedKbIngestionActivity.java`, `processMessage`):
   a. Skip keys that start with `manifests/` or end with `.sync-etags.json`.
   b. Skip keys ending `.metadata.json` and log "Skipping customer metadata file, merged into its document's metadata instead" (CR-309660807, merged 2026-10-07).
   c. Parse the key. If it contains `/manual-upload/`: kbId is the prefix, source `DOCUMENT#<file>`, sourceType manual_upload. Otherwise `<kbId>/<bucket>/<path>`: source `DOCUMENT#<bucket>/<path>`, sourceType s3_bucket (CR-283313982, CR-284171654, June 2026). Empty file names are skipped. serviceId is `FederatedKB#<kbId>`.
   d. For create events, `buildDocumentMetadata` reads `KB_METADATA` (domain, teamName, sourceUrl) and the `DOCUMENT#` record (or `S3_BUCKET#<bucket>` record for synced files) for sourceUrl (file level first, KB level fallback) and tags. It adds sourceType and documentType `FEDERATED_KB`, then merges the customer's `<key>.metadata.json` from the raw bucket last (customer keys win).
   e. Saves an `AssetIngestionDetails` row: assetType FEDERATED_KB, rawDataS3Key, status FETCHED, documentMetadata, batchId.
   f. For manual uploads only, updates FederatedKbDatabase UploadStatus to Success.
   g. Returns a `FetchedAssetMetadata` for the manifest (for deletes see F4).
6. **After the batch.** If anything is to process or delete, it writes `manifests/<batchId>/manifest.json` (FetchSummaryManifest: assetsToProcess, assetsToDelete, counts) to the raw bucket, then invokes `IngestionManager` asynchronously (`InvocationType.EVENT`) with an S3Event-shaped JSON naming the manifest key. Errors here are logged, not thrown, so the batch response is not failed (DDB side effects already committed). Failed messages return in `SQSBatchResponse` and retry; after 3 receives they go to the DLQ.
7. **IngestionManager.** `LAMBDA/activity/IngestionManagerActivity.java`: validates the event, finds a `FileProcessingStrategy` for each record through `FileProcessingStrategyFactory` (factory and manifest strategy not read), retries `RetryableLambdaException` 3 times with exponential wait 500 ms base (fixed by CR-313830825), and on exhaustion sends one `{bucket, key, eventName, eventTime}` message per record to its DLQ. It starts the workflow named in static config `DataIngestion.AssetIngestionWorkflow` (start call not read, inferred from the README and class name).
8. **Step Functions AssetIngestionWorkflow** (`assetIngestionWorkflowStack.ts`, verified): `DataPreprocessorTask` then `CheckAssetsToDelete` (is `$.Payload.assetsToDelete[0]` present?) then, if not, `CheckDocumentsCount` (`successfulDocumentsCount` > 0?). Delete present goes to `DataSynchronizerTask`. No documents ends in Pass state `NO_DOCUMENTS_TO_SYNC`. `DataSynchronizerTask` then `SYNCED`. Both tasks retry only `RetryableLambdaException`: 6 attempts, 5 s, backoff 2. Any error goes to `FAIL`. Standard workflow.
9. **DataPreprocessor** runs the processing strategy for the asset type. For FEDERATED_KB it is `LAMBDA/strategy/processing/FederatedKbDocumentProcessingStrategy.java`: `s3Proxy.copyObject(raw, key, processedBucket, sameKey)`, sets `processedDataS3Key`, writes the metadata file `<key>.metadata.json` through `storeMetadata`, and returns `ProcessedDataDetails{serviceId, source, documentS3Key, metadataS3Key}`. Strategy choice by AssetType is inferred (class Javadoc and CR-262832615 "consistent AssetType check"); `DataPreprocessorActivity.java` was not read.
10. **DataSynchronizer** (`LAMBDA/activity/DataSynchronizerActivity.java`):
    a. Reads bucket names and IDs from static config (`DataIngestion.FederatedKbProcessedDataStoreBucket`, `DataIngestion.FederatedKbDataSourceId`, `DataIngestion.TextKnowledgeBaseDC`).
    b. Runs deletes first (F4), then ingests if `successfulDocumentsCount > 0`.
    c. `categorizeAssets` looks up each asset's AssetIngestionDetails and sends FEDERATED_KB assets to the federated data source, service docs to theirs, everything else to the default one.
    d. `IngestionUtil.splitList(..., MAX_INGESTION_SIZE = 10)` makes batches of 10.
    e. For each batch: `bedrockAgentProxy.ingestDocumentsToKB` (IngestKnowledgeBaseDocuments with S3 content `s3://<processed bucket>/<documentKey>` and S3 metadata location), then `pollIngestedDocumentStatus(5, 15, ...)`: sleep 15 s, call `GetKnowledgeBaseDocuments`, stop when no document is STARTING, IN_PROGRESS or DELETE_IN_PROGRESS, up to 5 attempts (75 s).
    f. `updateIngestionStatusByBatch`: INDEXED sets AssetIngestionDetails to KB_SYNCED and FederatedKbDatabase IngestionStatus to KB_SYNCED; anything else sets ERROR in both. The FederatedKbDatabase write is wrapped in try/catch and only logged on failure.
11. **Result.** Portal reads FederatedKbDatabase (F6). Parker can retrieve the document (F9).

**Failure paths and edge cases**
- Bedrock `ThrottlingException` or any other exception in `ingestDocumentsToKB` becomes `RuntimeException`; `DataSynchronizerActivity` does not catch it, the task fails, the state machine goes to FAIL (not in the retry list), documents stay in PROCESSED. 79.3% of runs failed this way (prep doc). Bedrock quota: 10 concurrent ingest and delete calls.
- A document still in progress after 75 s is written as ERROR even if Bedrock finishes later (16,469 cases in 120 days, prep doc).
- A customer metadata file in a shape Bedrock cannot parse makes Bedrock reject the whole document (CR-309660807, Chorus k2rT1i6F8S7B). Empty STRING_LIST tags make Bedrock reject with an empty reason (CR-314994308: guard in `DocumentMetadataConverter.transformTo`).
- If `writeManifest` or the IngestionManager invoke fails, the rows stay at FETCHED with no retry (gap; SQS message is already acknowledged).
- Raw bucket objects expire after 14 days, so a stuck file must be re-run in that time.
- S3 events are at-least-once; writes are keyed by S3 URI so duplicates overwrite.

**Sequence**
```
S3 raw -> Listener -> SQS -> FederatedKbIngestion (batch 10)
   per msg: skip manifests/.metadata.json; DDB reads; AssetIngestionDetails=FETCHED; Upload=Success
   batch: put manifests/<batch>/manifest.json; async invoke IngestionManager
IngestionManager -> Step Functions
   DataPreprocessor (copy + metadata.json) -> Choice(delete?) -> Choice(docs?) -> DataSynchronizer
   DataSynchronizer -> Bedrock IngestKnowledgeBaseDocuments (10) -> poll 5 x 15 s
                    -> KB_SYNCED | ERROR in AssetIngestionDetails + FederatedKbDatabase
```
Built by: CR-260148471, CR-261193330, CR-262564807 (2026-03-24), CR-262832615 (2026-03-26). Changed by: CR-265809604 (delete), CR-283313982 and CR-284171654 (sync keys), CR-309660807 (metadata), CR-313830825 (IngestionManager DLQ and retry wait), CR-314994308 (empty tags).
Verified in code: DigitalCentralDataIngestionJavaLambda mainline `FederatedKbS3ListenerActivity.java`, `FederatedKbIngestionActivity.java`, `IngestionManagerActivity.java`, `DataSynchronizerActivity.java`, `BedrockAgentProxy.java`, `IngestionConstants.java`, `FederatedKbDocumentProcessingStrategy.java`; DigitalCentralDataIngestionJavaLambdaCDK mainline `federatedKbIngestionStack.ts`, `federatedKbS3ListenerStack.ts`, `federatedKbBucketStack.ts`, `assetIngestionWorkflowStack.ts`; read 2026-12-02. Not verified: `DataPreprocessorActivity.java`, `FileProcessingStrategyFactory.java`, how IngestionManager starts the state machine.

---

## F4 Delete

**Trigger:** a user with Can Delete clicks Delete on a source row and confirms.

**Steps**
1. `WEB/components/admin-console/kb-detail/SourcesTable.tsx` shows a Delete link only when the source is not an S3 bucket, its upload status is not Deleted or Deletion pending, and `ingestionStatus` equals KB_SYNCED. `KbDetail.tsx` passes `onDelete` only if `useKbPermissions().canDelete` is true. A modal asks "Are you sure you want to delete ...? This action cannot be undone." (bug 14, bug 27.)
2. `KbDetail.onDeleteSource` ignores a second click on the same source (`deletingSources` set) and calls `updateKB` with action `REMOVE_SOURCE` and the source.
3. `UpdateKBActivity.handleRemoveSource` rejects a blank source or `KB_METADATA`, loads the record (404 if missing), sets IngestionStatus "Deleting" and UploadStatus "DELETION_PENDING", saves, then calls `s3Client.deleteObject` on the raw bucket path (CR-265783796, 2026-04-08). The UI shows toast "Source deletion initiated."
4. S3 sends ObjectRemoved to the Listener, then SQS, then FederatedKbIngestion (F3 steps 1 to 4). In `processMessage` with `isDeleteEvent`: AssetIngestionDetails status set to DELETION_PENDING (existing fields kept), FederatedKbDatabase UploadStatus set to Deleted (manual sources), and the stored `processedDataS3Key` is read for the manifest `assetsToDelete` list (CR-265809604).
5. Workflow takes the "assets to delete" branch to DataSynchronizer. `DataSynchronizerActivity` deletes first: batches of 10, `DeleteKnowledgeBaseDocuments` through `BedrockAgentProxy.deleteDocumentsInKB`, then sets FederatedKbDatabase IngestionStatus "Deleted".
6. If the Bedrock delete throws, the catch sets IngestionStatus ERROR for each document in the batch. There is no retry. The document can still be retrieved. 708 documents sat in DELETION_PENDING on 2026-10-28 (prep doc).

**Edge cases:** the S3 sync deletes files removed from a customer bucket by deleting the raw object (F5), which follows the same event path, but the portal cannot delete an S3 source or its files. KB delete (RegisterKB Delete) removes only DDB rows (F1).
**Sequence**
```
User -> detail page -> UpdateKB(RemoveSource) -> DDB Deleting/DELETION_PENDING -> S3 deleteObject
S3 ObjectRemoved -> Listener -> SQS -> Ingestion (DELETION_PENDING, Upload=Deleted) -> manifest.assetsToDelete
-> Workflow -> DataSynchronizer -> DeleteKnowledgeBaseDocuments -> IngestionStatus=Deleted | ERROR
```
Verified in code: `UpdateKBActivity.java`, `SourcesTable.tsx`, `KbDetail.tsx`, `FederatedKbIngestionActivity.java`, `DataSynchronizerActivity.java`, `BedrockAgentProxy.java`, read 2026-12-02.

---

## F5 S3 bucket integration

### F5a Registration
**Trigger:** user opens the S3 tab (weblab REGISTER_KB_S3_1415732), fills the S3 form and submits.
1. `WEB/components/admin-console/add-sources/S3BucketForm.tsx` (not read; commit 9efecced, 2026-06-22) shows setup instructions: a bucket policy for the Digital Central role and, for SSE-KMS buckets, a key policy template (commit e0ef9653, 2026-06-24). It has a bucket region selector (commit 8dd4a9a4, 2026-07-29).
2. The form calls `updateKB` with action `ADD_S3_BUCKET`, bucketName, bucketRegion, s3BucketDescription, tags, sourceUrl.
3. `UpdateKBActivity.handleAddS3Bucket` requires bucketName and s3BucketDescription, makes `source = "S3_BUCKET#" + bucketName`, rejects a bucket already registered for that KB, and writes the record with SyncStatus ACTIVE. It does not call S3, STS or the bucket to test access (verified).
4. Created by CR-276562799 (2026-05-22) and CR-292847427 (bucket region, 2026-07-29).
**ValidateBucketAccess:** CR-276562799's commit message says it added a `ValidateBucketAccessActivity` and the model commit 5f8f2449 says "ValidateBucketAccess API". On mainline read 2026-12-02 the service model lists only RegisterKB, UpdateKB, GetKB, ListKBs; the Registry activities folder has no such class; `WEB/constants.ts` has no route for it; the Registry service commit log filtered to that file path returns no commits. Treat as not present now. The first real access check is the weekly sync.
**Customer side:** team adds a bucket policy granting `s3:GetObject` and `s3:ListBucket` to the Digital Central role and, for SSE-KMS, `kms:Decrypt` in the key policy (LLD appendix, prep doc, CDK commit 23d484db adds `kms:Decrypt` to the sync Lambda role, 2026-06-23). Which role ARN the team names is not verified (the LLD example names `DataConnectorLambdaRole`).

### F5b Weekly sync (scheduled)
**Trigger:** EventBridge rule on Mondays 09:00 UTC (`federatedKbS3SyncStack.ts` comment verified; the schedule expression itself was not read) invokes `FederatedKbS3Sync` with no kbId.
1. `FederatedKbS3SyncActivity.handleRequest`: the event is not a map with `kbId` and `bucketName`, so `handleFullSync` runs (dispatcher mode).
2. `federatedKbTableDao.getS3BucketSources()` returns all `S3_BUCKET#` records. For each with a bucketName it calls `dispatchBucketSync`, which async-invokes the same function (`AWS_LAMBDA_FUNCTION_NAME`, `InvocationType.EVENT`) with `{kbId, source, bucketName, bucketRegion?}`. A bad record is logged and counted as skipped; it does not stop the loop. Result string "Dispatch complete: N dispatched, M skipped". (CR-294857363, 2026-08-05.)
3. Reserved concurrency 10 limits how many workers run at once; extra async invokes queue. Worker retries 2, max event age 6 h, on-failure SQS DLQ `FederatedKbS3SyncDlq-<stage>` retention 14 days (CDK verified).
4. Each worker runs `handleSingleBucketSync` then `syncBucket` (F5d). On success `updateSyncStatus(kbId, source, Active, now, fileCount, null)`. On failure it writes status Error with the message, then rethrows so Lambda retries, the DLQ and the Errors alarm work.

### F5c Sync Now
**Trigger:** user clicks "Sync Now" on an S3 source row (shown to anyone who can view, not gated by canDelete).
1. `KbDetail.onSyncSource` calls `updateKB` with `SYNC_S3_BUCKET` and the source; toast "Sync initiated. This may take a few minutes."
2. `UpdateKBActivity.handleSyncS3Bucket` loads the source (404 if missing), checks it is an S3 bucket source, builds `{kbId, source, bucketName, bucketRegion?}` and invokes the Lambda in env `FEDERATED_KB_SYNC_LAMBDA_ARN` asynchronously. On failure: `InternalServerException("Failed to initiate sync ...")`. It then sets SyncStatus ACTIVE and clears ErrorMessage.
3. The worker path runs as in F5b step 4. Built by CR-292847427 (Registry, Model, 2026-07-29) and CR-292848123 (Lambda, 2026-07-29).

### F5d Worker: ETag diff, cross-account copy
1. `destPrefix = kbId + "/" + bucketName + "/"`; ETag file key `_sync-metadata/<kbId>/<bucket>/.sync-etags.json` in the sync-metadata bucket (moved out of DDB by CR-284961185, 2026-06-26, so Bedrock does not index it).
2. List the team bucket with ETags using an S3 client for the bucket's region (`getS3ProxyForRegion`, client cached per region). Cross-account access comes from the team's bucket policy.
3. Read the last ETag map. Objects whose ETag is unchanged go straight into `syncedETags`; the rest go to `keysToCopy`. Log line: "Sync plan for bucket ...: N objects listed, M unchanged, K to copy".
4. Copy in batches of 500 (`CHECKPOINT_BATCH_SIZE`) on a fixed thread pool of `SYNC_CONCURRENCY` (default 32; env value 32). Each task calls `s3Proxy.crossAccountCopyObject(sourceBucket, key, rawBucket, destPrefix + key)`: a server-side S3 copy for every region, bytes never pass through the Lambda. The ETag is recorded only after its copy succeeds. After each batch except the last, the ETag map is written (checkpoint) so a timeout resumes. `pool.shutdownNow()` runs in `finally`.
5. Keys present in the last map but gone from the bucket: `deleteObject(rawBucket, destPrefix + key)`. This raises ObjectRemoved events (F4 path).
6. Write the final ETag map. Return the number of listed objects as the file count.
7. Every copied object raises ObjectCreated in the raw bucket, so F3 runs for it.

**Failure paths:** a copy failure propagates and the sync is marked Error; the last checkpoint stays. Multipart ETags can look changed and be re-copied (prep doc). A lost S3 event is not recovered because the ETag map already says "synced" (prep doc). Customer-supplied `.metadata.json` files are copied too and handled by F3 step 5b (CR-309660807). Repair of already-synced files needs the checkpoint file deleted (Chorus k2rT1i6F8S7B steps; deleting from the processed bucket does nothing).
**Sequence**
```
EventBridge (Mon 09:00 UTC) -> Sync (dispatcher) -> getS3BucketSources -> async invoke Sync x N
Portal Sync Now -> Registry UpdateKB(SyncS3Bucket) -> async invoke Sync (1 bucket)
Sync worker: list team bucket (ETag) -> diff vs .sync-etags.json -> CopyObject x K (32 threads, batches of 500, checkpoint)
           -> delete removed -> write ETags -> update DDB SyncStatus, LastSyncTimestamp, LastSyncFileCount
raw bucket events -> F3
```
Verified in code: `FederatedKbS3SyncActivity.java`, `UpdateKBActivity.java`, `KbDetail.tsx`, CDK `federatedKbS3SyncStack.ts` lines 1 to 140 (read 2026-12-02). Not verified: the cron expression text, `S3BucketForm.tsx`, `S3Proxy.crossAccountCopyObject` implementation, whether the Lambda role also has bucket-specific grants.

---

## F6 Status shown in the portal

**Trigger:** user opens the KB detail page or clicks Refresh.
1. Route `/admin/home/knowledge-base/details?kb-id=<id>`; no kb-id redirects to the dashboard (`KbDetail.tsx`, bug bash 5.3). Page load and the Refresh button both call `fetchKbDetails`, which calls GetKB. There is no timer or automatic polling (verified).
2. `GetKBActivity.getKB` queries all records of the KB (`queryByKnowledgeBaseId`), takes `KB_METADATA` for the header (404 if absent) and maps every other record to `KnowledgeBaseSource`: manual sources carry tags, UploadStatus, IngestionStatus, SourceUrl, UploadRequestedAt; S3 sources carry description, bucketName, tags, SyncStatus, LastSyncTimestamp, LastSyncFileCount, ErrorMessage. `GetKBActivity` does not copy `bucketRegion` into the S3 config although `SourcesTable` reads it for the Region column (inferred effect: "-" in the column).
3. `SourcesTable.translateSourcesToTableData` builds the rows. Columns: Source Name, Source Type, Region, Tags, Upload Status, Parker Ingestion Status, Uploaded By, Last Updated, Actions.
4. Stale-upload rule: if the manual source's UploadStatus is Pending and `uploadRequestedAt` is older than 2 minutes, the Upload Status cell shows "Upload Failed". The UI computes this; the backend never writes it.
5. S3 source rows: Upload Status shows the SyncStatus (or "Error: <message>"); Ingestion cell shows "Synced N files" when LastSyncTimestamp exists, else "Pending first sync". Delete is disabled; "Sync Now" is shown.
6. The Parker ingestion value for manual sources comes from FederatedKbDatabase IngestionStatus, written by DataSynchronizer (F3 step 10f). A user normally sees Pending, KB_SYNCED or ERROR; AssetIngestionDetails holds PROCESSED which users never see.
**Edge cases:** lag between the table and Bedrock (90% PROCESSED vs 9% KB_SYNCED in AssetIngestionDetails, prep doc); manual full re-syncs do not update the table.
Verified in code: `KbDetail.tsx`, `SourcesTable.tsx`, `GetKBActivity.java`, read 2026-12-02.

---

## F7 Access control

**Trigger:** any KB page load or delete action.
1. At login Digital Central checks tenant operations once and stores them in a signed cookie `dc-uops-token` (15-minute JWT TTL: Parker `constants.py` has `COOKIE_UOPS_TOKEN = "dc-uops-token"` and `JWT_TOKENS_TTL_SECONDS = 900`, verified). The BRASS BatchIsAuthorized call in DigitalCentralService is from the prep doc, not re-read.
2. `routes.tsx` marks KB routes with `requiresTenantPermissions {operation: "Can View", tenantId: "Admin Console"}` (dashboard, register-kb, details, add-sources). So any user with Can View can register KBs, upload, add S3 buckets and press Sync Now.
3. `useKbPermissions` (`WEB/hooks/useKbPermissions.ts`) calls `hasTenantPermission` from `useDigitalCentralPermissionsContext` (package DigitalCentralAppCoreComponents) for `Can View` and `Can Delete` on tenant "Admin Console".
4. `KbDetail.tsx` passes `onDelete` to the table only when `canDelete` is true.
5. The Registry service reads the caller alias from header `Amz-Mons-User` (`updateKb.smithy`), and `UpdateKBActivity` never checks a permission or that the caller owns the KB (verified). Server-side authorization design exists in Quip BPe4Ay4coRg1 and Chorus kVxsIIksCELR; neither was read for this file.
**Design versus shipped:** the LLD and UI-flow doc proposed bindle `FederatedKBPortal` with Portal Admin and Portal Viewer. Nitish Sekar answered "for the time being, yes" to tenant-level access: anyone uploads, admins delete (Quip x6JOAjhY5NOy comment 2). Vaibhav Tyagi suggested two operations (edit/delete and view); shipped operations are Can View and Can Delete.
Verified in code: `routes.tsx`, `useKbPermissions.ts`, `constants.ts`, `KbDetail.tsx`, `UpdateKBActivity.java`; Parker `websocket_handler/constants.py`, read 2026-12-02.

---

## F8 Weblab gating and routes

1. `constants.ts`: `WEBLAB.REGISTER_KB = 'REGISTER_KB_1384775'`, `WEBLAB.REGISTER_KB_S3 = 'REGISTER_KB_S3_1415732'`.
2. `routes.tsx` defines `KB_WEBLAB_CONFIG = {weblabName: REGISTER_KB, expectedTreatment: "T1"}` and attaches it to `/admin/home`, `/admin/home/onboard`, `/admin/home/onboard/register`, `/admin/home/onboard/summary`, `/admin/home/knowledge-base`, `/register-kb`, `/details`, `/add-sources`, plus the three redirect routes under `/onboard`.
3. T1 users see the admin routes and the old `/onboard` paths show `RedirectLandingPage`, which links to `/admin/home/onboard`. Control users get the old `/onboard/*` pages (the last three routes have no weblab config).
4. The `weblabConfig` route property is handled by the app shell; I did not read the code that enforces it. A related component, `WeblabFeatureGate`, was added to DigitalCentralAppCoreComponents by CR-156242245 (nitsekar, merged); that it is the one used here is inferred. Bug bash 12.1 to 12.4 are the test cases. Bug 20 (Nitish Sekar) asked for a soft landing instead of a blank screen in control; reply not recorded.
5. REGISTER_KB_S3 gates the S3 tab (`S3BucketForm`, code using the second constant not read).
6. Beta testing needed the NeoWeblab extension and an override for REGISTER_KB_1384775 (Quip 0Vl8AW78xbnN pre-requisites).
7. Turning the weblab off hides the UI (prep doc); the pipeline keeps running.
Verified in code: `constants.ts`, `routes.tsx` read 2026-12-02.

---

## F9 How Parker retrieves federated documents

**Trigger:** a user question reaches Parker's websocket handler.
1. `KnowledgeBaseService.retrieve_knowledge(kb_id, query_text, source, retrieval_filter)` in DigitalCentralGenAIAssistant `src/digital_central_gen_ai_assistant/websocket_handler/services/knowledge_base.py` builds a Bedrock `retrieve` call with `numberOfResults = NO_OF_CHUNKS_RETRIEVED` (10) and `overrideSearchType = KB_SEARCH_TYPE` (HYBRID).
2. If `retrieval_filter` is set (`key=value`, or a bare value with default key `sourceType`), it applies an `equals` metadata filter and does not rerank.
3. Otherwise it sets reranking: type BEDROCK_RERANKING_MODEL, model `cohere.rerank-v3-5:0` (`RERANKER_MODEL_ID`), `numberOfRerankedResults` 10, selective metadata field `capabilityName` (`RERANKER_METADATA_FIELD`). Federated documents have no `capabilityName` in the metadata the pipeline writes (inferred).
4. Results are kept only if `score > RETRIEVAL_RELEVANCE_THRESHOLD` (0.41). Chunks whose metadata `sourceType` is glossary get score x 1.16 first. Results sort by score. Using the top 4 (`NO_OF_CHUNKS_USED`) happens elsewhere (not read).
5. Which attributes Parker reads from federated metadata: `sourceUrl` (citation URL; a citation is emitted only when present), `sourceType` (filter key) and `domain` (citation category) (CR-309660807 commit message).
6. Data source: all federated documents live in one data source of the shared KB (prod KB 7WJPS2ECVB, federated data source OEAYFXCNYJ; beta federated data source QP4MJ7U7NV). The default KB id in config.py is overridden by env `SMALL_HIERARCHY_KB_ID` (prod value not read). Chunking is hierarchical 800 and 300 tokens with Titan Embed V2 and OpenSearch Serverless (prep doc from `lib/bedrockStack.ts`, not re-read).
**Sequence**
```
User query -> Parker -> Bedrock Retrieve(KB, HYBRID, 10, [filter sourceType=...] or [Cohere rerank on capabilityName])
          -> keep score > 0.41 -> top chunks + sourceUrl -> Claude answer with citations
```
Verified in code: DigitalCentralGenAIAssistant mainline `knowledge_base.py`, `config.py`, `constants.py`, read 2026-12-02. Not verified: where the top-4 cut and citations are built; chunking config.
