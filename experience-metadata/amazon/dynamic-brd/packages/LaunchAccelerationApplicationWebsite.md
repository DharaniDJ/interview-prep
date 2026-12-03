# LaunchAccelerationApplicationWebsite

| Field | Value |
|---|---|
| What it is | Launch Acceleration web application (Katal framework, Webpack), npm @amzn/launch-acceleration-application-website |
| Project | Dynamic BRD |
| Language / build | TypeScript/React web app (NpmPrettyMuch, Katal, Webpack, Jest, Cypress) |
| Created | 2024-04-30 |
| Last commit | 2026-12-02 (78799ebf) |
| Branches | 2.1, POC-SSO, agenticWorkflow, ask-parker-button, backup2, email\_suppression, feature/alacarte, fix-sso-same-group-dependency-deadlock, hack, jianyume\_wave\_launch, mainline, mainline-2.0, parkathon, parkathonV2 |
| Owners | Bindle LaunchAccelerationApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | 2.1 (1 version set) LaunchAccelerationApplication/development 2.0 (1 version set) LaunchAccelerationApplication/development 1.0 (1 version set) LaunchAccelerationApplication/development  (primary: LaunchAccelerationApplication/development) |
| Pipelines | LaunchAccelerationApplication (inferred from name; version set LaunchAccelerationApplication/development) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Base package for the Launch Acceleration web application, per its README, built with the Katal framework and Webpack. The src folder has the API facades (LADataManagementFacade, ReGenArtifactGeneratorFacade), the app components, compliance decision components, documents upload and table components, dynamic inputs forms, product cards, hooks and providers. It consumes the LA core components, core commons and facades packages.

## Layout
```
./: .browserslistrc, .crux_dry_run_build, .crux_template.md, .gitignore, AGENTS.md, AUTOSDE.yaml, Config, README.md, arb-tools.config.json, babel.config.js, cypress.js, cypress.json, eslint.config.js, jest.config.js, jest.setup.js, package-lock.json, package.json, postcss.config.js, setup_acs_config.sh, tsconfig.json
.husky/: pre-commit
configuration/: configUtils.js, panther.cfg, prepare-cdk-files.js, webpack.config.js
cypress/: README.md
public/: index.html
scripts/: postArbTools.js
src/: constants.ts, helpers.ts, index.scss, index.tsx, logger.ts, metrics.ts, weblabConstant.ts
src/@types: global.d.ts, images.d.ts, node.d.ts, webpack.d.ts
src/api: HttpClient.ts, LADataManagementFacade.ts, ReGenArtifactGeneratorFacade.ts, constants.ts, publishMetricsAfterRequest.ts, types.ts, utils.ts
src/components: App.tsx, AppInitWrapper.tsx
src/components/cards: CLIENT_OWNED_TASK_SOP.script.md, ProductCards.tsx, README.md, SelectiveSystemOnboardingCard.tsx, constants.tsx, types.ts
src/components/common: types.ts
src/components/compliance: ComplianceDecisionFactory.tsx, ComplianceDecisionReview.tsx, ComplianceDefinition.tsx, DefaultComplianceDecision.tsx, DefaultComplianceDecisionReview.tsx, EntityAttributeFactory.tsx, ProductClassificationDecision.tsx, SorDecision.tsx, SorDecisionReview.tsx, constants.ts, types.ts, utils.ts
src/components/config-diff: ConfigDiff.tsx, utils.ts
src/components/documents: LauchDocumentTableActions.tsx, LaunchDocumentsContainer.tsx, LaunchDocumentsPage.tsx, LaunchDocumentsStatus.tsx, LaunchDocumentsTable.tsx, LaunchDocumentsUploadForm.tsx, LaunchDocumentsUploadFormComponents.tsx, constants.tsx, translateToTableData.tsx, types.ts, utils.tsx
src/components/dynamic-inputs: DynamicInputsForm.tsx, DynamicInputsFormComponents.tsx, TransformFormInputsToComponents.tsx, constants.tsx, types.tsx, utils.ts
src/components/layout: ActionButtonComponent.tsx, BreadcrumbComponent.tsx, constants.ts, types.ts
src/components/payments: constants.ts, types.ts, utils.ts
src/components/regen: RegenDeadEndLayout.tsx, constants.ts
src/components/utils: AppUtils.ts, CreationUtils.ts, DateUtils.ts, FormInput.tsx, IapUtils.ts, RouteUtils.ts, UITaskCacheUtils.ts, acsUtils.ts, onboardingStarterGuideConstants.tsx
src/: constants.ts, helpers.ts, index.scss, index.tsx, logger.ts, metrics.ts, weblabConstant.ts
src/hooks: index.ts, useGetComplianceDefinition.tsx, useGetLaunchDocuments.ts, useGetLaunchInput.ts, useGetLaunchInputCustomCache.ts, useGetLaunchSummary.ts, useGetPageComponents.ts
src/i18n/pages: productCards.puff.json
src/images: Images.tsx
src/providers/component-config-provider: ConfigLoader.tsx, constants.ts, provider.tsx, types.ts, utils.tsx, wrapper.tsx
src/providers/data-context-provider: provider.tsx, types.ts
```

## Key files
| Path | What it does |
|---|---|
| src/index.tsx | App entry point |
| src/components/App.tsx | Root app component |
| src/components/AppInitWrapper.tsx | App initialisation wrapper |
| src/api/LADataManagementFacade.ts | Calls to the LA data management service |
| src/api/ReGenArtifactGeneratorFacade.ts | Calls to the ReGen artifact generator |
| src/api/HttpClient.ts | HTTP client |
| src/components/cards/ProductCards.tsx | Product cards |
| src/components/cards/SelectiveSystemOnboardingCard.tsx | Selective system onboarding card |
| src/components/compliance/ | Compliance decision, review and definition components (SorDecision, ProductClassificationDecision) |
| src/components/documents/ | Launch documents page, table and upload form |
| src/components/dynamic-inputs/DynamicInputsForm.tsx | Dynamic inputs form |
| src/components/config-diff/ConfigDiff.tsx | Config diff view |
| src/components/regen/RegenDeadEndLayout.tsx | ReGen dead-end layout |
| src/hooks/ | Hooks: useGetLaunchInput, useGetLaunchSummary, useGetPageComponents, useGetLaunchDocuments, useGetComplianceDefinition |
| src/providers/component-config-provider/ | Component config loader and provider |
| src/providers/data-context-provider/ | Data context provider |
| configuration/webpack.config.js | Webpack configuration |
| configuration/panther.cfg | Panther config (purpose not read) |
| src/i18n/pages/productCards.puff.json | Product cards strings |
| cypress/README.md | Cypress tests notes |
| AGENTS.md | Agent guidance file (content not read) |

## Dependencies
not shown

## README
# LaunchAccelerationApplicationWebsite

This is the base package for the Launch Acceleration web application, built using the Katal framework. 
It comes with a basic set of Webpack configuration that allows for local/mons development as well as generating minified/transpiled assets.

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

### Node.js Version Prerequisite

Before proceeding, please ensure that your Mac is running the appropriate version of Node.js:

1. Check the NodeJS release page [package NodeJS] for the current `Recommended` version.
2. This recommended version is typically built as `NodeJS-default` in the live environment.
3. Verify that the Node.js version installed on your Mac matches this recommended version or is higher.

### Building the package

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

### Coding and Style Guidelines

Please refer to our coding and style guidelines [Quip doc cLTmAzPuAMaO: Launch Acceleration Website Coding Standards and Guidelines Work in Progress] while contributing to this package.

## Absolute Imports

This project is configured to use [webpack's alias feature](https://webpack.js.org/configuration/resolve/#resolve-alias).
This means that instead of importing your modules relative to the current file,
they can be imported relative to the `src/` directory. For example, if you have
a file at `src/js/some/nested/directory/myModule.js` and you want to import
`src/js/myOtherModule.js`, you can use
`import myOtherModule from 'src/js/myOtherModule';` instead of
`import myOtherModule from '../../../myOtherModule';`.

## Localization

Localization is enabled in this package using Panther. When adding display strings to the package, you should follow the following steps:
* Create a `*.puff.json` file with your display strings and place it under the `i18n/pages` directory. These can be basic strings or follow `MessageFormat`. Refer to existing files for examples. 
  * Your bundle name will correspond to this file's name. For example, a file `qwerty.puff.json` created in the `i18n/pages` directory will have the bundle name `pages.qwerty`. 
* Run `brazil-build clean && brazil-build`. This will run `arb-tools compile` and the `postArbTools` script to create the compile-time translations. You can verify if everything is in order by checking the `build/translations` directory to see if the `arbManifest.js` file and the translation `JSON` files have been created with your bundle name.
* Run `brazil-build panther` to request translations. This will automatically create translations for each locale within the `translations` directory.
* In your React component, reference the translations using the helper functions provided in this package. Here's some sample code:
```javascript
import { useBundle } from '@amzn/react-arb-tools';
...
const [bundle] = useBundle(YOUR_BUNDLE_NAME);
return (
        <Text type="b300">
          {t(bundle, 'your_display_text_identifier')}
        </Text>
);
```

For a more detailed user guide, refer to this wiki [wiki: I18N-Eng / Products / AmazonResourceBundle / JS_UserGuide].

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

In addition to Jest, we've added [Enzyme](https://enzymejs.github.io/enzyme/) for unit testing as well. It's a JavaScript Testing utility for React that makes it easier to test your React Components' output. Refer to existing unit tests to see how Jest and Enzyme are used together to render and test components.

[Cypress](https://docs.cypress.io/guides/overview/why-cypress.html#In-a-nutshell) is used for testing application behavior. Run `brazil-build cypress` for automatic hot reloading and interactive test running in your locally installed Chrome browser. Cypress tests should be run on your mac to enjoy the full benefits of Cypress. However `brazil-build cypress-headless-beta` is available to run tests on cloud desktop and ToD when needed.

[Nightwatch](https://nightwatchjs.org) and KatalNightwatchHelpers [package KatalNightwatchHelpers] are used for selenium / browser tests. Most of your application's logic can be tested via cypress, but it is also important to maintain browser smoke tests to make sure nothing crazy happens in specific browsers.

## Sideloading
Sideloading allows you to serve local changes from your cloud desktop and render them in the Mons application.More thorough documentation on the subject can be found [internal link removed: katal].

* Connect to VPN
* Disable HTTPS requirement in browser allowing for HTTP mixed content
* Build server on dev desktop
* Mons Cookie override [Digital Central devo page /mons/cookie-monster]
  * Application: LaunchAcceleration:LaunchAccelerationFrontendConfig
  * BackendURL: http://{dev-desktop-url}:4321
    * e.g. [internal link removed: dev-dsk-kaztahsi-1e-2e0640a7.us-east-1]

To setup the static artifacts and run the mon server run:
```
brazil-build clean && brazil-build && brazil-build mons-server
```

When testing you will encounter issues with the browser [blocking](https://developer.mozilla.org/en-US/docs/Web/Security/Mixed_content?utm_source=mozilla&utm_medium=firefox-console-errors&utm_campaign=default) requests that return `Mixed Content`. This happens because when running the mons server locally, it is being served as http and the mons application is being server over https. Instructions on how to disable mixed content blocking in:

1. [Firefox](https://support.mozilla.org/en-US/kb/mixed-content-blocking-firefox)
2. [Chrome](https://stackoverflow.com/questions/18321032/how-to-get-chrome-to-allow-mixed-content)

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-10-14 | sindhugi | 5acea3d9 | chore(weblab): Remove PARKER_SUMMARY weblab gate |
| 2026-08-26 | dbalam | 492ad142 | Adding the IMDB renewal callback option |
| 2026-08-18 | deloke | eb85411c | Add AVSubscriptionsRenewService to Renewal Callback Type dropdown options |
| 2026-07-14 | gurmeher | 670339dc | Add weblab-gated Ask Parker button to DynamicInputsFormComponents |
| 2026-07-13 | jinzhaof | 06083268 | Add SGAmazon in IAP marketplace list |
| 2026-06-19 | nvchinta | 3340c561 | Enable edit button for ORCA |
| 2026-06-16 | nitsekar | 7ac115fb | Update unit tests to pass with the new changes to the access control provider |
| 2026-06-11 | aronlin | 14217efd | Add todo card for Provide Test Data and YMS Website Display Group |
| 2026-06-11 | deloke | a8a26dbd | Add ToDo card for BusinessProductTypeInput |
| 2026-06-10 | hankaizy | 9ab945d9 | Avoid showing Blocked launch status in LA 1.0 |
| 2026-06-09 | dbalam | f60a598e | Removing duplicated Subscription Currency Code input from SubsTechInputs |
| 2026-06-09 | sakshhhh | e13674da | Use marketplaceToCountryCodeMappings for ReGen creation form and remove unused regenAllowedMarketplaces list |
| 2026-06-04 | deloke | a8151ec4 | Remove DA_ONBOARDING_INPUT ToDo card |
| 2026-06-03 | jeevasg | 7c65b9e8 | [AI Readiness] LaunchAccelerationApplicationWebsite: add AI readiness artifacts (5/7 → 7/7) |
| 2026-06-03 | aronlin | b81a453c | Fix issues with react-hook-form upgrade |
| 2026-06-03 | nvchinta | f5fa61c1 | fix: add ESM-only packages to Jest transformIgnorePatterns |
| 2026-06-01 | nitsekar | f9f308c2 | Updating the NpmPrettyMuch and NodeJS versions based on GK guidance |
| 2026-05-29 | nitsekar | 0c3c908d | Bug Fixes: Updating the paystation URL, and fixing the nonstandard value for fulfillment |
| 2026-05-28 | hankaizy | 3b5ea829 | Edit status bars and add a banner showing change control events |
| 2026-05-27 | hankaizy | 8f33fcc0 | Add admin Block all / Unblock all launches buttons on the My business launches page for Change Control |

## Links found
| Kind | ID or name |
|---|---|
| Quip doc | cLTmAzPuAMaO (Launch Acceleration Website Coding Standards and Guidelines) |
| Package | LaunchAccelerationApplicationCoreComponents |
| Package | DigitalCentralAppCoreComponents |
| Package | LaunchAccelerationDataManagementServiceModel |
| Package | DigitalCentralChatbotAppComponents |