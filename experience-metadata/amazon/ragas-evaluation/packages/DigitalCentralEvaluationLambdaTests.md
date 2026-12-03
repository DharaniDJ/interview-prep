# DigitalCentralEvaluationLambdaTests

| Field | Value |
|---|---|
| What it is | Java Hydra integration test that invokes the evaluation Lambda and asserts the RAGAS gate passes, retrying once with the failed query indexes |
| Project | RAGAS gate |
| Language / build | Java 17 (Brazil Gradle 8.x, JUnit 5, Lombok) |
| Created | 2025-10-23 |
| Last commit | 2026-01-07 (26f9afd1) |
| Branches | mainline |
| Owners | owner bisib, team DA-Launch-Acceleration, bindle DigitalCentralDocumentationApplication |
| Version sets | DigitalCentralDataIngestionJavaLambda/development (version 1.0.88.0) |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Test package for the Digital Central evaluation Lambda. `EvaluationIntegrationTest` invokes the evaluation Lambda with a fixed event from `TestConstants` (Lambda client with 15 minute timeouts). If the response says `evaluation_successful`, the test passes. If not, and the response carries `failed_indexes`, it retries once with `query_indexes` set to those indexes, unless more than 6 queries failed. A failure without `failed_indexes`, too many failures, or a failed retry fails the test. It runs on Hydra (Lambda transform, `HydraTestPlatformJUnitLib`).

## Layout
```
/ : .crux_dry_run_build, .gitignore, AUTOSDE.yaml, Config, README.md, build.gradle.kts, settings.gradle.kts
configuration/aws_lambda/ : lambda-transform.yml
configuration/log-configuration/ : log4j2-test.xml
src/main/java/com/amazon/digitalcentralevaluationlambda/ : BaseLambdaIntegrationTest.java, EvaluationIntegrationTest.java
src/main/java/com/amazon/digitalcentralevaluationlambda/constants/ : TestConstants.java
src/main/java/com/amazon/digitalcentralevaluationlambda/dto/ : EvaluationResult.java
```

## Key files
| Path | What it does |
|---|---|
| src/main/java/com/amazon/digitalcentralevaluationlambda/EvaluationIntegrationTest.java | Test with retry logic on failed query indexes |
| src/main/java/com/amazon/digitalcentralevaluationlambda/BaseLambdaIntegrationTest.java | Base class with Lambda client and sendLambdaRequest |
| src/main/java/com/amazon/digitalcentralevaluationlambda/constants/TestConstants.java | EVALUATION_EVENT payload and Lambda name constant |
| src/main/java/com/amazon/digitalcentralevaluationlambda/dto/EvaluationResult.java | Parsed response (statusCode, message, evaluationSuccessful, failedIndexes) |
| configuration/aws_lambda/lambda-transform.yml | Lambda transform config for Hydra |
| configuration/log-configuration/log4j2-test.xml | Test logging config |
| build.gradle.kts | Gradle build and integration test setup |
| AUTOSDE.yaml | AutoSDE rule import |

## Dependencies
```
build-system = brazil-gradle;
build-tools: JDK17 1.0, BrazilGradle 8.x, BrazilGradleJavaPresets 8.x, Lombok 1.18.x
dependencies: JUnit5 5.x, Jackson-databind 2.x, AwsJavaSdk-Core-Auth 2.0, AwsJavaSdk-Core-AwsCore 2.0, AwsJavaSdk-Lambda 2.0, Log4j-slf4j 2.x
runtime-dependencies: HydraTestPlatformJUnitLib 5.x
test-dependencies: JUnit5 5.x
target: DigitalCentralEvaluationLambdaTests-1.0 (javalibrary)
```

## README
The README is the BuilderHub Create template for a Java library using BrazilGradle. It only lists Gradle, Checkstyle, SpotBugs, JaCoCo and JUnit 5 reference links.

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-01-07 | jainrain | 26f9afd1 | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-12-10 | nvchinta | 5bf4e4e1 | Improve evaluation integration test error handling and logging |
| 2025-11-04 | jainrain | 0e84526f | feat: add AUTOSDE.yaml file and import DA Code Review AutoSDE rules |
| 2025-10-28 | nvchinta | 3738a33e | add evaluation integration tests with retry logic |
| 2025-10-27 | nvchinta | 9132732a | Add HydraTestPlatformJUnitLib-5.x and JUnit5 to Config file |
| 2025-10-26 | nvchinta | ee22cd4e | Add integration test configuration and build setup |
| 2025-10-23 | nvchinta | 36df395e | Removed sample java classes and added TestConstants |
| 2025-10-23 | hub-team | 93a7065d | BuilderHub Create populated this content. |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralGenAIEvaluationLambda |
