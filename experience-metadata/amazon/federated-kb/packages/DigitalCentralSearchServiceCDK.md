# DigitalCentralSearchServiceCDK

| Field | Value |
|---|---|
| What it is | CDK infrastructure and self-mutating pipeline for the Digital Central Search Service: ECS Fargate service, API Gateway, Kendra GenAI index with S3 data sources, monitoring |
| Project | Federated KB |
| Language / build | TypeScript CDK (Brazil NpmPrettyMuch, Jest, ESLint, Prettier, TypeScript ^5.9.2) |
| Created | 2025-09-03 |
| Last commit | 2026-06-24 (4a553a4c) |
| Branches | mainline |
| Owners | Bindle DigitalCentralSearchService; owner bisib; team dcp-swayam-dev |
| Version sets | Primary DigitalCentralSearchService/development (1.0.287.0) |
| Pipelines | DigitalCentralSearchService (the pipeline named in the service README; a commit message cites pipeline ID 8451355 for CloudCover registration) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
The package defines every AWS resource for the search service and the pipeline that deploys it. Beta is us-west-2 (account 148761638044) and prod is us-east-1 (account 329599655856). Prod uses a OnePod deployment first (5% of traffic, 30 minute bake with alarm monitoring), then the fleet (1 minute bake), gated by US Working Hours and Digital Availability - NA time window blockers. The search index is Amazon Kendra GenAI Enterprise Edition (2 query units, 1 storage unit) fed by S3 data sources that sync every 15 minutes Monday to Friday. Alarms create SEV3 SIM tickets in prod.

## Layout
```
.eslintrc.cjs, .gitignore, .prettierignore, .prettierrc, AGENTS.md, AUTOSDE.yaml, Config,
README.md, cdk.context.json, cdk.json, jest.config.js, package-lock.json, package.json, tsconfig.json
lib/
  api_gateway.ts, app.ts, approval_workflow.ts, ecs_cluster.ts, ecs_service.ts,
  foundational_resources.ts, kendra_index.ts, kendra_s3_datasource.ts,
  personalHostedZoneStack.ts, personalStack.ts, superStarStack.ts, vpc.ts
  common/       constants.ts, dashboard_helper.ts, kendra-constants.ts
  constructs/   log_group.ts
  stacks/monitoring/  api_monitoring.ts, dependency_monitoring.ts, ecs_monitoring.ts,
                      elb_monitoring.ts, monitoring_config.ts, monitoring_stack.ts
  utils/        alarm_helper.ts, failure_alarm_helper.ts
test/           ecs_service.test.ts
```

## Key files
| Path | What it does |
|---|---|
| lib/app.ts | CDK app entry and pipeline definition (beta, prod OnePod, prod fleet) |
| lib/api_gateway.ts | API Gateway REST API built from the Smithy OpenAPI spec |
| lib/approval_workflow.ts | Hydra integration and load test steps for approval workflows |
| lib/ecs_cluster.ts | Fargate cluster with Container Insights v2 |
| lib/ecs_service.ts | Fargate service, task definition, auto-scaling, FluentBit sidecar |
| lib/foundational_resources.ts | ALB, NLB, DNS, certificates, AAA, log groups, S3 access logs |
| lib/kendra_index.ts | Kendra GenAI Enterprise index with custom fields (domain, capabilityType, documentType, serviceName, capabilitySubType, secondaryDomain, description, tags) |
| lib/kendra_s3_datasource.ts | Kendra S3 data sources and sync schedule, exclusion patterns |
| lib/superStarStack.ts | SuperStar service provisioning and CloudAuth dependency |
| lib/vpc.ts | VPC, subnets, VPC endpoints, flow logs |
| lib/personalStack.ts, lib/personalHostedZoneStack.ts | Personal stack factory and DNS zone |
| lib/common/constants.ts | Service name, accounts, stages, domain names, bucket names |
| lib/common/kendra-constants.ts | Kendra index fields and S3 bucket configs per stage |
| lib/stacks/monitoring/*.ts | API, dependency (Kendra), ECS and ELB alarms and dashboards |
| lib/utils/alarm_helper.ts | Alarm creation with SIM ticketing (prod only) |
| test/ecs_service.test.ts | Unit test for the ECS service stack |

Cross-package references named in AGENTS.md: DigitalCentralSearchService (application container), DigitalCentralSearchServiceImageBuild, DigitalCentralSearchServiceLogImageBuild (FluentBit sidecar), DigitalCentralSearchServiceModel (Smithy model, OpenAPI spec), DigitalCentralSearchServiceTests (Hydra tests).

## Dependencies
- @amzn/pipelines ^4.0.94, @amzn/hydra ^4.0.26, @amzn/brazil ^2.0.4, @amzn/star-cdk-lib ^1.0.0, @amzn/superstar-provisioner-cdk ^4.0.7, @amzn/secure-cdk-sdo-blueprint ^2.0.1, @amzn/katal-infrastructure, @amzn/sim-ticket-cdk-constructs
- aws-cdk-lib ^2.196.0, constructs ^10.0.79
- Dev: @amzn/personal-stacks ^4.0.18, @amzn/cloudwatch-dashboards-wiki-cdk-construct, jest ^29.3.1, ts-jest ^29.0.3, eslint ^8.23.0, prettier ^2.7.1, typescript ^5.9.2

## README
The README is the stock BuilderHub CDK template text. In short:

- The package holds the CDK classes for the native AWS resources, written in TypeScript and built with NpmPrettyMuch. A build produces CloudFormation templates under `./build/cdk.out`.
- The app creates 6 stacks in a developer account plus bootstrap stacks: a VPC stack, an Application Definition stack (Superstar environment, CloudAuth VPC link, AAA service, DNS entries), an ECS Cluster stack (cluster, load balancer, second listener for the OnePod Hydra test), ECS OnePod and Fleet Service stacks (services and metric filters), ECS OnePod and Fleet Monitoring stacks (log group alarms) and a pipeline stack.
- Tour: `lib/app.ts` defines the CDK app and the self-mutating pipeline (`selfMutate` true) triggered by pushes to mainline; `lib/foundational_resources.ts` is the Application Definition stack; `lib/approval_workflow.ts` holds approval workflow steps such as Hydra integration tests; `lib/ecs_cluster.ts`, `lib/ecs_service.ts`, `lib/monitoring.ts` and `lib/vpc.ts` define their stacks; `package.json` manages the build and dependencies.
- Most service-specific resources belong in `lib/ecs_service.ts`.

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-06-24 | kaztahsi | 4a553a4c | Update ecs service to 1vCPU |
| 2026-06-24 | kaztahsi | 2519a950 | Adding ecs startup grace period |
| 2026-06-19 | himasagt | c6718d0b | CloudCover: register pipeline 8451355 as externalId via CLOUDCOVER_PIPELINE_ID env var (non-prod) |
| 2026-06-18 | himasagt | e96cc33c | Fix CloudCover approval step: add dependsOn for integration test step |
| 2026-06-11 | himasagt | 94853838 | Onboard DigitalCentralSearchServiceCDK to Cloud Cover runtime coverage |
| 2026-05-13 | egbot | a719b104 | chore: Generate_AGENTS_MD |
| 2026-01-07 | jainrain | 145ef078 | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-11-10 | skariyat | c1517564 | Adding time window blockers for pipeline |
| 2025-11-03 | jainrain | 0174a1ed | feat: add AUTOSDE.yaml file and import DA Code Review AutoSDE rules |
| 2025-10-29 | skariyat | 290619d9 | Enabling alarm actions for prod |
| 2025-10-28 | skariyat | 5c665f81 | Updating API alarm thresholds for latency |
| 2025-10-22 | vibhuvt | 1399a4d2 | Making capabilitySubType displayable field as true so that it shows up in metadata in search results |
| 2025-10-20 | vibhuvt | a63ebcb1 | Added capabilitySubType to the kendra Index Fields |
| 2025-10-16 | jainrain | 158d404d | Added description facet definition to Kendra |
| 2025-10-15 | vibhuvt | 90b77cc4 | Add critical alarms composite for deployment approval workflow along with bake time |
| 2025-10-14 | skariyat | 87e7cc05 | Removing cloudwatch dashboards role as it already exists in the account |
| 2025-10-10 | skariyat | 39bffcce | Adding alarms and dashboards for APIs, ECS, ELB, and Kendra metrics |
| 2025-10-06 | skariyat | 80b49f68 | Removing onepod listners for beta |
| 2025-10-03 | skariyat | cabb372f | Removing blank apporval workflow steps and fixing integ test params |
| 2025-10-02 | skariyat | 5238c1fd | Adding api gateway invoke perms to hydra and removing prod integration test workflow |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralSearchService |
| Package | DigitalCentralSearchServiceModel |
| Package | DigitalCentralSearchServiceImageBuild |
| Package | DigitalCentralSearchServiceLogImageBuild |
| Package | DigitalCentralSearchServiceTests |
| Pipeline | DigitalCentralSearchService |
