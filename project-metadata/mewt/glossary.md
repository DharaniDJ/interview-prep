# Glossary

| Term | Meaning |
|---|---|
| p50, p95, p99 | The time that 50%, 95% or 99% of requests meet or beat; p99 shows rare slow cases |
| CAC | Customer acquisition cost: acquisition spend divided by newly activated merchants; also cost per install divided by the install-to-activation rate |
| Activation | An installed app becoming an activated merchant account |
| IST, UTC | India Standard Time; Coordinated Universal Time |
| Pandas, DataFrame | A Python data library and its table object |
| Matplotlib | A Python plotting library whose PDF backend rendered the old statements |
| XHTML2PDF | A Python library that renders HTML into PDF |
| WeasyPrint, PDFKit, PyPDF2 | Other PDF libraries compared or considered |
| Golden file | A stored expected output used to compare test results |
| Feature flag | A switch that sends a share of traffic to a new path |
| SNS | Amazon Simple Notification Service: publish and fan out messages |
| SQS | Amazon Simple Queue Service: durable queue; standard queues deliver at least once |
| Dead-letter queue | A queue that holds messages that failed too many times |
| Idempotency | Running the same operation twice gives one result |
| Outbox | A pattern that stores the event with the data and publishes it later, so no event is lost |
| Correlation ID | One ID passed through every step so logs can be joined |
| Visibility timeout | Time a received queue message stays hidden before another worker can get it |
| HTTP 202 | The request was accepted and processing continues |
| CloudWatch Logs | AWS log collection and search |
| Subscription filter | Sends matching log events to another service |
| Kinesis Data Firehose | Managed delivery stream to S3; later renamed |
| Dynamic partitioning | Firehose writes records into folders chosen by keys |
| Glue Data Catalog | Stores table schemas |
| Athena | SQL over files in S3; partition projection computes partitions without a crawler |
| Workgroup | Athena setting group for limits, encryption and results |
| Parquet | A columnar file format that reduces scanned data |
| Penny drop | A tiny test deposit used to verify a bank account |
| TTL | A DynamoDB setting that deletes expired records later |
| AWS SAM | A CloudFormation transform and tools for serverless apps |
| CloudFormation change set | A preview of stack changes before they apply |
| Stack drift | Resources changed outside the template |
| cfn-lint | A template linter |
| OIDC | OpenID Connect; lets CI assume a short-lived AWS role |
| SSM Parameter Store | Stores configuration values |
| Secrets Manager | Stores secrets |
| Permission boundary | A cap on the permissions roles can have |
| Blast radius | How much a failed deploy can affect |
| Monorepo | One repository holding many services |
| MSME | Micro, small and medium enterprises: the businesses the app served |
| Seed round | The first outside funding round of a young company |
| Fan-out | One published message delivered to several consumers |
| At-least-once delivery | A queue may deliver a message more than once, so consumers must tolerate repeats |
| Raw message delivery | An SNS setting that sends the original message to the queue without a wrapper |
| Conditional write | A database write that succeeds only if a stated condition holds, for example no record exists |
| Sparse index | An index that holds only items that carry the indexed attribute, so it stays small |
| Cold start | The extra time a serverless function takes to start in a new container |
| Dual delivery | Sending the same logs to the old and the new system during a parallel run |
| Partition projection | An Athena setting that computes partition paths from a template instead of reading them from a catalog |
| Presigned link | A time-limited signed link that lets a client fetch a private S3 object |
| Buffer interval | The time Firehose waits to fill a buffer before writing a file |
| Claim record | A record that marks an event ID as being handled, so a second worker skips it |
| Claim expiry | The time after which an unfinished claim can be taken again |
| Base-path mapping | An API Gateway setting that maps a path on a custom domain to one API stage |
| Newline-delimited JSON | A text format with one JSON record on each line |
| CloudWatch Logs Insights | The CloudWatch query tool for searching log groups |
| Smoke test | One authenticated call to a deployed service that must return a success status |
| Shard | A unit of capacity and ordering in a Kinesis data stream |
| Redrive | Moving messages from a dead-letter queue back to the source queue to be processed again |
| API Gateway | AWS service that exposes HTTP APIs and routes requests to Lambda |
| AWS Lambda | AWS service that runs code without managing servers |
| Amazon DynamoDB | AWS key-value and document database |
| Amazon S3 | AWS object storage |
| AWS KMS | AWS key management service used for encryption keys |
| IAM | AWS identity and access management: roles and policies |
| CloudTrail | AWS service that records API calls |
| Event source mapping | The Lambda setting that reads a queue and calls the function with batches of messages |
| HMAC | A keyed hash: a hash that needs a secret key, so it cannot be reversed by trying inputs |
| Amazon Cognito identity pools | An AWS service that exchanges a sign-in for short-lived AWS credentials |
| Transform Lambda | The function Firehose calls to unpack and clean each batch before delivery |
| Error prefix | The S3 folder that holds records that failed the transform |
| Base path | The path on a custom domain that an API Gateway mapping sends to one API stage |
| Freshness alarm | An alarm that fires when no new logs reach S3 within 15 minutes |
| Nearest-rank percentile | The value at position ceil(p x n) in the sorted list of n values; for p99 with 96 values it is the 96th, the largest |

## Public references

| Title | Link |
|---|---|
| Entrackr: Mewt's June 2022 seed round | https://entrackr.com/2022/06/mewt-raises-4-6-mn-in-seed-round/ |
| Forbes profile: Mewt | https://www.forbes.com/profile/mewt/ |
| AWS: Amazon SNS with Amazon SQS | https://docs.aws.amazon.com/sns/latest/dg/sns-sqs-as-subscriber.html |
| AWS: SQS dead-letter queues | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html |
| AWS: SNS-to-SQS encryption | https://docs.aws.amazon.com/sns/latest/dg/sns-enable-encryption-for-topic-sqs-queue-subscriptions.html |
| CloudWatch Logs subscription filters | https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/SubscriptionFilters.html |
| Firehose with CloudWatch Logs | https://docs.aws.amazon.com/firehose/latest/dev/writing-with-cloudwatch-logs.html |
| Firehose delivery behavior | https://docs.aws.amazon.com/firehose/latest/dev/basic-deliver.html |
| Firehose retry behavior | https://docs.aws.amazon.com/firehose/latest/dev/retry.html |
| Firehose dynamic partitioning | https://docs.aws.amazon.com/firehose/latest/dev/dynamic-partitioning.html |
| AWS Glue Data Catalog | https://docs.aws.amazon.com/glue/latest/dg/catalog-and-crawler.html |
| Athena partition projection | https://docs.aws.amazon.com/athena/latest/ug/partition-projection.html |
| Amazon Athena overview | https://docs.aws.amazon.com/athena/latest/ug/what-is.html |
| Athena workgroup controls | https://docs.aws.amazon.com/athena/latest/ug/workgroups-manage-queries-control-costs.html |
| S3 security best practices | https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html |
| AWS: What is AWS SAM | https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html |
| AWS SAM Globals | https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-template-anatomy-globals.html |
| Firehose PutRecordBatch (500 records per call) | https://docs.aws.amazon.com/firehose/latest/APIReference/API_PutRecordBatch.html |
| API Gateway quotas (29-second integration timeout) | https://docs.aws.amazon.com/apigateway/latest/developerguide/limits.html |
| Lambda with SQS (visibility timeout guidance) | https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html |
| EventBridge scheduled rules (one-minute rate) | https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-create-rule-schedule.html |
| AWS SAM local testing | https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local.html |
| AWS SAM CLI configuration | https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html |
| AWS SAM gradual deployments | https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/automating-updates-to-serverless-apps.html |
| CloudFormation drift detection | https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html |
| CloudFormation resource import | https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import.html |
