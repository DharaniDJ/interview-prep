# DigitalCentralDataIngestionJavaLambda

| Field | Value |
|---|---|
| What it is | Java Lambda handlers for the Digital Central data ingestion pipeline (Federated KB, Parker documents) |
| Project | Federated KB |
| Language / build | Java 21 (Brazil Gradle 8.x, Lombok, Dagger) |
| Created | 2025-02-04 |
| Last commit | 2026-11-05 (3b39a42a) |
| Branches | mainline (HEAD), poc |
| Owners | Bindle DigitalCentralDataIngestionJavaLambda; owner bisib; team DA-Launch-Acceleration |
| Version sets | DigitalCentralDataIngestionJavaLambda/development (latest build 1.0.544.0) |
| Pipelines | DigitalCentralDataIngestionJavaLambda (named in the CDK package README) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
The package holds the Lambdas of the Data Ingestion Pipeline. Per its README, DataConnectorLambda fetches raw data from external sources such as URLs, DataRefreshLambda queries asset sources and invokes DataConnectorLambda periodically, IngestionManagerLambda consumes a manifest.json of raw asset files and starts a Step Function, DataPreprocessorLambda normalizes raw data into a processed data store, and DataSynchronizerLambda invokes Bedrock agents to sync data sources to knowledge bases. The source tree also contains Federated KB activities (ingestion, S3 listener, S3 sync) and processing strategies for capabilities, feature BRDs, feature registry and service documentation.

## Layout
```
.crux_dry_run_build  .crux_template.md  .gitignore  AGENTS.md  AUTOSDE.yaml
Config  README.md  build.gradle.kts  checkstyle.xml  lombok.config  settings.gradle.kts
configuration/
  aws_lambda/
  brazil-config/        (environment static config under global)
src/main/java/com/amazon/digitalcentraldataingestionjavalambda/lambda/
  activity/ constants/ dagger/ dagger/module/ daos/ daos/converter/ enums/
  exception/ factory/ handlers/ handlers/invoker/ pojos/{asset,events,fetch,metadata,mixin,wiki,workflow}/
  proxy/ strategy/ strategy/{accessor,parser,processing}/ utils/
src/main/resources/       (LogFormat.json, log4j2.xml)
src/test/java/...         (mirrors main)
src/test/resources/functionalTestEvents/{dataConnectorEvents,dataPreprocessorEvents,dataRefreshEvents,dataSynchronizerEvents,federatedKbIngestionEvents,federatedKbS3SyncEvents,ingestionManagerEvents}
```

## Key files
| Path | What it does |
|---|---|
| src/main/.../activity/DataConnectorActivity.java | Data connector Lambda activity |
| src/main/.../activity/DataRefreshActivity.java | Data refresh Lambda activity |
| src/main/.../activity/IngestionManagerActivity.java | Ingestion manager Lambda activity |
| src/main/.../activity/DataPreprocessorActivity.java | Data preprocessor Lambda activity |
| src/main/.../activity/DataSynchronizerActivity.java | Data synchronizer Lambda activity |
| src/main/.../activity/FederatedKbIngestionActivity.java | Federated KB ingestion activity |
| src/main/.../activity/FederatedKbS3ListenerActivity.java | Federated KB S3 listener activity |
| src/main/.../activity/FederatedKbS3SyncActivity.java | Federated KB S3 sync activity |
| src/main/.../activity/AbstractRetryableActivity.java | Base class for activities with retry |
| src/main/.../handlers/DynamoDbEventHandler.java | Handles DynamoDB stream events |
| src/main/.../handlers/DataRefreshEventHandler.java | Handles data refresh events |
| src/main/.../handlers/FetchHandler.java | Fetch handling |
| src/main/.../proxy/BedrockAgentProxy.java | Proxy to Bedrock agents (KB sync) |
| src/main/.../proxy/StepFunctionsProxy.java | Proxy to Step Functions |
| src/main/.../proxy/RegistryServiceProxy.java | Proxy to the Digital Central Registry service |
| src/main/.../strategy/processing/FeatureBrdProcessingStrategy.java | Processing strategy for feature BRD assets |
| src/main/.../strategy/processing/FeatureRegistryProcessingStrategy.java | Processing strategy for feature registry assets |
| src/main/.../strategy/processing/ServiceDocumentationProcessingStrategy.java | Processing strategy for service documentation |
| src/main/.../strategy/processing/FederatedKbDocumentProcessingStrategy.java | Processing strategy for Federated KB documents |
| src/main/.../strategy/FeatureBrdFetcher.java | Fetches feature BRD records |
| src/main/.../strategy/WikiScrapeFetcher.java | Fetches wiki pages |
| src/main/.../utils/KendraMetadataMapper.java | Maps metadata to Kendra fields |
| src/main/.../utils/MetricsPublisher.java | Publishes metrics |
| src/main/.../daos/FederatedKbTableDao.java | DynamoDB access for the Federated KB table |
| build.gradle.kts | Gradle build; README says all changes need 100% coverage unless excluded here |

_Descriptions come from file names, the README and AGENTS.md; source bodies were not read._

## Dependencies
Build (Config): BrazilGradle 8.x, BrazilGradleJavaPresets 8.x, JDK21, Lombok 1.18.x, DaggerBuildTool 2.52.x, LambdaDaggerLauncher 1.0_dagger2.52, CopyConfigurationGradlePlugin 1.0.
Runtime: Jackson-databind 2.x, aws-lambda-java-core 1.x, aws-lambda-java-events 3.x, log4j2 layout-template-json, WikiJavaClient-Lite 1.0, OdinEverywherePuller 1.4, AmazonAppConfigJava 2.0, jsoup 1.x, DaggerRuntime 2.52.x.
AWS SDK v2: Core, DynamoDb-Enhanced, Lambda, S3, BedrockAgent, Sfn, Sqs, CloudWatch; AWSXRaySDKJava-AWSSDKV2 2.5.x; GuavaRetrying 2.0.30.
Digital Central: DigitalCentralRegistryService 1.0, DigitalCentralRegistryJavaClient 1.0, DigitalCentralRegistryClientConfig 1.0; ACSFeatureRegistryConfigOfflineClient(+Wrapper) 1.0; ACSFeatureBrdConfigOfflineClient(+Wrapper) 1.0; AmazonConfigStoreS3DynamicRefresher 3.0; CloudCoverJavaAgent 1.2.
Test: JUnit5 5.x, Mockito 5.x, Instancio 2.x.

## README
# DigitalCentralDataIngestionJavaLambda

This package contains the Lambdas responsible for handling the Data Ingestion Pipeline.
* **DataConnectorLambda** is responsible for fetching raw data from external sources such as URLs.
* **DataRefreshLambda** is responsible for querying asset sources and invoking DataConnectorLambda periodically.
* **IngestionManagerLambda** is responsible for consuming a manifest.json of raw asset files and invoking a Step Function for data processing. 
* **DataPreprocessorLambda** is responsible for normalizing raw data and persisting them into a processed data store.
* **DataSynchronizerLambda** is responsible for invoking Bedrock agents to sync data sources to knowledge bases.

---

# Building the Package

This package is built using Brazil build system with Gradle major version 8.

```
brazil ws sync --md
brazil ws sync
brazil-build
```

Environment specific static configurations are configured in the **/configuration/brazil-config/global** path.

---
# Unit Testing

For unit testing, run the following command to run all files in the test directory.
Ensure all changes have 100% coverage.
If a particular file is not eligible for coverage or doesn't make sense to check for coverage,
in `build.gradle.kts`, you can exclude that file.

```
build-build test
```

---
# Functional Testing

Changes should be functionally tested before merging.
This help prevents service outages and catches bugs that unit tests would normally not catch.

### Setup

Clone the DigitalCentralRegistryServiceCDK. **(Skip if already cloned)**

```
brazil ws use -p DigitalCentralRegistryServiceCDK
```

Then you'll have to build the CDK package to generate a template.json file for the lambdas. 
These template files can be found in the `/build/cdk.out/...` directory of the CDK package. 
Ensure you are in the directory of the CDK package.

```
brazil-build
```

Next you will need to assume one of the Conduit IAM roles below. These credentials will need to be periodically refreshed.

```
Admin
ada credentials update --account=148761638044 --provider=conduit --role=IibsAdminAccess-DO-NOT-DELETE --once 

Data Connector Lambda
ada credentials update --account=148761638044 --provider=conduit --role=dev_beta_DataConnector --once 

Data Refresh Lambda
ada credentials update --account=148761638044 --provider=conduit --role=dev_beta_DataRefresh --once 

Data Preprocessor Lambda
ada credentials update --account=148761638044 --provider=conduit --role=dev_beta_DataPreprocessor --once 

Ingestion Manager Lambda
ada credentials update --account=148761638044 --provider=conduit --role=dev_beta_IngestionManager --once 

Data Synchronizer Lambda
ada credentials update --account=148761638044 --provider=conduit --role=dev_beta_DataSynchronizer --once 
```

### Execute

From this package's directory, run the command below to build of Lambda templates to test.

```
Data Connector Lambda
brazil-build && sam build -t ../DigitalCentralDataIngestionJavaLambdaCDK/build/cdk.out/DigitalCentralDataConnector-Service-148761638044-us-west-2-beta.template.json

Data Refresh Lambda
brazil-build && sam build -t ../DigitalCentralDataIngestionJavaLambdaCDK/build/cdk.out/DigitalCentralDataRefresh-Service-148761638044-us-west-2-beta.template.json

Ingesiton Manager Lambda
brazil-build && sam build -t ../DigitalCentralDataIngestionJavaLambdaCDK/build/cdk.out/DigitalCentralIngestionManager-Service-148761638044-us-west-2-beta.template.json

Data Preprocessor Lambda
brazil-build && sam build -t ../DigitalCentralDataIngestionJavaLambdaCDK/build/cdk.out/DigitalCentralDataPreprocessor-Service-148761638044-us-west-2-beta.template.json

Data Synchronizer Lambda
brazil-build && sam build -t ../DigitalCentralDataIngestionJavaLambdaCDK/build/cdk.out/DigitalCentralDataSynchronizer-Service-148761638044-us-west-2-beta.template.json

FederatedKbS3Listener Lambda
brazil-build && sam build -t ../DigitalCentralDataIngestionJavaLambdaCDK/build/cdk.out/DigitalCentralFederatedKbS3Listener-148761638044-us-west-2-beta.template.json 
```

**(Skip if using an existing event)** Create a test event JSON in `./test/resources/functionalTestEvents/...`

Invoke the lambda with an event via `sam cli` with the event file.

```
Data Connector Lambda
sam local invoke DataConnector -e src/test/resources/functionalTestEvents/dataConnectorEvents/

Data Refresh Lambda
sam local invoke DataRefresh -e src/test/resources/functionalTestEvents/dataRefreshEvents/

Ingestion Manager Lambda
sam local invoke IngestionManager -e src/test/resources/functionalTestEvents/ingestionManagerEvents/

Data Preprocessor Lambda
sam local invoke DataPreprocessor -e src/test/resources/functionalTestEvents/dataPreprocessorEvents/

Data Synchronizer Lambda
sam local invoke DataSynchronizer -e src/test/resources/functionalTestEvents/dataSynchronizerEvents/

FederatedKbS3Listner Lambda
sam local invoke FederatedKbS3Listener -e src/test/resources/functionalTestEvents/federatedKbS3ListenerEvents/


```

### Sample Event Output

onboardEvent.json contains 1 DDB Event record with 3 URLs, 2 which are unique.

```
{
    "timestamp": "2025-03-10T07:51:06.131Z",
    "lineNumber": 75,
    "class": "com.amazon.digitalcentraldataingestionjavalambda.lambda.handlers.DynamoDbEventHandler",
    "loggerName": "com.amazon.digitalcentraldataingestionjavalambda.lambda.handlers.DynamoDbEventHandler",
    "message": "Parsed 2 unique URLs",
    "level": "INFO",
    "thread": "main",
    "contextMap": {
        "AWSRequestId": "34f9d7b6-7cc0-4c56-bd5b-af51e8e3f312"
    }
}
```

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-11-05 | saichinu | 3b39a42a | Keep inactive features as unavailable docs and tidy BRD detail lines |
| 2026-11-05 | saichinu | 9307fc64 | Render user-facing text in the Feature Hub KB documents Parker reads |
| 2026-10-27 | patlsara | 97e9842d | Adding dynamic refresher to ingestionLambda for ACS tables |
| 2026-10-23 | patlsara | 0d5031c9 | adding processing stratergy for brd config |
| 2026-10-22 | patlsara | 8acc47e7 | add marketplaces to render list |
| 2026-10-22 | patlsara | 4a3d7865 | adding featureBRDConfig fetcher |
| 2026-10-21 | patlsara | c6ae9558 | adding featureBRDConfig in asset types |
| 2026-10-21 | patlsara | 77f076f3 | adding featureBRDConfig pojo |
| 2026-10-21 | sindhugi | 2717467d | fix(ingestion): Weave metrics and fix S3 event DLQ sends |
| 2026-10-21 | patlsara | 9521f839 | adding feature registry stratergy |
| 2026-10-20 | sindhugi | 11c00fd9 | fix(metadata): Skip empty STRING_LIST attributes |
| 2026-10-16 | patlsara | 580c29ed | add ACS FeatureRegistryConfig processing for Parker and Search |
| 2026-10-15 | sindhugi | 6d164cc7 | fix(data-refresh): Accept prod rule ARN and refresh keys |
| 2026-10-12 | patlsara | 6ce8a190 | Fix Optional serialization in ObjectMapper for ACS FeatureRegistryConfig |
| 2026-10-07 | patlsara | 4dfd6843 | Add FeatureRegistryFetcher with offline ACS client integration |
| 2026-10-06 | jianyume | 54f33d70 | Stop ingesting customer metadata files as documents, and merge them instead |
| 2026-09-29 | patlsara | cbc84110 | Add ACS FeatureRegistryConfig offline client integration |
| 2026-08-06 | vibhuvt | 8d569b4a | Fan out federated KB S3 sync to one Lambda invocation per bucket so a large bucket cannot starve the rest, and fail the invocation on sync error so retries and alarms trigger |
| 2026-07-29 | vibhuvt | e9ded9fe | Support cross-region S3 bucket sync and on-demand single-bucket sync via event payload |
| 2026-07-24 | saichinu | 920e44c1 | (ingestion): Ingest displayName with fallback to capabilityName |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralDataIngestionJavaLambdaCDK |
| Package | DigitalCentralDataIngestionJavaLambdaTests |
| Package | DigitalCentralRegistryServiceCDK |
| Package | DigitalCentralRegistryService |
| Package | DigitalCentralRegistryJavaClient |
| Pipeline | DigitalCentralDataIngestionJavaLambda |
