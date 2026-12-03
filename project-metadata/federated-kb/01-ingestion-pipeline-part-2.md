# Federated KB: ingestion pipeline and architecture (part 2: sections 10 to 22)

Part 1 holds sections 1 to 9 (summary, architecture, data model, interfaces, configuration and flows).

## 10. Reliability and error handling

| Topic | Behavior |
|---|---|
| Per-message retry | Each message in a batch has its own try/catch. Failed message ids go in the partial batch response. Only those return to the queue. The rest are deleted. |
| Dead-letter queue | After 3 receives, SQS moves a message to the dead-letter queue. The ingestion dead-letter queue never received a message. |
| Queue type | Standard, not FIFO. Order matters little because writes are keyed by S3 URI, and S3 events do not arrive in order anyway. FIFO would cap throughput. |
| Visibility timeout | 720 s, which is 6 times the Lambda timeout (the AWS recommendation for SQS triggers), so a message is not handed out again while it is still being worked on. |
| Idempotency | Mostly idempotent. Writes are keyed by S3 URI, so re-ingesting the same file overwrites the same document. The status writes are the weak part, because two writers can race. S3 delivery is at least once and unordered; a stored S3 sequencer value could skip older events. |
| Ordering | Not guaranteed. Not needed for the document writes. |
| Workflow retries | Only the retryable-exception type and Lambda service errors are retried (6 attempts, backoff factor 2). Bedrock throttling is not in the list. |
| Ingestion manager failure | The table writes are already committed and the error is only logged, so the document can stay at fetched. A fix would fail the batch so SQS retries, or add a reconciler for old rows. Until the October 2026 alarm fix, the ingestion manager could not write to its own dead-letter queue: the send threw on a date type and its role lacked the send permission, so its failures were silently dropped. |
| Listener failure | S3 calls the listener asynchronously and Lambda retries it twice. With no dead-letter queue or on-failure destination on mainline, an event can be lost after that. The weekly sync does not recover it. |
| Bedrock down | The workflow fails and documents stay unsynced. Files already in the processed bucket stay. The raw bucket expires files after 14 days, so a re-run must happen within two weeks. Without a reconciler, someone does it by hand. |
| Long status check | The 75 s check marks slow documents as error. A Step Functions wait, check and decision loop would cost nothing while waiting and can last much longer. |
| Delete failure | Error status, no automatic retry, document still retrievable. |
| Sync worker timeout | The ETag map is checkpointed every 500 objects, so the next run resumes. |
| Handled misses | 27,058 "object not found" log lines were handled messages, not Lambda failures. A file was deleted or renamed before ingestion read it. The log level could be lowered so they do not hide real errors. |
| Stuck-document recovery today | Re-upload the file, or run a full ingestion job on the data source (a manual platform action). There is no way to re-drive the workflow from the tracking table. |

**Manual recovery by row status (today)**

| Row status | What to do |
|---|---|
| fetched | The manifest or manager call failed. Re-upload the file, or for a synced file clear the bucket's ETag map and sync again. The raw copy must still exist (14-day expiry). |
| processed | The synchronizer did not finish (for example throttling). Re-upload the file, or run a full ingestion job. A reconciler would read these rows and re-queue them. |
| error | Same as processed. |
| deletion pending | The delete did not finish. Delete the document in Bedrock by hand or re-issue the delete; there is no retry. |

**Reconciler design (planned, not built).** A scheduled Lambda finds rows stuck in processed, error or deletion pending for over an hour, checks the real status in Bedrock, then re-queues the work or fixes the row. It publishes the stuck count as a metric with an alarm on it.

**How to limit load on Bedrock from the SQS side.** Set maximum concurrency on the SQS event source mapping, so only a few ingestion Lambdas run at once and fewer workflows start together. In the workflow, a Map state with a maximum concurrency at or below the Bedrock limit does the same.

## 11. Security and access control

| Topic | Fact |
|---|---|
| Portal access | Tenant-level permissions. Can View opens the pages and allows register, upload, add bucket and Sync Now. Can Delete shows delete actions. There is no per-knowledge-base check on the server (see file 02). The caller's alias comes from a request header set by the routing layer; the service trusts it because only the routing layer's role can invoke the API. |
| Pre-signed upload | The server chooses the bucket and key, so a user cannot write into another knowledge base's path. The URL lasts 60 minutes (a URL signed with temporary role credentials can stop working earlier when those credentials expire). There is no size limit. |
| Cross-account role | Needs only read and list on the team bucket, plus decrypt if KMS is used. Teams can remove the grant at any time. |
| Bucket ownership | Registering a bucket does not prove the team owns it. A fix: an expected-bucket-owner check plus a proof such as a tag or a token file. Team A could register Team B's bucket name if the pipeline's role can read it. |
| Shared knowledge base | There is no per-document access control at retrieval. A confidential upload is visible to every user of Parker, the AI assistant, in effect. The upload page shows a warning that is not an enforced check. Bedrock metadata filters could add per-team access later. |
| Poisoned documents and prompt injection | A real RAG risk: any team's text can reach Parker's prompt. Today: Bedrock Guardrails on the answer, source links on answers and a fast delete path. Planned weekly evaluation would catch quality drops. Better: scan new documents for instruction-like text and mark retrieved chunks as quoted data in the prompt. |
| PII and malware | Not scanned. Options: GuardDuty Malware Protection for S3, and Macie or Comprehend for PII. |
| Encryption | TLS enforced by bucket policy. SSE-S3 on the raw, processed and ETag-map buckets, all public access blocked. SQS-managed KMS on the queues. Team buckets with SSE-KMS grant decrypt to the pipeline's role. |
| Processed bucket readers | The Parker knowledge base, and also a business-intelligence workspace product that was granted read so it can use processed documents for its own spaces and analytics. Anything in that bucket can appear wherever those two read it. |
| Role permissions (in words) | The ingestion Lambda reads the raw bucket and both tables and invokes the ingestion manager. The preprocessor reads the raw bucket and writes the processed bucket. The synchronizer reads the processed bucket, calls Bedrock ingest, delete and status, and writes both tables. The sync worker reads team buckets (cross-account), writes the raw bucket and the ETag-map bucket, and writes the knowledge base table; it also decrypts with the team's key. The service signs upload URLs for the raw bucket and writes the knowledge base table and the raw bucket (delete). The raw bucket allows browser PUTs from the configured portal origins. The knowledge base service is a REST API behind IAM authorization. Three kinds of callers hold invoke rights: an access role assumed by an allow-list of accounts, a role for the portal's front-door routing layer, and a role for the shared navigation-bar service. The service Lambda (Java 21, ARM64, 5-minute timeout, auto scaling to 20) also carries the two AWS-managed full-access policies for DynamoDB and S3 on top of the narrower statements above, so its role is broader than this description. |
| Getting access | A person gets Can View or Can Delete through the owning team's permission group; a denied user is redirected to the portal platform's access-request page. The design planned two roles (portal admin and portal viewer) under one permission group; the built version uses the two tenant permissions Can View and Can Delete. The design also raised that any user with access can update other teams' knowledge bases. A new grant appears after the signed cookie renews, which is within 15 minutes. |
| Tenant permission mechanics | At login the portal checks all tenant operations once with the corporate authorization service and stores the result in a 15-minute signed cookie. Business permissions use a separate cookie. |

## 12. Performance, scale and cost

| Topic | Fact |
|---|---|
| Front-half throughput | 130 thousand events in one day (August 3) with no backlog. The oldest message waited at most 18 s. |
| Bottleneck | The Bedrock step: at most 120 documents (about 100 in practice, see section 9.1) per 15-minute synchronizer run, and 10 concurrent calls. |
| Scale to 10 times more teams | Keep the front half. In the sync step: a Map state with maximum concurrency at or below the Bedrock limit, throttle-aware retries, a quota increase. A sparse index for listing. Per-team metrics. |
| File size limit | None on the pre-signed PUT. Bedrock limits a file for knowledge base ingestion to 50 MB and limits each metadata file to 10 KB (the pipeline's merge of a team's metadata file can grow a file past that, and the pipeline does not check it). A pre-signed POST with a content-length range, or a size check before issuing the URL, would add one. |
| Volume skew | One bucket holds about 90% of the files (100,731 of 112,426, from the Monday listing of all buckets together). "18 teams" is true for ownership, but volume comes mostly from one team. The sync logs one line per bucket per run (objects listed, unchanged, to copy), so the other buckets' counts can be read from those lines. The largest knowledge base listed 98,101 objects on October 9 and the biggest bucket holds 100,731 files in the later Monday listing; the two figures are from different days and the files in between are new uploads. An active team is not defined in any measure. |
| Cold starts | They matter little because the pipeline is asynchronous and nobody waits. The ingestion manager, preprocessor and synchronizer have provisioned concurrency (5, scaling 2 to 20), so they stay warm anyway. The listener, ingestion and bucket sync Lambdas have none. SnapStart would help if needed. |
| Weekly sync efficiency | On normal Mondays it lists about 108 to 112 thousand objects and skips 99.0 to 99.7% as unchanged (about 99% on average). Changed files per Monday run from about 459 to about 3,000. |
| Cost | Not measured. S3, SQS and Lambda are cheap at this volume. The planned per-team evaluation was estimated at about $60 a week for 30 knowledge bases (15 questions each). That is a plan, not real spend. |
| Upload-to-searchable time | Not measured: rows have no timestamps per stage. Per-stage timestamps would make it measurable. The "1.7 s ingestion latency" figure is not that time, because about 41% of workflow runs exit at "no documents to sync". |
| Portal API latency | At p50: list 15 ms, get 31 ms, register 97 ms, update 283 ms, with over 99.8% success, from only about 1,500 calls in total. The service publishes success, failure and latency metrics for each API under fixed names, so per-API counts and P90 or P99 can be read for the same window; only the p50 and success figures above were read. The 300 ms alarm belongs to another API of the same service (the one that lists registered apps), whose normal P90 is about 120 ms (section 15). |
| Why weekly, not daily | The stated reason is evaluation model cost (about $60 a week was the plan for weekly checks). A daily sync cost estimate was not made. Other limits on a daily run (list cost for about 112,000 objects, Bedrock load) were not assessed. |

## 13. Testing and quality

- Unit tests on every workflow activity.
- An end-to-end integration test of file upload, run by the CI/CD pipeline's integration-test approval step (added April 21, 2026) once per beta deployment. Steps: (1) write a knowledge base row and a document row (upload and ingestion status pending, source type manual upload) into the knowledge base table; (2) put a small text file in the raw bucket under the knowledge-base-id and upload-folder key; (3) wait 15, 30 and 45 s in turn (up to 3 tries) until a tracking row with a processed key exists; (4) build the sync details from those rows; (5) poll Bedrock for the document status after 15, 30 and 45 s (up to 3 tries); (6) pass only if every document is indexed; (7) always clean up the rows, the raw and processed objects and the Bedrock document. The total wait budget is about 90 s plus 90 s. The prod stage has no such test, only the bake time. Two other integration tests in the same package cover the older document sources. Unit tests have a 100% coverage rule in the pipeline package and a 90% minimum in the service.
- A bug bash with 10 testers on April 16, 2026 (31 bugs: 14 P0, 13 P1 and 4 without priority; all 14 P0 rows are fixed; of the 13 P1 rows, 4 are marked fixed and 9 have no status; of the 4 rows without priority, 3 are marked fixed; themes are in file 02).
- A feature-flag rollout.
- A test plan for throttling that was not run: load a big test bucket in beta, watch sync errors, then replay the burst with the concurrency cap in place and check that every document reaches synced.
- The load did not test the Bedrock quota. The S3, SQS and Lambda part held with zero errors.
- The planned quality check: each team gives 10 to 15 ground-truth question and answer pairs, and a RAGAS check runs after each weekly sync and alerts the owning team. It reuses the existing Parker RAGAS evaluation gate. The group chose to alert the owning team, not to roll back automatically, because a failure can be a stale ground truth. Evaluation runs weekly (not daily) to limit evaluation model cost, so changes wait up to a week unless Sync Now is pressed.

## 14. Build, CI/CD, deployment and rollout

| Pipeline | Deploys |
|---|---|
| Data-ingestion pipeline | The ingestion Lambdas and the workflow. Infrastructure (CDK) and Lambda code ship from the same pipeline, and the pipeline updates itself. Stages are in the table below. |
| Backend service pipeline | The knowledge base service. In February 2026 it moved to full continuous deployment: the manual approval before the beta stage was replaced by one aggregate health alarm (an "any of the service alarms" composite) that gates promotion after a bake time. In the same month integration tests for another set of APIs of the same service (the ones that list registered apps) were added (submit a capability, read it back, clean up). The first version of those tests never ran: the test class sat in a sub-package and the pipeline's test selector looked at the parent package, so it found nothing. The fix moved the class up one level (February 13, 2026). |
| Website pipeline | The portal, a static site in us-west-2 |
| Parker pipeline | Parker |

**Data-ingestion pipeline stages.**

| Stage | Region | Steps in order |
|---|---|---|
| Dependency set | n/a | Code-review verification approval |
| Beta | us-west-2 | Deploy all stacks; three integration-test approval steps (the evaluation-lambda test, an end-to-end connector test and the knowledge base file-upload test); then a runtime-coverage check with a 0% line threshold |
| Prod | us-east-1 (one account) | Deploy all stacks; bake-time approval with the value 1 (the config does not state the unit); two inbound time-window blockers (US working hours and a regional availability window) |

The prod stage has two inbound time-window blockers: one for US working hours and one for a regional availability window. The package builds the Lambda artifacts and the infrastructure together.

- Rollout: a feature flag shows the portal pages to a treatment group and keeps the old flow for the control group. A second flag gates the S3 tab. Beta testing needed a browser extension and an override for the flag. The portal routes name one flag and the treatment group. The allocation and ramp are held in the experiment system; switching a flag is a configuration change there.
- Rollback: switch the flag off to hide the UI. The pipeline only touches the federated data source, so other sources are safe. Code goes back through the normal pipeline rollback.
- The pipeline reuses a shared workflow, so a change to it can affect federated documents.

## 15. Monitoring, alarms and operations

- The bucket sync Lambda has dead-letter queue and Errors alarms.
- Since October 21, 2026, the original-source refresh, the connector and the ingestion manager Lambdas also have working dead-letter queue and Errors alarms. All are Sev-3 in prod.
- Before that fix, the dead-letter queue alarms watched the wrong dimension and never got data, and the failure alarms emitted nothing because the build had no AspectJ weave step.
- Missing: alarms on synchronizer errors and on workflow failures. That is why nobody noticed a 79% error rate.
- Portal APIs have success, failure and latency metrics and a dashboard.
- What to alarm on first: synchronizer errors, workflow fail rate, the count of documents stuck over an hour, and the listener's asynchronous failures.
- The backend service's alarms were rebuilt separately (merged October 6, 2026). They had watched metric names that were never published, so they could never fire. They were moved to the real total-time and fault metrics: P90 above 300 ms for 5 of 5 five-minute datapoints (about 2.5 times normal, so normal is about 120 ms) and fault rate above 0.2%, as Sev-3 tickets. The thresholds came from about 30 days of production data for another API of the same service (the one that lists registered apps) (about 4.4 million requests, normal P90 about 120 ms). The new rule was replayed over 27 healthy days and fired 0 times. These alarms cover another API of the same service (the one that lists registered apps) of the service, not the knowledge base APIs. These alarms do not catch blocked requests, which are not backend faults. An alarm is only as good as the metric under it.

## 16. Incidents, bugs and fixes

| Date | What broke | Cause | Fix | Result |
|---|---|---|---|---|
| April 2026 (first version of the preprocessor, found around the April 16 bug bash) | PDF and DOCX ingestion failed | Files were read as strings, giving a malformed-input error | Copy bytes with server-side S3 copy | Fixed |
| August 3, October 9 and October 19, 2026 (bulk days) | Sync step failed in 79.3% of runs; documents never reached synced | Bedrock throttling: the rate limit and the cap of 10 concurrent ingest and delete calls; throttling not in the retry list; no concurrency cap | A person ran five full ingestion jobs by CLI. Proposed fix: retry throttling with backoff and jitter, cap parallel syncs at 10 or fewer, a reconciler that re-queues unsynced rows, alarms, then ask for a higher quota | Fix not shipped as of October 28 |
| August 17 | A full ingestion job failed 21,689 of 56,594 documents (about 38%) with "No metadata was provided in metadata file" | A team's own metadata file was ingested as a document and raced the real metadata key. It also wrote 50,546 orphan double-suffix metadata files. About 22,000 customer files used Kendra's metadata format, which Bedrock rejects | Ingestion skips those files and merges their attributes (merged October 7, 2026). Older files needed a separate two-pass repair on October 9 (next row). Whether the cleanup of the 50,546 orphans has run is unknown | Fixed going forward |
| October 9, 2026 | Metadata files already damaged by the August 17 defect were still in the processed bucket | The fix only stops new damage. The sync copies only changed files, so nothing was re-copied | A 10-document canary first: 20 checkpoint entries removed (10 documents and their 10 metadata files); the sync plan read "98101 listed, 98081 unchanged, 20 to copy". Pass 1: the checkpoint was cleared and 98,101 objects were copied in 22 minutes (about 4,300 a minute). Of the metadata-file events, 49,224 were skipped as customer metadata, 24,658 were merged and 24,569 found no object, because the metadata file had not yet reached the raw bucket when its document arrived (an ordering race; the queue drained fast, which made it worse). Pass 2: the checkpoint was rebuilt with metadata entries only, so only documents were re-copied: 49,053 documents, of which 49,048 merged and 5 had no metadata file. Pass 2 works only because the raw bucket keeps objects for 14 days | Repaired for the knowledge base with 49,053 documents. Its 98,101 objects are 49,053 documents plus 49,048 metadata files, so objects listed are about double the documents scanned |
| As of October 28, 2026 | Status in the tracking table lags Bedrock: 90% processed, 9% synced | A failed sync never writes synced. Manual full jobs index documents without updating DynamoDB. 14,509 failed status writes to the knowledge base table: that write only succeeds when the row exists (a condition check), so each failure means the row to update was not there. The source is a bucket-synced file: its status write targets a document row, and the ingestion step creates document rows for manual uploads only. The measured split of the 14,509 by source type was not run. Two writers racing does not produce this failure | None yet. Options: the knowledge base table already has a DynamoDB stream with old and new images switched on and no consumer of it was found, so a consumer could sync the status; or a transactional write | Users never see "processed": the portal reads the knowledge base table |
| Window to October 28, 2026 (last 120 days) | 16,469 documents still in progress at the 75 s cutoff were written as error (40,536 indexed, 132 failed) | Fixed-length poll inside the Lambda | Proposed Step Functions wait loop | Not shipped |
| As of October 28, 2026 | 708 documents in deletion pending | A failed Bedrock delete has no retry | Proposed reconciler | Not shipped |
| October 12 to 21, 2026 (fixes merged October 15 and 21) | Ingestion manager failures silently dropped; several alarms never fired | Wrong dimension, missing weave step, date-type error and a missing send permission | Metrics, dead-letter queue grant and alarms fixed | Three Lambdas now covered; synchronizer not |
| October 19, 2026 (weekly refresh; fix merged October 21) | Bedrock rejected 58 prod documents with empty tag lists, with an empty reason | Empty string-list attribute | Guard in the metadata converter | Fixed |
| July to August 5, 2026 | One big bucket could starve the rest in the weekly sync | One run looped over all buckets | One asynchronous invocation per bucket | Fixed in early August |
| Early October 2026 (alarm rebuild merged October 6) | A user reported that a menu in one team's app was empty and nobody was alerted | The service's alarms watched metric names that were never published, so they could never fire. The empty menu itself came from blocked requests, which are not backend faults | Alarms moved to the real total-time and fault metrics (P90 above 300 ms, fault rate above 0.2%, Sev-3), checked against 27 days of data with zero false alarms | The service has working alarms; these alarms still do not catch blocked requests |
| February 12 to 16, 2026 | Backend service releases needed manual approval and had no health gate | No automated health checks between stages | Aggregate health alarm gate plus integration tests for another set of APIs of the same service (the ones that list registered apps) | Service on full continuous deployment |

**Proposed throttling fix (parameters).** The proposal says: retry throttling with backoff and jitter, cap parallel syncs at 10 or fewer (the Bedrock limit is 10 concurrent calls), a reconciler that re-queues unsynced rows, alarms, then a request for a higher quota. The proposal does not specify the retry count, the backoff values or the reconciler schedule. For reference, the workflow's existing retries use 6 attempts, a 5 s start and a factor of 2, and Bedrock caps concurrent calls at 10 per account. No source shows a quota request filed.

**Throttling timeline detail.** After launch, teams connected large buckets. On August 3 alone, 130,612 S3 events came in. Without the three bulk days, workflow success was about 78.5%.

## 17. Metrics and results

All figures read on October 28, 2026 from production with read-only queries (CloudWatch metrics, SQS attributes, Step Functions metrics, DynamoDB counts, Bedrock ingestion-job stats, Logs Insights and the audit log). The window is February 1 to October 28, 2026 unless noted. Federated traffic started July 30, 2026, so there are about three months of real use. One call (per-document Bedrock status) was denied, so it was not readable.

| Number | Meaning | How measured | Period |
|---|---|---|---|
| 19 knowledge bases, 18 teams, 9 domains | Registered knowledge bases and their owners; domains are marketing, commerce, catalog and pricing, data and analytics, customer experience, accounting, payments, royalty and contracts, other | Knowledge base rows in DynamoDB | As of Oct 28 |
| 20 buckets, all active | Cross-account buckets registered; 18 of 19 knowledge bases have one; 2 sources use manual upload | Bucket and document rows | As of Oct 28 |
| About 58 thousand documents | What Bedrock's last full scan of the federated source saw (scanned, not proven indexed). The other two sources had 273 and 496 | Bedrock ingestion-job stats | Last full job |
| 111,819 | Tracked files in the ingestion tracking table (not "indexed") | DynamoDB count | As of Oct 28 |
| 100,731 of 112,426 | Files in the biggest bucket versus all listed objects (about 90%) | Logs Insights on the sync Lambda | Sync logs |
| 358,906 | S3 events sent through SQS (sent = received = deleted) | CloudWatch SQS metrics | Feb 1 to Oct 28 |
| 18 s | Longest wait of the oldest queue message | SQS age metric | Same |
| 0 | Messages ever in the ingestion dead-letter queue | SQS metrics | Same |
| 0 errors | Listener ran 358,906 times; ingestion ran 40,222 batches | Lambda metrics | Same |
| About 82% | Share of events on the two bulk days Aug 3 and Oct 9 (Aug 3 had 130,612) | Daily SQS sums | Daily |
| 99.0 to 99.7% skipped | Unchanged files skipped by the weekly ETag diff; about 108 to 112 thousand listed; 459 to 2,993 copied | Logs Insights | Normal Mondays |
| 189,775 | Objects re-copied by the sync on October 9, from a Logs Insights count. The two repair passes account for 147,154 of them (98,101 + 49,053); the other 42,621 are unexplained | Logs Insights | Oct 9 |
| 98,101 then 49,053 | Objects copied in pass 1 and documents copied in pass 2 of the October 9 repair (22 minutes for pass 1) | Sync logs | Oct 9 |
| July 16 first knowledge base; July 30 first traffic | Adoption start | CloudWatch; created dates in DynamoDB | July to October |
| 5, 13, 1, 0 | New knowledge bases in July, August, September, October | DynamoDB created dates | July to October |
| 15,566 runs, 99.97% success | The workflow before federation | Step Functions metrics | Feb to July |
| 39.5% (78.5% without 3 bulk days) | Workflow success after launch | Step Functions metrics | Jul 30 to Oct 28 |
| 31,537 of 39,747 (79.3%) | Synchronizer runs that failed | Lambda metrics | Same |
| About 89% | Share of those failures on three bulk days: Aug 3 11,275; Oct 9 14,682; Oct 19 2,068 | Lambda daily metrics | Same |
| 5 | Full ingestion jobs a person started by CLI (Aug 17; four on Oct 9, one stopped) | Audit log | Aug to Oct |
| 21,689 of 56,594 | Documents failed in the Aug 17 job (about 38%) | Bedrock job stats | Aug 17 |
| 50,546 and about 22,000 | Orphan double-suffix metadata files, and files in the Kendra format | S3 and logs | Aug to Oct |
| 16,469 / 40,536 / 132 | In progress at cutoff / indexed / failed | Logs Insights | Last 120 days |
| 90% processed, 9% synced | Share of tracking rows by status | DynamoDB | As of Oct 28 |
| 14,509 | Status writes that failed the condition check | Logs Insights | Window |
| 708 | Documents in deletion pending | DynamoDB | As of Oct 28 |
| 27,058 | "Object not found" log lines (handled) | Logs Insights | Window |
| 15 / 31 / 97 / 283 ms | Portal API p50 latency: list, get, register, update; over 99.8% success; about 1,500 calls | Service metrics | Window |
| 31 bugs, 10 testers | Bug bash results (priorities in file 02) | Bug list | Apr 16, 2026 |
| None | Alarms on synchronizer errors or workflow failures | Alarm listing | Oct 28 |
| None shipped | Throttling fix | Commit history | Oct 28 |
| About $60 a week | Planned evaluation cost for 30 knowledge bases, 15 questions each | Planning estimate | Plan only |
| 50 developer-days | Project estimate with a 10-day buffer | Planning estimate | Plan |

**Reading the workflow and synchronizer figures together.**
- Only the percentages were read. The run counts (started, succeeded, failed, timed out, aborted) are in the workflow's execution metrics and the synchronizer's invocation and error metrics for July 30 to October 28. "Success" is Step Functions' own success metric, and a run that ends in the pass state "no documents to sync" counts as a success.
- The two ways of counting differ. The 31,537 of 39,747 figure counts synchronizer Lambda invocations, which include delete-only runs and Lambda retries. The 39.5% counts whole workflow runs. They cannot be reconciled from the recorded numbers. In particular, about 41% of workflow runs are said to end at "no documents to sync" over a window that is not stated, so it cannot be set against the 39.5%.
- The 78.5% is the same success share with the three bulk days removed.

**Why three document counts differ.**
- 112,426 is the number of objects the Monday sync listed across all registered team buckets together, from the sync logs.
- 111,819 is the number of rows in the tracking table, counted on October 28. The two differ by 607.
- About 58 thousand is what Bedrock's last full scan of the federated source saw. The August 17 job scanned 56,594 documents, which is close to this figure, so the scan probably reflects a job that ran or stopped before all files were in the source. This was not proven.
- Other candidates that fit the numbers: 21,689 documents that failed on August 17, and 50,546 orphan metadata files that are objects but not documents. The largest knowledge base's 98,101 listed objects are 49,053 documents plus 49,048 metadata files, so metadata files in the listing explain why objects listed are about double the documents scanned.

**Bulk-day events.** About 82% of the 358,906 events came on August 3 and October 9. With 130,612 on August 3, the October 9 count works out to about 164,000 (0.82 x 358,906 = about 294,000, minus 130,612). The 189,775 objects re-copied on October 9 is higher than that, so it counts more than the two repair passes (98,101 + 49,053 = 147,154); the other objects are unexplained. October 9 is one repair story: the fix was merged on October 7, four full ingestion jobs ran on October 9 (one was stopped) after a 10-document canary, the sync checkpoint was cleared, and the sync re-copied the objects. Together with the August 17 job, that makes five full jobs started by a person.

**Parker responses.** The 143,263 figure counts all Parker responses, not only answers that used federated documents (95.4% of them came from the launch-summary card).

**What the data can and cannot show.** It shows that the front half was reliable under bursts, that teams across 9 domains adopted it and that the weekly sync is cheap. It cannot show upload-to-searchable time, per-document Bedrock status, activity per team, cost or any effect on answer quality. The three document counts measure different things (see section 22): 111,819 tracked rows, 112,426 listed objects and about 58 thousand scanned by Bedrock.

**Figures that the data does not back:** zero platform-team intervention (five full jobs were started by a person); "359 thousand events and zero dead letters" as a headline (82% came on two bulk days and the zero covers only the front half); "112 thousand documents indexed"; Parker helpfulness gains of 42.4% to 88.9% (they came from the pricing agent and launch tools); 143,263 (about 143 thousand) Parker responses (95.4% came from the launch-summary card); the $60 a week as real spend. Federated traffic started after most of Parker's helpfulness gain, and whether federated KB improved answers cannot be proven.

**Adoption.** A fast ramp then flat. Possible reasons, not measured: the first wave of interested teams may have onboarded in August, and the August and October sync failures may have slowed new teams.

## 18. Decisions and trade-offs

| Decision | Options | Chosen | Why | Trade-off |
|---|---|---|---|---|
| Source of content | Team workspace product, S3, manual upload | Manual upload first (priority 0, phase 1), then S3 (priority 1, spike planned for phase 2) | The workspace product had no export API; S3 became the main path as teams with buckets onboarded | Wikis still not covered |
| Knowledge base shape | One knowledge base per team, one shared | One shared knowledge base, one federated data source | 5 data sources max; comparable scores; one call; one thing to run | No hard isolation between teams |
| Where files live | Index team buckets, copy to the pipeline's buckets | Copy to the pipeline's buckets | Data source limit; the pipeline's metadata; control over deletes; filter file types | Storage and a copy step (the ETag check keeps it small) |
| Event intake | S3 to Lambda, S3 to SQS, S3 to Lambda to SQS, EventBridge | S3 to listener Lambda to SQS | A clean message shared with the sync path | An extra hop and no listener dead-letter queue. Direct S3 to SQS would remove a hop. EventBridge helps when many consumers need the same event or when archive and replay are wanted. |
| Why SQS at all | S3 straight to the ingestion Lambda | SQS buffer | Batching, per-message retry, dead-letter queue, a way to slow the consumer. On Aug 3 it absorbed 130 thousand events. | One more component |
| Intake code | Extend the existing connector Lambda, a new Lambda | New Lambda | The connector reads registration streams for approved apps; federated KB handles portal uploads, cross-account copies and per-file metadata. Single responsibility, own scaling, small blast radius | One more Lambda to run |
| Workflow | New workflow, reuse | Reuse the existing workflow | Cleaning, syncing and status already built; saved weeks. A design review in February 2025 questioned whether Step Functions was justified; the team chose it for modular steps that can re-run alone and a visual run history | Coupling; the old retry list missed throttling |
| Manifest | One workflow run per file, one per batch | One manifest per batch | It is the contract the manager already expected | None noted |
| Bedrock call | Ingestion job, per-document ingest | Per-document ingest | Per-document status; no one-job lock | The 10-concurrent quota became the bottleneck |
| Status check | Poll in the Lambda, Step Functions wait loop | Poll in the Lambda (5 x 15 s) | Simple | 16,469 documents falsely marked error |
| Upload | Base64 through the API, pre-signed URL | Pre-signed PUT | Skips API and Lambda payload limits and base64 overhead; the API never touches file bytes | No size limit; status needs a stale check |
| Status in the UI | Auto-poll, push, Refresh | Refresh button plus 2-minute stale check | Speed for phase 1; status changes over minutes | Not real time. Next: polling with backoff 5, 10, 20 s, stop at a final status, pause when the tab is hidden. Push (WebSockets or AppSync subscriptions) is overkill for now. |
| Access | Per-knowledge-base roles, tenant permissions | Tenant Can View and Can Delete | Reuse the existing model; ship faster. The design had proposed a dedicated permission group with portal admin and viewer roles | No per-knowledge-base check on the server |
| Sync | Full copy, ETag diff; one run, per-bucket | ETag diff, one invocation per bucket | Cost; no starvation | Multipart ETags can cause extra copies |
| ETag store | DynamoDB, processed bucket, separate bucket | Separate ETag-map bucket | Bedrock indexes everything in the processed bucket | One more bucket |
| Data model | Many tables, one table with prefixes | One table | One query for get | List is a scan |
| Copy method | Read bytes in Lambda, server-side copy | Server-side copy | PDF and DOCX broke when read as strings; up to 5 GB per call | None noted |
| Quality check | Auto rollback, alert | Alert the owning team | A failure may be a stale ground truth | Bad content can stay until fixed |
| Sync cadence | Daily, weekly | Weekly | Evaluation model cost (see section 12 for what else was not assessed) | Changes wait up to a week unless Sync Now |
| Source proof of concept | Team workspace product export, manual upload, S3 | Manual upload and S3 | The proof of concept (early March 2026) tested exporting from the team workspace product and found no export API, so teams whose files lived only there must upload them by hand. The other two options were not tested in the proof of concept; they were chosen by need (non-technical teams upload, S3 teams sync) | A duplicate upload for workspace-only teams |
| Phase 1 scope | Full CRUD, cut Edit | Cut Edit | Ship working pieces | Edit was left out of phase 1 |
| Name | "Federated", other | Kept "federated", but a senior engineer asked the team not to use it with stakeholders | Ownership is federated; storage is one shared knowledge base | Wrong expectations if the word is taken literally |

## 19. Known limits and future work

1. Throttling is not retried, and the Bedrock step has no concurrency cap.
2. No alarm on synchronizer errors or workflow failures.
3. No reconciler for processed, error or deletion-pending rows.
4. The 75-second status check marks slow documents as error.
5. Status table writes can race (14,509 condition-check failures).
6. The listener has no dead-letter queue or on-failure destination on mainline, and the weekly ETag sync will not re-copy a file whose event was lost.
7. No per-knowledge-base authorization on the server.
8. No bucket-ownership proof on registration.
9. No upload size limit and no PII or malware scan.
10. No per-stage timestamps, so upload-to-searchable time is unknown.
11. Status refresh is manual.
12. Listing knowledge bases is a scan.
13. The upload code does not check the S3 response status, so a failed PUT is silent for 2 minutes.
14. The raw bucket expires files after 14 days, so stuck uploads must be re-run within two weeks.
15. Deleting a knowledge base removes only table rows, not documents.
16. No duplicate-content detection across teams. The reranker picks the best chunk. A content hash per file would let the system spot copies.
17. S3 event ordering is not handled (a stored sequencer value would fix it).

**Future work:** a per-team quality gate after each sync (10 to 15 ground-truth pairs per team, RAGAS check, alert the owner); an MCP server that exposes Parker's knowledge base to other AI clients; filtering retrieval by domain and tags; storing the owning team on each knowledge base and checking it on every write API, then per-document access filters at retrieval; new sources such as wikis, and a team workspace product if an export API appears. If throttling were fixed with two more weeks of time: throttle-aware retries with a concurrency cap, and alarms on sync failures, which would have prevented the manual re-syncs.

## 20. Timeline

| Date | Milestone |
|---|---|
| February 2025 | Ingestion workflow designed for two sources |
| February 12 to 16, 2026 | Backend service moved to full continuous deployment, with integration tests |
| Early March 2026 | Federated KB design and proof of concept (the proof of concept tested the workspace product's export and found none); March 2 meeting chose pre-signed URLs; March 9 product meeting chose asynchronous upload |
| March 14 to 26, 2026 | Listener, ingestion Lambda and workflow changes |
| April 16, 2026 | Portal bug bash |
| Planned against actual | The design estimated 50 developer-days with a 10-day buffer. The milestone dates in this table are the actual dates; no committed target date is held, so on-time delivery cannot be judged |
| June 2026 | Bucket sync work; key layout for synced files; ETag map moved to its own bucket (June 26) |
| July 16, 2026 | First knowledge base registered in prod |
| July 30, 2026 | First federated traffic |
| August 3, 2026 | 130,612 events in a day; throttling failures |
| Early August 2026 | Sync fan-out per bucket |
| August 17, 2026 | Full job with the metadata bug |
| October 6, 2026 | Service alarm rebuild merged |
| October 7, 2026 | Metadata fix merged (see section 22 for October 6) |
| October 9, 2026 | Four full jobs and a 189,775-object repair re-copy |
| October 21, 2026 | Alarm and dead-letter queue fixes |
| October 28, 2026 | Metrics read |

## 21. Lessons learned

1. Load-test the slowest dependency. S3, SQS and Lambda scaled fine; the limit was a Bedrock quota of 10.
2. Every status needs a repair path and an alarm. Failed syncs never updated the status table and nothing alarmed. Add an alarm and an owner on day one.
3. Do not trust input from another team. One team's metadata files broke the naming rule.
4. Name it for what it is: one shared knowledge base with federated ownership.
5. A reliable front half and a failing last step can exist together: the front half had zero errors while the Bedrock step failed 79% of runs under bulk loads.
6. Cutting scope (Edit) is better than shipping it half done.
7. An alarm is only as good as the metric under it. Check that the metric is actually published.
8. Reusing a shared workflow saves weeks but couples federated documents to its retry settings.

## 22. Where sources give different figures

| Topic | Figure used above | Other figure | Note |
|---|---|---|---|
| P0 bugs in the bug bash | 14 P0 rows (13 P1, 4 without priority), all P0 rows marked fixed, in the bug table | 17 P0 | One count gives 17; the bug table has 14 P0 rows |
| Bucket-access check API | Not present in the current service model, routes or website | A check API that confirms the pipeline's role can read a bucket | A May 2026 commit message names a bucket-access check class, but the change contains no such class and no code of that name exists, so it was never built |
| Objects re-copied on October 9 | 98,101 + 49,053 = 147,154 for the two repair passes | 189,775 from a log count | The log count is higher; the extra objects are not explained |
| Bedrock ingest call size | The API accepts up to 25 documents per call; the pipeline sends 10 | 10 documents per call | 10 is the pipeline's batch size and the console limit |
| Portal status labels | Stored values pending, synced, error, deleting, deleted | A set with synced, processing and error | No component writes a processing value (section 6) |
| Documents in the federated source | About 58 thousand scanned by Bedrock | 111,819 tracked rows; 112,426 listed objects | Different counting points (section 17) |
| Metadata fix merge date | October 7, 2026 (merge date) | October 6, 2026 | The review's last revision was made October 6 and merged October 7 |
| Cause of the 14,509 failed status writes | The write needs the row to exist, so the row was missing | Two writers racing on the same item | A race does not fail an existence condition |
| Which part of the upload is asynchronous | The browser waits for all S3 PUTs; only ingestion is background | The whole upload counted as asynchronous | The browser waits for the S3 uploads |
| Status refresh | A Refresh button and a 2-minute stale check | Automatic polling | There is no automatic polling |
| Workflow time to complete a run | Not measured | "1.7 s ingestion latency" | The figure is a workflow run time; about 41% of runs end at the pass state, so it is not an upload-to-searchable time |
