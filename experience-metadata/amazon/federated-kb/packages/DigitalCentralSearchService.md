# DigitalCentralSearchService

| Field | Value |
|---|---|
| What it is | Coral-based Java service providing search, search suggestions and search feedback for Digital Central, backed by Amazon Kendra |
| Project | Federated KB |
| Language / build | Java 21 (Brazil Gradle 8.x, Coral, Guice, Lombok), runs as an Apollo shim container |
| Created | 2025-09-03 |
| Last commit | 2026-06-11 (376cf945) |
| Branches | mainline |
| Owners | Bindle DigitalCentralSearchService; owner bisib; team dcp-swayam-dev |
| Version sets | Primary DigitalCentralSearchService/development (1.0.226.0) |
| Pipelines | DigitalCentralSearchService (named in the README deploy commands) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
The service exposes a Search API with metadata filters, pagination and facets, a SearchSuggestions API for type-ahead and a SubmitSearchFeedback API for click feedback, all on top of an Amazon Kendra index. Search retries once with the first spell correction when it returns zero results. Results are capped at 1000. The code follows an Activity, Component, Builder, Mapper and Client layering, and the API types come from the Smithy model package DigitalCentralSearchServiceModel.

## Layout
```
.gitignore, AGENTS.md, AUTOSDE.yaml, Config, README.md, build.gradle.kts, settings.gradle.kts
configuration/
  aws_code_deploy/apollo-shim.json
  bin/entry_point.sh
  jre-config/java.security.override
  log-configuration/log4j2-container.xml, log4j2-local.xml
mounts/
  000RemoveELBScripts, apollo-shim-static-replacements
  hydra/runDefinition.json
static-content/index.html
src/main/java/com/amazon/digitalcentralsearchservice/
  DigitalCentralSearchService.java, package-info.java
  activity/    SearchActivity, SearchSuggestionsActivity, SubmitSearchFeedbackActivity
  builder/     SearchBuilder, SearchSuggestionsBuilder, SubmitSearchFeedbackBuilder
  client/      SearchClient
  component/   SearchComponent, SearchSuggestionsComponent, SubmitSearchFeedbackComponent
  config/      CoralModule, DigitalCentralSearchServiceModule, KendraModule
  constants/   LogConstants, MetricConstants
  exception/   DependencyServiceThrottlingException, DependencyServiceValidationException
  mapper/      SearchRequestResponseMapper
  metrics/     MetricsProcessor
src/test/java/com/amazon/digitalcentralsearchservice/
  activity/, builder/, client/, component/, mapper/   (one test class per main class)
```

## Key files
| Path | What it does |
|---|---|
| src/main/java/.../DigitalCentralSearchService.java | Application entry point |
| src/main/java/.../package-info.java | Coral code generation annotations (`@CoralGenerate`) |
| .../activity/SearchActivity.java | Search operation handler; translates exceptions to service exceptions |
| .../activity/SearchSuggestionsActivity.java | SearchSuggestions operation handler |
| .../activity/SubmitSearchFeedbackActivity.java | SubmitSearchFeedback operation handler |
| .../component/*Component.java | Business logic, for example visitor ID generation |
| .../builder/*Builder.java | Transform request, call client, transform response |
| .../client/SearchClient.java | Kendra calls with adaptive retry, metrics and spell-check retry |
| .../mapper/SearchRequestResponseMapper.java | Domain model to Kendra model conversion |
| .../config/CoralModule.java | HTTP server (Bobcat), request chain, EMF metrics, protocols |
| .../config/KendraModule.java | KendraClient, index ID from KENDRA_INDEX_ID, retry strategy |
| .../metrics/MetricsProcessor.java | Metrics publishing |
| configuration/aws_code_deploy/apollo-shim.json | Apollo shim deployment config |
| mounts/hydra/runDefinition.json | Hydra integration test config |
| build.gradle.kts | Build with JaCoCo (90% minimum), Checkstyle (ClientXCodeStyle), SpotBugs, AmazonJavaFormatter |
| AUTOSDE.yaml | AutoSDE code review rules for the DA team |
| AGENTS.md | Generated architecture and conventions summary |

Facts from AGENTS.md: server ports 8080 (HTTP), 8443 (HTTPS) and 8081 (health check); 32 threads; Kendra client uses adaptive retry with 5 max attempts; filters are OR within one attribute and AND across attributes; visitor ID is a UUID v3 from `userAlias`.

## Dependencies
- Build tools: BrazilGradle 8.x, CoralGenerator 1.2, JDK21, DigitalCentralSearchServiceModel 1.0, Lombok 1.18.x, DiscoBuildTools 1.0, BrazilGradleAmazonJavaFormatter 1.0, ClientXCodeStyle 1.0
- Runtime libraries: CoralService 1.1, CoralOrchestrator 1.1, CoralRpcSupport 1.1, CoralGuice 1.1_5.x, CoralCloudAuthSupport 1.1, CoralMetricsEmfReporter 1.0, AmazonAppConfigJava 2.0, GuiceAppConfig 1.3, GoogleGuice 5.x, GoogleGuava 32.x, log4j 2.x, AwsJavaSdk-Kendra 2.0, AwsJavaSdk-Core-Auth 2.0, Bobcat 3.0, ApolloShimSetup 7.0
- Test: JUnit5 5.x, Mockito 5.x
- Runtime only: AmazonCACerts 1.0, ConvoyJavaRuntime 1.0, CloudCoverJavaAgent 1.2

## README
# DigitalCentralSearchService

## Overview

The DigitalCentralSearchService is a comprehensive search platform designed to provide unified search capabilities across Amazon's Digital Central ecosystem. This service enables users to search for documentation, services, applications, and other digital assets through a unified interface.

The service provides a RESTful API that supports complex search queries with metadata-based filtering, pagination, and real-time faceted search results to help users quickly find the information they need across the Digital Central platform.

## Documentation

### High-Level Design (HLD)
- Digital Central Documentation Search HLD (Quip doc KIlFAO45C6QP)

### Business Requirements Document (BRD)
- Digital Central Search BRD (Quip doc fot4Ayb4Q9IU)

## API Reference

### Search API

**Endpoint:** `POST /search`

**Request Format:**
```json
{
    "query": "launch documentation",
    "userAlias": "user",
    "filters": [
        {
            "attribute": "domain",
            "values": ["Royalty"]
        },
        {
            "attribute": "category",
            "values": ["Documentation - Service"]
        }
    ],
    "pagination": {
        "pageSize": 10,
        "pageNumber": 1
    }
}
```

**Minimal Request (Required Fields Only):**
```json
{
    "query": "launch documentation",
    "userAlias": "user"
}
```

## Development and Testing

### Personal Stacks Testing

We use personal stacks for development and testing of this service. Personal stacks provide isolated AWS environments for safe development and testing.

#### Personal Stack Information
- **Personal Stack:** skariyat-awa
- **AWS Account ID:** `115283375896`

#### Personal Stacks Documentation
- How to Develop Using Personal Stacks
- How to Create Personal Stacks

### Deployment Commands

#### 1. Configure AWS Profile
```bash
ada profile add --profile=SEARCH_PERSONAL_STACK --account=115283375896 \
  --provider=conduit --role=IibsAdminAccess-DO-NOT-DELETE
```

#### 2. Deploy to Personal Stack

Deploy the ECS Service stack:
```bash
aps deploy skariyat-awa --pipeline DigitalCentralSearchService \
  --stack DigitalCentralSearchService-EcsService-personal --profile SEARCH_PERSONAL_STACK
```

Deploy the API Gateway stack:
```bash
aps deploy skariyat-awa --pipeline DigitalCentralSearchService \
  --stack DigitalCentralSearchService-ApiGateway-personal --profile SEARCH_PERSONAL_STACK
```

**Note:** The stack name changes depending on which component you're deploying. Common stack names include:
- `DigitalCentralSearchService-EcsService-personal` (for the main service)
- `DigitalCentralSearchService-ApiGateway-personal` (for the API Gateway)
- Other stack names may be available depending on your pipeline configuration

### Testing the API

After deployment, you can test the Search API:
1. Navigate to the AWS Console for account `115283375896`
2. Go to API Gateway service
3. Find the DigitalCentralSearchService API
4. Use the following test request:
```json
{
    "query": "launch documentation",
    "userAlias": "user"
}
```

## JDK Version

This application is built using JDK 21 by default, which is the recommended version by both the JDK and Coral team.

To use another JDK version (such as JDK 17), follow these steps:
1. Replace `JDK21` with `JDK17` in Config of all Java packages
2. Configure Hydra runtime to `java17`

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-06-11 | himasagt | 376cf945 | Onboard DigitalCentralSearchService to Cloud Cover runtime coverage |
| 2026-05-13 | egbot | cde1bac4 | chore: Generate_AGENTS_MD |
| 2026-01-15 | jainrain | f3e77a31 | feat: Add checkstyle enforcement with ClientXCodeStyle |
| 2026-01-13 | jainrain | e9502733 | fix: Handle submitTime as String per Smithy model definition |
| 2026-01-13 | jainrain | 5c4b9171 | feat: Add BrazilGradleAmazonJavaFormatter for code formatting |
| 2026-01-12 | egbot | ac57b43b | chore: Add disco-bti plugin to Gradle8 Kotlin buildscript |
| 2026-01-12 | egbot | 8893c128 | chore: Add DiscoBuildTools build-tools dependency |
| 2026-01-12 | egbot | 12a5985a | chore: Add ConvoyJavaRuntime runtime dependency |
| 2026-01-07 | jainrain | 83845268 | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-11-03 | jainrain | 7c8a5c34 | feat: add AUTOSDE.yaml file and import DA Code Review AutoSDE rules |
| 2025-10-29 | skariyat | 06d47c01 | Increasing max results to 1000 |
| 2025-10-28 | skariyat | cdc9c3ba | Enabling request logs by adding RequestLoggingInterceptor |
| 2025-10-20 | vibhuvt | de64c5df | Limiting the search results to 100 for each search term |
| 2025-10-15 | skariyat | 7c7a52eb | Restricting search results to only Document type |
| 2025-10-09 | skariyat | 8a3b6c55 | Adding fuzzy search support by setting spellcheck to true in Kendra calls |
| 2025-10-09 | skariyat | cf5f071b | Publishing metrics for Kendra invocations |
| 2025-10-06 | skariyat | 7e52e0b7 | Adding adaptive retry strategy for Kendra client |
| 2025-10-06 | kaztahsi | cc50387a | Updating timestamp to string |
| 2025-09-25 | skariyat | fd22ca03 | Removing mocked search api response |
| 2025-09-23 | jainrain | d819cfcc | Added implementation for submit feedback api |

## Links found
| Kind | ID or name |
|---|---|
| Quip doc | KIlFAO45C6QP (Digital Central Documentation Search, HLD) |
| Quip doc | fot4Ayb4Q9IU (Digital Central Search BRD) |
| Package | DigitalCentralSearchServiceModel |
| Package | DigitalCentralSearchServiceCDK |
| Pipeline | DigitalCentralSearchService |
| 2026-06-11 | himasagt | 376cf945 | Onboard DigitalCentralSearchService to Cloud Cover runtime coverage |
| 2026-05-13 | egbot | cde1bac4 | chore: Generate_AGENTS_MD |
| 2026-01-15 | jainrain | f3e77a31 | feat: Add checkstyle enforcement with ClientXCodeStyle |
| 2026-01-13 | jainrain | e9502733 | fix: Handle submitTime as String per Smithy model definition |
| 2026-01-13 | jainrain | 5c4b9171 | feat: Add BrazilGradleAmazonJavaFormatter for code formatting |
| 2026-01-12 | egbot | ac57b43b | chore: Add disco-bti plugin to Gradle8 Kotlin buildscript |
| 2026-01-12 | egbot | 8893c128 | chore: Add DiscoBuildTools build-tools dependency |
| 2026-01-12 | egbot | 12a5985a | chore: Add ConvoyJavaRuntime runtime dependency |
| 2026-01-07 | jainrain | 83845268 | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-11-03 | jainrain | 7c8a5c34 | feat: add AUTOSDE.yaml file and import DA Code Review AutoSDE rules |
| 2025-10-29 | skariyat | 06d47c01 | Increasing max results to 1000 |
| 2025-10-28 | skariyat | cdc9c3ba | Enabling request logs by adding RequestLoggingInterceptor |
| 2025-10-20 | vibhuvt | de64c5df | Limiting the search results to 100 for each search term |
| 2025-10-15 | skariyat | 7c7a52eb | Restricting search results to only Document type |
| 2025-10-09 | skariyat | 8a3b6c55 | Adding fuzzy search support by setting spellcheck to true in Kendra calls |
| 2025-10-09 | skariyat | cf5f071b | Publishing metrics for Kendra invocations |
| 2025-10-06 | skariyat | 7e52e0b7 | Adding adaptive retry strategy for Kendra client |
| 2025-10-06 | kaztahsi | cc50387a | Updating timestamp to string |
| 2025-09-25 | skariyat | fd22ca03 | Removing mocked search api response |
| 2025-09-23 | jainrain | d819cfcc | Added implementation for submit feedback api |

## Links found
| Kind | ID or name |
|---|---|
| Quip doc | KIlFAO45C6QP (Digital Central Documentation Search, HLD) |
| Quip doc | fot4Ayb4Q9IU (Digital Central Search BRD) |
| Package | DigitalCentralSearchServiceModel |
| Package | DigitalCentralSearchServiceCDK |
| Pipeline | DigitalCentralSearchService |
