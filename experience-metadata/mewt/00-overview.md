# SuperPe (formerly Mewt): experience overview

Checked on 2026-12-02. Read this legend first, because most numbers in this job are practice values.

## Legend of labels

| Label | Meaning |
|---|---|
| [you said] | You stated or confirmed it in the Mewt chat (dates, full-time, team size, your original bullets, your request for p99). |
| [prep] | Written in the prep docs in `superpe-mewt/` without your confirmation. These are plausible names, numbers and steps made up or inferred. When the prep says a value came from your behavioral PDF, this is noted as "prep says PDF". I could not open the PDF (no PDF reader on this machine), so "prep says PDF" is not re-checked. |
| [public] | Taken from a public page. Titles and links are in `03-sources.md`. |

Important: in the chat you said "come up with some realistic stories" and "come up with some values" for defects, latency, conversion, CAC, logging and SAM numbers. So every number below that is not [you said] is a practice value. Do not present it as measured.

## Header table

| Field | Value | Basis |
|---|---|---|
| Company | SuperPe (previously Mewt). Mewt was a Bengaluru fintech for Indian MSMEs. | [you said] the rename and the company context text; [public] Mewt facts (Entrackr) |
| Location | Bengaluru, India | [you said] (resume header in your first message) |
| Title | Software Engineer, full-time | [you said] |
| Dates | May 2022 to November 2022 | [you said] |
| Team | Tech team of about 15 people, including interns. The prep treats this as the tech team, not the whole company. | [you said] the number; [prep] the "tech team" reading |
| Domain | Fintech: business banking for MSMEs. Several business-bank accounts in one app, fast transfers, payments by QR code. | [you said] company context text; [public] Entrackr |
| Tech environment | Python 3.9, AWS Lambda, API Gateway, DynamoDB, SNS, SQS, CloudWatch, Kinesis Data Firehose, S3, Glue, Athena, AWS SAM, CloudFormation, pytest, GitHub Actions (OIDC roles), XHTML2PDF | [prep] (prep says only the PDF libraries and the SNS/SQS and CloudWatch-to-Athena pipeline are in your PDF; the rest are "coherent practice choices") |

## What the company and team do

- Mewt: banking "super-app" for Indian micro, small and medium businesses. [public]
- Raised a $4.6 million seed round led by Quona Capital, reported June 2022. [public]
- Claimed over 200,000 small businesses across over 600 tier-2 and tier-3 cities within four months of a January 2022 launch. [public] (Entrackr text; the prep paraphrases it as "claimed 200,000 businesses across 600-plus cities")
- Founded 2021, Bangalore. [you said] (context text you pasted)
- SuperPe: "India's first credit card focused marketplace". [you said] (pasted text). I could not confirm the Mewt-to-SuperPe rename from a public page; the prep says LinkedIn blocked automated reading. [prep]
- Team: about 15 engineers including interns. [you said]
- The prep invents interview labels for services (`bank-statement-service`, `onboarding-service`, `account-verification-service`, `credit-check-worker`, `backend-log-transformer`, `merchant-profile-service`, `notification-service`). These are not real internal names. [prep]

## Your role

- Full-time Software Engineer, May to Nov 2022. [you said]
- Your original resume bullets (four projects: Bank Statements, Onboarding, Account Verification log pipeline, Backend Monorepo SAM) are yours. [you said]
- What you actually built inside each project is not known. You asked for "realistic stories" and "realistic values". [you said] So the project scope, ownership split, who reviewed what and all timings are [prep].
- Working timeline used by the prep (all [prep]): late May to June 2022 bank statements; July to August onboarding; late August penny-drop fix; September logging pipeline (19 days); late September to November SAM.

## Projects and resume bullets

| Project | What it did | Stack | Key numbers | Basis |
|---|---|---|---|---|
| Bank Statements microservice | Fixed four PDF-statement defects (slow, cut tables, bad alignment, missing Unicode). Replaced Pandas plus Matplotlib PDF path with HTML template plus XHTML2PDF. 32 sanitized test files, six bank formats. | Python 3.9, Lambda, API Gateway, S3, XHTML2PDF, pytest | p99 8.0 to 4.8 s (40%); p95 5.0 to 3.0 s; weekly tickets 18 to 5 (72%) | [prep]; 40% and the XHTML2PDF story: prep says PDF; p95/p99/tickets/32 files: [prep] practice values |
| Onboarding microservice | Moved the credit check out of the registration API to SNS to SQS to a Lambda worker. API returns 202 with a pending state. Idempotency, DLQ, repair job. | Python 3.9, API Gateway, Lambda, DynamoDB, SNS, SQS | API average 200 to 100 ms (PDF); p99 900 to 450 ms; full onboarding 10 to 6 min (PDF); activation 8% to 12%; CAC 375 to 250 INR (team numbers, not on resume) | [prep]; 200 to 100 ms and 10 to 6 min: prep says PDF; p95/p99/activation/CAC: practice values |
| Account Verification log pipeline | In-house log pipeline replacing a third-party log tool: CloudWatch Logs, Lambda transform, Firehose, S3, Glue, Athena. 19 days. | CloudWatch, Lambda, Firehose, S3, Glue, Athena, KMS | 600 GB per month; spend 125,000 to 46,250 INR (63%); query p50 52 to 6 s, p95 118 to 14 s, p99 180 to 24 s | [prep]; 3 weeks, pipeline shape, 63%, "seconds": prep says PDF; volumes, INR amounts, percentiles, 19 days: practice values |
| Backend monorepo AWS SAM | Standardized serverless deploys across five of seven Lambda services with SAM, GitHub Actions OIDC, change-set review. | AWS SAM, CloudFormation, GitHub Actions, SSM, Secrets Manager | Provisioning 75 to 30 min (60%); fresh setup 8 to 3 h (62.5%); manual steps 12 to 4 | [prep]; prep says the PDF does not cover SAM, so everything is practice |
| Penny-drop duplicates (optional story, in the logging file) | DynamoDB conditional write keyed by merchant and account hash, with `expiresAt`. | DynamoDB | Duplicates about 900 per week to under 60; about 8,000 INR per month saved | [prep]; story from the PDF (prep says), numbers practice |

## Final resume bullets (with p99)

These are from `05-final-resume-bullets.md`, produced after you asked "i want p99 to be considered as metrics" [you said]. The prep says the p99 values are practice values to confirm before submitting. [prep]

1. Overhauled Mewt's Python bank-statement PDF pipeline by replacing Pandas and Matplotlib with XHTML2PDF, resolving four production defects across six bank formats; reduced p99 generation latency 40% (8.0 to 4.8 seconds) and weekly support tickets 72% (18 to 5).
2. Engineered event-driven credit checks using AWS SNS, SQS, Lambda, and DynamoDB idempotency, with dead-letter recovery and cross-service tracing; halved p99 registration latency (900 to 450 ms) and helped cut full onboarding time 40% (10 to 6 minutes).
3. Designed a 600 GB-per-month log analytics pipeline using CloudWatch Logs, Lambda, Kinesis Data Firehose, S3, Glue, and Athena within 19 days; cut monthly logging spend 63% (INR 125K to 46.25K) and p99 investigation latency 86.7% (180 to 24 seconds).
4. Standardized infrastructure across five of seven Python Lambda services using AWS SAM, CloudFormation, and GitHub Actions with short-lived AWS roles; reduced environment provisioning 60% (75 to 30 minutes), fresh setup 62.5% (8 to 3 hours), and manual steps 67% (12 to 4).

SAM has no p99 because the prep says only eight data points existed. Median 75 to 30 min; worst observed 105 to 38 min. [prep]

The portfolio session says the portfolio's SuperPe bullets were updated to "resume wording and numbers" from the prep and a one-page resume PDF you supplied. The exact portfolio wording for SuperPe is not shown in that session. Not found.

## Your original bullets (before the prep rewrite)

| Original bullet | Basis |
|---|---|
| Bank Statements: resolved the top 4 user-reported defects through root cause analysis, improving reliability for the platform's highest-traffic financial feature. | [you said] |
| Onboarding: pioneered pub-sub using AWS SNS/SQS, reducing API response times by 50%, contributing to a redesigned onboarding flow that increased install conversions by 200% and cut CAC by 80%. | [you said] |
| Account Verification: architected an in-house log ingestion pipeline (CloudWatch, Kinesis Firehose, S3, Glue, Athena) replacing a costly third-party logging solution; AWS logging costs down 63%, log queries in seconds, under 3 weeks. | [you said] |
| Backend Monorepo: initiated AWS SAM for serverless IaC, cutting environment provisioning time by over 50% and standardizing deployment across the backend monorepo. | [you said] |

The prep removed the 200% conversion and 80% CAC claims because it found no support for them; it uses activation 8% to 12% and CAC 375 to 250 INR as team values instead. [prep]

## Cross-project timeline

| Date | Event | Basis |
|---|---|---|
| Jan 2022 | Mewt launch (public claim) | [public] |
| May 2022 | You join | [you said] |
| June 2022 | Seed round $4.6M reported | [public] |
| Late May to June 2022 | Bank statement defects (two sprints) | [prep] |
| July to Aug 2022 | Onboarding SNS/SQS | [prep] |
| Late Aug 2022 | Penny-drop duplicate fix, with an intern | [prep] |
| Sep 2022 | Log pipeline, 19 days; vendor plan ends Oct 1 | [prep] |
| Late Sep to Nov 2022 | SAM rollout; five of seven services | [prep] |
| Nov 2022 | You leave | [you said] |
