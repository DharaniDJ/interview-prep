# DigitalCentralAppCoreComponents

| Field | Value |
|---|---|
| What it is | Reusable Meridian-based React components, hooks and providers for tenant apps on the Digital Central website |
| Project | Federated KB |
| Language / build | TypeScript React library (NpmPrettyMuch 1.10, NodeJS 24.x, Storybook, Jest) |
| Created | 2024-07-30 |
| Last commit | 2026-11-20 (4629f9cb) on HEAD branch 2.0 |
| Branches | 2.0 (HEAD), mainline, MetricsTest, MetricsTest2, backup-nvchinta-branch-0 |
| Owners | Bindle DigitalCentralApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | DigitalCentralApplication, DigitalCentralFeatureHubWebsite, LaunchAccelerationApplication, DigitalCentralNavbar, DigitalCentralPlayground, AccountingLibraryProvisioningApplication, BusinessInsightsConsole, DigitalCatalogStudio, DigitalVendorPaymentsDashboardWebsite, DoxDPPRWebsite, MosaicHubPages, PixarAllPromotionsApp, PixarFileManagementApp, PixarPromotionDetailsApp, PromosAIAppWebsite (all /development; latest build 2.0.4591.0) |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Component library "for tenant teams building applications on the Digital Central Website", built with the Meridian library (repo description). It contains layout components (app layout, access-denied and dead-end layouts, tenant and business access layouts), tables (async, sortable, selectable and expandable), react-hook-form wrappers, cards (including to-do cards), filters, a dashboard wizard, carousel, pagination, toaster and diff components. Hooks include use-ask-parker, use-search, use-get-capabilities and use-get-user-permissions, plus metrics hooks. A DigitalCentralPermissionsProvider supplies permission context. Many Digital Central apps consume it, per the version sets.

## Layout
```
.crux_dry_run_build  .crux_template.md  .gitignore  AGENTS.md  AUTOSDE.yaml
COMPONENT_DOCUMENTATION.md  SUB_COMPONENT_DOCUMENTATION_STATUS.md  Config  README.md
package.json  package-lock.json  jest.config.ts  jest.setup.ts  eslint.config.js  tsconfig*.json
.husky/  .storybook/ (main.ts, preview.ts)  assets/ (category SVG icons)
src/
  index.ts constants.ts logger.ts metrics.ts README.md
  @types/ __tests__/ api/ images/ tokens/ utils/
  components/ access-control  box  button  cards  carousel  dashboard-wizard  diff  divider  error  filters
              heading  layout  link  list  loader  pagination  react-hook-form  section  table  text  toaster
  hooks/      metrics  use-ask-parker  use-get-business-groups  use-get-capabilities  use-get-capability
              use-get-user-alias  use-get-user-permissions  use-local-storage  use-search  use-session-storage
              use-synced-state  use-tab-visibility-observer
  providers/  digital-central-permissions-provider/
```

## Key files
| Path | What it does |
|---|---|
| src/index.ts | Library exports |
| src/components/layout/digital-central-app-layout | Digital Central app layout |
| src/components/layout/app-landing-page | App landing page layout |
| src/components/layout/tenant-access-layout | Tenant access gate layout |
| src/components/layout/business-access-layout | Business access gate layout |
| src/components/table/async-table-layout | Async table layout |
| src/components/table/table-with-expandable-rows | Table with expandable rows |
| src/components/cards/to-do-cards | To-do cards |
| src/components/dashboard-wizard | Dashboard wizard (provider, navigation, steps) |
| src/components/filters | Filters and filters provider |
| src/components/react-hook-form | react-hook-form field wrappers and validations |
| src/hooks/use-ask-parker | Hook for asking Parker |
| src/hooks/use-search | Search hook |
| src/hooks/use-get-capabilities | Fetch capabilities |
| src/hooks/use-get-user-permissions | Fetch user permissions |
| src/providers/digital-central-permissions-provider/index.tsx | DigitalCentralPermissionsProvider |
| src/hooks/metrics | Session activity and stopwatch metric hooks |
| COMPONENT_DOCUMENTATION.md | Component documentation |
| .storybook/main.ts | Storybook config |
| Config | Brazil config (npm-pretty-much) |

_Descriptions come from file names, the README and AGENTS.md; source bodies were not read._

## Dependencies
Config: NpmPrettyMuch 1.10, NodeJS 24.x; Brazil deps DigitalCentralAppCoreCommons 1.0, DigitalCentralRegistryTypescriptModel 1.0, DigitalCentralServiceTypescriptModel 1.0, DigitalCentralSearchServiceTypescriptModel 1.0.
package.json dependencies: @amzn/digital-central-app-core-commons ^1.0.0, digital-central-registry-model, digital-central-search-service-typescript-model, digital-central-service-model, katal-logger ^1.3.2, katal-metrics ^2.2.2, katal-metrics-driver-sushi, katal-metrics-mons, axios ^1.7.2, axios-retry, embla-carousel-react ^8.6.0, react-markdown ^10.1.0, react-cookie ^7.2.0, usehooks-ts ^3.1.0, lodash helpers.
Peer: @amzn/meridian ^8.5.0, @amzn/meridian-tokens ^8.5.0, react ^18.2.0, react-dom, react-hook-form ^7.51.5, react-router-dom ^6.27.0, date-fns ^3.6.0.

## README
# DigitalCentralAppCoreComponents - `@amzn/digital-central-app-core-components`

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

## Prequisites
If using any of the form components that rely on the `react-hook-form` library in your 
application, you will need to update your webpack configuration. Webpack as part of the 
bundling process, renames references from `react-hook-form` to `react_hook_form` which breaks 
the imports in this library. To address the issue, simply add the following configuration to the 
resolve configuration in your webpack config file:

```
module.exports = {
  resolve: {
    alias: {
      'react-hook-form': require.resolve('react-hook-form')
    },
  },
}
```

## Storybook Testing
More documentation about storybook testing can be found [here](https://storybook.js.org/).

To run the storybook server to view your components run:
```
npm run storybook
```

## Linting
Linting is executed automatically as part of the `build` script. If there are linting errors,
the majority of errors can be fixed by running:

```
npm run lint -- --fix
```

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-11-20 | khshort | 4629f9cb | Support expandable rows in DataTable and AsyncExoticTable |
| 2026-11-18 | nvchinta | e785aac0 | fix(filter): Match filter menu choices against whole card tags |
| 2026-11-12 | nitsekar | 9b809d41 | 2.0: Add new context function to the DigitalCentralPermissionsProvider that lets clients fetch business profile attributes for the selected business |
| 2026-11-12 | nitsekar | 96c03bce | Add new context function to the DigitalCentralPermissionsProvider that lets clients fetch business profile attributes for the selected business |
| 2026-11-12 | nitsekar | a9d89681 | Update the logic to check marketplace specific permissions, to adhere to the updated type |
| 2026-11-04 | khshort | bf2fc098 | Fix ButtonWithLoader width collapse during loading |
| 2026-10-30 | hankaizy | 04e66643 | Let array inputs render a per-row label accessory |
| 2026-10-28 | nvchinta | 8d00d0b9 | Support rules and error messages on CheckboxWithFormHook |
| 2026-10-26 | khshort | 6b0346cc | Import shared LA front-end AutoSDE review rules |
| 2026-10-14 | hankaizy | d5ccf5f2 | fix NITs |
| 2026-10-14 | hankaizy | cb976068 | Add a leading accessory slot to BasicFormComponent's header |
| 2026-10-09 | khshort | e48da8c4 | Add generic headerAccessoryTag and footer slots to BasicFormComponent |
| 2026-10-01 | khshort | b770c2b1 | Add CodeBox and CopyContentButton; migrate markdown rendering to markdown-to-jsx |
| 2026-09-30 | khshort | 49d5b3dc | Add ExoticTableWithPreferences and extract shared filtered/paginated table primitives |
| 2026-09-29 | khshort | 1156f5cb | Add table-preferences component with tests and stories |
| 2026-09-29 | jianyume | b9af9e89 | Refresh a lapsed TTL cache when the tab becomes visible again |
| 2026-09-15 | khshort | e919f9f8 | Add optional dynamicContent slot to app layout side menu |
| 2026-09-03 | jainrain | fe0ec254 | Add noopener,noreferrer to window.open external navigations |
| 2026-09-03 | jainrain | 4a7541fb | Group Navigate-to-Bindle with owner links in business access modal |
| 2026-09-03 | jainrain | 2e4a364b | Force SearchableSelectWithFormHook to stay single-select |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralAppCoreCommons |
| Package | DigitalCentralRegistryTypescriptModel |
| Package | DigitalCentralServiceTypescriptModel |
| Package | DigitalCentralSearchServiceTypescriptModel |
| Package | DigitalCentralFeatureHubWebsite (inferred from version set name) |
| Package | LaunchAccelerationApplication (inferred from version set name) |
