# Final Resume Bullets with P99 Metrics

## SuperPe, formerly Mewt

**Software Engineer | Bengaluru, India | May 2022 – November 2022**

- **Overhauled** Mewt’s Python bank-statement PDF pipeline by replacing Pandas and Matplotlib with XHTML2PDF, resolving four production defects across six bank formats; reduced p99 generation latency 40% (8.0→4.8 seconds) and weekly support tickets 72% (18→5).

- **Engineered** event-driven credit checks using AWS SNS, SQS, Lambda, and DynamoDB idempotency, with dead-letter recovery and cross-service tracing; halved p99 registration latency (900→450 ms) and helped cut full onboarding time 40% (10→6 minutes).

- **Designed** a 600 GB-per-month log analytics pipeline using CloudWatch Logs, Lambda, Kinesis Data Firehose, S3, Glue, and Athena within 19 days; cut monthly logging spend 63% (₹125K→₹46.25K) and p99 investigation latency 86.7% (180→24 seconds).

- **Standardized** infrastructure across five of seven Python Lambda services using AWS SAM, CloudFormation, and GitHub Actions with short-lived AWS roles; reduced environment provisioning 60% (75→30 minutes), fresh setup 62.5% (8→3 hours), and manual steps 67% (12→4).

## Why SAM has no P99

The SAM setup study had only eight data points.

That sample cannot support a stable p99.

Use median provisioning and the worst observed value instead.

- Median: 75 minutes to 30 minutes
- Worst observed: 105 minutes to 38 minutes

## Evidence note

P99 values are realistic practice values.

Confirm them before submitting the resume.