# DigitalCentralJavaCommons

| Field | Value |
|---|---|
| What it is | Shared Java library for Digital Central services (JWT auth, business permission decoding, DynamoDB proxy) |
| Project | Federated KB |
| Language / build | Java 17 (Brazil Gradle 8.x, Lombok, Dagger) |
| Created | 2025-02-17 |
| Last commit | 2026-10-16 (565897ea) |
| Branches | mainline (HEAD) |
| Owners | Bindle DigitalCentralRegistry; owner bisib; team DA-Launch-Acceleration |
| Version sets | ContractManagementConsoleBackend/development (and -cloneDVPLMS2, -cloneDVPLMS3); DcpAl2/my-live; DigitalCentralCapability/development; DigitalCentralConsoleService/mainline; DigitalCentralDataIngestionJavaLambda/development; DigitalCentralRegistryService/development (latest build 1.0.9004.0) |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Library with code common to Java services related to Digital Central. The source holds auth classes (JWT payload and validator, claims parser, business permission decoder), DynamoDB constants and a DynamoDBProxy with condition helpers, and Dagger modules for AWS, AppConfig, Coral and DynamoDB. Recent commits decode bitmask entries in businessPermissions.

## Layout
```
.crux_dry_run_build  .crux_template.md  .gitignore  AUTOSDE.yaml  Config  README.md
build.gradle.kts  lombok.config  settings.gradle.kts
src/main/java/com/amazon/digitalcentral/commons/
  auth/constants/AuthConstants.java
  auth/model/ DcAuthorizationResult.java  DigitalCentralJwtPayload.java
  auth/validator/ BusinessPermissionDecoder.java  JwtClaimsParser.java  JwtValidator.java
  constants/ DynamoDbAttributes.java  DynamoDbIndices.java
  dagger/ AWSModule.java  AppConfigModule.java  CoralModule.java  DynamoDBModule.java
  pojo/ CompositeKeySortCondition.java  ConditionalExpression.java
  proxy/DynamoDBProxy.java
src/test/java/.../auth/validator/ BusinessPermissionDecoderTest.java  JwtValidatorTest.java  JwtValidatorTestUtil.java
src/test/java/.../proxy/DynamoDBProxyTest.java
src/test/resources/business-permission-golden-vectors.json
```

## Key files
| Path | What it does |
|---|---|
| auth/validator/JwtValidator.java | Validates JWTs |
| auth/validator/JwtClaimsParser.java | Parses JWT claims |
| auth/validator/BusinessPermissionDecoder.java | Decodes businessPermissions entries (bitmask) |
| auth/model/DigitalCentralJwtPayload.java | JWT payload model |
| auth/model/DcAuthorizationResult.java | Authorization result model |
| auth/constants/AuthConstants.java | Auth constants |
| constants/DynamoDbAttributes.java | DynamoDB attribute names |
| constants/DynamoDbIndices.java | DynamoDB index names |
| proxy/DynamoDBProxy.java | DynamoDB access proxy |
| pojo/ConditionalExpression.java | Conditional expression helper |
| pojo/CompositeKeySortCondition.java | Composite key sort condition |
| dagger/CoralModule.java | Dagger module for Coral |
| dagger/DynamoDBModule.java | Dagger module for DynamoDB |
| dagger/AppConfigModule.java | Dagger module for AppConfig |
| src/test/resources/business-permission-golden-vectors.json | Shared golden vectors for permission decoding |
| build.gradle.kts | Gradle build; README requires 100% coverage unless excluded |

_Descriptions come from file names, the README and AGENTS.md; source bodies were not read._

## Dependencies
Config: JDK17, BrazilGradle 8.x, Lombok 1.18.x, DaggerBuildTool 2.52.x, AmazonCoralDaggerSupportBuildTool 2.52.x.
Runtime: NimbusJOSEJWT 9.x, Jackson-annotations 2.x, Slf4j 2.x, Coral (CoralAnnotation, CoralModel, CoralLambdaEndpoint, CoralLambdaEndpointCloudAuthSupport 1.1, CoralMetricsEmfReporter 1.0), AWS SDK v2 (DynamoDb, DynamoDb-Enhanced, SecretsManager, Sns, Sts), AmazonAppConfigJava 2.0, log4j 2.x.
Test: JUnit5, Mockito 5.x, AssertJ 3.x.

## README
# DigitalCentralJavaCommons

* This package is a Java library package using Gradle with the BrazilGradle build system.
* This package contains common code that is used across Java services related to Digital Central.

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
* Changes should be functionally tested before merging.
* This help prevents service outages and catches bugs that unit tests would normally not catch. 
* Ensure that the package that is consuming DigitalCentralJavaCommons performs functional tests before merging changes to this package. 

---
# References
* Gradle User Guide Command-Line Interface (options you can use with `brazil-build`): https://docs.gradle.org/current/userguide/command_line_interface.html
* Gradle User Guide Java Plugin: https://docs.gradle.org/current/userguide/java_plugin.html
* Gradle User Guide Checkstyle Plugin: https://docs.gradle.org/current/userguide/checkstyle_plugin.html
* Gradle User Guide SpotBugs Plugin: http://spotbugs.readthedocs.io/en/latest/gradle.html
* Gradle User Guide JaCoCo Plugin: https://docs.gradle.org/current/userguide/jacoco_plugin.html
* Authoring Gradle Tasks: https://docs.gradle.org/current/userguide/more_about_tasks.html
* BrazilGradle and IDE: [wiki: BrazilGradle]
* Executing tests using JUnit5 Platform: https://junit.org/junit5/docs/current/user-guide/#running-tests-build-gradle and https://docs.gradle.org/4.6/release-notes.html#junit-5-support

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-10-16 | jianyume | 565897ea | Accept only bitmask entries for operations with a bit |
| 2026-10-14 | jianyume | 4b01b4df | Decode bitmask entries in businessPermissions |
| 2026-05-29 | sawdan | 9c82f401 | Remove unused import |
| 2026-05-27 | sawdan | 538dafff | Update parser and validator to use new payload structure |
| 2026-03-27 | aronlin | 841c084e | Remove CloudAuth in CoralModule |
| 2026-03-25 | aronlin | 1a4a6725 | Fix checkstyle issues |
| 2026-03-25 | aronlin | 2798185f | Setup modules for DC capabilities |
| 2026-03-19 | sawdan | cbe99db7 | Implement marketplace level checking strict and fallback |
| 2026-01-08 | jainrain | 5dbd9bd9 | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-11-03 | jainrain | 959fdb2d | feat: add AUTOSDE.yaml file and import DA Code Review AutoSDE rules |
| 2025-08-15 | vibhuvt | 7a2f357d | Added @NonNull annotation from Lombok Library for JWTVerifier |
| 2025-08-12 | vibhuvt | 03174f15 | JWT Validator |
| 2025-08-04 | vibhuvt | f83b027a | Model/Pojos for the DC Auth Library |
| 2025-02-18 | sawdan | 0fe87af8 | Initial setup of the package |
| 2025-02-18 | hub-team | 066f011d | BuilderHub Create populated this content. |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralRegistryService (inferred from version set name) |
| Package | DigitalCentralDataIngestionJavaLambda (inferred from version set name) |
