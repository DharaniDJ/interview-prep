# DigitalCentralDataIngestionJavaLambdaCDK

| Field | Value |
|---|---|
| What it is | CDK infrastructure and pipeline definition for the data ingestion Lambdas |
| Project | Federated KB / RAGAS gate |
| Language / build | TypeScript CDK (NpmPrettyMuch, aws-cdk-lib 2.x) |
| Created | 2025-02-04 |
| Last commit | 2026-10-20 (2fc41f29) |
| Branches | mainline (HEAD), poc |
| Owners | Bindle DigitalCentralDataIngestionJavaLambda; owner bisib; team DA-Launch-Acceleration |
| Version sets | DigitalCentralDataIngestionJavaLambda/development (latest build 1.0.1133.0) |
| Pipelines | DigitalCentralDataIngestionJavaLambda (named in README) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
CDK package that defines the pipeline and AWS stacks for the data ingestion Lambdas: one stack per Lambda, DynamoDB, S3 buckets (raw, processed, service documentation, Federated KB), a Step Functions asset ingestion workflow, VPC and monitoring. Its README points to the pipeline named DigitalCentralDataIngestionJavaLambda and tells developers to use cdk diff and pipeline diff for testing.

## Layout
```
.amazon/coverlay/  .crux_template.md  .eslintrc.cjs  .gitignore  .prettierrc  AGENTS.md  AUTOSDE.yaml
Config  README.md  cdk.json  package.json  package-lock.json  tsconfig.json
lib/
  app.ts  constants.ts  devEnvironment.ts  metric-constants.ts
  pipeline/    pipeline.ts  pipelineStages.ts
  stacks/dynamoDB/     ddbStack.ts  ddbTable.ts
  stacks/lambda/       dataConnectorStack.ts  dataPreprocessorStack.ts  dataRefreshStack.ts  dataSynchronizerStack.ts
                       federatedKbIngestionStack.ts  federatedKbS3ListenerStack.ts  federatedKbS3SyncStack.ts
                       ingestionManagerStack.ts  serviceStack.ts  vpcStack.ts
  stacks/monitoring/   monitoringStack.ts
  stacks/s3/           bucketStack.ts  federatedKbBucketStack.ts  processedAssetDataStoreStack.ts
                       rawAssetDataStoreStack.ts  serviceDocumentationStoreStack.ts
  stacks/workflow/     assetIngestionWorkflowStack.ts
  utils/               lambda.ts
```

## Key files
| Path | What it does |
|---|---|
| lib/app.ts | CDK app entry point |
| lib/pipeline/pipeline.ts | Pipeline definition |
| lib/pipeline/pipelineStages.ts | Pipeline stages |
| lib/constants.ts | Constants |
| lib/devEnvironment.ts | Dev environment settings |
| lib/metric-constants.ts | Metric names |
| lib/stacks/lambda/dataConnectorStack.ts | Data connector Lambda stack |
| lib/stacks/lambda/dataRefreshStack.ts | Data refresh Lambda stack |
| lib/stacks/lambda/ingestionManagerStack.ts | Ingestion manager Lambda stack |
| lib/stacks/lambda/dataPreprocessorStack.ts | Data preprocessor Lambda stack |
| lib/stacks/lambda/dataSynchronizerStack.ts | Data synchronizer Lambda stack |
| lib/stacks/lambda/federatedKbIngestionStack.ts | Federated KB ingestion Lambda stack |
| lib/stacks/lambda/federatedKbS3ListenerStack.ts | Federated KB S3 listener Lambda stack |
| lib/stacks/lambda/federatedKbS3SyncStack.ts | Federated KB S3 sync Lambda stack |
| lib/stacks/dynamoDB/ddbStack.ts | DynamoDB stack |
| lib/stacks/workflow/assetIngestionWorkflowStack.ts | Asset ingestion Step Functions workflow |
| lib/stacks/monitoring/monitoringStack.ts | Monitoring and alarms |
| lib/stacks/s3/federatedKbBucketStack.ts | Federated KB bucket |
| lib/stacks/s3/processedAssetDataStoreStack.ts | Processed asset data store |
| lib/stacks/s3/rawAssetDataStoreStack.ts | Raw asset data store |
| package.json | npm dependencies and scripts |

_Descriptions come from file names, the README and AGENTS.md; source bodies were not read._

## Dependencies
package.json: @amzn/brazil ^2.0.4, @amzn/pipelines ^4.0.8, @amzn/hydra ^4.0.25, @amzn/motecdk ^27.2.0, @amzn/sim-ticket-cdk-constructs ^3.0.6, @amzn/superstar-provisioner-cdk, aws-cdk-lib ^2.114.0, constructs ^10.0.79.
Dev: typescript ~5.0.3, jest ^29.3.1, ts-jest, eslint ^8.23.0, prettier ^2.7.1.

## README
## Welcome!

This package will help you manage Pipelines and your AWS Infrastructure with the power of CDK!

You can view this package's pipeline, DigitalCentralDataIngestionJavaLambda [pipeline DigitalCentralDataIngestionJavaLambda]

## Development

```bash
brazil ws create --name DigitalCentralDataIngestionJavaLambda
cd DigitalCentralDataIngestionJavaLambda
brazil ws use \
  --versionset DigitalCentralDataIngestionJavaLambda/development \
  --package DigitalCentralDataIngestionJavaLambdaCDK
cd src/DigitalCentralDataIngestionJavaLambdaCDK
brazil-build
```

### Testing

1. DigitalCentralRegistryServiceCDK: `bb clean && bb`

2. #### [CDK diff results]: `bb cdk diff <stack-name>`/ `bb cdk diff`

```
This shows what change will be made to CloudFormation stack. Can provide a [internal link removed: paste] link if the diff result is long.
```

3. Next you will need to fetch the AWS account credentials. These credentials will need to be periodically refreshed.

`ada credentials update --account=148761638044 --provider=conduit --role=IibsAdminAccess-DO-NOT-DELETE --once`

#### [Pipeline diff results]: `bb diff:pipeline`

```
This shows what change will be made to pipeline at [pipeline DigitalCentralRegistry]. You can provide a [internal link removed: paste] link if the diff result is long.
```

## Useful links:

- [internal link removed: builderhub.corp]
- [package PipelinesConstructs, file README.md]
- [package CDKBuild, file README.md]
- [AWS docs: versions]

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-10-20 | sindhugi | 2fc41f29 | fix(ingestion): Fix alarms, DLQ grant and doc deploy filter |
| 2026-10-15 | sindhugi | 89746a86 | fix(data-refresh): Grant lambda send on its DLQ |
| 2026-08-13 | jainrain | 0b8153f0 | feat(federated-kb): Grant Quick Suite read access to processed KB bucket |
| 2026-08-05 | vibhuvt | bbfc5406 | Add retry, DLQ, concurrency cap, and prod-only SEV3 ticket alarms to the federated KB S3 sync Lambda |
| 2026-07-29 | vibhuvt | 5bc6d9d3 | Export FederatedKbS3Sync Lambda ARN for cross-stack invocation |
| 2026-06-26 | vibhuvt | 1de56a50 | Add dedicated sync metadata S3 bucket for ETag storage, replacing processed bucket to avoid Bedrock indexing |
| 2026-06-23 | vibhuvt | 23d484db | Add kms:Decrypt permission to FederatedKbS3Sync Lambda for SSE-KMS encrypted customer buckets |
| 2026-06-23 | himasagt | 9955ea37 | CloudCover: register pipeline 7437491 as externalId via CLOUDCOVER_PIPELINE_ID env var (non-prod) |
| 2026-06-19 | vibhuvt | b56632ec | Add dynamodb:GetItem permission to FederatedKbS3Sync Lambda role for ETag lookup |
| 2026-06-19 | himasagt | 39e62840 | Fix CloudCover approval step: add dependsOn for Hydra test steps |
| 2026-06-18 | vibhuvt | 04948809 | Add FederatedKbS3Sync Lambda stack with EventBridge cron trigger for cross-account S3 bucket polling |
| 2026-06-12 | himasagt | 7bb72b8c | Onboard DigitalCentralDataIngestionJavaLambda CDK to Cloud Cover: env vars, IAM, approval step |
| 2026-06-01 | khshort | 067d6a78 | Upgrade NpmPrettyMuch from 1.1 to 1.10 |
| 2026-05-13 | egbot | d9164575 | chore: Generate_AGENTS_MD |
| 2026-04-22 | vibhuvt | eaaf8b65 | Adding ddb permission to the hydraTest |
| 2026-04-22 | vibhuvt | 49ca45f7 | Fix pipeline integration tests |
| 2026-04-21 | vibhuvt | 4935c65a | Add Hydra pipeline step for KB file upload integration test with scoped S3 and Bedrock permissions |
| 2026-04-21 | vibhuvt | 4e450020 | Add KB file upload E2E integration test with Hydra pipeline configuration |
| 2026-04-08 | vibhuvt | b0b333d7 | Added Object Removed notification to s3ListnerLambda |
| 2026-03-25 | vibhuvt | 2fb871c6 | Add CORS PUT config to federated KB raw bucket for pre-signed URL uploads |

## Links found
| Kind | ID or name |
|---|---|
| Pipeline | DigitalCentralDataIngestionJavaLambda |
| Pipeline | DigitalCentralRegistry (named in README text) |
| Package | DigitalCentralDataIngestionJavaLambda |
| Package | DigitalCentralRegistryServiceCDK |
| Package | PipelinesConstructs |
