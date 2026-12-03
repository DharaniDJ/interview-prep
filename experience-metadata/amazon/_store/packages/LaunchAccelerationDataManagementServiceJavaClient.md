# LaunchAccelerationDataManagementServiceJavaClient

| Field | Value |
|---|---|
| What it is | Generated Java Coral client for the Launch Acceleration Data Management service |
| Project | Dynamic BRD |
| Language / build | Java 17 (Brazil Gradle 7.x, Coral client generation) |
| Created | 2024-04-29 |
| Last commit | 2026-01-08 (2bc07864) |
| Branches | mainline |
| Owners | Bindle LaunchAccelerationApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary LaunchAccelerationDataManagement/development (1.0.28254.0 from mainline 2bc07864; guidance Recommended). 12 consuming: DcpAl2/my-live, DeviceSubscriptionsLaunchAccelerationPlugin/development, DigitalBusinessProfileService/development, EywaLAPluginLambda/development, FRKImplementation/development, LaunchAccelerationDataManagement/development, LaunchAccelerationOrchestrationService/development, LaunchAccelerationWorkflow/development, SubscriptionLifecycleMessageConsumer/release, SubscriptionSwayamOnboardingPlugin/development, YMSSwayamOnboardingPlugin/development, live |
| Pipelines | not shown |
| Depth | 1 |
| Found from | LaunchAccelerationLambdaCommons |

## Purpose
The package builds the Java client for the Launch Acceleration Data Management service from LaunchAccelerationDataManagementServiceModel with CoralGenerator. BuilderHub Create made it, together with the ClientConfig and Model packages, from the cle-java-lambda-sdo application. Many other projects consume it, including LaunchAccelerationLambdaCommons.

## Layout
```
.
  .gitignore  AUTOSDE.yaml  Config  build.gradle.kts  settings.gradle.kts
src/main/java/
```

## Key files
| Path | What it does |
|---|---|
| Config | Brazil config; client dependencies and build tools, including the Model and ClientConfig packages |
| build.gradle.kts | Gradle build (a commit added an awssdk:time fix here) |
| settings.gradle.kts | Gradle settings |
| AUTOSDE.yaml | AutoSDE rule config |
| src/main/java/ | Source folder; the tree shows no files at depth 2 |

## Dependencies
Dependencies: CoralClientBuilder 1.1, CoralJavaClientDependencies 1.1, CoralRpcSupport 1.1, CoralClientHttp 1.1, Smithy2CoralLib 3.0.
Build tools: JDK17 1.0, BrazilGradle 7.x, BrazilGradleJavaPresets 7.x, LaunchAccelerationDataManagementServiceClientConfig 1.0, LaunchAccelerationDataManagementServiceModel 1.0, CoralGenerator 1.2.

## README
_No README._

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-01-08 | jainrain | 2bc07864 | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-12-08 | jianyume | 164b1220 | Fix awssdk:time |
| 2025-11-14 | jainrain | 3e331c12 | feat: add AUTOSDE.yaml file and import DA Code Review AutoSDE rules |
| 2024-09-03 | sawdan | 823e591c | Update build-tools to use JDK17 instead of JDK8 |
| 2024-04-29 | hub-team | 5ab04700 | BuilderHub Create populated this content. |

## Links found
| Kind | ID or name |
|---|---|
| Package | LaunchAccelerationDataManagementServiceModel |
| Package | LaunchAccelerationDataManagementServiceClientConfig |
| Package | LaunchAccelerationLambdaCommons |
