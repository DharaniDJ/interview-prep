# SuperPe (previously Mewt): Project Metadata

Full-time Software Engineer role, May to November 2022, Bengaluru, India. The tech team had about 15 people, including interns. This folder holds a clean knowledge base for four projects, written about the whole project and the whole team.

## Projects

1. Bank statements: four PDF defects fixed by replacing a Pandas and Matplotlib path with an HTML template and XHTML2PDF, plus a 32-file test set and a staged rollout.
2. Onboarding: the credit check moved out of the registration API into an SNS and SQS event flow with a Lambda worker, idempotency, a dead-letter queue and a repair job.
3. Account verification log pipeline: a CloudWatch Logs, Lambda, Kinesis Data Firehose, S3, Glue and Athena pipeline that replaced a third-party log tool in 19 days; also covers the penny-drop duplicate-request fix.
4. Backend monorepo AWS SAM: five of seven Python Lambda services moved to one SAM, CloudFormation and GitHub Actions path.

## Resume bullets explained

1. Overhauled Mewt's Python bank-statement PDF pipeline by replacing Pandas and Matplotlib with XHTML2PDF, resolving four production defects across six bank formats; reduced p99 generation latency 40% (8.0→4.8 seconds) and weekly support tickets 72% (18→5).
2. Engineered event-driven credit checks using AWS SNS, SQS, Lambda, and DynamoDB idempotency, with dead-letter recovery and cross-service tracing; halved p99 registration latency (900→450 ms) and helped cut full onboarding time 40% (10→6 minutes).
3. Designed a 600 GB-per-month log analytics pipeline using CloudWatch Logs, Lambda, Kinesis Data Firehose, S3, Glue, and Athena within 19 days; cut monthly logging spend 63% (₹125K→₹46.25K) and p99 investigation latency 86.7% (180→24 seconds).
4. Standardized infrastructure across five of seven Python Lambda services using AWS SAM, CloudFormation, and GitHub Actions with short-lived AWS roles; reduced environment provisioning 60% (75→30 minutes), fresh setup 62.5% (8→3 hours), and manual steps 67% (12→4).

Setup time has no p99 because only eight data points exist; the median and worst observed values are used instead.

## Files

| File | What it holds |
|---|---|
| 00-context.md | Company, team, product, role, tech environment, how the projects fit |
| 01-bank-statements-microservice.md | Bank statements project, sections 1 to 22 |
| 02-onboarding-pub-sub.md | Onboarding with SNS and SQS, sections 1 to 22 |
| 03-account-verification-log-pipeline.md | Log pipeline and penny-drop fix, sections 1 to 22 |
| 04-backend-monorepo-aws-sam.md | AWS SAM standardization, sections 1 to 22 |
| glossary.md | Terms and public references |

## Note on figures

Figures beyond the listed values are example values for the project. Service names such as "the statement service" are descriptive labels. Derived figures show their math in the text.
