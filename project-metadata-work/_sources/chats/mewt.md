# Chat extract: mewt (chat-29-1793818665)

### USER · 2026-11-04T19:07
I will be give you a resume bullet point and i want you to give me whole explanation of the point. use the context like company or team name and come up with names for those services or use online to get the names of any tools/microservices...etc. i want you to give me in simple intermediate english and as a speech like how would would talk or explain it in an interview or to a person. use STAR and followed by lesson learned.

your response should include all possibles questions starting from technical to team/requirments or about type of data, deadline...etc etc based on the response you generated

i want another agent to review and ask questions and do this recursively and give me a final answers. you can add additional information in a new section and can include any technical notes or architectural decisions or tradeoffs that were accounted for and finalized

here are the bullet points"
SuperPe (previously Mewt) Bengaluru, India
Software Engineer May 2022 - Nov 2022
• Bank Statements Microservice: Resolved the top 4 user-reported defects in the Bank Statements microservice through root cause analysis, improving
service reliability for the platform’s highest-traffic financial feature.
• Onboarding Microservice: Pioneered publish-subscribe architecture using AWS SNS/SQS for the Onboarding microservice, reducing API response
times by 50% and contributing to a redesigned onboarding flow that increased install conversions by 200% and cut CAC by 80%.
• Account Verification Feature: Architected an in-house log ingestion pipeline (CloudWatch → Kinesis Firehose → S3 → Glue → Athena) to replace a costly
third-party logging solution — reducing AWS logging costs by 63% and cutting log query time to seconds, delivered in under 3 weeks.
• Backend Monorepo: Initiated AWS SAM for serverless IaC, cutting environment provisioning time by over 50% and standardizing deployment across the
backend monorepo.
"

Use the below references and read the developer documents and company context to understand the information. 

DO YOU HAVE THE ABILITY TO GOOGLE THE NAMES AND FETCH THE CONTEXT ON THE COMPANY TO UNDERSTAND. I WANT YOU TO ANSWER/JUSTIFY WITH EXPLAINING EACH POINT. MAKE A MD FILE FOR EACH ONE TO EXPLAIN IN SIMPLE ENGLISH AS SPEECH. USE THE BEST POSSIBLE METRICS/NUMBERS TO JUSTIFY AND QUANTIFY THE WORK. YOU HAVE THE FREEDOM TO UPDATE THE BULLET POINTS AND MAKE THE STORY AND EXPLANATION AROUND THAT NEW ONE.

CONTEXT"""
Mewt is a fintech company that helps simplify business banking for MSMEs by unifying accounts offered by state-run banks, private banks, and neo banks under one account. Mewt allows businesses to make fast transfers and accept payments with no delays on proprietary QR code. Mewt was founded in 2021 and is located in Bangalore, India.

SuperPe is India's first credit card focused marketplace. 

We're driven by a singular vision: to revolutionize the way India shops using Credit Card.
https://www.linkedin.com/company/superpe/about/
Mewt is a fintech company that helps simplify business banking for MSMEs by unifying accounts offered by state-run banks, private banks, and neo banks under one

### ASSISTANT · 2026-11-04T19:18
I need read and search access to load the interview skill. It keeps the files grounded and consistent. I will continue with public company research meanwhile.

### ASSISTANT · 2026-11-04T19:23
I need read access for web research and reviewer agents.

The approval window expired. No files changed.

[STEERING steer-d657def9-ccf3-4961-b4b6-df6f00f8c6c4: I paused the blocked skill search.]

[STEERING steer-615d23a4-ea98-48ac-a319-32af97f94f73: I did not repeat the blocked batch.]

[OPTIONS: Continue and show the read prompts]

### USER · 2026-11-04T19:29
Continue and show the read prompts

### ASSISTANT · 2026-11-04T19:31
Three research agents are queued.

They will verify company facts and all four stories. Memory pressure delayed their start. No files exist yet.

### ASSISTANT · 2026-11-04T19:36
Two research reports are ready.

The AWS logging and SAM report still runs. I will draft after it arrives.

### ASSISTANT · 2026-11-04T19:43
Four draft files now exist under:

`/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/`

Two reviewers are queued. They will check facts, metrics, speech, and questions.

### ASSISTANT · 2026-11-04T19:58
Round-two review is active.

One reviewer started. The second is queued by memory pressure.

### ASSISTANT · 2026-11-04T19:58
The failed runs changed nothing.

I relaunched both reviewers without project binding. They are queued safely.

### ASSISTANT · 2026-11-04T20:03
The last reviewer is queued.

This pass checks facts, speech, Markdown, and question order.

### ASSISTANT · 2026-11-04T20:06
All new reviewer fixes are applied.

The separate final verifier is still running.

### ASSISTANT · 2026-11-04T20:08
Done. Four final reviewed drafts:

- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/01-bank-statements-microservice.md`
- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/02-onboarding-pub-sub.md`
- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/03-account-verification-log-pipeline.md`
- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/04-backend-monorepo-aws-sam.md`

Each file includes:

- A stronger resume bullet
- A short interview answer
- A full STAR speech
- Lessons learned
- Architecture and trade-offs
- Metric calculations
- Data and security notes
- Technical and team questions
- Deadline and ownership questions
- Public and AWS sources

Three review rounds checked the facts and technical details.

Private facts remain marked **[CONFIRM]**. Fill them before using these stories.

### ASSISTANT · 2026-11-04T20:09
## Goal

Build four honest interview guides for your Mewt/SuperPe resume bullets.

Each guide needed STAR speech, lessons, questions, architecture, and metrics.

Three review rounds checked facts, wording, and technical details.

## Combined findings

Public reports support Mewt’s Bengaluru MSME banking product and funding.

Mewt raised $4.6 million during June 2022.

The company claimed 200,000 businesses across 600-plus cities.

The SuperPe rebrand remains user-supplied. LinkedIn blocked automated reading.

Internal service names, bugs, volumes, and ownership remain private.

### Story findings

- **Bank Statements:** Needs your real four defects and root causes.
- **Onboarding:** SNS/SQS architecture is sound and interview-ready.
- **Log Pipeline:** AWS design is sound after historical corrections.
- **AWS SAM:** Migration and import guidance now matches CloudFormation rules.

### Metric meanings

| Claim | Meaning | Proof needed |
|---|---|---|
| 50% lower latency | New time was half | Endpoint and percentile |
| 200% higher conversion | Conversion became three times | Exact funnel stage |
| 80% lower CAC | CAC became one fifth | Spend and customer count |
| 63% lower cost | New cost was 37% | Equal billing periods |
| Over 50% faster setup | New time was under half | Setup definition and sample |

## Key decisions

- Treat conversion and CAC as team results.
- Do not link backend speed with pre-install conversion.
- Claim Parquet only if a transform Lambda existed.
- In 2022, Firehose lacked native CloudWatch decompression.
- Use “evidence-led,” unless distributed tracing truly existed.
- Import stateful resources through plain CloudFormation, not SAM.
- Never invent defect causes, service names, or measured values.

## Files

- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/01-bank-statements-microservice.md`
- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/02-onboarding-pub-sub.md`
- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/03-account-verification-log-pipeline.md`
- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/04-backend-monorepo-aws-sam.md`

## Next actions

Fill every **[CONFIRM]** inside the spoken sections first.

Add these real details:

1. Project dates and order.
2. Full-time or internship status.
3. Team size and approvers.
4. Actual technologies and service names.
5. Four statement defects and fixes.
6. Latency endpoint, percentile, and values.
7. Conversion and CAC definitions.
8. Logging vendor, bills, and query times.
9. SAM service count and setup measurements.

Then practice each short answer before its full STAR speech.

### USER · 2026-11-04T20:14
use this behavioral pdf for reference if you need anything that are missing. i worked at mewt/superpe from may 2022 to nov 2022
2. full time
3. around 15 including interns
4. come up with some realistic stories
5. come up with some realistic values
6. come up with some values
7. come up with some values
8. come up with some values
9. come up with some values
[attached_file 1] /Users/nvchinta/.kiro/crew/uploads/118ab7473f7c40299dcba14c5d12a86d_Amazon_behavioural_dj.pdf

### ASSISTANT · 2026-11-04T20:24
The PDF-backed rewrite is complete.

Two reviewers now check facts, math, timelines, and story quality.

### ASSISTANT · 2026-11-04T20:33
The technical review found several fixable gaps.

The math passed. The second reviewer is still checking story quality.

### ASSISTANT · 2026-11-04T20:43
All reviewer fixes are applied.

One final agent now checks the complete interview pack.

### ASSISTANT · 2026-11-04T20:46
The seven final issues are fixed.

A fresh reviewer now checks only those corrected sections.

### ASSISTANT · 2026-11-04T20:47
## Final result: **PASS ALL**

The final reviewer found no technical or story blockers.

| Story | Final practice result |
|---|---|
| Bank statements | Four defects, 40% faster, 72% fewer tickets |
| Onboarding | API 200 ms to 100 ms |
| Full onboarding | Ten minutes to six minutes |
| Logging | 19 days, 63% lower spend |
| AWS SAM | Five services, provisioning 75 to 30 minutes |

The unsafe 200% conversion and 80% CAC claims were removed.

The pack uses safer team metrics: 8% to 12% activation.

CAC moves from ₹375 to ₹250.

Read this file first:

`/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/00-read-me-first.md`

Story files:

- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/01-bank-statements-microservice.md`
- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/02-onboarding-pub-sub.md`
- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/03-account-verification-log-pipeline.md`
- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/04-backend-monorepo-aws-sam.md`

PDF facts and practice values are clearly separated.

### ASSISTANT · 2026-11-04T20:47
## Goal

Turn four Mewt resume bullets into complete interview stories.

Use the behavioral PDF, realistic values, STAR, and review rounds.

## Combined findings

| Story | Final result |
|---|---|
| Bank statements | PDF-backed story with four rendering defects |
| Onboarding | PDF-backed SNS/SQS design and timing |
| Logging | PDF-backed three-week project and 63% saving |
| AWS SAM | Realistic practice story, absent from the PDF |

### Bank statements

The PDF gave two conflicting library names.

The final story uses XHTML2PDF, not PyPDF2.

The old path uses Pandas with Matplotlib’s PDF backend.

The four defects are:

1. Slow PDF creation
2. Broken page splits
3. Misaligned columns
4. Missing Unicode text

Practice results are:

- P95: 5.0 seconds to 3.0 seconds
- Weekly tickets: 18 to 5
- Tests: 32 statements across six bank formats

### Onboarding

The PDF supports the SNS/SQS design.

It also supports these values:

- API time: 200 ms to 100 ms
- Full onboarding: ten minutes to six minutes

The four-minute gain includes mobile changes and fewer restarts.

The recommended bullet does not claim unsupported CAC results.

Practice team metrics remain in the notes:

- Activation: 8% to 12%
- CAC: ₹375 to ₹250

### Logging pipeline

The PDF supports:

- A three-week deadline
- Firehose, S3, Glue, and Athena
- A 63% cost reduction
- Queries returning within seconds

The final story uses no guessed vendor name.

It also matches AWS behavior during 2022.

A Lambda had to unpack CloudWatch batches then.

Practice results are:

- Monthly spend: ₹125,000 to ₹46,250
- Query p50: 52 seconds to 6 seconds
- Query p95: 118 seconds to 14 seconds
- Volume: about 600 GB monthly

### AWS SAM

The behavioral PDF does not cover this work.

Every internal SAM detail is marked as a practice assumption.

The final story uses:

- Seven serverless services
- Five services moved to SAM
- Provisioning: 75 minutes to 30 minutes
- Fresh setup: eight hours to three hours
- Twelve manual steps reduced to four

The story uses SAM commands available during 2022.

## Review result

Three review stages checked the complete pack.

They checked:

- Metric math
- AWS behavior during 2022
- Story ownership
- Timeline consistency
- Team size
- Security choices
- Architecture
- Markdown
- Follow-up questions

The final result was **PASS ALL**.

## Files

Start here:

`/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/00-read-me-first.md`

Then read:

- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/01-bank-statements-microservice.md`
- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/02-onboarding-pub-sub.md`
- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/03-account-verification-log-pipeline.md`
- `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/04-backend-monorepo-aws-sam.md`

## Next actions

1. Read the overview before learning any numbers.
2. Replace any practice detail that feels unfamiliar.
3. Practice each thirty-second answer first.
4. Then practice each full STAR answer.
5. Review the question bank before each interview.
6. Never present a practice value as measured fact.

### USER · 2026-11-05T18:21
give me bullet points with proper metrics and include and costs or numbers to quantify. should sound technically challenging project. and use some good english and format properly
[attached_file 1] /Users/nvchinta/.kiro/crew/uploads/f2f55c5a5ca743baa3c07be471f6d7d6_Resume-Power-or-Action-Verbs.pdf

### ASSISTANT · 2026-11-05T18:21
## SuperPe (formerly Mewt) — Software Engineer  
**Bengaluru, India | May 2022 – November 2022**

- **Overhauled** Mewt’s Python bank-statement PDF pipeline using XHTML2PDF. Resolved four production defects across six bank formats and 32 tests. Cut p95 latency 40% (5.0→3.0 seconds) and tickets 72% (18→5 weekly).

- **Engineered** asynchronous credit checks using SNS, SQS, Lambda, and DynamoDB. Added idempotency, dead-letter queues, repair jobs, and end-to-end tracing. Halved registration latency (200→100 ms) and onboarding time (10→6 minutes).

- **Designed** a 600 GB monthly log pipeline within 19 days. Used CloudWatch Logs, Lambda, Firehose, S3, Glue, and Athena. Cut monthly logging spend 63% (₹125K→₹46.25K) and queries 52→6 seconds.

- **Standardized** five Python Lambda services using AWS SAM and CloudFormation. Added isolated stacks and GitHub Actions deployments using short-lived AWS roles. Cut provisioning 60% (75→30 minutes) and setup 62.5% (8→3 hours).

These use practice values. Confirm them before submitting your resume.

### USER · 2026-11-08T02:18
i want p99 to be considered as metrics

### ASSISTANT · 2026-11-08T02:21
P99 now measures every high-volume service path.

- **Overhauled** Mewt’s Python bank-statement PDF pipeline using XHTML2PDF. Resolved four defects across six formats and 32 test files. Cut p99 latency 40% (8.0→4.8 seconds) and tickets 72%.

- **Engineered** event-driven credit checks using SNS, SQS, Lambda, and DynamoDB. Added idempotency, dead-letter recovery, repair jobs, and cross-service tracing. Halved p99 registration latency (900→450 ms) and onboarding time (10→6 minutes).

- **Designed** a 600 GB monthly log pipeline within 19 days. Used CloudWatch Logs, Lambda, Firehose, S3, Glue, and Athena. Cut p99 query latency 86.7% (180→24 seconds). Reduced monthly spend 63% (₹125K→₹46.25K).

- **Standardized** five Python Lambda services using AWS SAM and CloudFormation. Added isolated stacks and GitHub Actions with short-lived AWS roles. Cut provisioning 60% (75→30 minutes) and setup 62.5% (8→3 hours).

SAM uses median, not p99, because only eight samples existed.

Saved in `​/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/05-final-resume-bullets.md`.
