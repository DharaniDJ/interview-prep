# LaunchAccelerationCommonsCDK

| Field | Value |
|---|---|
| What it is | Shared CDK library for Launch Acceleration: DynamoDB seeders, SIM template publisher, federated task definitions, and MCP Gateway target config with tool schemas |
| Project | Dynamic BRD |
| Language / build | TypeScript CDK library (Brazil NpmPrettyMuch 1.10, CDKBuild 4.x, TypeScript ~5.0.4) |
| Created | 2024-06-18 |
| Last commit | 2026-12-02 (c363aded) |
| Branches | mainline (the commit log also lists a dev branch on early commits) |
| Owners | Bindle LaunchAccelerationApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary LaunchAccelerationDataManagement/development (1.0.3077.0). Also consumed by LaunchAccelerationOrchestrationService, LaunchAccelerationWorkflow and DigitalCentralGenAIAssistant (development version sets) |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
The library is consumed by downstream CDK applications and does not deploy infrastructure on its own. The commons module has the `DynamoDBSeeder` (write-only, custom resource) and `DynamoDBSyncSeeder` (Lambda-backed full sync that also deletes orphan records) constructs with their stack wrappers, task definition types, and, in the current tree, a federated task definition support layer with a validator and an S3 and SIM template publisher. The data folder holds beta and prod task definitions. The MCP module exports `LaunchAccelerationGatewayTargetConfig` (a lambda target named LaunchAcceleration, beta in us-west-2 and prod in us-east-1) and JSON schemas for the Launch Acceleration MCP tools.

## Layout
```
.crux_dry_run_build, .crux_template.md, .eslintignore, .eslintrc.cjs, .gitignore,
.prettierignore, .prettierrc, AGENTS.md, AUTOSDE.yaml, Config, cdk.json,
package-lock.json, package.json, tsconfig.json
.husky/pre-commit
lib/
  index.ts
  commons/
    constants.ts, dynamodb_seeder.ts, dynamodb_sync_seeder.ts, federated_task_definitions.ts,
    s3_template_publisher.ts, task_definition_types.ts, validate_task_definitions.ts
    stacks/   dynamodb_seeder_stack.ts, dynamodb_sync_seeder_stack.ts,
              regional_task_definition_seeder_stack.ts, sim_template_publisher_stack.ts
    sync-seeder-lambda/index.js
    template-publisher-lambda/index.js
  data/taskDefinitions/   index.ts, beta/, prod/
  mcp/
    constants.ts, gateway-config.ts, index.ts
    schemas/  createClonedLaunch, getBusinessConfig, getLaunchFormRecommendations,
              getLaunchStatusInfo, getWaveLaunchStatusInfo (.schema.json), schema.ts
```
The beta and prod task definition folders were listed without file names at the depth fetched.

## Key files
| Path | What it does |
|---|---|
| lib/index.ts | Barrel export of the public API |
| lib/commons/dynamodb_seeder.ts | DynamoDBSeeder: writes items with BatchWriteItem (batches of 25) through AwsCustomResource; does not remove orphans |
| lib/commons/dynamodb_sync_seeder.ts | DynamoDBSyncSeeder: puts desired items from an S3 asset, scans and deletes orphans, using a Node.js 20.x Lambda |
| lib/commons/stacks/dynamodb_seeder_stack.ts, dynamodb_sync_seeder_stack.ts | DeploymentStack wrappers (SoftwareType.INFRASTRUCTURE) |
| lib/commons/stacks/regional_task_definition_seeder_stack.ts | Seeder stack for regional task definitions |
| lib/commons/stacks/sim_template_publisher_stack.ts | Stack for publishing SIM templates |
| lib/commons/s3_template_publisher.ts, template-publisher-lambda/index.js | Template publishing to S3 (cross-account, per the Sept 2026 commits) |
| lib/commons/federated_task_definitions.ts | Federated task definition support |
| lib/commons/validate_task_definitions.ts | Shared task-definition validator for federated packages |
| lib/commons/task_definition_types.ts | Types: RegionalTaskDefinitionRegistryRecord, TaskTypeRegistryRecord, TaskDefinitionMap, TaskTypeMap, Stage and Region enums |
| lib/commons/sync-seeder-lambda/index.js | Plain JS Lambda for the sync seeder (excluded from tsc) |
| lib/data/taskDefinitions/index.ts | Entry for the central task definitions data |
| lib/mcp/gateway-config.ts | Stage-keyed MCP Gateway target config; points to the LaunchAccelerationMcpTool Lambda per stage |
| lib/mcp/constants.ts | Account IDs, regions, Lambda name, base config |
| lib/mcp/schemas/*.schema.json | JSON schemas for MCP tools; validated at build time with the validator from DigitalCentralMCPGatewayCommonsCDK |
| lib/mcp/schemas/schema.ts | Aggregates the schemas into LA_TOOL_SCHEMAS |
| AGENTS.md | Generated overview (it lists three schemas and does not mention the federated and template publisher files) |
| package.json | Build copies schemas and both lambda folders into dist, then validates schemas |

Schema facts from AGENTS.md: createClonedLaunch needs business, marketplaceCountries and desiredLaunchDate; getBusinessConfig needs clientBusiness; getLaunchStatusInfo needs business.

## Dependencies
- Brazil: DigitalCentralMCPGatewayCommonsCDK 1.0, LaunchAccelerationDataManagementServiceTypescriptModel 1.0; build tools NodeJS default, NpmPrettyMuch 1.10, CDKBuild 4.x
- npm: aws-cdk-lib ^2.148.1, constructs ^10.3.0, aws-sdk (any), @amzn/pipelines ^4.0.140, @amzn/digital-central-mcp-gateway-commons-cdk ^1.0.0, @amzn/launch-acceleration-data-management-service-model ^0.0.1
- Dev: typescript ~5.0.4, eslint ^8.57.0, prettier ^2.8.8, husky ^8.0.0, lint-staged ^15.2.2
- No tests: the test script is `echo OK`

## README
_No README._

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-12-02 | adirp | c363aded | Add EJEM Sync SIM task definition |
| 2026-12-01 | gsvram | e48551d6 | feat(task-defs): Add Accounting UAT onboarding creation task |
| 2026-11-19 | shiramac | 7877f6fc | feat(task-defs): Add Devo and Prod ASIN creation defaults |
| 2026-11-13 | kaztahsi | 47d62729 | Declare prior test plan ids as UAT plugin inputs |
| 2026-11-01 | pkhushii | de6410bd | feat(taskdefs): Re-add AST and Fire TV ACM and add FlareOtcConfig |
| 2026-10-30 | pkhushii | 0287c120 | Revert "feat(taskdefs): Add AST strings localisation and Fire TV ACM tasks" |
| 2026-10-30 | pkhushii | ff7bb1d6 | Revert "fix(taskdefs): Scope the AST and Fire TV ACM tasks as shared" |
| 2026-10-29 | pkhushii | a49e157c | fix(taskdefs): Scope the AST and Fire TV ACM tasks as shared |
| 2026-10-29 | pkhushii | 5ecc1345 | feat(taskdefs): Add AST strings localisation and Fire TV ACM tasks |
| 2026-10-27 | aronlin | 28fdd7a4 | feat(taskdefs): Convert DSAR onboarding to plugin task |
| 2026-10-20 | aronlin | 627133c5 | feat(taskdefs): add customer facing display name input task |
| 2026-10-02 | jinzhaof | 9dab1d02 | Add LA_DEFAULT_TASK_DEFINITIONS_PACKAGE so the central LA#DEFAULT#DEFAULT task definitions can be se |
| 2026-09-17 | deloke | bb768c13 | Add shared task-definition validator for federated packages |
| 2026-09-15 | deloke | 2158450d | Flip SIM/SIMT/AUTO_CR template refs to the 'default/' prefix |
| 2026-09-11 | deloke | ae3c4c96 | Add cross-account SIM template publishing + federated task-definition support |
| 2026-09-10 | saichinu | 76970661 | feat(taskdefs): send the ARID to the FRK plugins |
| 2026-09-07 | aryaryn | 76922bf5 | Add FRK Gamma E2E Regression SIM task definition |
| 2026-09-02 | heflo | e97ac0d1 | feat: Swap AddEmailSuppression Lambda ARNs from SubscriptionSwayamOnboardingPlugin to SEHS CDK |
| 2026-08-25 | jianyume | 145bbfd0 | Add SWA-DMA Diff/Approval/Deployment task definitions |
| 2026-08-21 | adirp | db0a5490 | Removing unnecessary FrkJLMapBeta_journalLineMappingBeta input attribute from Flare Onboarding plugi |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralMCPGatewayCommonsCDK |
| Package | LaunchAccelerationDataManagementServiceTypescriptModel |
| Package | LaunchAccelerationTaskDefinitions |
