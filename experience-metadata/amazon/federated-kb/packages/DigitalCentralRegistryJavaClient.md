# DigitalCentralRegistryJavaClient

| Field | Value |
|---|---|
| What it is | Generated Coral Java client for the Digital Central Registry service |
| Project | Federated KB |
| Language / build | Java (Brazil Gradle 8.x, JDK 21, Coral generator) |
| Created | 2025-02-04 |
| Last commit | 2026-01-07 (a486f429) |
| Branches | mainline |
| Owners | Bindle DigitalCentralRegistry; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary DigitalCentralRegistryService/development (1.0.18977.0, SAS guidance Recommended); consumed by DigitalCentralConsoleService/mainline, DigitalCentralDataIngestionJavaLambda/development, DigitalCentralRegistryService/development, live |
| Pipelines | none shown |
| Depth | 0 |
| Found from | seed: projects.md index (seed name DigitalCentralRegistryServiceJavaClient) |

## Purpose
This package generates the Java client for the registry service from DigitalCentralRegistryModel, using the endpoint settings in DigitalCentralRegistryClientConfig. It was created by BuilderHub Create together with the model, client config, service, CDK and tests packages (application `cle-java-lambda-sdo`). Its consumers include DigitalCentralConsoleService and DigitalCentralDataIngestionJavaLambda, and DigitalCentralRegistryTests depends on it.

## Layout
```
.gitignore, AUTOSDE.yaml, Config, build.gradle.kts, settings.gradle.kts
src/main/java/com/amazon/   (package-info.java at src/main/java/com/amazon/digitalcentralregistry per the first commit)
```

## Key files
| Path | What it does |
|---|---|
| Config | Brazil config: dependencies, build tools (model and client config), `javalibrary` target |
| build.gradle.kts | Gradle build file (content not read) |
| settings.gradle.kts | Gradle settings |
| src/main/java/com/amazon/digitalcentralregistry/package-info.java | Coral generation annotation file added by BuilderHub Create (path from the first commit) |
| AUTOSDE.yaml | DA Code Review AutoSDE rules |

## Dependencies
From Config: dependencies CoralClientBuilder 1.1, CoralJavaClientDependencies 1.1, CoralRpcSupport 1.1, CoralClientHttp 1.1. Build tools: JDK21 1.0, BrazilGradle 8.x, BrazilGradleJavaPresets 8.x, DigitalCentralRegistryClientConfig 1.0, DigitalCentralRegistryModel 1.0, CoralGenerator 1.2. Target: DigitalCentralRegistryJavaClient-1.0 (javalibrary).

## README
_No README._

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-01-07 | jainrain | a486f429 | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-11-03 | jainrain | c4026669 | feat: add AUTOSDE.yaml file and import DA Code Review AutoSDE rules |
| 2025-06-26 | pbrahme | d0fce5d7 | JDK21 Migration |
| 2025-02-04 | hub-team | 28663db2 | BuilderHub Create populated this content. |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralRegistryModel |
| Package | DigitalCentralRegistryClientConfig |
| Package | DigitalCentralRegistryTests |
