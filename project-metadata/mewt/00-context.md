# Context: SuperPe (previously Mewt)

## The company

Mewt was a Bengaluru fintech serving Indian micro, small and medium businesses. It brought several business-bank accounts into one app. It raised a 4.6 million US dollar seed round, led by Quona Capital, reported in June 2022. It claimed more than 200,000 businesses across more than 600 cities. The company is now called SuperPe.

## The team and role

- Role: full-time Software Engineer, May 2022 to November 2022.
- Tech team: about 15 people, including interns. Roles named in the projects: backend engineers, a mobile engineer, a senior engineer, a support lead, a product manager, a growth owner and an engineering manager.
- Users: small-business owners who view money, transfer, accept payments and download statements.

## Tech environment

Python 3.9; AWS Lambda; Amazon API Gateway; Amazon DynamoDB; Amazon SNS and SQS; Amazon CloudWatch; Amazon S3; Kinesis Data Firehose; AWS Glue Data Catalog; Amazon Athena; AWS SAM and CloudFormation; pytest; GitHub Actions with short-lived AWS roles through OpenID Connect; XHTML2PDF (previously Pandas and Matplotlib's PDF backend).

## How the projects fit

| Time | Main work |
|---|---|
| Late May to June 2022 | Bank statement defects (two sprints), ticket tracking into July |
| July to August 2022 | Onboarding with SNS and SQS |
| Late August 2022 | Penny-drop duplicate fix |
| September 2022 | Log pipeline, 19 calendar days; if the last day was 30 September, the day before the vendor plan ended on 1 October, the first day was 12 September |
| Late September to November 2022 | AWS SAM rollout |

The projects were scoped and mostly sequential. The log pipeline's setup exposed the repeated-setup problem that led to SAM. The onboarding worker and the log transformer ended up inside the onboarding and account-verification stacks. The account-verification flow is the shared thread: penny-drop requests, the log pipeline's largest source and the SAM pilot service.

The seven services in the backend: statement service, onboarding service, account-verification service, merchant-profile service, notification service, an older payments service and an older bank-integration service.

## Where sources give different figures

| Item | Figure used | Other figure |
|---|---|---|
| Log work timing | September 2022 | Another account treats logging as an early team problem |
