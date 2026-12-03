# DigitalCentralRegistryModel

| Field | Value |
|---|---|
| What it is | Smithy 2.0 model package defining the API of the Digital Central Registry service (capabilities and Federated Knowledge Bases) |
| Project | Federated KB |
| Language / build | Smithy (Brazil Gradle 8.x, smithy-model-package plugin, JDK 21) |
| Created | 2025-02-04 |
| Last commit | 2026-07-28 (fd26d357) |
| Branches | mainline (the only branch shown in the commit log) |
| Owners | Bindle DigitalCentralRegistry; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary DigitalCentralRegistryService/development (1.0.12617.0); consumed by 32 version sets, among them DigitalCentralApplication/development, DigitalCentralConsoleService/mainline, DigitalCentralFeatureHubWebsite/development, DigitalCentralIntakeApplication/development, DigitalCentralNavbar/development, LaunchAccelerationApplication/development, DigitalPaymentLaunchAcceleration/development, R4AConsole/development (20 of 32 shown on the page) |
| Pipelines | none shown (model-only package; inferred from name: built through DigitalCentralRegistry) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
This package contains only API definitions, no runtime logic. It generates an OpenAPI spec for API Gateway, Coral XML for the service implementation, and a Java library JAR for consumers. The service is `DigitalCentralRegistry` in namespace `com.amazon.digitalcentralregistry`, with the REST JSON protocol and SigV4 auth. It covers the Capability Registry and Federated Knowledge Bases (KBs with S3 bucket sources and manual file uploads through presigned URLs).

## Layout
```
.gitignore, AGENTS.md, AUTOSDE.yaml, Config, build.gradle.kts,
settings.gradle.kts, smithy-build.json
model/
  commonModel.smithy, errors.smithy, federatedKbModel.smithy, main.smithy
  operations/
    getCapabilities.smithy, getCapability.smithy, getFeaturedCapabilities.smithy,
    getKb.smithy, listKbs.smithy, registerKb.smithy, submitCapability.smithy,
    updateKb.smithy
src/main/java/com/amazon/   (package-info.java per AGENTS.md)
```

## Key files
| Path | What it does |
|---|---|
| model/main.smithy | Service definition `DigitalCentralRegistry` (version 2018-05-10) with the operation list and the Echo operation; API Gateway Lambda proxy integration |
| model/commonModel.smithy | Shared structures: Capability, enums (PrimaryDomain) and metadata |
| model/federatedKbModel.smithy | Knowledge Base structures and enums (Domain) |
| model/errors.smithy | Error shapes (400, 404, 500) |
| model/operations/getCapabilities.smithy | GET /registry/get-capabilities |
| model/operations/getCapability.smithy | GET /registry/get-capability |
| model/operations/submitCapability.smithy | POST /registry/submit-capability |
| model/operations/getFeaturedCapabilities.smithy | GET /registry/get-featured-capabilities |
| model/operations/registerKb.smithy | POST /registry/register-kb |
| model/operations/updateKb.smithy | POST /registry/update-kb |
| model/operations/getKb.smithy | GET /registry/get-kb |
| model/operations/listKbs.smithy | GET /registry/list-kbs |
| smithy-build.json | Configures the openapi and coral plugins |
| Config | Brazil config: dependencies, build tools, exported targets |
| AGENTS.md | Operations table, domain concepts, build notes |

Operation list (AGENTS.md and main.smithy): Echo, GetCapabilities, GetCapability, SubmitCapability, GetFeaturedCapabilities, RegisterKB, UpdateKB, GetKB, ListKBs. Per AGENTS.md, user identity is passed in the `Amz-Mons-User` HTTP header on mutating operations.

## Dependencies
From Config: Smithy2CoralLib 3.0, SmithyAwsCoreModelInternal 3.0, Maven smithy-aws-traits 1.x, smithy-aws-apigateway-traits 1.x, smithy-protocol-traits 1.x. Build tools: JDK21 1.0, BrazilGradle 8.x, AwsSmithyModelPackageGradlePlugin 8.x. Targets: smithy (smithymodel), model (coralmodel), DigitalCentralRegistryModel-1.0 (javalibrary).

## README
_No README._ (The README request returned a 404. AGENTS.md exists and was used for the facts above.)

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-07-28 | vibhuvt | fd26d357 | Add bucketRegion to S3 source config and SYNC_S3_BUCKET action for on-demand KB sync |
| 2026-07-14 | saichinu | d4d322dc | feat(model): Add optional displayName to capability registry |
| 2026-05-27 | vibhuvt | 5f8f2449 | Add S3 bucket integration models: ValidateBucketAccess API, ADD_S3_BUCKET action, SyncStatus enum |
| 2026-05-04 | egbot | 38423616 | chore: Generate_AGENTS_MD |
| 2026-04-07 | vibhuvt | fbc65422 | Added UploadRequestAt to the ManualUploadSourceConfig |
| 2026-03-25 | vibhuvt | 40a3b74d | Add new Domain enum values and replace fileDescription with sourceUrl/ingestionStatus in ManualUploa |
| 2026-03-23 | vibhuvt | 3aaa9bab | Add required sourceUrl field to RegisterKBRequest and KnowledgeBaseMetadata |
| 2026-03-18 | vibhuvt | 9de2411b | Adding update and delete actions to KnowledgeBaseAction |
| 2026-03-12 | vibhuvt | d86f02d3 | Updating the FederatedKbModel |
| 2026-03-10 | vibhuvt | 48287171 | Add Smithy model for Federated KB APIs: RegisterKB, UpdateKB, GetKB, ListKBs |
| 2026-02-19 | nitsekar | 3944b75b | Add a new flag called requiresBusinessPermissions, which will be used by Parker to let users know th |
| 2026-01-07 | jainrain | b304fcc8 | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-11-03 | jainrain | 92f5a2d8 | feat: add AUTOSDE.yaml file and import DA Code Review AutoSDE rules |
| 2025-07-25 | khshort | 179ce72a | Added new fields isLaunched and excludeFromNavbar to tenantApplicationMetadata. |
| 2025-07-22 | khshort | 12594d76 | Added tenantApplicationMetadata field to FeaturedCabaility type. |
| 2025-07-02 | khshort | 2eef87e0 | Added name field to usecase. |
| 2025-05-19 | skariyat | cf12ed5d | Adding featured capability model |
| 2025-05-08 | skariyat | e42af8b0 | Adding InternalServer and ResourceNotFound exceptions |
| 2025-05-08 | skariyat | c8d8fa3c | Adding API models for GetFeaturedCapabilities API |
| 2025-05-02 | khshort | 0373925e | Added PrimaryDomain enum. |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralRegistryService |
| Package | DigitalCentralRegistryServiceCDK |
| Package | DigitalCentralRegistryJavaClient |
| Package | DigitalCentralRegistryTypescriptModel (exists per repository search, not read) |
