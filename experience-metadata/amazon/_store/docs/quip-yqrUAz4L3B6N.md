# Handoff - Feature Hub

| Field | Value |
|---|---|
| Type | Quip document |
| ID | yqrUAz4L3B6N |
| Project | Dynamic BRD |
| Words | 435 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

  - Task Breakdown

## Content

### **Task Breakdown**
* Dynamic BRD Design Doc Link [Quip doc gjLrAGBjPcQN: LA BRD Dynamic Rendering and Versioning LLD]
|Task|Type|Comments/Description|Status|
|---|---|---|---|
|Create prod stack for Feature Hub Website|Infra|From CDK [package DigitalCentralFeatureHubWebsiteCDK], create a prod stack and configure mons config for prod.|TODO|
|Build LaunchAccelarationCoreComponents [package LaunchAccelerationApplicationCoreComponents] package into DigitalCentralFeatureHubWebsite/development [version set DigitalCentralFeatureHubWebsite/development]|UI|LA CoreComopents is required as component registry belongs in this package. Since FeatureHub serves the same CX as LA, we can reuse this package.|DONE|
|In src/providers [package DigitalCentralFeatureHubWebsite, file src/providers], lift and shift ComponentConfigProvider [package LaunchAccelerationApplicationWebsite, file src/providers/component-config-provider] from LaunchAcceleration package|UI|1. CR-279632574
2. Add and integrate GetPageComponents facade CR-279632574|DONE|
|While FeatureRegistry APIs are in development, create static configs [package LaunchAccelerationApplicationWebsite, file src/providers/component-config-provider/fallback-configs] in FeatureHub package for FeatureConfigurationPage components|UI|Use LA BRD as an example. Use Kiro for initial configs as it does a decent job at mapping the values. Then adjust component fields as needed.|​|
|Use BrdStepForm [package LaunchAccelerationApplicationWebsite, file src/components/subscription/dashboard/steps/brd/BrdStepForm.tsx] as an example to implement dynamic rendering in FeatureHub.|UI|​|​|
|Create new input [package LaunchAccelerationApplicationCoreComponents, file src/components/registry/input] components here to match the FeatureHub mocks. After creating the input, these inputs must be registered in component-registry.|UI|​|​|
|When buliding ReviewForm, this page does _**NOT**_ need page components as the components will be rendered from form context.|UI|Similar to LA, but different CX, check mocks and implement as needed.|​|
|After FeatureRegistry APIs are implement, create a facade & hook component to query for available features per product type.|UI|Write the facade in src/facades [package DigitalCentralFeatureHubWebsite, file src/facades]. Write the hook in src/hooks (does not exist yet)|​|
|Using the FeatureRegistry hook, integrate with FeatureDataProvider [package DigitalCentralFeatureHubWebsite, file src/providers/feature-data-provider/index.tsx] to expose values as react context.|UI|​|​|

* Versioning and Access control - TBD
* Metrics - discuss with Hesham on what type of metrics to collect on this


## Links found

| Kind | ID or name |
|---|---|
| CR | CR-279632574 |
| Quip doc | gjLrAGBjPcQN |
| Package | DigitalCentralFeatureHubWebsiteCDK |
| Package | LaunchAccelerationApplicationCoreComponents |
| Package | DigitalCentralFeatureHubWebsite |
| Package | LaunchAccelerationApplicationWebsite |
