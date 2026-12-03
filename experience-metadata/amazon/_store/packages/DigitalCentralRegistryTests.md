# DigitalCentralRegistryTests

| Field | Value |
|---|---|
| What it is | Java JUnit 5 integration test package for the Digital Central Registry service, run through Hydra |
| Project | Federated KB |
| Language / build | Java (Brazil Gradle 8.x, JDK 21, JUnit 5) |
| Created | 2025-02-04 |
| Last commit | 2026-02-19 (2a7b585e) |
| Branches | mainline |
| Owners | Bindle DigitalCentralRegistry; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary DigitalCentralRegistryService/development (1.0.250.0); consumed by DigitalCentralRegistryService/development |
| Pipelines | DigitalCentralRegistry (inferred from name; the README says Hydra configuration is created in the CDK package) |
| Depth | 0 |
| Found from | seed: projects.md index (seed name DigitalCentralRegistryServiceTests) |

## Purpose
This package holds the integration tests of the registry service. They call the deployed API through the generated Java client and run in Hydra from the pipeline, or locally with AWS credentials. In February 2026 the tests were moved from TestNG to JUnit 5 for Hydra compatibility and a capabilities API integration test was added (commit log). Note: a separate package, DigitalCentralRegistryServiceMirageTests ("Mirage Tests for DigitalCentralRegistryService"), also exists per the repository search and was not read.

## Layout
```
.gitignore, AUTOSDE.yaml, Config, README.md, build.gradle.kts, settings.gradle.kts
configuration/aws_lambda/lambda-transform.yml
configuration/log-configuration/log4j2-test.xml
src/main/java/com/amazon/digitalcentralregistry/
  BaseIntegrationTest.java, CapabilitiesIntegrationTest.java,
  constants/TestConstants.java   (file names taken from the commit log)
```

## Key files
| Path | What it does |
|---|---|
| src/main/java/com/amazon/digitalcentralregistry/CapabilitiesIntegrationTest.java | Integration test of the capabilities APIs (added Feb 2026, moved to JUnit 5) |
| src/main/java/com/amazon/digitalcentralregistry/BaseIntegrationTest.java | Shared base class for the integration tests |
| src/main/java/com/amazon/digitalcentralregistry/constants/TestConstants.java | Test constants |
| configuration/log-configuration/log4j2-test.xml | Test logging configuration |
| configuration/aws_lambda/lambda-transform.yml | Lambda packaging transform for Hydra |
| Config | Brazil config with dependencies and the `javalibrary` target |
| build.gradle.kts | Gradle build file (content not read) |
| README.md | How to run tests locally and through Hydra |

## Dependencies
From Config: build tools JDK21 1.0, BrazilGradle 8.x, BrazilGradleJavaPresets 8.x, CopyConfigurationGradlePlugin 1.0, Lombok 1.18.x. Dependencies: DigitalCentralRegistryJavaClient 1.0, AWSJavaClientRuntime 1.12.x, AwsJavaSdk-Core-Auth 2.0, AwsJavaSdk-HttpClient-UrlConnectionClient 2.0, AwsJavaSdk-CloudFormation 2.0, AwsJavaSdk-DynamoDb 2.0, AwsJavaSdk-Sts 2.0, AWSSecurityTokenServiceJavaClient 1.12.x, CoralClient / CoralClientBuilder / CoralClientCall / CoralAwsClientSigners 1.1, JUnit5 5.x. Runtime: HydraTestPlatformJUnitLib 5.x.

## README
~~~~markdown
## Overview

This package contains the integration tests for your service. Out of the box, the tests
can be executed via Hydra or from local machine. This package uses JUnit5 as testing library, built
with BrazilGradle-7.x and JDK17.


## Running tests from local machine

### Prerequisites

The tests require AWS credentials that have, at least, the same permissions as
your Hydra invocation role. You need to make sure your credentials are available
in your environment. One option is to use ADA.

Read more on how credentials are retrieved in the AWS SDK for Java developer guide.


### Running tests against alpha stage or your personal stack

Make sure that you have your AWS credentials ready in your environment (see prerequisites), then run
an `ada credentials update` command with the conduit provider, the IibsAdminAccess-DO-NOT-DELETE role and account 148761638044, then:

```bash
STAGE=beta AWS_REGION=us-west-2 brazil-build integTest
```

*Update the region accordingly to where your stack is deployed*


## Running tests via Hydra

Hydra resources and configurations should be created automatically for you in CDK packages.
To run the tests via Hydra, simply push your change and let Pipelines trigger them via Hydra.

If you want to wire up Hydra configurations yourself, check out the official Hydra guide
and use this run definition:

```
    {
      "SchemaVersion": "1.0",
      "SchemaType": "HydraJavaJUnit",
      "HydraParameters": {
        "Runtime": "java17",
        "ComputeEngine": "Lambda"
      },
      "HandlerParameters": {
        "TestClasses": {
          "PackageSelector": [{
            "Package": "com.amazon.digitalcentralregistry",
            "ClassNamePattern": ".*Test"
          }]
        }
      }
    }
```

### Running tests via Hydra approval step
If you have a Hydra approval step configured with this test package, simply push your change and let
Pipelines trigger the test for you.

### Running tests via Hydra CLI
You can also run this test package using Hydra CLI.
This option lets you verify any local changes to your test package and Hydra configuration
before you commit your changes. This means that you don't have to wait for a deployment to your
Pipeline to verify that your changes will succeed in your Hydra approval step.
~~~~

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-02-19 | nvchinta | 2a7b585e | update integration tests from TestNG to JUnit 5 for Hydra compatibility |
| 2026-02-16 | nvchinta | a13b5e31 | Fix CapabilitiesIntegrationTest Hydra discovery issues |
| 2026-02-12 | nvchinta | 7e0c33ce | Added integration tests for capabilities APIs |
| 2026-01-07 | jainrain | 881843c3 | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-11-03 | jainrain | 7616b37a | feat: add AUTOSDE.yaml file and import DA Code Review AutoSDE rules |
| 2025-06-26 | pbrahme | 263832f6 | JDK21 migration |
| 2025-05-15 | kaztahsi | e050d5c3 | Fixing configuration |
| 2025-05-14 | kaztahsi | 8e51cea8 | Fixing failing integration tests |
| 2025-02-04 | hub-team | 5604ebd7 | BuilderHub Create populated this content. |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralRegistryJavaClient |
| Package | DigitalCentralRegistryServiceMirageTests (found by repository search, not read) |
