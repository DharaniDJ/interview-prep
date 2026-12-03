# Feature Hub - Dynamic Feature Configuration: LLD

| Field | Value |
|---|---|
| Type | Quip document |
| ID | PZgUAK3yi2oE |
| Project | Dynamic BRD |
| Words | 6849 |
| Depth | 0 |
| Found from | seed: projects.md index |

**Doc details as stated in the doc:**

- Date / Attendees / Signoffs

## Outline

- [💬](#comment-1)1. Executive Summary
- [💬](#comment-3)2. Problem Statement / Current State
  - 2.1 Current State
  - [💬](#comment-5)2.2 Gaps
- 3. Requirements
  - 3.1 Functional Requirements
  - Dynamic Rendering
  - Versioning
  - Form State and Persistence
  - Edit Support \(Post-Submission\)
  - Non-Functional Requirements
  - Out of Scope
- 4. Architecture & Complete Data Flow
  - 4.1 [💬](#comment-7)System[💬](#comment-8)Overview
  - 4.2 GetPageComponents API Flow
  - Key Design Patterns:
- [💬](#comment-10)5. Design Proposal
  - 5.1 Config Source Options
  - Changes / additions needed
  - Pros / Cons
  - Example \(Pause & Resume\)
  - Changes / additions needed
  - Pros / Cons
  - Why a new attribute, not a second ACS [💬](#comment-15)table
- [💬](#comment-16)Recommendation
  - [💬](#comment-18)5.2 Versioning
  - BRDVersion identity
  - Additional fields required
  - Snapshot storage options
  - Write path \(SubmitLaunchInput\)
  - Read path \(GetPageComponents\)
  - [💬](#comment-21)5.3 Edit Support Options \(Post-Submission\)
  - 5.4 Per-feature pageId \(Proposed\)
- 6. Finalized Design
  - Two ACS tables
  - Change flow
  - Onboarding / submit
  - Read flow \(GetPageComponents\)
- Appendix A: UI Component Schema Reference
- Appendix B: Efforts
  - 1. One-Time Efforts
  - 2. Per-Feature Effort \(Recurring\)
  - Example: Adding a new feature config
- Appendix C: Adding New Input Components
  - Steps to add a new input component:
  - Example: Adding a "multi-select" input
- Appendix D: References
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}
  - Comment Thread 5 {#comment-5}
  - Comment Thread 6 {#comment-6}
  - Comment Thread 7 {#comment-7}
  - Comment Thread 8 {#comment-8}
  - Comment Thread 9 {#comment-9}
  - Comment Thread 10 {#comment-10}
  - Comment Thread 11 {#comment-11}
  - Comment Thread 12 {#comment-12}
  - Comment Thread 13 {#comment-13}
  - Comment Thread 14 {#comment-14}
  - Comment Thread 15 {#comment-15}
  - Comment Thread 16 {#comment-16}
  - Comment Thread 17 {#comment-17}
  - Comment Thread 18 {#comment-18}
  - Comment Thread 19 {#comment-19}
  - Comment Thread 20 {#comment-20}
  - Comment Thread 21 {#comment-21}
  - Comment Thread 22 {#comment-22}
  - Comment Thread 23 {#comment-23}
  - Comment Thread 24 {#comment-24}
  - Comment Thread 25 {#comment-25}
  - Other Comments

## Content

​
|Date|Attendees|Signoffs|
|---|---|---|
|07/09/2026|ClientX Team|rushinal@, jinzhaof@|

## [💬](#comment-1)1. Executive Summary
This document covers the Feature Configuration (BRD) page in Feature Hub - the step where clients fill in a feature's configuration inputs before the adoption workflow proceeds.
​
Rather than [💬](#comment-2)hardcoding a form per feature, the page renders dynamically from a UIComponent[] returned by the GetPageComponents API, which the backend builds from the feature's config in the Feature Registry (ACS). A shared
transformer + adapter layer turns that config into interactive Meridian form components (radio, checkbox, groups) bound to form state, with validation and nested/conditional fields - so a new feature needs only a config entry, no new
UI code.
​
Because the config evolves after clients adopt, the page also pins each submitted launch to the config version it was built on, while in-progress and new launches always use the latest.
​
## [💬](#comment-3)2. Problem Statement / Current State
### 2.1 Current State
Feature Hub currently shows feature configurations only as read-only summaries (the Feature Review step). [💬](#comment-4)There is no interactive page for clients to provide the configuration inputs the ORCA BRDIntake step requires.
### [💬](#comment-5)2.2 Gaps
Feature Hub needs a Feature Configuration page that:
* renders a feature's inputs without a hand-built form per feature - hardcoding forms does not scale to the 28 planned features;
* is driven by config authored in the Feature Registry (ACS), updatable without frontend changes; and
* keeps submitted launches stable as that config evolves, while new launches get the latest.
## 3. Requirements
[💬](#comment-6)[Figma Mocks](https://www.figma.com/design/CXrgUqiVPmgkzKvGBpk95U/130-DC-%7C-Feature-Adoption?node-id=4309-61495&t=h0Esb0XNyLUAzfRm-0)
​
### 3.1 Functional Requirements
Priority labels: P0 = must-have for launch; P1 = required for future iterations; P2 = long-term.
### Dynamic Rendering
||#|Priority|Requirement|Acceptance Criteria|
|---|---|---|---|---|
|1|1|P0|Render interactive form components dynamically from a UIComponent[] configuration returned by GetPageComponents API|Given a UIComponent[] response, the Feature Configuration page renders the correct component type (radio, checkbox, toggle, select, text, group) with labels, options, descriptions, validation rules, and default values. No hardcoded form components per feature.|
|2|2|P0|Build UIComponent[] dynamically from Feature Registry data instead of static JSON files|The FeatureAdoptionConfigDataProvider reads ConfigGroup[] and ConfigKey[] from the Feature Registry (ACS) and transforms them into UIComponent[] at runtime. Mapping: SINGLE select to radio, MULTI select to checkbox group, FREE_TEXT to text input.|
|3|3|P0|Support per-feature configurations via feature-specific pageId|Each feature has its own pageId (e.g., "pause-and-resume"). GetPageComponents routes to the correct provider and returns only that feature's config.|
|4|4|P0|Render conditional fields based on parent state|Toggle children render only when toggle is ON. Fields with dependentOn render only when the referenced field matches the specified value.|
|5|5|P0|Support nested component structures|Groups can contain radios, which can contain text inputs (e.g., "Other" text field appears when "Other" radio option is selected). Arbitrary nesting depth without code changes.|
|6|6|P0|Pre-fill form with previously saved values|On revisit, the backend overlays saved clientLaunchInputs values into each UIComponent's props.defaultValue. Form loads with prior selections pre-filled.|
|7|7|P0|Client-side validation from config|Fields with validationRules (required, pattern, minLength, maxLength, min, max) display inline error messages. Custom error messages from parameters.message are shown.|
|8|8|P0|Block submission on invalid state|Submit/Save is blocked until all required fields pass validation. First invalid field is focused on submit attempt.|
|9|9|P0|Fallback to static config on API failure|If GetPageComponents API is unavailable or Feature Registry is unreachable, render from a local static fallback config. The last known good static config serves as the fallback mechanism.|

### Versioning
||#|Priority|Requirement|Acceptance Criteria|
|---|---|---|---|---|
|1|10|P0|Return config version hash in GetPageComponents response|Response metadata includes featureHash (32-bit hex hash of sorted config keys) and generatedAt (ISO timestamp). Frontend stores this alongside the rendered config.|
|2|11|P0|Persist config version hash with submission|When a client submits via SubmitLaunchInput, the featureHash active at submission time is stored in the clientLaunchInputs record. This tracks which config schema was used for this adoption.|
|3|12|P0|Lock config version for submitted adoptions|Once a feature configuration is submitted, the form is locked to the config version (hash) that was active at submission time. The client sees the same fields and options they originally submitted against, regardless of subsequent registry updates.|
|4|13|P1|Detect non-breaking config changes for in-progress (not yet submitted) adoptions|If the config hash changes but no existing fields were removed (only new fields added), auto-upgrade to the new config. New fields render with their default values. No warning needed.|
|5|14|P1|Detect breaking config changes for in-progress adoptions|If the config hash changes AND a field the client previously interacted with was removed or its values modified, display a warning that the configuration may need review. Do not auto-upgrade - lock to original version until client acknowledges.|
|6|15|P2|Support deep checking to identify what changed between versions|When hashes differ, perform field-level diff to determine exactly which config keys were added, removed, or modified. Surface this to the client as part of the breaking change warning.|

### Form State and Persistence
||#|Priority|Requirement|Acceptance Criteria|
|---|---|---|---|---|
|1|16|P0|Save configuration inputs mid-session|Client selections are persisted via UpdateLaunchInput API on "Save and continue". Partial saves are allowed. The ORCA DAG stays paused at BRDIntake. Multiple saves are idempotent - later saves overwrite earlier ones.|
|2|17|P0|Submit configuration to advance workflow|On "Confirm configuration" from the Feature Review page, SubmitLaunchInput validates all inputs against requiredInputKeys from the Feature Registry, persists final values, publishes BRDIntake SUCCESS to SNS, and signals ORCA to advance.|

### Edit Support \(Post-Submission\)
||#|Priority|Requirement|Acceptance Criteria|
|---|---|---|---|---|
|1|19|P0|Edit individual config groups from the Feature Review page|Each section (e.g., "Pause Types", "Eligibility Rules") displays an Edit action on the review page. Clicking Edit navigates back to the Feature Configuration step with that section focused. After saving, the client returns to review with updated values.|
|2|20|P0|Re-open a submitted feature configuration for editing|After a feature adoption is submitted, the client can initiate an edit. The system calls CloneLaunchInput with operationType=FEATURE_ADOPTION_EDIT to create a new draft version pre-populated with all previously submitted inputs.|
|3|21|P0|Editing starts a new workflow execution|When the client confirms the edited configuration via SubmitLaunchInput with isEditRequest=true, the system activates the new draft, deactivates the previous record, generates fresh workflowExecutionId and taskExecutionId, starts a new ORCA DAG, and publishes BRDIntake SUCCESS. The old workflow is no longer active but remains referable in backend systems.|

### Non-Functional Requirements
||#|ID|Requirement|
|---|---|---|---|
|1|1|NFR-01|Adding a new feature SHALL require only a new Feature Registry entry - no config files, no React component changes, and no frontend or backend deployments.|
|2|2|NFR-02|The rendering system SHALL support arbitrary nesting depth without code changes.|
|3|3|NFR-03|Rendering from configuration SHALL introduce negligible latency (target: less than 1.5 seconds on cache miss).|
|4|4|NFR-04|Config changes in the Feature Registry SHALL NOT break in-progress or submitted adoptions using a prior config version.|
|5|5|NFR-05|Editing a submitted adoption SHALL start a new ORCA workflow execution. The previous workflow remains referable but is no longer active.|

### Out of Scope
* Backend authoring of Feature Registry entries for individual features - owned by product and feature owners
* Dynamic workflow orchestration based on selected config values - depends on ORCA dynamic orchestrator
* Deep checking logic for determining breaking vs non-breaking changes (P2)
## 4. Architecture & Complete Data Flow
### 4.1 [💬](#comment-7)System[💬](#comment-8)Overview
[image: image.png]* **Layer 1** - Data Source: GetPageComponents API returns the UIComponent[], built at runtime from the feature's config in the Feature Registry (ACS).
* **Layer 2** - ComponentConfigProvider: React Context that fetches the config, caches it, and exposes it to child components.
* **Layer 3** - FeatureConfigurationStep: reads the config from context and binds it to form state.
* **Layer 4** - UIComponentsTransformer + Adapter Layer: AdaptersMap converts each UIComponent into typed props, then ComponentFactory creates the React element; nested children are handled recursively.
* **Layer 5** - Rendered Components: interactive Meridian components bound to the form - primarily RadioInput (single-select) and CheckboxInput (multi-select), with GroupInput as the recursive container.
* **Persistence**: UpdateLaunchInput (save), SubmitLaunchInput (confirm + advance ORCA), CloneLaunchInput (edit post-submission).
### 4.2 GetPageComponents API Flow
[image: image.png]​
###  Key Design Patterns:
* **Adapter Pattern** - Each componentId has an adapter class that converts raw config data -> typed React props (adds form bindings, validation, recursive child processing).
* **Factory Pattern** - A registry maps strings like "**radio**" to React components like `RadioInput`. New components can be added without changing existing code.
* **Recursive Composition** - Components with `children` arrays are recursively transformed, enabling arbitrary nesting
* **Server-Driven UI** - Form structure determined by API/config, not hardcoded components
---
## [💬](#comment-10)5. Design Proposal
### 5.1 Config Source Options
The GetPageComponents API needs to return a UIComponent [package LaunchAccelerationDataManagementServiceModel, file model/pageComponent.smithy][] for each feature's configuration page. Feature config lives in ACS and is transformed to UIComponent. Two approaches were evaluated.
---
#### [💬](#comment-11)Option A: Single ACS Config \(Recommended\)
The form config is stored in one attribute **feature\_configuration **- holding all groups and keys.
#### ConfigKey to UIComponent Field Mapping
The ACS ConfigKey schema already defines most fields needed. Only [💬](#comment-12)5 new fields need to be added.
||Field|Type|Existing / New|UIComponent Mapping|
|---|---|---|---|---|
|1|component_type|String|Existing|componentId (radio, checkbox, text)|
|2|values|StringList|Existing|inputOptions[]|
|3|default_value|String|Existing|Maps to props.defaultValue|
|4|required|Boolean|Existing|Maps to validationRules: [{ ruleId: "required" }]|
|5|key_description|String|Existing|Maps to description|
|6|key_name|String|Existing|Maps to label|
|7|key_title|String|Existing|Maps to header (group level)|
|8|option_layout|Enum: HORIZONTAL, VERTICAL|**New**|Maps to optionLayout (radio only)|
|9|validation_pattern|String|**New**|Maps to validationRules: [{ ruleId: "pattern" }]|
|10|placeholder|String|**New**|Maps to placeholder (text inputs)|
|11|is_non_standard|Boolean|**New**|Maps to props.isNonStandard (shows badge)|
|12|children|ConfigKeyList|New|Maps to children[]|

### Changes / additions needed
* Add the 5 new fields to the ConfigKey struct (including self-referential children for nesting)
* No structural change - feature_configuration stays one ConfigGroupList attribute.
### Pros / Cons
||Pros|Cons|
|---|---|---|
|1|Minimal schema change - one attribute|A marketplace override stores the full config -> larger, near-duplicate override records|
|2|Adding / removing / reordering a group or key is a record edit - no schema change|One nested blob is less self-evident for PMs|
|3|Marketplace variation via ACS contextual fallback|Fallback is all-or-nothing on the whole attribute - no partial override|

---
#### Option B: Split Structure from Value Overrides \(two attributes\)
Two attributes instead of one:
* **feature\_structure** - the definition (groups, keys, component types, option lists, validation, nesting). Authored once at `ANY`.
* [💬](#comment-13)[💬](#comment-14)**value\_overrides** - the marketplace-varying values/defaults, as its own attribute so it can be overridden per marketplace independently.
At read time the provider takes `feature\_structure` from `ANY` and overlays the resolved `value\_overrides` by `key\_name.` This relies on **ACS per-attribute contextual fallback**.
​
### Example \(Pause & Resume\)

```
feature_structure  (ANY only):  
  pauseTypes:            radio, options [Deferred, Immediate], required  
  minSubscriptionLength: radio, options [0,30,60,90], required  
  
value_overrides:  
  ANY:        { pauseTypes: "Deferred",  minSubscriptionLength: "30" }   # base defaults  
  IAP_APPLE:  { pauseTypes: "Immediate" }                               # only the delta
```
### Changes / additions needed
* Restructure the schema into two attributes: `feature\_structure` (`ConfigGroupList`, holds the full definition incl. the 5 new `ConfigKey` fields + `children`) and `value\_overrides` (a `key\_name -> value` map/list).
### Pros / Cons
||Pros|Cons|
|---|---|---|
|1|Override records are small - only changed values, no full-config duplication|Light merge logic (overlay values onto structure by key_name)|
|2|Schema stays flexible - adding a group/key is a record edit (only 2 fixed attributes)|Structure and values must stay aligned (a value override for a removed key is orphaned)|
|3|Independent per-attribute fallback (per ACS docs + Slack)|Works cleanly for value/default deltas; if the structure itself differs per marketplace (different option sets / fields), the advantage shrinks and structure may still need a per-context override|
|4|PM sees a small explicit list of what varies per marketplace|​|

### Why a new attribute, not a second ACS [💬](#comment-15)table
Both aim to store only the delta on a marketplace override instead of the full config. A new attribute in the same feature wins.
* **New attribute \(same feature\):** ACS resolves per-attribute contextual fallback natively - an override stores only the changed attribute, the rest inherit `ANY`. No merge code, no drift.
* **Second ACS table:** ACS has no cross-feature join, so you build and maintain the merge yourself, plus referential integrity and sync/drift between the two tables.
||A|New attribute|Second table|
|---|---|---|---|
|1|Delta overrides|ACS-native fallback|You build the merge|
|2|Merge / join|None|Custom, app-level|
|3|Drift risk|None|Yes (two tables)|

A second table re-implements what ACS already does across attributes.
​
**When a second table is justified:** only for separation concerns - row-level access control (clients edit their own config, not the shared definition), shared fragments across features, or independent ownership. None apply here, so it is not used.
​
**Conclusion:** use a new attribute (ACS-native delta overrides, no merge, no drift). A second table fits only ownership/access separation and reintroduces merge + drift.
---
## [💬](#comment-16)Recommendation
Option A for the initial implementation: it is the smallest schema change, keeps groups and keys fully flexible at the record level, and its costs are bounded - marketplace overrides are infrequent and CR-gated, and configs are small, so the duplicated storage is minor. PM readability can be addressed through the ACS web console and authoring guidance.
​
[💬](#comment-17)Option B becomes the better choice if marketplace overrides grow numerous and are mostly value/default deltas.
---
### [💬](#comment-18)5.2 Versioning
ACS config evolves after clients adopt. Versioning ensures a submitted launch always renders and runs against the config it was built on, while new launches get the latest. The BRD config version and the ORCA workflow version are locked together at submit.
### BRDVersion identity

```
[💬](#comment-19)BRDVersion = {feature_id} + "#" + {contentHash}  
Example:     "web-subscription#f7a8b9c2"  

```
* **feature\_id** - ACS feature identifier / pageId (namespaces the hash so features cannot collide).
* **contentHash** - hex digest over the canonicalized source config content.
### Additional fields required
||Where|Field|New?|Purpose|
|---|---|---|---|---|
|1|ClientLaunchInputs record|BRDVersion|New field|Locked config version; resolves the snapshot at view/edit. Set at SubmitLaunchInput.|
|2|Workflow Execution record|orcaWorkflowVersion|Already exists|Locked alongside BRDVersion at submit; pinned on edit.|

The two fields form the BRD-to-workflow mapping, joined by ClientOnboardingID. Workflow version is per-launch, so it stays on the launch/workflow record, not in the shared snapshot.
### Snapshot storage options
We need to store the locked UIComponent[] snapshot.
#### [💬](#comment-20)Option 1: New snapshot table (Recommended)
New content-addressed DynamoDB table `BRDConfigSnapshot`; the launch record holds only the BRDVersion pointer.
||Field|Notes|
|---|---|---|
|1|BRDVersion (PK)|`{feature\_id}#{contentHash}`|
|2|UIComponentJson|Built UIComponent[] for that version|
|3|capturedAt|Timestamp|

* **Pros:** write-once, deduplicated - one row per distinct config version (dozens), shared by all launches on it; immutable -> cacheable.
* **Cons:** one new table; two reads on view/edit (launch + snapshot), mitigated by cache.
#### Option 2: Inline field on the launch record
Add a UIComponentJson field directly on the ClientLaunchInputs record.
* **Pros:** no new table; single read.
* **Cons:** duplicates the config across every launch on that version; can exceed the DynamoDB 400 KB item limit; every UpdateLaunchInput save rewrites the full config blob.
**Recommendation:** Option 1.
### Write path \(SubmitLaunchInput\)

```
BRDVersion      = feature_id + "#" + hash(canonicalized config)  
workflowVersion = live workflow version at submit  
snapshotTable.putIfAbsent(BRDVersion, UIComponentJson)   // Option 1  
clientLaunchInputs.BRDVersion       = BRDVersion        // ClientLaunchInputs record  

```
### Read path \(GetPageComponents\)

```
if in-progress (no locked BRDVersion):  
    build from live ACS (current behavior)  
else (submitted - view or edit):  
    render snapshot for launch.BRDVersion  
    edit resubmit -> new execution on launch.orcaWorkflowVersion (pinned, not live)
```
---
### [💬](#comment-21)5.3 Edit Support Options \(Post-Submission\)
After a client submits their feature configuration and the ORCA workflow advances, they may need to modify their selections.
---
#### [💬](#comment-22)Clone and Re-execute
A submitted feature configuration is edited by cloning it and re-executing a new workflow, pinned to the locked version.
​
**How it works:**
* Client clicks "Edit" -> CloneLaunchInput with `operationType=**FEATURE\_ADOPTION\_EDIT**` creates a new draft ClientInputRecord at bumped version, pre-populated with all previously submitted inputs. Previous active record is deactivated.
* Client edits -> "Confirm" -> SubmitLaunchInput with isEditRequest=true activates the draft, starts a new ORCA execution on the pinned workflow version, and publishes BRDIntake SUCCESS. The old workflow is deactivated but remains referable.
Trade-offs:
* Clean re-execution on updated inputs with a full version-bumped audit trail; clone preserves all prior inputs so only changed fields differ.
* [💬](#comment-23)[💬](#comment-24)A new workflow re-executes all tasks even if one input changed - completed work is redone.
---
### 5.4 Per-feature pageId \(Proposed\)
[💬](#comment-25)Each feature gets its own pageId (e.g., "pause-and-resume", "free-trial"). The provider passes the feature-specific pageId to GetPageComponents, and the backend returns only that feature's config.
​
**Why not a single pageId with client-side filtering?**
* Fetches unnecessary data for unopened features
* One combined config is large and hard to maintain as features grow
* Features may be owned by different teams
​
## 6. Finalized Design
**Detailed Task Breakdown - Task BreakDown [Quip doc 0mlYAt0V89yM]**
​
Feature configuration is split across two ACS tables so each launch can be pinned to the exact config version it was built on, with full version history kept in ACS
### Two ACS tables
#### **1. Feature Registry \(existing\) - the version pointer**
Feature metadata + a `feature\_version` attribute pointing to the current live config version. `feature\_configuration` is moved out of this table.

```
feature_id : String  
feature_name : String  
feature_title : String  
feature_description : String  
feature_group : StringList  
is_standard : Boolean  
active : Boolean  
prerequisite : StringList  
feature_configuration : ConfigGroupList  
feature_workflow_name : String  
feature_version : String
```
#### **2. Feature Configuration table \(new\) - versioned config**
Maps version → feature_configuration. Version is part of the key, so every version is its own record and any historical version can be read back.
​

```
feature_id : String  
feature_version : String  
feature_configuration : FeatureConfigList # moved here from Feature Registry
```
​
FeatureConfig - Struct

```
FeatureConfig (Struct)  
Attributes:  
  component_id       String                
  header             String                
  description        String                
  launch_input       String                
  label              String                
  placeholder        String                
  input_options      InputOptionList       
  section            String               
  validation_rules   ValidationRuleList    
  dependency         String                
  dependent_on       KeyValueList          
  is_conditional     Boolean               
  is_disabled        Boolean              
  option_layout      String               
  props              String               
  children           UIComponentList      
    
    
KeyValue (Struct)  
Attributes:  
  key     String     
  value   String    
    
InputOption (Struct)  
Attributes:  
  name          String     
  value         String    
  label         String    
  description   String    
    
ValidationRule (Struct)  
Attributes:  
  rule_id      String           
  parameters   KeyValueList   

```
**Contextual parameters**: clientx_feature_id + version + clientx_product_type + acs_business_country_code
### Change flow
To change a feature’s config:
* Register the new version value
* Add a new entry in the Feature Configuration table
* Update **feature\_version **in the Feature Registry table to the new version.
### Onboarding / submit
On **Start Onboarding**, the launch saves its **`feature\_version`** alongside the workflow execution version - pinning it to that config version.
### Read flow \(GetPageComponents\)
`GetPageComponents` takes a **version** and reads the Feature Configuration table at `\(clientx\_feature\_id, version\)`:
* **New / in-progress launch** → resolve the current version from the Feature Registry `**feature\_version**` pointer.
* **Submitted launch** -> pass the launch's saved `**feature\_version**` -> returns the exact historical config it was built on.
​
## Appendix A: UI Component Schema Reference

```
# UIComponent Fields  
  
* componentId (String, required) - Component type: "group", "toggle", "text", "select", "radio", "checkbox", "textarea", "collection"  
* header (String) - Section heading rendered as H4  
* description (String) - Helper text below header in subdued color  
* label (String) - Form field label  
* launchInput (LaunchInput) - Form field name mapping to react-hook-form + API payload  
* placeholder (String) - Placeholder text for text/select  
* inputOptions (InputOption[]) - Options for select/radio  
* section (String) - Groups components into wizard steps  
* validationRules (ValidationRule[]) - required, pattern, minLength, maxLength, min, max  
* children (UIComponent[]) - Nested components (recursive)  
* dependency (String) - Dynamic: this selects options change based on another field  
* dependentOn (Record) - Conditional: only show when another field equals a value  
* isConditional (Boolean) - true = inline (no border), false = outlined box  
* isDisabled (Boolean) - Non-interactive  
* optionLayout (String) - "horizontal" or "vertical" (radio only)  
* props (Document) - Extensible: defaultValue, isNonStandard, displayType, etc.  
  
  
# InputOption Fields  
  
* name (String, required) - Display label for select; field name for radio  
* value (String, required) - Stored value when selected  
* label (String) - Display label for radio options  
* description (String) - Per-option help text  
  
  
# ValidationRule Fields  
  
* ruleId (String, required) - "required", "pattern", "minLength", "maxLength", "min", "max"  
* parameters (Record) - message (error text), pattern (regex), length (for min/maxLength), value (for min/max)  
  
  
# Config Nesting Example  
  
group (header: "Duration Settings")  
+- radio (launchInput: "feature#minDays", label: "Minimum days")  
+- radio (launchInput: "feature#maxDays", label: "Maximum days")  
+- toggle (launchInput: "feature#autoResume", label: "Auto-resume")  
    +- text (launchInput: "feature#customDays", dependentOn: autoResume=true)  
        [only renders when toggle is ON]
```
---
## Appendix B: Efforts
### 1. One-Time Efforts
These tasks need to be built once and work for all features going forward:
#### Frontend
||Task|What it is|Effort|
|---|---|---|---|
|1|UIComponentsTransformer|The component that loops through `UIComponent\[\]` and produce React elements|2|
|2|Adapter layer  
(AdaptersMap, FormInputAdapter, RulesAdapter)|Translates raw config into typed props with form bindings and validation|3|
|3|Implement save/submit logic|Collect form values and call UpdateLaunchInput API|2|
|4|Dirty state tracking|Block navigation when form has unsaved changes|1|
|5|Form validation gating|Validate required fields before allowing save|0.5|
|6|Tag/badge injection|Show "Non-standard" warning on flagged components|0.5|

#### Backend
||Task|What it is|Effort|
|---|---|---|---|
|1|FeatureAdoptionConfigDataProvider|transform ConfigKey[] from ACS into UIComponent|3|
|2|DataProviderFactory|route feature pageIds to the new provider|1|
|3|GetPageComponents|Accept version param; resolve latest via registry pointer|3|
|4|Edit pinnig|Clone carries locked version; new execution on pinned workflow version|3|

**Already Done \(Previous work\):**
* ComponentConfigProvider lifted from LA (`src/providers/component-config-provider/`)
* useGetPageComponents hook (`src/hooks/useGetPageComponents.ts`)
* react-hook-form FormProvider in `src/pages/FeatureLaunchDashboardPage.tsx`
* LADMS facade (`src/facades/ladms-facade/`)
---
### 2. Per-Feature Effort \(Recurring\)
Once the one-time infrastructure is built, each new feature only requires config authoring and basic wiring. No new React components, no new form logic, no new validation code.
||Task|What it is|Effort|
|---|---|---|---|
|1|Author feature config in ACS|Enter config groups/keys via ACS console + CR|2|
|2|Register pageId routing|Map the feature's pageId in DataProviderFactory|​|
|3|Write config validation tests|Validate componentIds, unique launchInputs, sections|1|

​
**Automation Opportunity:** Config creating (step 1) is the largest recurring cost. This can be automated with a script or AI skill that takes a Figma mock or feature spec as input and outputs a valid UIComponent[] config file.
### Example: Adding a new feature config

```
// src/providers/component-config-provider/fallback-configs/iap-google.config.ts  
  
export const FALLBACK_CONFIG_IAP_GOOGLE = {  
  components: [  
    {  
      section: "feature-configuration",  
      header: "Billing Integration",  
      componentId: "group",  
      description: "Configure Google Play billing integration settings.",  
      children: [  
        {  
          componentId: "select",  
          launchInput: "feature#billingVersion",  
          label: "Google Play Billing Library version",  
          placeholder: "Select version...",  
          inputOptions: [  
            { name: "v5", value: "5" },  
            { name: "v6", value: "6" },  
            { name: "v7 (latest)", value: "7" },  
          ],  
          validationRules: [  
            { ruleId: "required", parameters: { message: "Required" } },  
          ],  
        },  
        {  
          componentId: "toggle",  
          launchInput: "feature#enableAcknowledgement",  
          label: "Enable purchase acknowledgement",  
          description: "Acknowledge purchases within 3 days or Google refunds automatically.",  
          isConditional: true,  
          props: { defaultValue: true },  
        },  
      ],  
    },  
  ],  
  metadata: { featureVersion: "default", pageId: "FEATURE_CONFIG" },  
};  

```
---
## Appendix C: Adding New Input Components
If the existing component types (group, toggle, text, select, radio, checkbox, textarea, collection) do not cover a FeatureHub Figma mock, a new input component must be created in the shared core-components package.
​
**Package:**LaunchAccelerationApplicationCoreComponents [package LaunchAccelerationApplicationCoreComponents, file src/components/registry/input]
​
**Location:**`src/components/registry/input/\[new-component-name\]/index.tsx`
### Steps to add a new input component:
||Task|File Path|Effort|
|---|---|---|---|
|1|Create the component directory and React component|`src/components/registry/input/\[name\]/index.tsx`|2|
|2|Add a new enum value to FormInputType|`src/components/registry/input/types.ts`|0.5|
|3|Define the component's props type|`src/components/registry/input/types.ts`|​|
|4|Register the component in the registry|`src/components/registry/component-registry.ts`|0.5|
|5|Export from the barrel (if needed for external type imports)|`src/components/registry/input/index.ts`|​|
|6|Create an adapter class in Feature Hub|`DigitalCentralFeatureHubWebsite/.../adapter/FormInputsAdapter.ts`|1|
|7|Register the adapter in AdaptersMap|`DigitalCentralFeatureHubWebsite/.../adapter/AdaptersMap.ts`|​|
|8|Write unit tests|`src/components/registry/input/\[name\]/\_\_tests\_\_/index.test.tsx`|1|

### Example: Adding a "multi-select" input

```
// 1. Create the component  
export const MultiSelectInput = (props: FormInputComponentProps<FieldValues>) => {  
    const input = props as MultiSelectInputProps;  
    return (  
        <BasicFormComponent  
        id={`form-${input.launchInput}`}  
        type="default"  
        heading={input.header}  
        children={  
            <Column width="80%">  
            <Text>{input.description}</Text>  
            <MultiSelectWithFormHook  
                name={input.launchInput}  
                label={input.label}  
                placeholder={input.placeholder}  
                options={input.inputOptions}  
            />  
            </Column>  
        }  
        />  
    );  
};  
    
// 2.Add a new enum value to FormInputType  
export enum FormInputType {  
  // ...existing  
  MULTI_SELECT = "multi-select",  
}  
  
// 3.Register in the factory  
import { MultiSelectInput } from './input/multi-select';  
  
const componentRegistry = {  
  // ...existing  
  [FormInputType.MULTI_SELECT]: MultiSelectInput,  
};  
  
// 4. Create adapter and register in Feature Hub  
export class MultiSelectInputAdapter extends BaseFormInputsAdapter<MultiSelectInputProps> {  
    protected getAdditionalProps(component: UIComponent): Partial<MultiSelectInputProps> {  
      return { inputOptions: component.inputOptions || [] };  
    }  
}  
  
export class AdaptersMap {  
  private readonly adapters = {  
    // ...existing  
    "multi-select": MultiSelectInputAdapter(),  
  };  
}
```
Once registration, using `componentId: "multi-select"` it can be used in any feature config.
---
## Appendix D: References
* [Figma Mocks](https://www.figma.com/design/CXrgUqiVPmgkzKvGBpk95U/130-DC-%7C-Feature-Adoption?node-id=4309-61495&t=h0Esb0XNyLUAzfRm-0)
* [internal link removed: acs-web-editor.harmony]
* [internal link removed: acs-web-editor.harmony]
* LA - Dynamic BRD Requirements [Quip doc OdLaA0Cgzvdd]
* Post-Launch Feature Adoption Design [Quip doc ioTvAPbu7W80]
* Handoff - Feature Hub [Quip doc yqrUAz4L3B6N]
* LA - BRD Dynamic Rendering and Versioning LLD [Quip doc gjLrAGBjPcQN]
* DigitalCentralFeatureHubWebsite package [package DigitalCentralFeatureHubWebsite]
* LaunchAccelerationApplicationCoreComponents [package LaunchAccelerationApplicationCoreComponents, file src/components/registry/input]
* pageComponent.smithy [package LaunchAccelerationDataManagementServiceModel, file model/pageComponent.smithy]
* web-subscription.config.ts \(fallback config example\) [package LaunchAccelerationApplicationWebsite, file src/providers/component-config-provider/fallback-configs/web-subscription.config.ts]


## Comments

### Comment Thread 1 {#comment-1}

> 1. Executive Summary

Rushikesh Nalla: Update this section to just focus on the feature configuration/BRD page.

### Comment Thread 2 {#comment-2}

> hardcoding

Tahsin Kazi: hardcoding may not be the most accurate description because we will still be statically defining the UI in the config. 

A more accurate representation would be reducing duplicated UI code for standard components, simplifying standardized formatting and development of UI per our guidelines.

### Comment Thread 3 {#comment-3}

> 2. Problem Statement / Current State

Rainy Jain: My understanding is, we have feature configuration data stored in ACS already, the problem which we are trying to solve here is dynamic rendering of the config and support edits on the UI.
👍 1

What is the first time user flow when user is actually registering these configs, I assume we are backfilling from template so we will not have this page for existing feature. But what about new features

### Comment Thread 4 {#comment-4}

> There is no interactive page for clients to provide the configuration inputs the ORCA BRDIntake step requires.

Phyllis Jin: If it's a new feature which does not exist today, we can just say we need a page to xxx instead of there is no page that xxx

Dharani Chinta: Got it

### Comment Thread 5 {#comment-5}

> 2.2 Gaps

Vaibhav Tyagi: these gaps are bit confusing to understand what problem are we really trying to solve. Can we simply give a high level overview of what the problem statment is.

### Comment Thread 6 {#comment-6}

> Figma Mocks

Tahsin Kazi: Can you add screenshots of the mocks for quick reference.

### Comment Thread 7 {#comment-7}

> System

Rushikesh Nalla: Would suggest breaking up the diagram to individual components when you add detailed information.

### Comment Thread 8 {#comment-8}

> Overview

Tahsin Kazi: I think the architecture combined with the data flow makes the diagram hard to read. Would be better if we split it into sequence diagram + AWS architecture.
👍 1

### Comment Thread 9 {#comment-9}

> 

Vaibhav Tyagi: curious: what is this for?

### Comment Thread 10 {#comment-10}

> 5. Design Proposal

Derrick Loke: Potentially out of scope, but worth thinking about. With the current proposal, we will have 3 different data sources and implementations of dynamic form generation that do essentially the same thing with extremely similar schemas:

1. Feature Registry

2. Dynamic BRD

3. Dynamic input forms (technical input forms)

Is there a way we can reconcile all 3 into one data source - ACS (can still maintain 3 separate ACS tables with a unified schema and provider), interfaced with through GetPageComponents, share the same transformer for ConfigGroup[] to UIComponent[], etc.

Tahsin Kazi: Good point to consider consolidation as that improves future maintenance

Callout: Consider not storing it in a remote config, since the requirements are not identical for 2&3, and I don't think it would not benefit from the additional complexity.

Derrick Loke: Side note on this: BRD and tech input forms could possibly benefit from the versioning proposed here as well to match ORCA graph versions
👍 1

### Comment Thread 11 {#comment-11}

> Option A: Single ACS Config (Recommended)

Aaron Lin: nit: I think the option names are slightly misleading / unclear

### Comment Thread 12 {#comment-12}

> 5 new fields

Derrick Loke: Do we foresee a need for conditional rendering?
👍 1

Rushikesh Nalla: How do we handle conditional rendering currently and how it would work for feature config page?

Derrick Loke: Here's an example: [package LaunchAccelerationDataManagementService, file src/main/resources/feature-registry-configs/brd-inputs-overrides.json]

We already have a dynamic input form / dynamic BRD registry that is leveraged by getPageComponents

We should just follow that schema, or find a way to combine the two and leverage getPageComponents for this as well

Dharani Chinta: given the current scope is radio+checkbox, i believe conditional rendering isn't likely needed. If not, we can have extra field 

isConditional: true and dependentOn: { field: value }

Vaibhav Tyagi: with radio+checkbox wont conditional rendering still be needed? why aint we using the existing schema derrick pointed out?

### Comment Thread 13 {#comment-13}

> value_overrides - the marketplace-varying values/defaults, as its own attribute so it can be overridden per marketplace independently.

Rushikesh Nalla: Didn't get this, are your suggesting a new ACS table with these attributes? What will be the contextual parameters then?

Dharani Chinta: no instead of new ACS table, i am suggesting to have these two attributes

Deepika Balam: This is a bit contradictory, to the schema provided below, which has productType as key for value_overrides rather than marketplace names like USAmazon etc.

### Comment Thread 14 {#comment-14}

> value_overrides - the marketplace-varying values/defaults, as its own attribute so it can be overridden per marketplace independently.

Rushikesh Nalla: Didn't get this, are your suggesting a new ACS table with these attributes? What will be the contextual parameters then?

Dharani Chinta: no instead of new ACS table, i am suggesting to have these two attributes

Deepika Balam: This is a bit contradictory, to the schema provided below, which has productType as key for value_overrides rather than marketplace names like USAmazon etc.

### Comment Thread 15 {#comment-15}

> table

Aaron Lin: I'm not really understanding where the second table comes from? Which option would use a second table?
👍 4

Dharani Chinta: No option uses a second table - all options are a single ACS config. This section is just documenting why I ruled out having a second ACS table. Since it came up in the last review

### Comment Thread 16 {#comment-16}

> Recommendation

Rainy Jain: What happens when a client submits against a stale fallback config? The contentHash won't match any future live ACS hash, creating orphaned snapshot versions.

### Comment Thread 17 {#comment-17}

> Option B becomes the better choice if marketplace overrides grow numerous and are mostly value/default deltas.

Aaron Lin: Is Option A a one way door decision that we are making? Do we foresee needing to migrate to option B in the future?

Rushikesh Nalla: How is option B a better choice? What are we saving with this?

### Comment Thread 18 {#comment-18}

> 5.2 Versioning

Vaibhav Tyagi: so i have question related to versioning, lets suppose i am doing an edit. Over there, if the client wants cant they use the latest version? is that out of scope?

### Comment Thread 19 {#comment-19}

> BRDVersion = {feature_id} + "#" + {contentHash}Example:     "web-subscription#f7a8b9c2"

Aaron Lin: Do we want this to be more human readable so that we're able to distinguish which config version and workflow version this comes from? Is this something that we would want to be able to see?

### Comment Thread 20 {#comment-20}

> Option 1: New snapshot table (Recommended)

Phyllis Jin: then how does the GetPageComponent work? Should is read from the ACS or read it from the DDB?
👍 1

Dharani Chinta: if it's a in-progress/new launch, GetPageComponent reads from ACS.

if its submitted launch, it reads from DDB and return the UIComponent by BRDVersion

Phyllis Jin: what is the trade of having 2 ACS table or 1 ACS and 1 DDB?

### Comment Thread 21 {#comment-21}

> 5.3 Edit Support Options (Post-Submission)

Tahsin Kazi: Not clear on the purpose of this section?

My bad, the extra divider was misleading.

### Comment Thread 22 {#comment-22}

> Clone and Re-execute

Rushikesh Nalla: Are we changing anything in how the edit flow works today? Or is it the same with just new operationType.

Dharani Chinta: same clone and re-execute pattern. just a new value to identify feature-adoption edits

Deepika Balam: What would be the BRD version for edits? If clients want to edit and a new BRD version is available, would they be using the new or the BRD version they previously had?

### Comment Thread 23 {#comment-23}

> A new workflow re-executes all tasks even if one input changed - completed work is redone.

Tahsin Kazi: Since all tasks will be re-run, it would be helpful to communicate this to feature owners that this is the specific behavior for edits. Just so that they are aware.

### Comment Thread 24 {#comment-24}

> A new workflow re-executes all tasks even if one input changed - completed work is redone.

Tahsin Kazi: Since all tasks will be re-run, it would be helpful to communicate this to feature owners that this is the specific behavior for edits. Just so that they are aware.

### Comment Thread 25 {#comment-25}

> Each feature gets its own pageId (e.g., "pause-and-resume", "free-trial"). The provider passes the feature-specific pageId to GetPageComponents, and the backend returns only that feature's config.

Rushikesh Nalla: Each feature+productType+country can potentially have a different BRD. Not just featureId.


### Other Comments

> Thread 1

Rainy Jain: Will this be agnostic of console, can we extend to LA console as well.
👍 1

Dharani Chinta: we can extend to LA BRD console as well. Since this operates at the GetPageComponents. We have a static config in LADMS for LA BRD which gets returns when we call GetPageComponents.

---

> Thread 2

Rainy Jain: Edits to config? Launch edits I assume are separate discussion.

---

> Thread 3

Vaibhav Tyagi: i do know we have already made a decision to use ACS but reading this is little confusing for 1st time reader.

Dharani Chinta: for feature configs, we have decided to use ACS. 

[internal link removed: acs-web-editor.harmony]

---

> Thread 4

Rainy Jain: can you link mocks, if there are any?
👍 1

how review and config are different, I assume review if followed for whats configured?

Dharani Chinta: included the mocks in the Appendix

---

> Thread 5

Rushikesh Nalla: We know that a feature configuration page will exist, need to change the tone of some of the statements.
👍 3

Rainy Jain: Why this is a gap and not problem statement

---

> Thread 6

Rushikesh Nalla: What is meant by feature form structure?

---

> Thread 7

Rushikesh Nalla: This section can be removed.
👍 2

---

> Thread 8

Phyllis Jin: Is the config version supposed to be in the request?

---

> Thread 9

Phyllis Jin: Is the config version supposed to be in the request?

---

> Thread 10

Rainy Jain: nit : If backend is building the UIComponent why do we need this?

Dharani Chinta: we just define the input validation rules for this component. but the validation defined from config will be done at the client-side. 

[package LaunchAccelerationApplicationWebsite, file src/providers/component-config-provider/fallback-configs/web-subscription.config.ts L28]

---

> Thread 11

Rainy Jain: nit : If backend is building the UIComponent why do we need this?

Dharani Chinta: we just define the input validation rules for this component. but the validation defined from config will be done at the client-side. 

[package LaunchAccelerationApplicationWebsite, file src/providers/component-config-provider/fallback-configs/web-subscription.config.ts L28]

---

> Thread 12

Rainy Jain: Who creates the version number, frontend or backend

Dharani Chinta: backend, inside GetPageComponent

---

> Thread 13

Rainy Jain: Who creates the version number, frontend or backend

Dharani Chinta: backend, inside GetPageComponent

---

> Thread 14

Tahsin Kazi: Why does this need to be a separate layer, instead of being integrated into the provider layer+ UIComponentsTransformer layer?

---

> Thread 15

Rushikesh Nalla: Why P1?

---

> Thread 16

Rushikesh Nalla: Why P1?

---

> Thread 17

Rainy Jain: There could be side effects to this, default values cannot guarantee backward compatibility always

---

> Thread 18

Rainy Jain: There could be side effects to this, default values cannot guarantee backward compatibility always

---

> Thread 19

Phyllis Jin: BRD version should always map to a workflow definition version

---

> Thread 20

Phyllis Jin: BRD version should always map to a workflow definition version

---

> Thread 21

Phyllis Jin: We can enable CR process in ACS

---

> Thread 22

Rainy Jain: Whats the Meridian limitation for nesting?

---

> Thread 23

Rainy Jain: Whats the Meridian limitation for nesting?

---

> Thread 24

Phyllis Jin: How do we validate the JSON PM edited?

How do they know about all component settings we have? Like nested attribute, conditional component/

---

> Thread 25

Rainy Jain: If its running then?

Dharani Chinta: similar to how we currently handle edit, we would be creating a new clientlaunchinput record and mark cancel for the old record along with updating the workflow execution and task details records

---

> Thread 26

Rainy Jain: If its running then?

Dharani Chinta: similar to how we currently handle edit, we would be creating a new clientlaunchinput record and mark cancel for the old record along with updating the workflow execution and task details records

---

> Thread 27

Aaron Lin: Does this mean we are going to maintain both ACS and static config? Doesn't this kind of lose the benefit of using ACS?
👍 1

Dharani Chinta: we serve the static config as a fallback option

Tahsin Kazi: Why do we need to have this as a fallback? We can use caching strategies provided by ACS for this Scenrio: [wiki: INTech / AmazonConfigStore / DeveloperGuide]
👍 1

From further reading, I think the wiki is outdated. Depending on the frequency of updates for our ACS configs, we could switch to the offline config client, instead of online.

---

> Thread 28

Rainy Jain: Is it a soft landing CX or an actual copy of configuration UIComponent

Dharani Chinta: i wanted to have an actual copy of configuration UI component as static fallback

---

> Thread 29

Rushikesh Nalla: Note: We would only be using radio and checkboxes for feature adoption BRD.

---

> Thread 30

Derrick Loke: What if that field change is also represented in the relevant DA system

Nvm I see it's a P1

---

> Thread 31

Deepika Balam: Why do we want to store this in ACS? can we not have a default layout pattern based on component type?
👍 1

Rushikesh Nalla: This should not be required for feature configs -

1. If there are 3 or less options it should be horizontal

2. More than 3, should be vertical.

I remember Dan aligned on this previously, lets confirm again

---

> Thread 32

Rushikesh Nalla: Not required as well, we should just have a standard vs non-standard feature launch. Not required for each field.
👍 1

---

> Thread 33

Rushikesh Nalla: I would like to see some example for this. We have configGroup -> configKey, this pattern should handle this already?

Derrick Loke: But a configKey doesn't/can't contain a configGroup or another configKey
👍 1

---

> Thread 34

Deepika Balam: Can you please elaborate
👍 1

---

> Thread 35

Phyllis Jin: We need to revisit on this, we should failed loud if API throw exception

Each BRD is map to a workflow execution, using the static will be hard to maintain
👍 1

Dharani Chinta: you are right, I forgot to remove this from our previous review. I agree on having a soft landing on error

---

> Thread 36

Aaron Lin: 1.5 does not seem negligible. Do we have a standard on our UPL

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | 0mlYAt0V89yM |
| Quip doc | OdLaA0Cgzvdd |
| Quip doc | ioTvAPbu7W80 |
| Quip doc | yqrUAz4L3B6N |
| Quip doc | gjLrAGBjPcQN |
| Package | LaunchAccelerationDataManagementServiceModel |
| Package | LaunchAccelerationApplicationCoreComponents |
| Package | DigitalCentralFeatureHubWebsite |
| Package | LaunchAccelerationApplicationWebsite |
| Package | LaunchAccelerationDataManagementService |
| Wiki page | INTech/AmazonConfigStore/DeveloperGuide/ |
| Figma file | CXrgUqiVPmgkzKvGBpk95U |
