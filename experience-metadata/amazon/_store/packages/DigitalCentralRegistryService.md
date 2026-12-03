# DigitalCentralRegistryService

| Field | Value |
|---|---|
| What it is | Java 21 Coral service on AWS Lambda (API Gateway proxy) for the Digital Central Registry: a capability registry and Federated Knowledge Bases |
| Project | Federated KB |
| Language / build | Java 21 (Brazil Gradle 8.x, Dagger 2, Lombok, MapStruct, AspectJ-woven declarative metrics) |
| Created | 2025-02-04 |
| Last commit | 2026-10-20 (46062465) |
| Branches | mainline (HEAD), feature/gsi-optimization-for-get-all-capabilities, poc2, testNew |
| Owners | Bindle DigitalCentralRegistry; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary DigitalCentralRegistryService/development (1.0.689.0); consumed by DigitalCentralRegistryService/development and DigitalCentralDataIngestionJavaLambda/development |
| Pipelines | DigitalCentralRegistry (built by DigitalCentralRegistryServiceCDK) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
This package holds the Lambda code of the Digital Central Registry service. It manages two domains: a Capability Registry (CRUD for applications and services, stored in DynamoDB with versioning) and Federated Knowledge Bases (KB registration, metadata and document upload management via DynamoDB and S3). It is a Coral Lambda endpoint (REST JSON) fronted by API Gateway. The API shapes come from DigitalCentralRegistryModel through `@CoralGenerate`, and the infrastructure is defined in DigitalCentralRegistryServiceCDK.

## Layout
```
.gitignore, AGENTS.md, AUTOSDE.yaml, Config, README.md,
build.gradle.kts, lombok.config, settings.gradle.kts
configuration/aws_lambda/lambda-transform.yml
configuration/brazil-config/global
src/main/java/com/amazon/digitalcentralregistry/
  Activities.java, LambdaMain.java, package-info.java
  activities/    EchoActivity, GetCapabilitiesActivity, GetCapabilityActivity,
                 GetFeaturedCapabilitiesActivity, GetKBActivity, ListKBsActivity,
                 RegisterKBActivity, SubmitCapabilityActivity, UpdateKBActivity
  adapter/       FeaturedCapabilityConverter, GetCapabilitiesConverter,
                 GetCapabilityConverter, SubmitCapabilityRequestToCapabilityRecord
  component/     CapabilityComponent
  config/        Configuration, LambdaConfiguration
  constants/     Constants, LogConstants
  dagger/        LambdaComponent
  dagger/module/ AWSModule, AppConfigModule, CoralModule, DigitalCentralServiceModule,
                 DynamoDbModule, MapperModule, S3Module, ServiceModule
  dao/constants/ DynamoDBConstants
  dao/converter/ ApplicationLinkListConverter, AuditInfoConverter, BaseConverter,
                 BaseListConverter, ExternalDocumentListConverter, OwnershipMapConverter,
                 TenantApplicationMetadataConverter, UseCaseListConverter
  dao/dataobject/ CapabilityRegistryRecord, FeaturedCapabilityReference, FederatedKbRecord
  dao/repository/ CapabilityRegistryDao(Impl), FeaturedCapabilitiesDao,
                 FeaturedCapabilitiesS3DaoImpl, FederatedKbDao(Impl)
  dao/utils/     DynamoDBUtil
  domain/exception/ DependencyException, MappingException
src/main/resources/ LogFormat.json, log4j2.xml
src/test/java/com/amazon/digitalcentralregistry/
  activity/ (one test per activity), adapter/, component/, config/, constants/,
  dao/converter/, dao/repository/, utils/TestUtils
src/test/resources/ (sample API Gateway proxy requests per AGENTS.md)
```

## Key files
| Path | What it does |
|---|---|
| src/main/java/com/amazon/digitalcentralregistry/LambdaMain.java | Lambda entry point; initializes Dagger and delegates to CoralLambdaEndpoint |
| .../package-info.java | `@CoralGenerate` that generates request/response types from DigitalCentralRegistryModel |
| .../activities/GetCapabilityActivity.java | GetCapability: one record by type/subType/id or by name |
| .../activities/GetCapabilitiesActivity.java | GetCapabilities: list, optionally filtered |
| .../activities/SubmitCapabilityActivity.java | SubmitCapability: create or update |
| .../activities/GetFeaturedCapabilitiesActivity.java | S3 featured config enriched with DynamoDB data |
| .../activities/RegisterKBActivity.java | RegisterKB: create, update or delete a KB (action-based dispatch) |
| .../activities/GetKBActivity.java | GetKB: metadata and sources |
| .../activities/ListKBsActivity.java | ListKBs: all KB metadata |
| .../activities/UpdateKBActivity.java | UpdateKB: presigned upload URLs, source removal; S3 source registration per commit log |
| .../component/CapabilityComponent.java | Business logic: uniqueness check, Bindle creation, CRUD orchestration; singleton so the GetCapabilities cache is reused |
| .../dao/repository/CapabilityRegistryDaoImpl.java | DynamoDB CRUD with version tracking and GSI queries |
| .../dao/repository/FederatedKbDaoImpl.java | KB DynamoDB CRUD, cascade delete, metadata scan |
| .../dao/repository/FeaturedCapabilitiesS3DaoImpl.java | Reads the featured-capabilities JSON config from S3 |
| .../dao/dataobject/CapabilityRegistryRecord.java | Capability table record with composite keys |
| .../dao/dataobject/FederatedKbRecord.java | KB table record (single-table design: metadata and sources) |
| .../dao/utils/DynamoDBUtil.java | Composite key generation and parsing (delimiter `#`) |
| .../dao/converter/BaseConverter.java, BaseListConverter.java | Map-based and list-based converters between Coral model objects and DynamoDB attribute values |
| .../dagger/LambdaComponent.java | `@CoralComponent` wiring the Dagger modules |
| .../dagger/module/DigitalCentralServiceModule.java | Provides DigitalCentralConsoleServiceClient (STS assume-role) |
| .../dagger/module/S3Module.java | S3Client, S3Presigner and bucket name |
| .../config/LambdaConfiguration.java | Lambda configuration singleton (AWS_REGION from env) |
| configuration/aws_lambda/lambda-transform.yml | Lambda packaging transform |
| AGENTS.md | Developer-facing description of the architecture, DynamoDB tables and build notes |

Facts from AGENTS.md: DynamoDB tables are CapabilityRegistryDatabase (PK Partition, SK CapabilityVersion, GSIs CapabilityTypeIndex and CapabilityNameIndex) and FederatedKbDatabase (PK KbId, SK Source = KB_METADATA or DOCUMENT#filename). Environment variables are AWS_REGION, STAGE and FEDERATED_KB_RAW_BUCKET. Metrics go to CloudWatch EMF in namespace DigitalCentralRegistry. JaCoCo minimum coverage is 90%.

## Dependencies
Build tools (Config): DigitalCentralRegistryModel 1.0, BrazilGradle 8.x, BrazilGradleJavaPresets 8.x, CoralGenerator 1.2, JDK21 1.0, Lombok 1.18.x, AmazonCoralDaggerSupportBuildTool 2.52.x, DeclarativeLambdaMetrics 2.x, AspectJ tools 1.9.x, MapStruct 1.6, ApacheAnt 1.10.x.

Dependencies (Config): CoralAnnotation, CoralMetricsEmfReporter, CoralModel, CoralLambdaEndpoint, CoralClientBuilder (all 1.1), AmazonCoralDaggerSupportRuntime 2.52.x, AWSPersistenceJavaClient 1.12.x, AwsJavaSdk-DynamoDb-Enhanced 2.0, AwsJavaSdk-S3 2.0, AwsJavaSdk-Lambda 2.0, Jackson-databind 2.x, GoogleGuava 32.x, GoogleGuice 7.x, DigitalCentralServiceJavaClient 1.0, MapStruct 1.6, AWSXRaySDKJava-AWSSDKV2 2.5.x.

Test dependencies: JUnit5 5.x, Mockito 5.x, Hamcrest 2.x, DittoCoralCborSupport 1.1. Runtime: Log4j-slf4j 2.x, DigitalCentralServiceClientConfig 1.0.

## README
~~~~markdown
# What?

This package is an example Java Coral service running on Lambda backed by CoralLambdaEndpoint [wiki: Dev.CDO / ServiceFrameworks / CLE] and fronted by API Gateway. It's API Gateway definition is built from an associated Smithy model. 

# The Example Lambda

This package contains a simple Coral service. Smithy models can be converted into Open API 3.0 definition using the SmithyApiGatewayInternal build tool. You can read more about smithy on the builderhub builderhub page for smithy [internal link removed: builderhub.corp].

The activities are where you put your business logic and API implementation. These activities are classic Coral activities [wiki: Coral / Manual / Activities].

We also include a `LambdaMain` which constructs a `LambdaEndpoint`. It converts the API Gateway proxy requests to Coral requests and emulates a classic Coral endpoint which has a Coral handler chain and handles the Coral requests. 

This lambda uses Maven-com-amazonaws_aws-lambda-java-log4j2 for logs. It uses Lambda appender in log4j2.xml. Lambda Appender has multi line support for stack trace.
https://github.com/aws/aws-lambda-java-libs/blob/master/aws-lambda-java-log4j2/README.md

# Testing

## Test your Coral service locally

We include a sample unit test `EchoActivityTest.java` which demonstrates how to test your Coral service. We also include a  sample API Gateway proxy request echo.json (check API Gateway proxy request input format [AWS docs: set-up-lambda-proxy-integrations]).

The basic idea is to craft an API Gateway proxy request and pass it to your CoralLambdaEndpoint. You can build your Coral request in JSON format, put it in proxy request's “body”. You can also set the headers and query strings. This approach allows you to debug your Coral service locally.

## Using SAM to run and test locally

The [AWS SAM CLI](https://github.com/aws/aws-sam-cli) is an open-source CLI tool
that helps you test and debug Lambda functions locally. If you don’t already have it,
go here to install it [AWS docs: install-sam-cli]. To use the SAM CLI with this Lambda package, first make sure
the CDK package that defines it is also in your workspace.

Go to the root of your CDK package:

```bash
cd ~/workplace/DigitalCentralRegistry/src/DigitalCentralRegistryCDK/
```

Install the `@amzn/sam-local` package with the following command:

```bash
brazil-build app install @amzn/sam-local --save-dev
```

Import and use the `enableSamLocalSupport` method in the `lib/app.ts`:

```typescript
import { App } from 'aws-cdk-lib';
import { enableSamLocalSupport } from '@amzn/sam-local'; // Add this line

const app = new App();

enableSamLocalSupport(app); // Add this line
```

Build your CDK package:

```bash
brazil-build build
```

Then, go to the root of the package where your Lambda function is defined:

```bash
cd ~/workplace/DigitalCentralRegistry/src/DigitalCentralRegistry/
```

Build the runtime with SAM:

```bash
sam build -t ../DigitalCentralRegistryCDK/build/cdk.out/DigitalCentralRegistry-Service-alpha.template.json
```

The output of that command should look like the below:

```bash
Building codeuri: /local/home/{Username}/workplace/DigitalCentralRegistry/src/DigitalCentralRegistryCDK/build/cdk.out runtime: java17 metadata: {'aws:cdk:path': 'DigitalCentralRegistry-Service-alpha/CoralLambdaEndpoint/LambdaFunction/Resource', 'aws:asset:path': '.', 'BuildMethod': 'makefile', 'aws:asset:property': 'Code'} architecture: arm64 functions: LambdaFunction
Running CustomMakeBuilder:CopySource
Running CustomMakeBuilder:MakeBuild
Current Artifacts Directory : /local/home/{Username}/workplace/DigitalCentralRegistry/src/DigitalCentralRegistry/.aws-sam/build/CoralLambdaEndpointLambdaFunctionB7C43840

...

Build Succeeded

Built Artifacts  : .aws-sam/build
Built Template   : .aws-sam/build/template.yaml

Commands you can use next
=========================
[*] Validate SAM template: sam validate
[*] Invoke Function: sam local invoke
[*] Test Function in the Cloud: sam sync --stack-name {stack-name} --watch
[*] Deploy: sam deploy --guided
```

Invoke the Lambda function with the sample event:

```bash
sam local invoke LambdaFunction -e src/test/resources/ApiGatewayRequest/echo.json
```

The output of that command should contain the results of the function’s execution:

```bash
Invoking com.amazon.digitalcentralregistry.LambdaMain::handleRequest (java17)

...

{"body":"{\"string\":\"Hello Lambda!\"}","statusCode":200,"headers":{"Content-Type":"application/json"},"multiValueHeaders":{"Content-Type":["application/json"]},"isBase64Encoded":false}

...
```

# API Gateway / Coral Integration

Along with this package, you should have gotten an associated Smithy model package. The smithy package when built will generate aws-sdk-external projection
which can be consumed by the AWS SDKS and Trebuchet build service.
CDK constructs instead of CFN templates now are used to setup the infrastructure. When a coral lambda endpoint service is created through BuilderHub Create, it will 
generate below packages

1. CDK pipeline
2. Coral lambda endpoint service
3. Smithy model
4. Client config
5. Java client 
6. Tests

In order to setup the infrastructure for the CLE service created you will need to take a dependency on CoralCDKConstructs and instantiate your cle stack using below steps
in the generated CDK app.
1. Add dependency on CoralCDKConstructs [package CoralCDKConstructs]
2. Add build-tools dependency on the generated smithy model.
3. Update package.json dependencies. Add dependency on coral constructs
    ```
    "@amzn/coral-constructs": "*"
   ```
4. Instantiate cle stack by adding the below code with custom parameters.
    ```
    const cleStack = new CoralCleStack(app, 'id', {
                   serviceName: 'DigitalCentralRegistry',
                   modelPackage: 'DigitalCentralRegistryModel',
                   lambdaHandler: 'com.amazon.digitalcentralregistry.LambdaMain',
                   lambdaMemoryInMb: 512,
                   stage: 'stage',
                   timeout: Duration.minutes(5).toSeconds(),
                   env: deploymentEnvironment
                   });
    stage.addDeploymentGroup({
        name: stageName,
        stacks:[cleStack]
    });
    ```
                                   
You should be able to use the shapes like normal in your lambda service.
For more information follow the builder hub doc for Coral [internal link removed: builderhub.corp] 

# Additional Tips:

On MacOS, you probably need to run the following command first (see this sage post answer [internal link removed: sage]):

```bash
brazil-package-cache enable_edge_cache
```

~~~~

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-10-20 | jianyume | 46062465 | Make CapabilityComponent a singleton so the GetCapabilities cache is reused |
| 2026-10-20 | jianyume | 5326f6fb | Reuse the unfiltered GetCapabilities result for 60 seconds |
| 2026-07-30 | vibhuvt | 7799f63b | Support bucket region in S3 source registration and on-demand sync via Lambda invocation |
| 2026-07-14 | saichinu | d102daf8 | (registry): Persist and return capability displayName |
| 2026-05-22 | vibhuvt | 4a312235 | Add S3 bucket registration: handleAddS3Bucket in UpdateKB, ValidateBucketAccessActivity, sync fields |
| 2026-05-12 | egbot | 1cdb9d0b | chore: Generate_AGENTS_MD |
| 2026-04-23 | vibhuvt | 2ea581da | Adding metrics to Federated KB's API's |
| 2026-04-23 | vibhuvt | 2aa3d8c7 | Add server-side validation for required fields in RegisterKB API to reject blank input |
| 2026-04-07 | vibhuvt | 8a51d812 | Add delete flow: mark source as Deleting, delete S3 object, add uploadRequestedAt field |
| 2026-03-26 | vibhuvt | 56c30c4f | Use LocalDate format (yyyy-MM-dd) for createdAt/updatedAt in FederatedKb to match capabilities table |
| 2026-03-26 | vibhuvt | 364336ac | Fixed failing tests |
| 2026-03-25 | vibhuvt | e0114fcc | Replace fileDescription with sourceUrl and ingestionStatus fields in FederatedKbRecord, GetKBActivit |
| 2026-03-24 | vibhuvt | 66dc7a49 | Fix ListKBs scan to use DDB filter expression for KB_METADATA records |
| 2026-03-23 | vibhuvt | 34b52dd2 | Wire sourceUrl through RegisterKB, GetKB, and ListKBs |
| 2026-03-20 | vibhuvt | f10a826e | Implementing Federated Kb's API's |
| 2026-03-13 | vibhuvt | 28e26823 | FederatedKb Dao |
| 2026-03-12 | vibhuvt | 7dd96f25 | Add stub KB activity classes (RegisterKB, GetKB, UpdateKB, ListKBs) to existing Coral service |
| 2026-02-20 | nitsekar | eac8e3e8 | Added support in converter and dao for new tenantMetadata field requiresBusinessPermissions |
| 2026-01-07 | jainrain | 21930c16 | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-12-10 | jainrain | d992d9c4 | Fix documentation: update comments to use latestGsiSk instead of latestGsiKey |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralRegistryModel |
| Package | DigitalCentralRegistryServiceCDK |
| Package | DigitalCentralRegistryJavaClient |
| Package | DigitalCentralRegistryClientConfig |
| Package | DigitalCentralRegistryTests |
| Package | DigitalCentralServiceJavaClient |
| Package | DigitalCentralServiceClientConfig |
| Package | CoralCDKConstructs |
| Pipeline | DigitalCentralRegistry (from the CDK package) |
