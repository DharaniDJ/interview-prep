# LaunchAccelerationDataManagementServiceTypescriptModel

| Field | Value |
|---|---|
| What it is | Generated TypeScript client model (npm @amzn/launch-acceleration-data-management-service-model) for LADMS |
| Project | Dynamic BRD |
| Language / build | Smithy TypeScript codegen via HappyTrails (SmithyTrails 3.0, JDK17, NpmPrettyMuch 1.10, NodeJS 24.x) |
| Created | 2024-06-17 |
| Last commit | 2026-10-07 (1a3c2662) |
| Branches | mainline |
| Owners | Bindle LaunchAccelerationApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary LaunchAccelerationApplication/development (1.0.3868.0 from mainline 1a3c2662). 6 consuming: DigitalCentralFeatureHubWebsite/development, DigitalCentralGenAIAssistant/development, LaunchAccelerationApplication/development, LaunchAccelerationDataManagement/development, LaunchAccelerationOrchestrationService/development, LaunchAccelerationWorkflow/development |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
The package generates the TypeScript model from the Smithy model in LaunchAccelerationDataManagementServiceModel. The TypeScript packages in the same projects consume it as the npm client. A commit message says it injects launchInputExceptionScope.ts into the generated package and exports the scoped cloneability APIs.

## Layout
```
.
  .crux_dry_run_build  .gitignore  AUTOSDE.yaml  Config  README.md  build.xml  smithy-build.json
```

## Key files
| Path | What it does |
|---|---|
| Config | HappyTrails build; depends on LaunchAccelerationDataManagementServiceModel 1.0 as a build tool |
| smithy-build.json | Smithy projection that runs the TypeScript codegen |
| build.xml | Ant build steps (contents not read) |
| README.md | Notes on the npm package name and its source model |
| AUTOSDE.yaml | AutoSDE rule config |

## Dependencies
Build tools: JDK17, SmithyTrails 3.0, smithy-cli 1.x, LaunchAccelerationDataManagementServiceModel 1.0, smithy-typescript-codegen 0.19.x, smithy-aws-typescript-codegen 0.19.x, NpmPrettyMuch 1.10, NodeJS 24.x. No runtime dependencies.

## README
### Notes

`LaunchAccelerationDataManagementServiceTypescriptModel`: `@amzn/launch-acceleration-data-management-service-model`

This package is the TypeScript model for LaunchAccelerationDataManagementService [package LaunchAccelerationDataManagementService, file ]. This model will be used in the LaunchAccelerationApplicationWebsite [package LaunchAccelerationApplicationWebsite, file ].

Here's the original Smithy model: LaunchAccelerationDataManagementServiceModel [package LaunchAccelerationDataManagementServiceModel].

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-10-07 | deloke | 1a3c2662 | Export the scoped cloneability APIs from the TypeScript model |
| 2026-07-28 | siyizhan | f91b96a9 | chore: add .crux_dry_run_build with AUTOBUILD |
| 2026-06-09 | jianyume | 090caf15 | Inject launchInputExceptionScope.ts into generated TypeScript package |
| 2026-06-08 | deloke | 51689def | Fix LaunchInputMetadata for TypeScript packages |
| 2026-06-01 | nitsekar | 721cd5d7 | Updating the NpmPrettyMuch and NodeJS versions based on GK guidance |
| 2026-01-08 | jainrain | 59285cd0 | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-11-13 | jainrain | 2798ea8b | feat: Add AUTOSDE.yaml for draft-stage code analysis |
| 2024-06-27 | nigamshr | 8e6af888 | Adding strict mode flag to enable required smithy trait |
| 2024-06-17 | nitsekar | b8455d09 | Creating the typescript model for the LA data management service, to be used in the LA application |
| 2024-06-17 | hub-team | de82160c | BuilderHub Create populated this content. |

## Links found
| Kind | ID or name |
|---|---|
| Package | LaunchAccelerationDataManagementService |
| Package | LaunchAccelerationDataManagementServiceModel |
| Package | LaunchAccelerationApplicationWebsite |
