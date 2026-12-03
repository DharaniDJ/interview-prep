# DigitalCentralRegistryClientConfig

| Field | Value |
|---|---|
| What it is | Coral client configuration package (endpoints per stage) for the Digital Central Registry client |
| Project | Federated KB |
| Language / build | Coral config (Brazil Gradle 8.x, JDK 21) |
| Created | 2025-02-04 |
| Last commit | 2026-01-07 (3b59243d) |
| Branches | mainline (the only branch shown in the commit log) |
| Owners | Bindle DigitalCentralRegistry; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary DigitalCentralRegistryService/development (1.0.10825.0); consumed by DigitalCentralConsoleService/mainline, DigitalCentralDataIngestionJavaLambda/development, DigitalCentralRegistryService/development, live |
| Pipelines | none shown |
| Depth | 0 |
| Found from | seed: projects.md index (seed name DigitalCentralRegistryServiceClientConfig) |

## Purpose
This package holds the Coral client configuration for the registry service: one config file per stage with the HTTP endpoint and signing region. The Java client (DigitalCentralRegistryJavaClient) and its consumers use it to find the API Gateway endpoint. The Prod config points to us-east-1 and the REST protocol was set in March 2025 (commit log).

## Layout
```
.gitignore, AUTOSDE.yaml, Config, build.gradle.kts, settings.gradle.kts
coral-config/
  DigitalCentralRegistryBeta.config
  DigitalCentralRegistryCommon.config
  DigitalCentralRegistryDefaults.config
  DigitalCentralRegistryProd.config
```

## Key files
| Path | What it does |
|---|---|
| Config | Brazil config; target `DigitalCentralRegistryClientConfig` of type coralconfig with strict validation |
| coral-config/DigitalCentralRegistryProd.config | Prod (USAmazon realm) HTTP endpoint on API Gateway in us-east-1 and signing region us-east-1 |
| coral-config/DigitalCentralRegistryBeta.config | Beta endpoint configuration (content not read) |
| coral-config/DigitalCentralRegistryCommon.config | Common configuration (content not read) |
| coral-config/DigitalCentralRegistryDefaults.config | Default configuration (content not read) |
| build.gradle.kts, settings.gradle.kts | Gradle build files |

## Dependencies
From Config: build tools BrazilGradle 8.x, CoralGenerator 1.2, CoralGradleCompatScripts 1.0, JDK21 1.0. No runtime dependencies.

## README
_No README._

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-01-07 | jainrain | 3b59243d | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-11-03 | jainrain | f988d46a | feat: add AUTOSDE.yaml file and import DA Code Review AutoSDE rules |
| 2025-06-26 | pbrahme | c41d1a6b | JDK21 Migration |
| 2025-05-27 | sawdan | 75672317 | Updated prod endpoint |
| 2025-03-11 | aadimish | 960e920d | Change client config to REST protocol |
| 2025-03-07 | aadimish | 1d7b84f5 | Update the httpEndpoint |
| 2025-02-20 | kaztahsi | 26629f44 | Updating prod region after moving to us-east-1 |
| 2025-02-10 | kaztahsi | 46e00ea2 | Adding temp prod coral config |
| 2025-02-06 | kaztahsi | 91ff900d | Updating config to Beta config |
| 2025-02-04 | hub-team | 185035a4 | BuilderHub Create populated this content. |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralRegistryJavaClient |
