# DigitalCentralConsoleRegistryWebsite

| Field | Value |
|---|---|
| What it is | Admin Console website (DigitalCentralConsoleRegistry) for registering capabilities and knowledge bases |
| Project | Federated KB |
| Language / build | TypeScript React (Katal, Webpack, NpmPrettyMuch, Jest, Cypress) |
| Created | 2025-02-04 |
| Last commit | 2026-09-07 (a772f6bc) |
| Branches | mainline (HEAD), tags |
| Owners | Bindle DigitalCentralConsoleRegistry; owner bisib; team DA-Launch-Acceleration |
| Version sets | DigitalCentralConsoleRegistry/development (latest build 1.0.709.0) |
| Pipelines | DigitalCentralConsoleRegistry (inferred from version set name) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
React admin console built on the Katal framework (per README: "the Admin Console (DigitalCentralConsoleRegistry)"). The source has pages for a capabilities table, capability create and edit, a knowledge base dashboard, KB detail, KB registration, adding data sources (S3 bucket form) and a capability summary. Calls to backends go through DigitalCentralRegistryFacade and DigitalCentralServiceFacade in src/api. Recent commits add a bucket region selector, a Sync Now button and an optional Display Name on the capability edit form.

## Layout
```
.husky/  __mocks__/@amzn/  browser-tests/nightwatch/  configuration/  cypress/  public/  scripts/  translations/
Config  README.md  package.json  webpack/babel/jest/eslint/tsconfig files  AGENTS.md  AUTOSDE.yaml
configuration/ configUtils.js  panther.cfg  prepare-cdk-files.js  webpack.config.js
src/
  index.tsx constants.ts helpers.ts logger.ts metrics.ts index.scss
  api/        DigitalCentralRegistryFacade.ts  DigitalCentralServiceFacade.ts  apiUtils.ts  publishMetricsAfterRequest.ts  types.ts
  components/ AdminLandingPage.tsx  App.tsx  AppInitWrapper.tsx  RedirectLandingPage.tsx  routes.tsx
    admin-console/ add-sources/  capabilities-table/  create-capability/  edit-capability/
                   kb-dashboard/  kb-detail/  register-kb/  summary-page/
  hooks/      getCapability.ts  useGetUserAlias.ts  useKbPermissions.ts
  i18n/pages/ homepage.puff.json
  images/ logo.png
```

## Key files
| Path | What it does |
|---|---|
| src/index.tsx | App entry |
| src/components/App.tsx | Root component |
| src/components/routes.tsx | Route table |
| src/components/AppInitWrapper.tsx | App initialization wrapper |
| src/components/AdminLandingPage.tsx | Admin landing page |
| src/components/admin-console/capabilities-table/RegisteredCapabilitiesTable.tsx | Table of registered capabilities |
| src/components/admin-console/create-capability/CapabilityRegistrationForm.tsx | Capability registration form |
| src/components/admin-console/edit-capability/EditCapabilityComponents.tsx | Capability edit form components |
| src/components/admin-console/kb-dashboard/KbDashboardTable.tsx | KB dashboard table |
| src/components/admin-console/kb-detail/KbDetail.tsx | KB detail page |
| src/components/admin-console/kb-detail/SourcesTable.tsx | KB sources table |
| src/components/admin-console/register-kb/RegisterKbForm.tsx | KB registration form |
| src/components/admin-console/add-sources/AddSourcesForm.tsx | Add data sources form |
| src/components/admin-console/add-sources/S3BucketForm.tsx | S3 bucket source form |
| src/components/admin-console/summary-page/CapabilitySummary.tsx | Capability summary page |
| src/api/DigitalCentralRegistryFacade.ts | Facade for the Registry API |
| src/api/DigitalCentralServiceFacade.ts | Facade for the Digital Central service API |
| src/hooks/useKbPermissions.ts | KB permission hook |
| configuration/webpack.config.js | Webpack config |
| configuration/prepare-cdk-files.js | Prepares files for the CDK package |
| package.json | Scripts and dependencies |

_Descriptions come from file names, the README and AGENTS.md; source bodies were not read._

## Dependencies
package.json: @amzn/digital-central-app-core-components ^1.0.0, @amzn/digital-central-app-core-facades ^1.0.0, @amzn/digital-central-registry-model ^0.0.1, @amzn/digital-central-service-model ^0.0.1, @amzn/katal-components, katal-react, katal-webpack-plugin, katal-logger ^1.3.2, katal-metrics ^2.2.2, @amzn/meridian ^8.5.0, @amzn/arb-tools ^0.4.0, react ^18.2.0, react-router-dom ^6.23.0, react-hook-form ^7.51.5, react-error-boundary ^5.0.0.
Test: jest, cypress, katal-cypress-test-utils, katal-nightwatch-helpers, katal-testing-library.

## README
# DigitalCentralConsoleRegistryWebsite

This is the base package for the Admin Console(DigitalCentralConsoleRegistry), built using the Katal framework
application using the Katal framework. It comes with a basic set of
Webpack configuration that allows for local/mons development as well as
generating minified/transpiled assets.

## Build Targets

Build targets can be run as `brazil-build <target>`. If the target
conflicts with a built-in npm command (such as build), you will have to
run it as `brazil-build run <target>`.

| Target | Description |
|---|---|
| clean | Remove the build directory |
| build | Generate a production build containing all the assets that will end up in your S3 bucket as part of your pipeline |
| createmons | Create a new mons application configuration. |
| listcloudformationoutputs | List the outputs from CloudFormation for your AWS accounts. |
| test | Run unit tests w/ coverage. Automatically called with brazil-build. |
| test-watch | Automatically re-run tests whenever a file changes |
| browser-test | Run selenium tests |
| browser-test-local | Run selenium tests on your local dev server |
| browser-test-* | selenium test aliases you can set up for various domain/realm configurations |
| cypress | Run cypress integration tests. Find documentation on using cypress [here](https://docs.cypress.io/guides/overview/why-cypress.html). |
| cypress-beta | Run cypress tests against deployed website assets. Feel free to add more build targets for other stages |
| cypress-headless-beta | Run cypress tests in non-interactive mode (such as ToD, cloud desktop) |
| server | Start a local server that works without the use of mons cookie overrides. |
  | mons-server | Start a server that is expected to be served through mons. Set the mons cookie override to point to your local server |

## Development

This package is built using
NpmPrettyMuch [package NpmPrettyMuch] so
running `brazil-build` is essentialy an alias to `npm`. After checking
out this package, run `brazil-build install` to install all npm
dependencies. You may see a few warnings from npm, but these are
expected and can be ignored. Then run `brazil-build server` to start the
`webpack-dev-server`, which will spin up a development build,
automatically open your browser, and watch the filesystem for changes to
your project and reload the page whenever you make changes.

**NOTE**: `NpmPrettyMuch` requires BrazilCLI 2.0 to run. See [Brazil 2.0
installation
instructions]([wiki: BrazilCLI_2.0 / GettingStarted])
for mor information.

## Absolute Imports

This project is configured to use [webpack's alias feature](https://webpack.js.org/configuration/resolve/#resolve-alias).
This means that instead of importing your modules relative to the current file,
they can be imported relative to the `src/` directory. For example, if you have
a file at `src/js/some/nested/directory/myModule.js` and you want to import
`src/js/myOtherModule.js`, you can use
`import myOtherModule from 'src/js/myOtherModule';` instead of
`import myOtherModule from '../../../myOtherModule';`.

## Localization

[wiki: I18N-Eng / Products / AmazonResourceBundle / JS_UserGuide]

## TypeScript

TypeScript support is enabled by default, and settings can be
modified in `tsconfig.json`. TypeScript source files should end
with a `.ts` file extension. Type checking is enabled for `.js` files
by default as well, and uses jsdoc type annotations to infer types.
If you do not want `.js` files type checked, change `checkJs` to `false` in
your `tsconfig.json` file.

Type checking is done in development through the
[fork-ts-checker-webpack-plugin](https://github.com/Realytics/fork-ts-checker-webpack-plugin).
By default, type checking is done synchronously with babel compilation,
which allows type errors to be included in the dev server's error
overlay. However, in substantially large projects, type checking may
take longer than babel. In this case, set `ForkTsCheckerWebpackPlugin`'s
`async` flag to `true` in `./configuration/webpack.base.config.js` to
speed up development build times, at the cost of losing type errors in
the dev server error overlay. Type errors will still be printed to the
console and fail the build.

TypeScript support through Babel is slightly different than through the
TypeScript compiler, and so there are a few differences to take note of:

* Normal import syntax (`import moment from 'moment';`) IS supported
  instead of TypeScript's usual syntax (`import * as moment from 'momemt';`).
* Angle bracket type assertions are NOT supported. Us `as` assertions.
* Constant enums are NOT supported
* Namespaces are NOT supported

To remove typescript from your project:

* Remove `ForkTsCheckerWebpackPlugin` from
  `./configuration/webpack.base.config.js`
* Set `checkJs` to `false` in `tsconfig.json`
* Rename `*.ts` files `*.js`
* Remove type annotations from `*.js` files

## Directory Structure

* `configuration`
  * Webpack related build configuration
* `src`
  * Source files, including `js`, `jsx`, `ts`, `tsx`, `css`, and `html`.
* `test`
  * `browser-tests`
    * Nightwatch browser tests
  * `unit-tests`
    * Jest unit tests
* `cypress`
  * Cypress integration tests
* `build`
  * `packaging_additional_published_artifacts`
    * This is a special folder that is part of the [Bats SAM
    publisher]([wiki: BuilderTools / PackagingTeam / Products / BATS / Publishers / SAM]).
    Anything in this folder will end up in your S3 bucket

## Linting
Linting is executed automatically as part of the `build` script. If there are linting errors,
the majority of errors can be fixed by running:

 ```
 npm run lint -- --fix
 ```

## Testing

Jest is used for unit testing. See [jestjs.io](https://jestjs.io/) for more
information on testing with jest. In development, run
`brazil-build test-watch` to automatically run tests any time a source file
is edited.

[Cypress](https://docs.cypress.io/guides/overview/why-cypress.html#In-a-nutshell) is used for testing application behavior. Run `brazil-build cypress` for automatic hot reloading and interactive test running in your locally installed Chrome browser. Cypress tests should be run on your mac to enjoy the full benefits of Cypress. However `brazil-build cypress-headless-beta` is available to run tests on cloud desktop and ToD when needed.

[Nightwatch](https://nightwatchjs.org) and KatalNightwatchHelpers [package KatalNightwatchHelpers] are used for selenium / browser tests. Most of your application's logic can be tested via cypress, but it is also important to maintain browser smoke tests to make sure nothing crazy happens in specific browsers.

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-09-07 | kaztahsi | a772f6bc | Alias facades to CJS build in webpack |
| 2026-07-29 | vibhuvt | 8dd4a9a4 | Add bucket region selector, Sync Now button, and region column to KB sources table |
| 2026-07-21 | saichinu | 41ea8c14 | (console): Add optional Display Name to capability edit form |
| 2026-07-01 | vibhuvt | 24302280 | Update prod Lambda role ARN, add Meridian Tag pills for tags display, and format source type labels |
| 2026-06-24 | vibhuvt | 975587ed | Updated s3bucket form placeholder |
| 2026-06-24 | vibhuvt | e0ef9653 | Add KMS key policy template to S3 bucket setup instructions for SSE-KMS encrypted buckets |
| 2026-06-22 | vibhuvt | 9efecced | Add S3 bucket registration UI with tab toggle, bucket policy instructions, and sync status display in sources table |
| 2026-05-22 | vibhuvt | 1ca97369 | Access Control on Admin Console |
| 2026-05-13 | egbot | 3827a8e4 | chore: Generate_AGENTS_MD |
| 2026-04-28 | vibhuvt | 4995898a | Address CR feedback: type ALLOWED_FILE_EXTENSIONS as string[], add alphabets-only validation for team and KB names |
| 2026-04-23 | vibhuvt | ba0b32f3 | Add duplicate KB name check, whitespace validation, normalize status constants, and move allowed extensions to shared constants |
| 2026-04-20 | vibhuvt | afb6d890 | Bug Fixes |
| 2026-04-15 | vibhuvt | cd702ec5 | Add delete flow, upload failure detection, withApiMetrics migration, file name validation |
| 2026-04-07 | vibhuvt | 88da672c | Add KB portal pages (register, detail, add sources), admin console redesign, breadcrumb navigation, /onboard redirect, and unit tests |
| 2026-03-25 | vibhuvt | dfceec3b | Add KB dashboard with ListKBs table, weblabConfig route filtering |
| 2026-03-21 | vibhuvt | 9609d32d | Add weblab-gated admin console with KB routing, and UI Console Registry routing |
| 2026-03-20 | nitsekar | acea55d2 | Add glossary as a doc type for ingestion |
| 2026-02-24 | nitsekar | e1f5ce4f | Adding a new toggle for tenant applications, asking the user if their application requires business-level permissions |
| 2026-02-04 | khshort | 8129f829 | Added IS_LAUNCHED value management to prevent backend overwrites when capability data is updated. |
| 2026-01-08 | jainrain | 8d9c8fd2 | Update AutoSDE rule URL to use mainline instead of specific commit |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralAppCoreComponents |
| Package | DigitalCentralAppCoreFacades (inferred from npm name) |
| Package | DigitalCentralRegistryModel (inferred from npm name) |
| Package | DigitalCentralServiceModel (inferred from npm name) |
| Package | NpmPrettyMuch |
