# ACSFeatureRegistryConfigOfflineClientWrapper

| Field | Value |
|---|---|
| What it is | AmazonConfigStore (ACS) offline wrapper client for FeatureRegistryConfig (Java library) |
| Project | Dynamic BRD |
| Language / build | Java (Brazil HappyTrails, JDK17, HappierTrails 3.7), target javalibrary |
| Created | 2026-07-08 |
| Last commit | 2026-07-08 (1f74f099) |
| Branches | mainline |
| Owners | Bindle DigitalCentralFeatureHubWebsite; owner bisib; team DA-Launch-Acceleration. The permissions page notes the Bindle lacks the 'gitfarm.repository.can write' permission. |
| Version sets | 1.0 (3 version sets): DigitalCentralDataIngestionJavaLambda/development, LaunchAccelerationDataManagement/development, LaunchAccelerationWorkflow/development (primary: LaunchAccelerationDataManagement/development); release 1.0.325.0 |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Per the repo description, this package holds the AmazonConfigStore offlineWrapper client. It has a single commit, "Offline Client Wrapper update for feature FeatureRegistryConfig", published by acsuser. The commit adds a Java class FeatureRegistryConfigOfflineClientWrapperImpl. The Config depends on ACSFeatureRegistryConfigOfflineClient, ACSFeatureRegistryConfigJavaClientBeta and AmazonConfigStoreOfflineAdapter.

## Layout
```
./: Config, build.xml
src/com/amazon/configstore/: (offlineclientwrapper/FeatureRegistryConfig/FeatureRegistryConfigOfflineClientWrapperImpl.java, seen in the commit file list)
tst/: .gitkeep
```

## Key files
| Path | What it does |
|---|---|
| Config | Brazil config: build-system happytrails, JDK17, HappierTrails 3.7, dependencies below |
| build.xml | Ant build file (added in the single commit) |
| src/com/amazon/configstore/offlineclientwrapper/FeatureRegistryConfig/FeatureRegistryConfigOfflineClientWrapperImpl.java | Wrapper implementation class (43 lines added; content not read) |
| tst/.gitkeep | Empty test folder placeholder |

## Dependencies
Brazil Config dependencies (1.0): ACSFeatureRegistryConfigOfflineClient 1.0, ACSFeatureRegistryConfigJavaClientBeta 1.0, AmazonConfigStoreOfflineAdapter 3.0. Build tools: JDK17 1.0, HappierTrails 3.7.

## README
_No README._

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-07-08 | acsuser | 1f74f099 | Offline Client Wrapper update for feature FeatureRegistryConfig. |

## Links found
| Kind | ID or name |
|---|---|
| Package | ACSFeatureRegistryConfigOfflineClient |
| Package | ACSFeatureRegistryConfigJavaClientBeta |
| Package | AmazonConfigStoreOfflineAdapter |
