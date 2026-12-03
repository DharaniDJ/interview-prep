# LA - BRD Dynamic Rendering and Versioning LLD

| Field | Value |
|---|---|
| Type | Quip document |
| ID | gjLrAGBjPcQN |
| Project | Dynamic BRD |
| Words | 9357 |
| Depth | 0 |
| Found from | seed: projects.md index |

**Doc details as stated in the doc:**

- Date / Purpose / Attendees

## Outline

  - Document Review\(s\)
- Problem Statement
- Implementation Expectations
- CriticalAssumptions
- Functional
- Non Functional
- Key Design Decisions
  - 1. Extend Existing APIs for Server Side Logic
  - 2. Breaking Feature Detection and [💬](#comment-15)BRD Versioning
  - The following sections below are the scope of the 11/24/2025 review meeting
  - 3. BRD Versioning Phased Implementation
  - 4. Context Provider Pattern for Component State Management
  - 5. Capture Feature Adoption Metrics
- 1. Base BRD Component Fields
- [💬](#comment-28)2. Product Type Override Fields
- Supplementary Links
- Design Notes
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
  - Comment Thread 26 {#comment-26}
  - Comment Thread 27 {#comment-27}
  - Comment Thread 28 {#comment-28}
  - Other Comments

## Content

### Document Review\(s\)
|Date|Purpose|Attendees|
|---|---|---|
|11/14/2025|Review on versioning and config lifecycle|[Quip doc QMT9EAnM36N]Daniel Saw [Quip doc QMT9EAnM36N], ClientX Team|
|11/24/2025|Review on dyanmic rendering and UI state management|[Quip doc QMT9EAnM36N]Daniel Saw [Quip doc QMT9EAnM36N], ClientX Team|

---
# [💬](#comment-1)Overview
## Problem Statement
Currently in LA (Launch Acceleration), the existing BRD (Business Requirements Document) input form is statically defined for every type of product launch (_Web Subs, IAP Apple, IAP Google_). To support **feature registry \(2026 initiative_\)_ [Quip doc bNzlAlECfIa9: Digital Acceleration Feature Registry Mental Model]**, [💬](#comment-2)Launch Acceleration’s BRD inputs form should render the required form inputs based on which feature a client wants to include as part of a digital product launch.[💬](#comment-3)Fundamentally the BRD input form components should be generated based on a configuration defined by the selection of features defined in Digital Central’s Feature Registry.
​
## Implementation Expectations
For every change in [💬](#comment-4)feature registry, such as...
* Adding a new feature
* Modifying metadata for a feature
* Deleting a feature
* Setting a feature as active or inactive
Launch Acceleration’s BRD will render the form components without additional code changes or deployments in the application package [package LaunchAccelerationApplicationWebsite], enabling a **Dynamic BRD**.
​
## CriticalAssumptions
* Feature Registry configurations are the source of truth for rendering the BRD.
* [💬](#comment-5)[💬](#comment-6)Launch Acceleration application frontend will not be responsible for determining the launch workflow.
* Launch Acceleration application frontend will consume **some configuration** and persist a **set of selected features in the form of a map of ClientLaunchInputs** when SubmitLaunchInput API is invoked.
* [💬](#comment-7)[💬](#comment-8)Upon BRD task node completion, the Selective Systems Onboarding node (_the only node at the 3rd level of the Directed Acyclic Graph_), will integrate with Feature Registry for workflow creation.
* There exists another [💬](#comment-9)service entity accessible through some network protocol _\(i.e. REST, WebSocket\) _that will consume the set of selected features to determine a launch workflow.
​
These assumptions to **Feature Registry** are used to create the fundamental design of a dynamic BRD.
---
# Requirements
## Functional
Using** Feature Registry as a configuration store**, I want Launch Acceleration to...
|Priority|Use Case|User Experience Acceptance Criteria|Implementation Acceptance Criteria|
|---|---|---|---|
|P0|Consume the latest features configuration which contains a list of registered active features.|* Upon landing on Subscription Dashboard and if feature configurations have not yet been fetched, the user is presented with a loader.
* To preload configurations, upon landing on any route in Launch Acceleration, feature configurations are fetched without degrading user experience.|* The functional component must retrieve feature configurations on mount w/ a TTL cache in browser storage.
* The functional component must determine if a new feature config is non-breaking and auto upgrade the BRD version for in progress BRDs.
* The functional component must lock the BRD version if a new feature config introduces breaking changes to the schema.|
|P0|Render the BRD inputs with form properties defined from the features configuration.|* Upon new feature configuration detected, only effected fields are re-rendered.
* Upon new feature configuration detected, non-breaking features are rendered.
* Form components maintain consistent Meridian styling regardless of the configuration schema.|* Form component type \(Text Input, Selection, Radio Buttons\) are determined from the feature configuration.
* The functional component must parse the configuration file to derive form properties.
* The functional component must memoize the feature configuration to prevent unnecessary re-renders.
* Form Field validations are applied from the feature configuration.|
|P0|Implement submit BRD inputs in a schema that is backwards compatible with ClientLaunchInputs while maintaining BRD versioning.|* Error messages are appropriately displayed.
* Upon successful submission, the user is navigated to the Selective Systems Onboarding task.|* The feature configuration version must be persisted in the ClientLaunchInputs submit request.
* Re-use the existing SubmitLaunchInput API. If additional logic is required, extend this API instead of creating a new API.|
|P1|Notify users when new features are active.|* If a BRD is submitted, display a visual cue to notify users that a new feature is selectable through a BRD edit.
* If a BRD is not submitted, display a visual cue in the BRD form and render the new feature inputs.|* The functional component must fetch feature configurations periodically and persist it in the browser storage with a TTL.
* Upon detecting a divergent configuration, dependent components used for notification are re-rendered.|

As a **Launch Acceleration User**, I want to...
|Priority|Use Case|User Experience Acceptance Criteria|Implementation Acceptance Criteria|
|---|---|---|---|
|P0|Edit the BRD of my existing launch to include a new feature that was made active from Feature Registry.|* When a BRD is in draft mode, newly added features from feature registry should be selectable.
* Newly selected features are visible in the BRD Review component.
* If a newly selected feature effects the existing workflow, the user will be warned by a visual cue.|* The Draft BRD must use the latest configuration from feature registry which may include new features.
* A tooltip is used to indicate a newly added feature that was not available when the BRD was initially submitted.|

As a **Launch Acceleration Developer**, I want to...
|Priority|Use Case|User Experience Acceptance Criteria|Implementation Acceptance Criteria|
|---|---|---|---|
|P1|Capture feature adoption metrics for new active features in Feature Registry. (Not a priority until feature registry is implemented)|* _N/A_|* Client side metrics can be joined with server side metrics to determine which new features triggered BRD edits.
* Metrics capture if BRD was edited due to new feature addition or user was just modifying existing inputs.|
|P1|Monitor feature adoption trend insights for all launches through a dashboard. (Not a priority until feature registry is implemented)|* _N/A_|* Feature adoption QuickSight dashboards must be created as part of Digital Central dashboards.
* Metrics update at a minimum daily cadence|

## Non Functional
* Refactors to the BRD components should be backwards compatible with existing launches.
* [💬](#comment-10)[💬](#comment-11)Rendering form components from a configuration should introduce negligible latency.
* Modifications to a submitted BRD must include audit metadata consisting of a user alias and timestamp.
* Concurrent modifications and updates to the BRD form must reflect across all browser tabs.
---
# Design Proposal
## Key Design Decisions
### 1. Extend Existing APIs for Server Side Logic
As part of Launch Acceleration Data Management Coral APIs, there exists the GetPageComponents API which can be re-used for dynamic BRD use cases.
|API Name|Type|API Model|Supplementary Model|
|---|---|---|---|
|GetPageComponents|GET|[package LaunchAccelerationDataManagementServiceModel, file model/operations/getPageComponents.smithy]|[package LaunchAccelerationDataManagementServiceModel, file model/pageComponent.smithy]|

#### 1.1 GetPageComponents API Current State
**GetPageComponents** is a GET API used to retrieve UI component properties by [💬](#comment-12)page ID. The current use case for this API is to render dynamic inputs defined by an external team for payment configurations. This API enables form rendering that updates independently of Launch Acceleration deployments.
​
In the current GetPageComponents API model, **pageId** determines which components should be rendered in the LA UI and is sent as part of the GetPageComponents API request.
​
On LADMS initialization, a data provider map is initialized which contains a map of **pageId** ↔ **UI****component properties.**
[image: getPageComponentsFlow1.png]Each page provider is defined as a module in DataProvidersModule [package LaunchAccelerationDataManagementService, file src/main/java/com/amazon/launchaccelerationdatamanagementservice/dagger/DataProvidersModule.java L27] as a dependency of LADM service.
This data provider defines the component properties [package LaunchAccelerationDataManagementServiceModel, file model/pageComponent.smithy] that are transformable to LA application components.
​
#### [💬](#comment-13)1.2 GetPageComponents API Desired State
To achieve dynamic rendering of BRD form components, another module for in DataProviderModules specific for Feature Registry is needed.
[image: getPageComponents2.png]Assuming there _**will**_ be some adaptor in the form of either a Java library or service, **Feature Config Module** provides the necessary objects needed to render BRD form components on application initialization, thus marking Feature Config Module as an application startup dependency for LADMS.
​
For the scope of this design, Feature Config Module will be implemented as a static map data provider for a default BRD config. The term “default BRD” can be defined as the current definition of the BRD in Launch Acceleration.
|(Key) Page ID|(Value) Data Provider|In Scope?|
|---|---|---|
|brd-inputs|Feature Config Data Provider|Yes|
|geocheck-inputs|Feature Config Data Provider|No|
|grace-period-inputs|Feature Config Data Provider|No|
|chargeback-inputs|Feature Config Data Provider|No|

[image: image.png]_Referenced from_image.png: Digital Acceleration Feature Registry: Mental Model [Quip doc bNzlAlECfIa9]
​
* This image highlights feature registry as the source of truth for BRD inputs.
* When a feature is selected, the inputs for each feature is rendered as a different UI component.
​
​
The default BRD config can be added as a classpath resource so that the JVM (Java Virtual Machine) can load config files into memory for Feature Config Provider Module to consume.
​
[💬](#comment-14)Static classpath configurations can serve as both a functional testing mechanism and a fallback mechanism allowing the application to function in cases where Feature Registry is unreachable or if the latest features schema is incompatible.
[image: featureConfigProviderModule.png]By isolating the page component configuration from Feature Registry’s latest schema, we create an abstraction layer used as protection to prevent breaking changes from Feature Registry to go through.
​
This approach allows the abstraction layer (Feature Config Module) to validate and transform feature configs before applying them to the BRD rendering logic, ensuring backwards compatibility.
​
For the sake of reducing the amount of assumptions we currently have on Feature Registry, config transformation is not in scope and can be revisited as part of Feature Registry implementation.
​
### 2. Breaking Feature Detection and [💬](#comment-15)BRD Versioning 
The [💬](#comment-16)mental model behind this design decision is that...
* Feature Registry owns feature availability which is displayed in the form of a BRD.
* Launch Acceleration as a system owns page component configs for rendering the BRD.
* Feature Config Module [Quip doc gjLrAGBjPcQN: LA BRD Dynamic Rendering and Versioning LLD] depends on some adaptor to transform features into page component configs.
* Versioning is determined by [💬](#comment-17)Launch Acceleration systems based on feature availability.
Launch Acceleration as a system owns the user experience, therefore should also own the versioning mechanism that affects the same user experience.
​
BRD versioning is required to build component state management at the user interface layer.
Version locking is required to ensure changes feature registry do not break existing workflows.
​
There are two versioning strategies explored in this design, 2.1 Snapshot Versioning - Recommended [Quip doc gjLrAGBjPcQN] and 2.2 Semantic Versioning - Not Recommended [Quip doc gjLrAGBjPcQN].
#### 2.1 Snapshot Versioning - Recommended
Snapshot versioning is versioning determined by a **timestamp** and a **hash code of features**.
* **Timestamp** represents when a configuration was created.
* **Hash Code** represents what features were enabled from Feature Registry.
A sample version is**brd-inputs#****f7a8b9c2#****2024-11-13T18:08:58Z **where **#** is the delimiter.
|Sample Field Value|What|Why|
|---|---|---|
|brd-inputs|The page ID that the version applies to|Versioning mechanism is extensible to support other page components dependant on feature registry.|
|f7a8b9c2|Hex string value of the 32 bit hashed sorted list of features.|Different hashes can be compared to determine if new features were applied|
|**2024-11-13T18:08:58Z**|ISO format timestamp in UTC|Chronological ordering of the BRD was submitted.|

This versioning mechanism enables fast diff as hash checking is a single efficient operation to determine BRD version compatibility with new feature configurations while maintaining a complete audit trail through timestamp tracking.
​
In cases where a feature is added or removed, this will result in different hashes. The following features are references from Example Feature - Pause and Resume Configuration Guide: Digital Acceleration Feature Registry: Mental Model [Quip doc bNzlAlECfIa9]

```
# BRD is rendered with the following features...  
[Enable Pause, Deferred Pause, Immediate Pause].hash().toHexString() = f7a8b9c2  
  
# Feature Registry removes Deferred Pause feature  
[Enable Pause, Immediate Pause].hash().toHexString() = a2ad99h5
```
This tells us 2 things...
* Perform deep checking to determine which features were added or removed. **\(Out of scope until Feature Registry is designed\)**
* Determine if the added/removed feature is a breaking change. A breaking change is when an edit to the BRD will affect downstream workflows. **\(Out of scope until Feature Registry is designed\)**
​
**Sample BRD Evolution**

```
brd-inputs#f7a8b9c2#[💬](#comment-18)2024-11-13T18:08:58Z <- [💬](#comment-19)Fist submission  
    -> brd-inputs#f7a8b9c2#2024-11-20T07:08:58Z <- Same hash, non breaking  
           -> brd-inputs#a2ad99h5#2024-11-25T18:08:58Z <- Breaking change  
```
In this example, we can assume that the first BRD edit is not a breaking change because the same set of features were used. [💬](#comment-20)However, in the 2nd edit, a different hash was used which indicates that a different feature config was used.
​
When a Launch Acceleration user begin the BRD inputs task, a record for the client launch inputs will have been created in the ClientLaunchInputs DDB. In this record, the config hash must be persisted to know that this launch was generated using a specific feature config version.
​
For the UI to know the feature version hash, **GetPageComponents** API must return the feature version hash in the response metadata map.

```
# Current Response Model - No schema changes needed  
structure GetPageComponentsResponse {  
    @required  
    components: UIComponentList  
    metadata: StringMap # <-- Add the feature config hash here  
}
```

```
# Sample Response  
{   
    "components": [...],   
    "metadata": {   
        "featureHash": "f7a8b9c2",  
        "pageId": "brd-inputs",   
        [💬](#comment-21)"generatedAt": "2024-11-14T10:21:51Z" # <-- Config was cached at this timestamp  
    }  
}
```
**BRD Form Rendering Flow for New Launches**
[image: brdFlow1.png]​
​
​
**Example Scenario 1 - **BRD is not submitted yet and a new feature config is used for GetPageComponents
* The BRD form UI updates without any impact.
[image: notSubmittedBRD2.png]​
​
**Example Scenario 2 - **BRD is submitted and a new feature config with a breaking change is used for GetPageComponents
* [💬](#comment-22)[💬](#comment-23)Deep checking is required to determine if the feature is breaking.
* [💬](#comment-24)[💬](#comment-25)UI updates the use that the existing launch is not compatible.
[image: submittedBRDBreaking.png]​
​
​
**Example Scenario 3 - **BRD is submitted and a new feature config with no breaking changes is used for GetPageComponents
* Deep checking is required to determine if the feature is breaking.
* No visual warnings and the BRD form component renders the new feature.
[image: subbmitedBRDNoBreaking.png]​
#### 2.2 Semantic Versioning - Not Recommended
Semantic versioning is determined by a system defined value such as** 1.0**, **1.1**, **2.0**, etc. following a major and minor version format.
|Version|Features|Comment|
|---|---|---|
|1.0|[Enable Pause, Deferred Pause, Immediate Pause]|Default BRD version.|
|1.1|[Enable Pause, Deferred Pause, Immediate Pause, Allow Resume Added]|Minor version upgrade since it is just feature addition|
|2.0|[Enable Pause, Deferred Pause Removed, Immediate Pause, Allow Resume]|Major version upgrade as workflow will be broken.|

This is not recommended because feature Registry config changes are not linear. To make it linear, we will have duplicate entries with the same set of features but different versions.
|Version|Features|Comment|
|---|---|---|
|2.1 or 1.1?|[Enable Pause, Deferred Pause Added Back, Immediate Pause, Allow Resume]|Confusing|

---
### **The following sections below are the scope of the 11/24/2025 review meeting**
---
### 3. BRD Versioning Phased Implementation
Since BRD versioning is coupled with both **Feature Registry \(2026 initiative\)** and **Dynamic Workflow Orchestration \(2025 Q4 implementation\)**, versioning will be implemented in phases.
​
#### 3.1 Phase 1 (2025 Q4) \- Local Default BRD Feature Config
* BRD UI components will render based on a configuration from an API.
* Config version will be [💬](#comment-26)locked until dynamic orchestrator is implemented.
* Edits to the BRD currently will effect downstream DA systems as there is only 1 static workflow for any launch.
* Functionally testable with different feature configs in static resources.
|Can Support These Features|Dependencies|
|---|---|
|Dynamic Rendering from a config|GetPageComponents API|
|BRD Version Locking|None|

#### 3.2 Phase 2 (Post Dynamic Orchestrator Implementation) - Dynamic Orchestrator Integration
|Can Support These Features|Dependencies|
|---|---|
|Workflow orchestration based on BRD Inputs|Dynamic Orchestrator|
|Post Launch Feature Additions|Dynamic Orchestrator|

#### 3.3 Phase 3 (2026 Scope) - Feature Registry Integration
|Can Support These Features|Dependencies|
|---|---|
|Feature additions to an ongoing launch|Dynamic Orchestrator, Feature Registry|

​
### 4. Context Provider Pattern for Component State Management
You have may seen the term “Data provider” in the above sections. [Context provider](https://react.dev/learn/passing-data-deeply-with-context) is **not the same** concept as the previously used “Data provider” term.
​
The context provider pattern allows us to access data from any component without prop drilling as long as the component is wrapped in the Provider component.
​
For Feature Registry config use case, a **Component Config Provider **will hold the following responsibilities listed below...
​
#### 4.1 Component Hierarchy and Responsibilities
* _Supplementary Context_ - Dashboard Wizard Code Ref Link [package DigitalCentralAppCoreComponents, file src/components/dashboard-wizard]
**Current Component Hierarchy for Launch Acceleration Dashboard**

```
<DigitalCentralAppLayout>  
    <SubscriptionDashboard>  
        <DataContextProvider>  
            <SubscriptionDashboardContent>  
                <DashboardWizard  
                    steps={[  
                        // ... existing dashboard steps w/ static BRD components    
                    ]}      
                />  
            </SubscriptionDashboardContent>  
        </DataContextProvider>  
    </SubscriptionDashboard>  
</DigitalCentralAppLayout>
```
​
**Desired Component Hierarchy for Launch Acceleration Dashboard**

```
<DigitalCentralAppLayout>  
    <SubscriptionDashboard>  
**        ****<ComponentConfigProvider> <-- New**  
                <DataContextProvider>  
                    <SubscriptionDashboardContent>  
                        <DashboardWizard   
                            steps={[  
                                ...step,  
                                steps.nestedSteps.map(nestedSteps...  
                                {  
                                    ...nestedSteps  
    **                                stepComponent: <BrdStepForm stepKey={nestedStep.stepKey}/> <-- New  
**                                }  
                            ]}  
                        />  
                    </SubscriptionDashboardContent>  
                </DataContextProvider>  
        **</ComponentConfigProvider>**  
    </SubscriptionDashboard>  
</DigitalCentralAppLayout>
```
|Component|Use Case|Layer|Is Existing|Responsibilities|
|---|---|---|---|---|
|ComponentConfigProvider|Determines **what fields should exist**|Config Management|No|1. GetPageComponents API Integration.
2. Caching component configurations in browser session storage.
3. Polling mechanism for config updates.
4. Provide config data through React Context.|
|DataContextProvider|Determines **what are the current field's values**|Form State Management|Yes|1. Provides form state management through [react-hook-form](https://react-hook-form.com/)
2. Handles Client Launch Inputs version management
3. Reset form context when switching versions
4. Holds map of all versions Client Launch Inputs data|
|BrdStepForm|Determines **how the fields should be displayed**|Dashboard Wizard Step|No|1. Consume both Component Config \(Fields\) and Data \(Field Values\) context.
2. Map component config to ReactNode form fields
3. Bridge between configs and display|

​
#### 4.2 Component Hierarchy Flow Diagram
[image: brdDiagram.png]​
#### 4.3 Component Config Provider Implementation Details
|Capability|Implementation|Details|
|---|---|---|
|API Integration|useGetPageComponents hook integration|* Pass in **clientOnboardingId**, **clientOnboardingVersion**, and **pageId** as brd-inputs|
|Polling Mechanism|30 minute polling|* Expose TTL as a configurable param in useGetPageComponents hook and set TLL as 30 minutes as configs are not frequently changed|
|Cahcing Mechanism|Session storage based caching|* Cache key as **pageId** + **feature hash** + **clientOnboardingId** as the session storage key
* Example - **brd-inputs#f7a8b9c2#LA-Wondery-Subscription_AmazonWallet-USAmazon-c23456c7**|
|Error Handling|Gracefully handling API failures w/ fallback component|* If API call fails, render a fallback component indicating that the service is down, please try again later.|
|State Management|React Context w/ useState|* Map of feature version \(hash\) to component props|

​
#### 4.4 Dynamic BRD Form Implementation Details
|Capability|Implementation|Details|
|---|---|---|
|Component Rendering|Dynamic Mapping|* Map page props from Config Context to **DC Core Components’s Form components [package DigitalCentralAppCoreComponents, file src/components/react-hook-form]**|
|Form Integration|react-hook-form w/ DC Core Components|* Form field and values exist in Data Context
* Server Side Validation is handled by Data Context Provider Methods|
|Version Awareness|DataContextProvider Integration|* BRD Input versions are handled by Data Context Provider Methods
* Switching version is managed by Data Context Provider Methods|
|Error Handling|Error Boundary Fallback Component|* Wrap in **ConfigErrorBoundaryLayout** and pass props for rendering error messages|
|Performance Optimization|Component Props Memoization|* **useMemo** component configs w/ dependencies on DataContext values|

​
​
### 5. Capture Feature Adoption Metrics
Capturing feature adoption metrics will be out of scope until Feature Registry is implemented. From a product perspective, we must determine if new features can be adopted on an ongoing launch or strictly post launch.
​
---
# Default BRD Component Schema Mapping
The following schema below is the real representation of the current BRD fields as of 11/21/2025
## 1. Base BRD Component Fields
In addition to statically defined fields, **API dependent **fields such as **Compliance Definition** is also supported in this schema.

```
{  
  "pageId": "brd-inputs",  
  "version": "default",  
  "baseComponents": [  
    {  
      "componentId": "toggle",  
      "launchInput": "ADDITIONAL_FEATURES_REQUIRED",  
      "label": "Requires Additional Features",  
      "header": "Additional Features",  
      "children": [  
        {  
          "componentId": "group",  
          "launchInput": "ADDITIONAL_FEATURES",  
          "inputOptions": [  
            { "name": "themeOrTitle", "value": "Features/Theme" },  
            { "name": "usecase", "value": "Usecase" },  
            { "name": "description", "value": "Description" }  
          ],  
          "validationRules": [{ "ruleId": "required", "parameters": {} }]  
        }  
      ]  
    },  
    {  
      "componentId": "textarea",  
      "launchInput": "SUBSCRIPTION_BENEFITS",  
      "label": "Subscription Benefits",  
      "header": "Business Setup",  
      "description": "Describe the subscription benefits provided to customers who purchase the subscription",  
      "placeholder": "Amazon Prime members get free, unlimited full-resolution photo storage...",  
      "validationRules": [{ "ruleId": "required", "parameters": {} }]  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "NEED_TO_CREATE_A_GLPG",  
      "label": "Need to create a new GLPG for this subscription or get alignment with Finance",  
      "description": "A General Ledger Product Group (GLPG) is a distinct product grouping distinguishing products",  
      "children": [  
        {  
          "componentId": "text",  
          "launchInput": "GLPG",  
          "label": "GLPG - Number",  
          "placeholder": "123",  
          "validationRules": [{ "ruleId": "pattern", "parameters": { "regex": "^[0-9]+$" } }]  
        },  
        {  
          "componentId": "text",  
          "launchInput": "GLCODE",  
          "label": "GLPG - Text",  
          "placeholder": "gl_some_product_group",  
          "validationRules": [{ "ruleId": "pattern", "parameters": { "regex": "^gl_[a-z_]+$" } }]  
        },  
        {  
          "componentId": "text",  
          "launchInput": "GLPL",  
          "label": "GLPL - Number",  
          "placeholder": "7654",  
          "validationRules": [{ "ruleId": "pattern", "parameters": { "regex": "^[0-9]+$" } }]  
        }  
      ]  
    },  
    {  
      "componentId": "api-dependent",  
      "launchInput": "COMPLIANCE_DEFINITION",   
      "label": "Compliance Definition",  
      "apiDependency": {  
        "endpoint": "GetComplianceDefinition",  
        "parameters": {  
          "marketplaceName": "MARKETPLACE_NAME",  
          "productType": "PRODUCT_TYPE"  
        },  
        "loadingComponent": "loader",  
        "errorMessage": "Unable to load the compliance definition. Please try refreshing the page."  
      },  
      "conditionalRender": {  
        "condition": "apiData.complianceDefinition != null"  
      },  
      "renderComponent": "ComplianceDefinition",  
      "props": {  
        "complianceDef": "apiData.complianceDefinition"  
      }  
    },  
    {  
      "componentId": "select",  
      "launchInput": "SOR_SELECTED_OPTION",  
      "label": "Seller of Record",  
      "template": "SOR_OPTIONS"  
    },  
    {  
      "componentId": "select",  
      "launchInput": "SOR_SELECTED_OPTION",  
      "label": "Seller of Record",  
      "template": "SOR_OPTIONS"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "AUTO_RENEW",  
      "label": "Auto Renew",  
      "header": "Billing Details"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "FREE_TRIAL",  
      "label": "Free Trial",  
      "children": [  
        {  
          "componentId": "radio",  
          "launchInput": "FREE_TRIAL_DAYS",  
          "label": "Free Trial Duration",  
          "template": "FREE_TRIAL_OPTIONS"  
        },  
        {  
          "componentId": "text",  
          "launchInput": "FREE_TRIAL_DAYS_OTHER",  
          "label": "Other (days)",  
          "dependentOn": { "FREE_TRIAL_DAYS": "other" },  
          "validationRules": [  
            { "ruleId": "min", "parameters": { "value": "1" } },  
            { "ruleId": "max", "parameters": { "value": "365" } }  
          ]  
        }  
      ]  
    },  
    {  
      "componentId": "radio",  
      "launchInput": "FULFILLMENT_TYPE",  
      "label": "Fulfillment Type",  
      "inputOptions": [  
        { "name": "Optimistic - Customer gets access at order completion", "value": "optimistic" },  
        { "name": "Optimistic but start on pause", "value": "optimisticSAP" },  
        { "name": "Pessimistic - Customer gets access after payment success", "value": "pessimistic" }  
      ]  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "ACTIVATION_CHARGE",  
      "label": "Activation Charge"  
    },  
    {  
      "componentId": "radio",  
      "launchInput": "GRACE_PERIOD",  
      "label": "Grace Period",  
      "template": "GRACE_PERIOD_OPTIONS"  
    },  
    {  
      "componentId": "text",  
      "launchInput": "GRACE_PERIOD_OTHER",  
      "label": "Grace Period Other (days)",  
      "dependentOn": { "GRACE_PERIOD": "other" },  
      "template": "GRACE_PERIOD_OTHER_FIELD"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "ADDITIONAL_PAYMENT_METHODS_REQUIRED",  
      "label": "Additional Payment Methods Required",  
      "children": [  
        {  
          "componentId": "textarea",  
          "launchInput": "ADDITIONAL_PAYMENT_METHODS",  
          "label": "Additional Payment Methods"  
        }  
      ]  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "RELOAD_WALLET_SOFT_DECLINE",  
      "label": "Reload Wallet Soft Decline",  
      "children": [  
        {  
          "componentId": "radio",  
          "launchInput": "NUMBER_OF_TRIES",  
          "label": "Number of Tries",  
          "inputOptions": [  
            { "name": "3-Times", "value": "3" },  
            { "name": "5-Times", "value": "5" },  
            { "name": "7-Times", "value": "7" },  
            { "name": "Other", "value": "other" }  
          ]  
        },  
        {  
          "componentId": "radio",  
          "launchInput": "DAYS_BETWEEN_TRIES",  
          "label": "Days Between Tries",  
          "inputOptions": [  
            { "name": "1-Day", "value": "1" },  
            { "name": "3-Days", "value": "3" },  
            { "name": "5-Days", "value": "5" },  
            { "name": "Other", "value": "other" }  
          ]  
        }  
      ]  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "ALLOW_MULTIPLE_SUBSCRIPTION_PURCHASES",  
      "label": "Allow Multiple Subscription Purchases",  
      "children": [  
        {  
          "componentId": "checkbox",  
          "launchInput": "ALLOW_MULTIPLE_SUBSCRIPTIONS_PER_PROVIDER",  
          "label": "Allow multiple purchase per subscription provider"  
        },  
        {  
          "componentId": "checkbox",  
          "launchInput": "ALLOW_MULTIPLE_SUBSCRIPTIONS_PER_PLAN",  
          "label": "Allow multiple purchase per subscription plan"  
        }  
      ]  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "GEOCHECK_ENABLED",  
      "label": "Geo Check Enabled",  
      "children": [  
        {  
          "componentId": "checkbox",  
          "launchInput": "GEO_GATING_ACCESS_BILLING_ADDRESS",  
          "label": "Billing Address"  
        },  
        {  
          "componentId": "checkbox",  
          "launchInput": "GEO_GATING_ACCESS_COUNTRY_OF_RESIDENCE",  
          "label": "Country of Residence (IP-address)"  
        },  
        {  
          "componentId": "checkbox",  
          "launchInput": "GEO_GATING_ACCESS_DEVICE_LOCATION",  
          "label": "Device Location (only applicable if its a device subscription)"  
        }  
      ]  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "PROMOTIONAL_PRICING",  
      "label": "Promotional Pricing",  
      "header": "Pricing and Promotions"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "PROMO_CODE",  
      "label": "Promo Code"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "PRIME_PRICING",  
      "label": "Prime Pricing"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "PROMOTIONAL_CREDIT",  
      "label": "Promotional Credit"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "CROSS_SELL",  
      "label": "Cross Sell",  
      "children": [  
        {  
          "componentId": "textarea",  
          "launchInput": "CROSS_SELL_APPLICATIONS",  
          "label": "Cross Sell Applications",  
          "validationRules": [{ "ruleId": "required", "parameters": {} }]  
        }  
      ]  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "LARGE_CATALOG_SYNC",  
      "label": "Large Catalog Sync"  
    },  
    {  
      "componentId": "group",  
      "launchInput": "PRODUCT_PLANS",  
      "label": "Product Plans",  
      "header": "Product Plans",  
      "inputOptions": [  
        { "name": "name", "value": "Plan Name" },  
        { "name": "description", "value": "Benefits Description" },  
        { "name": "billingCadence", "value": "Billing Cadence" }  
      ]  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "SUBSCRIPTION_DETAIL_PAGE_TEMPLATE_REQUIRED",  
      "label": "Detail Page Template",  
      "header": "Signup and Discovery",  
      "description": "Leverage DA's subscription template page as the customer experience"  
    },  
    {  
      "componentId": "select",  
      "launchInput": "DETAIL_PAGE_NAV_STORE_NAME",  
      "label": "Configure Shopping Portal Search Dropdown",  
      "template": "SHOPPING_PORTAL_OPTIONS"  
    },  
    {  
      "componentId": "text",  
      "launchInput": "DETAIL_PAGE_BROWSE_NODE_ID",  
      "label": "Browse Node ID",  
      "placeholder": "Enter Browse Node ID",  
      "validationRules": [{ "ruleId": "required", "parameters": {} }]  
    },  
    {  
      "componentId": "checkbox",  
      "launchInput": "DETAIL_PAGE_MSHOP_PURCHASE_ENABLED",  
      "label": "Subscription purchasable on mShop"  
    },  
    {  
      "componentId": "checkbox",  
      "launchInput": "DETAIL_PAGE_QUESTIONS_ANSWERS_ENABLED",  
      "label": "Subscription detail page should include Q&A component"  
    },  
    {  
      "componentId": "checkbox",  
      "launchInput": "DETAIL_PAGE_REVIEWS_RATINGS_ENABLED",  
      "label": "Subscription detail page should include ratings and reviews"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "SUBSCRIPTION_CHECKOUT_AND_THANK_YOU_PAGES_REQUIRED",  
      "label": "Checkout and Thank You Page",  
      "description": "Leverage Default Checkout and Thank You Page"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "DOWNGRADE",  
      "label": "Downgrade",  
      "header": "Subscription Management",  
      "description": "Offer customers the ability to downgrade their subscription to a lower value plan"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "UPGRADE",  
      "label": "Upgrade",  
      "template": "UPGRADE_DESCRIPTION"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "PAUSE_AND_RESUME",  
      "label": "Pause & Resume",  
      "description": "Offer customers the ability to pause and resume their subscription",  
      "template": "PAUSE_RESUME_DEFAULT"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "RESUBSCRIBE",  
      "label": "Resubscribe",  
      "template": "RESUBSCRIBE_DESCRIPTION"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "FAMILY_PLAN",  
      "label": "Family Plan",  
      "description": "Offer ability to share benefits of this subscription between a family plan",  
      "template": "FAMILY_PLAN_AVAILABILITY"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "EMAIL_SUPPRESSION_REQUIRED",  
      "label": "Email Suppression",  
      "description": "Suppress emails sent by Amazon to avoid duplication of notices"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "CANCELLATION",  
      "label": "Cancel",  
      "template": "CANCELLATION_DEFAULT"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "APP_CANCELLATION",  
      "label": "App-led Cancel",  
      "description": "Offer customers the ability to cancel their subscription through the application",  
      "template": "APP_CANCEL_AVAILABILITY"  
    },  
    {  
      "componentId": "checkbox",  
      "launchInput": "CANCEL_BILLING_PERIOD_END",  
      "label": "Cancel subscription by the end of the current billing cycle"  
    },  
    {  
      "componentId": "checkbox",  
      "launchInput": "CANCEL_PRORATED_REFUND",  
      "label": "Cancel subscription with a prorated refund"  
    },  
    {  
      "componentId": "checkbox",  
      "launchInput": "CANCEL_FULL_REFUND",  
      "label": "Cancel subscription with a full refund"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "REFUND_WITHOUT_CANCEL",  
      "label": "Refund Without Cancel",  
      "description": "Ability to offer customers a prorated or full refund even if customer did not cancel"  
    },  
    {  
      "componentId": "toggle",  
      "launchInput": "AMAZON_CUSTOMER_SERVICE_PERMISSION",  
      "label": "Customer Service",  
      "description": "Amazon CS agent can view subscription details, change settings, cancel and refund"  
    }  
  ],  
  "metadata": {  
    "totalComponents": 42,  
    "templatedFields": 12,  
    "[💬](#comment-27)sections": ["Additional Features", "Business Setup", "Billing Details", "Pricing and Promotions", "Product Plans", "Signup and Discovery", "Subscription Management"]  
  }  
}
```
​
## [💬](#comment-28)2. Product Type Override Fields
Launch Acceleration currently supports 3 product types, each having display overrides.
* **Web Subscriptions**
* **IAP Google**
* **IAP Apple**

```
{  
  "WEB_SUBSCRIPTION": {  
    "FREE_TRIAL_OPTIONS": [  
      { "name": "7 days", "value": "7" },  
      { "name": "14 days", "value": "14" },  
      { "name": "30 days (Most Common)", "value": "30" },  
      { "name": "Other (1 year is the max)", "value": "other" }  
    ],  
    "GRACE_PERIOD_OPTIONS": [  
      { "name": "7 days", "value": "7" },  
      { "name": "14 days", "value": "14" },  
      { "name": "29 days", "value": "29" },  
      { "name": "Other", "value": "other" }  
    ],  
    "GRACE_PERIOD_OTHER_FIELD": {  
      "enabled": true,  
      "validationRules": [  
        { "ruleId": "maxLength", "parameters": { "length": "2" } }  
      ]  
    },  
    "UPGRADE_DESCRIPTION": "Immediate cancel + prorated refund for current plan",  
    "PAUSE_RESUME_DEFAULT": false,  
    "RESUBSCRIBE_DESCRIPTION": "Re-subscribe through YMS page with 1-click",  
    "FAMILY_PLAN_AVAILABILITY": { "enabled": true },  
    "CANCELLATION_DEFAULT": { "enabled": true, "disabled": false },  
    "APP_CANCEL_AVAILABILITY": { "enabled": true, "disclaimer": null },  
    "SOR_OPTIONS": [  
      { "name": "Amazon.com Services LLC", "value": "24808" },  
      { "name": "Amazon.com.ca ULC", "value": "245038" },  
      { "name": "Amazon Media EU Sarl", "value": "100114811" }  
    ],  
    "SHOPPING_PORTAL_OPTIONS": [  
      { "name": "All Departments", "value": "aps" },  
      { "name": "Electronics", "value": "electronics" },  
      { "name": "Books", "value": "stripbooks" }  
    ]  
  },  
  "IAP_APPLE": {  
    "FREE_TRIAL_OPTIONS": [  
      { "name": "3 days", "value": "3" },  
      { "name": "7 days", "value": "7" },  
      { "name": "14 days", "value": "14" },  
      { "name": "30 days", "value": "30" },  
      { "name": "Other (1 year is the max)", "value": "other" }  
    ],  
    "GRACE_PERIOD_OPTIONS": [  
      { "name": "3 days", "value": "3" },  
      { "name": "16 days", "value": "16" },  
      { "name": "28 days", "value": "28" },  
      { "name": "0 days (no grace period)", "value": "0" }  
    ],  
    "GRACE_PERIOD_OTHER_FIELD": {  
      "enabled": false  
    },  
    "UPGRADE_DESCRIPTION": "No prorated refunds, customers get remaining value as additional time",  
    "PAUSE_RESUME_DEFAULT": true,  
    "RESUBSCRIBE_DESCRIPTION": "Re-subscribe through Apple App Subscription settings",  
    "FAMILY_PLAN_AVAILABILITY": { "enabled": true, "disclaimer": "only available for Apple" },  
    "CANCELLATION_DEFAULT": { "enabled": true, "disabled": true, "description": "Customers can cancel through Apple App Subscription settings by default" },  
    "APP_CANCEL_AVAILABILITY": { "enabled": true, "disclaimer": "only available if you have access to Apple Partner Billing (Prime, Prime Video, Audible)" },  
    "SOR_OPTIONS": [  
      { "name": "Amazon Services International LLC", "value": "104236752" },  
      { "name": "Amazon Digital UK Limited", "value": "1235285841" }  
    ],  
    "SHOPPING_PORTAL_OPTIONS": []  
  },  
  "IAP_GOOGLE": {  
    "FREE_TRIAL_OPTIONS": [  
      { "name": "3 days", "value": "3" },  
      { "name": "7 days", "value": "7" },  
      { "name": "14 days", "value": "14" },  
      { "name": "30 days", "value": "30" },  
      { "name": "Other (1 year is the max)", "value": "other" }  
    ],  
    "GRACE_PERIOD_OPTIONS": [  
      { "name": "7 days", "value": "7" },  
      { "name": "14 days", "value": "14" },  
      { "name": "21 days", "value": "21" },  
      { "name": "1 day (silent grace period)", "value": "1" }  
    ],  
    "GRACE_PERIOD_OTHER_FIELD": {  
      "enabled": false  
    },  
    "UPGRADE_DESCRIPTION": "No prorated refunds, customers get remaining value as additional time",  
    "PAUSE_RESUME_DEFAULT": true,  
    "RESUBSCRIBE_DESCRIPTION": "Re-subscribe through Google Play Subscription settings",  
    "FAMILY_PLAN_AVAILABILITY": { "enabled": false, "disabled": true, "disclaimer": "not available for Google" },  
    "CANCELLATION_DEFAULT": { "enabled": true, "disabled": true, "description": "Customers can cancel through Google Play Subscription settings by default" },  
    "APP_CANCEL_AVAILABILITY": { "enabled": true, "disclaimer": "only available for Google Partner billing" },  
    "SOR_OPTIONS": [  
      { "name": "Amazon Services International LLC", "value": "104236752" },  
      { "name": "Amazon Digital UK Limited", "value": "1235285841" }  
    ],  
    "SHOPPING_PORTAL_OPTIONS": []  
  }  
}
```
---
# Task Breakdown
* The estimated days to complete this project for **1** developer is **27 days**.
* The target completion date is end of **2025 Q4**.
* All tasks will be tracked in **Dynamic BRD **[**Project Asana Link**](https://app.asana.com/1/8442528107068/project/1211632763523695/task/1211632764984508).
* This task breakdown represents the items to be completed as part of **Phase 0 [Quip doc gjLrAGBjPcQN: LA BRD Dynamic Rendering and Versioning LLD]** 2025 Q4 deliverables.
|Priority|Description|Status|Type|Effort Estimate in Days|Comments|
|---|---|---|---|---|---|
|P0|Implement base Feature Config Provider Module in LADMS dagger modules|DONE|Backend|5|Refer to 1.2 GetPageComponents API Desired State [Quip doc gjLrAGBjPcQN]|
|P0|Add default BRD config to LADMS JAR static resources|DONE|Backend|2|​|
|P0|Implement product override merge w/ base BRD config on Application Startup|DONE|Backend|1|​|
|P0|Add integration test for GetPageComponents API for Feature Config Module case|DONE|Backend|2|Refer to tests package [package LaunchAccelerationDataManagementServiceTests]|
|P0|Implement ComponentConfigProvider in LA Application Pacakge|DONE|Frontend|5|​|
|P0|Implement BrdStepForm w/ Rendering from Config Context|DONE|Frontend|5|​|
|P0|Refactor useDashboardSteps() Hook and gate refactored changes w/ a Weblab|DONE|Frontend|1|Refer to WeblabFeatureGate [package DigitalCentralAppCoreComponents, file src/utils/weblab/feature-gate.tsx], useDashboardSteps [package LaunchAccelerationApplicationWebsite, file src/components/subscription/dashboard/useDashboardSteps.tsx]|
|P0|Add Cypress Integration test for form submission w/ dynamically rendered components|IN PROGRESS|Frontend|1|Disable deprecated BRD tests upon weblab dial up|
|P0|Create weblab for gating Dynamic BRD Rendering in the UI|DONE|Other|0.5|​|
|P0|Production Readiness - Create Runbook and MCM|IN PROGRESS|Other|2|​|
|P0|Production Release - Execute MCM and Weblab Dialup|IN PROGRESS|Other|2|​|
|P1|Clean up weblab post MCM Dial Up|TODO|Other|0.5|Bake time 1 month before deletion|
|P1|Update pageId to be enum instead of String|TODO|Other|1|​|

---
# Appendix
## Supplementary Links
* Digital Acceleration Feature Registry: Mental Model [Quip doc bNzlAlECfIa9]
​
## Design Notes
* Feature Registry [Quip doc bNzlAlECfIa9: Digital Acceleration Feature Registry Mental Model] is a configuration store.
* Treat **FR** as the supplier and isolate LA frontend to ONLY rendering based on _some _config.
 * This means logic such as determining workflow tasks is handled elsewhere.
 * BRD is still the level 0 (first task) to be completed before the DAG proceeds to > level 0.
 * Downstream tasks may still depend on BRD inputs. Don’t assume a dynamic inputs tasks will be created.
* **SubmitLaunchInput** determines when a task is complete, so need to determine which workflow is triggered based on selected features. This may require refactors to **SubmitLaunchInput** API.
* Assume each BRD feature is a **1 to 1 mapping** to a workflow?
 * For example if Grace Period and Chargeback both uses JEM plugin, assume **SubmitLaunchInput** will start a workflow that already deduplicated the JEM tasks.
* Focus on Gradual Feature adoption.
 * This means existing BRD launches needs to be backwards compatible.
 * New feature should be isolated and not effect core workflow.
 * Existing launches remain functional.
* Features can be marked as **active** true or false.
 * This determines if the feature inputs should be selectable from the BRD.


## Comments

### Comment Thread 1 {#comment-1}

> Overview

Phyllis Jin: HL:

1. We need to decide the responsibility of Feature Registry and LA(FR Adaptor) like who should store the metadata of a BRD item. We know feature is different than the item displayed on the BRD. 

2. BRD version is tight to the graph version. I feel this piece is missing in the doc 

3. I know Feature Registry data model is not ready yet, but we should do a practice based on current static BRD, try to map each item to features, and add the schema you are going to implement in the Java library

Daniel Saw: 1. LA is responsible for defining metadata. Unless we know Feature Registry is tightly coupled with LA. A safe assumption is that FR is not tightly coupled and is just a provider and LA is the consumer.

2. Will implement in phased approaches because graph orchestrator is still in design phase. Q4 scope will be to assume current graph is static. Also LA BRD logic should not determine workflow execution. It will provide the values needed for orchestrator logic to determine the workflow execution.

3. Sure will do an exercise and add the schema in this doc.

### Comment Thread 2 {#comment-2}

> Launch Acceleration’s BRD inputs form should render the required form inputs based on which feature a client wants to include as part of a digital product launch.

Phyllis Jin: Is this true? My understanding is BRD will list all features that we support and clients pick the required feature hence generate dynamic workflow?

This statement looks like we will have a new form before BRD

Daniel Saw: Your statement is correct. I meant to say the client will select from a list of active features in the BRD

### Comment Thread 3 {#comment-3}

> Fundamentally the BRD input form components should be generated based on a configuration defined by the selection of features defined in Digital Central’s Feature Registry.

Rainy Jain: Slightly confusing - so here we are supporting the dynamic rendering of form inputs, is this understanding correct?

Daniel Saw: Yes, LA BRD form is nothing but a UI template where components are generated based on what a backend system (in this case, Feature Registry) provides.

### Comment Thread 4 {#comment-4}

> feature registry

Rainy Jain: Does this depend on feature registry data model?

Daniel Saw: Not entirely. I've decoupled the feature registry data model with the LA data model. 

There should be transformer in the middle for these scenarios. 

1. Breaking schema changes. 

2. Backwards comptatibility.

3. Feature Registry is down/unreachable

### Comment Thread 5 {#comment-5}

> Launch Acceleration application frontend will not be responsible for determining the launch workflow.

Phyllis Jin: curious on why we need this assumption?

Daniel Saw: I was thinking LA will be just a template for rendering properties we get from the backend. 

Using the props from the backend, LA will do state management on how to render and what to show/not show. 

Upon submitting the inputs, backend will handle business logic.
👍 1

### Comment Thread 6 {#comment-6}

> Launch Acceleration application frontend will not be responsible for determining the launch workflow.

Phyllis Jin: curious on why we need this assumption?

Daniel Saw: I was thinking LA will be just a template for rendering properties we get from the backend. 

Using the props from the backend, LA will do state management on how to render and what to show/not show. 

Upon submitting the inputs, backend will handle business logic.
👍 1

### Comment Thread 7 {#comment-7}

> Upon BRD task node completion, the Selective Systems Onboarding node (the only node at the 3rd level of the Directed Acyclic Graph), will integrate with Feature Registry for workflow creation.

Phyllis Jin: Selective System is different than the Feature. A feature may have multiple systems impact, but a selected system we assume clients know exactly which team they should work with, and they may enabled multiple features with the system.

As we discussed in yesterday DynamicWorkflow BRD review, DC Orchestrator will determine the workflow for selective system

Daniel Saw: Yea, what I mean here is that when we submit BRD inputs, the logic will need to be updated to determine what features are tied to the submitted inputs. 

Then we can determine the workflow afterwards. Correct me if I'm wrong. 

It could be before or after selective systems, but just have to be after BRD is submitted.

### Comment Thread 8 {#comment-8}

> Upon BRD task node completion, the Selective Systems Onboarding node (the only node at the 3rd level of the Directed Acyclic Graph), will integrate with Feature Registry for workflow creation.

Phyllis Jin: Selective System is different than the Feature. A feature may have multiple systems impact, but a selected system we assume clients know exactly which team they should work with, and they may enabled multiple features with the system.

As we discussed in yesterday DynamicWorkflow BRD review, DC Orchestrator will determine the workflow for selective system

Daniel Saw: Yea, what I mean here is that when we submit BRD inputs, the logic will need to be updated to determine what features are tied to the submitted inputs. 

Then we can determine the workflow afterwards. Correct me if I'm wrong. 

It could be before or after selective systems, but just have to be after BRD is submitted.

### Comment Thread 9 {#comment-9}

> service entity accessible

Daniel Saw: If Feature Registry is just a CRUD wrapper for some data store. Should we design a new service for handling business logic such as feature to input deduplication and workflow creation?

Another use case is for schema transformation.

This adaptor service takes in the feature config and spits out a format that is understandable by the consumer system (LA or other DA systems).

Nitish Sekar: Perhaps we should assume that feature registry would provide APIs to get:

* List of features

* List of pre-requisites to enable said features

* List of systems associated with said features

We might need some additional business logic outside the feature registry, and within LA, that actually gives us a list of TaskIds, to be used for dynamic workflow orchestration.

Phyllis Jin: new service == DC Orchestration Service

### Comment Thread 10 {#comment-10}

> Rendering form components from a configuration should introduce negligible latency.

Kyle Short: I think we're starting to get into the territory of requiring server-side rendering (SSR) in order to ensure lower latency. I think we may need to start weighing the pros and cons of SSR and whether it's worth the investment to start migrating to SSR now or later. If we move to SSR, the right way to do it would be to fully re-build LA in Next.JS

Nitish Sekar: We can do the analysis, but I'd push back. As long as the latency isn't a significant regression as compared to existing dynamic rendering on LA - let's say worse that 3s - we can just stick with what we have currently. 

Our primary objective here is BRD versioning and leveraging feature registry. As long as we can achieve that with a minor latency impact during the initial cache miss, CSR works for us. The ROI in re-building LA to leverage SSR would just not be there.

We could document what the acceptable latency impact would be, based on existing CX patterns.

Kyle Short: I would argue that 3s is already too long. Ideally we should be targeting sub 1 second if possible. It may not seem like a big deal, but users notice.

I can understand the push-back, but SSR is likely the most scalable solution going forward, especially if we are moving towards rendering the UI more and more based on data hydration. Doing the lift and shift now is easier than years from now

But let's do the analysis
👍 1

Nitish Sekar: 3s was just an example. Which is why I'd document the current state and the realistic latency impact before making any decision. Realistically, it's gonna be 1-1.5 seconds max. Which isn't a big deal, depending on how we build the experience.

Rainy Jain: +1 Although we believe it is high I would wait for it to become a customer issue before we decide on migration prioritization

Kyle Short: Then I think in addition to doing the SSR analysis, we should also look into API latencies as well. The major concern I have is that instead of relying on a single API which controls initial rendering of the BRD wizard/view, we're introducing a second API call. There are some Suspense/Fallback strategies we can leverage to hide that friction, but that only goes so far. There is also the problem of increasing data complexity introducing issues/latency with client-side rendering itself.

### Comment Thread 11 {#comment-11}

> Rendering form components from a configuration should introduce negligible latency.

Kyle Short: I think we're starting to get into the territory of requiring server-side rendering (SSR) in order to ensure lower latency. I think we may need to start weighing the pros and cons of SSR and whether it's worth the investment to start migrating to SSR now or later. If we move to SSR, the right way to do it would be to fully re-build LA in Next.JS

Nitish Sekar: We can do the analysis, but I'd push back. As long as the latency isn't a significant regression as compared to existing dynamic rendering on LA - let's say worse that 3s - we can just stick with what we have currently. 

Our primary objective here is BRD versioning and leveraging feature registry. As long as we can achieve that with a minor latency impact during the initial cache miss, CSR works for us. The ROI in re-building LA to leverage SSR would just not be there.

We could document what the acceptable latency impact would be, based on existing CX patterns.

Kyle Short: I would argue that 3s is already too long. Ideally we should be targeting sub 1 second if possible. It may not seem like a big deal, but users notice.

I can understand the push-back, but SSR is likely the most scalable solution going forward, especially if we are moving towards rendering the UI more and more based on data hydration. Doing the lift and shift now is easier than years from now

But let's do the analysis
👍 1

Nitish Sekar: 3s was just an example. Which is why I'd document the current state and the realistic latency impact before making any decision. Realistically, it's gonna be 1-1.5 seconds max. Which isn't a big deal, depending on how we build the experience.

Rainy Jain: +1 Although we believe it is high I would wait for it to become a customer issue before we decide on migration prioritization

Kyle Short: Then I think in addition to doing the SSR analysis, we should also look into API latencies as well. The major concern I have is that instead of relying on a single API which controls initial rendering of the BRD wizard/view, we're introducing a second API call. There are some Suspense/Fallback strategies we can leverage to hide that friction, but that only goes so far. There is also the problem of increasing data complexity introducing issues/latency with client-side rendering itself.

### Comment Thread 12 {#comment-12}

> page ID.

Jane Jiang: For my own learning: how is the pageId generated?

Daniel Saw: pageID is manually defined

Phyllis Jin: It's static like TaskID

### Comment Thread 13 {#comment-13}

> 1.2 GetPageComponents API Desired State

Phyllis Jin: Left a note in case I forgot. BRD is a page with multiple tabs. One of the tab - Business Setup is getting dynamic form from Compliance library. Federation is something we need to consider

Daniel Saw: Good callout. We may have to treat the Business Setup form tab as a separate component.

Visually, it will still be the same, but rendering logic not tied to feature config.

### Comment Thread 14 {#comment-14}

> Static classpath configurations can serve as both

Jane Jiang: Instead of using static config, would it possible to use the last time's functional feature registry config? if it is cached somewhere for temporary failure? or we can store the last functional feature config in some data source for some longer period of failure? Think out of loud, would backup needed for the feature registry config?

Daniel Saw: This is a good idea for handling failure modes. 

Feature configs should be cached. In GetPageComponents API I mentioned we can also use timestamp for caching. 

Maybe static resource can be fallback for cache miss + service unreachable scenario

### Comment Thread 15 {#comment-15}

> BRD Versioning

Jane Jiang: Do we want to support all versions, saying users created v0,v1,v2, and eventually users want to go back to use v0?

Daniel Saw: I would think probably not as each version would be tied to a workflow. 

Going back versions would mean offboarding from downstream systems which would add additional complexity.

### Comment Thread 16 {#comment-16}

> mental model

Nitish Sekar: Let's discuss this. I want to better understand the mental model working backwards from the CX.

### Comment Thread 17 {#comment-17}

> Launch Acceleration systems based on feature availability

Phyllis Jin: From the assumption above, if the goal is to make BRD fully dynamic and in-sync with all available features, then Feature Registry should determine the versioning of the BRD.
👍 2

Daniel Saw: Ok, as long as we can tie some value to a set of features. 

If feature registry doesn't give us a specific value, we can explore the hash solution in the section below.

Since feature registry was still WIP, i couldn't make that assumption

Jane Jiang: what if customers want to create a new BRD with removing a bunch of features? BRD versioning is really depending on how users want, i feel like feature registry should be isolated with user behavior.

### Comment Thread 18 {#comment-18}

> 2024-11-13T18:08:58Z

Phyllis Jin: I remember Jane analyzed the pros and cons between timestamp and change number to record each change event.

### Comment Thread 19 {#comment-19}

> Fist submission

Phyllis Jin: I may misunderstand the submission, if this the client submission or admin submission for BRD changes?

Daniel Saw: This is for when BRD Input task is completed.

Wanted to show how version will evolve if clients adopt new features post BRD submission.

### Comment Thread 20 {#comment-20}

> However, in the 2nd edit, a different hash was used which indicates that a different feature config was used.

Phyllis Jin: Need to check current Editing implementation. BRD version bumped up means workflow changed too. If current Editing implementation doesn't bump up the version in workflowExecutionId, we might see a big gap here

To discuss, if a launch initialized with graph version 1, client comes back to BRD and graph version 2 is available. Shall we allow them to use newer graph (BRD) version or the one when they initialized the launch?
👍 1

Tahsin Kazi: Would there need to be consideration for limiting a launch/BRD version to a specific workflow version?

Daniel Saw: I don't think there is a technical limitation as of now for having unlimited BRD edits as long as the downstream systems can handle it. 

Regarding version flexibility, editing the BRD will start a new workflow execution and the old workflow is no longer accessible. It is still referable in our backend systems, but if we want to support workflow flexibility, we'll have to work backwards from downstream systems. 

This should be in edit v2 scope where we need to determine the blast radius of modifying 1 input.

### Comment Thread 21 {#comment-21}

> "generatedAt": "2024-11-14T10:21:51Z"

Phyllis Jin: Each page loading will refresh this timestamp?

Daniel Saw: This is when config was cached in the backend. 

This field can be used in the frontend to determine if we need to force refresh the cache. 

As a versioning system, I can see this field being helpful for debugging or sanity checking config mismatches between service layer and app layer.

### Comment Thread 22 {#comment-22}

> Deep checking is required to determine if the feature is breaking.

Rushikesh Nalla: How do we do the deep checking here?

Daniel Saw: I didn't explore this yet because feature registry data models are not defined yet. 

But just calling out that we will need to do deep check

Because hash diff doesn't tell us what's different

### Comment Thread 23 {#comment-23}

> Deep checking is required to determine if the feature is breaking.

Rushikesh Nalla: How do we do the deep checking here?

Daniel Saw: I didn't explore this yet because feature registry data models are not defined yet. 

But just calling out that we will need to do deep check

Because hash diff doesn't tell us what's different

### Comment Thread 24 {#comment-24}

> UI updates the use that the existing launch is not compatible.

Rushikesh Nalla: Can the user/system take any action here after the warning message?

Daniel Saw: I'll have to check with product, but this will be dependent on Feature Registry design.

### Comment Thread 25 {#comment-25}

> UI updates the use that the existing launch is not compatible.

Rushikesh Nalla: Can the user/system take any action here after the warning message?

Daniel Saw: I'll have to check with product, but this will be dependent on Feature Registry design.

### Comment Thread 26 {#comment-26}

> locked

Phyllis Jin: Let's be clear on the definition of locked
👍 1

Daniel Saw: Sure will update

### Comment Thread 27 {#comment-27}

> sections

Nitish Sekar: We would use the `sections` field to render the side nav, and filter base form components on the basis of `header` to render the forms?

I'm curious how we would store this config on the backend side, but that's something we can review during the implementation itself.

Daniel Saw: Yea I'm actually bringing this up to Hesham for product feedback. 

This is not needed this is statically defined in LA frontend and if feature registry only defines the fields and does not care about the section.

Kyle Short: Yeah, another consideration for this is status as well. Sections would have to match what's stored in the clientLaunchInput (if that's still how we are going to be managing completion state).

Daniel Saw: For Phase 0 I'm thinking of keeping the section state management as it is currently in useDashboardSteps() hook. 

And will only update the rendering of the contents based on the GetPageComponents API response

### Comment Thread 28 {#comment-28}

> 2. Product Type Override Fields

Kyle Short: How will overrides be managed? Server-side, as in the overrides are applied and sent as part of GetComponent call, or will overrides be managed client-side? I would push for the first.

Daniel Saw: Im thinking Server Side at application startup as part of initializing the DataProvider Map
👍 1

Maybe populate launch inputs as part of the first request


### Other Comments

> Thread 1

Nitish Sekar: Could you elaborate on breaking configs? I think feature configs should really be breaking as long as the BRD is bot submitted. Once submitted, we lock the BRD version, so that new features are not added, or existing features removed, if users edit their launch. 

But we could get product input on this too.

Daniel Saw: Im making some assumptions here, but i was thinking of these scenarios. 

1. Feature is deprecated and marked as inactive in the feature config. 

2. Feature is updated and is not backwards compatible if we edit the inputs. (Deferred pause is removed for example)

---

> Thread 2

Nitish Sekar: In line with my comment above, is this something we want to support? If a launch has been started, and a new feature is made available, should this be a post-launch use case and not a BRD-edit use case?

Phyllis Jin: Do we have any constraints like "before task X, editing is available"?

Daniel Saw: I'm not clear on the product expectations fro this yet, but from a UI perspective, this is an implementation requirement where we should be able to render different versions of the feature config in the Review Form and edit components.

---

> Thread 3

Nitish Sekar: Curious: would this be a use case for MIDAS? The LA BI dashboard has some metrics around standard/non-standard features. Once feature registry is available, we can store the list of selected features in some data store, which can be consumed by the BI data pipeline.

Daniel Saw: I was thinking from this scenario...

BRD is submitted. A new feature is made available. The LA user wants to onboard to the new feature. BRD edit was made and the new feature was used. 

This metric shows us that new features are adopted during the launch process.

---

> Thread 4

Phyllis Jin: why we need a id for subs-brd only?

are we going to have alc-brd and bundle-brd separately?

Daniel Saw: if they are the same components, we just rename this to brd. 

If different components/features, we can separate them

Phyllis Jin: I think we should use the same id for all product type no matter the features are similar or not. Otherwise, you need to hard code each BRD page ID in the front-end code. We can refactor the GetPageComponent API to take metadata, so the sample request may be:

pageId: "brd"

metadata: {

 productType: "1pSubs"

}

This is more scalable later if we introduced other factors to determine the BRD items

---

> Thread 5

Kyle Short: Partially exists: [package LaunchAccelerationApplicationWebsite, file src/components/subscription/dashboard/dashboard-step-form-with-nav-checks/DashboardStepFormWithNavChecks.tsx]

Just needs to be refactored to fit new usecase
👍 1

---

> Thread 6

Phyllis Jin: Post launch feature addition will be either depended on Feature Registry or a standalone project. I don't think dynamic orchestrator will enable it

Daniel Saw: Ok, I can remove the dependency on dynamic orchestrator. I was making an assumption here

---

> Thread 7

Nitish Sekar: NIT: Could be longer. The response wouldn't change much.

Daniel Saw: Ya makes sense

Phyllis Jin: curious: Why we need polling? Shall we only call getPageComponent when page loading?

---

> Thread 8

Kyle Short: Can we just clarify how this validation will work. Is it real-time validation (i.e. updating validation state on onChage events in the browser, or will it be submission based, or both.

Daniel Saw: Sure will add more details here. 

It'll be for when API call for GetPageComponents fail as the BRD wouldn't be rendered

---

> Thread 9

Phyllis Jin: I guess after we delivered dynamic orchestrator, only BRD version is not locked, but BRD content is still static?

Daniel Saw: Yes

---

> Thread 10

Nitish Sekar: Curious: Do we need the feature hash here? If it's session (i.e. scoped to the tab), pageId#coId should suffice.

---

> Thread 11

Phyllis Jin: After we have Feature Registry, static BRD content library will be deprecated, and we will get the real dynamic configuration? Let's try to tie the feature to the BRD itself

Daniel Saw: Static BRD content will not be deprecated yet. It'll be repurposed as a fallback config

---

> Thread 12

Deepika Balam: curious: why would we need this?

Daniel Saw: It seems its a required field for GetPageComponents API. To keep it backwards compatible, Ive added theses

---

> Thread 13

Nitish Sekar: Can't we simply use the existing BRD tests, with a weblab override? To test for regressions too.

Kyle Short: Probably - we might want to add more comprehensive tests though to verify step rendering, etc to ensure regression prevention

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | QMT9EAnM36N |
| Quip doc | bNzlAlECfIa9 |
| Package | LaunchAccelerationApplicationWebsite |
| Package | LaunchAccelerationDataManagementServiceModel |
| Package | LaunchAccelerationDataManagementService |
| Package | DigitalCentralAppCoreComponents |
| Package | LaunchAccelerationDataManagementServiceTests |
