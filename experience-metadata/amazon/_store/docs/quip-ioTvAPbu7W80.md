# Post-Launch Feature Adoption Design

| Field | Value |
|---|---|
| Type | Quip document |
| ID | ioTvAPbu7W80 |
| Project | Dynamic BRD |
| Words | 5680 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- 1. Executive Summary
- 2. Problem Statement / Current State
  - 2.1 Current State
  - 2.2 Gaps in the Current System
  - 2.3 Why Now
- 3. Requirements
  - 3.1 Functional Requirements
  - 3.2 Non-Functional Requirements
  - 3.3 Feature Catalog
  - 3.4 Out of Scope for this document
- 4. User Journey
- 5. Technical Architecture
  - 5.1 System Overview
- 6. Data Model & APIs
  - 6.1 Feature Registry
  - 6.2 ClientLaunchInput Table
  - 6.3 API Operations
- 7. Workflow Execution
  - 7.1 ORCA DAG
  - 7.2 Task Types
  - 7.3 Execution Flow
  - 7.4 DAG Structure — Pause & Resume \(Example\)
  - 7.5 Feature Data Collection
  - 7.6 Failure Handling and Rollback
- Appendix A: Feature Catalog
- Appendix B: Feature Registry — Detailed Schema
  - ACS Schema Definition
  - Sample ACS Record — Pause & Resume (1P Subscription)
  - LADMS Java Client \(ACS generated\)
  - DynamoDB Alternate — Full Attribute Schema
- Appendix C: ORCA PDL Code

## Content

---
## 1. Executive Summary
Digital Central guides Amazon's digital businesses through the full product launch lifecycle. Once a product is live, however, there is no equivalent experience for enabling new features. Clients who want Grace Period, Geocheck, or Soft Decline Retries on a live product must identify the responsible DA team, file a SIM ticket, and track progress themselves — a process that is slow, inconsistent, and invisible.
​
Post-Launch Feature Adoption closes this gap with a self-serve experience for feature discovery and adoption built within Digital Central. The central entry point is the Feature Hub — a global, searchable catalog of all available features, accessible from DC Home, Search & Parker, or My Launches. From the Hub, clients navigate to Feature Detail Page surfacing Parker AI insights, marketplace readiness, and configuration previews. Clicking "Start onboarding" opens a marketplace selection modal, after which clients proceed through a guided wizard: Feature Configuration → Feature Review → Feature Launch Dashboard.
​
On the backend, a new ACS config store, reuses existing _ClientLaunchInput_ DynamoDB table for storing feature adoption client inputs and two new APIs would be added to LADMS. All orchestration runs through the existing ORCA → Step Functions infrastructure. The ORCA workflow starts when the client submits the marketplace modal — the BRDIntake step covers both the Feature Configuration and Feature Review pages. The architecture extends to IAP, ALC, Royalties, and Bundles without schema or workflow changes.
---
## 2. Problem Statement / Current State
### 2.1 Current State
When a client wants to enable a feature on a live product today, the process is entirely manual:
* The client identifies which DA team owns that feature's configuration
* They file a SIM ticket directly with that team
* They provide inputs through back-and-forth email or ticket comments
* They check back periodically to see if it is done
There is no central place to see what features are available, no guided process to collect the right inputs, no shared visibility into adoption progress, and no self-serve path of any kind. This is true whether or not a business used DC for their initial launch.
### 2.2 Gaps in the Current System
Four gaps exist in the current system:
* Features are not a first-class concept in DC — there is no single source of truth for what features exist, what they require, or which products have adopted them.
* No post-launch workflow entry point — ORCA supports net-new DAG executions, but nothing currently triggers one for a single feature on a live product.
* No client-facing discovery UI — clients cannot browse available features in DC; they must know who to ask.
* No adoption tracking — there is no shared visibility into what is in progress, completed, or failed across features and products.
### 2.3 Why Now
Features are a material driver of subscriber retention and monetization — clients who do not know what is available or find the process too difficult simply do not adopt. With 28 configurable features across 1P Subscriptions, IAP, ALC, and Royalties (see Appendix A [Quip doc hA8BAmUKARqj: Post Launch Feature Adoption Design]), the current ad-hoc model does not scale. Bringing feature adoption into DC as a first-class ORCA workflow — the same infrastructure that handles initial launches — solves this across the full catalog at once and reaches all businesses regardless of whether they used DC to launch.
---
## 3. Requirements 
BRD [Quip doc I76UAUWoPaqG: Digital Central Feature Adoption Journeys]
[UX Mocks](https://www.figma.com/design/CXrgUqiVPmgkzKvGBpk95U/130-DC-%7C-Feature-Adoption---North-Star?node-id=48-1792&p=f&t=a7faUICSYLvkg4sT-0)
### 3.1 Functional Requirements
Priority labels: **P0** = must-have for launch; **P1** = required for future iterations.
---
#### Feature Discovery
||Req|Priority|User Story|Acceptance Criteria|
|---|---|---|---|---|
|1|1|**P0**|As a DC user, I should be able to discover any feature through different routes in DC|Discovery routes: (1) Search and Parker; (2) Feature Hub; (3) Business Hub _\(not fully defined — future\)_; (4) DC Navigation _\(not fully defined — future\)_|

---
#### Feature Hub
||Req|Priority|User Story|Acceptance Criteria|
|---|---|---|---|---|
|1|2|**P0**|As a Client PM, I need a Feature Hub page showing all available DA features so that I can browse, search, and select a feature to adopt|Page displays a grid of feature cards for all features registered in DC. Users can filter by outcome: All, Retention, Acquisition, Growth, Management. Users can search by feature name. Each feature card displays: feature name, short description, business outcome tag, star rating, and a _Standard_ badge for features that offer automated onboarding through DC.|

---
#### Feature Detail Page
||Req|Priority|User Story|Acceptance Criteria|
|---|---|---|---|---|
|1|3|**P0**|As a Client PM, I need to land on a Feature Detail Page so that I can understand a DA feature's capabilities and configurations before initiating adoption|Page displays: feature name, tagline, description, eligible product types, and a "Start onboarding" CTA. Page content is sourced from the Feature Registry. Breadcrumb: _Digital Central > Feature Hub > \[Feature Name\]._|
|2|4|**P0**|As a Client PM, I need to see a contextual AI insight about the feature so that I can understand its relevance for my business before I start onboarding|A Parker Insights panel is displayed on page load with a context-aware recommendation (e.g., "Similar subscription businesses use this feature to reduce churn. Recommended for marketplaces with higher seasonal churn."). Panel includes a timestamp and is dismissable.|
|3|5|**P0**|As a Client PM, I need a read-only preview of all configuration categories before I start onboarding so that I understand what I will be setting up|Displays all configuration categories in a card grid sourced from the Feature Registry. Each card shows _configTitle_ as the heading and _configDescription_ as the preview text. Clicking a card expands it to show detailed descriptions and available options.|
|4|6|**P0**|As a Client PM, I need to see a visual preview of the customer-facing UX for this feature so that I understand what subscribers will experience|A Feature Preview panel displays a static screenshot of the customer-facing UI. The screenshot does not change per business or per configuration.|
|5|7|**P0**|As a Client PM, I need to see the availability of this feature across marketplaces, its onboarding type, and estimated timeline so that I can plan before initiating onboarding|Marketplace Readiness table displays: Marketplace, Onboarding Type (Standard / Non-standard), Estimated Onboarding Time, and Notes. Standard marketplaces display ~2 weeks. Non-standard marketplaces display "Varies" with a note that additional tax, accounting, or payment setup is required outside DC. Footnote: _"Standard marketplaces have pre-configured tax, accounting, and payment setups. All other marketplaces require additional setup outside Digital Central."_|
|6|8|**P1**|As a Client PM, I need to see related DA features on the Feature Detail Page so that I can discover complementary capabilities for my product|A Related Features section displays up to three related feature cards (same format as Feature Hub cards). Related features are in the same outcome category (Retention, Acquisition, Growth, Management).|
|7|9|**P1**|As a Client PM, I need to know who to contact to get more information about this feature before starting onboarding|Three support options are displayed: (1) File an intake on DC — opens a DC Intake form; (2) Ask on Slack — opens the DC help Slack channel; (3) FAQ — opens a feature-specific FAQ page (shown only if it exists)|

---
#### Onboarding Initiation
||Req|Priority|User Story|Acceptance Criteria|
|---|---|---|---|---|
|1|10|**P0**|As a Client PM, I need clicking "Start onboarding" to open a modal collecting my target marketplace and desired launch date so that I can initiate onboarding without leaving the Feature Detail Page|Clicking "Start onboarding" opens a modal titled "Select a marketplace." Modal contains: (1) Marketplace dropdown pre-filtered to launched marketplaces where this feature does not yet exist, with helper text "Only launched marketplaces are shown."; (2) Desired launch date picker (MM/DD/YYYY) with helper text "This helps us estimate your onboarding timeline and track progress. You can change this later."; (3) Cancel and "Continue to configuration" CTAs. Cancel returns the user to the Feature Detail Page without saving.|

---
#### Feature Configuration & Review
||Req|Priority|User Story|Acceptance Criteria|
|---|---|---|---|---|
|1|11|**P0**|As a DC user who initiated an onboarding, I should see all configuration options for me to fill in|The Feature Configuration Page uses the same structure as the LA BRD intake — same component layout, Standard/Non-standard requirement tags, and input controls.|
|2|12|**P0**|As a DC user who completed configuration, I should be directed automatically to a review page so I can validate before confirming|The Feature Review Page uses the same structure as the LA review page.|

---
#### Backend & Observability
||Req|Priority|User Story|Acceptance Criteria|
|---|---|---|---|---|
|1|13|**P0**|As a DC and Feature owner PM, I need all key user actions and system events logged so that we can measure adoption rates and identify workflow bottlenecks|The following metrics shall be tracked and surfaced in a dashboard: (1) # of users who landed on a feature page; (2) # of onboardings started; (3) # of launch workflows started (requirements submitted); (4) Time to adopt each specific feature; (5) Time to complete each task group within a feature onboarding.|
|2|14|**P0**|As a DC PM, I should be able to update feature landing page and configurable sections so that features are continuously up to date|DC PMs can update Feature Registry content (feature descriptions, config, marketplace readiness data) via the ACS web console.|

---
### 3.2 Non-Functional Requirements
||ID|Requirement|
|---|---|---|
|1|NFR-01|Adding a new product type (IAP, ALC, Royalties) SHALL NOT require changes to the Feature Registry schema or workflow execution layer|
|2|NFR-02|Adding a new feature SHALL require only a new Feature Registry entry and a new ORCA PDL workflow definition|
|3|NFR-03|The system SHALL support all Amazon digital businesses, including those that did not use DC for their initial launch|
|4|NFR-04|In-progress adoption workflows SHALL survive transient failures via ORCA's native retry|
|5|NFR-05|Clients SHALL only be able to view and adopt features for products they own|
|6|NFR-06|Task status on the Feature Launch Dashboard SHALL not be more than 15 seconds stale|

---
### 3.3 Feature Catalog
The full list of 28 features in scope for registration in the Feature Registry — including Standard/Non-Standard classification, product types, and owners — is provided in Appendix A [Quip doc hA8BAmUKARqj: Post Launch Feature Adoption Design].
---
### 3.4 Out of Scope for this document
* Logging, Metrics & Observability _\(Req 13 — P0\)_
* Parker integration _\(Req 4 — P0\)_
* Feature Discovery: Business Hub, DC Navigation, Search and Parker _\(Req 1 — P0\)_
---
## 4. User Journey
The adoption journey spans five pages. The ORCA workflow starts at the marketplace modal so Feature Configuration and Feature Review are part of the BRDIntake step of an already-running DAG.
[image: User_Journey_High_Level.png]**Fig 1: User Journey**
​
My Launches page surfaces feature adoption rows with a _Feature_ badge that deep-link directly to the Feature Launch Dashboard for any in-progress or completed adoption.
---
## 5. Technical Architecture
### 5.1 System Overview
The design adds a new ACS config store (_Feature Registry_), reuses existing APIs pertaining to initial launch and two new APIs would be added to LADMS. Feature adoption records are stored in the existing _ClientLaunchInput_ table with _source=FEATURE\_ADOPTION_. All orchestration runs through the existing ORCA → Step Functions infrastructure.
[image: Screenshot 2026-05-05 at 10.21.23 PM.png]**Fig 2: System Overview**
---
## 6. Data Model & APIs
### 6.1 Feature Registry
The Feature Registry is the single source of truth for all feature metadata, input schemas, ORCA workflow references and configuration structure. The recommendation is Amazon Config Store (ACS) with DynamoDB documented as an alternative. The full schema definition, sample record, and Java client snippet are in Appendix B [Quip doc hA8BAmUKARqj: Post Launch Feature Adoption Design].
---
#### Recommended: Amazon Config Store (ACS)
ACS fits the Feature Registry well. The registry is low-cardinality configuration — 28 features today, well under ACS's <5K limit — it changes infrequently, and the people who need to update it (DC PMs and feature owners) should be able to do so without SDE involvement. Feature metadata describes software behavior, not user state, which is exactly what ACS is designed for.
||ACS Capability|Benefit|
|---|---|---|
|1|Web console|DC PMs and feature owners update feature metadata and marketplace readiness directly — no SDE involvement required (Req 14)|
|2|Code review|Config changes generate a code review sent to configured approvers (DC team) before going live — prevents accidental misconfiguration reaching production|
|3|Pipeline staged deployment|Config flows through beta → gamma → prod independently of code deployments; integ tests run against beta config before promotion|
|4|Type-safe generated client|ACS generates a Java client from the schema — LADMS reads feature metadata via a strongly typed API, eliminating deserialization bugs|
|5|G2S2 backing store|Tier-1 highly available data plane; sub-millisecond read latency with ACS offline client caching at Lambda boot time|

**Data model:** ACS uses _featureId, __productType and regionId_ as contextual parameters (keys) and all metadata fields — _name, description, featureGroup, isStandard, status, configCategories,__marketplaceReadiness, faq, tags_ etc. — as typed attributes. See Appendix B  [Quip doc hA8BAmUKARqj: Post Launch Feature Adoption Design]for the full schema and a sample record.
​
**How PMs update the registry \(no SDE required\):**
* Navigate to the ACS web console and locate the record by _feature\_id_ + _product\_type_
* Edit attributes (e.g., adjust _marketplace\_readiness_, add a _config\_category_)
* ACS generates a CR for configured approvers; once approved, the change deploys through beta → gamma → prod
* LADMS picks up the update at the next cache refresh — no Lambda redeployment needed
---
#### Alternate: DynamoDB
If we want to avoid an external config dependency, the Feature Registry can be implemented as a DynamoDB table keyed by _featureId \(PK\) × productType \(SK\)_ with two GSIs. The full attribute schema is in Appendix B [Quip doc hA8BAmUKARqj: Post Launch Feature Adoption Design].
||A|ACS (Recommended)|DynamoDB (Alternate)|
|---|---|---|---|
|1|PM self-service updates|Web console — no SDE needed|Requires an engineer or a separate admin UI|
|2|Code review|Built-in|Requires custom tooling|
|3|Pipeline-staged deployment|beta → gamma → prod with integ tests|Immediate on write|
|4|Type-safe client|Generated from schema|Manual DynamoDB DAO|
|5|Operational complexity|External dependency on ACS / G2S2|Self-contained in LADMS infrastructure|
|6|Schema evolution|Config pipeline re-deployment|Additive; backward compatible|

---
### 6.2 ClientLaunchInput Table
Feature adoption records will be stored in the existing _ClientLaunchInput_ table using _source=FEATURE\_ADOPTION___ as the differentiator from initial launch records. _clientOnboardingID_ value format would change by including the featureId as part of it. _featureId_ would be an additional input stored within _ClientOnboardingInput._ All the other keys are applicable for this use-case and will be used as is.
​
Uniqueness constraint for a clientInputRecord should be determined by: _source + business + productType + marketplace + countryCode + featureId \(new\)._
---
### 6.3 API Operations
#### 6.3.1 GetFeatures
Returns the global Feature Hub catalog — every feature with _status = ACTIVE_ in the Feature Registry. Not scoped to a business or product; all callers see the same list.
​
**Request**
​
No request parameters. Returns all _ACTIVE_ features across all product types.
​
**Response**
||Field|Type|Description|
|---|---|---|---|
|1|features|List<FeatureSummary>|All ACTIVE features, each with featureId, name, description, featureGroup, isStandard|

**Errors**
||Error|Condition|
|---|---|---|
|1|DependencyFailureException|ACS / Feature Registry unreachable|

**Notes**
* isStandard drives the _Standard_ badge on Feature Hub cards.
* Multiple cards will be shown if a feature is applicable for multiple product types.
---
#### 6.3.2 GetFeatureDetail
Returns full metadata for a single feature, overlaid with business-specific context: the marketplaces available for this _business + productType + featureId_ combination (from DBPS).
​
**Request**
||Parameter|Type|Location|Required|Description|
|---|---|---|---|---|---|
|1|featureId|String|Path|Required|Feature to retrieve|
|2|productType|String|Query|Required|Product type context|
|3|businessId|String|Query|Required|Used to call DBPS for obtaining available marketplaces|

**Response**
||Field|Type|Description|
|---|---|---|---|
|1|featureId|String|ID|
|2|name|String|Display name|
|3|description|String|Full feature description|
|4|configCategories|List<ConfigCategory>|{ configName, configTitle, configDescription } — drives the available configurations section on Feature Detail Page|
|5|marketplaceReadiness|List<MarketplaceReadiness>|{ marketplace, onboardingType, estimatedOnboardingTime, notes }|
|6|availableMarketplaces|List<String>|Available marketplaces where the feature is not yet active for a business|
|7|relatedFeatures|List<FeatureSummary>|Up to three features sharing the same featureGroup|
|8|faq|String|Wiki link to the FAQ page|
|9|featurePreviewImageKey|String|S3 url for UI screenshot (Uploaded via DocHub)|

**Errors**
||Error|Condition|
|---|---|---|
|1|FeatureNotFoundException|featureId not found or status = INACTIVE|
|2|BusinessNotFoundException|businessId not resolved by DBPS|
|3|DependencyFailureException|ACS or DBPS unreachable|

---
#### 6.3.3 CreateLaunchInput
We would call _CreateLaunchInput_with _operationType=FEATURE\_ADOPTION_ and _source=FEATURE\_ADOPTION _and implement a new _FeatureAdoptionLaunchInputCreator._
​
Writes a new _ClientInputRecord _ with _featureId, marketplace, countryCode and desiredLaunchDate_ as initial keys in _clientLaunchInputs,_ this starts the ORCA DAG, and returns the workflow context. Called when the client clicks "Continue to configuration" in the marketplace modal.
​
**Request**
||Parameter|Type|Location|Required|Description|
|---|---|---|---|---|---|
|1|clientBusiness``|String|Body|Required|Business initiating the adoption|
|2|productType|String|Body|Required|Product type|
|3|source|Source  enum|Body|Required|New value: FEATURE_ADOPTION|
|4|operationType|CreateLaunchOperationType  enum|Body|Optional|New value: FEATURE_ADOPTION|
|5|clientOnboardingInput|LaunchInputMap|Body|Required|featureId, marketplace, countryCode, and desiredLaunchDate|
|6|metadata|StringMap|Body|Required|e.g., { "userAlias": "..." }|

**Response**
||Field|Type|Description|
|---|---|---|---|
|1|clientOnboardingIds|List<String>``|clientOnboardingId for feature adoption|
|2|clientOnboardingVersion|String|Initial record version|
|3|status|String|Status|

**Errors**
||Error|Condition|
|---|---|---|
|1|DuplicateOnboardingIDException|An adoption for clientBusiness + featureId + productType + marketplace + countryCode is already IN_PROGRESS or ONBOARDING_COMPLETED|
|2|ClientInputValidationException|Prerequisite feature not yet adopted, missing required clientOnboardingInput keys|
|3|DependencyFailureException|ORCA startExecutionAsync  or DynamoDB write failed|

**Notes** - The ORCA DAG starts as part of this call — by the time the response returns, the DAG is running and paused at BRDIntake.
---
#### 6.3.4 UpdateLaunchInput
No changes for feature adoption. Persists configuration inputs mid-wizard without advancing the workflow. Called from "Save and continue" on the Feature Configuration Page. The DAG stays paused at BRDIntake. Partial saves are allowed.
​
**Request**
||Parameter|Type|Location|Required|Description|
|---|---|---|---|---|---|
|1|clientOnboardingId|String|Body|Required|clientOnboardingId|
|2|clientOnboardingVersion|String|Body|Required|Current record version|
|3|clientOnboardingInput|LaunchInputMap|Body|Optional|Configuration inputs|

**Response**
||Field|Type|Description|
|---|---|---|---|
|1|status|String|SUCCESS|

**Errors**
||Error|Condition|
|---|---|---|
|1|InvalidInputException|clientOnboardingID  not found, adoption is not IN_PROGRESS or request is otherwise malformed|
|2|ClientInputValidationException|Input map fails validation (e.g., contains unrecognised keys or invalid values)|
|3|DependencyFailureException|DynamoDB write failed|

**Notes**
* Multiple calls with the same inputs are idempotent; later calls overwrite earlier ones.
* Does not signal ORCA. The DAG continues to wait at BRDIntake.
---
#### 6.3.5 CloneLaunchInput
We would call CloneLaunchInput with _operationType=FEATURE\_ADOPTION\_EDIT_ and implement a new _FeatureAdoptionClientInputRecordReplicator._
​
Creates a new draft _ClientInputRecord_ version pre-populated with the inputs from the completed adoption. Used to re-open a completed adoption for editing. Does not start a new ORCA DAG — that happens when _SubmitFeatureInput \(isEditRequest=true\) _is called on the Feature Review Page.
​
**Request**
||Parameter|Type|Location|Required|Description|
|---|---|---|---|---|---|
|1|clientOnboardingId|String|Body|Required|Adoption to clone must be ONBOARDING_COMPLETED|
|2|clientOnboardingVersion|String|Body|Required|Version of the completed record to clone from|
|3|operationType|OperationType  enum|Body|Required|New Value: FEATURE_ADOPTION_EDIT|

**Response**
||Field|Type|Description|
|---|---|---|---|
|1|clientOnboardingId|String|Same identifier as the source|
|2|clientOnboardingVersion|String|Bumped version (e.g., 2 when cloning from version 1)|

**Errors**
||Error|Condition|
|---|---|---|
|1|InvalidInputException|Record not found, is not ONBOARDING_COMPLETED or operationType  is not a valid value|
|2|DependencyFailureException|DynamoDB write failed|

**Notes**
* On success, the previous active record is deactivated and the new draft is set as active at the bumped version.
* _adoptionStatus_ on the new draft is set to _IN\_PROGRESS_.
* The inherited _clientInputs_ allow the Feature Configuration Page to pre-fill all fields.
---
#### 6.3.6 GetPageComponents
We would call _GetPageComponents_ with _pageId=FEATURE_CONFIG_ and implement new FeatureAdoptionConfigDataProvider.
​
Returns the stored configuration inputs and adoption context for the active record. Used in two places: loading the Feature Review Page (read-only summary) and pre-filling the Feature Configuration Page when returning to an in-progress session or after a clone.
​
**Request**
||Parameter|Type|Location|Required|Description|
|---|---|---|---|---|---|
|1|clientOnboardingId|String|Body|Required|Adoption instance|
|2|clientOnboardingVersion|String|Body|Required|Active record version|
|3|pageId|String|Body|Required|FEATURE_CONFIG  — routes the request to FeatureAdoptionConfigDataProvider|

**Response**
||Field|Type|Description|
|---|---|---|---|
|1|components|UIComponentList|Config category section headers and input controls.  
  
 FeatureAdoptionConfigDataProvider  builds these from configCategories  in the Feature Registry.   
  
Previously saved clientLaunchInputs  values are embedded in each UIComponent's componentData  for form pre-fill — the same pattern used by all existing PageComponentsProvider  implementations.|
|2|metadata|StringMap|FeatureAdoptionConfigDataProvider has adoption context: featureId, marketplace, countryCode, desiredLaunchDate, adoptionStatus, clientOnboardingId, clientOnboardingVersion.|

**Errors**
||Error|Condition|
|---|---|---|
|1|InvalidInputException|clientOnboardingId  not found or pageId  not mapped to a registered provider|
|2|DependencyFailureException|DynamoDB or ACS unreachable|

**Notes**
* Always returns the active record. After _CloneFeatureAdoptionSession_, this returns the new draft.
* _configCategories_ is fetched live from the Feature Registry rather than stored on the record, so the section structure always reflects the current registry definition.
---
#### 6.3.7 SubmitLaunchInput
Marks a BRDIntake or UI Watcher task as complete and signals ORCA to advance. Used in two contexts: (1) "Confirm configuration" on the Feature Review Page to complete BRDIntake; (2) inline task submission on the Feature Launch Dashboard for mid-workflow UI Watcher tasks. When _isEditRequest=true,_ activates the draft record, generates fresh workflow IDs, and starts a new ORCA DAG.
​
**Request**
||Parameter|Type|Location|Required|Description|
|---|---|---|---|---|---|
|1|clientOnboardingId|String|Body|Required|Adoption instance|
|2|clientOnboardingVersion|String|Body|Required|Must match the active record version — acts as an optimistic concurrency guard|
|3|taskId|TaskId|Body|Required|Identifies which DAG node is being completed|
|4|taskExecutionId|String|Body|Optional|Task execution context from CreateLaunchInput or GetLaunchSummary|
|5|workflowExecutionId|String|Body|Required|Workflow execution context|
|6|clientOnboardingInput|LaunchInputMap|Body|Required|Final confirmed inputs — validated in full against requiredInputKeys at this point|
|7|editRequest|Boolean|Body|Optional|Defaults to false. When true: activates draft, deactivates previous active record, generates fresh workflowExecutionId and taskExecutionId, starts a new ORCA DAG, then publishes BRDIntake SUCCESS.|

**Response**
||Field|Type|Description|
|---|---|---|---|
|1|status|String|SUCCESS|

**Errors**
||Error|Condition|
|---|---|---|
|1|InvalidInputException|clientOnboardingID not found or clientOnboardingVersion does not match the active record — client should call GetPageComponents to refresh and retry|
|2|ClientInputValidationException|clientOnboardingInput  is missing one or more requiredInputKeys or inputs fail validation — response includes detail for field-level error display|
|3|DependencyFailureException|SNS publish or DynamoDB write failed|

---
#### 6.3.8 GetLaunchSummary
No changes for feature adoption. Returns the real-time state of a feature adoption workflow: launch status, task group details, any UI Watcher tasks currently waiting on the client, and a Parker AI summary. Polled every 15 seconds from the Feature Launch Dashboard via a TTL hook.
​
**Request**
||Parameter|Type|Location|Required|Description|
|---|---|---|---|---|---|
|1|clientOnboardingID|String|Body|Required|Adoption instance|
|2|dataViews|DataViewList|Body|Optional|IN_PROGRESS_UI_TASKS  and/or LAUNCH_DETAILS. Defaults to both if omitted.|
|3|source|Source|Body|Optional|Pass FEATURE_ADOPTION  to scope the query|
|4|businessId|String|Body|Optional|Passed for Parker context if needed|

**Response**
||Field|Type|Description|
|---|---|---|---|
|1|clientOnboardingID|String|Adoption instance identifier|
|2|clientOnboardingVersion|String|Active record version|
|3|workflowExecutionId|String|Current ORCA execution ID|
|4|launchStatus|LaunchStatus|Real-time status including NEEDS_CLIENT_INPUT  when a UI Watcher task is waiting|
|5|inProgressUITasks|InProgressUITaskList|Each entry has taskId  + taskExecutionId.  
 UI joins with tasks  by taskId  to get taskDisplayName.  
 For input controls, UI calls GetPageComponents(pageId=taskId)  to get the right form components — same pattern as the existing dashboard for mid-workflow UI Watcher tasks.|
|6|tasks|TaskList|Full task list with taskDisplayName, taskGroupDetails, taskStatus, taskStartTime, taskEndTime, taskRank, etc. — drives the task group card grid on the dashboard.   
taskEndTime  on the final task gives completedAt  when launchStatus=ONBOARDING_COMPLETED .|
|7|completedAt|Timestamp|Set when launchStatus = ONBOARDING_COMPLETED; null otherwise|

**Errors**
||Error|Condition|
|---|---|---|
|1|UnknownOnboardingIDException|clientOnboardingID not found|
|2|DependencyFailureException|DynamoDB unreachable|

**Notes**
* _launchStatus_ is derived from live _TaskExecutionDetails_ via _workflowExecutionId_, not the stored _adoptionStatus_ on _ClientInputRecord_, so it reflects the real-time ORCA view.
* _inProgressUITasks_ is the source for the "Tasks requiring your input" section on the dashboard. The client passes _taskId_ and _taskExecutionId_ from each entry directly to _SubmitFeatureInput_.
* If no workflow execution record is found, _launchStatus_ returns _UNKNOWN_ and the dashboard shows a loading state rather than an error.
---
## 7. Workflow Execution
### 7.1 ORCA DAG
Each feature has its own ORCA PDL workflow definition, stored alongside the existing WebSubscription definition in _LaunchAccelerationOrchestrationServiceWorkflowDefinitions_. BRDIntake is always the first node — it starts when the client submits the marketplace modal and stays paused while they work through Feature Configuration and Feature Review. When the client clicks "Confirm configuration", LADMS publishes an _EventListenerNotification_ to the _ClientInputUpdate_ SNS topic, marking BRDIntake SUCCESS and letting ORCA advance through the remaining nodes.
​
Each DAG runs in isolation — a failure in one adoption has no effect on others running at the same time. ORCA's multi-version support means workflow definitions can be updated without touching in-flight executions.
### 7.2 Task Types
||Type|Mechanism|
|---|---|---|
|1|Plugin|Automated API call to downstream system|
|2|SIM|Creates a SIM ticket for a DA team to act on manually|
|3|Approval|Raises an approval request|
|4|UI (Watcher)|Client provides input via DC UI|
|5|AutoCR|Raises a CR with intended changes|

### 7.3 Execution Flow
[image: mermaid-diagram-2026-05-06-043332.png]​
### 7.4 DAG Structure — Pause & Resume \(Example\)
The Pause & Resume DAG below shows BRDIntake as the first node, three parallel tracks (YMS, Subs, Catalog) that fan out immediately after, and a Prod Deploy Approval gate that requires both YMS Gamma and Commerce Validation Devo to complete before any prod deployments proceed. Task node details for all features need to be confirmed with the dependent teams before these DAGs can be finalized. See Appendix C [Quip doc hA8BAmUKARqj: Post Launch Feature Adoption Design] for code snippet.
​
[image: Screenshot 2026-04-21 at 2.11.31 PM.png]​
​
### 7.5 Feature Data Collection
We will be reaching out to all Feature Product owners and Tech leads to get all the information including metadata, technical inputs, system dependencies and workflows.[Template](https://amazon-my.sharepoint.com/:w:/r/personal/rushinal_amazon_com/Documents/Feature%20Data.docx?d=wfa4d6f21eb194b69be5cd8e20ab27bd0&csf=1&web=1&e=H25KE2) to fill out for each feature.
Sharing this [example](https://amazon-my.sharepoint.com/:w:/r/personal/rushinal_amazon_com/Documents/Feature%20Data%20(Example).docx?d=w588ae3f2011e4be89cd71814ecf75d7e&csf=1&web=1&e=5iAMJD) for Pause and Resume would help them better understand the requirements.
### 7.6 Failure Handling and Rollback
||Scenario|Handling|
|---|---|---|
|1|Transient task failure|ORCA retries per DAG definition; scoped to one task — no cascade to other concurrent adoptions|
|2|Bad Feature Registry entry|Mark status = INACTIVE via the ACS web console to hide from all UI surfaces immediately — config propagates without a Lambda or UI deployment. Correct the entry, raise a CR for approval, and promote through the config pipeline.|
|3|Bad DAG definition|Deploy corrected PDL version; in-flight executions on prior version are unaffected|
|4|LADMS rollback|Lambda alias rollback via pipeline in under 5 minutes|
|5|Full feature rollback|Weblab flag suppresses all Feature Hub entry points without touching any backend or in-flight workflows|

---
## Appendix A: Feature Catalog
The following 28 features are in scope for registration in the Feature Registry. Standard features offer automated onboarding through DC; Non-Standard features require additional setup outside DC.
​
||Category|Feature|Standard / Non-Standard|Product Type|Owner|
|---|---|---|---|---|---|
|1|Subs|Pause & Resume|Standard (2026)|1P Subscription|Sandeep|
|2|​|Pause Subscription during Payment Failure|Standard (2026)|1P Subscription|Sandeep|
|3|​|Plan Transitions Prorations|Standard (2026)|1P Subscription|Sandeep|
|4|​|Plan Transitions Capabilities (Downgrade & Upgrade)|Standard (2026)|1P Subscription|Sandeep|
|5|​|Plan Transitions Prorations (Old)|Standard (2026)|IAP Subscription|Nick|
|6|​|Plan Transitions Capabilities (Upgrade/Downgrade) (Old)|Standard (2026)|IAP Subscription|Nick|
|7|​|Cancellations and Refunds|Standard (2026)|1P Subscription|Sandeep|
|8|​|Subscription Gifting|Standard (2026)|1P Subscription|Britta|
|9|​|Family Plan|Non-Standard|1P Subscription|TBD|
|10|​|Family Plan|Non-Standard|IAP Subscription|Nick|
|11|​|Multi-currency support|Non-Standard|1P Subscription|TBD|
|12|​|Prime Pricing|Non-Standard|1P Subscription|TBD|
|13|​|Resubscribe|Standard|IAP Subscription|Nick|
|14|​|Free Trial|Standard|1P Subscription|Sandeep|
|15|​|Free Trial|Standard|IAP Subscription|Nick|
|16|​|UCB|Non-Standard|IAP Subscription|Nick|
|17|​|Cross Sell|Non-Standard|IAP Subscription|Nick|
|18|​|Wallet Cycling|Standard|1P Subscription|Jason/Sandeep (TBD)|
|19|​|Monthly Payment Installments for annual plans|Non-Standard|1P Subscription|Sandeep|
|20|​|IAP Notifications|Non-Standard|IAP Subscription|Nick|
|21|​|Plan Switch from AMP (Amazon Managed Payments) to EMP (Externally Managed Payments) (New)|Standard (2026)|IAP Subscription|Nick|
|22|​|Advance Commerce API (New)|Standard (2026)|IAP Subscription|Nick|
|23|​|External Purchase Server API (New)|Standard (2026)|IAP Subscription|Nick|
|24|​|Coupons (New)|Standard (2026)|IAP Subscription|Nick|
|25|​|New Subscription Tiers and Offers|Standard|1P Subscription|Aji (My Products)|
|26|ALC|Pre-order|Non-Standard|1P ALC|TBD|
|27|Royalty|Borrowing|Non-Standard|1P ALC|Britta|
|28|​|ALC Gifting|Non-Standard|1P ALC|Britta|
|29|​|Cross Sell|Non-Standard|IAP ALC|Nick|
|30|​|Add to Cart|Non-Standard|1P ALC|TBD|
|31|Royalty|Recoupable Advance|Non-Standard|Royalties|Sage|
|32|​|Minimum Revenue Guarantee|Non-Standard|Royalties|Sage|

---
## Appendix B: Feature Registry — Detailed Schema
### ACS Schema Definition

```
{  
  "name": "FeatureRegistryConfig",  
  "contextual_parameters": ["feature_id", "product_type", "region_id"],  
  "attributes": [  
    { "name": "feature_id",                 "type": "String" },  
    { "name": "feature_name",               "type": "String" },  
    { "name": "feature_title",              "type": "String" },  
    { "name": "feature_description",        "type": "String" },  
    { "name": "feature_group",              "type": "StringList" },  
    { "name": "is_standard",                "type": "Boolean" },  
    { "name": "active",                     "type": "Boolean" },  
    { "name": "prerequisite",               "type": "StringList" },  
    { "name": "feature_configuration",      "type": "ConfigGroupList" },  
    { "name": "feature_workflow_name",      "type": "String" },  
    { "name": "estimated_duration_days",    "type": "Integer" },  
    { "name": "marketplace_readiness",      "type": "MarketplaceReadiness" },  
    { "name": "related_features",           "type": "StringList" },  
    { "name": "tags",                       "type": "StringList" },  
    { "name": "feature_preview_image",      "type": "String" },  
    { "name": "faq",                        "type": "String" },  
    { "name": "version",                    "type": "String" }  
  ],  
  "types": [  
    {  
      "name": "MarketplaceReadiness", "kind": "struct",  
      "fields": [  
        { "name": "standard_marketplaces",     "type": "StringList" },  
        { "name": "non_standard_marketplaces", "type": "StringList" },  
      ]  
    },  
    {  
        "name": "ConfigKey", "kind": "struct",  
        "fields": [  
          { "name": "key_name",        "type": "String" },  
          { "name": "key_title",       "type": "String" },  
          { "name": "key_description", "type": "String" },  
          { "name": "values",          "type": "StringList" },  
          { "name": "default_value",   "type": "String" },  
          { "name": "component_type",  "type": "String" },  
          { "name": "required",        "type": "Boolean" }  
        ]  
      },  
      {  
        "name": "ConfigGroup", "kind": "struct",  
        "fields": [  
          { "name": "group_name",        "type": "String" },  
          { "name": "group_title",       "type": "String" },  
          { "name": "group_description", "type": "String" },  
          { "name": "config_keys",       "type": "ConfigKeyList" }  
        ]  
      },  
    { "name": "ConfigKeyList", "kind": "list", "element": "ConfigKey" },  
    { "name": "ConfigGroupList", "kind": "list", "element": "ConfigGroup" },  
    { "name": "StringList",   "kind": "list", "element": "String" }  
  ],  
  "meta": {  
    "store": { "type": "g2s2" },  
    "clients": [{ "type": "java", "branch": "mainline", "package": "FeatureRegistryConfigClient" }]  
  }  
}
```
### Sample ACS Record — Pause & Resume (1P Subscription)

```
{  
  "feature_id": "PAUSE_AND_RESUME",  
  "product_type": "SUBSCRIPTION_1P",  
  "name": "Pause & Resume",  
  "description": "Allows subscribers to pause their subscription instead of cancelling.",  
  "feature_group": ["RETENTION", "MANAGEMENT"],  
  "is_standard": true,  
  "status": "ACTIVE",  
  "prerequisites": [],  
  "required_input_keys": [  
      {  
        "group": "pauseTypes",  
        "group_name": "Pause Types",  
        "group_title": "Types of pause available to the subscriber.",  
        "config_keys": [  
          {  
            "key_name": "pauseType",  
            "key_title": "Pause Type",  
            "key_description": "The type of pause to offer",  
            "values": ["VOLUNTARY", "BILLING_ISSUE", "SEASONAL"],  
            "default_value": "VOLUNTARY",  
            "selection_type": "SINGLE",  
            "required": true  
          },  
          {  
            "key_name": "enableAutoResume",  
            "key_title": "Auto-Resume After Expiry",  
            "key_description": "Automatically resume when pause period ends",  
            "values": [],  
            "default_value": "",  
            "selection_type": "SINGLE",  
            "required": true  
          }  
        ]  
      },  
      {  
        "group": "eligibilityRules",  
        "group_name": "Eligibility Rules",  
        "group_title": "Which subscribers are eligible to pause.",  
        "config_keys": [  
          {  
            "key": "minSubscriptionAgeDays",  
            "key_name": "Minimum Subscription Age (Days)",  
            "key_title": "Subscriber must have been active for at least this many days",  
            "values": [],  
            "default_value": "",  
            "selection_type": "SINGLE",  
            "required": true  
          },  
          {  
            "key": "eligibleStatuses",  
            "key_name": "Eligible Subscription Statuses",  
            "key_title": "Which subscription statuses can pause",  
            "values": ["ACTIVE", "GRACE_PERIOD", "PAST_DUE"],  
            "default_value": "ACTIVE",  
            "selection_type": "SINGLE",  
            "required": true  
          }  
        ]  
      },  
      {  
        "group": "duration",  
        "group_name": "Duration Settings",  
        "group_title": "Minimum and maximum pause duration.",  
        "config_keys": [  
          {  
            "key": "maxPauseDurationDays",  
            "key_name": "Max Pause Duration (Days)",  
            "key_title": null,  
            "values": ["30", "60", "90", "180"],  
            "default_value": "30",  
            "selection_type": "SINGLE",  
            "required": true  
          },  
          {  
            "key": "allowExtension",  
            "key_name": "Allow Pause Extension",  
            "key_title": "Allow subscriber to extend an active pause",  
            "values": [],  
            "default_value": "",  
            "selection_type": "MULTI",  
            "required": false  
          }  
        ]  
      }  
    ],  
  "orca_workflow_ref": "PauseAndResume_SUBSCRIPTION_1P_v1",  
  "estimated_duration_days": 14,  
  "marketplace_readiness": [  
    { "marketplace": "US", "onboarding_type": "STANDARD",     "estimated_onboarding_time": "~2 weeks", "notes": "" },  
    { "marketplace": "DE", "onboarding_type": "NON_STANDARD", "estimated_onboarding_time": "Varies",   "notes": "Additional tax setup required outside DC." }  
  ],  
  "related_feature_ids": ["SOFT_DECLINE_RETRY", "GRACE_PERIOD"],  
  "tags": ["RETENTION", "MANAGEMENT"],  
  "feature_preview_image_key": "s3://bucket-name/key-name",  
  "faq": "[wiki: PauseAndResume / FAQ]",  
  "version": "1.0"  
}
```
### LADMS Java Client \(ACS generated\)

```
// Generated type-safe client — injected via Dagger  
FeatureRegistryConfigClient featureRegistryConfig;  
  
// Read a specific feature + productType record  
FeatureRegistryConfigContext context =  
    new FeatureRegistryConfigContext(new AcsFeatureId(featureId), new AcsProductType(productType));  
  
String orcaWorkflowRef       = featureRegistryConfig.getOrcaWorkflowRef(context);  
List<ConfigCategory> configs = featureRegistryConfig.getConfigCategories(context);  
  
// GetFeatures() — query all ACTIVE features across all product types  
// Query ACS by status = ACTIVE using the StatusIndex equivalent  

```
---
### DynamoDB Alternate — Full Attribute Schema
**Primary key:**_featureId_ (PK) × _productType_ (SK)
​
**GSIs:** - _ProductTypeIndex_ (PK: _productType_, SK: _status_) — catalog query by product type - _StatusIndex_ (PK: _status_) — supports _GetFeatures\(\)_ global query
||Attribute|Type|Description|
|---|---|---|---|
|1|featureId|String (PK)|Unique feature identifier, e.g., GRACE_PERIOD, GEOCHECK|
|2|productType|String (SK)|e.g., SUBSCRIPTION_1P, IAP_SUBSCRIPTION, ALC_1P|
|3|name|String|Human-readable display name|
|4|description|String|What the feature does|
|5|featureGroup|String|RETENTION, ACQUISITION, GROWTH, MANAGEMENT|
|6|isStandard|Boolean|Renders "Standard" badge on Feature Hub and Feature Detail Page|
|7|status|Enum|ACTIVE / INACTIVE|
|8|prerequisites|List<String>|featureIds that must be adopted first|
|9|requiredInputKeys|List<String>|Validated by UpdateFeatureAdoption|
|10|orcaWorkflowRef|String|ORCA PDL workflow name|
|11|estimatedDurationDays|Integer|Displayed on Feature Detail Page and Marketplace Readiness table|
|12|configCategories|List<ConfigCategory>|{ configName, configTitle, configDescription }|
|13|marketplaceReadiness|List<Object>|{ marketplace, onboardingType, estimatedOnboardingTime, notes }|
|14|relatedFeatureIds|List<String>|Up to three; same featureGroup|
|15|featurePreviewImageKey|String|S3 key for the static feature preview screenshot|
|16|faq|String|Wiki link to the FAQ page|
|17|version|String|Schema version|

---
## Appendix C: ORCA PDL Code

```
process any PauseAndResumeAdoption(WorkflowInput wfInput) {  
    PauseAndResumeAdoptionDag(wfInput);  
    return $.results;  
}  
  
dag any PauseAndResumeAdoptionDag(WorkflowInput wfInput) {  
    executionDataBehavior: SHARED;  
  
    node BrdIntake {  
        $.results.brdIntake = BrdIntake($.wfInput);  
    }  
  
    node YmsInput {  
        dependency: [BrdIntake];  
        $.results.ymsInput = YmsInput($.wfInput);  
    }  
  
    node SubsDevo {  
        dependency: [BrdIntake];  
        $.results.subsDevo = SubsDevo($.wfInput);  
    }  
  
    node CatalogDevo {  
        dependency: [BrdIntake];  
        $.results.catalogDevo = CatalogDevo($.wfInput);  
    }  
  
    node YmsDevo {  
        dependency: [YmsInput, SubsDevo];  
        $.results.ymsDevo = YmsDevo($.wfInput);  
    }  
  
    node CommerceValidationDevo {  
        dependency: [SubsDevo];  
        $.results.commerceValidationDevo = CommerceValidationDevo($.wfInput);  
    }  
  
    node CatalogProd {  
        dependency: [CatalogDevo];  
        $.results.catalogProd = CatalogProd($.wfInput);  
    }  
  
    node YmsGamma {  
        dependency: [YmsDevo];  
        $.results.ymsGamma = YmsGamma($.wfInput);  
    }  
  
    node ProdDeployApproval {  
        dependency: [YmsGamma, CommerceValidationDevo];  
        $.results.prodDeployApproval = ProdDeployApproval($.wfInput);  
    }  
  
    node SubsProd {  
        dependency: [ProdDeployApproval];  
        $.results.subsProd = SubsProd($.wfInput);  
    }  
  
    node YmsProd {  
        dependency: [SubsProd];  
        $.results.ymsProd = YmsProd($.wfInput);  
    }  
  
    node CommerceValidationProd {  
        dependency: [SubsProd];  
        $.results.commerceValidationProd = CommerceValidationProd($.wfInput);  
    }  
}
```


## Links found

| Kind | ID or name |
|---|---|
| Quip doc | hA8BAmUKARqj |
| Quip doc | I76UAUWoPaqG |
| Wiki page | PauseAndResume/FAQ/ |
| Figma file | CXrgUqiVPmgkzKvGBpk95U |
