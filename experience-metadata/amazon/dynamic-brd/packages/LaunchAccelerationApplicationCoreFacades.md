# LaunchAccelerationApplicationCoreFacades

| Field | Value |
|---|---|
| What it is | API facades and data hooks used in the Launch Acceleration application (npm @amzn/launch-acceleration-application-core-facades) |
| Project | Dynamic BRD |
| Language / build | TypeScript library (NpmPrettyMuch, Vitest, dual CJS/ESM build configs) |
| Created | 2026-06-08 |
| Last commit | 2026-11-30 (981ead28) |
| Branches | agenticWorkflow, mainline |
| Owners | Bindle LaunchAccelerationApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | 1.0 (2 version sets) DigitalCentralFeatureHubWebsite/development LaunchAccelerationApplication/development  (primary: LaunchAccelerationApplication/development) |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Per the repo description, this package contains API facades and data hooks used in the Launch Acceleration application. The api folder has facades for LA data management, Feature Hub and customer-facing display name. The hooks folder has one hook per operation (create, get, update, submit, clone, delete launch input, wave launch hooks, document upload and download). The providers folder has React providers for core, dashboard and versioned launch data and component config.

## Layout
```
./: .crux_dry_run_build, .crux_template.md, .gitignore, AUTOSDE.yaml, Config, README.md, eslint.config.cjs, package-lock.json, package.json, tsconfig.build.cjs.json, tsconfig.build.esm.json, tsconfig.build.json, tsconfig.json, vitest.config.ts
.husky/: pre-commit
src/: constants.ts, index.ts, weblab-constants.ts
src/api: customer-facing-display-name-facade.ts, error-handlers.ts, feature-hub-facade.ts, index.ts, la-data-management-facade.ts, session-retry.ts, types.ts, utils.ts
src/: constants.ts, index.ts, weblab-constants.ts
src/hooks: index.ts
src/hooks/use-bulk-update-workflow-status: constants.ts, index.ts
src/hooks/use-clone-launch-input: constants.ts, index.ts
src/hooks/use-create-launch-input: constants.ts, index.ts
src/hooks/use-create-upload-url: constants.ts, index.ts
src/hooks/use-delete-launch-input: constants.ts, index.ts
src/hooks/use-delete-wave-launch: constants.ts, index.ts
src/hooks/use-download-document-from-s3: constants.ts, index.ts, types.ts
src/hooks/use-execute-task: constants.ts, index.ts
src/hooks/use-forget-wave-launch-version: index.ts
src/hooks/use-get-compliance-definition: constants.ts, index.ts, types.ts
src/hooks/use-get-customer-facing-display-name: constants.ts, index.ts, types.ts
src/hooks/use-get-feature-detail: constants.ts, index.ts, types.ts
src/hooks/use-get-features: constants.ts, index.ts
src/hooks/use-get-launch-documents: constants.ts, index.ts, types.ts
src/hooks/use-get-launch-input: constants.ts, index.ts, types.ts, utils.ts
src/hooks/use-get-launch-summary: constants.ts, index.ts, types.ts, utils.ts
src/hooks/use-get-page-components: cache-key.ts, constants.ts, index.ts, types.ts, utils.ts
src/hooks/use-get-wave-child-launch-inputs: index.ts, types.ts
src/hooks/use-get-wave-child-launch-summaries: index.ts, types.ts
src/hooks/use-get-wave-child-page-components: index.ts, types.ts
src/hooks/use-get-wave-launch-summary: constants.ts, index.ts, types.ts
src/hooks/use-refresh-wave-launch: index.ts
src/hooks/use-submit-launch-input: constants.ts, index.ts
src/hooks/use-update-launch-input: constants.ts, index.ts
src/hooks/use-update-workflow-status: constants.ts, index.ts
src/hooks/use-upload-document-to-s3: constants.ts, index.ts, types.ts
src/providers/component-config-provider: index.ts, provider.tsx, types.ts, utils.ts
src/providers: index.ts
src/providers/launch-core-data-provider: index.ts, provider.tsx, types.ts
src/providers/launch-dashboard-data-provider: index.ts, provider.tsx, types.ts
src/providers/launch-versioned-data-provider: index.ts, provider.tsx, types.ts
```

## Key files
| Path | What it does |
|---|---|
| src/index.ts | Library entry point |
| src/api/la-data-management-facade.ts | Facade for the LA data management service |
| src/api/feature-hub-facade.ts | Facade for Feature Hub |
| src/api/customer-facing-display-name-facade.ts | Facade for customer-facing display name |
| src/api/error-handlers.ts | API error handlers |
| src/api/session-retry.ts | Session retry logic |
| src/constants.ts, src/weblab-constants.ts | Constants and weblab constants |
| src/hooks/use-get-launch-input/ | Get launch input hook |
| src/hooks/use-update-launch-input/ | Update launch input hook |
| src/hooks/use-submit-launch-input/ | Submit launch input hook |
| src/hooks/use-get-launch-summary/ | Get launch summary hook |
| src/hooks/use-get-wave-launch-summary/ | Get wave launch summary hook |
| src/hooks/use-get-page-components/ | Get page components hook with cache key |
| src/hooks/use-get-features/, use-get-feature-detail/ | Feature Hub feature hooks |
| src/hooks/use-execute-task/ | Execute task hook |
| src/hooks/use-upload-document-to-s3/, use-download-document-from-s3/ | S3 document upload and download hooks |
| src/providers/launch-core-data-provider/ | Launch core data provider |
| src/providers/launch-dashboard-data-provider/ | Launch dashboard data provider |
| src/providers/launch-versioned-data-provider/ | Launch versioned data provider |
| src/providers/component-config-provider/ | Component config provider |
| vitest.config.ts | Vitest config |

## Dependencies
not shown

## README
# LaunchAccelerationApplicationCoreFacades - `@amzn/launch-acceleration-application-core-facades`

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
| 2026-11-30 | hankaizy | 981ead28 | Add useGetWaveChildPageComponents |
| 2026-11-27 | hankaizy | cc8a7604 | Accept a request context on BulkUpdateWorkflowStatus |
| 2026-11-24 | jianyume | 9b8e9d13 | Retry a console request once after re-minting an expired dc-bops-token |
| 2026-11-23 | hankaizy | a1489bbf | Discard a wave's draft on 2.1 Review |
| 2026-11-23 | khshort | f0a517f4 | Add useDownloadDocumentFromS3 to fetch a document from its presigned URL |
| 2026-11-20 | jianyume | 75c54fd5 | Add useGetWaveChildLaunchInputs for every country's launch input in a wave |
| 2026-11-19 | jianyume | a45b2b86 | Add useRefreshWaveLaunch to invalidate a wave and its child summaries |
| 2026-11-17 | jianyume | 42ff6da9 | Report console-route calls under their Console metric names |
| 2026-11-04 | hankaizy | 18dff0a7 | Fetch every wave child's launch summary |
| 2026-10-29 | khshort | 492a3569 | Default the dashboard to the active BRD version instead of the draft |
| 2026-10-27 | khshort | 5d1ff3c1 | Stop sending x-amz-meta headers on the S3 upload PUT |
| 2026-10-26 | khshort | 7618a339 | Import shared LA front-end AutoSDE review rules |
| 2026-10-23 | aronlin | d54bd4c8 | refactor(dsar): key display names by default business profile |
| 2026-10-23 | aronlin | aa04de53 | feat(dsar): add customer facing display name lookup |
| 2026-10-13 | hankaizy | ea060f95 | BRD extracting page logics in FE |
| 2026-10-13 | sindhugi | 5ae1e0d1 | chore(weblab): Remove dead PARKER_SUMMARY enum entry |
| 2026-10-10 | khshort | ed406df8 | Add useGetWaveLaunchSummary hook for wave launch summaries |
| 2026-10-08 | nvchinta | ad9338b0 | Send console-authorizer identifier headers on launch-input writes |
| 2026-10-08 | khshort | 89d10c3b | Migrate launch API endpoints to the /console base path |
| 2026-10-01 | khshort | b8b04a93 | Add useUploadDocumentToS3 hook for presigned-URL document uploads |

## Links found
| Kind | ID or name |
|---|---|
| Package | LaunchAccelerationApplicationCoreComponents |
| Package | DigitalCentralAppCoreCommons |
| Package | DigitalCentralAppCoreFacades |
| Package | LaunchAccelerationDataManagementServiceModel |