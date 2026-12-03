# LaunchAccelerationDataManagementServiceModel

| Field | Value |
|---|---|
| What it is | Smithy model (API and data types) for the Launch Acceleration Data Management service |
| Project | Dynamic BRD |
| Language / build | Smithy model package (Brazil Gradle 8.x, JDK17, Smithy2Coral, SmithyApiGatewayInternal) |
| Created | 2024-04-29 |
| Last commit | 2026-12-02 (9a630f1a) |
| Branches | mainline, agenticWorkflow, qitiany |
| Owners | Bindle LaunchAccelerationApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary LaunchAccelerationDataManagement/development (1.0.21321.0 from mainline 1163c4fd). 16 consuming version sets: DcpAl2/my-live, DeviceSubscriptionsLaunchAccelerationPlugin/development, DigitalBusinessProfileService/development, DigitalCentralFeatureHubWebsite/development, DigitalCentralGenAIAssistant/development, DigitalPaymentLaunchAcceleration/development-zouzhihe-clone, EywaLAPluginLambda/development, FRKImplementation/development, LaunchAccelerationApplication/development, LaunchAccelerationDataManagement/development, LaunchAccelerationOrchestrationService/development, LaunchAccelerationWorkflow/development, SubscriptionLifecycleMessageConsumer/release, SubscriptionSwayamOnboardingPlugin/development, YMSSwayamOnboardingPlugin/development, live |
| Pipelines | LaunchAccelerationDataManagement (inferred from primary version set name) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
The package defines the API of the Launch Acceleration Data Management service in Smithy. It lists the operations, including console variants, and the shared data model: TaskIds, launch input keys, workflow names, page components, compliance, approval plan, external links and custom traits. The Smithy model is turned into an API Gateway OpenAPI definition and a Coral model. Many teams add TaskIds and launch input keys here, as the commit log shows (POA, TVOD, accounting, PVC and others).

## Layout
```
.
  .crux_dry_run_build  .crux_template.md  .gitignore  AGENTS.md  AUTOSDE.yaml
  Config  build.gradle.kts  settings.gradle.kts  smithy-build.json
model/
  approvalPlan.smithy  auditInputKeys.smithy  clientOnboardingData.smithy  clientUatInputs.smithy
  commonModel.smithy  compliance.smithy  externalLink.smithy  launchInputKeys.smithy  main.smithy
  pageComponent.smithy  primitives.smithy  taskExecutionOutput.smithy  taskIds.smithy
  traits.smithy  workflowNames.smithy
model/operations/
  addExternalLink  bulkUpdateWorkflowStatus  cloneLaunchInput  coordinateSharedTask  createLaunchInput
  createUploadUrl  deleteExternalLink  deleteLaunchInput  deleteWaveLaunch  executeTask  generateUniqueId
  getBusinessLaunches  getBusinessMappings  getBusinessUseCases  getComplianceDefinition  getFeatureDetail
  getFeatures  getLaunchDocuments  getLaunchInput  getLaunchRecommendations  getLaunchSummary
  getPageComponents  getWaveLaunchSummary  ... (.smithy files)
model/operations/console/
  bulkUpdateWorkflowStatusConsole  cloneLaunchInputConsole  createLaunchInputConsole  createUploadUrlConsole
  deleteLaunchInputConsole  deleteWaveLaunchConsole  executeTaskConsole  getLaunchDocumentsConsole
  getLaunchInputConsole  getLaunchSummaryConsole  getPageComponentsConsole  getWaveLaunchSummaryConsole
  submitLaunchInputConsole  updateLaunchInputConsole  updateWorkflowStatusConsole (.smithy files)
src/main/java/com/
```

## Key files
| Path | What it does |
|---|---|
| model/main.smithy | Service definition |
| model/taskIds.smithy | TaskId enum (commits add TaskIds here) |
| model/launchInputKeys.smithy | LaunchInput key enum |
| model/workflowNames.smithy | Workflow names |
| model/traits.smithy | Custom traits (commit adds @perLaunch) |
| model/pageComponent.smithy | Page component shapes for GetPageComponents |
| model/compliance.smithy | Compliance definition shapes |
| model/approvalPlan.smithy | Approval plan shapes |
| model/clientOnboardingData.smithy | Client onboarding data shapes |
| model/clientUatInputs.smithy | Client UAT input shapes |
| model/auditInputKeys.smithy | Audit input keys |
| model/taskExecutionOutput.smithy | Task execution output shapes |
| model/externalLink.smithy | External link shapes |
| model/commonModel.smithy, primitives.smithy | Common shapes and primitives |
| model/operations/*.smithy | One file per API operation |
| model/operations/console/*.smithy | Console variants of operations |
| smithy-build.json | Smithy build projections |
| Config | Brazil build config (smithymodel and coralmodel targets) |

## Dependencies
Dependencies: Smithy2CoralLib 3.0, SmithyAwsCoreModelInternal 3.0, smithy-aws-traits 1.x, smithy-aws-apigateway-traits 1.x.
Build tools: JDK17, BrazilGradle 8.x, AwsSmithyModelPackageGradlePlugin 8.x, smithy-cli/build/openapi 1.x, smithy-aws-apigateway-openapi 1.x, SmithyApiGatewayInternal 3.0, Smithy2CoralBuild 3.1, CoralGenerator 1.2.

## README
_No README._

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-12-02 | adirp | 9a630f1a | Add EJEM Sync TaskId |
| 2026-12-01 | deloke | 1163c4fd | feat(model): add businessId, regions and LIVE_CONFIG for live-configuration prefill |
| 2026-12-01 | hankaizy | bc5c7bb8 | fix(model): Share Activation Charge across a wave's countries |
| 2026-12-01 | nitsekar | 25fb7de4 | Add TVOD task IDs: Boomerang Configuration, and ATVPS Retail Marketplace Configuration |
| 2026-11-30 | gsvram | 23c450a2 | feat(taskIds): Add AccountingUatOnboardingCreation TaskId |
| 2026-11-30 | zouzhihe | 6f6db660 | feat(model): Add poaAuthoritativeCalcWeblab launch input for the authoritative price calculation CR |
| 2026-11-26 | pkhushii | ebc7139f | feat(model): Add FX rate provider launch inputs for PVC |
| 2026-11-25 | mattnobc | 21a0da9a | feat(model): Add PVChannelsAppleIAP TaskIds |
| 2026-11-24 | shiramac | 8f6f0368 | feat(taskIds): Add DevoAsinCreation and ProdAsinCreation TaskIds |
| 2026-11-24 | hankaizy | b0d2c1b5 | Fix exceptionScope for the SOR decision keys |
| 2026-11-20 | nitsekar | 81995301 | Add new task for DPS marketplace config, and a new launch input key for CAE functional currency |
| 2026-11-20 | zouzhihe | 84626156 | feat(model): Reserve POA task ids and launch inputs for the remaining PaymentMethodLaunch steps |
| 2026-11-19 | nitsekar | 0e74a3d0 | Add task IDs and launch input keys for two new TVOD tasks - MAPS datetime formatting auto CR, and launch MCM execution manual task |
| 2026-11-19 | nvchinta | a0680fc1 | feat(model): add plan transition Subs and YMS SIM task ids |
| 2026-11-19 | vishsiva | 4c23d3dd | feat(model): Add POA Launch Hub task ids |
| 2026-11-19 | nitsekar | a6ad1043 | Add a new product tax classification key that holds multiple classification codes for TVOD |
| 2026-11-19 | zouzhihe | af5e1d49 | feat(model): Add POA DA client task ids and evidence-link inputs |
| 2026-11-18 | nvchinta | 7f7a6fa9 | feat(model): add onboardingBlocked to GetFeatureDetailResponse |
| 2026-11-18 | deloke | c17dfaad | feat(model): mark per-launch LaunchInputs with @perLaunch |
| 2026-11-18 | zouzhihe | a5393144 | feat(model): Add POA UAT task ids and launch inputs |

## Links found
| Kind | ID or name |
|---|---|
| Package | LaunchAccelerationDataManagementService |
| Package | LaunchAccelerationDataManagementCDK |
| Package | LaunchAccelerationDataManagementServiceTypescriptModel |
| Pipeline | LaunchAccelerationDataManagement |
