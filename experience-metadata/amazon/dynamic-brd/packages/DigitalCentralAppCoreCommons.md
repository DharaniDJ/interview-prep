# DigitalCentralAppCoreCommons

| Field | Value |
|---|---|
| What it is | Common constants and types shared between Digital Central core components and facades packages (npm @amzn/digital-central-app-core-commons) |
| Project | Dynamic BRD |
| Language / build | TypeScript library (NpmPrettyMuch, Vitest, dual CJS/ESM build configs) |
| Created | 2026-05-12 |
| Last commit | 2026-11-11 (3b42e386) |
| Branches | mainline |
| Owners | Bindle DigitalCentralApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | 1.0 (18 version sets) AccountingLibraryProvisioningApplication/development DigitalBusinessProfileApplication/development DigitalCatalogStudio/development DigitalCentralApplication/development DigitalCentralConsoleRegistry/development DigitalCentralFeatureHubWebsite/development DigitalCentralIntakeApplication/development DigitalCentralNavbar/development DigitalCentralPlayground/development DigitalVendorPaymentsDashboardWebsite/development DoxDPPRWebsite/development LaunchAccelerationApplication/development MosaicHubPages/development PixarAllPromotionsApp/development PixarFileManagementApp/development PixarPromotionDetailsApp/development PromosAIAppWebsite/development live  (primary: DigitalCentralApplication/development) |
| Pipelines | not shown |
| Depth | 1 |
| Found from | LaunchAccelerationApplicationCoreComponents |

## Purpose
Per the repo description, this package contains common constants and types shared between the Digital Central core components and facades packages. Its source folders are access-control, api, environment (domain-environment.ts), errors (error-with-status-code.ts), events, search, session-storage (get/set/remove with TTL) and weblab.

## Layout
```
./: .crux_dry_run_build, .crux_template.md, .gitignore, AUTOSDE.yaml, Config, README.md, eslint.config.cjs, package-lock.json, package.json, tsconfig.build.cjs.json, tsconfig.build.esm.json, tsconfig.build.json, tsconfig.json, vitest.config.ts
.husky/: pre-commit
src/: index.ts
src/access-control: constants.ts, index.ts, types.ts
src/api: constants.ts, index.ts, types.ts
src/environment: domain-environment.ts, index.ts
src/errors: error-with-status-code.ts, index.ts, types.ts
src/events: index.ts
src/: index.ts
src/search: index.ts
src/session-storage: get-session-storage-item-with-ttl.ts, index.ts, remove-session-storage-item.ts, set-session-storage-item-with-ttl.ts
src/weblab: index.ts, utils.ts
```

## Key files
| Path | What it does |
|---|---|
| src/index.ts | Library entry point |
| src/access-control/ | Access control constants and types |
| src/api/ | API constants and types |
| src/environment/domain-environment.ts | Domain environment helper |
| src/errors/error-with-status-code.ts | Error with status code |
| src/events/ | Events |
| src/search/ | Search |
| src/session-storage/ | Session storage get/set/remove with TTL |
| src/weblab/ | Weblab utilities |
| vitest.config.ts | Vitest config |

## Dependencies
not shown

## README
# DigitalCentralAppCoreCommons - `@amzn/digital-central-app-core-commons`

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
| 2026-11-12 | nitsekar | 3b42e386 | Update the BusinessMarketplacePermissions type |
| 2026-11-11 | nitsekar | 04c17238 | Define the constant set of attribute IDs to be fetched as a part of the GetBusinessProfileAttributes API call |
| 2026-08-31 | jainrain | 9e61ca97 | Export BusinessGroupOwner from package root barrel |
| 2026-08-29 | jainrain | 5b305df0 | Add optional owner to DigitalCentralBusinessIdentifiers |
| 2026-07-28 | siyizhan | 0198ad1d | chore: add .crux_dry_run_build with AUTOBUILD |
| 2026-07-27 | khshort | 03e6d238 | feat: add API cache storage keys for raw query response persistence |
| 2026-06-24 | khshort | d0879db1 | Add FeedbackTags, FeedbackTag, and FeedbackType to feedback API types |
| 2026-06-05 | khshort | 506f3d36 | feat: add GET_FEATURED_CAPABILITIES and SUBMIT_SEARCH_FEEDBACK to API and METHOD enums |
| 2026-06-02 | aronlin | ae8057d6 | Add missing optional fields in TenantPermission |
| 2026-05-28 | khshort | 8462b9cf | feat: add SEARCH_STORAGE_KEYS and ASK_PARKER_EVENT_NAME exports |
| 2026-05-13 | khshort | 73af0510 | fix: switch to dual CJS/ESM build and add require condition to exports map |
| 2026-05-12 | khshort | e14b013f | fix: add require condition to exports map for Jest CJS module resolution |
| 2026-05-12 | khshort | 83812e89 | Lifting and shifting shared constants, utilities, and types from core components and core facades. |
| 2026-05-12 | hub-team | e79e51f6 | BuilderHub Create populated this content. |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralAppCoreComponents |
| Package | DigitalCentralAppCoreFacades |