# Context: Dynamic BRD

## 1. The company and the org

Amazon is the employer. The work sits in the digital launch org, in the team that builds the self-service launch portal. The portal is where the company's digital businesses (for example subscriptions and in-app purchase products) launch new products without filing manual requests. A portal platform team supplies the shared app shell, and a separate engineering productivity team owns other shared tooling.

## 2. The product and its users

The portal has two apps that matter for this project.

| App | What it does | Who uses it |
|---|---|---|
| The launch workflow platform | Runs one new digital business launch as a workflow of tasks. The first task collects the business requirements document (BRD): a form with the business choices for the launch | Business team members launching a new digital business |
| The feature adoption portal | Lets a business that is already live add one feature (for example a free trial, or pause and resume) without a full new launch. About 28 features were planned | Business team members; feature owners define each feature's form |

Other roles: feature owners (they tell the team what a feature's form needs), engineers on the portal team (they add features and controls), the workflow engine (it waits at the first task until the client confirms the BRD), and a product manager for feature adoption.

Why the work existed: post-launch feature adoption was a top-priority program for 2026 and part of a senior-leader goal of the launch portal org. The feature adoption configuration work had a deadline of the end of November 2026, and the scope was kept tight to protect it.

## 3. The team

The work is done by the portal team, which sits inside the digital launch org and works with the portal platform team. The team includes engineers across front end and back end, a senior engineer who reviews designs, a product manager and a design owner for the feature adoption flow. Review comments on design docs came from senior engineers, an engineer who owns an adjacent form system, and engineers on the config-store side.

## 4. Role and dates

| Item | Detail |
|---|---|
| Role | Software development engineer on the portal team |
| Employer | Amazon |
| Page-components API, first version | May to June 2025 (built for payment inputs) |
| Launch BRD design reviews | November 14 and November 24, 2025 |
| Launch BRD first production calls | December 2 to 3, 2025 |
| Feature adoption configuration design review | July 9, 2026 |
| Feature adoption configuration code | June 16 to November 18, 2026 (main work June 16 to November 3) |
| Shared form engine | August 28 to September 23, 2026 |
| Feature adoption portal production stage | deployed November 20, 2026 |
| Deadline for the feature adoption work | end of November 2026 |

## 5. Tech environment

| Layer | Technology |
|---|---|
| Browser | React, TypeScript, React Hook Form (form state), TanStack Query (data fetching and cache), the company's React design system for controls |
| Shared front-end libraries | A shared form engine (React Hook Form based), a shared commons library (visibility, validation, save logic), and a facades library (API calls, hooks, providers) |
| Back end | A Java 17 service built on the internal service framework (Smithy-modeled APIs), running on AWS Lambda behind API Gateway, with Dagger dependency injection |
| Config | A managed config store with a web editor, optional code-review approval, development and production stages, and a generated offline Java client that reads a snapshot in memory |
| Data | DynamoDB for launch records and workflow execution records; Amazon SNS for task-completion events |
| Workflow | A workflow engine on AWS Step Functions; each feature has a workflow definition (a DAG) |
| Build and deploy | The internal build system, a CI/CD pipeline per service, integration tests with an approval step in the beta stage |
| Observability | CloudWatch metrics, alarms and Logs Insights |
| Experiments | A feature flag (A/B experiment) that gates feature launches |

## 6. How the parts fit together

```
Feature owners describe a form
        |
        v
Config store: two tables
   registry table  -> which version is current, which workflow to run
   BRD table       -> the form itself, one record per feature, product type, country and version
        |  snapshot inside the service package, refreshed from S3
        v
Launch data service (Lambda): one page-components API, one provider per kind of page
        |  list of UI components (JSON)
        v
Browser: data hook -> context provider -> form engine -> controls
        |  save / confirm / edit
        v
Launch data service -> launch-input table + SNS event -> workflow engine (BRD intake task)
```

Two projects use the same engine.

| | Launch BRD | Feature adoption BRD |
|---|---|---|
| Purpose | The BRD form for a new digital business launch | The requirements form for adding one feature to a live business |
| Page id | A fixed id for the BRD | The feature id |
| Config source | JSON files packaged in the service, plus compliance fields from another API | The managed config store |
| Change a field | Code change and deploy | Config record change, no deploy |
| Status | In production since December 2025 | Built in beta from September 2026; production stage deployed November 20, 2026 |

Both draw the form from the same page-components API with one wire format and one renderer. The detail is in `01-dynamic-brd-part-1.md` and `01-dynamic-brd-part-2.md`.
