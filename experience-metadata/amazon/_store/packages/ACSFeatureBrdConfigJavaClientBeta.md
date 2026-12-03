# ACSFeatureBrdConfigJavaClientBeta

| Field | Value |
|---|---|
| What it is | Generated AmazonConfigStore (ACS) type-safe Java client for FeatureBrdConfig (beta) |
| Project | Dynamic BRD |
| Language / build | Java 17 (HappyTrails 3.7, javalibrary) |
| Created | 2026-07-23 |
| Last commit | 2026-07-23 (3c026ee2, by acsuser) |
| Branches | mainline |
| Owners | Bindle DigitalCentralFeatureHubWebsite; owner bisib; team DA-Launch-Acceleration (the permissions page notes the Bindle lacks the gitfarm.repository.can write permission) |
| Version sets | Primary LaunchAccelerationDataManagement/development (1.0.26.0 from mainline 3c026ee2). 2 consuming: DigitalCentralDataIngestionJavaLambda/development, LaunchAccelerationDataManagement/development |
| Pipelines | not shown |
| Depth | 1 |
| Found from | ACSFeatureBrdConfigOfflineClientWrapper |

## Purpose
The package holds the ACS Java client for the FeatureBrdConfig feature. The single commit is by acsuser, so ACS generated it. It has the typed client, an Optional wrapper, a list client, and record and model classes. ACSFeatureBrdConfigOfflineClientWrapper depends on it.

## Layout
```
.
  Config  build.xml
src/com/amazon/configstore/typesafeclient/featureBrdConfig/
  FeatureBrdConfigClient.java  FeatureBrdConfigClientImpl.java
  FeatureBrdConfigClientOptionalWrapper.java  FeatureBrdConfigClientOptionalWrapperImpl.java
  FeatureBrdConfigConfigRecord.java  FeatureBrdConfigContext.java
  FeatureBrdConfigListClient.java  FeatureBrdConfigListClientImpl.java
  FeatureConfig.java  InputOption.java  KeyValue.java  ValidationRule.java
tst/.gitkeep
```

## Key files
| Path | What it does |
|---|---|
| src/com/amazon/configstore/typesafeclient/featureBrdConfig/FeatureBrdConfigClient.java | Client interface |
| .../FeatureBrdConfigClientImpl.java | Client implementation |
| .../FeatureBrdConfigClientOptionalWrapper.java | Optional-returning client interface |
| .../FeatureBrdConfigListClient.java | List client interface |
| .../FeatureBrdConfigContext.java | Lookup context (172 lines in the commit) |
| .../FeatureBrdConfigConfigRecord.java | Config record type |
| .../FeatureConfig.java | Feature config model (281 lines in the commit) |
| .../InputOption.java | Input option model |
| .../KeyValue.java | Key and value model |
| .../ValidationRule.java | Validation rule model |
| Config | HappyTrails build config |

File contents were not read; the descriptions come from the file names.

## Dependencies
Build tools: JDK17 1.0, HappierTrails 3.7. Dependencies: AmazonConfigStoreJavaClient 3.0. Test: JUnit5 5.x.

## README
_No README._

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-07-23 | acsuser | 3c026ee2 | commit by acs |

## Links found
| Kind | ID or name |
|---|---|
| Package | AmazonConfigStoreJavaClient |
| Package | ACSFeatureBrdConfigOfflineClientWrapper |
