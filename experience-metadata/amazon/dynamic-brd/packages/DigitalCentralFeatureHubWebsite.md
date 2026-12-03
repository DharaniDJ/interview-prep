# DigitalCentralFeatureHubWebsite

| Field | Value |
|---|---|
| What it is | Feature Hub single-page web app (Katal framework) for Digital Central / Launch Acceleration features, npm package built with NpmPrettyMuch |
| Project | Dynamic BRD |
| Language / build | TypeScript/React SPA (NpmPrettyMuch, Katal, Webpack, Jest, Cypress) |
| Created | 2026-05-08 |
| Last commit | 2026-11-30 (433d082f) |
| Branches | backup-nvchinta-feature-hub-review-edit-flow, backup-nvchinta-featurehub-mainline, feature-fixed-brd, feature-hub-review-edit-flow, mainline |
| Owners | Bindle DigitalCentralFeatureHubWebsite; owner bisib; team DA-Launch-Acceleration |
| Version sets | 1.0 (1 version set) DigitalCentralFeatureHubWebsite/development  (primary: DigitalCentralFeatureHubWebsite/development) |
| Pipelines | DigitalCentralFeatureHubWebsite (version set DigitalCentralFeatureHubWebsite/development) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Base SPA package on the Katal framework with Webpack config for local/mons development, per its README. The src folder implements the Feature Hub: feature discovery, details, documents, launch dashboard and standalone review pages, plus onboarding, task-inputs, feature-configuration, feature-review and selective-systems steps. It also has Parker summary and insights components. It consumes the LaunchAccelerationApplicationCoreCommons, Components and Facades packages and the DigitalCentralApp core packages.

## Layout
```
./: .browserslistrc, .crux_dry_run_build, .gitignore, Config, README.md, arb-tools.config.json, babel.config.js, cypress.js, cypress.json, jest.config.js, package-lock.json, package.json, postcss.config.js, tsconfig.json
configuration/: configUtils.js, panther.cfg, prepare-cdk-files.js, webpack.config.js
cypress/: README.md
public/: index.html
scripts/: postArbTools.js
src/: constants.ts, helpers.ts, index.scss, index.tsx, logger.ts, metrics.ts, setupTests.js, testHelpers.ts
src/@types: images.d.ts, jest-dom.d.ts, node.d.ts, webpack.d.ts
src/components: App.tsx, AppInitWrapper.tsx, constants.ts
src/components/available-configurations: constants.ts, index.tsx, map-config-categories.ts, types.ts
src/components/button-with-modal: index.tsx, types.ts
src/components/contact-card: index.tsx, types.ts
src/components/dashboard-layout: index.tsx, types.ts
src/components/feature-card: index.tsx, types.ts
src/components/feature-preview: index.tsx, types.ts
src/components/hero-banner: index.tsx, types.ts
src/components/marketplace-readiness: category-card.tsx, constants.ts, index.tsx, types.ts
src/components/onboarding-modal-content: constants.ts, index.tsx, types.ts
src/components/page-layout: index.tsx, types.ts
src/components/parker-insights: index.tsx, types.ts
src/components/parker-summary: constants.ts, index.tsx, metrics.ts, parker-summary-card-with-metrics.tsx, types.ts, utils.ts
src/components/related-features: index.tsx, types.ts
src/components/section: index.tsx, types.ts
src/components/start-onboarding-banner: index.tsx, types.ts
src/: constants.ts, helpers.ts, index.scss, index.tsx, logger.ts, metrics.ts, setupTests.js, testHelpers.ts
src/hooks: index.ts, use-complete-fixed-brd-launch.ts, use-confirm-desired-launch-date.ts, use-confirm-feature-configuration.ts, use-discard-feature-draft.ts, use-edit-feature-configuration.ts, use-feature-identity.ts, use-retry-fixed-brd-launch.ts, useGetPageComponents.ts
src/hooks/use-dashboard-controller: generate-dashboard.ts, index.ts, types.ts
src/i18n/pages: homepage.puff.json
src/images: hero-banner-logo.png, hero-banner.png
src/pages: FeatureDetailsPage.tsx, FeatureDiscoveryPage.tsx, FeatureDocumentsPage.tsx, FeatureLaunchDashboardPage.tsx, FeatureStandaloneReviewPage.tsx, constants.ts, derive-product-type-family.ts, feature-details-path.ts, group-features-by-product-type.ts, mocks.ts
src/pages/feature-configuration-step: index.tsx
src/pages/feature-documents: FeatureDocumentsUploadForm.tsx, constants.ts, types.ts
src/pages/feature-review-step: build-feature-diff-config.ts, confirm-gate.ts, constants.ts, index.tsx, render-helpers.tsx, to-visible-when.ts, types.ts, use-review-draft.tsx
src/pages/launch-step: constants.ts, index.tsx, types.ts
src/pages/onboarding-step: accounting-intake-to-do-card.tsx, ard-jem-ext-upload-to-do-card.tsx, bespoke-to-do-cards.ts, constants.ts, declarative-tasks.ts, dispatched-to-do-card.tsx, index.tsx, launch-details-actions-config.tsx, launch-documents-table.tsx, rerun-task-button.tsx, tax-invoicing-to-do-card.tsx, to-do-card-registry.tsx, types.ts, use-task-navigate.ts, use-task-submit.ts
src/pages/selective-systems-step: constants.ts, index.tsx, types.ts
src/pages/task-inputs: constants.ts, index.tsx, seller-of-record-decision.tsx, task-fields-registry.ts, types.ts, use-task-inputs-submit.ts
src/providers/feature-data-provider: constants.ts, index.tsx, map-feature-summary.ts, normalize-category.ts, types.ts
src/providers/feature-launch-provider: index.tsx, types.ts
src/utils: fixed-brd-features.ts, join-oxford.ts, utils.ts
```

## Key files
| Path | What it does |
|---|---|
| src/index.tsx | App entry point |
| src/components/App.tsx | Root app component |
| src/pages/FeatureDiscoveryPage.tsx | Feature discovery page |
| src/pages/FeatureDetailsPage.tsx | Feature details page |
| src/pages/FeatureLaunchDashboardPage.tsx | Feature launch dashboard page |
| src/pages/FeatureDocumentsPage.tsx | Feature documents page |
| src/pages/FeatureStandaloneReviewPage.tsx | Standalone review page |
| src/pages/onboarding-step/to-do-card-registry.tsx | To-do card registry |
| src/pages/onboarding-step/bespoke-to-do-cards.ts | Bespoke to-do cards |
| src/pages/onboarding-step/declarative-tasks.ts | Declarative tasks |
| src/pages/onboarding-step/rerun-task-button.tsx | Rerun task button |
| src/pages/task-inputs/task-fields-registry.ts | Task fields registry |
| src/pages/task-inputs/seller-of-record-decision.tsx | Seller of record decision |
| src/pages/feature-review-step/ | Feature review step (diff config, confirm gate, review draft) |
| src/pages/selective-systems-step/ | Selective systems step |
| src/components/parker-summary/ | Parker summary card with metrics |
| src/components/parker-insights/ | Parker insights component |
| src/components/marketplace-readiness/ | Marketplace readiness category cards |
| src/hooks/use-dashboard-controller/ | Dashboard generation controller |
| src/hooks/use-confirm-feature-configuration.ts | Confirm feature configuration hook |
| src/hooks/use-complete-fixed-brd-launch.ts | Complete fixed BRD launch hook |
| src/providers/feature-data-provider/ | Feature data provider |
| src/providers/feature-launch-provider/ | Feature launch provider |
| src/utils/fixed-brd-features.ts | Fixed BRD features helper |
| configuration/webpack.config.js | Webpack configuration |

## Dependencies
not shown

## README
# DigitalCentralFeatureHubWebsite

This is a base package the sets up a basic project for developing a SPA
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
| 2026-12-01 | saichinu | 433d082f | fix(feature-hub): Drop the repeated feature name under the configuration step heading |
| 2026-11-19 | nvchinta | ea043df7 | feat(feature-details): show gameday error toast instead of the onboarding modal when blocked |
| 2026-11-18 | rushinal | ba27986e | feat(feature-hub): add beta notice and beta title to catalog page |
| 2026-11-18 | saichinu | 045e3400 | fix(feature-hub): Use the product label in new launch project names |
| 2026-11-18 | saichinu | a45ae4d9 | fix(feature-hub): Bug bash UI fixes for the catalog banner, dashboard title and task inputs |
| 2026-11-18 | nvchinta | aba43997 | fix(feature-hub): Match catalog search on feature name, not description |
| 2026-11-17 | saichinu | c36ce4d2 | feat(metrics): Record Feature Hub page views and per-feature detail views |
| 2026-11-12 | nvchinta | 47b0145d | feat(fixed-brd): Complete the BRD step on create for multi currency |
| 2026-11-12 | nvchinta | 270d07ba | feat(fixed-brd): Complete the BRD step on create for UCB |
| 2026-11-11 | nvchinta | d1b7cfc2 | feat(feature-hub): Create and read launches with the FEATURE_HUB source |
| 2026-11-10 | nvchinta | e1321044 | feat(feature-details): Set business classification and business model on create |
| 2026-11-04 | nvchinta | cc560269 | feat(fixed-brd): Complete the BRD step on create for fixed-config features |
| 2026-11-03 | saichinu | fe634b2a | Label the BRD review table's first column Configs |
| 2026-11-03 | saichinu | cb93a4fd | feat(feature-insights): Show the registry insight on the feature details page |
| 2026-11-03 | nvchinta | 108240d1 | feat(onboarding-modal): Disable the next 2 months in the launch date picker |
| 2026-11-03 | nvchinta | fa20aaea | fix(feature-description): Show the registry description on the feature details page |
| 2026-11-03 | khshort | c1d85201 | Remove obsolete empty-panel change-diff test |
| 2026-11-03 | nvchinta | d408ee23 | fix(product-type): Show display names for product types |
| 2026-11-02 | nvchinta | 0d2ab2e6 | fix(contact-card): Use the DC icon and File an intake on DC link |
| 2026-10-30 | nvchinta | 1653fe3b | feat(parker-summary): Add the Parker AI launch-summary card to the onboarding overview |

## Links found
| Kind | ID or name |
|---|---|
| Package | LaunchAccelerationApplicationCoreCommons |
| Package | LaunchAccelerationApplicationCoreComponents |
| Package | LaunchAccelerationApplicationCoreFacades |
| Package | DigitalCentralAppCoreComponents |
| Package | DigitalCentralAppCoreFacades |
| Package | DigitalCentralChatbotAppComponents |
| Package | LaunchAccelerationDataManagementServiceModel |