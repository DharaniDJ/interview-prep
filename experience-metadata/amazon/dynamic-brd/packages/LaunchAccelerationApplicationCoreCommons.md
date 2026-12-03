# LaunchAccelerationApplicationCoreCommons

| Field | Value |
|---|---|
| What it is | Shared constants, types, registries and utilities used by the LA Core Components and Website packages (npm @amzn/launch-acceleration-application-core-commons) |
| Project | Dynamic BRD |
| Language / build | TypeScript library (NpmPrettyMuch, Vitest, dual CJS/ESM build configs) |
| Created | 2026-08-05 |
| Last commit | 2026-12-02 (a208a859) |
| Branches | agenticWorkflow, backup-nvchinta-legal-review-poc-card, mainline |
| Owners | Bindle LaunchAccelerationApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | 1.0 (2 version sets) DigitalCentralFeatureHubWebsite/development LaunchAccelerationApplication/development  (primary: LaunchAccelerationApplication/development) |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Per the repo description, this package holds shared constants and types used by the LA Core Components and Website packages. Its source holds reference data (country, currency, documents, routing), registries (marketplace, product type, seller of record, page components, technical inputs), shared types and utilities for client input, visibility, validation, selective system, task and wave handling. The technical-inputs registry has per-area review definitions (commerce, CX, payments, tax, FRK, EPIC onboarding and UAT).

## Layout
```
./: .crux_dry_run_build, .crux_template.md, .gitignore, AUTOSDE.yaml, Config, README.md, eslint.config.cjs, package-lock.json, package.json, setup_acs_config.sh, tsconfig.build.cjs.json, tsconfig.build.esm.json, tsconfig.build.json, tsconfig.json, vitest.config.ts
.husky/: pre-commit
src/: index.ts
src/: index.ts
src/reference/country: country-codes.ts, index.ts
src/reference/currency: currency-codes.ts, index.ts
src/reference/documents: constants.ts, documents.ts, index.ts, types.ts
src/reference: index.ts
src/reference/regen: index.ts, regen.ts
src/reference/routing: index.ts, routing.ts, utils.ts
src/registry/dashboard-step: index.ts, utils.ts
src/registry: index.ts
src/registry/marketplace: index.ts, registry.ts, resolver.ts, utils.ts
src/registry/page-components: helpers.ts, index.ts, registry.ts, step-descriptors.ts, traverse.ts
src/registry/page-components/sections: additional-features.ts, billing-details.ts, bundle-combo.ts, business-setup.ts, pricing-and-promotions.ts, product-plans.ts, purchase.ts, signup-and-discovery.ts, subscription-management.ts, types.ts
src/registry/product-type: index.ts, registry.ts, utils.ts
src/registry/seller-of-record: index.ts, registry.ts, utils.ts
src/registry/technical-inputs/accounting-uat: review.ts
src/registry/technical-inputs/commerce-onboarding: asin.ts, da-onboarding.ts, dpp-onboarding.ts, email-suppression.ts, external-refund.ts, general-ledger.ts, merchant-id.ts, options.ts, review.ts, spid.ts, subs.ts, subscription-renewal-callback.ts, weblab.ts
src/registry/technical-inputs/cx-onboarding: constants.ts, options.ts, pause-yms.ts, review.ts, yms-website-display.ts, yms-widget.ts, yms.ts
src/registry/technical-inputs/cx-uat: review.ts
src/registry/technical-inputs: derive-review.ts, index.ts, registry.ts, utils.ts
src/registry/technical-inputs/epic-onboarding: review.ts
src/registry/technical-inputs/frk-onboarding: review.ts
src/registry/technical-inputs/launch-readiness: pvc-weblabs.ts, review.ts
src/registry/technical-inputs/launch-requirements: review.ts, string-translations.ts
src/registry/technical-inputs/payment-onboarding: components.ts, review.ts
src/registry/technical-inputs/payments-uat: review.ts
src/registry/technical-inputs/requirements-automation: review.ts, sor-input.ts
src/registry/technical-inputs/service-configuration: constants.ts, maps-config-input.ts, review.ts
src/registry/technical-inputs/tax-onboarding: review.ts
src/registry/technical-inputs/tax-uat: review.ts
src/types/business: index.ts, types.ts
src/types/dashboard-step: index.ts, types.ts
src/types/dashboard: index.ts, types.ts
src/types/dynamic-inputs: index.ts, types.ts
src/types: index.ts
src/types/launch-input-field: index.ts, types.ts, values.ts
src/types/launch-input: index.ts, types.ts
src/types/product-type: index.ts, types.ts
src/types/review: index.ts, types.ts
src/types/selective-system: index.ts, types.ts
src/types/seller-of-record: index.ts, types.ts
src/types/technical-inputs: index.ts, types.ts
src/types/to-do-cards: index.ts, types.ts
src/types/visibility: index.ts, types.ts
src/utils/brd-extraction: flagged-questions.ts, index.ts, types.ts
src/utils/bundle-messages: constants.ts, index.ts, page-config.ts, parse.ts, types.ts, utils.ts
src/utils/client-input: build-client-onboarding-input.ts, build-collection-inputs.ts, build-step-inputs.ts, client-onboarding-version.ts, coerce-boolean-inputs.ts, constants.ts, index.ts, keyed-client-inputs.ts, merge-client-launch-inputs.ts, multi-select-value.ts, parse-array-input.ts, resolve-empty-client-input.ts, sor-submit-values.ts, task-overrides.ts, types.ts
src/utils/coercion: coercion.ts, index.ts
src/utils/compliance: constants.ts, index.ts, launch-inputs.ts
src/utils/creation: creation.ts, index.ts
src/utils/date: date.ts, index.ts
src/utils: index.ts
src/utils/json: convert-to-valid-json.ts, index.ts
src/utils/non-standard: index.ts, parse.ts
src/utils/selective-system: constants.ts, dependencies.ts, index.ts, model.ts, payload.ts, selection.ts, toast.ts
src/utils/task: constants.ts, index.ts, needed-by.ts, submitted-ui-tasks.ts
src/utils/validation: constants.ts, index.ts, parse.ts, required-group.ts, types.ts
src/utils/visibility: collect.ts, evaluate.ts, index.ts, parse.ts, types.ts
src/utils/wave: country-completion.ts, country-exception-changes.ts, country-exception-diff-cards.ts, country-exceptions-save.ts, index.ts, launch-details.ts, task-entries.ts
```

## Key files
| Path | What it does |
|---|---|
| src/index.ts | Library entry point |
| src/registry/technical-inputs/registry.ts | Technical inputs registry |
| src/registry/technical-inputs/derive-review.ts | Derives review data for technical inputs |
| src/registry/technical-inputs/commerce-onboarding/ | Commerce onboarding inputs (asin, da-onboarding, dpp, general-ledger, merchant-id, spid, subs, weblab) |
| src/registry/technical-inputs/cx-onboarding/ | CX onboarding inputs (yms, pause-yms, yms-widget, yms-website-display) |
| src/registry/page-components/registry.ts | Page components registry |
| src/registry/page-components/sections/ | Section definitions: additional-features, billing-details, bundle-combo, business-setup, pricing-and-promotions, product-plans, purchase, signup-and-discovery, subscription-management |
| src/registry/marketplace/ | Marketplace registry and resolver |
| src/registry/product-type/registry.ts | Product type registry |
| src/registry/seller-of-record/registry.ts | Seller of record registry |
| src/registry/dashboard-step/ | Dashboard step registry |
| src/reference/country, currency, documents, routing, regen | Reference data and routing |
| src/types/ | Shared types: business, dashboard, dashboard-step, dynamic-inputs, launch-input, launch-input-field, product-type, review, selective-system, seller-of-record, technical-inputs, to-do-cards, visibility |
| src/utils/client-input/ | Builds client onboarding input (build-client-onboarding-input.ts, merge-client-launch-inputs.ts) |
| src/utils/visibility/ | Visibility collect, evaluate, parse |
| src/utils/validation/ | Validation parse and required-group |
| src/utils/selective-system/ | Selective system model, selection, payload, dependencies |
| src/utils/wave/ | Wave country completion, country exceptions, launch details |
| src/utils/brd-extraction/flagged-questions.ts | BRD extraction flagged questions |
| setup_acs_config.sh | ACS config setup script (purpose not read) |
| vitest.config.ts | Vitest config |

## Dependencies
not shown

## README
# LaunchAccelerationApplicationCoreCommons - `@amzn/launch-acceleration-application-core-commons`

The NPM package name should always start with `@amzn/` to cleanly separate from
public packages, avoid accidental publish to public repository, and allow
publishing to CodeArtifact.

The package is built with
NpmPrettyMuch [wiki: NpmPrettyMuch / GettingStarted / v1]
and allows using internal (first-party) dependencies as well as external
npmjs.com packages.

Add registry dependencies with `brazil-build install` exactly the same as [`npm
install`](https://docs.npmjs.com/cli-commands/install.html). You can check
latest state of external dependencies on [internal link removed: npmpm.corp]
Important: always use `brazil-build` wrapper for npm, using `npm` directly will
use the public registry instead of the internal registry.

Add brazil packages that build npm packages to the `dependencies` or
`test-dependencies` sections in the Config file,  then add a `*` dependency or
devDependencies to package.json. You should match `test-dependencies` with
`devDependencies`, and normal `dependencies` with `dependencies`.

NpmPrettyMuch 1.1 has special behavior for running tests during build. The
option `"runTest": "never"` disabled this and instead tests are wired up in
`prepublishOnly`. NpmPrettyMuch will invoke `prepublishOnly` and everything can
configured in there the [same as with external
npm](https://docs.npmjs.com/misc/scripts). Files to published are configured
using [`files` in
`package.json`](https://docs.npmjs.com/configuring-npm/package-json.html#files).
The option `ciBuild` uses [`npm
ci`](https://docs.npmjs.com/cli-commands/ci.html) instead of `npm install` and
results in faster install times and guarantees all of your dependencies are
locked appropriately.

This package is setup as a library.
 - It generates .d.ts type files
   - tsconfig.json `declaration: true`
 - It declares library entry points in package.json
   - `exports` for modern runtimes
   - `main` for legacy runtimes
 - It includes compiled .js, .d.ts, and .js.map in dist in the published module
   - `files` in package.json

[wiki: Users / Calebev / JavaScriptPackaging]

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-12-02 | jianyume | a208a859 | Correct where the YMS widget class default comes from |
| 2026-12-02 | nvchinta | c2b7fea7 | feat(business): add isCustomWorkflow check for custom-workflow businesses |
| 2026-12-01 | sandyvpa | 3299b395 | Swap the Tax Planning and TEB intake link labels on the review |
| 2026-12-01 | nitsekar | 5247e950 | [BugFix] Remove the EMP lowest supported price component for AMP launches |
| 2026-11-30 | hankaizy | c87f8d45 | Flag web subscription Payment Methods as a wave country-exception unit |
| 2026-11-30 | jianyume | 9eda9090 | Make every wave BRD group and optional field with children a country-exception unit |
| 2026-11-25 | nvchinta | b257f2f2 | feat(technical-inputs): Gate DA System Onboarding sections on the launch's product type |
| 2026-11-25 | hankaizy | 4302174c | Label Product Plans for summaries like the wave exception banner |
| 2026-11-25 | hankaizy | 256bb69b | Show a wave draft's changes on 2.1 Review, per country too |
| 2026-11-25 | nitsekar | 4658b982 | Add payment method selector to the TVOD BRD |
| 2026-11-24 | jianyume | f5444e99 | Add buildWaveLaunchDetailsTasks for a wave's Launch Details |
| 2026-11-24 | nitsekar | 7cbde091 | Add a review-only collection component, to be used to render collections like TVOD Tax Classification Codes, which are used on the review page alone |
| 2026-11-23 | nitsekar | bf070fe0 | Add separate select components for SOR and CAE functional currency codes, as requested by the accounting POC |
| 2026-11-23 | jianyume | e2862dc9 | Remove the unused TaskDefinition.waveScope field |
| 2026-11-23 | nitsekar | 5b0b9aa8 | Add a new to-do card and dynamic inputs for MAPS Config Inputs |
| 2026-11-23 | nvchinta | feee945b | feat(product-plans): Add a testId field prop and keep name-input on the Plan Name column |
| 2026-11-20 | hankaizy | 1d0eba0a | Clear a field's removed wave country exceptions on save |
| 2026-11-20 | nitsekar | 9d8e8741 | Update the business setup form to not render PTC for TVOD, and add a new read-only PTC component in the purchase form |
| 2026-11-20 | jianyume | dcde9ce2 | Add wave to-do task aggregation across child launches |
| 2026-11-19 | nitsekar | 4250cb40 | Restrict the set of valid currency codes for settlement and functional currency, based on the FLAT requirements source of truth |

## Links found
| Kind | ID or name |
|---|---|
| Package | LaunchAccelerationApplicationCoreComponents |
| Package | LaunchAccelerationDataManagementServiceModel |