# Task BreakDown

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 0mlYAt0V89yM |
| Project | Dynamic BRD |
| Words | 646 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Other Comments

## Content

* [💬](#comment-1)[💬](#comment-2)**ACS Schema Changes**
|Task|Comment/Description|Status|Asana link|
|---|---|---|---|
|Create Feature Configuration ACS Table|New ACS table keyed by (feature_id, product_type, country_code) + BRD version -> feature_configuration.|Done|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216572772991866?focus=true|
|Move feature_configuration out of Feature Registry ACS Table|Registry keeps metadata + a new feature_version pointer attribute. Config moves to the new table.|Done|​|
|Create version contextual parameter|New CP registered in ACS. Required to fetch config by version.|Done|​|
|Add new ConfigKey fields|Add placeholder, validation_pattern, is_non_standard, optionLayout, isConditional, children|Done|​|
|Add feature config data in these tables|​|In Progress|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216641028452399?focus=true|

* **Backend \(LADMS\)**
|Task|Comment/Description|Status|Asana link|
|---|---|---|---|
|FeatureAdoptionConfigAdapter|Reads config by (feature, version), transforms ConfigKey[]-> UIComponent[]|Done|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216572772991862?focus=true|
|DataProviderFactory routing|Route feature pageIds generically to the new provider|Done|​|
|GetPageComponents version param|Accept a version param; new/in-progress launches use latest via registry pointer, submitted launches use their saved brdversion|Done|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216572772991864?focus=true|
|Combine/Overlay saved values|Overlay saved `clientLaunchInputs` values as `props.defaultValue` on the returned `UIComponent\[\]`. In `FeatureAdoptionConfigDataProvider`.|Done|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216611875035462?focus=true|
|Lock brdVersion at Start Onboarding|at Start Onboarding, persist brdVersion alongside orcaWorkflowVersion on the launch record.|In Progress|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216611875035463?focus=true|
|Edit: pinned-version execution|operationType=FEATURE_ADOPTION_EDIT carries locked version through Clone. SubmitLaunchInput(isEditRequest=true) starts a new ORCA execution on the pinned workflow version.|​|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216611875035464?focus=true|

* **Frontend \(DigitalCentralFeatureHubWebsite\)**
|Task|Comment/Description|Status|Asana link|
|---|---|---|---|
|Port UIComponentsTransformer + adapter layer|Loops UIComponent[] and AdaptersMap picks adapter by componentId. Create fallback config for local testing|​|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1215879385642938?focus=true|
|Build FeatureConfigurationStep page|Reads config, renders via UIComponentsTransformer|​|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216461222000727?focus=true|
|implement Save/submit wiring|"Save and continue" -> UpdateLaunchInput via LADMS facade  
"confirm" → SubmitLaunchInput|​|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216461222000728?focus=true|
|Dirty-state tracking + navigation blocking|Warn before leaving with unsaved changes.|​|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216611875035458?focus=true|
|Validation gating|Trigger validation on required + pattern fields before save and continue|​|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216611875035455?focus=true|
|Pass version to GetPageComponents|In-progress launches request latest; submitted launches pass their saved brdVersion to get frozen config.|​|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216611875035459?focus=true|
|Edit flow wiring|Edit action on review -> CloneLaunch(operationType=FEATURE_ADOPTION_EDIT)  
Reload prefilled config -> resubmit via SubmitLaunchInput|​|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216611875035460?focus=true|

​


## Comments

### Comment Thread 1 {#comment-1}

> ACS Schema Changes

Rushikesh Nalla: Also add a task to fill data in this table

Dharani Chinta: ack. created task for it

### Comment Thread 2 {#comment-2}

> ACS Schema Changes

Rushikesh Nalla: Also add a task to fill data in this table

Dharani Chinta: ack. created task for it


### Other Comments

> Thread 1

Rushikesh Nalla: Key should be the same as feature registry (feature_id, product_type, country_code) + BRD version.

Dharani Chinta: right. updated the description

---

> Thread 2

Rushikesh Nalla: Feature Registry table will be cleaned up separately, just have this task to create the schema for BRD/UI component.

Dharani Chinta: sure

---

> Thread 3

Rushikesh Nalla: We already have this implemented? Can you check.

Dharani Chinta: yeah, it seems we already implemented this.

[package LaunchAccelerationDataManagementService, file src/main/java/com/amazon/launchaccelerationdatamanagementservice/replicator/clientinput/FeatureAdoptionClientInputRecordReplicator.java]

---

> Thread 4

Rushikesh Nalla: We need to check if we can reuse the implementation for LA BRD page (dynamic rendering part).

## Links found

| Kind | ID or name |
|---|---|
| Package | LaunchAccelerationDataManagementService |
