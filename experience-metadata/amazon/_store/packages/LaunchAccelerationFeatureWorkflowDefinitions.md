# LaunchAccelerationFeatureWorkflowDefinitions

| Field | Value |
|---|---|
| What it is | ORCA workflow definitions (PDL DAGs) for Launch Acceleration feature workflows, with unit tests |
| Project | Dynamic BRD |
| Language / build | Java 17 (Brazil Gradle 8.x, OrcaDevelopmentKit 1.3) with .pdl workflow sources |
| Created | 2026-08-26 |
| Last commit | 2026-11-19 (90b157a2) |
| Branches | mainline |
| Owners | Bindle LaunchAccelerationOrchestrationService; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary LaunchAccelerationOrchestrationService/development (1.0.396.0 from mainline 90b157a2); 1 consuming: LaunchAccelerationOrchestrationService/development |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
The package holds the PDL workflow definition source files for the Launch Acceleration feature workflows, plus unit tests. It gives build-time validation and compilation of the definitions that ORCA supports. The Definition Deployer App reads the definitions, and a CDK pipeline deploys them to ORCA. Each DAG has a matching DagTest.

## Layout
```
.
  .crux_dry_run_build  .gitignore  Config  README.md  build.gradle.kts  settings.gradle.kts
src/main/java/com/amazon/orca/definitions/dag/
  BorrowWebAlc  CancelFullRefundIap  DowngradeWebSubscription  ExtendSubscriptionIapApple
  FreeTrialIap  FreeTrialWebSubscription  GiftingWebAlc  GracePeriodIap  MultiCurrencyWebSubscription
  PauseAndResumeWebSubscription  PlanTransitionWebSubscription  PreOrderWebAlc  PromotionalOfferIapApple
  ResubscribeIapApple  ResubscribeIapGoogle  SubsGiftingWebSubscription  SystemPauseWebSubscription
  UcbIapGoogle  UpgradeWebSubscription   (each a .pdl file)
src/test/java/com/amazon/orca/definitions/
  constants/  NodeNameConstants.java  TestConstants.java
  dag/        <Name>DagTest.java for each DAG above, plus OrcaWorkflowBaseTest.java
  local/deployer/  LocalDeployerBootstrapper.java
```

## Key files
| Path | What it does |
|---|---|
| src/main/java/com/amazon/orca/definitions/dag/PlanTransitionWebSubscription.pdl | Plan transition web subscription DAG (commit wires plan transition Subs and YMS SIMs) |
| .../dag/MultiCurrencyWebSubscription.pdl | Multi currency web subscription DAG (commit wires to-do cards and SIMs) |
| .../dag/CancelFullRefundIap.pdl | Cancel full refund IAP DAG (commit moves legal review here) |
| .../dag/PromotionalOfferIapApple.pdl | Promotional offer IAP Apple DAG |
| .../dag/ExtendSubscriptionIapApple.pdl | Extend subscription IAP Apple DAG |
| .../dag/ResubscribeIapApple.pdl, ResubscribeIapGoogle.pdl | Resubscribe DAGs |
| .../dag/UcbIapGoogle.pdl | UCB IAP Google DAG |
| .../dag/FreeTrialIap.pdl, FreeTrialWebSubscription.pdl | Free trial DAGs |
| .../dag/GracePeriodIap.pdl | Grace period IAP DAG |
| .../dag/GiftingWebAlc.pdl, SubsGiftingWebSubscription.pdl | Gifting DAGs |
| .../dag/BorrowWebAlc.pdl, PreOrderWebAlc.pdl | ALC web DAGs |
| .../dag/UpgradeWebSubscription.pdl, DowngradeWebSubscription.pdl | Upgrade and downgrade DAGs |
| .../dag/PauseAndResumeWebSubscription.pdl, SystemPauseWebSubscription.pdl | Pause and resume DAGs |
| src/test/.../dag/OrcaWorkflowBaseTest.java | Base class for DAG tests |
| src/test/.../constants/NodeNameConstants.java | Node name constants for tests |
| src/test/.../constants/TestConstants.java | Test constants |
| src/test/.../local/deployer/LocalDeployerBootstrapper.java | Local deployer bootstrap |
| Config | Brazil build config |

## Dependencies
Build tools: JDK17, BrazilGradle 8.x, BrazilGradleJavaPresets 8.x, OrcaDevelopmentKit 1.3, OrcaDefinitionDeployerLocal 1.0, LaunchAccelerationWorkflowDefinitionCommons 1.0.
Dependencies: OrcaTestLibProvider 2.0.
Test: JUnit5 5.x, OrcaTestLibUberJar 2.0, OrcaDefinitionDeployerLocal 1.0, LaunchAccelerationDataManagementServiceModel 1.0.

## README
# What?
This is the pkg for implementing the workflow definitions source file and corresponding unit tests, which provides the build-time validation and compilation of for all definitions supported in ORCA.
The definition source files can be read from Definition Deployer App and deployed to ORCA via your CDK pipeline.

# How to write Unit test
* Run brazil-build setupOrcaTestLib to set up the unit test framework.
  Once it is done, check if you have the required jar file in the following folder: build/private/OrcaTestLibImplUberJar/OrcaTestLibImpl-1.0-all.jar
* Initialize unit test framework:
```
@BeforeAll
    public static void setup() {
        final OrcaTestProvider orcaTestProvider = OrcaUnitTestProvider
                .builder()
                .withStack(Stack.US_WEST_2_BETA)
                .withClientId(CLIENT_ID)
                .build();
        orcaTest = orcaTestProvider.getOrcaTest();
        orcaControlPlane = orcaTestProvider.getOrcaControlPlane();
    }
```

* Register Definitions
```
 //Register PDL definitions from a specific location
  RegisterPdlDefinitionUtil
                .registerPdlDefinitionsFromPath(
                        CLIENT_ID, PDL_WORKFLOW_PATH, PDL_WORKFLOW_NAME, this.orcaControlPlane, new HashMap<>());
                        
 //Register single graph definition
  RegisterGraphDefinitionUtil
                .registerGraphDefinitionFromPath(CLIENT_ID, HERD_GRAPH_PATH, this.orcaControlPlane);
 
```

* Mock Responses
```
 final Map<String, byte[]> initialExecutionData = new HashMap<>();
        initialExecutionData.put("x", ION_SYSTEM.newLoader().load("1").getBytes());
        initialExecutionData.put("y", ION_SYSTEM.newLoader().load("2").getBytes());
 
        final StartExecutionAsyncRequest startExecutionAsyncRequest = StartExecutionAsyncRequest
                .builder()
                .executionIdentifier(ExecutionIdentifier.builder()
                        .workflowName(HERD_GRAPH_NAME)
                        .objectId(UUID.randomUUID().toString())
                        .clientId(CLIENT_ID)
                        .build())
                .initialExecutionData(initialExecutionData)
                .build();
 
        final StartExecutionAsyncResponse startExecutionAsyncResponse = this.orcaTest
                .startExecutionAsync(startExecutionAsyncRequest);
 
        final ProcessExecutionWithMockRequest processExecutionWithMockRequest = ProcessExecutionWithMockRequest
                .builder()
                .executionIdentifier(startExecutionAsyncResponse.getExecutionIdentifier())
                .build();
        final ProcessExecutionResponse response = this.orcaTest.processExecution(processExecutionWithMockRequest);
```

# References
* [wiki: Orchestration / ORCA / DeveloperGuide / DeveloperTools / DevelopmentKit]
* [wiki: Orchestration / ORCA / DeveloperGuide / DeveloperTools / TestFramework / UnitTest]
* [wiki: Orchestration / ORCA / OnboardViaBuilderHub]

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-11-19 | nvchinta | 90b157a2 | feat(dag): wire plan transition Subs and YMS SIMs into the PlanTransitionWebSubscription DAG |
| 2026-11-18 | nvchinta | 34ff0bfe | feat(dag): wire multi currency to-do cards and SIMs into the MultiCurrencyWebSubscription DAG |
| 2026-11-10 | rushinal | 75aafd8e | Add multi currency feature workflow |
| 2026-11-04 | rushinal | 74ee4057 | Add plan transition feature workflow |
| 2026-11-03 | rushinal | 054584a9 | Update dependencies for IAP and ALC feature workflows |
| 2026-11-03 | rushinal | 10b93299 | Update dependencies for web subs feature workflows |
| 2026-11-02 | saichinu | 365de59b | feat(dag): Automate ALC Gifting accounting with ReGen and FRK plugins |
| 2026-11-02 | rushinal | c21186c1 | Add downgrade feature workflow |
| 2026-11-02 | rushinal | 6dfb2941 | Add Upgrade feature workflow |
| 2026-10-29 | rushinal | 3d698140 | Change commerce validation devo dependencies |
| 2026-10-28 | saichinu | 09b52344 | feat(dag): Switch Subs Gifting accounting to manual |
| 2026-10-28 | saichinu | 7cccdedd | feat(dag): Add ALC Borrow web ALC workflow |
| 2026-10-27 | nvchinta | 08d3bdea | feat(legal): move legal review from promo offer to cancel full refund DAG |
| 2026-10-27 | rushinal | 8c0c6296 | Add R4A nodes to resubscribe, ucb, promotional offer and extend IAP feature workflows |
| 2026-10-27 | rushinal | 19354b8a | Add R4A nodes to grace period, free trial and cancel IAP feature workflows |
| 2026-10-27 | rushinal | 7e150521 | Add R4A nodes to 1P web subs feature workflows |
| 2026-10-27 | nvchinta | e3d0a44c | feat(legal): wire legal review POC and approval into promo and subs-extension IAP Apple DAGs |
| 2026-10-26 | siyizhan | 73639e27 | feat(dag): Switch System Initiated Pause accounting to manual |
| 2026-10-26 | siyizhan | 2c15d191 | feat(dag): Switch Pause and Resume accounting UAT to manual |
| 2026-10-26 | nvchinta | 57bb6395 | feat(es3): wire ServiceProviderIdInput and Es3Onboarding into promo and subs-extension IAP Apple DAGs |

## Links found
| Kind | ID or name |
|---|---|
| Package | LaunchAccelerationWorkflowDefinitionCommons |
| Package | LaunchAccelerationDataManagementServiceModel |
