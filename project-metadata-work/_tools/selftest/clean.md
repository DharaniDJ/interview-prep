# Clean sample
Parker is the AI assistant. Federated KB holds documents for the BRD flow.
1. A user uploads a PDF of 5 MB to S3.
2. An SQS message starts a Lambda that runs for up to 15 minutes.
3. Step Functions calls Bedrock Titan embeddings and writes to OpenSearch Serverless.
Latency P99 is 2.5 seconds over 30 days, measured in CloudWatch.
Retries use 3 attempts with 2 second backoff, and a dead-letter queue keeps failures.
See the [Lambda guide](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html) for limits.
The portal uses React Hook Form with TanStack Query and a feature flag.
