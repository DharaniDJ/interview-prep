# LaunchAccelerationTaskDefinitions

| Field | Value |
|---|---|
| What it is | Data-only TypeScript library holding the RegionalTaskDefinitionRegistry records (task definitions) for the central Launch Acceleration workflows, plus SIM and task templates |
| Project | Dynamic BRD |
| Language / build | TypeScript (Brazil NpmPrettyMuch 1.10, TypeScript ~5.0.4, husky) |
| Created | 2026-07-23 |
| Last commit | 2026-12-02 (fc694beb) |
| Branches | mainline |
| Owners | Bindle LaunchAccelerationApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary LaunchAccelerationOrchestrationService/development; that is the only consuming version set shown (version number not shown) |
| Pipelines | not shown (consumed by the Orchestration seeder pipeline per the README) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
The package defines no infrastructure. It exports the task definition records for the central LA workflows (Web and IAP subscription, a la carte and related feature workflows) for the seeder to consume. The Orchestration seeder concatenates these records with ReGen and tenant packages and feeds them to one `DynamoDBSyncSeeder` call, because the sync seeder scans the whole table for orphans. The package also feeds the SSO task-selection UI through `TaskGroupDetails` and validates it at build time. The task type registry and its seeder stay in LaunchAccelerationWorkflowCDK.

## Layout
```
.eslintrc.cjs, .gitignore, .prettierignore, .prettierrc, Config, README.md,
package-lock.json, package.json, tsconfig.json
build-tools/   validate-sso-task-groups.js, validate-task-definitions.js
test/          frk-regression-sim.integrity.js
lib/
  index.ts
  data/
    constants.ts, index.ts, types.ts
    taskDefinitions/
      index.ts
      beta/ gamma/ prod/   (one file per workflow, same names in beta and prod; gamma has index.ts and web_subscription.ts)
        borrow_web_alc, bundle_dp, cancel_full_refund_iap, downgrade_web_subscription,
        extend_subscription_iap_apple, free_trial_iap, free_trial_web_subscription,
        gifting_web_alc, grace_period_iap, iap_apple, iap_apple_alacarte, iap_google,
        iap_google_alacarte, multi_currency_web_subscription, pause_and_resume_web_subscription,
        plan_transition_web_subscription, pre_order_web_alc, promotional_offer_iap_apple,
        resubscribe_iap_apple, resubscribe_iap_google, subs_gifting_web_subscription,
        system_pause_web_subscription, ucb_iap_google, upgrade_web_subscription,
        web_alacarte, web_subscription   (.ts)
      (shared, in taskDefinitions/) feature_sim_title.ts and *_task_group_details.ts for
        iap_apple, iap_apple_alacarte, iap_google, iap_google_alacarte, web_alacarte, web_subscription
    templates/   about 90 SIM and task template .txt files
```
Template names include dice_onboarding_template, frkonboarding*_template, dsar_onboarding_template, ejem_sync_template, swa_dma_template, subcx_intake_template, testplanuploadsimtemplate, customBusinessRequirementsTemplate, tax_*, grace_*, pause_*, plan_transition_*, yms_* and others.

## Key files
| Path | What it does |
|---|---|
| lib/index.ts | Package exports: LA_REGIONAL_TASK_DEFINITIONS and the per-stage arrays |
| lib/data/taskDefinitions/index.ts | Combines the per-workflow files into stage to region maps |
| lib/data/taskDefinitions/beta/*.ts, gamma/*.ts, prod/*.ts | Task definition records per workflow and stage |
| lib/data/taskDefinitions/*_task_group_details.ts | TaskGroupDetails maps (group, subgroup, depth, dependencies, required) for the SSO task selection UI |
| lib/data/taskDefinitions/feature_sim_title.ts | SIM title helpers |
| lib/data/templates/*.txt | SIM and task body templates; copied into dist during the build |
| lib/data/types.ts | Re-exports shared types from LaunchAccelerationCommonsCDK |
| lib/data/constants.ts | Constants for the data module |
| build-tools/validate-task-definitions.js | Postbuild check: taskType must match TaskTypeID, and (Partition, TaskID) must be unique |
| build-tools/validate-sso-task-groups.js | SSO task group rules D1_SAME_GROUP, D2_SAME_SUBGROUP, D0_ORPHAN, STAGE_MISMATCH |
| test/frk-regression-sim.integrity.js | The package test script (`npm test`) |
| Config | Brazil config: depends on LaunchAccelerationDataManagementServiceTypescriptModel and LaunchAccelerationCommonsCDK |

## Dependencies
- Brazil: LaunchAccelerationDataManagementServiceTypescriptModel 1.0, LaunchAccelerationCommonsCDK 1.0; build tools NodeJS default, NpmPrettyMuch 1.10
- npm: @amzn/launch-acceleration-commons-cdk 1.0.0, @amzn/launch-acceleration-data-management-service-model ^0.0.1
- Dev: typescript ~5.0.4, eslint ^8.57.0, prettier ^2.8.8, husky ^8.0.0, lint-staged ^15.2.2

## README
# LaunchAccelerationTaskDefinitions

Central Launch Acceleration (LA) task-definition data, published as a standalone
library. Holds the `RegionalTaskDefinitionRegistry` records for the central LA
workflows (Web/IAP Subscription + Alacarte), exported for the seeder pipeline to
consume.

This package is **data only**: it defines no infrastructure and deploys nothing
on its own. It is the LA-central counterpart to `LARegenWorkflowCDK` (which owns
the ReGen records): each workflow's task definitions live in their own importable
package, and the seeder concatenates them.

Scope note: only the `RegionalTaskDefinitionRegistry` data lives here. The
TaskType registry and its seeder remain in `LaunchAccelerationWorkflowCDK`.

## Exports

From the package root (`@amzn/launch-acceleration-task-definitions`):

- `LA_REGIONAL_TASK_DEFINITIONS`: `TaskDefinitionMap` (stage, region, records)
  for the central LA workflows. Excludes ReGen and tenant definitions; the seeder
  concatenates those separately.
- `BETA_REGIONAL_TASK_DEFINITIONS`, `GAMMA_REGIONAL_TASK_DEFINITIONS`,
  `PROD_REGIONAL_TASK_DEFINITIONS`: the raw per-stage arrays.

Shared types (`RegionalTaskDefinitionRegistryRecord`, `TaskDefinitionMap`, etc.)
come from `@amzn/launch-acceleration-commons-cdk` and are re-exported via
`lib/data/types.ts`.

## How the seeder consumes it

The Orchestration seeder builds the full desired set by concatenating this
package with ReGen (and any tenant packages), then feeds it to
`DynamoDBSyncSeeder`:

```ts
items: [
  ...LA_REGIONAL_TASK_DEFINITIONS[stage][region], // this package
  ...REGEN_REGIONAL_TASK_DEFINITIONS[stage][region], // @amzn/la-regen-workflow-cdk
];
```

All sources must go into a single seeder call: the sync seeder does a full-table
orphan scan and would cross-delete rows if they were seeded separately.

## Authoring

Central WorkflowID overlays spread from `LA_DEFAULT_TASKS_BY_ID_*` in
`@amzn/launch-acceleration-commons-cdk` and override only the fields they need.
`TaskDetails` is a structured object (`TaskDetailsPayload`), matching the native
DynamoDB Map wire format.

### SIM folders

Before adding a `simFolderId` to a task definition, the stage's SIM task handler
role must have permission to cut SIMs into that folder (the README lists one IAM role
for beta in account 975050332523 and one for prod in account 654654251425).

Beta definitions should normally cut SIMs to the shared beta folder, so test data
and prod data don't mix. It is exported from `@amzn/launch-acceleration-commons-cdk`
as `BETA_SIM_FOLDER_ID`:

```ts
import { BETA_SIM_FOLDER_ID } from '@amzn/launch-acceleration-commons-cdk';
// ...
      simFolderId: BETA_SIM_FOLDER_ID,
```

You can use one folder for both beta and prod, but it is not recommended. If you
do, grant both roles access to it.

### Plugin tasks

When you add a plugin task, your plugin resource (e.g. its Lambda resource policy)
must allow the stage's plugin task handler role to invoke it (one role per stage, in the same two accounts).

## Build

```
brazil-build release
```

`postbuild` runs `build-tools/validate-task-definitions.js` against the compiled
output, failing the build if any `TaskDetails.taskType` disagrees with its
`TaskTypeID` or if a `(Partition, TaskID)` pair is not unique. It also runs the
SSO task-group checks below (`build-tools/validate-sso-task-groups.js`).

## SSO task selection (`TaskGroupDetails`)

The SSO UI builds its task-selection view from each record's `TaskGroupDetails`.
These come from the shared `*_task_group_details.ts` maps, keyed by `TaskId`.
Whether beta, gamma and prod share one definition depends on whether a stage
file reuses the same map entry and the commons `default.ts` definitions.

```ts

  taskGroupName: TaskGroupName.FRK_ONBOARDING,        // tier 1
  taskGroupRank: TASK_GROUP_ORDER[TaskGroupName.FRK_ONBOARDING],
  taskSubGroupName: TaskSubGroupName.FRK_ONBOARDING,  // tier 2
  depth: 1,                                           // which tier is the toggle
  dependencies: [TaskId.ARD_CREATION],                // prerequisite TaskIDs
  required: false,                                    // always included if true
},
```

- **depth 0**: not a toggle. A `required: false` task is included only when another task depends on it.
- **depth 1**: every task in the `taskGroupName` is one toggle.
- **depth 2**: every task in the `taskGroupName` + `taskSubGroupName` is one toggle.
- **depth 3**: the individual task is its own toggle. Not validated.

`required: true` at **any** depth means the task is always added to the launch,
even if its toggle is off or the client explicitly deselects it. Use it only for
tasks every launch must run. At depth 1 the UI does not reflect this: the group
toggle can show off while its required task is still submitted. At depth 2, a
subgroup made up entirely of required tasks is shown as checked and disabled.

`dependencies` must be selected before a toggle can be enabled. They are
resolved within the same `Partition`.

**Build-time rules** (`build-tools/validate-sso-task-groups.js`). These
apply to any record with `depth` and `dependencies`, in every stage. A violation
fails the build. Dependencies on depth-0 tasks are always allowed.

| Rule | Fails when |
| --- | --- |
| `D1_SAME_GROUP` | A depth-1 task depends on a depth >= 1 task in its own group |
| `D2_SAME_SUBGROUP` | A depth-2 task depends on a depth >= 1 task in its own group + subgroup |
| `D0_ORPHAN` | A depth-0, non-required task is not a dependency of any task |
| `STAGE_MISMATCH` | Any of `taskGroupName`, `taskGroupRank`, `taskSubGroupName`, `depth`, `dependencies` (order-insensitive) or `required` differs across stages for the same `Partition` + `TaskID` |

A dependency with no record in the same Partition is ignored. To run the checks
without a full build: `node build-tools/validate-task-definitions.js` (needs a current `dist/`).

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-12-02 | adirp | fc694beb | Register EJEM Sync SIM for IAP Apple and IAP Google workflows |
| 2026-11-27 | kaztahsi | a2ff73f6 | Updating DSPM SIM template to contain plugin inputs for migration |
| 2026-11-19 | nvchinta | 512598de | feat(taskdefs): add plan transition Subs and YMS SIM tasks and templates |
| 2026-11-19 | kaztahsi | b10472bc | Add SSO task group validator and README authoring guidance |
| 2026-11-18 | nvchinta | 3c9a74fe | feat(taskdefs): add multi currency to-do and SIM tasks with DOX and Subs SIM templates |
| 2026-11-16 | kaztahsi | fa2e5f06 | Remove same-subgroup dependencies from DSPM and Pause tasks |
| 2026-11-16 | kaztahsi | 3f435a5d | Declare prior test plan ids as UAT plugin inputs |
| 2026-11-16 | deloke | 88ee1f2a | Remove same-group dependency and required flag from FRK Gamma E2E Regression SIM group details |
| 2026-11-16 | deloke | 8166ea93 | Remove same-group dependency and required flag from FRK Gamma E2E Regression SIM group details |
| 2026-11-12 | nvchinta | 147f9791 | feat(feature-hub): Move feature workflow task definitions to FeatureHub partitions |
| 2026-11-11 | nvchinta | 0649b96a | feat(feature-hub): copy feature workflow task definitions to FeatureHub partitions |
| 2026-11-10 | rushinal | 78e3d613 | Add multi currency feature workflow |
| 2026-11-10 | jianyume | 925f4e5b | Show subscription-only fields in the Commerce System Validation SIMs only for subscription and bundl |
| 2026-11-05 | nvchinta | 9cbc935c | fix(approval): use approvalstage template 1104482 for beta Legal Review approval |
| 2026-11-05 | nvchinta | 31787f80 | feat(sim): Add [Feature][<name>] prefix and feature line to feature workflow SIMs |
| 2026-11-04 | rushinal | 9fb3c4fa | Add plan transition feature workflow |
| 2026-11-03 | vibhuvt | 232b1cb1 | Revert UberCart EDH Config, Catalog Service, and Cart Onboarding tasks from AUTO_CR back to SIM |
| 2026-11-03 | jainrain | c0c2951b | Route production bundle plugins to Combo production |
| 2026-11-02 | saichinu | 96dbdd2f | feat(taskdefs): Automate ALC Gifting accounting with ReGen and FRK plugins |
| 2026-11-02 | rushinal | 864b8a3d | Add downgrade feature workflow |

## Links found
| Kind | ID or name |
|---|---|
| Package | LaunchAccelerationCommonsCDK |
| Package | LaunchAccelerationDataManagementServiceTypescriptModel |
| Package | LaunchAccelerationWorkflowCDK |
| Package | LARegenWorkflowCDK |
