# DigitalCentralDataIngestionJavaLambdaTests

| Field | Value |
|---|---|
| What it is | Hydra/JUnit5 integration tests for the data ingestion Lambdas |
| Project | Federated KB |
| Language / build | Java (HappierTrails 3.7, JDK21, JUnit5) |
| Created | 2025-02-04 |
| Last commit | 2026-07-24 (c1edc5c4) |
| Branches | mainline (HEAD) |
| Owners | Bindle DigitalCentralDataIngestionJavaLambda; owner bisib; team DA-Launch-Acceleration |
| Version sets | DigitalCentralDataIngestionJavaLambda/development (latest build 1.0.485.0) |
| Pipelines | DigitalCentralDataIngestionJavaLambda; README names the Hydra approval step "End to End Hydra Test" |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Integration test package for the ingestion Lambdas. Tests run through Hydra or from a local machine against an alpha stage or personal stack (`brazil-build alpha-integ-tests`). The Hydra run definition selects classes in package com.amazon.digitalcentraldataingestionjavalambda whose names match `.*Test`.

## Layout
```
.gitignore  AGENTS.md  AUTOSDE.yaml  Config  README.md  build.xml
src/com/amazon/digitalcentraldataingestionjavalambda/
  BaseLambdaIntegrationTest.java  DataIngestionIntegrationTest.java
  DisplayNameIngestionIntegrationTest.java  KbFileUploadIntegrationTest.java
  constants/TestConstants.java
  dagger/IntegrationTestComponent.java
tst/
```

## Key files
| Path | What it does |
|---|---|
| src/.../BaseLambdaIntegrationTest.java | Base class for the integration tests |
| src/.../DataIngestionIntegrationTest.java | Data ingestion integration test |
| src/.../DisplayNameIngestionIntegrationTest.java | Display name ingestion test (added in commit c1edc5c4) |
| src/.../KbFileUploadIntegrationTest.java | KB file upload test |
| src/.../constants/TestConstants.java | Test constants |
| src/.../dagger/IntegrationTestComponent.java | Dagger component for tests |
| Config | Brazil config; happytrails build system |
| build.xml | Ant build file |

_Descriptions come from file names, the README and AGENTS.md; source bodies were not read._

## Dependencies
Config: build-system happytrails; HappierTrails 3.7, JDK21, DaggerBuildTool 2.52.x, Lombok 1.18.x.
Dependencies: AwsJavaSdk-Core-Auth 2.0, AwsJavaSdk-Core-AwsCore 2.0, JUnit5 5.x, DigitalCentralDataIngestionJavaLambda 1.0, Json-org-java 2023.x. Runtime: HydraTestPlatformJUnitLib 5.x.

## README
## Overview

This package contains the integration tests for Lambda application. Out of the box, the tests
can be executed via Hydra or from local machine. This package uses JUnit5 as testing library, built
with HappierTrails and JDK17.


## Running tests from local machine

### Prerequisites

The tests require AWS credentials that have, at least, the same permissions as
your Hydra invocation role. You need to make sure your credentials are available
in your environment. One option is to use ADA [wiki: DevAccount / Docs].

Read more on how credentials are retrieved [AWS docs: credentials].


### Running tests against alpha stage or your personal stack

Make sure that you have your AWS credentials ready in your environment (see prerequisites), then run:


```bash
AWS_REGION=us-west-2 brazil-build alpha-integ-tests
```

*Update the region accordingly to where your stack is deployed*


## Running tests via Hydra

Hydra resources and configurations should be created automatically for you via the CDK package.

If you want to wire up Hydra configurations yourself, check out the
official Hydra guide [internal link removed: builderhub.corp]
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
            "Package": "com.amazon.digitalcentraldataingestionjavalambda",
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
You can also run this test package using Hydra CLI [internal link removed: builderhub.corp].
This option lets you verify any local changes to your test package and Hydra configuration
before you commit your changes. This means that you don't have to wait for a deployment to your
Pipeline to verify that your changes will succeed in your Hydra approval step.

#### Running tests against beta stage

To run Hydra tests against the beta stage using Hydra CLI:

1. Set up credentials:
```bash
ada credentials update --account=148761638044 --provider=conduit --role=HydraCLIRole --once
```

2. Clone and run the test:
```bash
hydra clone --pipeline DigitalCentralDataIngestionJavaLambda --approval-step "End to End Hydra Test" --run
```

For more details, see the Hydra CLI integration test guide [internal link removed: docs.hub].

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-07-24 | saichinu | c1edc5c4 | test(ingestion): Add displayName ingestion integration test |
| 2026-05-13 | egbot | 31af67d5 | chore: Generate_AGENTS_MD |
| 2026-04-23 | vibhuvt | f4fca3bc | Added ddb entries to the Federated Kb Integration Test |
| 2026-04-21 | vibhuvt | c765ec94 | Fix KB integration test to use federated KB bucket constants and remove unused imports |
| 2026-04-21 | vibhuvt | ae9fee0a | Added integeration test for Federated KB's Self Service Portal |
| 2026-02-17 | nitsekar | 8f73c792 | Fixing DC Registry integration tests to cover tenant application use cases |
| 2026-01-27 | deloke | af51915e | Add IsLaunched field to test data to fix integration test failure |
| 2026-01-08 | jainrain | 52057c68 | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-11-03 | jainrain | f06554aa | feat: add AUTOSDE.yaml file and import DA Code Review AutoSDE rules |
| 2025-10-14 | skariyat | 503eb5d0 | Fixing failing test. Changing expected records to 4 |
| 2025-10-01 | skariyat | da33ea1d | Renaming application-details file |
| 2025-09-24 | jianyume | b55a2b4b | Revert "Fixing Integration Test to unblock pipeline" |
| 2025-09-16 | vibhuvt | 37adc167 | ignoring kendra text file as it is not getting synced with Parker KB |
| 2025-09-16 | vibhuvt | 2301a80c | Fixing Integration Test to unblock pipeline |
| 2025-06-10 | sawdan | 35fe31db | Add type and subtype to test constants |
| 2025-05-12 | aronlin | 02bd8506 | Fixed integration test input and added testing for KB data sync |
| 2025-03-28 | sawdan | a062c010 | Deleted lambda-transform.yml as it was having a conflict with the main package. It will reuse the transormation yml in the main package |
| 2025-03-28 | sawdan | 78f05040 | Small refactor |
| 2025-03-27 | sawdan | 1773bb9a | Implement happy path end to end integration test |
| 2025-02-05 | hub-team | ea9b36ca | BuilderHub Create populated this content. |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralDataIngestionJavaLambda |
| Package | DigitalCentralDataIngestionJavaLambdaCDK |
| Pipeline | DigitalCentralDataIngestionJavaLambda |
