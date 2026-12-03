# Dynamic BRD: flows

Written 2026-12-02. Every "Verified in code" line says what I read. I read local clones through `git show <remote-tracking ref>:<path>` (read-only; the refs are what the clones last fetched, so they may trail the live remote) and the code browser for packages I do not have locally.

## Code versions read

| Package | Ref | Commit and date | How read |
|---|---|---|---|
| DigitalCentralFeatureHubWebsite | origin/mainline | fe634b2 (2026-11-03) | local clone |
| LaunchAccelerationApplicationCoreComponents | origin/2.0 | 789bc00 (2026-11-05) | local clone |
| LaunchAccelerationApplicationCoreCommons | origin/mainline | 6ef3a5e (2026-11-05) | local clone |
| LaunchAccelerationApplicationCoreFacades | mainline | commit not shown | code browser |
| DigitalCentralAppCoreComponents | origin/mainline | d737f92 (2026-01-27, older than the others; the Meridian wrapper files may have changed since) | local clone |
| LaunchAccelerationDataManagementService | origin/mainline | ade9666 (2026-11-10) | local clone |
| LaunchAccelerationLambdaCommons | origin/mainline | d25f2fe (2026-11-10) | local clone |
| LaunchAccelerationDataManagementServiceModel | origin/mainline | a539314 (2026-11-17) | local clone |
| LaunchAccelerationFeatureWorkflowDefinitions | origin/mainline | 054584a | local clone |
| LaunchAccelerationApplicationWebsite | 2.1, mainline, mainline-2.0 | not shown | code-search results only |

---

## Flow 1: LA BRD dynamic rendering (pageId `brd-inputs`)

Trigger: a client opens the LA BRD dashboard for a new digital business launch.
Components: LA website, Facades, LADMS, `FeatureRegistryDataProvider`, GetComplianceDefinition.

| # | Step | Component, file and function | Data in and out | Built or changed by |
|---|---|---|---|---|
| 1 | Page mounts `ComponentConfigProvider` with `pageId = brd-inputs` | LA website. On branches mainline and mainline-2.0: `src/providers/component-config-provider/constants.ts` has `PageId.BRD_INPUTS = 'brd-inputs'` and a `fallback-configs` folder. On branch 2.1: not found for the standard dashboard (see Not verified) | in: clientOnboardingId; out: request | Daniel Saw (LA LLD), prep doc |
| 2 | Browser fetch | Facades `getPageComponentsQueryOptions` then `getPageComponents` in `src/api/la-data-management-facade.ts` | GET `/api/launch/console/get-page-components` with `client-onboarding-id`, `client-onboarding-version`, `page-id`, `brd-version` (both versions default to "1.0") | Facades team |
| 3 | Authorize and route | API Gateway authorizer `DigitalCentralConsoleAuthorizer` (named in `getPageComponentsConsole.smithy`) to `GetPageComponentsConsoleActivity.getPageComponentsConsole` | request | LADMS |
| 4 | Load launch inputs | `GetPageComponentsHandler.handle`: `GetLaunchInputHandler.handle(...)` then `LaunchInputsDataAggregatorUtil.getAggregatedLaunchInputsData` | out: `Map<String,String>` of launch inputs | LADMS |
| 5 | Pick provider | `DataProviderFactory.getPageProvider("brd-inputs")`. `FeatureConfigInputsPhase.BRD_INPUTS("brd-inputs")` is the only page id of `FeatureRegistryDataProvider` | map built at startup from the Dagger `@IntoSet` providers in `dagger/DataProvidersModule.java` | LADMS |
| 6 | Base components | `FeatureRegistryDataProvider` constructor loads `feature-registry-configs/brd-inputs-config.json` (`baseComponents`) with `ConfigJsonUtil.parseComponent` and caches them | JSON in the JAR | Hankai Xing (prep doc) |
| 7 | Product overrides | `getComponentsWithOverrides`: maps `productType` to a key (for example `Subscription_AmazonWallet` to `WEB_SUBSCRIPTION`) and adds `additionalComponents` from `brd-inputs-overrides.json` (additive merge) | base + overrides | LADMS |
| 8 | Compliance fields | `fetchComplianceDefinition` builds `GetComplianceDefinitionRequest` from `PRODUCT_TYPE` and `MARKETPLACE_NAME`, calls `GetComplianceDefinitionActivity.getComplianceDefinition`, then `generateComplianceComponents` appends one component per decision attribute. A failure is logged and ignored | adds components | LADMS |
| 9 | Response | `GetPageComponentsResponse{components, metadata{version:"default", productType, hasProductOverride}}` | JSON | LADMS |
| 10 | Browser render | Same chain as Flow 2 from hop 5 (provider, form builder, controls). LA sections become wizard steps through `useDynamicStepConfig` (branch 2.1: `src/pages/dashboard/use-dynamic-step-config.ts`) when a config exists | components grouped by `section` | Core Components (Kyle Short) |

Failure paths: any exception becomes `DependencyFailureException` with the page id. Missing compliance data does not fail the call. A missing base config file fails the Lambda cold start (`IllegalStateException`), not the request.

Sequence:

```
Browser -> ComponentConfigProvider -> useGetPageComponents -> GET get-page-components
  -> Console authorizer -> GetPageComponentsConsoleActivity -> GetPageComponentsHandler
     -> GetLaunchInputHandler (DynamoDB)  -> DataProviderFactory -> FeatureRegistryDataProvider
        -> JSON base + overrides -> GetComplianceDefinitionActivity (extra API call)
  <- { components, metadata }
Browser -> buildDynamicForm -> DynamicForm -> controls
```

Verified in code: LaunchAccelerationDataManagementService origin/mainline `activity/GetPageComponentsConsoleActivity.java`, `getpagecomponents/GetPageComponentsHandler.java`, `dataproviders/DataProviderFactory.java`, `dataproviders/FeatureRegistryDataProvider.java`, `constants/FeatureConfigInputsPhase.java`, `src/main/resources/feature-registry-configs/brd-inputs-config.json`, read 2026-12-02 (steps 3 to 9). Steps 1 and 10 are partly verified: see below.

Not verified: (a) whether the LA 2.1 branch fetches `brd-inputs`. Code search on branch 2.1 shows `standard-launch-dashboard-page.tsx` mounting `ComponentConfigProvider clientOnboardingId=... loader=...` with no `pageId`, and `standard-review-page.tsx` saying no GetPageComponents page is mounted, so the review reads the Commons config. `use-dynamic-step-config.ts` says that with no config ("subscriptions today") the consumer "falls back to the Commons config". Only `features/index.tsx` passes a `pageId` (from the URL) and `brdVersion`. The user said "yes" on 2026-11-04 when asked whether LA 2.1 still fetches `brd-inputs`. The two do not agree and I could not settle it. (b) I did not read the LA website mainline-2.0 provider beyond the file names returned by code search.

---

## Flow 2: Feature Hub dynamic feature configuration, from ACS records to the screen

This is the chain the user asked about most. Each hop names the package, file and function.

Trigger: a client opens the Feature Hub dashboard for a feature launch (`/launch/feature-hub/dashboard?coId=<id>&version=<v>&id=<featureId>`).

### Hop 0: authoring the ACS records

| Item | Detail |
|---|---|
| Who | nvchinta writes the records from the feature owners' details (user, 2026-11-04) |
| Where | ACS web editor, stage devo then prod. CR approval is on for both features (user, 2026-11-04) |
| Published as | Packages ACSFeatureBrdConfigOfflineClient and ACSFeatureRegistryConfigOfflineClient. Files `configuration/amazon_config_store_offline_config/acs_FeatureBrdConfig/{documents,hierarchical_queries,metadata,queries}.json` and a `devo/` copy. Commits by `acsuser`, one per ACS revision (for example "Configuration update for feature FeatureBrdConfig and revision AcsFeatureBrdConfig-9", 2026-11-18) |
| Query keys | `acs_business_country_code`, `attribute_name`, `clientx_feature_id`, `clientx_brd_version`, `clientx_product_type` (store package file) |
| Java access | Wrapper packages: `FeatureBrdConfigOfflineClientWrapperImpl.getFeatureBrdConfigOfflineClient(settings)` and `...OfflineClientList(settings)` (called in `AcsFeatureBrdConfigModule`) |
| Query space | CR-292765628 added the FeatureBrdConfig query sets (Jul 28); CR-318867696 pinned devo to ANY (Nov 2) |

### Hop 1: Feature Details to workflow start (before the form)

| # | Step | Code | Data |
|---|---|---|---|
| 1 | Details page loads feature data | Frontend `getFeatureDetail` (path `/api/launch/feature-hub/get-feature-detail`, built from Facades `src/constants.ts` `FEATURE_HUB_PREFIX = "/launch/feature-hub"`); backend `GetFeatureDetailActivity` reads ACS registry (name, active, title, description, `getFeatureBrdVersion`, ...). An inactive or missing feature throws `FeatureNotFoundException` | out: includes `featureBrdVersion` |
| 2 | Client clicks Continue | `DigitalCentralFeatureHubWebsite src/pages/FeatureDetailsPage.tsx handleOnboardingContinue`: `createLaunchInput({clientBusiness, productType, source: Source.LA, operationType: CreateLaunchOperationType.FEATURE_ADOPTION, clientOnboardingInput{FEATURE_ID, PROJECT_NAME, BUSINESS_NAME, DESIRED_LAUNCH_DATE, NEED_TO_CREATE_A_GLPG:"true", SOR_BUSINESS_LAUNCHED_STATUS:"true", ...}})` | PUT `/api/launch/console/create-launch-input` |
| 3 | Pick the workflow | LADMS `launchinputcreator/LaunchInputCreatorUtils.getWorkflowId` goes to `resolveFeatureAdoptionWorkflowId`: reads `LaunchInput.FEATURE_ID`, calls `FeatureRegistryConfigReader.getWorkflowNameFor(featureId, productType)`; if empty throws `InvalidInputException("No workflow name in ACS for featureId ... productType ...")` | e.g. `FreeTrialWebSubscription` (example from the reader's Javadoc) |
| 4 | Start the ORCA run and record the version | `LaunchInputCreatorUtils.publishClientInputUpdateMessage` generates a workflow execution id, then `OrcaWorkflowService.startWorkflow(LAOrcaWorkflowInput{... featureId, countryCode ...})` (see Flow 4) | writes `WorkflowExecutionDetails` with `{orcaWorkflowContext, brdVersion}` |
| 5 | Navigate | `navigate(/dashboard?coId&version&id)` | URL |

### Hop 2: dashboard route and the config provider

| # | Step | Code | Data |
|---|---|---|---|
| 6 | Identify the feature | `FeatureLaunchDashboardPage` (`src/pages/FeatureLaunchDashboardPage.tsx`, export `FeatureLaunchDashboardPage`, line 525) calls `useFeatureIdentity({clientOnboardingId, version})` (URL, then in-memory launch context, then GetLaunchInput) | `featureId`, `productType` |
| 7 | Mount the provider | Same file: `<ComponentConfigProvider clientOnboardingId clientOnboardingVersion={PAGE_COMPONENTS_CACHE_VERSION.clientOnboarding /* "1.0" */} brdVersion={searchParams.get("brdVersion") ?? PAGE_COMPONENTS_CACHE_VERSION.brd /* "1.0" */} pageId={featureId}>` then `FeatureLaunchDashboardFormProvider` then `FeatureLaunchDashboardContent` | `pageId = featureId` |

### Hop 3: fetch and cache (Facades)

| # | Step | Code | Data |
|---|---|---|---|
| 8 | Provider calls the hook | `LaunchAccelerationApplicationCoreFacades src/providers/component-config-provider/provider.tsx ComponentConfigProvider`: `useGetPageComponents({clientOnboardingId, clientOnboardingVersion: ... || "1.0", brdVersion: ... || "1.0", pageId, enabled: Boolean(pageId)})`. With no `pageId` the request is disabled | |
| 9 | Query options | `src/hooks/use-get-page-components/utils.ts getPageComponentsQueryOptions`: key from `cache-key.ts pageComponentsCacheKeyParts` = `["la.getPageComponents", brdVersion, clientOnboardingId, clientOnboardingVersion, pageId]`; `PERSISTENCE_CONFIG` = sessionStorage, `staleTime` 600000 ms; `hydrateFromStorage` supplies `initialData` and `initialDataUpdatedAt`; `meta.persist` writes back | A reload in the same tab inside 10 minutes makes no call |
| 10 | Network call | `src/api/la-data-management-facade.ts getPageComponents`: `getCall(API.GET_PAGE_COMPONENTS, {params: {client-onboarding-id, client-onboarding-version, page-id, brd-version}})` through `withApiMetricsAndErrorHandling(..., METHOD.GET_PAGE_COMPONENTS /* "GetPageComponentsConsole" */, handleAuthError)`. `API.GET_PAGE_COMPONENTS` is `/api/launch/console/get-page-components` | A null response throws `GET_PAGE_COMPONENTS_ERROR_MESSAGE` |

### Hop 4: backend (LADMS)

| # | Step | Code | Data |
|---|---|---|---|
| 11 | Entry | `GetPageComponentsConsoleActivity.getPageComponentsConsole` (metrics `GetPageComponentsConsole` success, failure, latency) calls `GetPageComponentsHandler.handle` | |
| 12 | Launch inputs | `GetLaunchInputHandler.handle` and `LaunchInputsDataAggregatorUtil.getAggregatedLaunchInputsData` | `Map<String,String>` including `PRODUCT_TYPE` |
| 13 | Provider lookup | `DataProviderFactory.getPageProvider(pageId)`. `FeatureAdoptionConfigDataProvider.getPageIds()` returns `List.copyOf(featureConfigSource.getSupportedPageIds())`; the factory fails startup on duplicate page ids. `AcsFeatureBrdConfigSource.getSupportedPageIds` is `Suppliers.memoize(loadSupportedPageIds)`: it lists every record from `featureBrdConfigListClient.listBrdConfig()` and takes `getContextualParameters().getClientxFeatureId()` | The set is computed once per Lambda container. A feature added to ACS after the container started has no route until a new container starts (verified) |
| 14 | Provider body | `FeatureAdoptionConfigDataProvider.getPageComponents`: `productType = launchInputs.get(LaunchInput.PRODUCT_TYPE)`, `businessCountryCode = FeatureRegistryConstants.ANY_BUSINESS_COUNTRY_CODE`, `brdVersion = request.getBrdVersion()`; logs "Getting feature adoption page components for pageId: ..." | |
| 15 | ACS read | `AcsFeatureBrdConfigSource.getComponents`: builds `FeatureBrdConfigContext{clientxFeatureId, clientxProductType, businessCountryCode, clientxBrdVersion}` and calls `featureBrdConfigClient.getBrdConfig(context)`. Empty result throws `IllegalStateException("No FeatureBrdConfig data found for featureId: ...")`. The client reads the JAR-bundled snapshot; `AcsFeatureBrdConfigModule` adds an S3 refresher (60 s) when both ACS role env vars are set | in-memory read |
| 16 | Map | `toUIComponent` copies each field one to one: `componentType` becomes `componentId` (default `"text"`), header, description, launchInput, label, placeholder, section, dependency, isConditional, isDisabled, optionLayout; `inputOptions`, `validationRules`, `dependentOn` (key/value list to map) and `props` (key/value list to a string map, wrapped with `Document.fromObject`); children recursively | `props` values are strings |
| 17 | Response | `GetPageComponentsResponse{components, metadata{featureVersion:"default", pageId}}` | |

### Hop 5: provider state, seed and wizard (browser)

| # | Step | Code | Data |
|---|---|---|---|
| 18 | Provider value | Facades `provider.tsx`: `config = data?.components`, `configVersion = data?.metadata?.featureVersion`, `componentMap = flattenComponents(config)` (`utils.ts`, keyed by `launchInput`), `defaultValues` = each component's `props.defaultValue` where defined. Rendered as `ComponentConfigContext.Provider`; `useComponentConfig()` throws outside it | LA metadata uses key `version`, not `featureVersion`, so `configVersion` is undefined for LA pages |
| 19 | Form state | `FeatureLaunchDashboardFormProvider`: `useForm({defaultValues: {DESIRED_LAUNCH_DATE, PRODUCT_TYPE}})`, `useGetLaunchInput({clientOnboardingID, version: urlVersion})`. A `useEffect` keyed on `JSON.stringify(launchInput.data)` runs once per loaded content: `blank = {...buildFormSeed(config), DESIRED_LAUNCH_DATE}`, `withDefaults = hydrateFormValues(config, blank, configDefaults)`, `methods.reset({...hydrateFormValues(config, withDefaults, launchInput.data.clientLaunchInputs), PRODUCT_TYPE}, isInitialSeed ? {keepDirtyValues: true} : undefined)` | Layers: collection rows and date, config defaults, saved answers (saved wins) |
| 20 | Seed helpers | Core Components `src/components/react-hook-form/dynamic-form/hydrate-form-values.ts`: `declaredFields` = `buildDynamicForm(components).defaultValues`; `buildFormSeed` keeps only array seeds (collections); `hydrateFormValues` overlays `saved`, converts toggles and checkboxes with `coerceBooleanInputs` (Commons), multi-selects with `parseMultiSelectValue`, collections with `parseArrayInput`; unknown keys pass through | `"true"` becomes `true` for boolean controls only, so a radio with options "true"/"false" keeps its string |
| 21 | Wizard | `useDashboardController(clientOnboardingId, {configuredKeys: declaredLaunchInputs(config), savedInputs, urlVersion, selectSystemsEnabled: true})` returns wizard props; `DashboardWizard` (DigitalCentralAppCoreComponents `src/components/dashboard-wizard/dashboard-wizard.tsx`) shows `stepComponentMap[STEP.FEATURE_CONFIGURATION]` = `FeatureConfigurationStep` | Step completion is derived from whether any declared key has a saved answer |

### Hop 6: translate the JSON into form inputs (Core Components engine)

`FeatureConfigurationStep` (`src/pages/feature-configuration-step/index.tsx`) calls `resolved = useMemo(() => config?.length ? buildDynamicForm(config) : undefined, [config])`.

| # | Step | Code | What it does |
|---|---|---|---|
| 22 | `buildDynamicForm(components)` | `dynamic-form/build-dynamic-form.ts` | `sections = fromUIComponents(components)`; `attachRequiredGroups(sections, components)`; `defaultValues` = `seedDefaults` over every section; returns `{sections, defaultValues}` |
| 23 | `fromUIComponents` | `dynamic-form/from-ui-component.ts` | Loops over components, calls `fromUIComponent`, groups by `component.section ?? ""` |
| 24 | `fromUIComponent` | same file | `inputType = COMPONENT_ID_TO_INPUT_TYPE[componentId]` (`dynamic-form/constants.ts`, 17 ids: toggle, checkbox, text, textarea, number, radio, select, multiSelect, group, section, collection, stringTranslations, allowedDevices, paymentMethods, paymentMethodSelector, uniqueConstraints, tenantProfile). Unknown id returns `undefined` and the field is dropped. Children are translated recursively and marked `isConditional`. `resolveVisibility({visibleWhen, dependentOn})` (Commons `utils/visibility/parse.ts`) gives one visibility node (`visibleWhen` wins). `visibilityToDependentOn` derives an equals-only map for the radio renderer. `buildFieldRules(parseValidationRules(validationRules))` (`build-field-rules.ts`, Commons `utils/validation/parse.ts`) gives react-hook-form rules and `getErrorMessage`. `props` is read as `{defaultValue, hideFromForm ("true" string), tag, rows, constraintText, disclaimer, waveSectionException, messageConfiguration}`. `isHidden = String(hideFromForm) === "true"`. A keyless group gets `launchInput = "group::<header>"`; a keyless group with no children is dropped. `collection` needs `component.collection` else dropped |
| 25 | `attachRequiredGroups` | `build-dynamic-form.ts` with Commons `collectRequiredGroups`, `isRequiredGroupMet` | For checkboxes in a required group, adds a `validate.requiredGroup` rule and shows the group error under the last member (CR-317419728, CR-317425401) |
| 26 | `seedDefaults` | `build-dynamic-form.ts` | Group recurses; collection seeds `[]`; multi-select seeds `defaultValue ?? []`; toggle and checkbox seed `false`; everything else `""`; `defaultValue ?? blank` (CR-313155363) |

### Hop 7: draw the inputs

| # | Step | Code | What it does |
|---|---|---|---|
| 27 | One block per section | `FeatureConfigurationStep`: `Object.entries(resolved.sections).map(([sectionId, inputs]) => <BrdStepForm key inputs/>)` plus the "Save and continue" `ButtonWithLoader` (`id="feature-configuration-save-button"`) | States: `Loader` while loading; `Alert` with "We couldn't load this configuration..." on error; `Alert` "Unable to load the feature configuration..." when `resolved` is undefined (and a `console.warn`) |
| 28 | `BrdStepForm` | Core Components `src/components/dashboard/brd-step/brd-step-form.tsx` | Wraps `DynamicForm`; appends `ComplianceDefinition` as children only when a `complianceDefinition` prop is given |
| 29 | `DynamicForm` | `dynamic-form/dynamic-form.tsx` | `useFormContext()` gives `watch`, `setValue`, `clearErrors`; optional title and description; maps each input to `TransformGroupFormInputsToComponents` with key `launchInput` or `field-<index>` |
| 30 | The switch | `src/components/registry/input/utils.tsx TransformGroupFormInputsToComponents` | Skips when `props.isHidden`. Calls `shouldRender(props, watch)`: with `visibility`, watches `collectVisibilityFields(visibility)` and calls `evaluateVisibility`; otherwise every `dependentOn` pair must match (`String(resolved) === String(value)`, an unanswered field counts as false). Then `switch (inputType)`: GROUP to `GroupInput`; CHECKBOX to `GroupCheckboxInput`; TOGGLE to `ToggleInput`; SELECT to `GroupSelectInput`; MULTI_SELECT to `GroupMultiSelectInput`; TEXT to `GroupTextInput`; TEXTAREA to `TextareaInput`; RADIO to `RadioInput`; COLLECTION to `CollectionInput`; STRING_TRANSLATIONS to `BundleMessagesInput` or `StringTranslationsInput`; ALLOWED_DEVICES, PAYMENT_METHODS, PAYMENT_METHOD_SELECTOR, UNIQUE_CONSTRAINTS, TENANT_PROFILE to their own inputs; default `null` |
| 31 | Containers | `registry/input/group/index.tsx GroupInput`: `BasicFormComponent type="default"` with heading and description, then each child back through `TransformGroupFormInputsToComponents`. `registry/input/toggle/index.tsx ToggleInput`: `BasicFormComponent type="toggle"`; children from `getVisibleToggleChildren`; an effect on the toggle value stashes and clears the hidden children when turned off, restores them when turned on | Nesting of any depth |
| 32 | Leaf controls | `registry/input/radio/index.tsx RadioInput` (`BasicFormComponent type="radio"` or, when options carry descriptions, `RadioButtonWithFormHook` plus an "other" `InputWithFormHook`); `group/index.tsx` `GroupCheckboxInput` to `CheckboxWithFormHook`, `GroupSelectInput` to `SearchableSelectWithFormHook`, `GroupTextInput` to `InputWithFormHook`; `textarea/index.tsx` to `TextareaWithFormHook`; `collection/index.tsx` to `InputGroupArray` | |
| 33 | Meridian bindings | DigitalCentralAppCoreComponents `src/components/react-hook-form/*`: `checkbox-with-form-hook` wraps `@amzn/meridian/checkbox`; `input-with-form-hook` wraps `Input`; `radio-button-with-form-hook` wraps `RadioButton`; `textarea-with-form-hook` wraps `Textarea`; `searchable-select-with-form-hook` wraps `Select`; `basic-form-component/index.tsx` for type "toggle" renders `ToggleWithFormHook`. Each uses `useController` and `useFormContext` to bind by `name = launchInput` | Meridian import for the toggle wrapper file itself was not opened |

### Hop 8: user edits

react-hook-form holds the values. Each field re-reads its gate through `watch()`, so a follow-up question appears when its parent answer matches. `ToggleInput` clears and stashes hidden children. Checkbox groups use `use-required-group-revalidation.ts` and `use-required-group-error.ts`.

### Hop 9: save

| # | Step | Code | Data |
|---|---|---|---|
| 34 | Validate | `FeatureConfigurationStep.handleSave`: `await form.trigger()`; stop if invalid | hidden fields are not drawn, so they are not checked |
| 35 | Build payload | `buildStepClientInputs(config ?? [], form.getValues())` (Commons `src/utils/client-input/build-step-inputs.ts`). Walks the same tree with `visit(nodes, ancestorVisible, parentRevealsChildren)`. Visibility: explicit gate from `resolveVisibility`, else the parent (a toggle or checkbox reveals children only when on). Collection: `buildCollectionInputs`. Hidden keyed field: `setEmpty(key)`, which writes `PROTECTED_CLIENT_INPUT_VALUES.MARKED_FOR_DELETE` only if `values[key] !== undefined` (no `storedValues` passed here). Boolean ids: `flag(values[key])` giving "true" or "false". Multi-select: serialized list. Everything else: `asString` | `Partial<Record<LaunchInput,string>>` |
| 36 | Send | `useUpdateLaunchInput().mutateAsync({clientOnboardingID, clientOnboardingVersion: urlVersion ?? "1.0", clientOnboardingInput})` then facade `updateLaunchInput`: `stringifyLaunchInputValues`, PATCH `/api/launch/console/update-launch-input`, header `dc-client-onboarding-id`, `handleSubmitValidationError` | The hook throws on null or `Failure` status |
| 37 | Backend save | `UpdateLaunchInputConsoleActivity` to `updatelaunchinput/SingleUpdateLaunchInputProcessor` | Not read in depth |
| 38 | Write-through cache | `filterClientInputs` twice (`src/utils/filter-client-inputs.ts` in Core Components): first pass lists sent keys, second pass (`removeProtectedInputs: true`) drops sentinels. The cached `GetLaunchInput` entry is rewritten with `setLaunchInput({...data, clientLaunchInputs}, {refreshTtl: true})`; tombstoned keys are deleted from the cache | Without this a reload would re-read pre-save answers |
| 39 | Advance | `onSaved()` (dashboard: `applyOptimisticStatus({featureRequirementsComplete: true})`), then `navigateToStep({stepKey: STEP.SELECT_SYSTEMS, overrideNavigation: true})`. On error: warning toast, answers stay | |

Select Systems (CR-311552258): `src/pages/selective-systems-step/index.tsx` calls the local hook `src/hooks/useGetPageComponents.ts` (`generateGenericFetchHookWithTtl`, 600000 ms) with `pageId = SELECTIVE_SYSTEM_PAGE_ID`; no `brd-version`. Backend provider: `SelectiveSystemDataProvider`. The task list is `components[0].props` (positional, as in LA).

### Hop 10: review, confirm, lock

| # | Step | Code | Data |
|---|---|---|---|
| 40 | Review step | `FeatureReviewStep` (`src/pages/feature-review-step/index.tsx`) renders Core `WizardReview` with `stepDescriptors` from the components, `resolveStepComponents` through `to-visible-when.ts withVisibleWhen`, `onStepEdit = editStep` from `useEditFeatureConfiguration`, and `onConfirm = openStandaloneReview` | read-only table from the same components and the form values |
| 41 | Gate | `feature-review-step/confirm-gate.ts`: `isConfirmRequirementsDisabled({summaryData, productType, clientOnboardingId, clientOnboardingVersion, isEditRequest, hasValueChanges})` (confirm offered only while BrdIntake waits, not after this session submitted, not when paused) and `isBrdEditLocked` (the BRD is frozen when downstream tasks consumed it; criteria by product type in `constants.ts DISABLE_CRITERIA_BY_PRODUCT_TYPE`; fails closed with no task list) | CR-306169716 |
| 42 | Standalone page | `FeatureStandaloneReviewPage` mounts its own `ComponentConfigProvider` (same `PAGE_COMPONENTS_CACHE_VERSION` defaults and `pageId = featureId`), seeds a form from `hydrateFormValues` twice (defaults, then saved), and renders `StandaloneReview` | `confirmDisabled = !isEditAllowed || isConfirmRequirementsDisabled(...)`; edit permission from `hasBusinessPermission(ACCESS_OPERATION.CAN_EDIT, input.data?.clientBusiness)` |
| 43 | Confirm | `useConfirmFeatureConfiguration().confirm({...})`: needs `workflowExecutionId`; `submitLaunchInput({clientOnboardingID, clientOnboardingVersion, taskId: TaskId.BRD_INTAKE, taskExecutionId, workflowExecutionId, clientOnboardingInput: {...buildStepClientInputs(components, values), LAUNCH_REQUIREMENTS_CONFIRMATION_COMPLETE: "true", BRD_SUBMITTED_BY, BRD_SUMMARY_URL, DOC_HUB_URL}, taskStatus: SUCCESS, editRequest?})`. `editRequest = version === summary.clientOnboardingDraftVersion` | POST `/api/launch/console/submit-launch-input` |
| 44 | Backend submit | `SingleSubmitLaunchInputProcessor`: reads the record by id and version; `clientOnboardingInputValidator.validateClientOnboardingInputs`; if the record is inactive and `editRequest`, deactivates the active record and activates this one; `updateLaunchInputDao.updateClientInputRecord`; for an active non-BrdIntake submit also updates the draft; `publishTaskCompletionMessage` | A new `workflowExecutionId` and `taskExecutionId` are generated when `editRequest` is true |
| 45 | Event | Publishes an `EventListenerNotification` (taskId, statusCode, taskStatus, `isEditRequest`, marketplaceCode, productType) to the SNS topic `LaunchAcceleration.ClientInputUpdateTopicArn` | ORCA marks BrdIntake done and starts the next tasks (the listener side was not read) |
| 46 | After submit | Frontend invalidates `[GET_LAUNCH_INPUT_CACHE_KEY, coId]` and `[GET_LAUNCH_SUMMARY_CACHE_KEY, coId]`, calls `markTaskSubmitted(BRD_INTAKE, coId, version)`, navigates to the dashboard with `state.requestedStep = STEP.ONBOARDING`; the dashboard consumes it once (`applyOptimisticStatus({reviewSubmitted: true})`, `requestStep`) | |
| 47 | Failure paths | `ClientInputValidationException` gives a validation message. `InvalidInputException` (record version moved) evicts the cached components with `removeSessionStorageItem(buildPageComponentsCacheKey({brdVersion: configCacheVersions.brd, clientOnboardingId, clientOnboardingVersion: configCacheVersions.clientOnboarding, pageId}))` and shows "Configuration was updated elsewhere - please review again." Others give a retry message | The eviction uses the provider's placeholder versions, not the submit's |

### Hop 11: edit after submit

| # | Step | Code | Data |
|---|---|---|---|
| 48 | Edit click | `useEditFeatureConfiguration.editStep(stepKey)`: returns `true` at once before submit or when the URL is already on a draft | |
| 49 | Clone | After submit: `useCloneLaunchInput().mutateAsync({clientOnboardingId, clientOnboardingVersion: activeVersion, operationType: OperationType.FEATURE_ADOPTION_EDIT})`, PUT `/api/launch/console/clone-launch-input` | out: `clientOnboardingVersion` of the draft |
| 50 | Backend clone | `ClientLaunchInputReplicatorModule` maps `OperationType.FEATURE_ADOPTION_EDIT` to `FeatureAdoptionClientInputRecordReplicator.modifyClientInputRecord`: `VersionUtil.incrementVersion(version, FEATURE_ADOPTION_EDIT)`, `isActive=false`, sets `CLIENT_ONBOARDING_VERSION`, resets `ONBOARDING_COMPLETE` to "false" if present, sets `ADOPTION_STATUS` to IN_PROGRESS. No onboarding-completion precondition (CR-305630029) | |
| 51 | Point the page at the draft | `setSearchParams` sets the URL `version` to the draft; both providers key off that param and re-seed; summary and launch-input queries are invalidated | |
| 52 | Confirm the draft | Same as hop 10 with `editRequest = true`; the backend swaps active records and the SNS message carries a new workflow execution id | The ORCA side that starts the new run: not read |

Failure paths in this flow: clone failure shows an error toast and cancels navigation; a response without a version does the same.

Sequence:

```
ACS editor -> snapshot pkg -> LADMS JAR + S3 refresher
Browser: FeatureLaunchDashboardPage -> ComponentConfigProvider -> useGetPageComponents
  -> getPageComponents -> GET console/get-page-components
  -> GetPageComponentsHandler -> FeatureAdoptionConfigDataProvider -> AcsFeatureBrdConfigSource
  <- UIComponent[]
Browser: form seed -> FeatureConfigurationStep -> buildDynamicForm -> BrdStepForm -> DynamicForm
  -> TransformGroupFormInputsToComponents -> *Input -> *WithFormHook -> Meridian
  Save -> buildStepClientInputs -> PATCH update-launch-input
  Confirm -> POST submit-launch-input(BRD_INTAKE) -> SNS -> ORCA
  Edit -> PUT clone-launch-input(FEATURE_ADOPTION_EDIT) -> draft -> Confirm(editRequest)
```

Verified in code: DigitalCentralFeatureHubWebsite origin/mainline fe634b2 `src/pages/FeatureLaunchDashboardPage.tsx`, `src/pages/feature-configuration-step/index.tsx`, `src/pages/FeatureStandaloneReviewPage.tsx`, `src/pages/FeatureDetailsPage.tsx`, `src/hooks/use-confirm-feature-configuration.ts`, `src/hooks/use-edit-feature-configuration.ts`, `src/hooks/useGetPageComponents.ts`, `src/pages/feature-review-step/confirm-gate.ts`, `src/pages/selective-systems-step/index.tsx`; Core Components origin/2.0 789bc00 `src/components/react-hook-form/dynamic-form/*`, `src/components/registry/input/*`, `src/components/dashboard/brd-step/brd-step-form.tsx`, `src/utils/filter-client-inputs.ts`; Core Commons origin/mainline 6ef3a5e `src/utils/client-input/build-step-inputs.ts`, `src/utils/visibility/parse.ts`; Facades mainline `src/providers/component-config-provider/provider.tsx`, `utils.ts`, `src/hooks/use-get-page-components/{index,utils,constants,cache-key}.ts`, `src/api/la-data-management-facade.ts`, `src/constants.ts`; DigitalCentralAppCoreComponents origin/mainline d737f92 `src/components/react-hook-form/*-with-form-hook/index.tsx`; LADMS origin/mainline ade9666 `getpagecomponents/GetPageComponentsHandler.java`, `dataproviders/*`, `dagger/*`, `util/AcsDynamicRefresherUtil.java`, `launchinputcreator/LaunchInputCreatorUtils.java`, `submitlaunchinput/SingleSubmitLaunchInputProcessor.java`, `replicator/clientinput/FeatureAdoptionClientInputRecordReplicator.java`, `activity/GetFeatureDetailActivity.java`; read 2026-12-02.

Not verified: the contents of `SingleUpdateLaunchInputProcessor`; the ORCA listener that reacts to the SNS message; the Facades hooks `useGetLaunchInput`, `useUpdateLaunchInput`, `useCloneLaunchInput` (behavior is quoted from the comments in the callers); the `Core Commons` `parseValidationRules` and `collectRequiredGroups` bodies; the live prod ACS snapshot contents.

---

## Flow 3: BRD versioning (`brd_version` pointer, snapshot, fetch at a version, edit, confirm gate)

Trigger: a feature owner publishes a new form version; a client starts, submits or edits a feature launch.

| # | Step | Component, file and function | Data | Built by |
|---|---|---|---|---|
| 1 | Publish a version | ACS: add a new `FeatureBrdConfig` record with a new `clientx_brd_version`, then move `feature_brd_version` in `FeatureRegistryConfig`. Rule from the LLD (section 6): old versions stay and are never edited | two ACS records | Design by nvchinta, LLD PZgUAK3yi2oE |
| 2 | Show the pointer | `GetFeatureDetailActivity` returns `featureBrdVersion` = `acsClient.getFeatureBrdVersion(context)` | CR-304343920 (Sep 11) | nvchinta |
| 3 | Pin at workflow start | `OrcaWorkflowService.startWorkflow`: `brdVersion = ApprovedVersionConfig.findApprovedBrdVersion(stage, workflowName, weblabTreatments).orElse(BRD_VERSION_1_0)`; if the input has a feature id, `FeatureRegistryConfigReader.getBrdVersionFor(featureId, productType)` replaces it when ACS has a value; `buildMetadata(context, resolvedBrdVersion)` writes `{ORCA_WORKFLOW_CONTEXT, BRD_VERSION}` to `WorkflowExecutionDetailsRecord.workflowExecutionMetadata`. The workflow version and BRD version are resolved by two separate calls so they can be dialed up behind different weblabs | CR-293542477 (ACS read, nvchinta); slot and registry CR-298110525 and CR-298718599 (saichinu) |
| 4 | Carry forward | `restartWorkflow` reads the old record, reuses the recorded context, and `carryForwardMetadata` copies `ORCA_WORKFLOW_VERSION` and `BRD_VERSION` to the new record | | CR-282482648 (edit-side reuse, nvchinta) with saichinu's later change |
| 5 | Fetch at a version | Facades `getPageComponents` sends `brd-version` from `ComponentConfigProvider.brdVersion` (default "1.0"); backend passes `request.getBrdVersion()` to `FeatureBrdConfigContext.clientxBrdVersion`. The model says an omitted value means latest | CR-291558800, CR-304967694 | nvchinta |
| 6 | What the page actually sends | Dashboard and standalone review read a `brdVersion` URL param and default to "1.0". Nothing writes that param. `FeatureDetailsPage.test.tsx` (lines 382-386) says the dashboard URL omits `brdVersion` even when ACS returns "2.5", "until a per-feature resolution is added" | CR-307160550 | nvchinta |
| 7 | Cache key includes the version | `la.getPageComponents:<brdVersion>:<coId>:<coVersion>:<pageId>`; `buildPageComponentsCacheKey` rebuilds the string to evict it on a version mismatch | | Facades |
| 8 | Lock | After submit the review is locked behind a controlled Edit action (CR-305048975); `isBrdEditLocked` and `isConfirmRequirementsDisabled` apply LA's task-criteria rule (CR-306169716) | | nvchinta |
| 9 | Edit | Flow 2 hop 11 | clone to a draft record version; `clientOnboardingVersion` (record) is separate from `brdVersion` (form) | Deepika (backend clone), nvchinta (frontend) |
| 10 | Confirm gate | Flow 2 hop 10 steps 41 to 43 | | nvchinta, Rainy (confirm hook) |

Failure paths: ACS failure makes `getBrdVersionFor` return empty, so a launch silently keeps the static "1.0". A pointer moved to a version with no `FeatureBrdConfig` record makes `getComponents` throw `IllegalStateException`, shown as the error alert. Not tested, because only version "1.0" exists in the snapshots I saw.

Sequence:

```
ACS: new FeatureBrdConfig record (v2) -> move feature_brd_version to v2
Start: CreateLaunchInput -> OrcaWorkflowService.startWorkflow -> getBrdVersionFor -> metadata.brdVersion = v2
Read:  GetPageComponents(brd-version = v) -> ACS lookup (feature, productType, ANY, v)   [page sends "1.0" today]
Edit:  CloneLaunchInput -> draft record version; restartWorkflow carries brdVersion forward
```

Verified in code: LaunchAccelerationLambdaCommons origin/mainline d25f2fe `services/orca/OrcaWorkflowService.java`, `services/featureregistry/FeatureRegistryConfigReader.java`, `util/ApprovedVersionConfig.java` (BRD_VERSION_1_0 = "1.0"); Feature Hub fe634b2 as listed in Flow 2; read 2026-12-02. Not verified: any run that uses a second version end to end.

---

## Flow 4: Workflow start (ORCA DAG and BrdIntake)

Trigger: `CreateLaunchInput` with `operationType = FEATURE_ADOPTION`.

| # | Step | Component | Data |
|---|---|---|---|
| 1 | Resolve the workflow name | `FeatureRegistryConfigReader.getWorkflowNameFor(featureId, productType)`, country ANY | `feature_workflow_name`, e.g. `FreeTrialWebSubscription`; missing gives `InvalidInputException` |
| 2 | Write the launch record | `LaunchInputCreatorUtils.writeClientInputs` to `ClientLaunchInput` | |
| 3 | Start ORCA | `publishClientInputUpdateMessage`: for any workflow not in `WorkflowIdUtil.MAGNUM_WORKFLOWS`, `generateWorkflowExecutionIdForOrca`, then `orcaWorkflowService.startWorkflow(...)` with `weblabTreatments`, `featureId`, `countryCode`. The legacy Magnum path (IAP and ALC not yet migrated) instead sends a `DA_INTAKE` notification | `WorkflowExecutionDetails` row |
| 4 | Run on the approved version | `startWorkflow` resolves the context from `ApprovedVersionConfig.findApprovedWorkflowVersion`, falling back to `OrcaUtil.getLiveVersion` with a warning log | context label equals the version number |
| 5 | DAG | `LaunchAccelerationFeatureWorkflowDefinitions src/main/java/com/amazon/orca/definitions/dag/<Workflow>.pdl`: `node BrdIntake { $.results.brdIntake = BrdIntake($.wfInput); }` and every other node lists `dependency: BrdIntake`. 17 `.pdl` files exist; I opened `BorrowWebAlc.pdl` and `CancelFullRefundIap.pdl` | BrdIntake waits for the UI |
| 6 | Task definition | `LaunchAccelerationTaskDefinitions lib/data/taskDefinitions/{beta,prod}/default.ts` entry `[TaskId.BRD_INTAKE]`; per-workflow files spread `LA_DEFAULT_TASKS_BY_ID_BETA[TaskId.BRD_INTAKE]` | |
| 7 | Release | Submit publishes the SNS event (Flow 2 hop 10); ORCA marks BrdIntake done and starts dependants | |

Ship order for a new feature workflow (from memory history 2026-10-27, not from code): task definitions first, then the DAG, then the ACS `feature_workflow_name` row last, because a DAG with no task-definition row stalls.

Verified in code: LADMS `launchinputcreator/LaunchInputCreatorUtils.java`, LambdaCommons `OrcaWorkflowService.java`, FeatureWorkflowDefinitions two `.pdl` files, TaskDefinitions `lib/data/taskDefinitions/*/default.ts` line 453 (search result), read 2026-12-02. Not verified: the 14-day SLA and EVENT_WATCHER settings (prep doc), the ORCA listener.

---

## Flow 5: Caching on both sides

| Layer | What is cached | Freshness | Code |
|---|---|---|---|
| Browser, React Query plus sessionStorage | The GetPageComponents response per key `[brdVersion, coId, coVersion, pageId]` | `staleTime` 600000 ms; hydrated from storage on mount | Facades `use-get-page-components/utils.ts`, `constants.ts` |
| Browser, GetLaunchInput | Saved answers; written through after Save with `setLaunchInput(..., {refreshTtl: true})`; invalidated after Submit and Clone | same persistence layer; TTL restarts on write-through | `feature-configuration-step/index.tsx`, `use-confirm-feature-configuration.ts` |
| Browser, form memo | `buildDynamicForm` result memoized on `config` identity | per render of the step | `useMemo` in `FeatureConfigurationStep` |
| Browser, Select Systems | local hook with its own 10-minute TTL | 600000 ms | `src/hooks/useGetPageComponents.ts` |
| Lambda, ACS snapshot | Offline snapshot in the JAR; optional S3 refresher polls every 60 s; `fallbackToLocalConfigs(true)` so a broken grant degrades silently to the bundled snapshot | 60 s (the Javadoc says the effective cadence follows invocation rate because Lambda freezes the refresher thread) | `AcsDynamicRefresherUtil` |
| Lambda, supported page ids | `Suppliers.memoize` per container; `DataProviderFactory` map built at startup | until the container recycles | `AcsFeatureBrdConfigSource`, `DataProviderFactory` |
| Lambda, LA base JSON | `baseComponentsCache` and `productOverridesCache` loaded in the `FeatureRegistryDataProvider` constructor | until the container recycles | `FeatureRegistryDataProvider` |

Stale-form window (inferred from the numbers above): a form change reaches a browser within about 10 minutes plus the refresher interval; a brand-new feature id needs a new Lambda container. A published version is not edited, so submitted launches are not affected. The prep doc gives "about 11 minutes".

Verified in code: files above, read 2026-12-02.

---

## Flow 6: Compliance components path and its latency jump (LA BRD only)

| # | Step | Detail |
|---|---|---|
| 1 | Every `brd-inputs` request calls `fetchComplianceDefinition(launchInputs)` | Needs `PRODUCT_TYPE` and `MARKETPLACE_NAME` in the launch inputs; if either is missing it returns empty and continues |
| 2 | `GetComplianceDefinitionActivity.getComplianceDefinition` is called in process | One extra API call per page load; failure is logged and ignored |
| 3 | `generateComplianceComponents` maps each `ComplianceDecisionEntity` attribute to one `UIComponent` (one per attribute) and appends them after the base and override components | They render in the Business Setup section through the compliance path in `BrdStepForm` (`complianceDefinition` prop to `ComplianceDefinition`), and `buildStepClientInputs` folds the captured compliance inputs into the save for that step |
| 4 | Latency effect (prep doc 7.3) | Daily p50 was 8 to 11 ms on Dec 3 to 26, 2025, and 400 to 800 ms from Dec 27. On Dec 29 compliance calls rose from 2 to 69 a day to 510, about 1.05 to 1.09 per GetPageComponents call on four days, with compliance p50 577 ms against 601 ms for the page call. Beta split: 7 ms for feature pages (no compliance call) against 1,334 ms for `brd-inputs` |

Feature pages never call compliance, because `FeatureAdoptionConfigDataProvider` does not.

Verified in code: LADMS `dataproviders/FeatureRegistryDataProvider.java` (steps 1 to 3), `dataproviders/FeatureAdoptionConfigDataProvider.java` (no compliance call), Commons `build-step-inputs.ts` (compliance fold-in), Core `brd-step-form.tsx`. Step 4 numbers are from the prep doc; I did not re-run the metrics.

---

## Flow 7: Country ANY migration and the ACS query-space incident

Trigger: ACS opened ticket D571469421 on Nov 1, 2026: the FeatureBrdConfig query space was over the 100,000 limit.

| # | Step | Detail | CR |
|---|---|---|---|
| 1 | Cause | The offline client only answers lookups that were pre-built. Query sets (CR-292765628, Jul 28) let country lookups fall back to ANY, so ACS pre-built each record for about 251 countries although every record is stored under ANY | July design (nvchinta) |
| 2 | Code change | `FeatureAdoptionConfigDataProvider` passes `FeatureRegistryConstants.ANY_BUSINESS_COUNTRY_CODE`; other registry lookups send ANY too | CR-318864182 (LADMS 689f082, Nov 2) |
| 3 | Pins | Devo query spaces for FeatureBrdConfig and FeatureRegistryConfig pinned to `acs_business_country_code = ["ANY"]` | CR-318867696 and CR-318867776 (Nov 2, 20:57 UTC per prep doc) |
| 4 | Missed caller | Commons `FeatureRegistryConfigReader` still sent a real country; changed to `ANY_BUSINESS_COUNTRY_CODE = "ANY"` (the class comment says every record is stored under ANY, the offline client has no hierarchical fallback) | CR-319209174 (Commons 8d75df4, LADMS 298d921, Nov 3) |
| 5 | Prod | The user answered on 2026-11-04 that the prod pin comes with the devo-to-prod sync. On 2026-11-05 prod pin CRs CR-319956037 and CR-319956126 were raised and waited on the user's approval (memory history). Merged or not: not found | |
| 6 | Order rule | Code first, pin second, because ANY was already a valid key. Pinning first would make real-country lookups miss | prep doc Q25 |

Failure path: after the devo pin and before CR-319209174 deployed, any caller that still sent a real country would miss. At least one beta CreateLaunchInput failed in that window: memory history 2026-11-03 records "No workflow name in ACS for featureId=pause_and_resume productType=Subscription_AmazonWallet countryCode=BR" at 19:17:42-45, and the user was still testing CR-319209174 with SAM local at 20:03. How many failed and for how long: not found.

Sequence:

```
Nov 1  ACS ticket: query space > 100K
Nov 2  LADMS: send ANY (CR-318864182) -> pin devo query spaces (CR-318867696, CR-318867776) -> ticket resolved
Nov 3  Commons reader: send ANY (CR-319209174)
Nov 5  prod pin CRs raised (CR-319956037, CR-319956126); status not found
```

Verified in code: LambdaCommons `FeatureRegistryConfigReader.java` (ANY on both lookups), LADMS `FeatureAdoptionConfigDataProvider.java` (ANY constant), read 2026-12-02. Other facts from the CRs, the prep doc and memory history.
