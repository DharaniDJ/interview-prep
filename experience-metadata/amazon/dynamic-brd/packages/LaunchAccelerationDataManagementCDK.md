# LaunchAccelerationDataManagementCDK

| Field | Value |
|---|---|
| What it is | TypeScript CDK package that defines the Launch Acceleration Data Management pipeline and AWS infrastructure |
| Project | Dynamic BRD |
| Language / build | TypeScript CDK (NpmPrettyMuch, package @amzn/launch-acceleration-data-management-cdk) |
| Created | 2024-03-18 |
| Last commit | 2026-12-01 (60475c24) |
| Branches | mainline, agenticWorkflow, redis_cache, ui |
| Owners | Bindle LaunchAccelerationApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | LaunchAccelerationDataManagement/development (primary, 1.0.4415.0 from mainline 60475c24) |
| Pipelines | LaunchAccelerationDataManagement (inferred from name and version set) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
The package defines the CDK pipeline and the stacks for the Launch Acceleration Data Management service (LADMS). It includes the Coral Lambda endpoint stack, DynamoDB, S3, SNS, IAM, VPC, ingestion and MCP stacks, monitoring stacks, and BUC data. Commits show it wiring the S3 event listener, the BRD extraction agent trigger, cross-account access to the workflow account, and a SuperStar connection to DigitalBusinessProfileService.

## Layout
```
.
  .crux_dry_run_build  .crux_template.md  .eslintrc.cjs  .gitignore  .prettierignore  .prettierrc
  AGENTS.md  AUTOSDE.yaml  Config  README.md  cdk.json  package-lock.json  package.json  tsconfig.json
.husky/pre-commit
lib/app.ts  lib/constants.ts
lib/data/buc/
lib/pipeline/  pipeline.ts  pipelineStage.ts  pipelineStages.ts
lib/stacks/    crossAccountObservabilityStack.ts  crossAccountTestPermissionsStack.ts
               deploymentPersonalStacks.ts  deploymentStacks.ts  highLevelMonitoringStack.ts  monitoringStack.ts
lib/stacks/    cleStack/  dynamodb/  iam/  ingestion/  mcp/  s3/  sns/  vpc/
lib/utils/     policies.ts
```

## Key files
| Path | What it does |
|---|---|
| lib/app.ts | CDK app entry; creates the LaunchAccelerationDataManagementPipeline |
| lib/constants.ts | Shared constants |
| lib/pipeline/pipeline.ts | Pipeline definition |
| lib/pipeline/pipelineStage.ts | One pipeline stage |
| lib/pipeline/pipelineStages.ts | List of stages |
| lib/stacks/deploymentStacks.ts | Deployment stacks per stage |
| lib/stacks/deploymentPersonalStacks.ts | Personal-account stacks |
| lib/stacks/monitoringStack.ts | Service monitoring |
| lib/stacks/highLevelMonitoringStack.ts | High-level monitoring |
| lib/stacks/crossAccountObservabilityStack.ts | Cross-account observability |
| lib/stacks/crossAccountTestPermissionsStack.ts | Cross-account test permissions |
| lib/stacks/cleStack/ | CoralLambdaEndpoint stack (named from the folder; contents not shown) |
| lib/stacks/dynamodb/, s3/, sns/, iam/, vpc/ | Resource stacks (contents not shown) |
| lib/stacks/ingestion/, mcp/ | Ingestion and MCP stacks (contents not shown) |
| lib/data/buc/ | BUC data (commits add Subscription Gifting, ALC Gifting and cancel-full-refund BUCs) |
| lib/utils/policies.ts | IAM policy helpers |

## Dependencies
@amzn/coral-constructs ^5.0.1, @amzn/hydra ^4.0.31, @amzn/katal-infrastructure *, @amzn/launch-acceleration-commons-cdk 1.0.0, @amzn/launch-acceleration-data-management-service-model 0.0.1, @amzn/monitoring ^19.4.1, @amzn/star-cdk-lib ^1.0.0, @amzn/superstar-provisioner-cdk *, @amzn/sim-ticket-cdk-constructs ^3.0.1, @amzn/motecdk ^20.0.0, @amzn/pipelines ~4.0.151, cdk-monitoring-constructs ^9.0.0, aws-cdk-lib ^2.150.0, constructs ^10.0.97. Node >=18.

## README
## Welcome!

This package will help you manage Pipelines and your AWS Infrastructure with the power of CDK!

## Useful links:

- [internal link removed: builderhub.corp]
- [package PipelinesConstructs, file README.md]
- [package CDKBuild, file README.md]
- [AWS docs: versions]
- [internal link removed: builderhub.corp]

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-12-01 | jianyume | 60475c24 | Let the S3 event listener copy a wave's shared documents to sibling launches |
| 2026-12-01 | deloke | a93c6405 | feat(superstar): connect LADMS to DigitalBusinessProfileService and request access to its attributes |
| 2026-11-16 | saichinu | b4015ed0 | feat(monitoring): Monitor the Feature Hub GetFeatures and GetFeatureDetail APIs |
| 2026-11-04 | saichinu | 89242e2b | feat(buc): Add ALC Gifting BUC and AUC mappings |
| 2026-10-29 | rushinal | 2dbaef30 | Add BUCs for cancel full refund in IAP |
| 2026-10-28 | rushinal | fecb2f37 | Add AUC mappings for UCB |
| 2026-10-26 | siyizhan | 2e1f787f | Add pause and resume AUC mappings |
| 2026-10-12 | saichinu | 3d676899 | feat(buc): Add Subscription Gifting BUC |
| 2026-10-08 | jainrain | 7f06d096 | fix(iam): Grant LADMS external-link access |
| 2026-10-07 | hankaizy | 3035fc2d | Let the S3 event listener assume the workflow account's DynamoDB access role |
| 2026-10-06 | hankaizy | 58841dbb | BRD Extraction Agent integration with LADMS |
| 2026-10-05 | patlsara | 128c9c59 | Allow workflow accounts to access LADMS external table |
| 2026-09-23 | hankaizy | 0b0d562d | Add trigger to automatically invoke BRD agent when doc is uploaded |
| 2026-09-17 | jianyume | 14e51885 | Alarm and graph the console operations alongside their AWS_IAM twins |
| 2026-09-08 | jianyume | 286d9888 | Remove the CloudFormation gateway responses, now declared in the model |
| 2026-09-03 | jianyume | dbd21c09 | Return authorizer denials as 400, with a template Gateway Responses can actually render |
| 2026-09-03 | jianyume | 085e2e43 | Give authorizer denials a body the frontend can act on |
| 2026-09-03 | kaztahsi | 79e8cc6e | Point gamma ORCA gateway SuperStar dep to beta |
| 2026-08-25 | patlsara | 0da450aa | granting permissions to access workflow lambda |
| 2026-08-21 | patlsara | a9d25405 | creating eternal Tasks table |

## Links found
| Kind | ID or name |
|---|---|
| Package | LaunchAccelerationDataManagementServiceModel |
| Package | LaunchAccelerationDataManagementService |
| Package | LaunchAccelerationCommonsCDK |
| Pipeline | LaunchAccelerationDataManagement |
