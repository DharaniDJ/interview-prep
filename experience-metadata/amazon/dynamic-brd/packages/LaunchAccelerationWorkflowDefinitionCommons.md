# LaunchAccelerationWorkflowDefinitionCommons

| Field | Value |
|---|---|
| What it is | Shared ORCA PDL node library for the LaunchAcceleration workflows |
| Project | Dynamic BRD |
| Language / build | Java 17 library holding .pdl files (Brazil Gradle 8.x, OrcaDevelopmentKit 1.3) |
| Created | 2026-06-09 |
| Last commit | 2026-12-01 (f7c5ba2d) |
| Branches | mainline |
| Owners | Bindle LaunchAccelerationOrchestrationService; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary LaunchAccelerationOrchestrationService/development (1.0.266.0). 1 consuming: LaunchAccelerationOrchestrationService/development |
| Pipelines | not shown |
| Depth | 1 |
| Found from | LaunchAccelerationFeatureWorkflowDefinitions |

## Purpose
The package is the shared PDL library that feature DAG packages such as LaunchAccelerationFeatureWorkflowDefinitions build on. It holds one PDL file per reusable process node (accounting UAT, DICE, DOX, FRK, SIM onboarding nodes, legal review, approvals and input captures) and a few shared definitions. The README explains how a consumer adds the package to its Config and extracts the shared PDL files in build.gradle.kts. It also ships two authoring skills under .claude/skills.

## Layout
```
.
  .claude/skills/orca-pdl-from-doc/SKILL.md
  .claude/skills/orca-task-defs-from-doc/SKILL.md
  .crux_dry_run_build  .gitignore  Config  README.md  build.gradle.kts  settings.gradle.kts
src/main/java/com/amazon/orca/definitions/common/
  Entities.pdl  InvokeLADMS.pdl  InvokeStepFunction.pdl
src/main/java/com/amazon/orca/definitions/common/nodes/
  one .pdl file per node, from AccountingIntakeInput.pdl to YourOrders.pdl
```

## Key files
| Path | What it does |
|---|---|
| src/main/java/com/amazon/orca/definitions/common/Entities.pdl | Shared entity definitions |
| .../common/InvokeLADMS.pdl | Invoke the data management service (LADMS) from a workflow |
| .../common/InvokeStepFunction.pdl | Invoke a Step Function |
| .../common/nodes/UpdateWorkflowExecution.pdl | Terminal node that updates the workflow execution |
| .../common/nodes/BrdIntake.pdl | BRD intake node |
| .../common/nodes/CustomBusinessRequirements.pdl | Custom business requirements node |
| .../common/nodes/LegalReviewPoc.pdl, LegalReviewApproval.pdl | Legal review nodes |
| .../common/nodes/AccountingUat*.pdl | Accounting UAT nodes (plan creation, upload, approval, execution, report) |
| .../common/nodes/DiceDevo.pdl, DiceProd.pdl, DiceProdApproval.pdl | DiCE nodes |
| .../common/nodes/DoxDevo.pdl, DoxProd.pdl | DOX nodes |
| .../common/nodes/FrkConfigDeploy*.pdl, FrkJournalLineMapping*.pdl | FRK config and journal mapping nodes |
| .../common/nodes/PlanTransitionSubsSim.pdl, PlanTransitionYmsSim.pdl | Plan transition SIM nodes |
| .../common/nodes/SubsMultiCurrencySim.pdl, MultiCurrencyWeblabInput.pdl | Multi currency nodes |
| .../common/nodes/ExternalRefundInput.pdl | External refund input node |
| .../common/nodes/CustomerFacingDisplayNameInput.pdl | Display name input node |
| .claude/skills/orca-pdl-from-doc/SKILL.md | Skill: turn a tenant requirements doc into PDL files |
| .claude/skills/orca-task-defs-from-doc/SKILL.md | Skill: turn the same doc into a TypeScript task definition overlay file |
| README.md | Integration steps for consumer packages |

## Dependencies
Build tools: JDK17, BrazilGradle 8.x, BrazilGradleJavaPresets 8.x, OrcaDevelopmentKit 1.3, OrcaDefinitionDeployerLocal 1.0.
Dependencies: OrcaTestLibProvider 2.0. Test: junit 6.x, OrcaTestLibUberJar 2.0, OrcaDefinitionDeployerLocal 1.0.

## README
# What?

This package is the LaunchAccelerationWorkflow PDL library package using ORCA.

# Intgeration
To use the shared PDL in this library, please do:
1. Add `LaunchAccelerationWorkflowDefinitionCommons = 1.0;` in Config in your consumer package:
```
    build-tools = {
        1.0 = {
            JDK17 = 1.0;
            BrazilGradle = 7.x;
            BrazilGradleJavaPresets = 7.x;
            OrcaDevelopmentKit = 1.2;
            OrcaDefinitionDeployerLocal = 1.0;
            
            LaunchAccelerationWorkflowDefinitionCommons = 1.0;
        };
    };
```
2. Add the following script in build.gradle.kts
```
// Pull shared PDLs from LaunchAccelerationWorkflowDefinitionCommons into the dev-kit's source set.
// The commons JAR ships PDL files at com/amazon/orca/definitions/common/*.pdl;
// extractCommonsPdl stages them so processPdlResources (dev-kit input) and the main JAR include them.
val commonsPdl = configurations.create("commonsPdl") { isTransitive = false }
dependencies {
    brazilGradle.tool("LaunchAccelerationWorkflowDefinitionCommons").forEach {
        commonsPdl(it)
    }
}

val commonsPdlStagingDir = file("build/commons-pdl")
val extractCommonsPdl = tasks.register<Copy>("extractCommonsPdl") {
    from(commonsPdl.map { zipTree(it) }) {
        include("com/amazon/orca/definitions/common/**/*.pdl")
    }
    into(commonsPdlStagingDir)
}

tasks.named<Copy>("processPdlResources") {
    dependsOn(extractCommonsPdl)
    from(commonsPdlStagingDir)
}

tasks.named<Jar>("jar") {
    dependsOn(extractCommonsPdl)
    from(commonsPdlStagingDir)
}

// Tests walk build/commons-pdl/ to load shared PDL sources at runtime.
tasks.withType<Test>().configureEach {
    dependsOn(extractCommonsPdl)
}
```

# Skills (Claude Code)

This package ships authoring skills under `.claude/skills/`. They're versioned here so the team has a single source of truth, but Claude Code only auto-discovers skills from the workspace root or `~/.claude/skills/`. To use them, symlink once:

```
ln -s "$(brazil ws show --root)/src/LaunchAccelerationWorkflowDefinitionCommons/.claude/skills/orca-pdl-from-doc" \
      ~/.claude/skills/orca-pdl-from-doc
```

Or, to scope the skill to this workspace only:

```
mkdir -p "$(brazil ws show --root)/.claude/skills"
ln -s "$(brazil ws show --root)/src/LaunchAccelerationWorkflowDefinitionCommons/.claude/skills/orca-pdl-from-doc" \
      "$(brazil ws show --root)/.claude/skills/orca-pdl-from-doc"
```

Available skills:

- **`orca-pdl-from-doc`** — translates a tenant requirements doc (Quip / [wiki page] wiki / local markdown) into PDL files (`dag/<Name>.pdl` + one `nodes/<NodeName>.pdl` per declared node) under a target tenant package. Invoke with `--package <name> --doc <url-or-path>`.
- **`orca-task-defs-from-doc`** — translates the same tenant doc into a TypeScript **overlay file** (`RegionalTaskDefinitionRegistryRecord[]`) under the tenant's TaskDefinition CDK package, honoring the LA Task Definition federation model: classifies each DAG TaskID as `INHERIT` (LA default → no record emitted), `OVERRIDE` (spread + override the changed fields only), or `NET_NEW` (full record, TaskID kept as-is ≤16 chars). Maps net-new tasks to one of SIM / PLUGIN / APPROVAL / EVENT_WATCHER / AUTOCR and asks the tenant to fill in any missing fields. Run **after** `orca-pdl-from-doc`. Invoke with `--package <task-def-pkg> --workflow-package <workflow-pkg> --workflow-id <WorkflowID> --dag <DagName> --doc <url-or-path>`.

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-12-01 | gsvram | f7c5ba2d | feat(nodes): Add AccountingUatOnboardingCreation process node |
| 2026-12-01 | kaztahsi | 62726da0 | Fix orca-pdl-from-doc sink example after the DspmProdOnboarding swap |
| 2026-11-27 | kaztahsi | 97959af4 | Update orca-pdl-from-doc sink example for the WebSubscription DSPM change |
| 2026-11-19 | aronlin | d955c18c | Move UpxOnboarding, PssOnboarding and XtcMapUpdate to the commons package |
| 2026-11-19 | nvchinta | 7bb25bd0 | feat(nodes): add plan transition Subs and YMS SIM ORCA process nodes |
| 2026-11-17 | nvchinta | 4e406bb6 | feat(nodes): add multi currency to-do and SIM ORCA process nodes |
| 2026-11-03 | nitsekar | 76ea299c | Add DFS Prod Onboarding and Flare OTC Config nodes to the commons package |
| 2026-11-01 | pkhushii | 5d9099d9 | feat(nodes): Add the shared FlareOtcConfig node |
| 2026-10-29 | nitsekar | 09082608 | Moving the following tasks to commons, as they will be used by TVOD: DES Devo, DFS Devo, Frost Intake, XTC, YO |
| 2026-10-28 | saichinu | 2cc22978 | feat(nodes): Add DBS and DAO onboarding SIM nodes |
| 2026-10-26 | nvchinta | 55c40849 | feat(legal): add LegalReviewPoc and LegalReviewApproval ORCA process nodes |
| 2026-10-26 | nvchinta | bd576f5c | feat(es3): add Es3Onboarding ORCA process node for ES3 Apple SIM |
| 2026-10-26 | xmogsys | 72b8c3c8 | [XMOG] Upgrade JUnit to 6.x |
| 2026-10-26 | aronlin | dae31adf | feat(dsar): add customer facing display name input node |
| 2026-10-22 | nvchinta | 1d6bcd74 | feat(nodes): Add External Refund input capture node |
| 2026-10-22 | siyizhan | 1569b55c | feat(nodes): Add System Initiated Pause Subs SIM node |
| 2026-10-21 | rushinal | 216aca6d | Add full refund on cancellation feature |
| 2026-10-20 | nvchinta | 3b27f832 | feat(nodes): Add DPORS onboarding SIM node |
| 2026-10-20 | saichinu | 705194c2 | feat(nodes): Move ALC accounting and FRK nodes to commons |
| 2026-10-13 | rushinal | 3d6138ef | Add Tax UAT steps for free trial and gifting 1P subs workflows |

## Links found
| Kind | ID or name |
|---|---|
| Package | LaunchAccelerationFeatureWorkflowDefinitions |
