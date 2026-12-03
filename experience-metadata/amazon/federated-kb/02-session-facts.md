# Federated KB: session facts

Sources: pinned session `federated-kb.md` (7 user and 19 assistant messages, 2026-10-28 to 2026-11-05), memory `projects.md` (Federated KB section and the 2026-11-04 RAGAS confirmations), dated notes 2026-10-28, 11-02, 11-04, 11-05, 11-24, the prep doc `federated-kb-pipeline-portal.md`, and my own code and doc checks on 2026-12-02.

## 1 Confirmed by the user

The session holds requests, not factual confirmations about Federated KB. I found no message where nvchinta states what he built in this project. These are the only things he stated or chose:

| Date | Session | What he said or chose |
|---|---|---|
| 2026-10-28 | federated-kb | Gave the 2 resume bullets and the references (Quip LLD, UI flow, strategy, bug bash; pipelines DigitalCentralGenAIAssistant, DigitalCentralRegistry, DigitalCentralDataIngestionJavaLambda; vibhuvt activity page). Asked for a speech in simple intermediate English, STAR plus lessons learned, a question bank, and recursive critic review. |
| 2026-10-28 | federated-kb | Asked what Digital Central, the existing Step Function, the Admin Console, tenant permission and the EP team are. Asked for prod metrics read with role IibsAdminAccess-DO-NOT-DELETE, no edits to resources, and for every Quip, package and pipeline to be saved to global memory. |
| 2026-11-02 | federated-kb | Asked for the complete explanation in the interview-prep folder using the RAGAS doc format. |
| 2026-11-04 | federated-kb | Asked for one frontend and one backend resume bullet with strong action verbs and numbers; then shorter, without bug counts; then used his action-verbs PDF. |
| 2026-11-05 | federated-kb | Asked the bullets to mention status tracking, sound technically challenging, and use good English and format. |
| 2026-11-04 | RAGAS session (memory projects.md) | Confirmed the cause of the 100-day RAGAS red streak: federated KB self-service onboarding added retrieval noise (beta Titan embeds 12.2K in May to 79.7K in June 2026) and the evaluation path had no prod reranker. This links Federated KB to the RAGAS project. |

## 2 Corrections made during prep (wrong, then right)

| # | Wrong | Right | Where it changed |
|---|---|---|---|
| 1 | First speech (2026-10-28) said "I owned it end to end: the POC, the LLD, the APIs, the pipeline, the infra, the tests and the launch". | Every code commit and the LLD task table name vibhuvt (Vaibhav Tyagi). nvchinta appears as bug-bash tester. The speech now says "we" and uses "I" only for bug-bash testing and Registry service work. | Final prep doc section 0.1 |
| 2 | "EP team asked for S3 sync" | No source says so. EP is only an example of a team with docs in S3 (LLD appendix). | Session, second answer |
| 3 | "real-time ingestion status polling" | A Refresh button calls GetKB again, plus a 2-minute stale-upload rule computed in the UI. | Prep doc section 0.3 |
| 4 | "role-based access control" | Tenant-level Can View and Can Delete on "Admin Console", not per KB, and no server-side check. | Prep doc section 0.3 |
| 5 | "zero platform-team intervention" | False: a person ran 5 full ingestion jobs (Aug 17, Oct 9) by aws-cli. Teams also add bucket policies. | Prep doc section 0.2 |
| 6 | "Bedrock ingestion job" (StartIngestionJob) | Per-document IngestKnowledgeBaseDocuments, 10 per call. The code has `syncDataSourceToKB` (StartIngestionJob) in `BedrockAgentProxy`, but the synchronizer does not call it. | Review round 2 |
| 7 | The Aug 17 failure was Bedrock throttling | It was a customer `.metadata.json` bug: 21,689 of 56,594 failed with "No metadata was provided in metadata file". Throttling is a separate story (79.3% of DataSynchronizer runs, 3 bulk days). | Review round 3, CR-309660807 |
| 8 | "Backend checks access too" | No per-KB or permission check in `UpdateKBActivity`. | Review round 1 |
| 9 | "Upload is async" (whole upload) | The browser awaits all S3 PUTs. Only ingestion into Parker is background. | Review round 4, confirmed in `AddSourcesForm.tsx` |
| 10 | File types PDF, TXT, MD, DOCX, JSON | `.txt .md .pdf .doc .docx .json .log` (`constants.ts`). | Review round 4 |
| 11 | Listener Lambda has a DLQ | None; listener throws on a send error. | Review round 4 |
| 12 | Reranking and sourceType filter shown as combined | In `retrieve_knowledge` they are exclusive: filter, or else rerank. | Review round 4 |
| 13 | Session Q49 "Disagree and Commit": "I proposed automatic rollback" | The 2026-07-23 alignment meeting attendee list in Quip fhrNAUV6PIPH does not include nvchinta. The decision was audit-and-notify, not rollback. Prep doc CONFIRM 6 is still open. | Not corrected in prep doc by evidence; flagged here |
| 14 | Prep doc "ValidateBucketAccess" is an API | Not on mainline as of 2026-12-02 (see section 3). | New, this check |
| 15 | Prep doc "31 bugs, 17 P0" | Quip table has 31 rows; counted 14 P0, 13 P1, 4 N/A priority, and all 14 P0 rows marked Fixed. 10 distinct reporters. The "17" is not supported by the table I read. | New, this check |
| 16 | Prep doc: "The browser calls GenerateUploadUrl per file" (bug bash wording) | One `UpdateKB` call with action `GENERATE_UPLOAD_URL` and a list of files returns one URL per file. | New, this check |

## 3 Ownership facts

| Fact | Evidence |
|---|---|
| vibhuvt owns every row of the LLD task table except the two operational-excellence rows (integration tests, alarms), which have no owner named | Quip lUZ4AWbZuZ1P appendix |
| vibhuvt authored CR-294857363 (fan-out sync), all Lambda and CDK pipeline commits, Smithy model and Registry KB activities, portal pages | commit logs read 2026-12-02 |
| jianyume authored CR-309660807 and the Chorus analysis k2rT1i6F8S7B | CR header, Chorus doc |
| sindhugi authored CR-313242936, CR-313830825, CR-314994308 | CR headers |
| jainrain authored CR-296919939 | CR header |
| nvchinta approved CR-313242936 (approval rule shows 2/1 granted: jainrain and nvchinta) | CR header |
| nvchinta logged bug 6 in the bug bash (sorting by KB name; Potential Bug, P1, Fixed) | Quip 0Vl8AW78xbnN |
| nvchinta owns the Registry service CD (CR-253899062), its Hydra tests (CR-253633205) and alarm rebuild (CR-309931708); the Registry service serves the KB APIs | prep doc, store CRs |
| Registry-side hosting facts: `RegisterKB`, `UpdateKB`, `GetKB`, `ListKBs` are in `DigitalCentralRegistryService`; the service name in Smithy is `DigitalCentralRegistry` | Model `main.smithy`, `@Service("DigitalCentralRegistry")` |
| Product priority came from "Hesham" (first name only) | LLD comments |

## 4 Numbers the user gave or approved

The user did not give numbers. He asked for numbers in the resume bullets, and the assistant supplied these from the prep doc (AWS reads on 2026-10-28). They were shown to him on 2026-11-04 and 11-05; he asked for rewrites but did not question the figures.

| Number | Used in | Source in prep doc |
|---|---|---|
| 18 teams, 19 knowledge bases, 9 domains | Frontend bullet | DynamoDB KB_METADATA |
| 20 cross-account S3 buckets | Backend bullet | S3_BUCKET# rows |
| ~58K documents, "75x" the earlier sources (273 + 496 = 769 scanned elsewhere; 58K / 769 is about 75) | Backend bullet | Bedrock ingestion-job stats (scanned, not proven indexed) |
| 99% of unchanged files skipped | Considered for the backend bullet; not used in the 2026-11-05 version | Logs Insights |
| Latest bullets (2026-11-05): Frontend "Built a React/TypeScript self-service portal with pre-signed direct-to-S3 uploads, upload-to-index status tracking and tenant-scoped access control. It enabled 18 teams to onboard 19 knowledge bases across 9 domains." Backend "Engineered an event-driven ingestion pipeline (S3, SQS, Lambda, Step Functions, Bedrock KB) that tracks each document's index status in DynamoDB. It integrated 20 cross-account S3 buckets and expanded Parker's corpus 75x to ~58K documents." | Memory history 2026-11-05 | |

Risk noted in the session and prep doc: the code history names vibhuvt as author, so "Built" and "Engineered" need nvchinta's own contribution to be true. Also, "upload-to-index status tracking" is a manual Refresh button, and the code does not poll.

## 5 Open questions still unanswered

CONFIRM items from prep doc section 8. Status checked against later sessions and today's reading. No later session in memory answers items 1 to 12.

| # | Question | Status 2026-12-02 |
|---|---|---|
| 1 | What did you build beyond the bug bash? Name the component and the CR. | Open. No later session answers it. Code history shows none. |
| 2 | Which bugs did you log in the bug bash? | Answered by the doc: bug 6 (sorting by KB name). nvchinta should confirm it is his and add any not recorded in the table. |
| 3 | Did you do the throttling analysis yourself? | Open. |
| 4 | Were all 17 P0 bugs fixed before launch? | Partly answered: the table shows 14 P0 rows, all Fixed. "17" is not in the table I read. |
| 5 | Did the team ask for a higher Bedrock quota or file a ticket for retries and alarms? | Open. No ticket found in the CRs read. |
| 6 | A real Disagree and Commit story (alert vs rollback) | Open. Not an attendee of the 2026-07-23 meeting per the doc. |
| 7 | Did the project hit its date? How was the 50 dev-day estimate tracked? | Open. LLD table marks all rows Completed with buffer 10. |
| 8 | Did you help any team onboard or debug a bucket? | Open. |
| 9 | Why did adoption go flat in September and October? | Open. |
| 10 | Why did Quick Suite get read access in CR-296919939? | Answered from the CR: Quick Suite needs processed documents for DC spaces KB and analytics; the bucket policy trusts the central Quick Suite service role with session-tag conditions. |
| 11 | Is DigitalCentralRegistry the Mons app name of the website? | Partly: Smithy service and `@Service` name are `DigitalCentralRegistry`; the website README calls the app "Admin Console (DigitalCentralConsoleRegistry)". Mons app name not verified. |
| 12 | Did you review the LLD or the federated KB CRs? | Partly: he approved CR-313242936 (author sindhugi). No LLD comments by nvchinta found in the 4 core Quip docs. |

New questions from today's checks:

| # | Question |
|---|---|
| N1 | Was `ValidateBucketAccess` removed, never merged, or renamed? Who decided? |
| N2 | Is the "17 P0" count from a later version of the bug bash doc or a miscount? |
| N3 | Does KB delete (RegisterKB Delete, DDB only) leave documents in Bedrock by design? |
| N4 | Is the 14,509 ConditionalCheckFailedException linked to status writes for synced-bucket documents (inferred, DAO not read)? |

## 6 Session log

| Date | Asked | Produced |
|---|---|---|
| 2026-10-28 18:09 | Explain 2 resume bullets: STAR, lessons, question bank, critic review | v1 prep (two review rounds), including a speech in "I" voice for work the code history assigns to vibhuvt |
| 2026-10-28 18:27 | Define Digital Central, the Step Function, Admin Console, tenant permission, EP team; add metrics from prod; save every doc, package and pipeline to global memory | 6 helpers; answers to the 5 questions; 31 metrics with sources; index added to `memory/projects.md`; final doc written to scratch and downloads |
| 2026-11-02 20:35 | Full explanation in the interview-prep folder, same format as RAGAS doc | `interview-prep/federated-kb-pipeline-portal.md` (4 critic rounds, 38 findings fixed, 171 questions, 31 metrics) |
| 2026-11-04 18:12 | Frontend and backend resume bullets with numbers | Two bullets with bug-bash figures |
| 2026-11-04 18:20 | Shorter, no bugs or P0, verbs from the MIT list | Two shorter bullets |
| 2026-11-04 20:25 | Used his PDF of action verbs | Built / Engineered bullets |
| 2026-11-05 18:17 | Mention status tracking, sound technically challenging, polished English | Final bullets (see section 4) |
| 2026-11-04 (RAGAS thread) | Answered RAGAS CONFIRM items | Added federated KB onboarding as the cause of the 100-day red streak |
| 2026-11-24 | Research on TVOD federated workflow in LA | Different project (Launch Acceleration "federated" workflows); not Federated KB |
