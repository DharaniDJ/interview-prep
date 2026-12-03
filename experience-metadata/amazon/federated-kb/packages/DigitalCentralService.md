# DigitalCentralService

| Field | Value |
|---|---|
| What it is | Coral Java service (DigitalCentralConsoleService) for Digital Central authorization and business management APIs |
| Project | Federated KB |
| Language / build | Java 21 (Brazil Gradle 8.x, Coral, Guice, Lombok) |
| Created | 2024-08-14 |
| Last commit | 2026-11-10 (85a440a0) |
| Branches | mainline (HEAD), create_test, newtest, testAPI, test_branch, test_createB, test_getB, testing, testing2, up_test, update_biz |
| Owners | Bindle DigitalCentralService; owner bisib; team DA-Launch-Acceleration |
| Version sets | DigitalCentralConsoleService/mainline (latest build 1.0.840.0) |
| Pipelines | not shown (the version set is named DigitalCentralConsoleService) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Java 21 Coral service `DigitalCentralConsoleService` that provides authorization and business management APIs for the Digital Central platform (AGENTS.md). It integrates BRASS and Bindle for permissions, Business Profile G2S2 for configuration, and the Digital Central Registry for tenant metadata. Auth tokens are JWT cookies signed through KMS (RS256, 15-minute expiry) in three types: dc-bops-token (business), dc-uops-token (user/tenant) and dc-bprp-token (marketplace). The request flow is Activity, Component, Builder or Proxy, then Accessor or client.

## Layout
```
.crux_dry_run_build  .crux_template.md  AGENTS.md  Config  DEVELOPING.md  README.md
build.gradle.kts  checkstyle-config.xml  definition.yaml  lombok.config  settings.gradle.kts
configuration/ aws_code_deploy/ bin/ brazil-config/ jre-config/ log-configuration/ rde_ec2_metadata.yaml
mounts/ 000RemoveELBScripts  apollo-shim-static-replacements  hydra/
static-content/index.html
src/main/java/com/amazon/digitalcentralconsoleservice/
  CoralModule.java  DigitalCentralConsoleService.java  DigitalCentralConsoleServiceModule.java
  accessor/ BindleServiceAccessor  BrassServiceAccessor
  activity/ (12 Coral activities)
  builder/ BindleServiceBuilder  BrassServiceBuilder
  component/ CreateBusinessGroup  DeleteBusinessProfile  GetBusinessGroups  GetBusinessProfileAttributes
             GetUserPermissions  IsUserAuthorized  UpdateBusinessProfile
  constants/ filter/ health/ module/ pojos/ proxy/ util/
src/test/java/ (mirrors main)
```

## Key files
| Path | What it does |
|---|---|
| src/main/.../DigitalCentralConsoleService.java | Main entry point |
| src/main/.../CoralModule.java | Coral and Bobcat3 server setup, handler chain |
| activity/GetBusinessGroupsActivity.java | GetBusinessGroups: business groups with per-user operations |
| activity/CreateBusinessGroupActivity.java | CreateBusinessGroup: registers a business (Bindle and G2S2) |
| activity/GetDigitalBusinessesActivity.java | GetDigitalBusinesses: lists onboarded businesses |
| activity/GetUserPermissionsActivity.java | GetUserPermissions: per-tenant user permissions |
| activity/IsUserAuthorizedActivity.java | IsUserAuthorized: single resource authorization check |
| activity/CreateBindleResourceActivity.java | CreateBindleResource |
| activity/GetBusinessProfileAttributesActivity.java | GetBusinessProfileAttributes: G2S2 attributes with optional permissions |
| activity/UpdateBusinessProfileActivity.java | UpdateBusinessProfile |
| activity/DeleteBusinessProfileActivity.java | DeleteBusinessProfile |
| activity/DeleteBindleResourceActivity.java | DeleteBindleResource |
| activity/GetUserAliasActivity.java | GetUserAlias: returns user alias from headers |
| util/AuthTokenUtils.java | JWT auth token utilities |
| util/BusinessPermissionEncoder.java | Encodes business permissions |
| proxy/DigitalCentralRegistryProxy.java | Proxy to the Digital Central Registry |
| proxy/BusinessProfileProxy.java | Proxy to Business Profile G2S2 |
| proxy/KmsClientProxy.java | KMS signing client |
| health/DeepHealthCheck.java | Deep health check |
| configuration/brazil-config/app/DigitalCentralService.cfg | Service config: endpoints and admin Bindle locks (per AGENTS.md) |
| DEVELOPING.md | Build, unit test, personal-stack deploy and hotswap notes |
| definition.yaml | RDE stack definition |

_Descriptions come from file names, the README and AGENTS.md; source bodies were not read._

## Dependencies
Config build tools: BrazilGradle 8.x, JDK21, Lombok 1.18.x, CoralGenerator 1.2, DigitalCentralServiceModel 1.0, DiscoBuildTools 1.0.
Runtime: Coral (CoralService, CoralOrchestrator, CoralGuice, CoralClient*, CoralMetricsEmfReporter, CoralClientCloudAuthSupport), GoogleGuice 7.x, GoogleGuava 32.x, AmazonAppConfigJava 2.0, AwsJavaSdk-Kms 2.0, v1 CloudWatch and STS Java clients, BindleServiceJavaClient 1.1_awsauth, BrassServiceJavaClient 1.1_awsauth, DigitalCentralRegistryJavaClient 1.0, DigitalBusinessProfileCommons 1.0, ApolloShimSetup 7.0, Bobcat 3.0, log4j 2.x.
Test: JUnit5, Mockito 5.x, Jackson 2.x.
Quality (AGENTS.md): JaCoCo minimum 80%, Checkstyle and SpotBugs fail the build.

## README
# DigitalCentralService

This package contains core APIs for Digital Central platform. 


---
## Unit Testing
For unit testing, run the following command to run all files in the test directory. Ensure all changes have 100% coverage. If a particular file is not eligible for coverage or doesn't make sense to check for coverage, in `build.gradle.kts`, you can exclude that file.

``
brazil-build test
``


---
## Functional Testing
### Pre-Requisite

* Code changes are tested through deploying to a personal stacks AWS account. 
* The workspace must include both `DigitalCentralService` and `DigitalCentralConsoleServiceCDK` packages. 
* Setup Personal Stacks - [internal link removed: personal-stacks.builder-tools]

### Assume permissions to Dev Test AWS Account 

``
ada credentials update --account=940091266692 --provider=conduit --role=IibsAdminAccess-DO-NOT-DELETE --once
``

### List Deployable Stacks
``
aps list
``

### Deploy/Hotswap 
* You have two options.
* For testing simple code changes, use hotswap (spin up new tasks and decom old tasks).

``
aps hotswap --stack DigitalCentralService-EcsService-dev
``

* For config/infra changes, use deploy (full CFT deploy).
* When in doubt, use deploy.

``
aps deploy --stack DigitalCentralService-EcsService-dev
``

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-11-10 | hankaizy | 85a440a0 | Depend on the public AWS SDK v2 KMS client instead of AwsJavaSdk-Kms-Internal |
| 2026-10-16 | jianyume | 675caba3 | Update shared golden vectors: full names no longer grant operations with a bit |
| 2026-10-15 | jianyume | c91ca251 | Mint dc-bops-token businessPermissions as one bitmask entry per business |
| 2026-09-25 | jianyume | 01c8098f | Stop emitting bpIds in dc-bops-token so the cookie fits the browser limit |
| 2026-09-24 | jianyume | 5060c012 | Sign a locally computed digest instead of the raw JWT payload |
| 2026-09-22 | jianyume | dd0ae02e | Make the beta test-user override actually fire |
| 2026-08-31 | jainrain | d19e96f9 | Remove accidentally committed build.log; gitignore it |
| 2026-08-29 | jainrain | 047de17c | test: cover null-bindle branch in owner resolution |
| 2026-08-29 | jainrain | 098e5c84 | Update getBusinessGroups javadoc for owner (who-to-contact) behavior |
| 2026-08-29 | jainrain | 9ec832ad | Simplify owner resolution: replace fan-out with day-long cache |
| 2026-08-29 | jainrain | a78a6a98 | Parallelize + cache Bindle owner ('who to contact') resolution |
| 2026-08-29 | jainrain | f94c19b0 | Resolve Bindle owner for business groups the user lacks access to |
| 2026-07-29 | jinzhaof | d7451822 | Create dedicated thread pool for DCS to fan out business profile queries |
| 2026-07-28 | jinzhaof | 925877b0 | Add DeleteBusinessProfile activity with Can Edit admin authorization. |
| 2026-07-28 | jinzhaof | 94d34b52 | Add UpdateBusinessProfile activity with Can Edit admin authorization. |
| 2026-07-27 | jinzhaof | 2da13b2b | Add timeout strategy in BusinessProfile G2S2 calls |
| 2026-07-16 | jainrain | fff07013 | Add DEVELOPING.md for personal-stack development |
| 2026-07-15 | nitsekar | ec18023f | Update GetBusinessGroups to grant users blanket Can View or Can Edit permissions based on the Admin Bindle |
| 2026-06-04 | nvchinta | c08b6820 | [AI Readiness] DigitalCentralService: add .crux_template.md, .crux_dry_run_build |
| 2026-06-04 | nvchinta | 39323052 | Remove obsolete LombokVerifier dependency |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralServiceModel |
| Package | DigitalCentralConsoleServiceCDK |
| Package | DigitalCentralRegistryJavaClient |
| Package | DigitalBusinessProfileCommons |
