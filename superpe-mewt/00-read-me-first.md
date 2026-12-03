# Mewt / SuperPe Interview Pack: Read This First

## Confirmed by you

- You worked at Mewt, now SuperPe.
- You worked there from May through November 2022.
- This was a full-time Software Engineer role.
- The team had about 15 people, including interns.

This pack treats that as the **tech team**.

If it meant the whole company, adjust the named roles.

## Public company facts

- Mewt was a Bengaluru fintech serving Indian MSMEs.
- It brought several business-bank accounts into one app.
- It raised a $4.6 million seed round during June 2022.
- Quona Capital led that round.
- Mewt claimed 200,000 businesses across 600-plus cities.

## Behavioral PDF facts

Source: `/Users/nvchinta/.kiro/crew/uploads/118ab7473f7c40299dcba14c5d12a86d_Amazon_behavioural_dj.pdf`

| Story | Pages | Details used |
|---|---:|---|
| Bank statements | 15–17, 48–51, 58–61 | Pandas path, library review, 40% gain, layout feedback |
| Penny drop | 11–14, 51–53 | Duplicate requests, CloudWatch review, DynamoDB control |
| Logging | 23–26 | Three-week deadline, AWS pipeline, 63% cost result |
| Onboarding | 35–38, 65–68 | Credit check, SNS/SQS, 200-to-100 ms, 10-to-6 minutes |

The PDF calls the logging work an early team problem.

This pack places it during September for timeline consistency.

Say, “In September, our logging bill had become too high.”

## PDF conflicts corrected

### PDF library

One version says XHTML2PDF. Another says PyPDF2.

This pack uses XHTML2PDF.

The old practice path uses Pandas plus Matplotlib’s PDF backend.

### Penny-drop control

The PDF calls the design a leaky bucket.

Its behavior is an idempotency lock, not a leaky bucket.

This pack uses a conditional DynamoDB record with `expiresAt`.

DynamoDB TTL only cleans old records later.

### Athena timing

The PDF calls Athena “real time.”

Firehose adds a short buffer delay.

This pack calls Athena interactive, not real time.

### Logging cost

The design removed a third-party tool.

This pack says logging spend, not only AWS cost.

The vendor name remains unknown.

Say “a third-party log tool” until you remember it.

## Values taken from the PDF

| Item | PDF value |
|---|---:|
| Statement speed gain | 40% |
| Onboarding API average | 200 ms to 100 ms |
| Full onboarding time | 10 minutes to 6 minutes |
| Logging cost reduction | 63% |
| Logging deadline | Under three weeks |

The PDF gives 100 ms to 60 ms for statement PDFs.

This pack keeps 5.0 seconds to 3.0 seconds at p95.

It adds 8.0 seconds to 4.8 seconds at p99.

The p99 value becomes the resume headline.

## Practice values used

These values are realistic examples, not proof.

| Item | Practice value | Source |
|---|---:|---|
| Statement PDF p95 | 5.0 seconds to 3.0 seconds | Practice |
| Statement PDF p99 | 8.0 seconds to 4.8 seconds | Practice |
| Statement tickets | 18 weekly to 5 weekly | Practice |
| Daily PDF volume | About 3,000 weekdays | Practice |
| Statement test set | 32 files from 6 bank formats | Practice |
| Install-to-activation | 8% to 12% | Practice |
| Cost per install | Near ₹30 | Practice |
| Customer acquisition cost | ₹375 to ₹250 | Practice |
| Daily registrations | A few hundred | Practice |
| Registration API p99 | 900 ms to 450 ms | Practice |
| Duplicate penny drops | 900 weekly to under 60 | Practice |
| Provider charges avoided | About ₹8,000 monthly | Practice |
| Monthly log volume | About 600 GB | Practice |
| Logging spend | ₹125,000 to ₹46,250 | Practice around PDF’s 63% |
| Log query p50 | 52 seconds to 6 seconds | Practice |
| Log query p95 | 118 seconds to 14 seconds | Practice |
| Log query p99 | 180 seconds to 24 seconds | Practice |
| Services moved to SAM | 5 of 7 | Practice |
| Environment provisioning | 75 minutes to 30 minutes | Practice |
| Fresh setup | 8 hours to 3 hours | Practice |
| Manual setup steps | 12 steps to 4 steps | Practice |

## Metric checks

| Claim | Math |
|---|---|
| PDF p95 improved 40% | `(5.0 - 3.0) / 5.0 = 40%` |
| PDF p99 improved 40% | `(8.0 - 4.8) / 8.0 = 40%` |
| API average fell 50% | `(200 - 100) / 200 = 50%` |
| API p99 fell 50% | `(900 - 450) / 900 = 50%` |
| Onboarding time fell 40% | `(10 - 6) / 10 = 40%` |
| Activation rose 50% | `(12 - 8) / 8 = 50%` |
| CAC fell 33% | `(375 - 250) / 375 = 33.3%` |
| Logging spend fell 63% | `(125000 - 46250) / 125000 = 63%` |
| Log-query p99 fell 86.7% | `(180 - 24) / 180 = 86.7%` |
| Provisioning fell 60% | `(75 - 30) / 75 = 60%` |
| Fresh setup fell 62.5% | `(8 - 3) / 8 = 62.5%` |

```text
Before CAC = ₹30 / 0.08 = ₹375
After CAC  = ₹30 / 0.12 = ₹250
```

The original 200% conversion and 80% CAC claims lack PDF support.

The recommended onboarding bullet does not use them.

## How this pack uses p99

P99 is the time that 99% of requests meet or beat.

Use it for high-volume request and query latency.

This pack uses p99 for:

- statement PDF generation;
- onboarding registration API latency;
- log investigation query latency.

Do not use p99 for five environment-setup trials.

For SAM setup, report median and worst observed time.

## Working timeline

| Time | Main work |
|---|---|
| Late May–June 2022 | Bank statement defects |
| July 2022 | Bank ticket tracking continued |
| July–August 2022 | Onboarding SNS/SQS work |
| Late August 2022 | Penny-drop duplicate fix |
| September 2022 | Logging pipeline, 19 days |
| Late September–November 2022 | AWS SAM rollout |

These projects were scoped and mostly sequential.

## Practice technical stack

- Python 3.9
- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- Amazon SNS and Amazon SQS
- Amazon CloudWatch
- Amazon S3
- AWS Glue Data Catalog
- Amazon Athena
- AWS SAM and CloudFormation
- `pytest`
- GitHub Actions with short-lived AWS roles

Only the Python PDF libraries appear directly in the PDF.

The other stack details are coherent practice choices.

## Interview service labels

These names explain system roles:

- `bank-statement-service`
- `onboarding-service`
- `account-verification-service`
- `credit-check-worker`
- `backend-log-transformer`
- `merchant-profile-service`
- `notification-service`

They are not proven internal names.

## Use rule

Do not claim a practice detail that feels unfamiliar.

Replace it with a smaller true statement.

A simple true answer survives follow-up questions better.