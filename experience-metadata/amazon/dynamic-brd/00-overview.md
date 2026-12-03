# Dynamic BRD: overview

Project: LA BRD dynamic rendering and Feature Hub Dynamic Feature Configuration.
Written 2026-12-02. Sources are listed in section 16. "Verified in code" means I read the file on the commit named in `01-flows.md`. "Prep doc" means `interview-prep/dynamic-brd.md` (v4, 2026-11-04). "Inferred" means I did not read it and am reasoning from other facts.

## Header

| Field | Value |
|---|---|
| Company / org / team | Amazon, Digital Acceleration org, Digital Central team (the user says "DigitalCentral / LaunchAcceleration / ClientX team", session 2026-11-04) |
| Product | Digital Central. Two apps use the shared form engine: Launch Acceleration (LA, new digital business launches) and Feature Hub (add one feature to a business that is already live) |
| The user's role | nvchinta (Dharani Chinta), SDE. Wrote the Feature Hub LLD (reviewed 2026-07-09, signoffs rushinal and jinzhaof). Built the ACS-backed provider (CR-291558800), the ACS version read at workflow start (CR-293542477), feature workflow routing (CR-302302351), the Feature Hub configuration page, lock, edit and confirm flow (CR-304082981 to CR-306169716, CR-307160550, CR-311552258), shared-engine additions (CR-313155363, CR-317419728, CR-317425401), the ANY country change (CR-318864182, CR-319209174), and authored the ACS BRD records from feature owners' details (user, 2026-11-04). Evidence: 23 merged CRs by nvchinta in the store (see section 13). Did NOT build: LA dynamic BRD (Daniel Saw, Hankai Xing), the shared form engine (Kyle Short), clone replicator (Deepika), confirm hook and review step (Rainy), form seeding and review rendering (Siyi), approved-version registry (Sai) |
| Main authors | sawdan (LA LLD and LA website), hankaizy (LA backend provider; deploy-time ORCA context), khshort (Core Components 2.0 dynamic-form), saichinu (approved-version registry, version slot), siyizhan (ACS props mapping, seeding), dbalam (GetPageComponents facade in Feature Hub, clone replicator), vibhuvt (D+P Bundle onboarding, IAD fix), rushinal (post-launch feature adoption design), nvchinta (Feature Hub Dynamic Feature Configuration). Aliases for Rainy Jain and Felipe Diaz: not found in the files I read |
| Dates | GetPageComponents first version May-Jun 2025 (prep doc). LA BRD LLD reviewed 2025-11-14 and 2025-11-24. First LA prod calls 2025-12-02 to 12-03. Feature Hub LLD reviewed 2026-07-09. Feature Hub code 2026-06-16 to 2026-11-03 (prep doc), with later changes to 2026-11-18 (memory history). Shared engine 2026-08-28 to 2026-09-23. Feature Hub prod stage deployed 2026-11-20 (memory history 2026-11-20, CR-322592380; not re-checked in code) |
| Status | LA BRD (`brd-inputs`): running in prod (about 499K GetPageComponents calls Dec 2025 to Nov 3 2026, all pages). Feature Hub: running in beta since Sep 2026. Prod: the Feature Hub pipeline got a Prod stage on 2026-11-20 (memory history). The prod ACS snapshot `AcsFeatureBrdConfig-9` (2026-11-18) lists 23 feature/product-type BRD configs, up from 1 on 2026-11-04 (prep doc). Whether the weblab is dialed up in prod: not found |
| Packages | LaunchAccelerationDataManagementService (LADMS), LaunchAccelerationDataManagementServiceModel, LaunchAccelerationDataManagementServiceTypescriptModel, LaunchAccelerationLambdaCommons, LaunchAccelerationApplicationCoreComponents (branch 2.0), LaunchAccelerationApplicationCoreCommons, LaunchAccelerationApplicationCoreFacades, LaunchAccelerationApplicationWebsite (branches mainline, mainline-2.0, 2.1), DigitalCentralFeatureHubWebsite, DigitalCentralAppCoreComponents, DigitalCentralAppCoreFacades, DigitalCentralAppCoreCommons, ACSFeatureBrdConfigOfflineClient (+Wrapper, JavaClientBeta), ACSFeatureRegistryConfigOfflineClient (+Wrapper), LaunchAccelerationFeatureWorkflowDefinitions, LaunchAccelerationWorkflowDefinitionCommons, LaunchAccelerationTaskDefinitions, LaunchAccelerationCommonsCDK, LaunchAccelerationDataManagementCDK |
| Pipelines | LaunchAccelerationDataManagement 6478955; LaunchAccelerationWorkflow 6423187; LaunchAccelerationApplication 6603829; DigitalCentralFeatureHubWebsite 9577426 |
| Stages and AWS accounts | LADMS: beta 046471611638 (us-west-2), gamma 424117214711, prod 249159673624 (us-east-1). Workflow: beta 975050332523, gamma 992382503078, prod 654654251425 (holds WorkflowExecutionDetails and TaskExecutionDetails). LaunchAccelerationApplication prod 381492224122. Feature Hub website: beta 882611632480 (memory history 2026-10-29), prod 391924457028 (memory history 2026-11-16, us-east-1) |

## 1 What it is

Dynamic BRD means the business requirements form is not hard-coded in React. A backend API, GetPageComponents, returns a list of UI components. The browser turns that list into a form and saves the answers under keys named in the list.

There are two uses of the same engine. The LA BRD (pageId `brd-inputs`) draws the new-business launch form from JSON files inside the LADMS JAR plus compliance fields from another API. The Feature Hub BRD (pageId equals a feature id such as `free_trial`) draws a per-feature form from Amazon Config Store (ACS) records.

A version pointer in ACS says which form version a feature uses today. At workflow start the version is written into the workflow execution record, so a launch keeps the form it started with. After a client submits, the form is locked. Edit clones the launch to a draft version and re-runs the workflow when the client confirms.

## 2 Problem and goals

| | Before | After |
|---|---|---|
| LA BRD | React code per field; a field change needs a deploy | Backend list of components (JSON in the LADMS JAR); one renderer. Still a deploy for a change, because the JSON is in the JAR |
| Feature Hub BRD | No page. Feature Hub showed read-only summaries; about 28 features were planned (LLD) | One page for any feature. A new feature needs ACS records, not UI code |
| Versioning | None | Version pointer in ACS; version snapshot in the workflow record; clone-to-draft on edit |

Goals stated in the Feature Hub LLD (Quip doc PZgUAK3yi2oE): render without a hand-built form per feature; drive from ACS without frontend changes; keep submitted launches stable while config changes; target under 1.5 seconds on a cache miss; edit starts a new ORCA run.

## 3 Users and use cases

| User | Use case |
|---|---|
| Business team member | Fills the BRD to launch a new digital business (LA) or to add a feature to a live business (Feature Hub). Saves, reviews, confirms, edits after submit |
| Feature owner | Tells the team what the form needs; the user wrote the ACS records from those details |
| Digital Central engineer | Adds a feature by adding ACS records and an ORCA workflow, adds a control by changing the engine |
| ORCA workflow | Waits at BrdIntake until the client confirms |

## 4 Architecture

| Component | Package | Language | Job |
|---|---|---|---|
| ACS FeatureBrdConfig, FeatureRegistryConfig | ACSFeatureBrdConfigOfflineClient, ACSFeatureRegistryConfigOfflineClient (+ Wrapper packages) | Config data (JSON snapshot) | Stores forms and the version pointer; published by ACS automation (`acsuser` commits) |
| LADMS Lambda | LaunchAccelerationDataManagementService | Java 17, Coral, Dagger | GetPageComponents, CreateLaunchInput, UpdateLaunchInput, SubmitLaunchInput, CloneLaunchInput, GetFeatureDetail |
| Wire model | LaunchAccelerationDataManagementServiceModel (+ TypescriptModel) | Smithy | `UIComponent`, `GetPageComponentsRequest/Response` |
| ORCA start and restart | LaunchAccelerationLambdaCommons | Java | `OrcaWorkflowService.startWorkflow`, `FeatureRegistryConfigReader`, `ApprovedVersionConfig` |
| Data fetch layer | LaunchAccelerationApplicationCoreFacades | TypeScript | `getPageComponents` facade, `useGetPageComponents`, `ComponentConfigProvider` |
| Shared form engine | LaunchAccelerationApplicationCoreComponents (branch 2.0) | TypeScript, React, react-hook-form | `buildDynamicForm`, `DynamicForm`, control registry |
| Shared logic | LaunchAccelerationApplicationCoreCommons | TypeScript | `buildStepClientInputs`, visibility, validation parsing |
| Meridian bindings | DigitalCentralAppCoreComponents | TypeScript | `BasicFormComponent`, `*WithFormHook` controls |
| Feature Hub website | DigitalCentralFeatureHubWebsite | TypeScript, React | Dashboard, configuration step, review, confirm, edit |
| LA website | LaunchAccelerationApplicationWebsite | TypeScript, React | LA BRD dashboard (branches mainline, mainline-2.0, 2.1) |
| ORCA DAGs | LaunchAccelerationFeatureWorkflowDefinitions | ORCA PDL | 17 `.pdl` files on origin/mainline (counted 2026-12-02); I opened two (BorrowWebAlc, CancelFullRefundIap) and both start at `BrdIntake` |

```
Feature owner details -> nvchinta writes ACS records (ACS web editor, CR approval, devo then prod)
  FeatureRegistryConfig: feature_brd_version, feature_workflow_name, onboarding_blocked, ...
  FeatureBrdConfig:      brd_config = list of FeatureConfig, per feature/productType/country ANY/brd version
        |  offline snapshot in the LADMS JAR (PROD or DEVO) + S3 refresher every 60 s
        v
LADMS Lambda: GetPageComponentsConsoleActivity -> GetPageComponentsHandler
   -> GetLaunchInputHandler (launch record) -> DataProviderFactory.getPageProvider(pageId)
        brd-inputs  -> FeatureRegistryDataProvider (JSON in JAR + overrides + compliance fields)
        <featureId> -> FeatureAdoptionConfigDataProvider -> AcsFeatureBrdConfigSource -> UIComponent[]
        |
        v  { components: UIComponent[], metadata }
Browser: getPageComponents facade -> useGetPageComponents (React Query + sessionStorage, 10 min)
   -> ComponentConfigProvider -> form provider (react-hook-form, 3-layer seed)
   -> FeatureConfigurationStep -> buildDynamicForm -> BrdStepForm -> DynamicForm
   -> TransformGroupFormInputsToComponents (switch) -> controls -> Meridian
   Save: buildStepClientInputs -> UpdateLaunchInput
   Confirm: SubmitLaunchInput(BRD_INTAKE) -> SNS ClientInputUpdate -> ORCA BrdIntake
   Edit: CloneLaunchInput(FEATURE_ADOPTION_EDIT) -> draft version -> confirm with editRequest
```

## 5 Data model

| Store / schema | Keys | Fields that matter | Source |
|---|---|---|---|
| ACS `FeatureBrdConfig` | `clientx_feature_id`, `clientx_product_type`, `acs_business_country_code` (always `ANY` now), `clientx_brd_version`, `attribute_name` | attribute `brd_config` = list of `FeatureConfig`. A published prod snapshot lists, per feature and product type, country ANY, attribute brd_config, BRD version 1.0 | `queries.json` in ACSFeatureBrdConfigOfflineClient; `AcsFeatureBrdConfigSource` |
| ACS `FeatureRegistryConfig` | `clientx_feature_id`, `clientx_product_type`, `acs_business_country_code` (ANY) | `feature_brd_version` (version pointer), `feature_workflow_name`, `onboarding_blocked` (added Nov 2026, memory history), name, title, description, active, insight, available configuration, marketplace readiness, related features, preview image | `FeatureRegistryConfigReader`, `GetFeatureDetailActivity` |
| `FeatureConfig` (ACS struct) | one per UI component | component_type, header, description, launch_input, label, placeholder, section, dependency, is_conditional, is_disabled, option_layout, input_options[name, value, label, description], validation_rules[rule_id, parameters as key/value list], dependent_on (key/value list), props (key/value list, all strings), children (recursive) | `AcsFeatureBrdConfigSource.toUIComponent`; LLD Appendix A |
| `UIComponent` (wire) | n/a | componentId, header, description, launchInput, label, placeholder, inputOptions, section, validationRules, children, dependency, dependentOn, visibleWhen, isConditional, isDisabled, optionLayout, nonStandard, collection, width, props (Document) | `model/pageComponent.smithy` (LADMS Model a539314) |
| `ClientLaunchInput` (DynamoDB) | clientOnboardingId + clientOnboardingVersion | `clientOnboardingInput` JSON map of launchInput to string, `isActive`, `productType`. A draft clone has `isActive=false` and a bumped version | `FeatureAdoptionClientInputRecordReplicator`, `SingleSubmitLaunchInputProcessor` |
| `WorkflowExecutionDetails` (workflow account) | clientOnboardingId + workflowExecutionId | `workflowExecutionMetadata` = `{ORCA_WORKFLOW_CONTEXT, BRD_VERSION}`, workflowId, workflowStatus, isActive | `OrcaWorkflowService.startWorkflow` |
| Static LA config | n/a | `brd-inputs-config.json` (`pageId`, `version`, `baseComponents`, `metadata`) and `brd-inputs-overrides.json` (per product type `additionalComponents`) in LADMS resources | `FeatureRegistryDataProvider` |
| Delete sentinel | n/a | `MARKED_FOR_DELETE` in `PROTECTED_CLIENT_INPUT_VALUES` | `LaunchAccelerationApplicationCoreCommons src/types/launch-input/types.ts` |

Example `FeatureConfig` for prod `free_trial` / Web Subscription, shortened. It comes from the prep doc, which read the prod snapshot on 2026-11-04. I did not re-read the snapshot file today.

```
[{ component_type: "group", section: "freeTrial", header: "Free Trial", children: [
   { component_type: "radio", launch_input: "freeTrial", option_layout: "horizontal",
     input_options: [ {value: "yes", label: "Yes"}, {value: "no", label: "No"} ] },
   { component_type: "radio", launch_input: "buc#freeTrialDays",
     dependent_on: [ {key: "freeTrial", value: "yes"} ],
     input_options: [ 7, 14, "30 days (Most Common)", "other" ],
     children: [ { component_type: "text", launch_input: "buc#freeTrialDaysOther",
                   dependent_on: [ {key: "buc#freeTrialDays", value: "other"} ] } ] } ] }]
```

Example wire response metadata: Feature Hub provider returns `{featureVersion: "default", pageId: <id>}`. The LA provider returns `{version: "default", productType, hasProductOverride}`. The browser reads `metadata.featureVersion` only (see `01-flows.md` flow 2, hop 5).

## 6 APIs and contracts

| Operation | Caller | Input | Output | Package and file |
|---|---|---|---|---|
| GetPageComponentsConsole (GET `/launch/console/get-page-components`, browser path `/api/launch/console/...`) | Browsers via the facade | query `client-onboarding-id`, `client-onboarding-version`, `page-id` (required), `brd-version` (optional) | `components: UIComponent[]`, `metadata: map` | Model `model/operations/console/getPageComponentsConsole.smithy`; LADMS `activity/GetPageComponentsConsoleActivity.java` |
| GetPageComponents (GET `/launch/new-digital-business/get-page-components`, AWS_IAM) | Service callers | same | same | Model `model/operations/getPageComponents.smithy`; LADMS `activity/GetPageComponentsActivity.java`; both share `getpagecomponents/GetPageComponentsHandler.java` |
| GetLaunchInput (GET get-launch-input) | Facade `getLaunchInput` | clientOnboardingID, version, businessId; headers `x-auth-context` (prefix `buid-`), `x-required-permission` | launch record with `clientLaunchInputs` | Facades `src/api/la-data-management-facade.ts` |
| UpdateLaunchInput (PATCH update-launch-input) | `FeatureConfigurationStep.handleSave` | clientOnboardingID, clientOnboardingVersion, `clientOnboardingInput` (all values stringified by `stringifyLaunchInputValues`); header `dc-client-onboarding-id` | status; the hook throws on null or status `Failure` | same facade; LADMS `updatelaunchinput/SingleUpdateLaunchInputProcessor.java` (not read in depth) |
| SubmitLaunchInput (POST submit-launch-input) | `useConfirmFeatureConfiguration` | taskId `BRD_INTAKE`, taskStatus SUCCESS, workflowExecutionId, taskExecutionId, `clientOnboardingInput`, optional `editRequest: true` | status SUCCESS; publishes to SNS | LADMS `submitlaunchinput/SingleSubmitLaunchInputProcessor.java` |
| CloneLaunchInput (PUT clone-launch-input) | `useEditFeatureConfiguration.editStep` | clientOnboardingId, clientOnboardingVersion (active), `operationType: FEATURE_ADOPTION_EDIT` | new draft `clientOnboardingVersion` | LADMS `replicator/clientinput/FeatureAdoptionClientInputRecordReplicator.java` |
| CreateLaunchInput (PUT create-launch-input) | `FeatureDetailsPage.handleOnboardingContinue` | operationType `FEATURE_ADOPTION`, productType, clientBusiness, clientOnboardingInput with `FEATURE_ID` | clientOnboardingIds | LADMS `launchinputcreator/LaunchInputCreatorUtils.java` |
| GetFeatureDetail (feature-hub prefix) | Feature Details page | featureId, productType, countryCode, businessId | includes `featureBrdVersion` (and `onboardingBlocked` after Nov 2026 per memory history) | LADMS `activity/GetFeatureDetailActivity.java` |

Errors on GetPageComponents: the handler wraps every exception as `DependencyFailureException("Failed to get page components for pageId: ...")`. That includes an unknown page id (`IllegalArgumentException` from `DataProviderFactory.getPageProvider`), so an unknown page id looks like a dependency failure. Verified in code.

## 7 Config, flags and environments

| Item | Value | Where |
|---|---|---|
| Weblab | `DIGITAL_CENTRAL_FEATURE_HUB` (suffix `_1473266` in memory history). Gates feature launches in GetBusinessLaunches (CR-307475770) and the "Discover DA Features" card (memory history 2026-10-28) | LADMS, Feature Hub |
| ACS stage | `Stage.PROD` domain reads the PROD snapshot; every other stage reads DEVO | `AcsFeatureBrdConfigModule.featureBrdConfigOfflineClientSettings` |
| ACS refresher | env var names `ACS_CONFIG_SNAPSHOT_ROLE_ARN`, `ACS_ACCESS_ROLE_ARN`; both required, chained roles; polling 60 s; `fallbackToLocalConfigs(true)`; log marker `[ACS-DR]` | `util/AcsDynamicRefresherUtil.java` |
| Country key | `ANY` for every FeatureBrdConfig and FeatureRegistryConfig lookup | `FeatureRegistryConstants.ANY_BUSINESS_COUNTRY_CODE`; `FeatureRegistryConfigReader.ANY_BUSINESS_COUNTRY_CODE` |
| Query-space pins | devo pins to ANY: CR-318867696 (FeatureBrdConfig) and CR-318867776 (FeatureRegistryConfig), Nov 2. Prod pin CRs CR-319956037 and CR-319956126 were raised Nov 5 and waited on the user's approval (memory history 2026-11-05); whether they merged: not found | ACS |
| Browser cache | React Query `staleTime` 600000 ms, persisted in sessionStorage; key `la.getPageComponents:<brdVersion>:<coId>:<coVersion>:<pageId>` | Facades `hooks/use-get-page-components/constants.ts`, `cache-key.ts` |
| Default versions in Feature Hub | `PAGE_COMPONENTS_CACHE_VERSION = {brd: "1.0", clientOnboarding: "1.0"}` | `DigitalCentralFeatureHubWebsite src/pages/constants.ts` |
| API timeout | `DEFAULT_AXIOS_REQUEST_TIMEOUT` 5000 ms | Facades `src/constants.ts` |
| SNS | config key `LaunchAcceleration.ClientInputUpdateTopicArn` | `SingleSubmitLaunchInputProcessor.publishTaskCompletionMessage` |
| ORCA | BrdIntake task id `BRD_INTAKE` (LaunchAccelerationTaskDefinitions `lib/data/taskDefinitions/{beta,prod}/default.ts`). BLOCKING, EVENT_WATCHER, 14-day SLA per prep doc (not re-read) | ORCA |

## 8 Metrics and numbers

All numbers below come from the prep doc (CloudWatch and Logs Insights, read-only, 2026-11-04, role `IibsAdminAccess-DO-NOT-DELETE`) unless a different source is named. I did not re-run any query. Beta is test traffic.

| Number | Meaning | Source | Date |
|---|---|---|---|
| 16 features / 21 configs | Devo FeatureBrdConfig records, all version 1.0, country ANY | Prep doc 7.4, snapshot `AcsFeatureBrdConfigDevo-60` | 2026-11-04 |
| 23 configs | Prod `AcsFeatureBrdConfig-9` queries list 23 feature/product-type pairs (3 Alacarte, 6 Apple, 5 Google, 9 Amazon wallet) | Package file `ACSFeatureBrdConfigOfflineClient.md` in the store | 2026-11-18 |
| 8 to 21 | Devo BRD config records, Sep 21 to Nov 2 | Prep doc 7.4 | 2026-11-02 |
| 7,466 loads / 13 features | Feature form loads in beta, 90 days (free_trial 3,949; pause_and_resume 1,576; subscription_gifting 562) | Prep doc 7.1 | 2026-11-04 |
| 7 ms p50, 35 ms p90, 461 ms p99 | Server time for feature pages, beta, 30 days, 4,053 requests | Prep doc 7.1 and memory history 2026-11-05 | 2026-11-04 |
| 1,334 ms p50, 2,640 ms p90 | Server time for LA `brd-inputs`, beta, 30 days, 17,970 requests | Prep doc 7.1 | 2026-11-04 |
| 175 misses (2.3%) | "No FeatureBrdConfig data found", 5 bursts, none after Oct 23 | Prep doc 7.1 | 2026-11-04 |
| 542 / 15 features | FEATURE_ADOPTION CreateLaunchInput calls in beta, 90 days (includes retries) | Prep doc 7.1 | 2026-11-04 |
| 0 / 0 | Feature form loads and feature launch creates in prod, 90 days | Prep doc 7.2 | 2026-11-04 |
| about 499K | GetPageComponents prod calls Dec 2 2025 to Nov 3 2026 (IAM 423,761 plus console 75,333) | Prep doc 7.3 and memory | 2026-11-04 |
| 640 / 837 / 1,296 ms | Console route p50/p90/p99, prod, last 8 days | Prep doc 7.3 | 2026-11-04 |
| 9 ms to about 600 ms | p50 jump on 2025-12-27, when GetComplianceDefinition started on every `brd-inputs` load (compliance p50 577 ms) | Prep doc 7.3 | 2026-11-04 |
| about 251x / 100K | ACS query-space cut allowed by ANY / ACS limit it had passed (ticket D571469421) | Prep doc, CR-318864182 | 2026-11-02 |
| 10 min / 60 s | Browser cache freshness / ACS refresh polling | Verified in code (Facades constants, `AcsDynamicRefresherUtil`) | 2026-12-02 |
| 17 wire component ids | Entries in `COMPONENT_ID_TO_INPUT_TYPE` on Core Components origin/2.0 789bc00. The prep doc says 16 | Verified in code | 2026-12-02 |
| 948 / 1,052 tests | LADMS and Commons tests at the ANY change | Prep doc Q50 | 2026-11-02 |
| 2 + 1 days; 9 / 10 days | Per-feature estimate (config + tests); one-time frontend / backend estimate | Prep doc, LLD Appendix B | 2026-07 |

## 9 Testing, rollout and operations

| Area | What exists | Source |
|---|---|---|
| Feature Hub unit tests | Files seen on origin/mainline: `src/pages/feature-configuration-step/__tests__/index.test.tsx` and `payload-contract.test.ts`, `src/pages/feature-review-step/__tests__/confirm-gate.test.ts`, `src/hooks/__tests__/use-confirm-feature-configuration.test.ts` and `use-edit-feature-configuration.test.ts`, `src/pages/__tests__/FeatureLaunchDashboardPage.test.tsx`. Test counts quoted in the prep doc (296 lines first CR, 289-line gate test, 380 tests in 41 suites) are not re-checked | Verified file names; counts from prep doc |
| Engine unit tests | Prep doc names `from-ui-component.test.ts`, `build-dynamic-form.test.ts`, `build-field-rules.test.ts`, `hydrate-form-values.test.ts`, `dynamic-form.test.tsx`. I did not list them | Prep doc R6 |
| Facades tests | `src/providers/component-config-provider/__tests__/provider.test.tsx` checks default versions "1.0" and that no page id disables the request | Facades mainline (read via code search) |
| Backend | Unit tests for provider and ACS source. Manual check with SAM local on a Mac against beta ACS (get-feature-detail, get-page-components, create-launch-input). SAM output for `get-feature-detail/free_trial` returned HTTP 200 | Prep doc Q50-51; memory history 2026-11-03 |
| Pipelines | LADMS: beta, gamma, prod with Hydra integration tests in beta. Feature Hub pipeline: beta only until the Prod stage on 2026-11-20 (memory history). LA has Hydra tests for Edit BRD and Confirm BRD | Prep doc Q49, Q85 |
| Alarms | Prod console route `GetPageComponentsConsole`: p50 1.5 s warning and 2 s critical, fault and failure 1% / 5%, error 5%. No state change since Aug 1 2026. GetFeatures and GetFeatureDetail have no alarms; metrics cannot be split by page id | Prep doc Q27, 7.3 |
| Logs | Provider logs `Getting feature adoption page components for pageId: ...` and `No FeatureBrdConfig data found for featureId ...` (verified in code). `[ACS-DR]` marks refresher events | LADMS code |
| Rollback | Revert or deactivate the ACS record; roll back the Lambda alias for code; the weblab hides feature launches. Prep doc statement, not tested | Prep doc Q45 |
| Rollout order for ACS changes | Code first, pin second. The ANY change shipped in LADMS before the devo pins, so lookups kept working | Prep doc Q25 |
| Prod change control | Prod was closed by a Digital Availability NA change window Nov 12 to Nov 30; a draft MCM-164133830 was prepared for the Feature Hub and LA CRs (draft, not submitted) | Memory history 2026-11-19 |

## 10 Incidents, bugs and fixes

| Date | What broke | Cause | Fix CR | Who |
|---|---|---|---|---|
| 2026-06 to 2026-07-03 | Prod launch starts failed | `addDefinitionContext` called the new ORCA control-plane gateway, which was not in IAD yet | CR-286560484 switched to the legacy client (Jul 3) | Broken by nvchinta CR-282482648; fixed by vibhuvt |
| 2026-07 to 2026-09-22 | Feature page and workflow lookups missed in ACS | Provider read the marketplace id (for example `ATVPDKIKX0DER`) where ACS expected a country; `CR-291558800` summary says country came from `MARKETPLACE_CODE` | CR-306877926 (workflow lookup, Sep 21), CR-307110413 (page lookup, Sep 22) | nvchinta |
| 2026-09-02 | First feature-page misses | `brdVersion` was null (35 misses); model says "latest" when omitted but the lookup passes null | Not fixed in code I read; `AcsFeatureBrdConfigSource` still passes the request value | Open |
| 2026-09-22 | Old-version read path lost | URL clean-up CR-307160550 stopped writing `brdVersion` to URLs. The reading side still exists (see section 12) | None | nvchinta |
| 2026-09-22 | 72 misses for region code `ROE_EU` | Country code had no query-space entry | Inferred: resolved by moving to ANY (CR-318864182) | nvchinta |
| 2025-12-27 | GetPageComponents p50 went from 9 ms to about 600 ms | LA BRD began fetching compliance definition on every load | Not a bug fix; design effect | Daniel Saw / Hankai Xing (LA) |
| 2026-11-01 to 11-03 | ACS ticket D571469421: FeatureBrdConfig query space over 100,000 | Country lookups multiplied each record about 251 times, though all records are stored under ANY | CR-318864182 (LADMS sends ANY), CR-318867696 and CR-318867776 (devo pins, Nov 2), CR-319209174 (Commons reader, Nov 3) | nvchinta |
| 2026-11-02 to 11-03 | Possible lookup misses | Commons `FeatureRegistryConfigReader` still sent a real country after the devo pin | CR-319209174 | nvchinta. The Nov 3 19:17 beta failure in the next row answers prep doc item 17 in part: yes, at least one beta create-launch-input failed in that window |
| 2026-11-03 | Beta CreateLaunchInput 500 for pause_and_resume / Subscription_AmazonWallet / BR | "No workflow name in ACS ... countryCode=BR"; the request carried the launch country | ANY lookup in CR-319209174. At 20:03 the same day the user was still testing it with SAM local, so it was not live at 19:17 | Memory history 2026-11-03 |
| 2026-10-21 | CreateLaunchInput 500 for alc_preorder | Missing `feature_workflow_name` row; the first record used the wrong product type | CR-315214416 and follow-up | Memory history 2026-10-26 |

## 11 Decisions and trade-offs

| Decision | Chose | Rejected | Why | Source |
|---|---|---|---|---|
| Form source | Server-driven `UIComponent[]` | One React page per feature | About 28 planned features, same few controls | LLD PZgUAK3yi2oE section 1 |
| API | Reuse GetPageComponents, add optional `brd-version` | New API | One format and one renderer for LA and Feature Hub | CR-291558800 |
| Config store | ACS | DynamoDB (PK feature id, SK product type, 2 GSIs) | Tens of records, rare changes, web editor, devo/prod promotion, CR approval, in-memory reads | Prep doc D3 |
| Versioning | Two ACS tables: pointer in registry, one record per version | Content hash plus DynamoDB snapshot table | One source of truth, no extra read. Published versions must never be edited | LLD section 6; Phyllis's question (prep doc Q34) |
| Version lock time | Workflow start | BRD submit | The graph is fixed at start | CR-293542477 |
| Edit | Clone to draft, re-run workflow | Edit in place | Same as LA; old run stays readable | LLD 5.3 |
| On config failure | Show an error | Static fallback form in the JAR | A stale copy breaks the link between a BRD and its workflow | Prep doc Q46 (Aaron, Tahsin, then Phyllis) |
| Rendering | Client React with React Query and sessionStorage | Next.js server rendering | Cost of rebuild; left open ("let's do the analysis") | Prep doc D11 |
| Saved-answer overlay | Frontend seeds in 3 layers | Backend sets `defaultValue` | Launch input is already cached on the client. Backend overlay stays a TODO in `FeatureAdoptionConfigDataProvider` (verified in code) | Prep doc D12 |
| Country key | `ANY` | Real ISO country | All records are stored under ANY; real codes multiplied query space ~251x | CR-318864182 |
| Routing of a feature page | Page ids = feature ids found in the ACS snapshot | Weblab per feature | No code to route | CR-291558800 |

## 12 Known gaps and limits

Items 1 to 8 are from the prep doc. I re-checked the ones marked "checked". Items 9 to 14 are new from this pass.

| # | Gap | Status |
|---|---|---|
| 1 | Old-version read path not wired. The Feature Hub dashboard and the standalone review page still read a `brdVersion` URL param and default to "1.0", but I found no code that writes that param, so it is always "1.0" | Checked on Feature Hub origin/mainline fe634b2: reads at `FeatureLaunchDashboardPage.tsx` line 545 and `FeatureStandaloneReviewPage.tsx` line 179. The prep doc says the threading was "removed"; more exact: the writing was removed, the reading remains |
| 2 | No breaking-change check on ACS edits; published versions not protected | Prep doc |
| 3 | No alarms on GetFeatures, GetFeatureDetail; no per-page metric | Prep doc |
| 4 | Backend does not overlay saved answers as `defaultValue` | Checked: TODO comments in `FeatureAdoptionConfigDataProvider.getPageComponents` |
| 5 | Four wire fields are not copied from ACS: `visibleWhen`, `nonStandard`, `collection`, `width` | Checked in `AcsFeatureBrdConfigSource.toUIComponent`: not mapped. Also `isDisabled` and `optionLayout` are mapped; `inputOptions` copy name, value, label, description only (no `nonStandard`) |
| 6 | Unknown `componentId` is dropped with no error; unknown page id returns a dependency failure | Checked: `fromUIComponent` returns `undefined`; `DataProviderFactory.getPageProvider` throws `IllegalArgumentException` wrapped by the handler |
| 7 | No browser-side load metric | Prep doc |
| 8 | Feature Hub pipeline had no prod stage | Outdated: Prod stage deployed 2026-11-20 per memory history |
| 9 | Page-id list is built once per Lambda container (`Suppliers.memoize`) | Checked |
| 10 | LA 2.1 code does not obviously fetch `brd-inputs`. On branch 2.1, `standard-launch-dashboard-page.tsx` and `standard-review-page.tsx` mount `ComponentConfigProvider` with no `pageId`, and the comment in the review page says the review "resolves its steps and fields from the Commons config". Only `features/index.tsx` passes a `pageId` (from the URL) and `brdVersion`. The user answered "yes" on 2026-11-04 to "LA 2.1 still fetches brd-inputs from LADMS" | Conflict. Not resolved. Ask the user which website branch serves prod LA BRD traffic. Branches mainline and mainline-2.0 have `PageId.BRD_INPUTS` and a `fallback-configs` folder |
| 11 | The Feature Hub Select Systems step uses a local `useGetPageComponents` hook (`generateGenericFetchHookWithTtl`, 10 minutes) instead of the Facades hook, so it sends no `brd-version` | Checked |
| 12 | `MARKED_FOR_DELETE` is written for a hidden field only when the form holds a value for it (`values[key] !== undefined`), unless stored values are passed. The prep doc says hidden fields are always saved as delete | Checked in `build-step-inputs.ts` lines 78-83 |
| 13 | `FeatureRegistryConfigReader` never throws; on any ACS failure `getBrdVersionFor` returns empty and `startWorkflow` keeps the static `ApprovedVersionConfig` value or `1.0` | Checked |
| 14 | LA `brd-inputs` base JSON in the JAR is small (1,529 characters, 4 sections listed in its metadata); the prep doc quotes 42 components for the LA default BRD from the LLD. The rest likely comes from product overrides and compliance fields (inferred) | Partly checked |

## 13 Who did what

| Alias | Area | Evidence |
|---|---|---|
| nvchinta | Feature Hub dynamic configuration: LLD, ACS provider, version read at start, routing, page, lock, edit, confirm gates, Select Systems, defaultValue, requiredGroup, ANY | 23 merged CRs listed in the store (CR-282482648, 291558800, 293542477, 302302351, 304082981, 304343920, 304967694, 305048975, 305630029, 305681813, 305908109, 306169716, 306877926, 307110413, 307160550, 307177054, 307475770, 311552258, 313155363, 317419728, 317425401, 318864182, 319209174) |
| sawdan | LA BRD LLD, LA website side | Quip doc gjLrAGBjPcQN; prep doc section 0 |
| hankaizy | LA backend provider; deploy-time ORCA context attach | CR-297177899; prep doc |
| khshort | Shared dynamic-form engine in Core Components 2.0 | Prep doc section 0; code in `react-hook-form/dynamic-form` |
| saichinu | Approved-version registry; version slot in workflow record | CR-298110525, CR-298718599 |
| siyizhan | ACS props mapping, form seeding, review rendering | Prep doc 6.2 (commit bac3647) |
| dbalam | GetPageComponents facade in Feature Hub; clone replicator | CR-279632574; prep doc |
| vibhuvt | IAD fix for ORCA contexts; D+P Bundle onboarding | CR-286560484 |
| rushinal | Post-launch feature adoption design; LLD signoff | Quip doc ioTvAPbu7W80; LLD signoffs |
| jinzhaof (Phyllis Jin) | LLD signoff; asked the versioning trade-off question | LLD signoffs; prep doc Q34 |
| ACSControlPlaneProxyService | Query-set CRs on the ACS side | CR-292765628, CR-313108477, CR-318867696, CR-318867776 |

## 14 Timeline

| Date | Event | Source |
|---|---|---|
| 2025-05 to 06 | GetPageComponents first version for payment inputs (Felipe Diaz) | Prep doc |
| 2025-11-14 / 11-24 | LA BRD LLD reviews | Quip gjLrAGBjPcQN, prep doc |
| 2025-12-02 | First LA prod calls | Prep doc |
| 2025-12-27 | Compliance call on every LA BRD load; p50 9 ms to about 600 ms | Prep doc 7.3 |
| 2026-06-16 | CR-282482648 ORCA context pinning | Store |
| 2026-07-03 | CR-286560484 fixes IAD failure | Store |
| 2026-07-09 | Feature Hub LLD reviewed | Quip PZgUAK3yi2oE |
| 2026-07-23 to 07-28 | CR-291558800 ACS provider and `brd-version` | Store |
| 2026-08-20 / 08-21 | Approved-version registry (CR-298110525, CR-298718599) | Store |
| 2026-09-01 / 09-02 | CR-293542477 BRD version snapshot at workflow start | Store |
| 2026-09-03 / 09-04 | CR-302302351 feature workflow routing | Store |
| 2026-09-10 to 09-18 | Render and save, versioned fetch, lock, edit as draft, standalone review, gates (CR-304082981 to CR-306169716) | Store |
| 2026-09-21 / 09-22 | Marketplace-id fixes; URL clean-up; GetBusinessLaunches gating | Store |
| 2026-10-08 | Select Systems step (CR-311552258) | Store |
| 2026-10-14 | `defaultValue` honored in engine (CR-313155363); ALC pre-order BRD record (CR-313108477) | Store |
| 2026-10-28 | `requiredGroup` rule (CR-317419728, CR-317425401) | Store |
| 2026-11-02 / 11-03 | ANY migration | Store; prep doc |
| 2026-11-04 | Prep doc v4 written | Session |
| 2026-11-05 | Prod pin CRs CR-319956037 and CR-319956126 raised | Memory history |
| 2026-11-06 | pause_and_resume BRD record split into 5 section cards | Memory history |
| 2026-11-18 / 11-19 | `onboarding_blocked` ACS attribute; prod ACS records synced (CR-324112230, 23 records) | Memory history |
| 2026-11-20 | Feature Hub prod stage deployed (CR-322592380) | Memory history |

## 15 Glossary

| Term | Meaning |
|---|---|
| BRD | Business Requirements Document, the first form a client fills |
| LA | Launch Acceleration, runs a launch as an ORCA workflow |
| Feature Hub | App to add one feature to a live business |
| LADMS | LaunchAccelerationDataManagementService, Java Coral service on Lambda |
| GetPageComponents | API that returns `UIComponent[]` for a page id |
| pageId | `brd-inputs` for the LA BRD; a feature id for Feature Hub; also `selective-system-page` and payment pages |
| ACS | Amazon Config Store |
| FeatureRegistryConfig / FeatureBrdConfig | The two ACS features: registry with the version pointer and workflow name; BRD forms |
| ORCA, BrdIntake | Workflow engine; first node that waits for the confirmed BRD |
| clientOnboardingId / Version | Launch record id and its record version (draft vs active). Different from `brdVersion` |
| Meridian | Amazon's React design system |
| ANY | The country key used for every ACS lookup |
| MARKED_FOR_DELETE | Sentinel value saved for a hidden field so the old answer is deleted |

## 16 Source map

| Section | Used |
|---|---|
| Header, 1-3 | Prep doc sections 0-2; Quip PZgUAK3yi2oE, gjLrAGBjPcQN, ioTvAPbu7W80; memory `projects.md` Dynamic BRD section; session dynamic-brd.md |
| 4 | Verified in code (see `01-flows.md` for files and commits); package files in the store |
| 5 | `AcsFeatureBrdConfigSource`, `pageComponent.smithy`, `queries.json` summary in package file ACSFeatureBrdConfigOfflineClient; LLD section 6 |
| 6 | Smithy files; Facades `la-data-management-facade.ts`; LADMS activities |
| 7 | `AcsFeatureBrdConfigModule`, `AcsDynamicRefresherUtil`, Facades constants |
| 8-9 | Prep doc section 7 and Q27-Q51; memory history 2026-11-03, 11-05, 11-19, 11-20 |
| 10 | CRs CR-282482648, 286560484, 291558800, 306877926, 307110413, 307160550, 318864182, 318867696, 318867776, 319209174; prep doc 7.1, 7.3; memory history |
| 11 | Prep doc 6.1 and Q-bank; LLD |
| 12 | Code reads dated 2026-12-02; prep doc 6.3 |
| 13-14 | Store CR table; memory history |
| Store items for this project | 39 CRs and 39 Quip docs listed under Project "Dynamic BRD"; 22 package files |
