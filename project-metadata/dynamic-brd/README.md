# Dynamic BRD (Amazon)

This folder explains the Dynamic BRD project end to end, for the whole team's work.

## Projects

1. Launch BRD dynamic rendering. The business requirements document (BRD) form for a new digital business launch is drawn from a page-components API that returns a list of UI components, instead of hard-coded React. The back-end config is JSON packaged in the launch data service plus compliance fields from another API. It has been in production since December 2025.
2. Feature adoption dynamic configuration. A live business adds one feature (for example a free trial) from the feature adoption portal. One React page draws any feature's requirements form from the same API, with the form stored as records in a managed config store. A version pointer, the version recorded with the workflow, a lock after submit and a clone-to-draft edit keep submitted forms stable. Built in beta from September 2026; production stage deployed November 20, 2026.

## Resume bullets explained here

1. Designed and built config-driven BRD forms for the self-service launch portal's feature adoption portal: one React page renders any feature's requirements form from the managed config store through a shared page-components API; 16 features (21 configs) onboarded in beta with no per-feature UI code, serving ~7.5K form loads at 7 ms p50 server time.
2. Wired BRD versioning and edits for feature launches: the workflow records each feature's config-store form version at start, and edits clone to a draft and re-run the workflow; also traced a config-store query space that had passed the 100K limit and changed lookups so it can shrink ~251x.
The server-side P99 for feature form loads is 461 ms (beta, 30 days, 4,053 requests); see section 17.1 of part 2.

## Files

| File | What it holds |
|---|---|
| README.md | This page |
| 00-context.md | Org, product, users, team, role and dates, tech environment, how the two projects fit |
| 01-dynamic-brd-part-1.md | Sections 1 to 8 and section 9 Flows 1 and 2: summary, problem, goals, users, architecture, data model, interfaces, configuration, the launch BRD flow and the full feature adoption rendering path hop by hop |
| 01-dynamic-brd-part-2.md | Section 9 Flows 3 to 7 (versioning, workflow start, caching, compliance path, country ANY migration), then sections 10 to 22: reliability, security, performance and cost, testing, deployment, monitoring, incidents, metrics, decisions, limits, timeline, lessons, figures that differ between sources |
| glossary.md | Terms and public references |
