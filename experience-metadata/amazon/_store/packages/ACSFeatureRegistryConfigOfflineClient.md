# ACSFeatureRegistryConfigOfflineClient

| Field | Value |
|---|---|
| What it is | AmazonConfigStore (ACS) offline client holding the FeatureRegistryConfig configuration |
| Project | Dynamic BRD |
| Language / build | Brazil CopySrc package (build-system copysrc, CopySrcBuild 1.0); JSON configuration files |
| Created | 2026-06-26 |
| Last commit | 2026-12-01 (cc850951) |
| Branches | mainline |
| Owners | Bindle DigitalCentralFeatureHubWebsite; owner bisib; team DA-Launch-Acceleration |
| Version sets | 1.0 (4 version sets) DigitalCentralDataIngestionJavaLambda/development LaunchAccelerationDataManagement/development LaunchAccelerationWorkflow/development live  (primary: LaunchAccelerationDataManagement/development) |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Per the repo description, this package holds the AmazonConfigStore offline client. It contains the offline ACS data for the FeatureRegistryConfig feature: documents.json, hierarchical_queries.json, metadata.json and queries.json under the acs_FeatureRegistryConfig folder. Commits are published by the acsuser account with messages like 'Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfig-N'. A devo folder holds the devo copy. Its Bindle is DigitalCentralFeatureHubWebsite. ACSFeatureRegistryConfigOfflineClientWrapper depends on it.

## Layout
```
./: Config
configuration/amazon_config_store_offline_config/acs_FeatureRegistryConfig/: documents.json, hierarchical_queries.json, metadata.json, queries.json
configuration/amazon_config_store_offline_config/devo/acs_FeatureRegistryConfig/: documents.json, queries.json (seen in commit file list)
```

## Key files
| Path | What it does |
|---|---|
| Config | Brazil config, build-system copysrc |
| configuration/amazon_config_store_offline_config/acs_FeatureRegistryConfig/documents.json | ACS documents for FeatureRegistryConfig |
| configuration/amazon_config_store_offline_config/acs_FeatureRegistryConfig/hierarchical_queries.json | ACS hierarchical queries |
| configuration/amazon_config_store_offline_config/acs_FeatureRegistryConfig/metadata.json | ACS metadata |
| configuration/amazon_config_store_offline_config/acs_FeatureRegistryConfig/queries.json | ACS queries |
| configuration/amazon_config_store_offline_config/devo/acs_FeatureRegistryConfig/ | devo copy of the same files |

## Dependencies
None declared (Config dependencies 1.0 is empty); build tool CopySrcBuild 1.0.

## README
_No README._

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-12-01 | acsuser | cc850951 | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfig-9 |
| 2026-11-30 | acsuser | 1756ea9a | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfigDevo-68 |
| 2026-11-18 | acsuser | 11a6e8d4 | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfig-8 |
| 2026-11-18 | acsuser | 48c26d02 | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfig-7 |
| 2026-11-18 | acsuser | 5b969bdb | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfigDevo-67 |
| 2026-11-18 | acsuser | 414dffee | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfigDevo-66 |
| 2026-11-10 | acsuser | cab3dace | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfigDevo-65 |
| 2026-11-10 | acsuser | effd75de | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfigDevo-64 |
| 2026-11-10 | acsuser | 871b2bf2 | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfigDevo-63 |
| 2026-11-10 | acsuser | 0f3fceae | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfigDevo-62 |
| 2026-11-05 | acsuser | e57a2d7d | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfigDevo-61 |
| 2026-11-05 | acsuser | a03a0d33 | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfigDevo-60 |
| 2026-11-05 | acsuser | 2a613ab0 | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfig-6 |
| 2026-11-04 | acsuser | 41453967 | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfigDevo-59 |
| 2026-11-04 | acsuser | 5e0946d9 | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfigDevo-58 |
| 2026-11-03 | acsuser | 3483c74f | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfigDevo-57 |
| 2026-11-02 | acsuser | fc6ce78c | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfigDevo-56 |
| 2026-10-30 | acsuser | 036ca265 | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfig-6 |
| 2026-10-30 | acsuser | 0afda00f | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfigDevo-56 |
| 2026-10-30 | acsuser | 5326d614 | Configuration update for feature FeatureRegistryConfig and revision AcsFeatureRegistryConfigDevo-55 |

## Links found
| Kind | ID or name |
|---|---|
| Package | ACSFeatureRegistryConfigOfflineClientWrapper |
| Package | ACSFeatureRegistryConfigOfflineClientBeta |