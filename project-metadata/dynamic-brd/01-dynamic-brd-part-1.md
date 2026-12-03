# Dynamic BRD, part 1 (sections 1 to 8, and section 9 up to Flow 2)

This file covers the whole Dynamic BRD project: the launch BRD that is drawn from a page-components API, and the feature adoption configuration page that draws the same kind of form from a managed config store. Part 2 holds Flows 3 to 7 of section 9 and sections 10 to 22.

Words used here: BRD means business requirements document, the first form a client fills. "The launch data service" is the Java Lambda service that owns launch inputs and the page-components API. "The config store" is the managed config store. "The workflow engine" runs each launch as a workflow definition (a DAG) on AWS Step Functions.

## 1. Summary

Dynamic BRD means the requirements form is not hard-coded in React. A back-end API, the page-components API, returns a list of UI components. The browser turns that list into a form and saves each answer under the key named in the list. Two uses share this engine. The launch BRD draws the form for a new digital business launch from JSON packaged in the service plus compliance fields from another API. The feature adoption BRD draws a per-feature form from config-store records, so a new feature needs config records and not UI code.

The feature adoption work exists because the portal planned about 28 features that a live business can add one at a time. A React page per feature would not scale, and every form change would need a deploy. The team reused the page-components API, added a provider that reads the config store, and built one page that draws any feature.

Versioning keeps a client's submitted form stable. A version pointer in the registry table says which form version a feature uses. At workflow start the version is written into the workflow execution record. After a client confirms, the form is locked. Edit clones the launch to a draft version and re-runs the workflow when the client confirms again.

Result: 16 features (21 configs) were set up in beta, drawn by one page with no per-feature UI code. In 90 days beta served about 7,466 feature form loads across 13 features at 7 ms p50 and 35 ms p90 server time, and testers created 542 feature launches across 15 features. The feature adoption portal got a production stage on November 20, 2026; a production config-store snapshot dated November 18, 2026 lists 23 feature and product-type forms.

## 2. Context and problem

| | Before | After |
|---|---|---|
| Launch BRD | React code per field. A field change needed a deploy | A back-end list of components (JSON in the service package) and one renderer. A change still needs a deploy because the JSON ships in the package |
| Feature adoption BRD | No page. The portal showed read-only summaries. About 28 features were planned | One page for any feature. A new feature needs config records, not UI code |
| Versioning | None | A version pointer in the config store, the version recorded in the workflow record, a clone-to-draft edit path |
| Response time of the form API | Not applicable | Feature forms: 7 ms p50 in beta. Launch BRD: 1,334 ms p50 in beta because it adds a compliance call |

Problems the design had to solve:

1. A client who already submitted must keep the form they answered.
2. The form version must match the version of the workflow that runs on their answers.
3. Feature owners must change a form without a code deploy.
4. About 28 features mostly use the same few controls (radio, checkbox, toggle, text), so per-feature code is waste.
5. A stale static copy of a form could hide bad config and break the link between a BRD and its workflow.

Three similar form systems exist in the portal: the feature registry, the dynamic BRD and the technical input forms. The stated direction is one config source, one API and one transformer.

## 3. Goals, requirements and constraints

| Type | Item |
|---|---|
| Functional | Render any feature's BRD form from config without per-feature UI code |
| Functional | Save answers under stable keys; hide follow-up questions until the parent answer matches; validate before save |
| Functional | Lock a submitted form behind a controlled Edit action; edit clones to a draft and re-runs the workflow |
| Functional | Route a feature launch to its own workflow from config |
| Non-functional | Under 1.5 seconds on a cache miss (design target) |
| Non-functional | Old forms stay readable; submitted launches are never silently changed |
| Constraint | The config store has no indexes, so listing is a scan; it caps a query space at 100,000 |
| Constraint | Config changes go through an approved code review, development stage first, then production |
| Constraint | The feature adoption page is built on a shared form engine that was changing at the same time |
| In scope | Form rendering, save, review, confirm, lock, edit, version pointer, routing, caching |
| Out of scope | Authoring tools for feature owners, workflows that change based on answers, deep diffing of versions, partial workflow re-runs on edit |

First controls: radio and checkbox only, with layout by option count (three or fewer across, more stacked). Standard versus non-standard became a feature-level flag.

## 4. Users and use cases

| User | Use case |
|---|---|
| Business team member | Fills the launch BRD for a new digital business, or the feature form to add a feature to a live business. Saves, reviews, confirms, and edits after submit |
| Feature owner | Tells the team what a feature's form needs; engineers write the config records from those details |
| Portal engineer | Adds a feature with config records and a workflow definition; adds a new control by changing the engine |
| Workflow engine | Waits at the BRD intake task until the client confirms |

Success signals: the number of feature configs onboarded (8 in development on September 21, 2026 and 21 on November 2, 2026) and beta usage (about 7,500 form loads across 13 features). After a production dial-up the design's metrics are onboardings started, workflows started and time to adopt a feature. No adoption data existed in production when the metrics were pulled on November 4, 2026.

## 5. Architecture

### 5.1 Components

| Component | Role | Technology |
|---|---|---|
| Registry table (config store) | One record per feature, product type and country: the BRD version pointer, the workflow name, name, title, description, active flag, available configurations, a blocked-onboarding flag | Managed config store, offline snapshot |
| BRD table (config store) | The form: a list of field records per feature, product type, country and BRD version | Managed config store, offline snapshot |
| Launch data service | Page-components API, create, update, submit and clone launch input, feature detail | Java 17, internal service framework, Dagger, Lambda, API Gateway |
| Wire model | The UI component, the request and the response | Smithy, plus a generated TypeScript client |
| Workflow start library | Starts and restarts workflow runs, reads the registry, resolves approved versions | Java library shared by services |
| Facades library | The page-components call, the data hook, the config context provider | TypeScript |
| Shared form engine | Translates UI components into form inputs, draws them | TypeScript, React, React Hook Form |
| Shared commons library | Visibility rules, validation parsing, save-payload builder, required-group rule | TypeScript |
| Design-system bindings | Wrappers that connect each design-system control to React Hook Form | TypeScript |
| Feature adoption website | Details page, dashboard, configuration step, review, confirm, edit | TypeScript, React |
| Launch website | The launch BRD dashboard | TypeScript, React |
| Workflow definitions | One DAG per feature (17 DAG files at the time of reading); each starts at the BRD intake task | Workflow definition language |
| Task definitions | Per-workflow task settings, including the BRD intake task | TypeScript |

### 5.2 Diagram

```
Feature owner details -> engineers write config records
   (config-store web editor; approved code review; development stage, then production)
        |
Registry table: feature, product type, country ANY
   BRD version pointer: "1.0"
   workflow name: for example the free-trial web-subscription workflow
BRD table: feature, product type, country ANY, BRD version
   form: list of field records
        |  snapshot packaged in the service (production or development)
        |  + refresher that polls S3 every 60 seconds
        v
Launch data service Lambda
   page-components handler
     1. load the launch record -> product type
     2. pick the provider by page id (map built at startup)
          launch BRD page          -> JSON in package + overrides + compliance fields
          a feature id             -> config-store provider
          select-systems page      -> select-systems provider
          payment pages            -> payment providers
     3. config-store source: read the form, map each record one to one -> UI component list
   response: { components: [...], metadata }
        |
        v
Browser (feature adoption website)
   data hook (TanStack Query, session storage, 10 minutes) -> config context provider
   form provider (React Hook Form; blank, then config defaults, then saved answers)
   configuration step -> build form -> form step -> dynamic form -> switch on input type
   -> design-system controls
   Save    -> build save payload -> update launch input (hidden fields marked for delete)
   Review  -> read-only table from the same components
   Edit    -> clone launch input as a draft version
   Confirm -> submit launch input (BRD intake task, SUCCESS, optional edit flag)
        |
        v
SNS client-input-update topic -> queue -> listener Lambda -> workflow engine: BRD intake done -> downstream tasks
                              -> second queue -> ingestion Lambda (launch data for the AI assistant)
Workflow execution record: { workflow context, BRD version } written at start
```

### 5.3 Environments

| Environment | Detail |
|---|---|
| Launch data service | Beta, gamma and production stages. Beta in us-west-2, production in us-east-1. Separate accounts hold the launch-input tables and the workflow execution tables |
| Config store | Development and production stages. The production domain reads the production snapshot; every other domain reads the development snapshot |
| Feature adoption website | Beta stage first. A production stage and account were added; production deployed on November 20, 2026 |
| Launch website | Production, with several branches over time |

### 5.4 Two BRD flavours, one renderer

| | Launch BRD | Feature adoption BRD |
|---|---|---|
| Page id | A fixed id for the BRD | The feature id |
| Back-end config | JSON in the package (a base file plus per-product override files) and compliance fields from another API | Config-store BRD table |
| Change a field | Code change and deploy | Config record change, no deploy |
| Layout | One wizard step per section | One step with all sections |
| Server time in beta (30 days) | 1,334 ms p50, 2,640 ms p90 (17,970 requests) | 7 ms p50, 35 ms p90 (4,053 requests) |

### 5.5 Three similar form systems

The feature registry, the dynamic BRD and the technical input forms are three similar systems. A reviewer from the technical-inputs side pointed this out. The direction is one config-store source, one API and one transformer. Moving the launch BRD's base form and per-product overrides into config records by product type is the sketched path; compliance fields would stay API-driven, and both would run side by side with output comparison before a switch.

### 5.6 Bundle product onboarding

A bundle product was onboarded to the page-components registry in September and October 2026, together with approved workflow versions for the bundle in the approved-version registry. It is live in the launch workflow platform.

## 6. Data model

### 6.1 Config-store tables

| Table | Key fields | Content |
|---|---|---|
| BRD table | feature id, product type, business country (always ANY now), BRD version, attribute name | One attribute holds the form: a list of field records |
| Registry table | feature id, product type, business country (ANY), attribute name | One attribute per field. The November 18, 2026 development snapshot has 13: active flag, blocked-onboarding flag (added November 2026), feature group, is-standard flag (marks a standard or non-standard feature), name, title, description, BRD version pointer, available configuration, marketplace readiness, workflow name, related features and insight. It covers 23 feature and product-type records. Marketplace readiness and workflow name exist for 22 records, related features for 17 and insight for 4 |

Query keys are five fields for the BRD table (feature id, product type, business country, BRD version and attribute name) and four for the registry table (the same without BRD version). The attribute name is fixed because the whole form is one attribute. The offline client only answers lookups that were pre-built into the snapshot (see section 8 and the country ANY story in section 16).

Forms per product type: product type is part of the lookup key and the page-components handler reads it from the launch record. The same feature therefore has separate records per product type. Free trial, for example, has separate records for the Amazon wallet, Apple and Google product types. The production snapshot of November 18, 2026 lists 23 forms (section 17.2). When a product type has no record for the feature, the lookup returns nothing, the source throws an illegal-state error and the page shows the error alert; the registry lookup likewise throws an invalid-input error when no workflow name exists for the pair.

Example registry record (shortened, plain-word field names):

```
feature: free trial        product type: web subscription        country: ANY
BRD version pointer: "1.0"
workflow name: the free-trial web-subscription workflow
name / title / description: text shown on the details page
active: true               blocked onboarding: false
available configurations: a list of option labels
```

### 6.2 A field record (the config-store struct)

One record per UI component, recursive through children.

| Field | Meaning |
|---|---|
| component type | radio, checkbox, toggle, text, textarea, select, group, collection and others |
| header, description, label, placeholder | Text on screen; the description can hold markdown |
| section | The section the field belongs to |
| launch input key | The key the answer is saved under |
| dependency, is-conditional, is-disabled | Visibility and read-only flags |
| option layout | Radios side by side or stacked |
| input options | Name, value, label, description for each choice |
| validation rules | Rule id plus parameters as a key/value list |
| dependent-on | A key/value list: show this field when the other field equals the value |
| props | A key/value list; every value is a string (default value, hide-from-form, tag, rows, constraint text, disclaimer) |
| children | Nested field records |

The record was made the same shape as the wire UI component on purpose, so the mapping is a one-to-one copy with recursion for children. A later change added the props mapping, which is how defaults reach the page.

### 6.3 The wire UI component

Fields: component id, header, description, launch input key, label, placeholder, input options, section, validation rules, children, dependency, dependent-on, a visible-when condition tree, is-conditional, is-disabled, option layout, a non-standard marker, a collection definition, width, and props (a document of strings). Wire fields are optional, so old clients keep working when a field is added.

The wire model is richer than the config-store mapping: the visible-when tree, the non-standard marker, the collection definition and width are not copied from config records today. Config records therefore use dependent-on for show and hide.

### 6.4 Example config record (free trial, web subscription, shortened)

```
group "Free Trial" (section: free trial)
  radio  key: free trial            options: Yes / No           layout: horizontal
  radio  key: free trial days       shown when: free trial = yes
         options: 7, 14, "30 days (Most Common)", other
         text   key: free trial days other    shown when: days = other
```

It is a tree. A group holds a yes/no radio. If the answer is yes, a second radio appears with 7, 14 or 30 days. If the client picks "other", a text box appears. The whole response is about 1.2 KB. Free trial's config is about 1,400 characters with 3 inputs. The largest development config (an à la carte borrow feature) is about 13,000 characters with 15 inputs.

### 6.5 The wire response for that example

```
response
  components
    group "Free Trial" (section: free trial)
      radio   (key: free trial; layout: horizontal; options: yes "Yes", no "No")
      radio   (key: free trial days; shown when: free trial = yes;
               options: 7, 14, "30 days (Most Common)", other)
        text  (key: free trial days other; shown when: free trial days = other)
  metadata
    feature version: "default"
    page id: the feature id
```

The metadata is a stub: the feature version is the fixed word "default". The design wanted a content hash and a generated-at time.

### 6.6 Stores that hold answers and versions

| Store | Keys | Fields |
|---|---|---|
| Launch-input table (DynamoDB) | launch id plus launch record version | A map of launch input key to string answer, an active flag, product type. A draft clone has the active flag off and a bumped version |
| Workflow execution table (in the workflow account) | launch id plus workflow execution id | Workflow execution metadata = workflow context and BRD version; workflow id; status; active flag |
| Static launch BRD config (in the service package) | not applicable | A base file (page id, version, base components, metadata) and a per-product override file (additional components). The base file is 1,529 characters with 4 sections listed in its metadata |
| Delete marker | not applicable | A protected sentinel value, "marked for delete", saved for a hidden field |

Example launch-input record (sample values, no real ids):

```
launch id: a generated id            launch record version: "1.0"
active: true                         product type: web subscription
answers: { feature id: free trial, free trial: yes, free trial days: 14, project name: ... }
```

Example workflow execution record (sample values):

```
launch id + workflow execution id    workflow id: the free-trial workflow
status: in progress                  active: true
metadata: { workflow context: the approved version number, BRD version: "1.0" }
```

Two versions exist and must not be mixed. The launch record version changes on every edit draft (a client can have three launch versions, all on BRD 1.0). The BRD version changes only when the form changes. Mixing them would force a new form version on every edit. Answers are business choices for a feature, saved as key/value strings (for free trial: whether to offer one and for how many days; for pause and resume: pause types and minimum lengths). It is internal business configuration, not customer data. Configs are tens of records, each under about 13,000 characters.

### 6.7 Retention

Old BRD versions stay in the config store forever; published versions must never be edited or deleted. Draft launch records stay until activated.

## 7. Interfaces

| Operation | Method and path | Caller | Input | Output |
|---|---|---|---|---|
| Page components (console route) | GET on the launch console path; browser path prefixed with the API gateway prefix | Browsers through the facade | query: launch id, launch version, page id (required), BRD version (optional; the model says an omitted value means latest) | components list, metadata map |
| Page components (IAM route) | GET on the new-business path, AWS IAM auth | Service callers | same | same |
| Get launch input | GET | Facade | launch id, version, business id; headers for the auth context and the required permission | the launch record with saved answers |
| Update launch input | PATCH | The configuration step on Save | launch id, launch version, answers (all values stringified); a header with the launch id | status; the hook throws on a null or failure status |
| Submit launch input | POST | The confirm hook | task id (BRD intake), task status SUCCESS, workflow execution id, task execution id, answers, optional edit flag | status; publishes to SNS |
| Clone launch input | PUT | The edit hook | launch id, active version, operation type feature-adoption edit | the new draft version |
| Create launch input | PUT | The details page Continue button | operation type feature adoption, product type, client business, onboarding input including the feature id | launch ids |
| Get feature detail | GET under the feature adoption prefix | Details page | feature id, product type, country, business id | feature text, configurations, BRD version, blocked-onboarding flag |
| Get features | GET | Feature list page | none | feature list |
| Get business launches | GET | Business launch list | adds a feature id; feature launches (their own launch source since November 10, 2026) are added to a platform request only when the feature flag is on | launch list |

The browser sends the page-components request with a 5,000 ms API timeout. Authentication: console calls go through the portal's console authorizer on API Gateway; users sign in through corporate single sign-on; IAM routes use AWS IAM.

Errors: the handler wraps every exception as a dependency-failure exception carrying the page id. An unknown page id is therefore also a dependency failure (a 5xx), not an invalid-input error. An empty config-store result throws an illegal-state error, so a missing config fails loud and does not draw an empty form. A missing workflow name on create throws an invalid-input error.

The submit event is a notification to the SNS client-input-update topic with task id, status code, task status, an is-edit-request flag, marketplace code and product type.

Example update call (keys and sample values; the launch id travels in a header, not the body):

```
PATCH update-launch-input        header: launch id
body: { launch version: "1.0", answers: { free trial: "true", free trial days: "14" } }
reply: { status: SUCCESS }
```

Example submit call:

```
POST submit-launch-input         header: launch id
body: { launch version: "1.0", task id: BRD intake, task status: SUCCESS,
        workflow execution id, task execution id, answers: { ...,
        requirements confirmation complete: "true" }, edit flag: optional }
reply: { status }  side effect: one message on the client-input-update topic
```

Example clone call: `PUT clone-launch-input` with launch id, the active version and the operation type feature-adoption edit; the reply holds the draft's launch version.

Error cases:

| Case | Result |
|---|---|
| Neither or both of launch id and wave id on update or submit | Invalid-input error |
| Launch id without a version on update | Invalid-input error |
| Launch id and version not found on update | Invalid-input error |
| An answer fails a registered validator | Client-input-validation error with a map of key to message |
| Launch id not found on get-launch-input | Unknown-launch error |
| Any other exception in page components, update or the data store | Dependency-failure error (5xx) |
| Unknown page id | Dependency-failure error (5xx) |
| Authorizer denies | The call stops at the gateway and returns status 400 with a JSON body holding the authorizer's message, an error type and the request id. It is not 403, because the portal's front-door routing layer turns a 403 from an IAM-authenticated back end into an empty 500 |

## 8. Configuration, flags and environments

| Item | Value | Where |
|---|---|---|
| Feature flag | Gates feature launches in the business launch list, and the "discover features" card | Launch data service, feature adoption website |
| Config-store stage | The production domain reads the production snapshot; every other stage reads the development snapshot | Config-store Dagger module |
| Snapshot refresher | Two role settings (a snapshot role and an access role, chained), both required; polling 60 seconds; falls back to the bundled snapshot when a grant is broken; the effective cadence follows the invocation rate because Lambda freezes the refresher thread between calls | Launch data service |
| Country key | ANY for every lookup in both tables | Provider and the shared reader |
| Query-space pins | Development pins to ANY for both tables, November 2, 2026. Production pin change requests were raised on November 5, 2026 | Config store |
| Browser cache | TanStack Query stale time 600,000 ms (10 minutes), persisted in session storage; key = [BRD version, launch id, launch version, page id] | Facades library |
| Default versions in the feature adoption website | BRD version "1.0", launch version "1.0" | Website constants |
| SNS topic | A configured client-input-update topic | Submit processor |
| Cross-account access | The config store is reached through development and production access roles | Service |
| Snapshot packages | Written by config-store automation (one commit per config revision). The launch data service auto-builds the registry package, not the BRD package; new BRD snapshots reach the Lambda through the S3 refresher or a dependency-set merge | Build system |

Registry counts: the store pre-builds one query row for each record and each attribute present, so rows = records times attributes. The development registry snapshot had 21 records and 212 rows on November 3-4, 2026, and 23 records and 272 rows on November 18, 2026. The growth is two more records plus the blocked-onboarding and related-features attributes.

## 9. End-to-end flows

Flow 1 covers the launch BRD. Flow 2 is the full rendering path of the feature adoption BRD, hop by hop. Flows 3 to 7 (versioning, workflow start, caching, the compliance path and the country ANY migration) are at the start of part 2.

### Flow 1. Launch BRD dynamic rendering

Trigger: a client opens the launch BRD dashboard for a new digital business.

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 1 | Launch website. Mounts the config context provider with the fixed BRD page id | Launch id | A request | On older branches a folder of static fallback configs exists. The newest branch's standard dashboard and review pages mount the provider without a page id and read the commons config instead (section 22) |
| 2 | Facades. Build the browser fetch | Launch id, launch version, page id, BRD version | GET page components | Both versions default to "1.0" |
| 3 | API gateway and console authorizer | The GET with the session cookie and launch id | Allow, then route to the console activity | As Flow 2, hop 3b |
| 4 | Page-components handler. Loads and aggregates the launch inputs | Launch id and version | A map of launch input to string | As Flow 2, hop 4 steps 14 and 15 |
| 5 | Provider factory. Picks the provider | Page id | The launch BRD provider | The map is built at startup; a duplicate page id fails startup. The launch BRD provider owns only the BRD page id |
| 6 | Launch BRD provider, constructor. Loads the base JSON | The base file in the package | Base components, cached | Loaded once per container; a missing base file fails the Lambda cold start |
| 7 | Launch BRD provider. Adds product overrides | Product type | Base plus that product's additional components | Maps product type to an override key (for example a wallet subscription product type maps to the web subscription key); the merge is additive |
| 8 | Launch BRD provider. Adds compliance fields | Product type and marketplace name | One select component per compliance decision attribute | See Flow 6. A failure is logged and ignored |
| 9 | Handler. Returns | Components | Components plus metadata (version "default", product type, has-product-override) | None |
| 10 | Browser, step hook. Builds the wizard steps from the page config | Components, grouped by their section | One wizard step per section | With no config for the page (subscriptions today) the dashboard falls back to the commons config for its steps |
| 11 | Browser. Same chain as Flow 2 from hop 5 (provider state, seed, wizard), then hops 6 to 8 | Components | The wizard drawn from those steps | The launch BRD does not use the feature configuration step or the select-systems hop |

Failure paths: any exception becomes a dependency-failure exception with the page id. Missing compliance data does not fail the call.

Launch BRD save, review, confirm and edit: these use the same console operations as the feature adoption BRD (update-launch-input, submit-launch-input for the BRD intake task, clone-launch-input) and the same task lock rule (the BRD is frozen when downstream tasks consumed it). The launch workflow platform has integration tests for Edit BRD and Confirm BRD.

```
Browser -> config provider -> data hook -> GET page components
  -> gateway -> console authorizer -> console activity -> handler
     -> launch-input read (DynamoDB) -> provider factory -> launch BRD provider
        -> JSON base + overrides -> compliance-definition call (extra API call)
  <- { components, metadata }
Browser -> build form -> dynamic form -> controls
```

### Flow 2. Feature adoption BRD: the full rendering path, from config records to the screen

Trigger: a client opens the feature adoption dashboard for a feature launch. The path has these hops, in order:

| Hop | Job of the hop |
|---|---|
| 0 | Publish: config records become a snapshot inside the service |
| 1 | Start: details page creates the launch and starts the workflow |
| 2 | Dashboard: pick the feature, mount the config provider |
| 3 | Fetch and cache in the browser |
| 3b | Gateway: authorize and route the request |
| 4 | Back end: read the launch, pick the provider, read the config, map to components |
| 5 | Browser state: provider, three-layer seed, wizard |
| 6 | Translate components into form inputs |
| 7 | Draw the inputs |
| 8 | The client edits |
| 9 | Save (validate, build payload, update call, update processor, cache) |
| 10 | Review, confirm, lock |
| 10b | Event to workflow: the confirm message completes the intake task |
| 11 | Edit after submit: clone to a draft |
| 11b | Edit restart: the confirm of a draft starts a new run |

Every table below has the same columns: the part and its job, its input, its output, and the rule or condition it applies. "None" means the part has no condition of its own.

#### Hop 0. Publish: from config records to the snapshot in the service

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 1 | Config-store web editor. Engineers write the form records and the registry record from the feature owners' details | Feature owner details: fields, options, rules, workflow name | A saved config revision in the development stage, then the same in production | A code review must approve every change to both tables. Development first, production after |
| 2 | Config-store automation. Packs each revision into a generated offline-client package, one per table | A config revision | Snapshot files: documents, hierarchical queries, metadata and queries. One commit per revision (for example a revision of the BRD table on November 18, 2026). A development copy sits beside the production one | A lookup is answered only if its key combination was pre-built into the snapshot. The keys are business country code, attribute name, feature id and product type, plus BRD version for the BRD table only |
| 3 | Build system, dependency set. Brings the snapshot package into the launch data service build | The snapshot package version | A Lambda package with the bundled snapshot. The service auto-builds the registry package; the BRD package arrives through the S3 refresher or a dependency-set merge | The production domain reads the production snapshot; every other domain reads the development snapshot |
| 4 | S3 refresher inside the Lambda (config-store Dagger module). Replaces the in-memory snapshot while the Lambda runs | Two role settings (a snapshot role and an access role), both required; the snapshot object that the config-store automation writes to S3 | A new in-memory snapshot, swapped in without a restart | Polls every 60 seconds; Lambda freezes background threads between calls, so the real cadence follows the call rate. If a grant is broken or the refresh fails it keeps the last or the bundled snapshot |
| 5 | Java access wrapper. Returns the offline client and a list client from settings | Settings | The BRD client and the list client used by the config-store source | None |
| 6 | Query-space rule (config store). Limits how many lookups it pre-builds | Query sets for the BRD table (added July 28, 2026) and the pins to country ANY (November 2, 2026, development) | A query space under the 100,000 limit | See Flow 7. Size evidence: the development BRD snapshot (stage version 4, October 21, 2026, one record: free trial for the wallet product type, version 1.0) holds 505 hierarchical query rows for that single record, one per business-country value (505 distinct two-letter and three-letter codes), and 1 plain query row (country ANY). The registry table showed 251 rows per record |

#### Hop 1. Details page to workflow start (before the form)

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 1 | Get-feature-detail call. Shows the feature on the details page | Feature id, product type, country, business id | Feature text, available configurations, the BRD version pointer, the blocked-onboarding flag, the registry insight | An inactive or missing registry record throws a feature-not-found error. Since November 3, 2026 the page shows the registry description, display names for product types and the registry insight |
| 2 | Details page, Continue button. Creates the launch | Operation type feature adoption, feature id, project name, business name, desired launch date, two flags set to true (create a general-ledger partner group, mark the business as launched in the system of record), product type, client business | A PUT create-launch-input call | Since November 3, 2026 the launch date picker disables today and the next two months. This is a browser rule only: the create path stores the date and no check of it was found in the back end |
| 3 | Launch input creator. Picks the workflow | Feature id and product type from the request | A workflow name, for example the free-trial web-subscription workflow | The lookup key is the feature id and the product type only. Since November 3, 2026 it takes no country and no longer needs a country in the marketplace data (the page and detail lookups still send ANY). An empty name throws an invalid-input error ("no workflow name for feature and product type") |
| 4 | Launch input creator and workflow start library. Writes the launch record, starts the workflow, records the version | The launch record, a new workflow execution id, feature id, country, feature-flag treatments | A launch-input record; a running workflow; a workflow execution record holding the workflow context and the BRD version | Version rules are in Flow 3 and Flow 4. Duplicate rule (November 10, 2026): a create is rejected with a duplicate-onboarding error when the same business already has a launch of the same feature id whose country codes overlap; the existing-launch count is filtered by feature id. Feature launches carry their own launch source, apart from the launch workflow platform's source (see section 7) |
| 5 | Details page. Opens the dashboard | Launch id, launch version, feature id | The dashboard URL | None |

#### Hop 2. Dashboard route and config provider

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 6 | Dashboard page. Finds out which feature this launch is | URL; else the in-memory launch context; else a get-launch-input call | Feature id, product type | First source that has a value wins |
| 7 | Dashboard page. Mounts the config context provider, then the form provider, then the dashboard content | Feature id as the page id; launch version "1.0"; BRD version from a URL parameter, default "1.0" | Providers in place | The launch version is the fixed "1.0", so a draft version number never changes the cache key. Each launch still has its own entry per BRD version and page id, because the key also holds the launch id |

#### Hop 3. Fetch and cache in the browser

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 8 | Config context provider. Asks the data hook for the component list | Launch id, launch version (default "1.0"), BRD version (default "1.0"), page id | A call, or nothing | The request is enabled only when a page id exists |
| 9 | Query options. Build the cache key and persistence | The four values above | Key = fixed prefix, BRD version, launch id, launch version, page id. Saved in session storage | Stale time 600,000 ms (10 minutes). Initial data comes from storage and fetched data is written back, so a reload in the same tab inside 10 minutes makes no call |
| 10 | Network function. Sends the GET with API metrics and auth-error handling | The four query parameters | A components list and metadata, or an error | 5,000 ms timeout. A null response throws a "could not get page components" error |

#### Hop 3b. Gateway: authorize and route

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 11 | API gateway console route. Receives the GET on the console path and calls the authorizer before the Lambda | Request with the portal's session cookie and the launch id in the query | An allow or deny decision from the authorizer | Every console operation names the same authorizer. The authorizer never sees a request body, so identifiers travel in the query (reads) or in headers: launch id (update, submit, clone, status update, upload url, add link), wave id (update, submit, clone), client business (create) and a user header on the other operations |
| 12 | Console authorizer (a Lambda in the portal platform). Checks who is calling | The session token (a signed JWT in a cookie) and the launch id | A policy that allows or denies the route | A denied call never reaches the launch data service and returns status 400 with a JSON body (message, error type, request id). The authorizer is a request-type authorizer with cross-account signed-request auth. No identity source is declared on purpose: the gateway answers 401 without running the authorizer when a declared source is missing, and the old source (a business-id query value) was on only a few of the 25 operations and on no service-to-service caller. The authorizer reads headers and the session cookie and decides itself when something is missing. Result caching is off (time to live 0) because a decision is per business and per caller; the earlier one-hour value could replay an allow to another business |
| 13 | Console activity for page components. Entry point behind the route | The request fields | Calls the shared handler; emits success, failure and latency metrics | The console and IAM operations call the same handler, so they cannot behave differently. Service callers use the IAM route with AWS IAM auth |

#### Hop 4. Back end

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 14 | Handler, launch read. Loads the launch record | Launch id and launch version | A response with saved answers, task outputs, launch documents, product type, wave id | The record is read by id and version; with no version it reads the active record. A missing record throws an unknown-launch error |
| 15 | Handler, aggregation. Merges the sources into one map | The response above | One map of launch input to string: saved answers, then task outputs, then documents (latest finalized version only), then the wave id | Later sources overwrite earlier ones with the same key. The provider later reads product type from this map |
| 16 | Provider factory. Finds the provider for the page id | Page id | One provider | The map from page id to provider is built at startup from the registered providers; a duplicate page id fails startup. An unknown page id becomes a dependency-failure error (5xx). The feature provider's page ids are every feature id in the BRD table, listed once per Lambda container, so a feature added after a container started has no route until a new container starts; form content changes arrive within about a minute |
| 17 | Feature provider. Reads the form for this launch | Aggregated map, request | The lookup context | Product type comes from the map, country is the fixed ANY key, the BRD version comes from the request. It logs the page id, product type, country and version. Overlaying saved answers as defaults is not done in the back end |
| 18 | Config-store source. Reads the form from the offline client | Feature id, product type, country ANY, BRD version | A list of field records | An empty result throws an illegal-state error ("no BRD config found for feature"), so a missing config fails loud. A null BRD version also misses, because the lookup does not treat null as "latest" |
| 19 | Config-store source, mapping. Converts each field record to a wire UI component | A field record | A UI component | Copies one to one: component type becomes component id (default "text"), header, description, launch input key, label, placeholder, section, dependency, is-conditional, is-disabled, option layout, input options, validation rules; dependent-on turns from a key/value list into a map; props turn into a string map wrapped as a document; children map recursively. Props stay strings, so a toggle default arrives as the text "true" |
| 20 | Handler. Returns the response | Components | Components plus metadata (feature version "default", page id) | None |

#### Hop 5. Provider state, form seed and wizard (browser)

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 21 | Config context provider. Shares the config with every child | The response | The component list; the config version (from the metadata's feature version); a map keyed by launch input key; default values (each component's default-value prop); loading and error flags | The launch BRD metadata names its version key differently, so the config version is undefined for launch BRD pages and nothing reads it; the feature adoption page does not use it either. Using the hook outside the provider throws |
| 22 | Form provider. Creates the form and seeds it once per loaded content | Component list; saved answers from a get-launch-input call | A React Hook Form with values and a reset | Three layers: blank (collection rows and the desired launch date), then config defaults, then saved answers. Saved answers win. The first seed keeps values the client already typed |
| 23 | Seed helpers (form engine). Build and hydrate the values | Components, a base layer, an overlay | Values for every declared field | The blank layer keeps only collection seeds. The overlay turns the text "true" into a boolean for toggles and checkboxes only, so a radio whose options are "true" and "false" keeps its string. Multi-selects and collections are parsed from their stored text. Unknown keys pass through |
| 24 | Dashboard controller and wizard. Show the step the client is on | Declared keys, saved inputs, the launch summary, URL version, a select-systems flag | Wizard props: the step list and the landing step | See steps 24a to 24g |
| 24a | Stages (dashboard step generator) | The five statuses of step 24b | Five stages: "feature requirements" (holding the nested "feature configuration" step), "select systems", "review", "onboarding" and "launch" | Select systems is always on for feature launches (the page passes true). Later stages sit in the main list only once reachable and wait in a collapsed "upcoming" group until then; the group is left out when every stage is reachable |
| 24b | Completion rules (controller) | Saved answers, declared keys, the summary | Five statuses | An answer counts only if it is a non-blank string. Configuration saved: at least one declared key is answered, or the review is submitted. Review submitted: the confirmation key is "true" or the BRD intake task is settled (success, success while paused, or skipped). Select systems complete: its confirmation key is "true" or the review is submitted. Onboarding complete: launch status is onboarding completed or launched. Launched: launch status is launched. The intake task merely existing is not a signal, because the workflow engine creates it in progress within seconds of the launch |
| 24c | Unlock rules (generator) | The statuses | Which stages are enabled | Select systems opens when the configuration is saved. Review opens when select systems is complete (or when the configuration is saved if select systems is off). Onboarding opens when the review is submitted. Launch opens when onboarding is complete |
| 24d | Lock rule for the requirements stage | Review submitted, edit-draft flag | Requirements and configuration steps disabled or open | Disabled after the review is submitted, so a confirmed form cannot be changed. They reopen while an edit draft is open (the URL version equals the summary's draft version) |
| 24e | Landing-step rule (generator) | The statuses | One step key | Walks back from the end: launched or onboarding complete goes to launch; review submitted goes to onboarding; configuration saved goes to select systems when select systems is on and not complete, else to review; otherwise the configuration step |
| 24f | Landing latch (controller) | The landing step | A step adopted once | The controller waits until the config keys and the saved answers have both loaded, then adopts the landing step once per launch. After that only an explicit step request (for example after a confirm) moves the client, so a background status change never navigates them away |
| 24g | Optimistic override (controller) | A status the page sets right after an action | The status shown at once | The override belongs to one launch and clears as soon as a fresh summary reflects the same value. After a confirm, a "waiting for the intake task" state holds while the review is submitted but the intake task is not yet settled |

#### Hop 6. Translate the components into form inputs (shared form engine)

The configuration step builds the form once with a memo: when the list is non-empty it calls the form builder, otherwise the form is undefined.

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 25 | Form builder. Runs the whole translation | Component list | Sections and default values | Order: translate, attach required groups, seed defaults |
| 26 | Section translator. Groups the fields | Components | Sections keyed by each component's section (empty string when none) | None |
| 27 | Field translator. Turns one component into one form input | One component | One form input, or nothing | Picks the input type from a map of component ids. An unknown id returns nothing and the field is dropped with no error. Children are translated recursively and marked conditional. A keyless group gets a made-up key from its header so React keys do not clash; a keyless group with no children is dropped; a collection with no collection definition is dropped |
| 28 | Required-group attacher (added October 28, 2026) | Checkboxes marked as one required group | An at-least-one-ticked rule and one group error under the last member | Applies only to checkboxes in a required group |
| 29 | Seeder (config defaults added October 14, 2026) | Sections | Default values | A group recurses; a collection seeds an empty list; a multi-select seeds its default or an empty list; a toggle and a checkbox seed false; anything else seeds an empty string. A config default wins when present |

The engine has 17 component ids in its id map (toggle, checkbox, text, textarea, number, radio, select, multi-select, group, section, collection, string translations, allowed devices, payment methods, payment method selector, unique constraints, tenant profile). Number maps to the text input type and section maps to the group input type, so there are 15 distinct input types, and the draw switch has one case for each of the 15: group, checkbox, toggle, select, multi-select, text, textarea, radio, collection, string translations, allowed devices, payment methods, payment method selector, unique constraints and tenant profile. The multi-select id was added on November 4, 2026. Before it the map had 16 ids and 14 input types; after it, 17 and 15 (section 22).

What the field translator does with each JSON field:

| JSON field | Becomes |
|---|---|
| component id | The control type, from the id map |
| launch input key | The field name and the key the answer is saved under |
| header, label, description | The text on screen; the description can hold markdown |
| input options | The choices; an option with the non-standard marker gets a "Non-standard" tag |
| option layout | Radios side by side or stacked |
| validation rules | React Hook Form rules from a rule builder: required, min and max length, min and max value, a pattern, and named validators, plus an error-message getter |
| dependent-on or visible-when | One visibility node. Visible-when wins when both exist (six operators, see step 38). An equals-only map is also derived for the radio renderer |
| children | Nested fields drawn inside the parent's box |
| props: default value | The starting value |
| props: hide-from-form | Kept in the form and saved, never drawn (the check is on the string "true") |
| other props | A tag, textarea height, hint text, a disclaimer note, an exception for wave sections and a message block |
| is-disabled | A read-only control |
| collection | A table of rows the client can add to |

A radio's "other" text box comes from its child: the child's dependent-on becomes "show this box only while 'other' is picked" and is drawn next to the options.

#### Hop 7. Draw the inputs

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 30 | Configuration step. Draws one form block per section and a "Save and continue" button | Built form, loading and error flags | A loader while loading; an alert ("We couldn't load this configuration. Please refresh and try again.") on error; an alert ("Unable to load the feature configuration...") with a console warning when the built form is undefined | One state at a time |
| 31 | Form step block. Wraps the dynamic form | Inputs | Inputs, plus the compliance component as children | The compliance children are added only when a compliance definition is passed in (the launch BRD does this) |
| 32 | Dynamic form. Loops over the inputs | Form context (watch, set value, clear errors), optional title and description | One drawn input per entry, keyed by launch input key or "field-" plus the index | None |
| 33 | The switch. Decides whether to draw and which control | One input | A control, or nothing | Skips a hidden input. With a visibility node it watches the fields the rule uses and evaluates it; otherwise every dependent-on pair must match (compared as strings; an unanswered field counts as false). Then it switches on the input type; an unknown type returns null. The tree wins over dependent-on. An unset field reads as the text "false" for equals and not equals (the same rule dependent-on uses); the in operator does not apply it; the is-defined operator treats unset, null and empty text as absent; the ordering operators compare numbers. This step decides that a field is hidden |
| 33a | Extraction flag. Draws a warning icon beside a field | The field's launch input key, and the flags supplied by a provider above the form | A focusable warning icon with a tooltip, drawn beside the heading or label (standalone tables: beside the step description, else beside the title) | Marks a requirement the BRD extraction could not confidently read from an uploaded business requirements document, so a default was filled in for the client to confirm. The tooltip says either that nothing suitable was found, or what was found and where. No icon is drawn when no flag exists for the key. The extraction itself runs in the launch data service on a storage event and a new launch can be prefilled from the business's existing launches (both added October 2026) |
| 34 | Group and toggle containers | A group or toggle input | A box with heading and description; each child goes back through the same switch, so nesting works at any depth | A toggle's children are visible only while it is on. An effect stashes and clears the hidden children when it is turned off and restores them when it is turned on |
| 35 | Leaf controls and design-system bindings | One leaf input | A design-system control bound to the form by name = launch input key | See the control table below |

Controls and their bindings (each wrapper uses the controller hook and the form context):

| Control | Design-system control | Value in | Value out | Error and disabled rule |
|---|---|---|---|---|
| Radio | Radio button group (with descriptions: radio buttons plus an "other" text input) | Option value string | Option value string | Disabled when the component is disabled |
| Checkbox | Checkbox | Boolean | Boolean, saved as "true" or "false" | Group error shown once under the last member of a required group |
| Toggle | Toggle | Boolean | Boolean, saved as "true" or "false" | Children shown only while on |
| Text | Input | String | String | Error text from the rule builder |
| Textarea | Textarea | String | String | Row count from a prop |
| Select | Searchable select | Option value string | String | Error text from the rule builder |
| Multi-select | Select with several values | Serialized list string | Serialized list string | Parsed from stored text on load |

A new control type needs three engine changes: map the id, add a switch case and control, and make save convert its value. If the control also comes from the config store, the config schema and the back-end mapping need it too.

Collection sub-flow (a table of rows):

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| a | Seeder. Starts the list empty | Collection input | An empty list in the form | A collection without its definition is dropped at translation |
| b | Collection control. Draws one row of inputs (input, textarea or select) with an add button and a delete button | The list | Rows | The add button inserts a row after the clicked row; the first row's delete button is shown only when configured |
| c | Validation | Row values | Errors per input | Same rule builder as other inputs |
| d | Save-payload builder. Has its own collection builder | The list | One string (the serialized list) under the launch input key | Saved as a single string |
| e | Hydrate step. Parses the string back | Saved string | The list | None |

Design reasons: the portal already used React Hook Form in the launch workflow platform and in shared controls, it has built-in rules (required, pattern), and its watch function gives live show and hide. The JSON is the API's shape and the form input is the shape the controls need, so one translation step keeps the controls simple and lets a static list and the API list share the same controls.

#### Hop 8. The client edits

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 36 | React Hook Form. Holds all values | Typed answers | Updated values | Each field re-reads its gate through watch, so a follow-up question appears when its parent answer matches (free trial = yes shows the days question; days = other shows a text box) |
| 37 | Dependent-on rule (used by config records today) | Parent key and value | Show or hide | Equals only. Compared as strings. An unanswered parent counts as the text "false" |
| 38 | Visible-when rule (supported by the shared engine since August 2026; not mapped from config records) | A tree of conditions | Show or hide | AND/OR nodes with six operators: equals, not equals, in, is defined, greater than and less than (added with the tree, August 28, 2026). An unset field reads as "false", so a rule written as not-equals "true" reveals a field while its parent is unset. A group whose children are all unknown or malformed is dropped and the field falls back to dependent-on |
| 39 | Toggle stash | Toggle turned off or on | Children cleared and kept aside, or restored | The stash lives in the form state of the page |
| 40 | Checkbox group hooks | Checkbox changes | A revalidation and the required-group error | Shows the required-group error once per group |

#### Hop 9. Save

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 41 | Configuration step, Save. Validates | The form | Stops with the first error focused, or continues | Triggers every rule at once (required, lengths, pattern, named validators, required group). Hidden fields are not drawn, so they are not checked |
| 42 | Save-payload builder (commons library). Walks the same component tree with the current values | Components, values | A partial map of launch input key to string | A field's visibility is its explicit gate, else its parent's (a toggle or checkbox reveals children only when on). A hidden keyed field is saved as the "marked for delete" value only if the form holds a value for that key and no stored values were passed. Boolean ids are saved as "true" or "false". A multi-select and a collection save a serialized list. Everything else saves as a string |
| 43 | Update hook and facade. Send the call | Launch id, version (URL version or "1.0"), answers | PATCH update-launch-input with a launch-id header | All values are stringified. A validation error handler maps errors. The hook throws on a null or failure status |
| 44 | Gateway and console activity (as hop 3b) | The PATCH with the launch-id header | Calls the shared update handler | The launch id must be in the header because the authorizer cannot read the body |
| 45 | Update handler. Routes the request | The request | The single-launch processor | Exactly one of launch id or wave id must be present, not both; a launch id needs a version; a wave version is valid only with a wave id. Any other mix is an invalid-input error. A wave id goes to the multi-country processor |
| 46 | Single-launch update processor. Reads the record and validates | Launch id, version, answers | The existing record and a validation verdict | A bad id or version is an invalid-input error. The validator compares each answer with the stored value: unchanged answers are skipped, answers marked for delete are skipped, changed answers go to a set of registered validators that run in parallel on the inputs they apply to. Any failed validator throws a client-input-validation error carrying the error map |
| 47 | Update data-access step. Merges and writes | The record and the answers (also task outputs, documents, acceptance-test inputs, audit inputs, selected tasks) | The record written back whole to the launch-input table | A changed answer overwrites the stored one; an answer equal to the stored one is ignored; an answer marked for delete removes the key. Selected tasks replace the stored value instead of merging. Documents must have no negative version and no duplicate type and version. Any failure is a dependency-failure error |
| 48 | Update processor. Answers | Write result | Status SUCCESS | The record version does not change on update |
| 49 | Write-through cache (browser) | Sent answers | The cached get-launch-input entry rewritten with the new answers and a refreshed TTL; marked keys deleted from the cache | A filter runs twice: the first pass lists the keys sent, the second removes protected sentinels. Without this a reload would show pre-save answers |
| 50 | Advance | Save result | Optimistic "feature requirements complete" status; navigation to select systems | On error a warning toast appears and the answers stay |

Save is a partial update, so repeating it is safe.

Select-systems step (a second page-components call):

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| a | Select-systems step. Fetches its page | The select-systems page id, launch id, launch version | A component list | Uses a local data hook with its own 10-minute TTL and sends no BRD version |
| b | Select-systems provider (back end). Returns the list of systems | The aggregated launch map | One component whose props carry the task list | The task list is the first component's props (positional, as in the launch BRD). The task catalog is read under the launch's own source: the feature adoption source for feature launches, the platform source otherwise (November 10, 2026) |
| c | Select-systems step. Seeds the "customize my tasks" toggle once | Saved launch answers and saved selected tasks | The toggle on or untouched | Seeded on once, when the launch is already marked required or already holds a saved selection. Later refreshes never overwrite the client's choice. An untouched toggle stays undefined, not false |
| d | Shared payload builder. Runs on Save | The task list, the form values, the toggle | Inputs, selected tasks, a selective flag | The inputs are always two keys: the confirmation key set to "true" and the required key set to "true" or "false". Selected tasks are sent only when the toggle is on: a map of group to task ids, where a selected task also pulls in its optional dependencies, a disabled group keeps only its required tasks (or drops out), and an enabled group with nothing chosen is kept as an empty list. The selective flag is true only when the toggle is on and the number chosen differs from the number of selectable tasks; it stays undefined when the toggle was never touched |
| e | Select-systems step. Sends the save | The launch's existing answers merged with the two keys, the selected tasks, the flag, the version | An update-launch-input call | The version is the launch's own version, else the URL version, else "1.0". The update replaces the stored selected tasks |
| f | Select-systems step. Ends | The save result | On success: the step marks itself complete, shows a success toast and moves to review. On error: a warning toast, the client stays | The task executor later writes a skipped record for every task absent from the map. With the toggle off the empty selection is: no selected tasks and the required key "false", so every task runs |

#### Hop 10. Review, confirm and lock

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 51 | Review step. Draws the shared wizard review | The components and the form values | A read-only table from the same components: one block per step, hidden fields left out, toggles shown with their children, collections shown as their rows | The visibility transform runs on the components before the table is drawn, so review cannot drift from the form. Edit goes to the edit hook; confirm opens the standalone review page |
| 52 | Confirm gate. Decides whether Confirm is offered | Launch summary, product type, launch id and version, edit flag, whether values changed | Confirm enabled or disabled | Offered only while the BRD intake task is waiting, not after this session submitted, and not when the launch is paused. The BRD edit lock applies when downstream tasks already consumed the BRD; the criteria are defined per product type and the check fails closed when the task list is missing |
| 53 | Standalone review page | Launch id, version, feature id | A read-only review and a Confirm button | Mounts its own config provider (same default versions, page id = feature id) and seeds a form twice (defaults, then saved). Confirm is disabled when edit is not allowed (the business permission check for the edit operation on the client business) or the gate says so |
| 54 | Confirm hook. Builds the submit call | Workflow execution id, task execution id, the built answers | POST submit-launch-input for the BRD intake task | Needs a workflow execution id: without one the hook stops before the call with the message "Your launch is still being set up. Wait a few seconds and confirm again." The answers are rebuilt with the save-payload builder. One key is always added: requirements-confirmation-complete = "true". The submitter, the summary link and the document-hub link are added only when they have a value. Task status SUCCESS. The edit flag is set when the version equals the summary's draft version |
| 55 | Gateway and console activity (as hop 3b) | The POST with the launch-id header | The shared submit handler | Exactly one of launch id or wave id |
| 56 | Single-launch submit processor. Saves and publishes | The request | A launch record update and a notification | Reads the record by id and version; validates the client inputs; if the record is inactive and the request is an edit, deactivates the active record and activates this one; writes the record; for an active submit of a non-BRD task also updates the draft; then publishes the task-completion message. A new workflow execution id and task execution id are generated when the edit flag is true. A validation failure returns a validation error and publishes nothing |
| 57 | Event publication | Task id, status code, task status, is-edit-request flag, marketplace code, product type, launch id and version, execution ids, message | One message on the client-input-update SNS topic | One message per submit. No check stops two confirms on the same version from publishing twice |
| 58 | After submit (browser) | Submit result | Cached get-launch-input and get-launch-summary entries invalidated; the BRD intake task marked submitted for this launch and version; navigation to the dashboard with a "requested step" state of onboarding | The dashboard consumes the requested step once |
| 59 | Failure paths | Errors | A validation message (a validation exception); or, for an invalid-input exception (the record version moved), the cached components are evicted from session storage and the page shows "Configuration was updated elsewhere - please review again."; anything else gives a retry message | The eviction uses the provider's default versions, not the submit's. Two people editing at once produce a version mismatch, not an overwrite |

#### Hop 10b. Event to workflow: the confirm message completes the intake task

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 60 | SNS topic to SQS queue. Delivers the message | The submit notification | A queue message | Visibility timeout 180 seconds; retention 14 days; after 3 failed receives the message goes to a dead-letter queue that keeps it 14 days |
| 60b | SNS topic to a second SQS queue. Feeds the AI assistant's launch data | The same message | A queue message for a Python ingestion Lambda | Batch size 1, visibility timeout 3,000 seconds, 3 receives then a dead-letter queue that keeps it 14 days; the Lambda has 256 MB and a 500-second timeout. The topic policy lets the workflow account subscribe and publish. A submit therefore triggers both queues |
| 61 | User-interaction listener Lambda. Reads one message at a time (batch size 1) | The queue message | A parsed notification | Needs launch id, version, task id, status code and a message; a missing one fails the message. Any processing error is rethrown so the message retries and then reaches the dead-letter queue. The edit path in hop 11b follows the same rule |
| 62 | Event listener. Branches on the edit flag | The notification | An edit preparation (hop 11b), then normal processing | Edit requests are prepared before the task is processed |
| 63 | Processor lookup | Task id | The processor for that task, or the default processor | One processor per task id |
| 64 | Processor setup. Finds the task's execution record | Workflow execution id from the notification, or looked up from the launch id and version; task execution id, or the latest record for the task id | The in-progress task execution record | None |
| 65 | Processor process. Task-specific work | The notification | For the BRD intake task: reads the launch inputs, maps them to business use cases, then writes the acceptance-case ids, test-case ids and the use cases with no test mapping back to the launch record | Runs only when the status code is SUCCESS. A failure inside it is logged and does not stop the next step |
| 66 | Processor post-process. Closes the record | The notification | The task record with status, end time and message | Uses the task status from the message, else converts the status code. Only the fields the listener owns are updated, so a task token stored at the same time is not overwritten |
| 67 | Send task success. Resumes the workflow | The stored task token | A success call to Step Functions, which marks the BRD intake task done and lets the next tasks start | Only when the status is success or skipped. If the token is not stored yet, a metric is emitted and the task executor resumes the workflow when it stores the token |

#### Hop 11. Edit after submit

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 68 | Edit hook | Edit click on a step | True at once, or a clone call | Returns true at once before submit or when the URL is already on a draft |
| 69 | Clone call | Launch id, active version, operation type feature-adoption edit | PUT clone-launch-input; the draft's launch version | A failure or a response without a version shows an error toast and cancels navigation |
| 70 | Back-end replicator. Makes the draft | The active record | A draft record | Increments the version for that operation type, sets the active flag off, writes the client onboarding version, resets the onboarding-complete flag to "false" if present, sets the adoption status to in progress. Since September 16, 2026 onboarding need not be complete first |
| 71 | Browser. Points the page at the draft | The draft version | URL version = draft; both providers re-seed; summary and launch-input queries invalidated | None |
| 72 | Confirm the draft | Same as hop 10 | Submit with the edit flag true | The back end swaps the active records and the message carries a new workflow execution id |

#### Hop 11b. Edit restart: a confirmed draft starts a new run

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 73 | Edit request processor. Reads the old workflow record | Launch id | The latest workflow execution record | None |
| 74 | Edit request processor, workflow engine path. Builds the restart input | Launch id, new version, new workflow execution id, workflow id, marketplace, product type, stage, change number | A restart request with the edited task in the list of nodes to skip | The edited task is the BRD intake, which the client just completed, so it is skipped, not re-run |
| 74a | Workflow service, restart. Reads the old run's record and picks the context | Launch id, old workflow execution id | The context for the new run | Order: recorded context first, else the one the workflow engine reports for the active run, else "live". This is read before the stop, because after the stop the engine finds no active run |
| 74b | Workflow service, stop. Stops the old run | Old workflow execution id | The old record set to canceled, inactive, with an end time | If the stop call fails, an error is thrown, the old record is left unchanged and no new run starts |
| 74c | Workflow service, start. Starts the new run | The restart request and the context | A new run on the same context, so the same workflow definition version | The approved version is not looked up again, so an edit never moves a launch to a newer version |
| 74d | Workflow service, record. Writes the new run's record | The restart request, the old record | A new record: in progress, active, with the workflow version and BRD version copied from the old record when present, plus the context | None |
| 75 | Edit request processor, legacy path (workflows not on the engine) | The old record | The old record set inactive, status canceled, end time set; a copy of it written with the new version and new execution id | Used only for older workflows |
| 76 | Edit request processor. Cancels what is in flight | Tasks of the old run in progress | Each cancelled by a handler for its task type | Every handler first cancels the task's SLA-violation check schedule and marks the task record canceled with the edit time as its end time; errors are logged and not rethrown. Then by type: ticket handlers resolve the ticket, the approval handler cancels the approval request with a comment, the task-tracker handler comments on and closes the tracker task (since November 12, 2026), and the default handler does nothing more |
| 77 | Edit request processor. Inserts the edited task | The notification | An in-progress task record for the edited task | So the normal message processing finds a record to close |
| 78 | Event listener. Continues as in hop 10b | The notification | For an engine-run edit, only the task-specific processing runs; the record updates are done by the engine's own task preprocessor | An error in that processing is rethrown like any other (hop 10b step 61), so the message retries and then reaches the dead-letter queue |

Planned change: a change dated December 1, 2026 that is not yet on the shared main line would log and swallow processor errors on the engine edit path. Its reason is that some product types have no business-use-case mapping, so the processor fails for them. Until it merges, the behaviour is the one in step 78.

Why re-run the whole workflow on edit: it is the pattern the launch workflow platform already used, so it was known and tested. The cost is that every task re-runs even for one changed answer, and feature owners are told so. Partial re-runs need a dynamic orchestrator, which is future work.

```
Config store editor -> snapshot packages -> service package + S3 refresher
Browser: dashboard -> config provider -> data hook -> GET page components
  -> API gateway -> authorizer -> console activity -> handler
  -> launch read + aggregate -> provider factory -> feature provider -> config-store source
  <- UI component list
Browser: form seed -> configuration step -> build form -> form step -> dynamic form
  -> switch -> input -> form-hook wrapper -> design-system control
  Save    -> save-payload builder -> PATCH update-launch-input -> gateway -> update handler
             -> update processor (validate, merge, write) -> launch-input table
  Confirm -> POST submit-launch-input (BRD intake) -> submit processor -> SNS -> SQS
             -> listener Lambda -> processor -> task record -> Step Functions task success
  Edit    -> PUT clone-launch-input -> draft -> Confirm (edit flag)
             -> listener: restart workflow (skip the BRD intake) + cancel in-flight tasks
```

#### Summary of the rendering path

The page-components API returns a list of UI components. Each says which control to draw, which key it saves to, its options, its rules and when to show it. The browser fetches the list once and caches it for ten minutes. The shared form engine turns each component into a form field. A switch picks the control and draws it with the design system. React Hook Form holds the answers; show and hide rules run again on every answer. On Save the same tree is walked to build what is saved, and hidden fields are saved as "delete" so old answers do not stay. One JSON list therefore decides what the client sees, what is checked and what is saved.

Nine parts of the browser path: fetch and cache; share through context; translate JSON to form fields; fill values in three layers; draw; react to answers; check; save; review, lock and confirm.

Gaps in this path: an unknown component id is dropped silently; the data hook has no static fallback; the wire fields visible-when, non-standard marker, collection definition and width are not mapped from config records.

What the client sees when something goes wrong:

| Case | What the client sees |
|---|---|
| Still loading | A spinner |
| API error | "We couldn't load this configuration. Please refresh and try again." |
| Empty list | "Unable to load the feature configuration..." and a console warning |
| Unknown component id | The field is skipped with no error (known gap) |
| Save fails | A warning toast; the answers stay on the page |

Visibility is checked twice, when drawing and when saving. Drawing decides what the client sees; saving decides what to delete. Both read the same rule from the JSON, so they agree.

Performance of the browser path: the form is built once per config with a memo, the list is cached for 10 minutes and the response is about 1.2 KB. Unit tests exist for each engine part (the field translator, the form builder, the field-rule builder, the hydrate step and the dynamic form component), and the configuration step has its own tests (296 lines in its first code review).

#### Providers behind the page-components API

| Provider | Page ids | Source | Output |
|---|---|---|---|
| Launch BRD provider | One fixed id for the launch BRD | Static JSON in the package, product overrides, compliance fields | Components plus metadata (Flow 1) |
| Feature provider | Every feature id in the BRD table | Config-store BRD table | Components plus metadata (hop 4) |
| Select-systems provider | The select-systems page id | The aggregated launch map | One component whose props carry the task list |
| Payment providers (two) | Two payment page ids from the first version of the API (2025) | Static payment input definitions | A component list for payment inputs. |
