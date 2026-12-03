# SuperPe (Mewt): sources

## Prep files (local)

| Path | What it supplied |
|---|---|
| `/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/00-read-me-first.md` | Confirmed facts, PDF-vs-practice value tables, metric checks, timeline, stack, service labels, conflict corrections |
| `/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/01-bank-statements-microservice.md` | Bank statement flow, four defects, library choice, tests, release, question bank |
| `/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/02-onboarding-pub-sub.md` | SNS/SQS design, event contract, reliability table, metrics, trade-offs, question bank |
| `/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/03-account-verification-log-pipeline.md` | Log pipeline, schema, cost model, three-week plan, penny-drop story, question bank |
| `/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/04-backend-monorepo-aws-sam.md` | SAM pilot, repo layout, CI/CD, metrics method, tool choice, question bank |
| `/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/05-final-resume-bullets.md` | Final four bullets with p99 and the SAM no-p99 note |

## Sessions

| File | What it supplied |
|---|---|
| `/Users/nvchinta/.kiro/crew/scratch/3e8dccfd/sessions/mewt.md` | Your messages and confirmations (the [you said] facts), the review process, the correction list |
| `/Users/nvchinta/.kiro/crew/scratch/3e8dccfd/sessions/portfolio.md` | One mention only: SuperPe bullets updated on the portfolio; exact text not shown |

## Memory

| File | What it supplied |
|---|---|
| `/Users/nvchinta/.kiro/crew/workspace/memory/history/2026-11-04.md` | Summary of the Mewt prep session (confirmed facts, rewrite, review result) |
| `/Users/nvchinta/.kiro/crew/workspace/memory/history/2026-11-05.md` | Summary of the polished bullets and the practice-value warning |
| `/Users/nvchinta/.kiro/crew/workspace/memory/projects.md` | No Mewt or SuperPe entry found |

## Your own document

| Path | Note |
|---|---|
| `/Users/nvchinta/.kiro/crew/uploads/118ab7473f7c40299dcba14c5d12a86d_Amazon_behavioural_dj.pdf` | The behavioral PDF. I could not read it (no PDF reader available). Every "prep says PDF" in these files is the prep's claim, with page ranges the prep gives: bank statements pp. 15-17, 48-51, 58-61; penny drop pp. 11-14, 51-53; logging pp. 23-26; onboarding pp. 35-38, 65-68. |

## Public docs

| Title | Link | What it supplied | Checked |
|---|---|---|---|
| Entrackr: mewt raises $4.6 Mn in seed round | https://entrackr.com/2022/06/mewt-raises-4-6-mn-in-seed-round/ | $4.6M seed led by Quona Capital; Bengaluru; MSME banking super-app; claim of over 200,000 small businesses across over 600 tier-2/3 cities within four months of a January 2022 launch; founders named | Read 2026-12-02 |
| Forbes profile: Mewt | https://www.forbes.com/profile/mewt/ | Company profile cited by the prep | Not opened by me |
| AWS: Amazon Kinesis Data Firehose supports delivery of decompressed CloudWatch Logs | [internal link removed: aws] | Native CloudWatch decompression in Firehose announced December 2023 (search result), consistent with needing a Lambda in 2022 | Search snippet only |
| AWS: Send CloudWatch Logs to Firehose | [AWS docs: writing-with-cloudwatch-logs] | CloudWatch Logs are sent to Firehose gzip-compressed | Search snippet only |
| AWS: CloudWatch Logs subscription filters | [AWS docs: SubscriptionFilters] | Cited by the prep for the log pipeline | Not opened by me |
| AWS: Firehose delivery behavior, retry behavior, dynamic partitioning | [AWS docs: basic-deliver] , [AWS docs: retry] , [AWS docs: dynamic-partitioning] | 24-hour S3 retry and partition keys, cited by the prep | Not opened by me |
| AWS: Glue Data Catalog; Athena partition projection; Athena workgroup controls; S3 security best practices | [AWS docs: catalog-and-crawler] , [AWS docs: partition-projection] , [AWS docs: workgroups-manage-queries-control-costs] , [AWS docs: security-best-practices] | Log pipeline data and security design, cited by the prep | Not opened by me |
| AWS: SNS with SQS; SQS dead-letter queues; SNS-to-SQS encryption | [AWS docs: sns-sqs-as-subscriber] , [AWS docs: sqs-dead-letter-queues] , [AWS docs: sns-enable-encryption-for-topic-sqs-queue-subscriptions] | Onboarding design, cited by the prep | Not opened by me |
| AWS SAM: what is SAM; Globals; local testing; CLI config; gradual deployments | [AWS docs: what-is-sam] (and sibling pages named in the prep's section 17) | SAM design, cited by the prep | Not opened by me |
| AWS CloudFormation: drift detection; resource import | [AWS docs: using-cfn-stack-drift] , [AWS docs: resource-import] | Drift and import notes, cited by the prep | Not opened by me |

Not found: any public page confirming the Mewt to SuperPe rename (the prep says LinkedIn blocked automated reading).
