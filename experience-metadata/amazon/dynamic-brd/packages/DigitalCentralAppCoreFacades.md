# DigitalCentralAppCoreFacades

| Field | Value |
|---|---|
| What it is | Shared API facades and hooks usable by Digital Central tenants (npm @amzn/digital-central-app-core-facades) |
| Project | Dynamic BRD |
| Language / build | TypeScript library (NpmPrettyMuch, Jest, dual CJS/ESM build configs) |
| Created | 2025-04-14 |
| Last commit | 2026-11-13 (91dc72c9) |
| Branches | 2.0, mainline |
| Owners | Bindle DigitalCentralApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | 2.0 (11 version sets) AccountingLibraryProvisioningApplication/development DigitalCentralApplication/development DigitalCentralFeatureHubWebsite/development DigitalCentralNavbar/development DoxDPPRWebsite/development LaunchAccelerationApplication/development PixarAllPromotionsApp/development PixarFileManagementApp/development PixarPromotionDetailsApp/development PromosAIAppWebsite/development live 1.0 (6 version sets) DigitalBusinessProfileApplication/development DigitalCentralApplication/development DigitalCentralConsoleRegistry/development DigitalCentralFeatureHubWebsite/development LaunchAccelerationApplication/development live  (primary: DigitalCentralApplication/development, DigitalCentralNavbar/development) |
| Pipelines | not shown |
| Depth | 1 |
| Found from | LaunchAccelerationApplicationCoreFacades |

## Purpose
Per the repo description, this package contains shared API facades that Digital Central tenants can use. The api/facade folder has facades for access control, business profile, business profile attributes, Digital Central registry, feedback and search, on top of an axios HTTP client with metrics. The hooks folder has hooks for business groups, capabilities, digital businesses, user alias and permissions. It also has an access-control provider.

## Layout
```
./: .crux_template.md, .gitignore, AGENTS.md, AUTOSDE.yaml, Config, README.md, eslint.config.cjs, jest.config.ts, jest.setup.ts, package-lock.json, package.json, tsconfig.build.cjs.json, tsconfig.build.esm.json, tsconfig.build.json, tsconfig.json
.husky/: pre-commit
src/: constants.ts, index.ts, logger.ts, metrics.ts
src/@types: global.d.ts, webpack.d.ts
src/api: constants.ts, index.ts
src/api/facade: access-control-facade.ts, business-profile-attributes-facade.ts, business-profile-facade.ts, digital-central-registry-facade.ts, feedback-facade.ts, search-facade.ts, types.ts
src/api/http: http-client.ts, http-metrics.ts, publish-metrics-after-request.ts
src/: constants.ts, index.ts, logger.ts, metrics.ts
src/hooks: index.ts
src/hooks/use-create-business-group: constants.ts, index.ts, types.ts
src/hooks/use-get-business-groups: constants.ts, index.ts, types.ts
src/hooks/use-get-business-profile-attributes: constants.ts, index.ts, types.ts
src/hooks/use-get-capabilities: constants.ts, index.ts
src/hooks/use-get-capability: constants.ts, index.ts
src/hooks/use-get-digital-businesses: constants.ts, index.ts
src/hooks/use-get-user-alias: constants.ts, index.ts, types.ts
src/hooks/use-get-user-permissions: constants.ts, index.ts
src/hooks/use-synced-state: index.ts, synced-storage.ts
src/providers/access-control-provider: constants.ts, index.tsx, storage.ts, types.ts
src/providers: index.ts
```

## Key files
| Path | What it does |
|---|---|
| src/index.ts | Library entry point |
| src/api/facade/access-control-facade.ts | Access control facade |
| src/api/facade/business-profile-facade.ts | Business profile facade |
| src/api/facade/business-profile-attributes-facade.ts | Business profile attributes facade |
| src/api/facade/digital-central-registry-facade.ts | Digital Central registry facade |
| src/api/facade/feedback-facade.ts | Feedback facade |
| src/api/facade/search-facade.ts | Search facade |
| src/api/http/http-client.ts | HTTP client |
| src/api/http/http-metrics.ts | HTTP metrics |
| src/hooks/use-get-user-permissions/ | User permissions hook |
| src/hooks/use-get-capabilities/ | Capabilities hook |
| src/hooks/use-get-digital-businesses/ | Digital businesses hook |
| src/hooks/use-create-business-group/ | Create business group hook |
| src/providers/access-control-provider/ | Access control provider |
| src/metrics.ts, src/logger.ts | Metrics and logger setup |
| AGENTS.md | Agent guidance file (content not read) |

## Dependencies
not shown

## README
# DigitalCentralAppCoreFacades - `@amzn/digital-central-app-core-facades`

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
| 2026-11-14 | nitsekar | 91dc72c9 | [BugFix] Wait for permissions to load before writing it to session storage |
| 2026-11-12 | nitsekar | 1fd4d8fb | Update the structure of bpcsAccess, to be stored in session storage |
| 2026-11-11 | nitsekar | acc6200e | Add attributes list in the GetBusinessProfileAttributes API request, to fetch information required for access control |
| 2026-07-17 | jinzhaof | ba05bc06 | Extrat error message from the API response |
| 2026-06-01 | khshort | 696a9f4e | Upgrade NpmPrettyMuch from 1.1 to 1.10 |
| 2026-05-29 | sawdan | 932cad9f | Auto refresh permissions when switching businesses |
| 2026-05-22 | sawdan | ec30439c | Add weblab to gate persisting permissions to cookies |
| 2026-05-21 | sawdan | aebf3f30 | Make method string |
| 2026-05-14 | sawdan | 5fcb97dc | Fix bpcs check |
| 2026-05-13 | khshort | 368119c6 | refactor: migrate shared types/constants to @amzn/digital-central-app-core-commons with deprecated shims and dual CJS/ESM build |
| 2026-05-06 | sawdan | 23ef1a60 | Refactor loading states to use hook loading for AccessControlProvider |
| 2026-05-06 | egbot | 2834eaeb | chore: Generate_AGENTS_MD |
| 2026-05-01 | sawdan | d6c84254 | Impl error context to improve error handling for Access Control |
| 2026-04-22 | sawdan | dd362d69 | Implement bpcs and tenant permissions to new AccessControlProvider |
| 2026-04-22 | sawdan | fc602593 | Update syncedState hook to ignore sessionstorage if key is undefined |
| 2026-04-22 | sawdan | 086c1ef0 | Impl useBpcsAccess hook |
| 2026-04-13 | sawdan | 451a658d | New AccessControlProvider implementation with backwards compatibility |
| 2026-04-09 | vibhuvt | 8f1bf53c | Revert package-lock.json to fix build failure caused by unavailable @smithy/util-retry@4.2.13 |
| 2026-04-08 | vibhuvt | 248fb703 | Add KB API endpoints and methods to constants for federated knowledge base operations |
| 2026-04-07 | sawdan | b4b07c47 | Implement synced session storage hook |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralAppCoreCommons |
| Package | DigitalCentralAppCoreComponents |
| Package | DigitalCentralRegistryModel |
| Package | DigitalCentralService |