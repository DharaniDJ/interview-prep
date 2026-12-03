# Interview Prep: Parker Federated KB Pipeline and Self-Service Portal (final)

Resume bullets under review:

> **Bullet 1.** Architected event-driven federated document ingestion pipeline (S3 -> SQS -> Lambda -> Step Functions -> Bedrock KB) enabling cross-organizational teams to contribute domain-specific content to Parker KB, delivering full document lifecycle management with zero platform-team intervention required.

> **Bullet 2.** Delivered Federated KB self-service portal in React/TypeScript, async pre-signed S3 upload, real-time ingestion status polling, and role-based access control, eliminating engineering dependency for internal document contributions.

Speaker: Dharani Chinta (nvchinta), SDE, Digital Central team (ClientX, Digital Acceleration org).

Items marked **[CONFIRM]** need your answer before the interview. They are listed together in section 8.

How to use this file: sections 1 and 2 are what you say. Section 3 is depth for follow-ups. Section 4 is the question bank. Section 5 has the design trade-offs. Section 6 has the numbers and where each one came from.

---

## 0. Read this first: the bullets vs the evidence

### 0.1 Who built what

| Part | Main author (code history and the LLD task table) | Your evidence |
|---|---|---|
| Federated KB LLD, POC, pipeline Lambdas, CDK | Vaibhav Tyagi (vibhuvt). The LLD task table lists him as owner of every task. | None found **[CONFIRM 1]** |
| Portal KB pages in DigitalCentralConsoleRegistryWebsite | Vaibhav | Bug-bash tester (Apr 16 2026) |
| Later fixes | Jane Jiang (jianyume): metadata-file bug, CR-309660807. Sindhu Gummadi (sindhugi): DataIngestion alarm and DLQ fixes (CR-313830825, CR-313242936). | — |
| DigitalCentralRegistryService (the backend for the KB APIs) | Team | You: full continuous deployment (CR-253899062), Hydra tests (CR-253633205), alarm rebuild (CR-309931708) |
| Parker RAGAS evaluation gate (the base of the federated KB quality plan) | You | About 20 CRs. See `ragas-evaluation-gate.md`. |

**Rule for the interview:** say "we" for the team's build, and "I" only for your own parts. Interviewers dig deep on "Architected" bullets. If they ask for the design doc you wrote, you need a real answer. If you did write federated KB code that the history does not show, fill in [CONFIRM 1] and say "I" only for that part.

### 0.2 Bullet 1 vs the evidence

| Part of the bullet | What the evidence says | Status |
|---|---|---|
| "Architected" | Vaibhav wrote the LLD (Quip lUZ4AWbZuZ1P) and owned every task in it. | NOT SUPPORTED for you |
| "event-driven ... (S3 -> SQS -> Lambda -> Step Functions -> Bedrock KB)" | This is the real chain. It has two hops the bullet skips: an S3 Listener Lambda before SQS, and the IngestionManager Lambda that starts the Step Functions workflow. | TRUE |
| "federated" | Ownership is federated: each team owns its content. Technically, every file is copied into one Parker-owned S3 data source on one Bedrock KB. The LLD calls it an aggregated, multi-source KB. Nitish Sekar asked the team not to say "federated" to stakeholders. | PARTLY TRUE (word choice) |
| "cross-organizational teams ... domain-specific content" | 19 KBs from 18 teams in 9 domains, and 20 cross-account S3 buckets. | TRUE |
| "full document lifecycle management" | Add, replace, delete and sync work. Edit KB was cut from phase 1. 708 documents sit in DELETION_PENDING. | PARTLY TRUE |
| "zero platform-team intervention" | A person ran 5 full Bedrock ingestion jobs by aws-cli (Aug 17, and four on Oct 9). The Bedrock sync step failed in 79.3% of runs under bulk loads. Each team also adds a bucket policy, and a KMS key policy if needed. | FALSE |

### 0.3 Bullet 2 vs the evidence

| Part of the bullet | What the evidence says | Status |
|---|---|---|
| "Delivered ... portal in React/TypeScript" | Vaibhav wrote the KB pages. You tested them in the bug bash. You own the Registry service's deployment and alarms. | NOT SUPPORTED for you |
| "async pre-signed S3 upload" | UpdateKB returns a pre-signed S3 PUT URL that lasts 60 minutes. The browser uploads straight to S3 and waits for the PUTs to finish (`await Promise.all(...)` in AddSourcesForm.tsx). Then it opens the detail page, and ingestion into Parker runs in the background. So "async" is true for ingestion, not for the upload itself. | MOSTLY TRUE |
| "real-time ingestion status polling" | There is no auto-polling. A Refresh button calls GetKB again. A file stuck in Pending for over 2 minutes shows "Upload Failed". The UI computes that, not the backend. | FALSE |
| "role-based access control" | Tenant-level "Admin Console: Can View" and "Admin Console: Can Delete", through BRASS and a bindle. Only delete is gated. There is no per-KB check on the server. | PARTLY TRUE |
| "eliminating engineering dependency" | True for uploads and deletes. Not true for recovery (manual re-syncs) or cross-account setup. | PARTLY TRUE |

### 0.4 Suggested accurate bullets

**A) Matches your code history (safest):**
- Took part in the bug bash for Parker's Federated KB self-service portal: 31 bugs logged by 10 testers, 17 of them P0. The platform now serves 19 KBs from 18 teams across 9 domains.
- Moved the Digital Central Registry service (the backend for the Admin Console and KB APIs) to full continuous deployment. Replaced manual approvals with health-alarm gates, and added Hydra integration tests. Found that its alarms could never fire, and rebuilt them as SEV3 alarms on P90 latency > 300 ms and fault rate > 0.2%.
- Built Parker's RAGAS evaluation gate, which the federated KB quality plan builds on (see `ragas-evaluation-gate.md`).

**B) Only if you wrote federated KB code (fill in your part):**
- Contributed [your component] to Parker's event-driven federated KB pipeline (S3 -> SQS -> Lambda -> Step Functions -> Bedrock KB). It onboarded 19 KBs from 18 teams across 9 domains and 20 cross-account S3 buckets. The weekly ETag sync skips about 99% of unchanged files.
- Built [your component] of the Federated KB self-service portal (React/TypeScript, Admin Console): pre-signed S3 upload, cross-account bucket registration, ingestion status, and tenant-level view/delete permissions.

**C) Only if you did the throttling analysis yourself:**
- Root-caused a 79% Bedrock sync failure rate under bulk loads: ThrottlingException was not retried, against a quota of 10 concurrent ingest calls. Proposed throttle-aware retries, a concurrency cap, a stuck-document reconciler and alarms.

**Never use:** "Architected" or "Delivered" (unless you owned it), "zero platform-team intervention", "full lifecycle", "real-time polling", "RBAC", "359K events / zero DLQ" as a headline, Parker helpfulness gains, or "143K Parker responses".

---

## 1. The 60-second version (about 150 words)

"Parker is the AI assistant on Digital Central, our self-service portal for Amazon's digital businesses. It is a RAG chatbot on an Amazon Bedrock knowledge base. At first it knew only two sources: app registrations and service docs. Teams like Accounting, Payments and Marketing had useful docs, but Parker could not see them.

So our team built Federated KB. A team creates a knowledge base in our Admin Console. Then it uploads files, or connects its own S3 bucket. Each file flows from S3 to SQS to Lambda to Step Functions, and into Bedrock with the team's metadata. Today 19 knowledge bases from 18 teams feed Parker.

The front half never lost a message. The weak spot was Bedrock's limit of 10 concurrent document calls. Under bulk loads, most sync runs failed, and we re-synced by hand. My part was [CONFIRM 1]. I tested the portal in the bug bash. I also moved the Registry service behind its APIs to continuous deployment, and fixed its alarms."

---

## 2. Main STAR speech (about 650 words, about 4.5 minutes)

### Situation (about 40 seconds)

"I work on Digital Central. It is an internal portal that helps Amazon's digital businesses, like Audible or Blink, launch products on their own. My team, ClientX in Digital Acceleration, owns it. We also own Parker, its AI assistant.

Parker is a RAG chatbot. It searches an Amazon Bedrock knowledge base, and Claude writes the answer. At first, that knowledge base had only two sources: app registrations and service docs.

But teams like Accounting, Payments and Marketing kept useful docs in their own S3 buckets. Parker could not see them. And to add anything, a team had to ask us."

### Task (about 30 seconds)

"The goal was self-service. Any team should be able to add, replace, delete and sync its own docs in Parker, with no engineer from our team.

My teammate Vaibhav led the design and wrote most of the code. My part was [CONFIRM 1]. What I can point to: I tested the portal in the bug bash. And I moved the Registry service, the backend for the knowledge base APIs, to continuous deployment, and rebuilt its alarms."

### Action (about 2 minutes)

"We did four main things.

**The design.** 'Federated' describes ownership, not architecture. A Bedrock knowledge base allows only 5 data sources. So we copy every team's files into one Parker-owned S3 bucket, which is one data source. With one knowledge base, every answer is ranked on the same scale.

**The pipeline.** It is event-driven. A file lands in our raw S3 bucket. An S3 event wakes a small Listener Lambda, which puts a clean message on SQS. The Ingestion Lambda reads 10 messages at a time, and builds metadata like domain, team and tags. If one message fails, only that one retries. After 3 tries, it goes to a dead-letter queue. Then the Lambda starts our existing Step Functions workflow. We reused it instead of building a new one. Its last step sends documents straight to Bedrock, 10 at a time. It checks each document for about 75 seconds. If it is indexed, it is marked synced.

**The portal.** It is a React and TypeScript app inside our Admin Console, behind a weblab. A team registers a knowledge base and uploads files. Files never go through our API. The backend returns a pre-signed S3 URL, and the browser uploads straight to S3. Ingestion into Parker runs in the background, so the user does not wait for it. Anyone with view access can upload, and only admins can delete.

**S3 bucket sync.** Most teams already had docs in S3. A team registers its bucket and adds a bucket policy for our role. Every Monday, or on a Sync Now click, we copy only the files that changed.

**My part** was [CONFIRM 1]. In the bug bash, 10 testers logged 31 bugs, and 17 were P0."

### Result (about 50 seconds)

"Today, 19 knowledge bases from 18 teams in 9 domains feed Parker, and 20 team buckets sync across accounts. Bedrock's last full scan of the federated source saw about 58 thousand documents. Parker's other two sources have under 800 together.

The front half held up well. It had zero Lambda errors and nothing in the dead-letter queue, even on bulk days. On a normal Monday, the sync skips about 99% of files, because they did not change.

But the weak spot was Bedrock. It allows only 10 concurrent document calls. On bulk days, most sync runs hit that limit, and the workflow did not retry throttling. So the sync step failed in 79% of runs, and a person re-synced by hand. As of late October, that fix has not shipped."

### Lessons learned (about 30 seconds)

1. "**Load-test the slowest dependency.** S3, SQS and Lambda scaled fine. The limit was a Bedrock quota of 10."
2. "**Every status needs a repair path and an alarm.** Failed syncs never updated our status table, and nothing alarmed."
3. "**Don't trust input you don't own.** One team's own metadata files broke our naming rule."
4. "**Name it for what it is.** It is one shared knowledge base with federated ownership."

### 2B. Portal-only STAR (if they ask only about bullet 2, about 1.5 minutes)

- **S:** "The pipeline alone was not enough. Without a UI, someone still had to drop files into S3 and set metadata by hand. That is an engineering dependency."
- **T:** "A non-engineer should be able to register a knowledge base, upload documents, see status and delete, with access control."
- **A:** "We added a Knowledge Base card next to Console Registry in the Admin Console, behind a weblab. There are four pages: a list of all KBs, a register form, an add-sources page, and a detail page. For upload, the backend first writes the file's row as Pending. Then it returns a pre-signed S3 URL that lasts 60 minutes, and the browser uploads straight to S3. The page waits for the uploads, then opens the detail page, while ingestion runs in the background. The detail page shows upload status and Parker ingestion status, with a Refresh button. If a file stays Pending for over 2 minutes, the UI shows Upload Failed. A permissions hook hides delete from viewers. We also added file name and type checks, a delete confirmation, and metrics on every API."
- **R:** "19 knowledge bases are registered. Only 2 sources use manual upload, because most teams connect an S3 bucket. The bug bash found 31 bugs before launch."
- **L:** "Put real users in front of it early. The bug bash found things we never thought of. For example, someone could blank out a KB's fields in edit mode, and then the KB would not open. And it is fine to cut scope for a first launch. We took Edit out of phase 1 instead of shipping it half done."

---
## 3. Deep-dive notes (use these when they ask for more)

### 3.1 The basics, in your own words

**What is Digital Central?**
"Digital Central is an internal web portal for Amazon's digital businesses, like Audible, Wondery or Blink. The ClientX team in Digital Acceleration (DA) builds it. DA is the org that runs the services behind digital products. Launching a digital product used to take more than 5 months and more than 20 teams, like Tax, Accounting and Payments. Digital Central puts DA's 150+ services and 40+ consoles in one place, so a business can launch on its own. Each team's app plugs in as a 'tenant'. Parker is its AI assistant, launched September 30, 2025."
- How it is built, if asked: Mons for routing, Katal for hosting, Meridian UI, Midway login, at prod.digital-central.da.amazon.dev.

**What is Parker?**
"A RAG chatbot. It searches a Bedrock knowledge base, and Claude writes the answer. It runs a hybrid search for 10 chunks, reranks them with Cohere Rerank 3.5, and uses the top 4 above a 0.41 relevance score. Parker also has tools, like the Launch Acceleration status tool and a pricing agent. Since October 5, 2026 (CR-310646237), it answers with Claude Sonnet 4.6."
- Knowledge base setup (DigitalCentralGenAIAssistantCDK `lib/bedrockStack.ts`): hierarchical chunking with 800-token parents, 300-token children and 50-token overlap, the same on all three data sources. Vectors live in OpenSearch Serverless. Embeddings use Amazon Titan Text Embeddings V2. Search type is HYBRID (vector plus keyword).

**What is the existing Step Functions workflow?**
"It is called AssetIngestionWorkflow. It takes new raw files, cleans them, and loads them into Parker's knowledge base. It was designed in February 2025 for two sources: approved app registrations from the Console Registry, with their Wiki and Quip links, and service docs from one docs package (DigitalAccelerationDocumentation). A weekly job re-reads them every Monday at 16:00 UTC. For federated KB, we reused it and added a new document type, FEDERATED_KB."
- Shape: IngestionManager Lambda starts it -> DataPreprocessor -> Choice (anything to delete?) -> Choice (any good documents?) -> DataSynchronizer -> end in SYNCED, NO_DOCUMENTS_TO_SYNC or FAIL.
- Retries: Lambda service errors every 2 s, and RetryableLambdaException every 5 s. Each gets 6 attempts with x2 backoff. The 2-second one is CDK's built-in LambdaInvoke retry; the code adds only the 5-second one. Anything else goes to FAIL, including Bedrock's ThrottlingException.
- Type: a Standard workflow (CDK default; no `stateMachineType` is set).
- Before federation, it ran 15,566 times (Feb to Jul 2026) with 99.97% success. Keep this ready, but don't volunteer it: it invites the "why did it drop to 39.5%?" question.

**What is the Admin Console?**
"Digital Central's admin app, at /admin/home. It started with one job, the UI Console Registry, where a team registers its console into Digital Central. We added a second card, Knowledge Base. There, a team creates a KB, uploads files or connects an S3 bucket, sees status and deletes. It sits behind weblabs, which are feature flags."

**What is a tenant permission?**
"A tenant is an app inside Digital Central, like Launch Acceleration, DocHub or the Admin Console. Each tenant defines its own actions, like 'Can View' or 'Can Delete'. Access comes through the owning team's bindle, which is Amazon's group for ownership and permissions. At login, Digital Central checks all of them once and puts the result in a short-lived signed cookie. The KB pages check 'Admin Console: Can View' to open, and 'Admin Console: Can Delete' to show delete. It is per tenant, not per KB."
- Detail: DigitalCentralService calls BRASS BatchIsAuthorized. The result is a 15-minute JWT cookie, `dc-uops-token`, with entries like "Dochub:Can View". Business permissions are separate (`dc-bops-token`). Bindle Locks gate whole apps and DC-wide roles like Admin.
- Designed vs shipped: the design doc proposed a FederatedKBPortal bindle with Portal Admin and Portal Viewer roles. What shipped is simpler: Can View and Can Delete on the existing "Admin Console" tenant. "Anyone uploads, only admins delete" was Nitish Sekar's design comment.

**What is the EP team?**
"Engineering Productivity, a team in DA. They have their own knowledge base for developers, with Wiki pages, code and operational metrics. In our design, they were only an example of a team that already keeps docs in S3. EP did not ask for S3 sync, and no source says they onboarded."

### 3.2 The pipeline, step by step

1. **Entry.** A file lands in `federated-kb-raw-store-<acct>-us-east-1-prod`. It comes from the portal through a pre-signed PUT (key `{kbId}/manual-upload/{fileName}`), or from a team's bucket through the FederatedKbS3Sync Lambda. The raw bucket is versioned, allows browser PUTs only from allowed origins (CORS), and expires objects after 14 days.
2. **FederatedKbS3Listener Lambda.** An S3 ObjectCreated or ObjectRemoved event wakes it. It turns the event into a small, clean message (decoded key, event name, time) and sends it to SQS. The S3 sync path reuses the same queue.
3. **FederatedKbIngestion Lambda.** Java 21 on ARM64, 1024 MB, 120 s timeout. It reads a standard SQS queue (`FederatedKbIngestion-SQS-<stage>`, SQS-managed KMS, 14-day retention) in batches of 10 messages or 1 second, whichever comes first. The visibility timeout is 720 s, which is 6x the Lambda timeout, as AWS recommends. Per file, it gets the KB ID and file name from the key. It reads `KB_METADATA` and `DOCUMENT#` rows from the FederatedKbDatabase table, builds metadata, writes a row to AssetIngestionDetails, and moves the upload status from Pending to Success. File bytes are copied with S3 `copyObject`, never read as text. Each message has its own try/catch, and failures go back in an `SQSBatchResponse` (partial batch failure). After 3 receives, a message goes to the DLQ.
4. **Hand-off.** After the batch, it writes one manifest file and invokes IngestionManager. One manifest per batch means one workflow run per batch, not per file. The manifest is the contract IngestionManager already expected.
5. **Step Functions.** AssetIngestionWorkflow runs DataPreprocessor, the two Choice states, then DataSynchronizer.
6. **DataSynchronizer.** It calls Bedrock IngestKnowledgeBaseDocuments with 10 documents per call (the API maximum), one batch after another. Each document comes with its own `.metadata.json`. Then it checks each document's status 5 times, every 15 s (75 s in total). INDEXED becomes KB_SYNCED in both tables. Anything not INDEXED by then is written as ERROR. One 900 s Lambda run handles about 100 documents.
7. **Portal.** The detail page reads status from FederatedKbDatabase.

**Why IngestKnowledgeBaseDocuments and not StartIngestionJob?** An ingestion job re-scans the whole data source, and only one job can run per data source at a time. Direct ingest is per document and returns per-document status. The pipeline code never calls StartIngestionJob. The 5 full jobs in CloudTrail were started by a person.

### 3.3 Delete and replace

- **Delete:** an S3 ObjectRemoved event takes the same path. DataSynchronizer calls DeleteKnowledgeBaseDocuments. If that fails, the row shows ERROR, and there is no automatic retry. The document can still be retrieved until someone fixes it. 708 documents sit in DELETION_PENDING.
- **Replace:** the same file name writes the same S3 key. Writes are keyed by S3 URI, so Bedrock overwrites the same document.
- In the portal, delete is hidden until Parker ingestion completes. That came from the bug bash.

### 3.4 S3 bucket sync

- A team registers its bucket in the portal. **ValidateBucketAccess** checks that our role can read it.
- The team adds a bucket policy: `s3:GetObject` and `s3:ListBucket` for our role. If the bucket uses SSE-KMS, it also adds `kms:Decrypt` to the key policy. Cross-account and cross-region both work.
- **FederatedKbS3Sync Lambda** runs every Monday at 09:00 UTC from an EventBridge schedule (`cron(0 9 ? * MON *)`), or from a "Sync Now" button. The main-source refresh (DataRefresh) is a separate job at 16:00 UTC. It lists the bucket, compares ETags with the last run, and copies only changed files into the raw bucket. From there, the normal pipeline takes over.
- ETags moved from DynamoDB to a separate sync-metadata bucket. They are not stored in the processed bucket, because Bedrock indexes everything there.
- First version: one Lambda run looped over all buckets, so one big bucket could starve the rest. In early August 2026, after launch, it changed to one async invocation per bucket, with a concurrency cap (CR-294857363), a DLQ, and Sev-3 alarms in prod. Reserved concurrency is 10 workers, each with 32 parallel S3 copies. Async retries are 2, with a 6-hour max event age and an on-failure SQS DLQ. The ETag map is checkpointed, so a worker that times out resumes where it stopped.
- S3 sync was added after manual upload. In prod, it became the main path: 18 of 19 KBs have a bucket, and only 2 sources use manual upload.

### 3.5 The portal

- **Package:** DigitalCentralConsoleRegistryWebsite (React, TypeScript, Meridian). Mons app: DigitalCentralRegistry. Backend: DigitalCentralRegistryService (Coral, Java). API model: DigitalCentralRegistryModel (Smithy).
- **Weblabs:** REGISTER_KB_1384775 (the hub) and REGISTER_KB_S3_1415732 (the S3 tab). Route filtering in DigitalCentralAppLayout: T1 users see `/admin/*`, and C users keep the old `/onboard`.
- **Pages and APIs:** dashboard (ListKBs), register form (RegisterKB), add-sources page (UpdateKB), KB detail page with a sources table (GetKB). ValidateBucketAccess for buckets.
- **Upload flow:** the UI asks UpdateKB for one pre-signed URL per file. The backend writes the `DOCUMENT#` row as Pending before it returns the URL, so a row always exists. The server sets the bucket and key, and the URL lasts 60 minutes. The browser PUTs straight to S3 with `fetch`, waits for all PUTs (`await Promise.all(...)`), then opens the detail page. The S3 event later moves the row to Success. Gaps: there is no progress bar (fetch can't report upload progress), and the code does not check `response.ok`, so a 403 or 400 from S3 is silent until the 2-minute stale check.
- **Disclaimer on the upload page:** "Do not upload any sensitive or confidential information. Uploaded data is stored in S3 and will be synced with Parker's knowledge base." It is a warning, not an enforced check.
- **Why pre-signed:** it skips API Gateway and Lambda payload limits and base64 overhead. Our API never touches file bytes.
- **Status:** two columns. Upload status (Pending, Success, or "Upload Failed" when Pending lasts over 2 minutes; the UI computes this). "Parker Ingestion Status" (KB_SYNCED, PROCESSING or ERROR) from FederatedKbDatabase. S3 sources show "Synced N files". A Refresh button reloads GetKB.
- **Access:** a `useKbPermissions` hook. "Can View" opens the pages. "Can Delete" shows delete actions.
- **Checks:** file names allow A-Z, a-z, 0-9, `_`, `.` and `-`, and anything else becomes `_`, because S3 uploads failed on special characters. File types (`ALLOWED_FILE_EXTENSIONS` in `src/constants.ts`): .pdf, .doc, .docx, .txt, .md, .json and .log. XML, WebP and CSV were dropped after the bug bash because they parsed badly. Two files with the same name in one request are rejected. Delete needs a confirmation.
- **Errors:** a bad `kb-id` used to show endless error toasts, and now shows one error. A missing `kb-id` redirects to the dashboard.
- **Metrics:** Success, Failure and Latency on every API, with a dashboard.

### 3.6 The data model

- **FederatedKbDatabase**, one table. Partition key `KbId`. Sort key `Source`, with prefixes `KB_METADATA` (name, domain, team, sourceUrl), `DOCUMENT#<file>` (tags, file sourceUrl, upload status, Parker status) and `S3_BUCKET#<bucket>` (bucket, region, KMS key, sync state).
- GetKB is one partition query. ListKBs is a scan with a filter, which is fine for tens of KBs. At scale, add a sparse GSI.
- **AssetIngestionDetails** is the workflow's own table, one row per tracked file. It is the source of truth for ingestion. The FederatedKbDatabase status write is best effort.

### 3.7 Metadata

- From `KB_METADATA`: domain, team, sourceUrl.
- From `DOCUMENT#`: tags and a file-level sourceUrl.
- Added by the pipeline: sourceType and `documentType=FEDERATED_KB`.
- A team's own `<doc>.metadata.json` is merged last.
- Used today: each retrieval does one of two things. With a `sourceType` filter, it filters and skips reranking. Without one, Cohere Rerank 3.5 reranks, using `capabilityName`. Filtering by domain and tags is planned.

### 3.8 The failure stories

**Story A: throttling under bulk loads**
- After launch, teams connected big buckets. On Aug 3 alone, 130,612 S3 events came in.
- DataSynchronizer hit Bedrock's limit of 10 concurrent ingest and delete calls, plus a rate limit. The Step Functions retry list did not include ThrottlingException, so runs went to FAIL, and documents never reached KB_SYNCED.
- 31,537 errors in 39,747 DataSynchronizer runs (79.3%). About 89% of them came on 3 bulk days: Aug 3 (11,275), Oct 9 (14,682) and Oct 19 (2,068).
- Recovery was a manual full ingestion job by aws-cli.
- The right fix: retry ThrottlingException with backoff and jitter; cap parallel syncs at 10 or fewer (a Map state with MaxConcurrency, or limited SQS concurrency); a reconciler that re-queues unsynced rows; alarms on sync errors and workflow failures; then ask for a higher Bedrock quota.
- Status: not shipped as of Oct 28 2026. If you did this analysis, say "I found the root cause and proposed the fix." **[CONFIRM 3]**

**Story B: the Aug 17 metadata bug**
- A full ingestion job on Aug 17 failed 21,689 of 56,594 documents (about 38%). Bedrock said "No metadata was provided in metadata file".
- Cause: a team's own `<doc>.metadata.json` was ingested as a document, and it raced the real metadata key. It also wrote 50,546 orphan `.metadata.json.metadata.json` files. About 22,000 customer files used Kendra's metadata format, which Bedrock rejects.
- Jane Jiang fixed it in CR-309660807 (merged Oct 6). The fix skips those files and merges their attributes. Old files needed a separate repair. The Oct 9 full re-sync fits that plan, but the repair count is not verified.

**Story C: status drift**
- AssetIngestionDetails: 90% of federated docs are PROCESSED, and only 9% are KB_SYNCED.
- 14,509 ConditionalCheckFailedException on the FederatedKbDatabase status write.
- Why: a failed sync never writes KB_SYNCED. Manual full jobs index documents without updating DynamoDB. So what users see can lag Bedrock. Users never see "PROCESSED": the portal reads FederatedKbDatabase.

**Story D: the 75-second poll window**
- In the last 120 days: 40,536 INDEXED, 132 FAILED, and 16,469 still IN_PROGRESS when polling stopped. Those were written as ERROR, even if Bedrock finished later.
- Fix: a Step Functions Wait -> Check -> Choice loop. Waiting in Step Functions costs nothing and can last much longer.

### 3.9 Your own related stories (these are fully yours)

**The alarms that could never fire (CR-309931708), your strongest story**
- S: "A user said the Finance Automation menu was empty."
- T: "Find out why, and why we did not know."
- A: "While investigating, I found that our Registry service alarms could never fire. They watched metric names that were never published. I moved them to the real TotalTime and Fault metrics: P90 above 300 ms, which is about 2.5 times normal, and faults above 0.2%, with SEV3 tickets. I replayed 27 days of data, with zero false alarms."
- R: "The Registry service, which also serves the KB APIs, now has alarms that work."
- L: "I also wrote down that these alarms would not have caught the first issue, because blocked requests are not backend faults. An alarm is only as good as the metric under it."

**Registry service continuous deployment (CR-253899062, CR-253633205)**
- "I replaced the manual approvals with health-alarm gates. I added Hydra integration tests for the capabilities APIs, and fixed the test discovery so they actually ran."

**The RAGAS gate**
- "I built Parker's RAGAS evaluation gate. The federated KB plan reuses it: each team gives 10 to 15 ground-truth Q&A pairs, and a check runs after each weekly sync. The team decided it should alert the owning team, not roll back."

---
## 4. Question bank with spoken answers

Rule: "we" for team work, "I" only for what you did.

### A. Context and basics

**A1. What is Digital Central?**
"An internal portal that helps Amazon's digital businesses launch products on their own. It puts DA's 150+ services and 40+ consoles in one place. Before, a launch took over 5 months and over 20 teams."

**A2. What is Parker, and what is RAG?**
"Parker is Digital Central's AI assistant. RAG means retrieval-augmented generation. Before the model answers, we search a knowledge base and put the best chunks into the prompt. So the answer is grounded in our docs, not only in what the model learned."

**A3. What is a Bedrock knowledge base?**
"A managed RAG store in Amazon Bedrock. You point it at data sources, like an S3 bucket. It splits files into chunks, turns them into vectors with an embedding model, and stores them. At question time, it finds the closest chunks. Parker uses Titan Text Embeddings V2, with vectors in OpenSearch Serverless."

**A4. What does "federated" mean here?**
"Ownership. Each team owns and manages its own content. Technically, it is one shared knowledge base. All team files are copied into one Parker-owned data source."

**A5. Why did teams need this?**
"Parker could not answer domain questions, like accounting or payments rules, because those docs were not in its knowledge base. And adding content meant asking our team, which did not scale."

**A6. What is the Admin Console?**
"Digital Central's admin app. It had the Console Registry, where teams register their consoles. We added a Knowledge Base card for managing KBs."

**A7. What is a tenant permission?**
"A tenant is an app inside Digital Central. Each tenant defines actions like Can View or Can Delete. Access comes from the owning team's bindle, checked through BRASS at login."

**A8. What is a bindle? What is BRASS?**
"A bindle is Amazon's internal unit of ownership and permissions for a team's software. BRASS is the internal authorization service. Digital Central asks BRASS once at login, then caches the result in a 15-minute signed cookie."

**A9. Who is the EP team?**
"Engineering Productivity, in DA. They have their own developer knowledge base. In our design, they were just an example of a team with docs in S3."

**A10. What is the existing Step Functions workflow?**
"AssetIngestionWorkflow. It cleans raw files and loads them into Parker's knowledge base. It was built in early 2025 for app registrations and service docs. We reused it for federated KB."

**A11. What is a weblab?**
"Amazon's feature-flag and A/B testing tool. We used it to show the KB pages only to certain users, and to switch them off fast."

**A12. Who are the users?**
"Two groups. Content owners are teams like Accounting or Payments, who manage KBs in the portal. Parker users are Digital Central users, who ask questions. Most Parker traffic comes from an embedded launch-summary card. Organic chat is smaller, about 25 users a month in early 2026."

### B. Architecture and design

**B1. Draw the full path.**
"Browser or team bucket -> raw S3 bucket -> S3 event -> Listener Lambda -> SQS -> Ingestion Lambda -> manifest -> IngestionManager Lambda -> Step Functions: DataPreprocessor, two Choice states, DataSynchronizer -> Bedrock IngestKnowledgeBaseDocuments -> status check -> KB_SYNCED in DynamoDB -> portal."

**B2. Why one shared KB and not one per team?**
"Three reasons. First, a Bedrock knowledge base allows only 5 data sources, and we have 20 buckets. Second, one search call and one reranker give scores you can compare. Querying many KBs and merging results adds latency, and scores from different KBs don't compare well. Third, it is one thing to operate. I would split only if teams needed hard data isolation."

**B3. Why a new intake Lambda and not the existing DataConnector?**
"DataConnector reads registration streams for approved apps. Federated KB handles portal uploads, cross-account copies and per-file metadata. That is a different job. A separate Lambda keeps single responsibility, scales on its own, and keeps the blast radius small."

**B4. Why a Listener Lambda before SQS? S3 can send to SQS directly.**
"The listener turns the raw event into a small, clean message: decoded key, event name and time. And the bucket sync path reuses the same queue. To be fair, direct S3 to SQS would remove a hop. And on mainline, the listener still has no DLQ or on-failure destination, so a failed event can be lost. I would fix that first."

**B5. Why SQS at all? Why not S3 straight to the Ingestion Lambda?**
"SQS is a buffer. It gives batching, retries per message, a dead-letter queue, and a way to slow down the consumer. On Aug 3 we got 130 thousand events in one day. The queue absorbed it, and the oldest message waited at most 18 seconds."

**B6. Why not EventBridge for S3 events?**
"Either works. S3 notifications are simpler when there is one consumer. EventBridge helps when many consumers need the same event, or when you want archive and replay. If more consumers appear, I would move to it. That is my view; I don't know if the team compared them."

**B7. Why reuse the Step Functions workflow? What did it cost?**
"It saved weeks, because cleaning, syncing and status were already built. The cost is coupling. A change to the shared workflow can affect federated docs. And the old retry setup did not cover Bedrock throttling, which only became a problem at federated volume."

**B8. Why Step Functions and not one Lambda?**
"In the February 2025 design review, someone said it was not really justified yet. The team chose it anyway, so each step is modular and can be re-run on its own. It also gives a visual history of every run. The weak spot is exactly its retry list."

**B9. Why the manifest file?**
"It is the contract IngestionManager already expected. One manifest per batch means one workflow run per batch, not one per file."

**B10. Why copy files instead of indexing the team's bucket directly?**
"The 5 data source limit, again. Copying also lets us attach our metadata, filter file types, and control deletes. The cost is storage and a copy step, and the ETag check keeps that small."

**B11. How does the portal talk to the pipeline?**
"Only through S3 and DynamoDB. The portal writes rows and gets pre-signed URLs from the Registry service. The pipeline reacts to S3 events and writes status back. Neither one calls the other, so they deploy on their own."

**B12. Why async upload and not sync?**
"The team took it to product in the March 9 meeting. Async won. The user waits only for the S3 upload, not for Parker ingestion, which can take minutes. The row is created as Pending first, so there is always something to show."

**B13. Why did you drop Quick Suite Spaces?**
"The POC found no export API. We could not pull the content out. Manual upload also covers teams whose files are stuck there."

**B14. What would you change in the design?**
"Retry throttling with backoff and cap concurrency at 10. A reconciler for stuck statuses. A Step Functions wait loop instead of polling inside the Lambda. A DLQ on the listener. Alarms on sync errors. Per-KB authorization. Auto-polling in the UI. A size limit on uploads."

### C. AWS deep dive

**C1. Why is the SQS visibility timeout 720 seconds?**
"The Lambda timeout is 120 seconds, and AWS recommends 6 times that for SQS triggers. So a message is not handed out again while it is still being worked on. Batches are 10 messages or 1 second, whichever comes first."

**C2. How do partial batch failures work?**
"Each message in the batch has its own try/catch. Failed message IDs go into an SQSBatchResponse. Only those come back to the queue. The rest are deleted."

**C3. What happens to a message that keeps failing?**
"After 3 receives, SQS moves it to the dead-letter queue. In our data, the ingestion DLQ never got a message."

**C4. Standard or FIFO queue?**
"Standard. Order matters little, because writes are keyed by the S3 URI, and S3 events don't arrive in order anyway. FIFO would cap throughput. The queue is encrypted with the SQS-managed KMS key and keeps messages for 14 days."

**C5. Why IngestKnowledgeBaseDocuments and not StartIngestionJob?**
"An ingestion job re-scans the whole data source, and only one can run per data source at a time. Direct ingest is per document and returns per-document status. That fits an event-driven pipeline."

**C6. What Bedrock limits matter?**
"10 documents per IngestKnowledgeBaseDocuments call. 10 concurrent ingest and delete calls in total, plus a rate limit. And 5 data sources per knowledge base. The concurrency limit is the one that hurt us."

**C7. What are the Step Functions retries?**
"Lambda service errors retry every 2 seconds, and our RetryableLambdaException every 5 seconds. Each gets 6 attempts, and the wait doubles each time. Anything else goes to FAIL. If there are no documents, the run ends at NO_DOCUMENTS_TO_SYNC."

**C8. Standard or Express workflow?**
"Standard, which is the CDK default. A run can last longer than Express's 5 minutes, because DataSynchronizer can run up to 15 minutes."

**C9. Explain the DynamoDB design.**
"One table, FederatedKbDatabase. The partition key is KbId. The sort key is Source, with prefixes KB_METADATA, DOCUMENT# and S3_BUCKET#. GetKB is one partition query. ListKBs is a scan with a filter, which is fine for tens of KBs. At scale, I would add a sparse GSI."

**C10. Why store ETags in a separate bucket?**
"First they were in DynamoDB, then they moved to a sync-metadata bucket. They can't go in the processed bucket, because Bedrock indexes everything there."

**C11. What does the cross-account bucket policy allow?**
"s3:GetObject and s3:ListBucket for our role. If the bucket uses SSE-KMS, the team also adds kms:Decrypt for our role in the key policy."

**C12. Any ETag gotchas?**
"For multipart uploads, the ETag is not the MD5 of the file. But it still changes when the content changes. The same content uploaded with a different part size gets a new ETag, so we copy it again. That is harmless, just a little extra work."

**C13. S3 event delivery: exactly once?**
"No. At least once, and not always in order. Duplicates just overwrite the same document. For ordering, I would store the S3 `sequencer` value and skip older events."

**C14. How would you limit load on Bedrock from the SQS side?**
"Set maximum concurrency on the SQS event source mapping. Then only a few Ingestion Lambdas run at once, so fewer workflows start together."

**C15. How long does a pre-signed URL really last?**
"We set 60 minutes. But a URL signed with temporary role credentials stops working when those credentials expire. So the real lifetime can be shorter. For an upload started right away, it is fine."

**C16. Why copyObject for the file bytes?**
"The first version read files as strings, which broke PDF and DOCX with a MalformedInputException. copyObject moves the bytes server-side without reading them, up to 5 GB in one call."

### D. Reliability and failure

**D1. What if invoking IngestionManager fails?**
"The DynamoDB writes are already done, and the error is only logged. So the document can get stuck. Fix: fail the batch so SQS retries it, or add a reconciler for old rows. And until CR-313830825 in October 2026, IngestionManager couldn't even write to its own DLQ: the send threw on a date type, and the role lacked sqs:SendMessage. So its failures were silently dropped."

**D2. What if a big PDF takes longer than the 75-second check window?**
"It gets marked ERROR, even if Bedrock finishes later. In 120 days, 16,469 documents hit that. Fix: a Step Functions Wait, Check and Choice loop. Waiting there costs nothing and can last much longer."

**D3. Duplicates or events out of order?**
"Writes are keyed by S3 URI, so a duplicate overwrites the same document. For ordering, store the S3 sequencer and skip older events."

**D4. A delete to Bedrock fails. What then?**
"The row shows ERROR, and there is no automatic retry yet. So the document can still be retrieved. 708 documents sit in DELETION_PENDING. A reconciler should retry deletes."

**D5. The two status tables disagree. Which one is right?**
"AssetIngestionDetails is the source of truth for ingestion. The FederatedKbDatabase write is best effort, and 14,509 of those writes failed a condition check. Fix: DynamoDB Streams to sync them, or a transactional write."

**D6. One huge bucket in the sync?**
"At first, one Lambda run looped over every bucket, so a big bucket could starve the others. In August, it changed to one async invocation per bucket, with a concurrency cap, a DLQ and alarms."

**D7. What happens when Bedrock throttles?**
"ThrottlingException was not in the retry list, so the run went to FAIL. The documents never reached KB_SYNCED. The sync step failed in 79% of runs, mostly on 3 bulk days. A person then ran full re-syncs by hand."

**D8. What happened on Aug 17?**
"A full re-sync failed 38% of documents. Not because of throttling. A team's own metadata files were ingested as documents, and some used Kendra's format, which Bedrock rejects. Jane fixed it in CR-309660807."

**D9. How do you fix a stuck document today?**
"Re-upload it, or run a full ingestion job on the data source. The full job is a manual, platform-team action. That is why I don't say 'zero intervention'."

**D10. What would a reconciler look like?**
"A scheduled Lambda. It finds rows stuck in PROCESSED, ERROR or DELETION_PENDING for over an hour. It checks the real status in Bedrock, then re-queues the work or fixes the row. It also publishes the stuck count as a metric, with an alarm on it."

**D11. Is the pipeline idempotent?**
"Mostly. Writes are keyed by S3 URI, and re-ingesting the same file overwrites the same document. The status writes are the weak part, because two writers can race."

**D12. What if Bedrock is down?**
"The workflow fails, and documents stay unsynced. Files already in the processed bucket stay. But the raw bucket expires files after 14 days, so a re-run must happen within two weeks. Without a reconciler, someone must do it by hand."

**D13. What if the Listener Lambda fails?**
"S3 calls it asynchronously, so Lambda retries it twice. On mainline, the listener has no DLQ or on-failure destination, so an event can be lost after that. CR-313830825 did not change this. The weekly sync won't fix it either. It copies only files whose ETag changed, and this file already counts as copied. Only a reconciler or a re-upload recovers it."

**D14. Why did nobody notice a 79% error rate?**
"There was no alarm on DataSynchronizer errors or workflow failures, and there still isn't. Worse, the old DLQ alarms on DataRefresh, DataConnector and IngestionManager watched the wrong dimension, so they never got data. Sindhu fixed those in CR-313830825 in October. Alarms on the sync step are the first thing I would add."

**D15. What are the 27,058 "Object not found" errors?**
"Handled log lines, not Lambda failures. A file was deleted or renamed before ingestion read it. I would lower the log level, so they don't hide real errors."

### E. Scale and performance

**E1. What is the throughput?**
"The front half handled 130 thousand events in one day with no backlog. The Bedrock step is the bottleneck: about 100 documents per 15-minute Lambda run, and only 10 concurrent calls."

**E2. How would you scale to 10 times more teams?**
"Keep the front half. In the sync step: a Map state with MaxConcurrency at or under the Bedrock limit, throttle-aware retries, and a quota increase. A GSI for ListKBs. And per-team metrics, so one team can't hide another's problem."

**E3. What is the file size limit?**
"There is none on the pre-signed PUT today. Bedrock has its own per-file limit. I would switch to a pre-signed POST with a content-length-range, or check the size before issuing the URL."

**E4. What does it cost?**
"Not measured. S3, SQS and Lambda are cheap at this volume. The planned per-team evaluation was estimated at about $60 a week for 30 KBs, but that is a plan, not real spend."

**E5. How long from upload to searchable?**
"Not measured, because the rows have no timestamps for each stage. I would add them and graph the time from upload to KB_SYNCED."

**E6. How fast are the portal APIs?**
"At p50, ListKBs is 15 ms, GetKB 31 ms, RegisterKB 97 ms and UpdateKB 283 ms, with over 99.8% success. But only about 1,500 calls, so I don't lean on it."

**E7. Is the load spread across teams?**
"No. One bucket holds about 90% of the files. So '18 teams' is true for ownership, but volume comes mostly from one team."

**E8. Java Lambdas have cold starts. Does that matter?**
"Not much. The pipeline is async, so a cold start adds seconds nobody waits for. If it mattered, SnapStart would help."

### F. Security and access

**F1. Can a viewer call UpdateKB directly with curl?**
"Access is enforced at the Digital Central tenant layer. Inside the tenant, there is no per-KB owner check on the server. That was an open question in the LLD, and it matches how Console Registry works. Next step: store the owning team on KB_METADATA and check it on every write API."

**F2. Can Team A register Team B's bucket?**
"ValidateBucketAccess only proves we can read it. Fix: an expected-bucket-owner check, plus a proof like a tag or a token file in the bucket."

**F3. What are the pre-signed URL risks?**
"The server picks the key, so a user can't write into another KB's path. It expires in 60 minutes. The gap is no size limit."

**F4. What about poisoned documents or prompt injection?**
"A real RAG risk. Any team's text can end up in Parker's prompt. Today: Bedrock Guardrails on the answer, source links on answers, and a fast delete path. The planned weekly evaluation would catch quality drops. Better: scan new documents for instruction-like text, and mark chunks as quoted data in the prompt."

**F5. What about PII and malware?**
"Not scanned today. Options: GuardDuty Malware Protection for S3, and Macie or Comprehend for PII."

**F6. One team uploads something confidential. Can every Parker user see it?**
"Yes, in effect. It is one shared knowledge base, with no per-document access control at retrieval. The upload page warns users not to upload sensitive or confidential data. That is a disclaimer, not an enforced check. Bedrock's metadata filters could add per-team access later."

**F7. Is our cross-account role least privilege?**
"It needs only read and list on the team's bucket, plus decrypt if KMS is used. Teams grant it in their own bucket policy, so they can remove it at any time."

**F8. Encryption?**
"The bucket policy enforces TLS. Our raw, processed and sync-metadata buckets use SSE-S3 and block all public access, and the queues use SQS-managed KMS. For team buckets with SSE-KMS, the team grants decrypt to our role."

**F9. Who else can read the processed bucket?**
"Parker's knowledge base, and also Quick Suite, which was granted read in CR-296919939 **[CONFIRM: why]**. Anything in that bucket can show up wherever those two read it."

### G. Portal and frontend

**G1. How do you know the S3 PUT worked?**
"The S3 event moves the row from Pending to Success. If the tab closes mid-upload, the row stays Pending. After 2 minutes, the UI shows Upload Failed, so the user can try again."

**G2. Why no auto-polling? How would you build it?**
"Speed for phase 1, so we shipped a Refresh button. Next: poll with backoff, like 5, 10, then 20 seconds. Stop at a final status, and pause when the tab is hidden."

**G3. Why not WebSockets or push?**
"Overkill for phase 1. Status changes over minutes, not milliseconds, and polling with backoff is enough. If we needed push, API Gateway WebSockets or AppSync subscriptions would work."

**G4. How do you handle errors?**
"A bad kb-id used to show endless error toasts. Now it shows one error. A missing kb-id redirects to the dashboard."

**G5. How does the weblab gate work?**
"Route filtering in DigitalCentralAppLayout. Users in T1 see the /admin pages. Users in C keep the old /onboard flow. A second weblab gates the S3 tab."

**G6. How do multiple files work?**
"Each file gets its own pre-signed URL and its own PUT. Two files with the same name in one request are rejected."

**G7. Do you show upload progress?**
"No. The upload uses fetch, which can't report upload progress. I'd switch to XHR `upload.onprogress`, or axios `onUploadProgress`, since axios is already a dependency."

**G8. How would you handle very large files?**
"S3 multipart upload with a pre-signed URL per part. It can resume, and it avoids the 5 GB limit of a single PUT."

**G9. Why build inside the Admin Console and not a new app?**
"It reuses the tenant, login, navigation and permissions. Admins have one place for both console registration and knowledge bases."

**G10. What did the bug bash change?**
"A delete confirmation, a Refresh button, a redirect to the detail page after upload, delete hidden until ingestion completes, and fewer file types. Edit was cut from phase 1. One bug let a user blank out a KB's fields, and then the KB would not open."

**G11. What frontend stack?**
"React 18 and TypeScript on Katal, with Meridian 8, Amazon's design system. No Redux. Forms use react-hook-form, routing uses react-router v6, and data fetches use small hooks with a TTL cache. Tests use Jest and React Testing Library, with a 95% line-coverage gate. There is also Cypress and Nightwatch setup."

**G12. What if the S3 PUT returns 403, for example an expired URL?**
"fetch only rejects on network errors, and the code doesn't check response.ok. So a 403 is silent, and the row shows Upload Failed after 2 minutes. I'd check response.ok and show an error right away."

**G13. Does the user wait for the upload?**
"For the S3 upload, yes. The page waits for all PUTs to finish, then opens the detail page. For Parker ingestion, no. That runs in the background, and the status column shows it."

### H. Data and metadata

**H1. Which file types?**
"PDF, Word (DOC and DOCX), TXT, MD, JSON and LOG. XML, WebP and CSV were dropped after the bug bash, because they parsed badly."

**H2. Tell me about a data bug.**
"The first version read files as strings. That broke PDF and DOCX with a MalformedInputException. The fix copies bytes with S3 copyObject."

**H3. What metadata goes with each document?**
"Domain, team and source URL from the KB. Tags and a file-level source URL from the document. Plus sourceType and documentType FEDERATED_KB. A team's own metadata file is merged last."

**H4. How is the metadata used?**
"Each search does one of two things. With a sourceType filter, it filters and skips reranking. Without one, Cohere Rerank 3.5 reranks, using capabilityName. Answers can link back to the source URL. Filtering by domain and tags is planned."

**H5. Special characters in file names?**
"Allowed: letters, digits, underscore, dot and dash. Everything else becomes an underscore, because S3 uploads failed on special characters."

**H6. How is content chunked, and where are vectors stored?**
"Hierarchical chunking: 800-token parent chunks, 300-token child chunks, and 50 tokens of overlap. It is the same on all three data sources. Vectors are in OpenSearch Serverless, with Titan Text Embeddings V2."

**H10. Why hierarchical chunking?**
"Small child chunks match a question more precisely. But the model gets the bigger parent chunk, so it sees enough context to answer. The trade-off is a longer prompt."

**H11. What is hybrid search?**
"It mixes vector search, which matches meaning, with keyword search, which matches exact words. That helps with names, IDs and acronyms, like a TaskId or a country code, which vectors can miss."

**H7. A team's metadata format conflicts with yours. What happened?**
"About 22,000 customer files used Kendra's metadata format, which Bedrock rejects. The fix skips those files and merges their attributes into ours."

**H8. Who keeps content fresh?**
"The owning team. The weekly sync picks up changes and deletes from their bucket. Manual uploads stay until the team deletes or replaces them."

**H9. What about duplicate content across teams?**
"No dedup today. The reranker picks the best chunk. A content hash per file would let us spot copies."

### I. Testing, deployment and operations

**I1. What tests?**
"Unit tests on every activity. A Hydra end-to-end test in the pipeline, KbFileUploadIntegrationTest. A bug bash with 10 testers. And a weblab rollout."

**I2. Which pipelines?**
"DigitalCentralDataIngestionJavaLambda (7437491) deploys the ingestion Lambdas and the workflow. DigitalCentralRegistry (7437352) deploys the Registry service. The website has its own pipeline, DigitalCentralConsoleRegistry (7437601), as a Katal static site in us-west-2. DigitalCentralGenAIAssistant (7583510) deploys Parker."

**I3. What alarms exist?**
"The S3 sync Lambda has DLQ and Errors alarms. Since October 21 (CR-313830825), DataRefresh, DataConnector and IngestionManager do too. All are Sev-3 in prod. The portal APIs have Success, Failure and Latency metrics, with a dashboard. Still missing: alarms on DataSynchronizer and on workflow failures."

**I4. How do you roll back?**
"Turn off the weblab to hide the UI. The pipeline only touches the federated data source, so other sources are safe. Code goes back through the normal pipeline rollback."

**I5. What would you alarm on first?**
"DataSynchronizer errors, workflow FAIL rate, the count of documents stuck over an hour, and the listener's async failures."

**I6. How would you test Bedrock throttling before launch?**
"Load a big test bucket in Beta, and watch sync errors. Then replay the burst with the concurrency cap in place, and check that every document reaches KB_SYNCED."

**I7. What did you do on the Registry service's pipeline?**
"I moved it to full continuous deployment. I replaced manual approvals with health-alarm gates, added Hydra integration tests for the capabilities APIs, and fixed test discovery so they actually ran."

**I8. What did the October 21 alarm fix change?**
"Sindhu's CR-313830825. The old DLQ alarms watched the wrong dimension, so they never fired. The failure alarms emitted nothing, because the build had no AspectJ weave step. IngestionManager could not send to its DLQ. After the fix, there are working DLQ and Errors alarms on three Lambdas. DataSynchronizer is still not covered."

### J. Metrics

**J1. What is a "document" in your 112K number?**
"A row in our AssetIngestionDetails table, one per tracked file: 111,819 rows across 19 KBs. That is tracked, not indexed."

**J2. Are all of those searchable?**
"I can't claim that. The last full Bedrock scan saw about 58 thousand. Per-document status in Bedrock was not readable with my access."

**J3. How big is federated content compared to Parker's other sources?**
"About 58 thousand scanned documents, against 273 and 496 in the other two sources. That is document count, not answer share."

**J4. How many teams are really active?**
"19 KBs from 18 teams. But one bucket has about 90% of the files, and activity per team was not measured."

**J5. What is the time window?**
"Feb 1 to Oct 28, 2026. Federated traffic started July 30, so about three months of real use."

**J6. What was the baseline before federation?**
"The workflow ran 15,566 times with 99.97% success, on two small sources."

**J7. Why did workflow success fall to 39.5%?**
"Much bigger and burstier traffic hit Bedrock's limit of 10 concurrent ingest calls, and the workflow did not retry throttling. Without the 3 bulk days, success was about 78.5%."

**J8. Why 79% DataSynchronizer errors?**
"Almost all are Bedrock throttling. About 89% of them came on three bulk days: Aug 3, Oct 9 and Oct 19."

**J9. Didn't you load test?**
"Not against the Bedrock quota. The S3, SQS and Lambda part held with zero errors."

**J10. Isn't "zero DLQ" misleading?**
"Yes, unless I say both parts: zero DLQ for the front half, and failures in the Bedrock step."

**J11. 359 thousand events sounds like a lot. Is it steady traffic?**
"No. About 82% came on two bulk days, Aug 3 and Oct 9, and Oct 9 was repair work. A better steady number is the weekly sync: about 459 to 3,000 changed files per Monday."

**J12. How efficient is the weekly sync?**
"On normal Mondays it lists about 108 to 112 thousand objects and skips 99.0 to 99.7% of them as unchanged."

**J13. What are the 16,469 IN_PROGRESS documents?**
"The sync step checks status for about 75 seconds. Those were not done yet, so they were marked ERROR."

**J14. How do users know their document is in Parker?**
"The portal shows a per-source Parker Ingestion Status. It can lag Bedrock, because failed syncs and manual full jobs don't update it."

**J15. What are the 14,509 conditional-check failures?**
"Status writes that failed their condition check. I would check for two writers racing on the same item."

**J16. Was it really zero-touch?**
"For onboarding and uploads, mostly yes. For recovery, no. A person ran five full sync jobs by CLI."

**J17. Did teams set up cross-account access alone?**
"Not measured. Each team adds a bucket policy for our role. I'd say 'registered through the portal', not 'with no help'."

**J18. How fast did adoption grow?**
"First RegisterKB on July 16 and first traffic on July 30. New KBs per month: 5 in July, 13 in August, 1 in September, 0 in October. A fast ramp, then flat."

**J19. Why did adoption go flat?**
"**[CONFIRM]** Likely the first wave of interested teams onboarded in August. The sync failures in August and October may also have slowed new teams. I don't have data on why."

**J20. Did federated KB make Parker better?**
"I can't prove it. Parker's helpfulness gains in 2026 came from the pricing agent and the launch tools. Federated traffic started after most of that gain."

**J21. How would you measure answer quality for federated content?**
"The plan in the strategy doc: each team gives 10 to 15 ground-truth Q&A pairs, and a RAGAS check runs after each weekly sync. I built the RAGAS gate that this reuses."

**J22. How did you get these numbers?**
"Read-only queries in the prod account: CloudWatch metrics, SQS attributes, Step Functions metrics, DynamoDB counts, Bedrock ingestion-job stats, Logs Insights and CloudTrail. One call was denied, so per-document Bedrock status was not readable."

### K. Requirements and stakeholders

**K1. Who asked for this?**
"Product, with finance teams like Tax and Accounting as the first users in mind. The goal was to make Parker useful across DA's domains without our team as the bottleneck."

**K2. Why manual upload first?**
"It was the fastest way to unblock the first teams. It also covered teams whose files were stuck in Quick Suite Spaces. S3 sync came next, and it became the main path."

**K3. What was out of scope?**
"Quick Suite Spaces, wiki crawling, Edit KB in phase 1, per-KB authorization, and scanning for PII or malware."

**K4. What were the key requirements?**
"Self-service for non-engineers. Metadata on every document. Deletes that really remove content from Parker. Cross-account buckets with KMS. And no impact on Parker's existing sources."

**K5. How did you choose the file types?**
"From what Bedrock parses well. The bug bash showed XML, WebP and CSV gave bad results, so they were dropped."

**K6. How did teams learn to use it?**
"**[CONFIRM: onboarding doc or wiki for KB owners]**. The portal steps were kept simple: register, add a source, check status."

### L. Deadlines and timeline

**L1. What was the estimate?**
"50 dev-days, including a 10-day buffer."

**L2. What was the timeline?**
"LLD in early March 2026. Bug bash on April 16. S3 sync work in June. First RegisterKB in prod on July 16, and first traffic on July 30. Per-bucket sync fan-out in early August. The metadata fix merged October 6."

**L3. What did you cut?**
"Edit KB from phase 1. Quick Suite Spaces entirely. S3 buckets moved to the next priority, then came back as the main path."

**L4. Did you hit the date?**
"**[CONFIRM]**"

**L5. With two more weeks, what would you have added?**
"Throttle-aware retries with a concurrency cap, and alarms on sync failures. Those two would have prevented the manual re-syncs."

### M. Team and ownership

**M1. What exactly did YOU do on this?**
"My teammate Vaibhav designed and built the federated pipeline and portal. I tested it in the bug bash. My own work around it was the Registry service's deployment and monitoring, the RAGAS evaluation gate, and Parker's Launch Acceleration tool. [CONFIRM 1: add any federated KB code you wrote.]"

**M2. Who did what?**
"Vaibhav: LLD, POC, pipeline, portal pages, S3 sync. Jane Jiang: the metadata-file fix. Sindhu Gummadi: later fixes. Nitish Sekar: design input, like 'anyone uploads, only admins delete' and the naming concern. Me: bug bash, Registry service CD and alarms, RAGAS gate."

**M3. Your resume says "Architected". Did you write the design?**
"No. I should say 'contributed to' and name my part. The design doc is Vaibhav's."

**M4. How did you work with teams that onboarded?**
"**[CONFIRM: did you help any team onboard or debug a bucket?]**"

**M5. Did you review the LLD or the CRs?**
"**[CONFIRM]**"

### N. Behavioral (Leadership Principles)

**N1. Dive Deep.**
"The alarm story. A user said a menu was empty. While digging, I found that our Registry alarms could never fire, because they watched metric names that were never published. I rebuilt them on the real metrics and replayed 27 days with zero false alarms."

**N2. Ownership.**
"The Registry service's deployment. Manual approvals slowed every release. I moved it to full continuous deployment with health-alarm gates and working Hydra tests. And a year after I built the RAGAS gate, I was still fixing it."

**N3. Customer Obsession.**
"In the bug bash, I tested as a team that wants to add docs. The group's feedback led to a delete confirmation, a Refresh button, and a redirect to the detail page. **[CONFIRM 2: name one or two bugs you logged.]**"

**N4. Earn Trust.**
"I tell people the real numbers. The front half had zero errors, but the Bedrock step failed 79% of runs under bulk loads. I'd rather say that than hide it."

**N5. Insist on the Highest Standards.**
"Before I trusted the new alarms, I replayed 27 days of data to check for false alarms. I also wrote down what they would not catch."

**N6. Are Right, A Lot.**
"Calling it 'federated' set the wrong picture. Technically it is one shared knowledge base. Naming it for what it is avoids wrong expectations."

**N7. Bias for Action.**
"The team shipped with tenant-level access instead of waiting for per-KB authorization. The risk was written down, and the fix was planned."

**N8. Frugality.**
"Reuse the existing workflow. Upload straight to S3, so our API never touches file bytes. Skip unchanged files with ETags."

**N9. Disagree and Commit.**
"**[CONFIRM 6]** One option: the evaluation plan. Some wanted automatic rollback on a quality drop. The group chose 'alert the owning team', because a failure could be a stale ground truth. Only use this if you were part of that discussion."

**N10. Learn and Be Curious.**
"I learned Bedrock's direct ingest APIs and their limits, like 10 documents per call and 10 concurrent calls. That is how I understand the throttling failures." **[CONFIRM 3]**

**N11. Tell me about a failure.**
"On my RAGAS gate, I did not add alarms, and it stayed red for 100 days before we fixed it. Federated KB had the same gap: no alarm on sync errors. Now I add an alarm and an owner on day one."

**N12. Think Big.**
"The next step is a per-team quality gate after every sync, and an MCP server so other AI tools can query Parker's knowledge base."

### O. Hard follow-ups on the bullets

**O1. "Zero platform-team intervention." Is that true?**
"No. Uploads and deletes are self-service. But recovery needed a person: five full re-syncs by CLI. I removed that phrase."

**O2. "Real-time ingestion status polling"?**
"It is a Refresh button, plus a 2-minute stale check in the UI. Auto-polling is the next step."

**O3. "Role-based access control"?**
"Tenant-level View and Delete permissions. Only delete is gated, and there is no per-KB check on the server."

**O4. "Full document lifecycle"?**
"Add, replace, delete and sync work. Edit KB was cut from phase 1, and 708 documents are stuck in deletion."

**O5. Is it really federated?**
"Ownership is federated. Storage is one shared data source, because a Bedrock KB allows only 5 data sources."

**O6. 359 thousand events and zero DLQ. Isn't that misleading?**
"As a headline, yes. 82% came on two bulk days, and zero DLQ covers only the front half."

**O7. One bucket has 90% of the files. Is it really cross-org?**
"Ownership is spread across 18 teams. Volume is not. I say both."

**O8. Show me the design doc you wrote.**
"I didn't write it. Vaibhav did. I can walk you through it in depth, and tell you which parts I worked on."

**O9. Why should I believe you understand this if you didn't build it?**
"Ask me anything about the flow, the limits or the failures. I can explain why each choice was made, and what broke in prod, with numbers."

**O10. What would you do differently?**
"Load-test the Bedrock step. Retry throttling with a concurrency cap. Add a reconciler and alarms from day one. Add a DLQ on the listener, a wait loop for status, per-KB authorization, auto-polling and an upload size limit."

### P. Future

**P1. How will you check quality per team?**
"Each team gives 10 to 15 ground-truth Q&A pairs. A RAGAS check runs after each weekly sync and alerts the owning team."

**P2. What is the MCP server plan?**
"Expose Parker's knowledge base as an MCP server, so Kiro and other AI clients can query it."

**P3. How will metadata be used next?**
"Filter retrieval by domain and tags, so a payments question searches payments docs first."

**P4. How will access get stricter?**
"Store the owning team on each KB, and check it on every write API. Later, per-document access filters at retrieval."

**P5. New sources?**
"Wikis, and Quick Suite Spaces if an export API appears."

---
## 5. Technical notes, decisions and tradeoffs

### Architecture

```
Team (Admin Console, React/TS, weblab REGISTER_KB_1384775 / REGISTER_KB_S3_1415732)
  |-- RegisterKB / UpdateKB / GetKB / ListKBs / ValidateBucketAccess
  v
DigitalCentralRegistryService (Coral, Java)  --> FederatedKbDatabase (DynamoDB: KB_METADATA, DOCUMENT#, S3_BUCKET#)
  |-- returns pre-signed PUT (60 min, key {kbId}/manual-upload/{fileName})
  v
Browser PUT ----------------------------+
Team S3 bucket (cross-account, KMS)     |
  --> FederatedKbS3Sync (EventBridge weekly / Sync Now; ETag diff; 1 invoke per bucket)
                                        v
                        federated-kb-raw-store (S3)
                                        | ObjectCreated / ObjectRemoved
                                        v
                        FederatedKbS3Listener (Lambda)
                                        v
                        SQS (visibility 720 s, maxReceive 3 -> DLQ)
                                        v
                        FederatedKbIngestion (Lambda, batch 10, partial batch failure)
                          - metadata from FederatedKbDatabase
                          - row in AssetIngestionDetails, upload status Pending -> Success
                          - one manifest per batch
                                        v
                        IngestionManager (Lambda) -> AssetIngestionWorkflow (Step Functions)
                          DataPreprocessor -> Choice(delete?) -> Choice(docs?) -> DataSynchronizer
                          retries: Lambda errors 2 s, RetryableLambdaException 5 s, 6 tries, x2
                          ends: SYNCED | NO_DOCUMENTS_TO_SYNC | FAIL
                                        v
                        DataSynchronizer -> Bedrock IngestKnowledgeBaseDocuments / DeleteKnowledgeBaseDocuments
                          10 docs per call, 10 concurrent calls max; status check 5 x 15 s
                          -> KB_SYNCED or ERROR in both tables
                                        v
                        Bedrock KB (federated data source; hierarchical chunks 800/300; Titan Embed V2; OpenSearch Serverless)
                          -> Parker retrieval (HYBRID search 10 -> Cohere Rerank 3.5 -> top 4 above 0.41)
```

### Components

| Component | Package | Job |
|---|---|---|
| Admin Console KB pages | DigitalCentralConsoleRegistryWebsite | Register, upload, connect bucket, status, delete |
| KB APIs | DigitalCentralRegistryService, DigitalCentralRegistryModel (Smithy) | RegisterKB, UpdateKB, GetKB, ListKBs, ValidateBucketAccess |
| API infra | DigitalCentralRegistryServiceCDK | Service, table, alarms |
| Tenant permissions | DigitalCentralService | BRASS BatchIsAuthorized, `dc-uops-token` |
| Pipeline Lambdas | DigitalCentralDataIngestionJavaLambda | Listener, Ingestion, IngestionManager, DataPreprocessor, DataSynchronizer, S3Sync |
| Pipeline infra | DigitalCentralDataIngestionJavaLambdaCDK | Buckets, queue, DLQ, workflow, schedules, alarms |
| Pipeline tests | DigitalCentralDataIngestionJavaLambdaTests | Hydra KbFileUploadIntegrationTest |
| Parker | DigitalCentralGenAIAssistant (+CDK) | Retrieval and answers |
| Quality gate | DigitalCentralGenAIEvaluationLambda, DigitalCentralEvaluationLambdaTests | RAGAS scores (yours) |

### Decisions and tradeoffs

| Decision | Options | Chosen | Why | Cost of the choice |
|---|---|---|---|---|
| Source of content | Quick Suite Spaces, S3, manual upload | Manual upload, then S3 | Spaces had no export API | Wikis still not covered |
| KB shape | One KB per team, one shared KB | One shared KB, one federated data source | 5 data sources max; comparable scores; one call | No hard isolation between teams |
| Where files live | Index team buckets, copy to ours | Copy to ours | Data source limit; our metadata; control deletes | Storage and a copy step |
| Event intake | S3 -> Lambda, S3 -> SQS, S3 -> Lambda -> SQS, EventBridge | S3 -> Listener Lambda -> SQS | Clean message, shared by the sync path | Extra hop; no listener DLQ |
| Intake code | Extend DataConnector, new Lambda | New Lambda | Single responsibility, small blast radius | One more Lambda to run |
| Workflow | New workflow, reuse | Reuse AssetIngestionWorkflow | Saves weeks | Coupling; old retry list missed throttling |
| Bedrock call | StartIngestionJob, IngestKnowledgeBaseDocuments | Per-document ingest | Per-doc status, no one-job lock | 10-concurrent quota became the bottleneck |
| Status check | Poll in Lambda, SFN wait loop | Poll in Lambda (5 x 15 s) | Simple | 16,469 docs falsely marked ERROR |
| Upload | Base64 through API, pre-signed URL | Pre-signed PUT, async | Payload limits; user does not wait | No size limit; status needs a stale check |
| Status in UI | Auto-poll, push, Refresh | Refresh button + 2-min stale check | Speed for phase 1 | Not real-time |
| Access | Per-KB roles, tenant permissions | Tenant Can View / Can Delete | Reuse existing model; ship faster | No per-KB check on the server |
| Sync | Full copy, ETag diff; one run, per-bucket | ETag diff, one invoke per bucket | Cost; no starvation | Multipart ETags can cause extra copies |
| ETag store | DynamoDB, processed bucket, separate bucket | Separate sync-metadata bucket | Bedrock indexes everything in processed | One more bucket |
| Data model | Many tables, one table with prefixes | One table | One query for GetKB | ListKBs is a scan |
| Quality check | Auto rollback, alert | Alert the owning team | A failure may be a stale ground truth | Bad content can stay until fixed |
| Sync cadence | Daily, weekly | Weekly | Evaluation LLM cost | Changes wait up to a week (unless Sync Now) |
| Phase 1 scope | Full CRUD, cut Edit | Cut Edit | Ship working pieces | "Full lifecycle" is not quite true |

### Known gaps (good "what would you improve" material)

1. ThrottlingException is not retried. No concurrency cap on the Bedrock step.
2. No alarm on DataSynchronizer errors or workflow failures.
3. No reconciler for PROCESSED, ERROR or DELETION_PENDING rows.
4. The 75-second status check marks slow documents as ERROR.
5. Status table writes can race (14,509 conditional-check failures).
6. The listener Lambda has no DLQ or on-failure destination on mainline, and the weekly ETag sync will not re-copy a file whose event was lost.
7. No per-KB authorization on the server.
8. No bucket-ownership proof on registration.
9. No upload size limit, and no PII or malware scan.
10. No per-stage timestamps, so upload-to-searchable time is unknown.
11. Status refresh is manual.
12. ListKBs is a scan.
13. The upload code does not check `response.ok`, so a failed S3 PUT is silent for 2 minutes.
14. The raw bucket expires files after 14 days, so stuck uploads must be re-run within two weeks.

---

## 6. Metrics with justification

All AWS numbers were read on 2026-10-28 in prod account 329599655856, us-east-1, with role `IibsAdminAccess-DO-NOT-DELETE`, read-only calls only. Nothing was changed. The window is Feb 1 to Oct 28, 2026, unless noted. Federated traffic started July 30, 2026.

### Metrics to use in the interview

| # | Metric | Value | Window | Source / method | Confidence | How to say it |
|---|---|---|---|---|---|---|
| 1 | KBs, teams, domains | 19 KBs, 18 teams, 9 domains (Marketing, Commerce, Catalog & Pricing, Data & Analytics, CX, Accounting, Payments, Royalty & Contracts, Other) | as of Oct 28 | DynamoDB FederatedKbDatabase KB_METADATA rows | High | "19 knowledge bases from 18 teams in 9 domains" |
| 2 | Cross-account buckets | 20, all Active; 18 of 19 KBs have one; 2 manual-upload sources | as of Oct 28 | S3_BUCKET# and DOCUMENT# rows | High | "most teams connect an S3 bucket" |
| 3 | Federated share of corpus | ~58K scanned docs vs 273 (main) + 496 (service docs) | last full job | Bedrock ingestion-job stats | Medium (scanned, not proven indexed) | "by far the largest source" |
| 4 | Tracked files | 111,819 AssetIngestionDetails rows | as of Oct 28 | DynamoDB count | High | only as "tracked", never "indexed" |
| 5 | Volume skew | one bucket = 100,731 of 112,426 files (~90%) | sync logs | Logs Insights on FederatedKbS3Sync | High | "volume is mostly one team" |
| 6 | S3 events through SQS | 358,906 sent = received = deleted | Feb 1 – Oct 28 | AWS/SQS | High | only with the bulk-day caveat |
| 7 | Queue wait | oldest message 18 s max | same | AWS/SQS ApproximateAgeOfOldestMessage | High | "never backed up" |
| 8 | DLQ | 0 messages ever in the ingestion DLQ | same | AWS/SQS | High | "zero DLQ in the front half" |
| 9 | Front-half errors | Listener 358,906 runs, 0 errors; Ingestion 40,222 batch runs, 0 errors | same | AWS/Lambda | High | "zero Lambda errors before Bedrock" |
| 10 | Bulk days | ~82% of events on Aug 3 and Oct 9; Aug 3 = 130,612 events | daily | AWS/SQS daily sums | High | "traffic is bursty" |
| 11 | ETag skip rate | 99.0–99.7% skipped; ~108–112K listed; 459–2,993 copied | normal Mondays | Logs Insights | High | "skips 99% of files" |
| 12 | Repair re-copy | 189,775 objects re-copied on Oct 9 | Oct 9 | Logs Insights | High | Q&A only |
| 13 | Adoption | first RegisterKB Jul 16; first traffic Jul 30; new KBs Jul 5, Aug 13, Sep 1, Oct 0 | Jul – Oct | CloudWatch; DynamoDB CreatedAt | High | "fast ramp, then flat" |
| 14 | Baseline before federation | 15,566 workflow runs, 99.97% success | Feb – Jul | AWS/States | High | Q&A only |
| 15 | Workflow success after launch | 39.5% (78.5% without 3 bulk days) | Jul 30 – Oct 28 | AWS/States | High | Q&A only |
| 16 | Sync step errors | 31,537 of 39,747 DataSynchronizer runs (79.3%) | same | AWS/Lambda | High | "the Bedrock step was the weak spot" |
| 17 | Error cause | Bedrock ThrottlingException: rate limit, and "concurrent IngestKnowledgeBaseDocuments and DeleteKnowledgeBaseDocuments requests can't exceed (10)" | same | Logs Insights | High | "a quota of 10" |
| 18 | Bulk share of errors | ~89%: Aug 3 11,275; Oct 9 14,682; Oct 19 2,068 | same | AWS/Lambda daily | High | "mostly on 3 bulk days" |
| 19 | Manual intervention | 5 full ingestion jobs by aws-cli (Aug 17; four on Oct 9, one stopped) | Aug – Oct | CloudTrail StartIngestionJob | High | "a person re-synced by hand" |
| 20 | Aug 17 job | 21,689 of 56,594 docs failed (~38%) | Aug 17 | Bedrock ingestion-job stats | High | "a metadata bug, fixed in CR-309660807" |
| 21 | Metadata bug side effects | 50,546 orphan `.metadata.json.metadata.json` files; ~22,000 Kendra-format files | Aug – Oct | S3 and logs | Medium | Q&A only |
| 22 | Status check cutoff | 16,469 IN_PROGRESS at cutoff (written ERROR); 40,536 INDEXED; 132 FAILED | last 120 days | Logs Insights | High | "75 seconds was too short" |
| 23 | Internal status | AssetIngestionDetails: 90% PROCESSED, 9% KB_SYNCED | as of Oct 28 | DynamoDB | High | "status lags Bedrock" |
| 24 | Status write races | 14,509 ConditionalCheckFailedException | window | Logs Insights | High | Q&A only |
| 25 | Stuck deletes | 708 docs in DELETION_PENDING | as of Oct 28 | DynamoDB | High | "delete needs a retry path" |
| 26 | Handled misses | 27,058 "Object not found" log lines | window | Logs Insights | High | Q&A only |
| 27 | Portal API latency (p50) | ListKBs 15 ms, GetKB 31 ms, RegisterKB 97 ms, UpdateKB 283 ms; 99.8%+ success | ~1,500 calls total | Registry service metrics | High (low volume) | Q&A only |
| 28 | Bug bash | 31 bugs, 10 testers, 17 P0 | Apr 16 2026 | Quip 0Vl8AW78xbnN | High | "31 bugs before launch" |
| 29 | Alarms on sync | none on DataSynchronizer errors or workflow failures | Oct 28 | `describe-alarms` | High | gap |
| 30 | Throttling fix | none shipped | as of Oct 28 | commit history | High | "proposed, not shipped" |
| 31 | Evaluation cost plan | ~$60 a week for 30 KBs (15 questions each) | plan | Quip fhrNAUV6PIPH | Low (estimate) | "estimated, not measured" |

### What the data can and cannot show

- **It can show** that the front half (S3, SQS, two Lambdas) was reliable under bursts, that teams across 9 domains adopted it, and that the weekly sync is cheap.
- **It cannot show** upload-to-searchable time (no per-stage timestamps), per-document Bedrock status (`bedrock:ListKnowledgeBaseDocuments` was denied), activity per team, cost, or any effect on answer quality.
- "18 teams" is true for ownership. About 90% of files come from one bucket.
- Counts differ by source: 111,819 tracked rows, 112,426 listed objects, ~58K scanned by Bedrock. Always name which one you mean.

### Do not claim

- "Zero platform-team intervention".
- "359K events and zero DLQ" as a headline.
- "112K documents indexed".
- "1.7 s ingestion latency" (about 41% of workflow runs exit at NO_DOCUMENTS_TO_SYNC, so it is not upload-to-searchable time).
- Parker helpfulness 42.4% to 88.9% (it came from the pricing agent and launch tools).
- 143,263 Parker responses (95.4% came from the LA launch-summary card).
- "$60 a week" as real spend.

---

## 7. Review log

| Round | Critic | Found | Fixed |
|---|---|---|---|
| 1 (Oct 28) | Fact-checker and strict interviewer, on the first draft | "Backend checks too" was false; "real-time polling" was a Refresh button; 4 hops missing from the chain; "minutes", "10 engineers" and "rerank by domain" had no source | Access and polling reworded; full chain with real numbers; unsourced numbers removed |
| 2 (Oct 28) | Same two | "Bedrock ingestion job" was wrong (it is per-document ingest); the 75 s poll gives false ERRORs; no bucket-ownership check; sync fan-out came after launch; 18 new questions | All fixed and merged |
| 3 (Oct 28) | Metrics fact-checker, strict interviewer, final checker | Ownership: Vaibhav wrote it; "zero intervention" false; 82% of events on 2 bulk days; Aug 17 was a metadata bug, not throttling; users never see PROCESSED; no throttling fix shipped; EP did not ask for S3 sync | Bullets rewritten; metrics split into "use" and "don't use"; 32 metrics questions added |
| 4 (Nov 2) | Fact-checker on this merged file, against the Oct 28 final and mainline code | 38 findings (12 high). The browser waits for the S3 PUTs, so "async" applies to ingestion only. The speech reused "359K events / zero DLQ" and "58K documents" without caveats, and said "checks until indexed" (it is 75 s). File types include DOC and LOG. The listener still has no DLQ, and the ETag sync won't recover a lost event. Reranking and the sourceType filter never run together. The raw bucket expires files in 14 days. Alarm facts were out of date after CR-313830825. "I own" was stronger than the evidence. Speech was ~840 words. 10 open items resolved from code | All 38 applied. Speech cut to ~650 words. Added G12, G13, H10, H11, F9, I8. 9 [CONFIRM] items closed with code evidence |

---

## 8. Things only you can answer [CONFIRM]

1. What did you build for federated KB beyond the bug bash, if anything? Name the component and the CR.
2. Which bugs did you log in the bug bash? Pick one or two you can describe.
3. Did you do the throttling analysis yourself, or did you first see it in this prep?
4. Were all 17 P0 bugs fixed before launch?
5. Did the team ask for a higher Bedrock quota, or file a ticket for throttle retries and sync alarms?
6. A real Disagree and Commit story. Were you in the "alert vs rollback" evaluation discussion?
7. Did the project hit its date? How was the 50 dev-day estimate tracked? (L4)
8. Did you help any team onboard or debug a bucket? (M4)
9. Why did adoption go flat in September and October? (J19)
10. Why was Quick Suite given read access to the processed bucket in CR-296919939? (F9)
11. Is DigitalCentralRegistry really the Mons app name for the website? (The pipeline is DigitalCentralConsoleRegistry, 7437601.)
12. Did you review the LLD or the federated KB CRs? (M5)

Resolved by the round 4 critic from code (no longer open): SQS type (standard), workflow type (Standard), listener DLQ (none on mainline), website pipeline (7437601), chunking and vector store (hierarchical 800/300, OpenSearch Serverless), bucket encryption (SSE-S3), upload progress (none), frontend stack (react-hook-form, Jest), upload disclaimer.

---

## 9. Sources

Quip (primary): Federated KB LLD lUZ4AWbZuZ1P · Federated Data Sources UI Flow & Access Control x6JOAjhY5NOy · KB Federation & Evaluation Strategy fhrNAUV6PIPH · Federated KB Portal Bug Bash 0Vl8AW78xbnN · DC Strategy 29K7AHvriHAX · DC How is it Built ICnFAvwASHEZ · Parker Onboarding Guide SlPFA2w1oKNj · Parker Conversation Analysis CxkzApg98aGw · Parker Launch Assist TDD VSFKAvWJs3FF · Parker Test Strategy c9XWAcuSIP6h · Conversation History LLD d4EnAuhNVhaM · Multi-turn 7ydZAM9P6wAk · Model/KB/Evaluation 5QnhAJ6NOVET · Expanding Tools UrYGAayykC2F (all at https://quip-amazon.com/<id>).

Quip (linked): Data Ingestion Pipeline LLD MvvxAf7PooY4 · GenAI Ecosystem Mental Model vZ6mAQNmFzm6 · Federated KB POC JXN6ARMbfKbF · Access Control LLD BPe4Ay4coRg1 · Tenant Onboarding Guide A9jmA0XTFQty · Feature Gating GUzbAzfruj42 · Parker Evaluation Strategy H2A2AS00PUKZ · Chatbot Implementation Strategy c1GxANM1bn4B.

CRs: CR-309660807 (metadata fix, Jane) · CR-294857363 (sync concurrency cap) · CR-314994308 (empty list attributes) · CR-313242936 (data-refresh ARN) · CR-313830825 (metrics, DLQ grant, alarms) · CR-253899062, CR-253633205, CR-309931708 (yours, Registry service) · CR-309363745, CR-253674620, CR-309431578 (yours, Parker eval).

Pipelines: DigitalCentralDataIngestionJavaLambda (7437491) · DigitalCentralRegistry (7437352) · DigitalCentralConsoleRegistry (7437601, the website) · DigitalCentralGenAIAssistant (7583510).

Code checked in round 4 (mainline): DigitalCentralDataIngestionJavaLambdaCDK `lib/stacks/lambda/federatedKbS3ListenerStack.ts`, `federatedKbIngestionStack.ts`, `federatedKbS3SyncStack.ts`, `lib/stacks/s3/federatedKbBucketStack.ts`, `lib/stacks/workflow/assetIngestionWorkflowStack.ts` · DigitalCentralConsoleRegistryWebsite `src/components/admin-console/add-sources/AddSourcesForm.tsx`, `src/constants.ts`, `package.json` · DigitalCentralGenAIAssistantCDK `lib/bedrockStack.ts` · DigitalCentralGenAIAssistant `config.py`, `services/knowledge_base.py`. More CRs: CR-310646237 (Parker on Sonnet 4.6), CR-296919939 (Quick Suite read on processed bucket).

AWS docs: [IngestKnowledgeBaseDocuments API reference](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_IngestKnowledgeBaseDocuments.html) (1 to 10 documents per call).

Prod resources: Bedrock KB 7WJPS2ECVB; data sources federated OEAYFXCNYJ, main NBD9ABBBCV, service docs XSAEGVXHQU; tables FederatedKbDatabase, AssetIngestionDetails; buckets federated-kb-raw-store- and federated-kb-processed-store-329599655856-us-east-1-prod.

Earlier drafts: `/Users/nvchinta/Downloads/final.md` (Oct 28 metrics final). Memory index: `/Users/nvchinta/.kiro/crew/workspace/memory/projects.md`.
