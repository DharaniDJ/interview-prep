# LaunchAccelerationApplicationCoreComponents

| Field | Value |
|---|---|
| What it is | Core generic React components for the LaunchAcceleration website (npm @amzn/launch-acceleration-application-core-components) |
| Project | Dynamic BRD |
| Language / build | TypeScript library (NpmPrettyMuch, Jest, Storybook) |
| Created | 2024-05-30 |
| Last commit | 2026-12-02 (85181b4a) |
| Branches | 2.0, backup-nvchinta-2.0, backup-nvchinta-legal-review-poc-card, mainline |
| Owners | Bindle LaunchAccelerationApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | 2.0 (2 version sets) DigitalCentralFeatureHubWebsite/development LaunchAccelerationApplication/development 1.0 (2 version sets) DigitalCentralFeatureHubWebsite/development LaunchAccelerationApplication/development  (primary: LaunchAccelerationApplication/development) |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Library of generic React components for the LaunchAcceleration website, per the repo description. It contains buttons, react-hook-form wrappers, a component registry for inputs, a sortable data table and utility hooks. The README says it is set up as a library built with NpmPrettyMuch. Packages in the DigitalCentralFeatureHubWebsite and LaunchAccelerationApplication version sets consume it.

## Layout
```
./: .crux_dry_run_build, .crux_template.md, .gitignore, AUTOSDE.yaml, Config, README.md, eslint.config.js, jest.config.ts, jest.setup.ts, package-lock.json, package.json, tsconfig.build.json, tsconfig.json
.husky/: pre-commit
.storybook/: main.ts, preview.ts
src/: index.ts
src/components/: button/ (button-with-loader, button-with-popover, button-with-tooltip), react-hook-form/ (basic-form-component, checkbox, date-picker, file-input, input, radio-button, searchable-select, select, textarea, toggle, each '-with-form-hook'), registry/ (component-factory.ts, component-registry.ts, input/{checkbox,collection,group,radio,select,text,textarea,toggle}), table/sortable-data-table/ (data-sort.tsx, index.tsx, types.tsx)
src/utils/: errors (client-input-validation-error, duplicate-onboarding-id-error, error-with-status-code), hooks/generate-generic-fetch-hook-with-custom-cache, hooks/generate-generic-fetch-hook-with-ttl, session-storage (get/set with ttl, remove)
```

## Key files
| Path | What it does |
|---|---|
| src/index.ts | Library entry point |
| src/components/registry/component-factory.ts | Component factory (name from path) |
| src/components/registry/component-registry.ts | Component registry (name from path) |
| src/components/registry/input/ | Registry input components: checkbox, collection, group, radio, select, text, textarea, toggle |
| src/components/react-hook-form/basic-form-component/ | Basic form component with controller-rules.ts |
| src/components/react-hook-form/*-with-form-hook/ | react-hook-form wrappers for checkbox, date picker, file input, input, radio, searchable select, select, textarea, toggle |
| src/components/button/button-with-loader/ | Button with loader |
| src/components/button/button-with-popover/ | Button with popover |
| src/components/button/button-with-tooltip/ | Button with tooltip |
| src/components/table/sortable-data-table/ | Sortable data table (data-sort.tsx) |
| src/utils/hooks/generate-generic-fetch-hook-with-ttl/ | Fetch hook generator with TTL |
| src/utils/hooks/generate-generic-fetch-hook-with-custom-cache/ | Fetch hook generator with custom cache |
| src/utils/session-storage/ | Session storage get/set/remove with TTL |
| src/utils/errors | Error classes (client input validation, duplicate onboarding id, status code) |
| .storybook/main.ts, preview.ts | Storybook config |
| package.json | Build, lint, Jest and Storybook scripts |
| Config | Brazil package config |

## Dependencies
**dependencies**: @amzn/digital-central-app-core-components ^1.0.0, lodash.isequal ^4.5.0, lodash.omit ^4.5.0

**peerDependencies**: @amzn/meridian ^8.5.0, @amzn/meridian-tokens ^8.5.0, date-fns ^3.6.0, react ^18.2.0, react-dom ^18.2.0, react-hook-form ^7.51.5

**devDependencies (selected)**: @amzn/brazil ^2.0.6, @amzn/meridian ^8.11.0, @amzn/meridian-tokens ^8.11.0, @storybook/addon-interactions ^8.1.3, @storybook/addon-webpack5-compiler-swc ^1.0.2, @storybook/react ^8.1.1, @storybook/react-webpack5 ^8.1.1, @storybook/test ^8.1.1, @storybook/test-runner ^0.16.0, @testing-library/jest-dom ^6.4.6, @testing-library/react ^16.0.0, @types/jest ^29.5.12, @types/react ^18.3.3, jest ^29.7.0, jest-environment-jsdom ^29.7.0, react ^18.2.0, react-dom ^18.2.0, react-hook-form ^7.51.5, react-router-dom ^6.23.1, storybook ^8.1.1, ts-jest ^29.1.2, tsconfig-paths-webpack-plugin ^4.1.0, typescript ~5.1.3, typescript-eslint ^7.10.0


## README
# LaunchAccelerationApplicationCoreComponents - `@amzn/launch-acceleration-application-core-components`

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
| 2026-10-27 | patlsara | 44688926 | add asana to external linkscr |
| 2026-10-13 | siyizhan | 468bc6ec | Dry-run CRs against every autobuild version set |
| 2026-09-17 | jianyume | 83d00b44 | Carry an errorType on ErrorWithStatusCode and surface it from the fetch hooks |
| 2026-07-08 | jianyume | a7ac2e87 | Add validateGlpl shared validation function for 4-digit GLPL fields |
| 2026-02-24 | aronlin | 4d657c5b | Formatting fixes |
| 2026-02-10 | nvchinta | 477702b3 | Relax URL validation for YMS Plan Config |
| 2026-02-09 | sawdan | ca6c4e0d | Update props for input components |
| 2026-02-03 | aronlin | 647a84db | Added sortable data table |
| 2026-01-22 | aronlin | 08863e23 | Added SelectFormComponent |
| 2026-01-14 | sawdan | 7eeab7f1 | Refactor radio input to impl condtional rendering child components |
| 2026-01-13 | sawdan | 354db0f4 | Implement markdawn link parsing and add isConditional prop to group input |
| 2026-01-12 | jainrain | 00f7d3ea | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2026-01-08 | sawdan | bb3159e9 | Create collection input component which extends InputGroup to page component registry |
| 2025-12-16 | sawdan | 1a99c5fb | Add tags to form components |
| 2025-12-09 | sawdan | f80746c1 | Bugfix to make children check boolean instead of a num value to prevent rendering 0 |
| 2025-12-04 | sawdan | 8eba1c4a | Add textarea to component registry |
| 2025-11-13 | jainrain | bc178c17 | feat: Add AUTOSDE.yaml for draft-stage code analysis |
| 2025-10-20 | jianyume | e8dec5c6 | Add yms default key error message |
| 2025-09-17 | jinzhaof | 512dec5e | Create new rule to validate WeblabID |
| 2025-09-17 | jinzhaof | 8d10d412 | Add new FormInputType - Radio |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralAppCoreComponents |
| Package | DigitalCentralFeatureHubWebsite |