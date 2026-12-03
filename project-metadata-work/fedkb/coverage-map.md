# Coverage map (fedkb)

Prep file: federated-kb-pipeline-portal.md. Files: 00 = 00-context.md, 01 = 01-ingestion-pipeline-part-1.md (sections 1 to 9) and 01-ingestion-pipeline-part-2.md (sections 10 to 22), cited as 01 with a section number, 02 = 02-self-service-portal.md, G = glossary.md.

| Prep file | Section or question | Topic | Where covered | Status |
|---|---|---|---|---|
| prep | Title, resume bullets | The two bullets | README | covered |
| prep | Speaker line, how to use this file | Who speaks, how to use | not content | skipped: ownership or coaching |
| prep | 0 Read this first | Bullets versus evidence | 01 s22, 02 s22, 02 s11 | covered |
| prep | 0.1 Who built what | Authorship table | none | skipped: ownership or coaching |
| prep | 0.2 Bullet 1 vs evidence | Federated word, 19 KBs, lifecycle, zero intervention | 01 s1, s17, s18, s22 | covered |
| prep | 0.3 Bullet 2 vs evidence | Pre-signed upload, no polling, tenant access | 02 s1, s9.2, s9.5, s9.6, s22 | covered |
| prep | 0.4 Suggested accurate bullets | Reworded bullets, claims to avoid | 01 s17 (claims not supported), s22 | covered |
| prep | 1 The 60-second version | System overview | 01 s1, 00 s2 | covered |
| prep | 2 Main STAR speech: Situation, Task, Action, Result, Lessons | Story of the project | 00 s2, 01 s2, s9, s17, s21 | covered |
| prep | 2B Portal-only STAR | Portal summary and result | 02 s1, s16, s17, s21 | covered |
| prep | 3 Deep-dive notes | Intro | 00, 01, 02 | covered |
| prep | 3.1 The basics | Portal, Parker, workflow, admin console, tenant permission, EP team | 00 s1-s2, 01 s2, s4, 02 s2, s9.6, G | covered |
| prep | 3.2 The pipeline step by step | Ingestion steps, direct ingest | 01 s9.1, s9.4 | covered |
| prep | 3.3 Delete and replace | Delete and replace | 01 s9.2 | covered |
| prep | 3.4 S3 bucket sync | Bucket sync | 01 s9.3, s8 | covered |
| prep | 3.5 The portal | Pages, flags, upload, status, checks, metrics | 02 s5-s9, s15 | covered |
| prep | 3.6 The data model | Table design | 01 s6 | covered |
| prep | 3.7 Metadata | Metadata sources and use | 01 s6, s9.5 | covered |
| prep | 3.8 Failure stories A to D | Throttling, metadata bug, status drift, poll window | 01 s16 | covered |
| prep | 3.9 Your own related stories | Registry alarms, continuous deployment, RAGAS gate | 01 s13, s14, s15, s16, s20 (facts only) | covered |
| prep | 4 Question bank intro rule | Speaking rule | none | skipped: ownership or coaching |
| prep | A1 | What the portal is | 00 s1 | covered |
| prep | A2 | Parker and RAG | 00 s2, G | covered |
| prep | A3 | Bedrock knowledge base | 00 s2, G | covered |
| prep | A4, A5 | Federated meaning, why needed | 01 s1, s2 | covered |
| prep | A6, A7, A8 | Admin console, tenant permission, groups | 02 s2, s9.6 | covered |
| prep | A9 | Engineering productivity team | 01 s4 | covered |
| prep | A10 | Existing workflow | 01 s2 | covered |
| prep | A11 | Feature flag | 02 s8, s9.7, G | covered |
| prep | A12 | Users | 00 s3 | covered |
| prep | B1 | Full path | 01 s5 diagram | covered |
| prep | B2 | One shared knowledge base | 01 s9.6, s18 | covered |
| prep | B3 | New intake Lambda | 01 s18 | covered |
| prep | B4 | Listener Lambda before SQS | 01 s9.1, s18, s19 | covered |
| prep | B5 | Why SQS | 01 s18 | covered |
| prep | B6 | EventBridge for S3 events | 01 s18 | covered |
| prep | B7 | Reuse the workflow | 01 s18 | covered |
| prep | B8 | Why Step Functions | 01 s18 | covered |
| prep | B9 | Manifest | 01 s9.1, s18 | covered |
| prep | B10 | Copy files | 01 s18 | covered |
| prep | B11 | Portal and pipeline link | 00 s6, 02 s5 | covered |
| prep | B12 | Async upload | 02 s18 | covered |
| prep | B13 | Workspace product dropped | 01 s3, s18 | covered |
| prep | B14 | What to change | 01 s19 | covered |
| prep | C1 | Visibility timeout | 01 s8, s10 | covered |
| prep | C2 | Partial batch failures | 01 s10 | covered |
| prep | C3 | Failing message | 01 s10 | covered |
| prep | C4 | Standard or FIFO | 01 s10 | covered |
| prep | C5 | Ingest versus job | 01 s9.4 | covered |
| prep | C6 | Bedrock limits | 01 s3, s16 | covered |
| prep | C7 | Step Functions retries | 01 s8, s10 | covered |
| prep | C8 | Standard or Express | 01 s8 | covered |
| prep | C9 | DynamoDB design | 01 s6 | covered |
| prep | C10 | ETags in a separate bucket | 01 s9.3, s18 | covered |
| prep | C11 | Bucket policy | 01 s9.3 | covered |
| prep | C12 | ETag gotchas | 01 s9.3 | covered |
| prep | C13 | S3 delivery | 01 s10 | covered |
| prep | C14 | Limit load from SQS | 01 s10 | covered |
| prep | C15 | Pre-signed URL lifetime | 01 s11 | covered |
| prep | C16 | Copy bytes | 01 s9.1 | covered |
| prep | D1 | Manager invoke fails | 01 s10 | covered |
| prep | D2 | Big PDF past 75 s | 01 s10, s16 | covered |
| prep | D3 | Duplicates and order | 01 s10 | covered |
| prep | D4 | Delete fails | 01 s9.2, s16 | covered |
| prep | D5 | Two status tables | 01 s6, s16 | covered |
| prep | D6 | Huge bucket | 01 s9.3, s16 | covered |
| prep | D7 | Bedrock throttles | 01 s16 | covered |
| prep | D8 | Aug 17 | 01 s16 | covered |
| prep | D9 | Stuck document | 01 s10 | covered |
| prep | D10 | Reconciler | 01 s10 | covered |
| prep | D11 | Idempotency | 01 s10 | covered |
| prep | D12 | Bedrock down | 01 s10 | covered |
| prep | D13 | Listener fails | 01 s10 | covered |
| prep | D14 | Nobody noticed 79% | 01 s15 | covered |
| prep | D15 | Object not found | 01 s10 | covered |
| prep | E1 | Throughput | 01 s12 | covered |
| prep | E2 | Scale 10 times | 01 s12 | covered |
| prep | E3 | File size limit | 01 s12 | covered |
| prep | E4 | Cost | 01 s12 | covered |
| prep | E5 | Time to searchable | 01 s12 | covered |
| prep | E6 | Portal API speed | 01 s12, 02 s12 | covered |
| prep | E7 | Load spread | 01 s12 | covered |
| prep | E8 | Cold starts | 01 s12 | covered |
| prep | F1 | Viewer calls update directly | 02 s9.6, 01 s11 | covered |
| prep | F2 | Team A registers Team B bucket | 01 s11 | covered |
| prep | F3 | Pre-signed URL risks | 01 s11 | covered |
| prep | F4 | Poisoned documents | 01 s11 | covered |
| prep | F5 | PII and malware | 01 s11 | covered |
| prep | F6 | Confidential upload | 01 s11 | covered |
| prep | F7 | Least privilege | 01 s11 | covered |
| prep | F8 | Encryption | 01 s11 | covered |
| prep | F9 | Processed bucket readers | 01 s11 | covered |
| prep | G1 | Know the PUT worked | 02 s9.2, s9.5 | covered |
| prep | G2 | No auto-polling | 02 s9.5, s18 | covered |
| prep | G3 | WebSockets | 01 s18 | covered |
| prep | G4 | Error handling | 02 s10 | covered |
| prep | G5 | Flag gate | 02 s9.7 | covered |
| prep | G6 | Multiple files | 02 s9.2 | covered |
| prep | G7 | Upload progress | 02 s9.2 | covered |
| prep | G8 | Very large files | 02 s9.2 | covered |
| prep | G9 | Build inside admin console | 02 s2, s18 | covered |
| prep | G10 | Bug bash changes | 02 s16 | covered |
| prep | G11 | Frontend stack | 02 s5, s13 | covered |
| prep | G12 | PUT returns 403 | 02 s9.2, s10 | covered |
| prep | G13 | User waits | 02 s9.2 | covered |
| prep | H1 | File types | 02 s8 | covered |
| prep | H2 | Data bug | 01 s16 | covered |
| prep | H3 | Metadata per document | 01 s6 | covered |
| prep | H4 | Metadata use | 01 s9.5 | covered |
| prep | H5 | File name characters | 02 s8 | covered |
| prep | H6, H10, H11 | Chunking, why hierarchical, hybrid | 00 s2, 01 s9.5, G | covered |
| prep | H7 | Metadata format conflict | 01 s16 | covered |
| prep | H8 | Content freshness | 01 s9.3a | covered |
| prep | H9 | Duplicate content | 01 s19 | covered |
| prep | I1 | Tests | 01 s13 | covered |
| prep | I2 | Pipelines | 01 s14 | covered |
| prep | I3 | Alarms | 01 s15 | covered |
| prep | I4 | Rollback | 01 s14 | covered |
| prep | I5 | First alarms | 01 s15 | covered |
| prep | I6 | Test throttling | 01 s13 | covered |
| prep | I7 | Registry pipeline work | 01 s14 | covered |
| prep | I8 | October alarm fix | 01 s15, s16 | covered |
| prep | J1 | Document count meaning | 01 s17 | covered |
| prep | J2 | Searchable | 01 s17 | covered |
| prep | J3 | Federated versus other sources | 01 s17 | covered |
| prep | J4 | Active teams | 01 s17, s12 | covered |
| prep | J5 | Window | 01 s17 | covered |
| prep | J6 | Baseline | 01 s2, s17 | covered |
| prep | J7 | Workflow success 39.5% | 01 s16, s17 (reading the figures together) | covered |
| prep | J8 | 79% errors | 01 s16, s17 | covered |
| prep | J9 | Load test | 01 s13 | covered |
| prep | J10 | Zero DLQ | 01 s17 | covered |
| prep | J11 | 359 thousand events | 01 s17 | covered |
| prep | J12 | Sync efficiency | 01 s12, s17 | covered |
| prep | J13 | IN_PROGRESS documents | 01 s16 | covered |
| prep | J14 | User knows it is in Parker | 01 s6 (state table), 02 s9.5 | covered |
| prep | J15 | Condition check failures | 01 s16, s17 | covered |
| prep | J16 | Zero touch | 01 s1, s17 | covered |
| prep | J17 | Cross-account setup | 01 s9.3a (who does each step; not measured) | covered |
| prep | J18, J19 | Adoption and flat | 01 s17 | covered |
| prep | J20 | Parker improvement | 01 s17 | covered |
| prep | J21 | Measure quality | 01 s13 | covered |
| prep | J22 | How numbers were obtained | 01 s17 | covered |
| prep | K1 | Who asked | 01 s4 | covered |
| prep | K2 | Manual upload first | 01 s4 | covered |
| prep | K3 | Out of scope | 01 s3 | covered |
| prep | K4 | Requirements | 01 s3 | covered |
| prep | K5 | File types | 02 s18 | covered |
| prep | K6 | Teams learning | 02 s4 | covered |
| prep | L1 | Estimate | 00 s4 | covered |
| prep | L2 | Timeline | 01 s20 | covered |
| prep | L3 | S3 as lower priority, then main path | 01-part-1 s4, 01-part-2 s18 | covered |
| prep | L4 | Hit the date | 01-part-2 s20 (estimate and actual dates, no target date held) | covered |
| prep | L5 | Two more weeks | 01 s19 | covered |
| prep | M1, M2, M3, M4, M5 | Who did what, architect claim, onboarding help, reviews | none | skipped: ownership or coaching |
| prep | N1 | Dive Deep | 01 s15 | covered |
| prep | N2 | Ownership | 01 s14, s15 | covered |
| prep | N3 | Customer Obsession | 02 s16 | covered |
| prep | N4, N5, N6 | Earn Trust, Highest Standards, Right A Lot | 01 s17, s15, s18 | covered |
| prep | N7 | Bias for Action | 01 s18 | covered |
| prep | N8 | Frugality | 01 s18 | covered |
| prep | N9 | Disagree and Commit | 01 s13 | covered |
| prep | N10 | Learn and Be Curious | 01 s3 | covered |
| prep | N11 | Failure story | 01 s16, s21 | covered |
| prep | N12 | Think Big | 01 s19 | covered |
| prep | O1 | Zero intervention | 01 s1, s22 | covered |
| prep | O2 | Real-time polling | 02 s22 | covered |
| prep | O3 | Role-based access | 02 s11, s22 | covered |
| prep | O4 | Full lifecycle | 01 s22, s9.2 | covered |
| prep | O5 | Really federated | 01 s1, s18 | covered |
| prep | O6 | 359 thousand and zero DLQ | 01 s17 | covered |
| prep | O7 | One bucket 90% | 01 s12 | covered |
| prep | O8, O9, O10 | Show the design doc, why believe, what differently | none for O8, O9 (coaching); O10 in 01 s19 | skipped: ownership or coaching |
| prep | P1 | Quality per team | 01 s13 | covered |
| prep | P2 | MCP server | 01 s19 | covered |
| prep | P3 | Metadata next | 01 s19 | covered |
| prep | P4 | Stricter access | 01 s19 | covered |
| prep | P5 | New sources | 01 s19 | covered |
| prep | 5 Architecture, Components, Decisions, Known gaps | Diagram, component table, decisions, 14 gaps | 01 s5, s18, s19 | covered |
| prep | 6 Metrics with justification | 31 metrics, can and cannot show, do not claim | 01 s17 | covered |
| prep | 7 Review log | Critic rounds | none | skipped: ownership or coaching |
| prep | 8 Things only you can answer | Questions to the owner | none | skipped: ownership or coaching |
| prep | 9 Sources | Source list | G public reference | covered |
