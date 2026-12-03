# LaunchAccelerationLambdaCommons

| Field | Value |
|---|---|
| What it is | Shared Java library for the Launch Acceleration lambdas (DAOs, POJOs, proxies, Dagger modules, handler base classes) |
| Project | Dynamic BRD |
| Language / build | Java 17 (Brazil Gradle 7.x, Dagger, Lombok) |
| Created | 2024-03-06 |
| Last commit | 2026-12-02 (eb24a145, on branch bespokeExecutor); mainline: 2026-11-27 (911d2c53) |
| Branches | mainline, agenticWorkflow, bespokeExecutor, samtest, samtestbranch, t2, test |
| Owners | Bindle LaunchAccelerationApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary LaunchAccelerationWorkflow/development (1.0.6046.0 from mainline 911d2c53). 3 consuming: LaunchAccelerationDataManagement/development, LaunchAccelerationOrchestrationService/development, LaunchAccelerationWorkflow/development |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
The package is the shared library that the Launch Acceleration lambdas use. It holds the DynamoDB DAOs (task execution, workflow execution, client input, wave launch, BUC, approvals, SIM, recommendations, external link, audit trail), POJOs, AWS proxies, Dagger modules, task handler base classes, and utilities. Commits add the recommendation engine used for prefill and Ask Parker, Asana task support, and Feature Hub config.

## Layout
```
.
  .crux_dry_run_build  .crux_template.md  .gitignore  AGENTS.md  AUTOSDE.yaml  Config  README.md
  build.gradle.kts  lombok.config  settings.gradle.kts  spotbugs-filters.xml
configuration/brazil-config
src/main/java/com/amazon/launchacceleration/lambda/commons/
  attachments  client  constants  dagger  dataprovider  exceptions (approvals, email)
  handler  listener  mappers (approvals, buc, simt)  pojos  proxy  util (deserializers, sim)
  daos/        approvals buc clientInput converters entitychangeaudittrail externallink
               recommendations sim taskdefinition taskexecution wavelaunch workflowexecution
  pojos/       approvals asana attachments brdextraction buc clientInput document entitychangeaudittrail
               eventlistener externallink graph launchinputcreator orca plugin recommendations sim simt
               slatracker taskdefinition taskexecution uat userinteraction wavelaunch workflowexecution
  services/    approvals featureregistry orca recommendations
src/test
```

## Key files
| Path | What it does |
|---|---|
| .../commons/handler/ActivityHandler.java | Base activity handler |
| .../commons/handler/BaseSIMTaskHandlerActivity.java | Base class for SIM task handlers |
| .../commons/handler/BaseTicketTaskHandlerActivity.java | Ticket-agnostic base handler (extracted in a commit; Asana support) |
| .../commons/listener/BaseSQSListener.java | Base SQS listener |
| .../commons/listener/MessageProcessor.java | Message processing interface |
| .../commons/client/AppConfigClient.java | AppConfig client |
| .../commons/attachments/AttachmentResolver.java | Resolves attachments |
| .../commons/dataprovider/PageComponentsProvider.java | Page components data provider |
| .../commons/proxy/DynamoDBProxy.java | DynamoDB proxy |
| .../commons/proxy/CloudWatchProxy.java | CloudWatch proxy |
| .../commons/proxy/ApprovalsProxy.java | Approvals proxy |
| .../commons/proxy/DataManagementProxy.java | Proxy for the data management service |
| .../commons/proxy/EventBridgeSchedulerProxy.java | EventBridge Scheduler proxy |
| .../commons/daos/taskexecution | Task execution DAO |
| .../commons/daos/workflowexecution | Workflow execution DAO |
| .../commons/daos/recommendations | Launch configuration history DAO (recommendations) |
| .../commons/services/recommendations | Recommendation engine (commits: one engine for prefill and Ask Parker) |
| .../commons/services/featureregistry | Feature registry service |
| .../commons/services/orca | ORCA workflow services |
| .../commons/util/AsanaHtmlRenderer.java | Renders Asana html_notes |
| .../commons/util/Constants.java | Shared constants |
| .../commons/dagger/AWSModule.java | Dagger AWS module |
| .../commons/constants/BrdExtractionConstants.java | BRD extraction constants |
| .../commons/pojos/TaskExecutorInput.java | Task executor input and output POJOs |

## Dependencies
Build tools: JDK17, BrazilGradle 7.x, BrazilGradleJavaPresets 7.x, DaggerBuildTool 2.48.x, Lombok 1.18.x, CoralGenerator 1.2, DaenerysActionServiceLambdaModel 1.0.
Main: AWS SDK v1 and v2 clients (CloudWatch, DynamoDB incl. Enhanced, Lambda, S3, STS, SES v2, Step Functions, Scheduler, AppConfigData), X-Ray SDK 2.5.x, Coral 1.1, Dagger runtime 2.48.x, Jackson 2.12.x, Guava 32.x, DigitalConfigurationManagementModel 1.0, DaenerysJavaClient 1.12, TicketyJavaSdk 1.0, OrcaJavaCoralClient 1.0, OrcaControlPlaneJavaClient 1.2, ACSFeatureRegistryConfigOfflineClientWrapper 1.0, LaunchAccelerationDataManagementServiceJavaClient 1.0.
Test: JUnit5 5.x, Mockito 5.x, Instancio 2.x.

## README
# What?

This package is a Java library package using Gradle with the BrazilGradle build system.


### Running dynamo db tests locally
1. Download dynamoDB instance locally from DynamoDB Local home page [AWS docs: DynamoDBLocal]
2. Run the image on your local with `$ java -Djava.library.path=./DynamoDBLocal_lib -jar DynamoDBLocal.jar -sharedDb`
3. Run dynamo integration tests ```$ bb localDynamoIntegTests```

# References
* Gradle User Guide Command-Line Interface (options you can use with `brazil-build`): https://docs.gradle.org/current/userguide/command_line_interface.html
* Gradle User Guide Java Plugin: https://docs.gradle.org/current/userguide/java_plugin.html
* Gradle User Guide Checkstyle Plugin: https://docs.gradle.org/current/userguide/checkstyle_plugin.html
* Gradle User Guide SpotBugs Plugin: http://spotbugs.readthedocs.io/en/latest/gradle.html
* Gradle User Guide JaCoCo Plugin: https://docs.gradle.org/current/userguide/jacoco_plugin.html
* Authoring Gradle Tasks: https://docs.gradle.org/current/userguide/more_about_tasks.html
* BrazilGradle and IDE: [wiki: BrazilGradle]
* Executing tests using JUnit5 Platform: https://junit.org/junit5/docs/current/user-guide/#running-tests-build-gradle and https://docs.gradle.org/4.6/release-notes.html#junit-5-support

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-11-27 | deloke | 911d2c53 | refactor(recommendations): remove the engine's four-argument recommend |
| 2026-11-25 | achsreed | af332add | feat(workflow): Route PVC Apple IAP to its workflow in beta |
| 2026-11-20 | deloke | 9f741d4b | feat(recommendations): one engine for prefill and Ask Parker, with an exact-only mode |
| 2026-11-20 | deloke | 7bd0e3ff | feat(recommendations): read a country's fields in one call, including a bundle's digital product |
| 2026-11-18 | nitsekar | 868705a3 | Update the display text for auto-CR tasks, instead of defaulting to 'View SIM' |
| 2026-11-11 | nvchinta | d25f2fef | feat(config): add FeatureHubConsoleLink for beta and prod |
| 2026-11-10 | nvchinta | 729627cb | feat(feature-hub): filter getExistingLaunchCount by featureId |
| 2026-11-04 | jianyume | 70f3f169 | Route TVOD IAP Apple launches to the PvTvodIapAppleAlc federated workflow in beta |
| 2026-11-03 | nvchinta | 8d75df45 | feat(acs): send ANY country code in FeatureRegistryConfigReader lookups |
| 2026-11-02 | jianyume | 0d03df0c | feat(asana): AsanaResolutionTopic ARNs in LambdaCommons config |
| 2026-11-02 | jianyume | 084e2a3d | feat(asana): AsanaTaskDefinitionDetails implements TicketTaskDefinition |
| 2026-10-29 | patlsara | 2b0aa4bf | setting up utils for TaskOwnerNotifier |
| 2026-10-29 | jianyume | 9451202f | refactor(handler): extract ticket-agnostic BaseTicketTaskHandlerActivity |
| 2026-10-28 | jianyume | b7577895 | feat(asana): AsanaHtmlRenderer for Asana html_notes |
| 2026-10-28 | jianyume | 131f45d0 | feat(asana): add ASANA task type and AsanaTaskDefinitionDetails |
| 2026-10-27 | aronlin | 6d26867f | feat(registry): promote WebSubscription to 115/61 |
| 2026-10-23 | vibhuvt | cc790923 | Promote Bundle's approved ORCA workflow version to beta 35 and prod 29 |
| 2026-10-15 | jinzhaof | bad8f8da | Use IgnoreNullsMode.MAPS_ONLY, the documented equivalent of ignoreNulls(true), for partial TaskExecutionDetails updates. |
| 2026-10-15 | jinzhaof | 6ab975ae | Treat inactive task tokens as a no-op in StepFunctionsProxy.sendTaskFailure, matching sendTaskSuccess. |
| 2026-10-15 | jinzhaof | 810228ba | Parameterize TaskExecutionDao update tests and use TaskExecutionStatus and DynamoDbAttributes constants instead of string literals. |

## Links found
| Kind | ID or name |
|---|---|
| Package | LaunchAccelerationDataManagementService |
| Package | ACSFeatureRegistryConfigOfflineClientWrapper |
| Package | LaunchAccelerationDataManagementServiceJavaClient |
| Package | DigitalConfigurationManagementModel |
