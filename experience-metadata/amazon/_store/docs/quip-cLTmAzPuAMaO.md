# Launch Acceleration Website: Coding Standards and Guidelines (Work in Progress)

| Field | Value |
|---|---|
| Type | Quip document |
| ID | cLTmAzPuAMaO |
| Project | Dynamic BRD |
| Words | 486 |
| Depth | 1 |
| Found from | LaunchAccelerationApplicationWebsite README |

## Outline

- Package Structure
- General React Coding Standards
  - Basics
  - React Components
  - Naming Standards
  - Testing
  - Miscellaneous

## Content

This guide documents the general coding standards to follow while adding new components to the Launch Acceleration Website package, and to write React/TypeScript code in general.

**Package:** LaunchAccelerationApplicationWebsite

### Package Structure

- Recommended folder structure for the LA website package: @types, components (all React components), hooks (custom hooks), interfaces, images (assets), i18n (PUFF-J files with display strings to be localized), utils (utilities and helpers).
- Based on the latest UX mocks, break web pages into granular components in a hierarchy. Within `components`, use sub-directories for pages/features and categories of granular components, for example: cards (product cards on the LA home page), info (contact info, timeline info), action (types of To-do action components), compliance (compliance page components), subscription (subscription onboarding page components).
- A page directory should NOT contain components that are mapped to multiple Routes.
- Each component directory should contain a `__tests__` directory with jest unit tests.

### General React Coding Standards

**Basics**
- Only one React component per file.
- Stylesheets in separate files, each named like the corresponding component.
- Use the `.tsx` extension only if the file contains JSX/TSX code. Otherwise use `.ts`.
- No `eslint-disable`, `@ts-ignore` or `@ts-expect-error`. Testing is an exception, but avoid it if possible.

**React Components**
- Use function components instead of class components.
- Define `*Props` for each component (if applicable) and place it above the component. Example: `interface ComponentProps extends React.PropsWithChildren { someString: string | undefined; }` then `export const SomeComponent = (props: ComponentProps) => { ... }`.
- Where possible, use higher-order components to build on top of granular components.

**Naming Standards**
- `PascalCase` for components, classes, types. In component libraries and newer components, `kebab-case` is used for file names. Rule of thumb: follow the existing pattern in the package.
- `camelCase` for variables.
- `kebab-case` for folder names.
- Upper case with underscore for consts.
- A `.tsx` file name matches the component it contains.
- Each stylesheet file matches its component name.

**Testing**
- Every React component MUST have a unit test file within `__tests__`.
- The website package depends on Jest and Enzyme. Use `shallow()` and `mount()` to render the component under test.
- New tests should use React Testing Library.
- The package should have a `TestContainerConstructor` component in the top-level `__tests__` folder. Use it, since it handles side effects better than the default `render`.
- Each component should have at least these unit tests: renders without crashing; renders the expected child components, verified with CSS selectors (child components need an `id`); verifies `onClick` actions where applicable.
- No `console.error` warnings when running `brazil-build`. Builds and tests can pass with such warnings, but they should be fixed before posting CRs.
- More information on cypress testing and jest unit test standards is to be added.

**Miscellaneous**
- Do not add redundant comments.
- Add TSDoc comments for each React component, similar to Javadoc for backend packages.

## Links found

| Kind | ID or name |
|---|---|
| Package | LaunchAccelerationApplicationWebsite |
