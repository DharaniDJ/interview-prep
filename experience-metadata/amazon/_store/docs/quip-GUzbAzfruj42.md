# Feature Gating in Digital Central

| Field | Value |
|---|---|
| Type | Quip document |
| ID | GUzbAzfruj42 |
| Project | Federated KB / Dynamic BRD |
| Words | 1295 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Overview
- Application Gating
- Feature Gating
- Best Practices
- Appendix
  - Digital Central Documentation
  - Mons Documentation
  - Code References
- Comments
  - Comment Thread 1 {#comment-1}

## Content

## Overview
As we launch for Web and IAP subscriptions on the Launch Acceleration console, and as more tenants progress towards launching their applications on Digital Central, we need to have a strategy in place for feature and application gating. This is to ensure that:
* No application is live in production while it is a work in progress, after 10/30.
* No new feature or UI component is live in production without being thoroughly tested and “dialed-up”, after 10/30.
This short document puts forward the recommended strategies for feature and application gating, to be followed by all tenant applications within Digital Central [Digital Central prod page /].
## Application Gating
Any new tenant that wishes to onboard a federated application Digital Central, must have the application gated behind a Bindle Lock. The steps involved are as follows:
* As the platform team, we should create a Bindle Lock for the new application when the tenant cuts us an intake SIM [SIM create]. The bindle lock must be created in the [bindles page] bindle. **Example:**FRKConsoleAccess\_Lock [bindles page].
* As all applications within Digital Central will be using the `bindles` nature, we can map a Bindle Lock to an application using its front end configuration. Select "**authorized**" as the Min Auth Status and in the “Rights Filtering” section, and add the Bindle Lock under “Require Rights”.
[image: image]_**Fig. 1: Rights Filtering section in Mons application configuration.**_
* Include the necessary folks to the Bindle Lock and provide “Unlock” permissions. Hit the application’s route on Digital Central, and test if you can see the application.
 * Folks with permissions should see the application.
 * Folks without permissions should see the generic soft-landing page. This is because we have the `/403/bindles/required-rights`route configured for Digital Central [internal link removed: monster.mons], and mapped to the DC home page config. This results in the soft-landing for routes not configured in DC.
[image: Screenshot 2024-12-20 at 12.08.56 PM.png]**_Fig. 2: Soft-landing page for applications gated behind a bindle lock._**
* Once development is complete and the application can be launched, remove the Bindle Lock from the application configuration.
## Feature Gating
Once an application goes live on Digital Central, any changes to the experience or any new features within the application must be gated using a Weblab [weblab page]. Weblab is Amazon's system for running A/B tests and for gating new features.
​
Sites hosted on Mons can leverage Weblab using Mons’ Weblab Task Configuration. By updating their application configurations to contain a Weblab Task, tenants can have Weblab Treatment results delivered to either the backend (on the backend request to their service) or the frontend (in the frontend HTML response to their customers). The pre-requisite is that the site should have a devoted `/mons/weblab` route mapped to the application `MonsAdditionalPlatformServices` with the configuration `MonsAdditionalPlatformServicesWeblabFor...` (Name ending in your site's primary authN method). For instance, we have the route configured for Digital Central  [internal link removed: monster.mons]and mapped to the `MonsAdditionalPlatformServicesWeblabForBindleUser` configuration.
​
The steps involved to leverage feature gating are as follows:
* Create a new Weblab. As Digital Central is an internal website that doesn’t leverage Amazon’s Customer ID, we need to create an “experiment” weblab that performs targeting using Session ID. For example: LAUNCH\_ACCELERATION\_WEB\_SUBS\_1090829 [weblab LAUNCH_ACCELERATION_WEB_SUBS_1090829].  
**Note:** We will not actually conduct an experiment, because we will never have the required traffic and sample data. But Weblab doesn’t let us choose Session ID for “launch” weblabs.
* Go to the [💬](#comment-1)application configuration on Mons and add the newly created weblab as a Weblab Task under “Weblab Treatment Provider Configuration”. Refer to the image below, from the Launch Acceleration [internal link removed: monster.mons] Mons application’s frontend config [internal link removed: monster.mons].
* Must add weblab to this config: [internal link removed: monster.mons]
[image: Screenshot 2024-10-24 at 5.59.00 PM.png]For backend weblabs, refer to this image, from the DigitalCentralHome [internal link removed: monster.mons] Mons application’s backend config. [internal link removed: monster.mons]
 * If it’s a LaunchAcceleration Backend Weblab, register it in the LaunchAccelerationBackendConfig [internal link removed: monster.mons]
[image: Screenshot 2025-06-30 at 11.24.13 AM.png]**_Fig. 3: Weblab Task configuration, example._**
* Once the configuration has been updated, wait a few minutes and hit the corresponding route.
 * If it’s a front-end route, check the HTML response. The document header should have a `<meta />` tag with the weblab name and corresponding treatment. For example: `<meta name="a2z:mons\_weblab\_treatment" content="LAUNCH\_ACCELERATION\_WEB\_SUBS\_1090829=T1">`
 * If it’s a back-end route, make the API call and check if the request header contains the weblab treatment. For example, `Amz-Mons-Weblab-Treatment: LAUNCH\_ACCELERATION\_WEB\_SUBS\_1090829:T1`
  * Ref: CR-132160286
* Update your front-end components or back-end API to have branching logic based on this weblab treatment.
 * Sample CR CR-156384179 to use WeblabFeatureGate component and `getWeblabTreatment` helper method
 * Sample CR CR-203616003 creating Weblab parser to use Weblab treatment in backend API testing
## Best Practices
* **Front-end:** Use the `WeblabFeatureGate` higher-order component, provided in the DigitalCentralAppCoreComponents [package DigitalCentralAppCoreComponents] package, to wrap you new components. The wrapper will render the new component if the expected treatment is returned. Refer to the CR CR-156242245.
* **Back-end: **Follow the WeblabParser utility code to read request header and implement gating logic. Refer to this CR CR-203616003.
* **Testing:** Use NeoWeblab [wiki: NeoWeblab] to override weblab treatments on your browser and test your changes.
* **Migration:** Refer to this document on Migrating a Route in Mons using a Weblab [wiki: Mons / Monster].
## Appendix
### Digital Central Documentation
* Digital Central: Tenant Onboarding Guide [Quip doc A9jmA0XTFQty]
* Digital Central: How is it Built? [Quip doc ICnFAvwASHEZ]
### Mons Documentation
* Mons Site Onboarding [wiki: Mons / Onboarding / Site]
* Mons Weblab [wiki: Mons / Weblab]
* Mons Weblab Task Configuration [wiki: Mons / Weblab / Configuration]
* Migrating a Route in Mons using a Weblab [wiki: Mons / Monster]
### Code References
* Weblab utils in `DigitalCentralAppCoreComponents`: code ref [package DigitalCentralAppCoreComponents, file src/utils/weblab]
---
**NOTE:** This document has been exported to wiki. Please do not edit this file any longer. Make edits to the wiki directly, as Quip might just go away entirely at some point.
​
_--wiki-sync: "__DigitalAcceleration/ClientX/DigitalCentral/FeatureGatinginDigitalCentral_ [wiki: DigitalAcceleration / ClientX / DigitalCentral / FeatureGatinginDigitalCentral]_"--_
​


## Comments

### Comment Thread 1 {#comment-1}

> application configuration on Mons

Jane Jiang: Would you mind adding the link please?

Nitish Sekar: Added links to LA's config

## Links found

| Kind | ID or name |
|---|---|
| CR | CR-132160286 |
| CR | CR-156384179 |
| CR | CR-203616003 |
| CR | CR-156242245 |
| Quip doc | A9jmA0XTFQty |
| Quip doc | ICnFAvwASHEZ |
| Package | DigitalCentralAppCoreComponents |
| Wiki page | Mons/Monster/ |
| Wiki page | Mons/Onboarding/Site/ |
| Wiki page | Mons/Weblab/ |
| Wiki page | Mons/Weblab/Configuration |
| Wiki page | DigitalAcceleration/ClientX/DigitalCentral/FeatureGatinginDigitalCentral |
| SIM | create |
