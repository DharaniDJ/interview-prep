# ACSFeatureBrdConfigOfflineClient

| Field | Value |
|---|---|
| What it is | AmazonConfigStore (ACS) offline client data for the FeatureBrdConfig feature (BRD config per feature and product type) |
| Project | Dynamic BRD |
| Language / build | Config data package (Brazil copysrc build, CopySrcBuild 1.0); JSON files only |
| Created | 2026-07-24 |
| Last commit | 2026-11-18 (8a190f64, by acsuser) |
| Branches | mainline |
| Owners | Bindle DigitalCentralFeatureHubWebsite; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary LaunchAccelerationDataManagement/development (1.0.38.0 from mainline 8a190f64). 2 consuming: DigitalCentralDataIngestionJavaLambda/development, LaunchAccelerationDataManagement/development |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
The package holds the AmazonConfigStore offline client for the FeatureBrdConfig feature. Commits come from acsuser, one per ACS revision (AcsFeatureBrdConfig-N for prod and AcsFeatureBrdConfigDevo-N for devo), so the content is published from ACS and not edited by hand. The queries are keyed by country code (ANY), attribute name brd_config, feature id, BRD version 1.0 and product type. The ACSFeatureBrdConfigOfflineClientWrapper package wraps this client for Java.

## Layout
```
.
  Config
configuration/amazon_config_store_offline_config/acs_FeatureBrdConfig/
  documents.json  hierarchical_queries.json  metadata.json  queries.json
configuration/amazon_config_store_offline_config/devo/acs_FeatureBrdConfig/
  documents.json  hierarchical_queries.json  metadata.json  queries.json
```

## Key files
| Path | What it does |
|---|---|
| Config | Brazil config; build-system copysrc, no dependencies |
| configuration/amazon_config_store_offline_config/acs_FeatureBrdConfig/metadata.json | Stage label AcsFeatureBrdConfig with stageVersion AcsFeatureBrdConfig-9 |
| configuration/amazon_config_store_offline_config/acs_FeatureBrdConfig/queries.json | Query keys (acs_business_country_code, attribute_name, clientx_feature_id, clientx_brd_version, clientx_product_type) mapped to sequence ids |
| configuration/amazon_config_store_offline_config/acs_FeatureBrdConfig/documents.json | Stored BRD config documents (not read) |
| configuration/amazon_config_store_offline_config/acs_FeatureBrdConfig/hierarchical_queries.json | Hierarchical query definitions (not read) |
| configuration/amazon_config_store_offline_config/devo/acs_FeatureBrdConfig/* | Same four files for the devo stage |

queries.json feature ids and product types in prod (all with country ANY, attribute brd_config, BRD version 1.0): alc_borrow, alc_gifting, alc_preorder (Alacarte_AmazonWallet); cancellation_full_refund, subscription_extension, promotional_offer, grace_period, free_trial, resubscribe (Subscription_AppleWallet); cancellation_full_refund, grace_period, free_trial, ucb, resubscribe (Subscription_GoogleWallet); upgrade, downgrade, plan_transition, wallet_cycling, pause_and_resume, subscription_gifting, system_initiated_pause, multi_currency, free_trial (Subscription_AmazonWallet).

## Dependencies
None declared in Config (build-tools: CopySrcBuild 1.0).

## README
_No README._

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-11-18 | acsuser | 8a190f64 | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfig-9 |
| 2026-11-18 | acsuser | dd659875 | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfig-8 |
| 2026-11-13 | acsuser | 0582370f | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-82 |
| 2026-11-09 | acsuser | 66622415 | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-81 |
| 2026-11-09 | acsuser | 7388425d | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-80 |
| 2026-11-09 | acsuser | 5d8681d3 | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-79 |
| 2026-11-09 | acsuser | 738197c8 | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-78 |
| 2026-11-09 | acsuser | e9f81e33 | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-77 |
| 2026-11-09 | acsuser | 20dc5cd0 | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-75 |
| 2026-11-09 | acsuser | 7624bbfb | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-74 |
| 2026-11-09 | acsuser | cd3e4ab4 | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-73 |
| 2026-11-09 | acsuser | 0dfe082c | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-72 |
| 2026-11-09 | acsuser | 3b1a0fe9 | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-71 |
| 2026-11-09 | acsuser | 03d6264b | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-70 |
| 2026-11-09 | acsuser | 8b3aa843 | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-69 |
| 2026-11-06 | acsuser | 38610e4d | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-68 |
| 2026-11-05 | acsuser | 7c5ea3c5 | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfig-7 |
| 2026-11-04 | acsuser | 15675e61 | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-67 |
| 2026-11-04 | acsuser | 5f0c9c76 | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-66 |
| 2026-11-04 | acsuser | cf298cda | Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfigDevo-65 |

## Links found
| Kind | ID or name |
|---|---|
| Package | ACSFeatureBrdConfigOfflineClientWrapper |
| Package | LaunchAccelerationDataManagementService |
