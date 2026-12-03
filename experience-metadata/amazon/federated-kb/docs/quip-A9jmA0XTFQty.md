# Digital Central: Tenant Onboarding Guide

| Field | Value |
|---|---|
| Type | Quip document |
| ID | A9jmA0XTFQty |
| Project | Federated KB |
| Words | 3740 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Overview
- Pre-requisites
  - Route Classification for Digital Central Applications
- [💬](#comment-2)Onboarding Steps
  - Creating the application
  - Registering the application with Digital Central
- Ownership Model
- Appendix
  - Contact Us
  - Documentation
  - Digital Central Resources
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}

## Content

## Overview
**_What is Digital Central?_**
Digital Central is a unified hub that connects DA’s suite of digital commerce capabilities across 150+ services and 40+ consoles into integrated journeys that transforms how Amazon businesses launch and grow their digital products. Through its interface and automated workflows, teams can launch new products and adopt features in days instead of months, eliminating the need to coordinate manually across DA, Tax, Accounting, and Payments. Beyond simplifying discovery and launch, Digital Central serves as a knowledge hub that analyzes patterns across Amazon's digital businesses to provide actionable insights and recommendations. Digital Central represents a major step in DA's productization journey, bringing together our standardization efforts and realizing our vision of DA as a unified product rather than a collection of separate services. To learn more about why this is important, refer to the Digital Central PRFAQ [internal link removed: share].
​
_**What is the purpose of this document?**_
As documented in the Digital Central design document [Quip doc isIkAotX8iBQ: Digital Central UI Architecture and Federation], the website is built following the principles of federated development, where tenant teams would own federated applications. This document details the process that external/tenant teams should follow while onboarding their application on to Digital Central.
## Pre-requisites
* _Read our tenets for federated development in Digital Central [Quip doc xsClAQoLZfuw: Digital Central Tenets for Federated Development Work in Progress]._
* _Decide how to build your application._
 * One of Digital Central’s tenets is to provide a unified user experience to users navigating through various services offered by DA. To achieve this, Digital Central will leverage **Meridian** as the framework of choice to render the UI components. Every application/page within Digital Central should be rendered using Meridian components.  
This requirement comes from the DA UX team, as it was a mandate from 2023 that all DA UI applications should be built using Meridian (Why Meridian is being adopted across DA [Quip doc cCauAbWjmcGl]). If you have any reservations, please reach out to our PM - @heshamid.
 * Digital Central leverages **Mons** as the framework of choice to achieve application-level federation. Mons is framework-agnostic, when it comes to hosting the applications it routes to. Our recommendation is to leverage **Katal Build and Deploy** to host your SPA, but tenants have the freedom to leverage alternatives, _so long as they are compatible with Mons._
* _Cut us a SIM [SIM create] to start your onboarding. _You require permissions to configure new routes within Digital Central’s Mons site. Once a SIM is cut, you will be added to the owning bindle [bindles page] for [💬](#comment-1)`digitalCentral`.
* _Join our Slack channel to ask ad hoc questions throughout the onboarding process: [#digital-central-interest](https://amazon.enterprise.slack.com/archives/C078FUST04F)._
### **Route Classification for Digital Central Applications**
Before proceeding with the technical onboarding steps, teams must first determine the appropriate route classification for their application. Digital Central organizes applications into logical groupings to improve user experience and system maintainability:
* **Launch Routes **(**/launch/{your-app-name}**) consolidate all core launch functionality Eg. royalties, promotions, and subscriptions into a unified launch experience. This creates intuitive navigation for users managing launches.
* **App Routes \(/apps/{your-app-name}**) house all other Digital Central applications, keeping them organized separately from launch-specific workflows.
This classification ensures:
* Consistent user journeys - Users know where to find launch-related vs general functionality
* Simplified navigation
The Digital Central team reviews all route assignments to maintain consistency across the platform and ensure optimal
user experience.
## [💬](#comment-2)Onboarding Steps
### Creating the application
* Create the frontend and backend infrastructure for the application.
 * If the tenants follow the recommendation of leveraging Katal Build and Deploy, the Digital Central team can assist with the creation of the Katal CDN stack. Katal Build and Deploy  [internal link removed: katal]has thorough documentation as well.
 * If the tenants want to leverage some other framework, they would have complete ownership of setting up and maintaining the stack. The Digital Central team would not be able to assist with it.
 * **Effort Estimate:** Depends on the framework you choose to host your application. If you choose Katal Build and Deploy, it will take **< 1 week** to set up the infrastructure.   
We can’t provide effort estimates for other frameworks.
* Create a new Mons application, following the Mons onboarding guide [wiki: Mons / Onboarding / Site]. Refer to the images below for references.  
**Effort estimate:** < 1 day
_**Fig 1:** Create a Mons Application Form_
[image: Screenshot 2024-06-05 at 2.39.33 PM.png][image: Screenshot 2024-06-05 at 2.40.05 PM.png]_**Fig 2:** Example: The Launch Acceleration [internal link removed: monster.mons] Mons Application_
* Create specific configurations for frontend and backend stacks. These configs would dictate how traffic to your route(s) will be redirected to the corresponding stacks.  
Here’s the Mons documentation [wiki: Mons / Monster] on creating new configurations. Refer to the image below for reference.  
**Effort estimate:** < 1 day
[image: Screenshot 2024-06-05 at 2.43.24 PM.png]_**Fig 3:** Example: The LaunchAccelerationFrontendConfig [internal link removed: monster.mons] Mons configuration_
* Once the configurations have been created, register a new route for your application under the `digitalCentral` site. A route is the mapping between the path and configuration.
 * For front end assets, follow this pattern for your route: `/{launch/apps}/{your-new-app}`. Refer to **_Fig 2_** above to see the Launch Acceleration application’s route within `digitalCentral`, as an example.  
While registering the route, you should enable **authorization using Bindle Locks**. This will enable us to restrict access to the application’s route using Bindle Locks while it is being built, thereby ensuring that users can’t see incomplete experiences in production. _\(Refer to our feature gating guidance  [Quip doc GUzbAzfruj42: Feature Gating in Digital Central Work in Progress]for more information.\)_  
**Effort estimate:** < 1 day
 * For backend APIs, follow this pattern for your route: `/api/{launch/apps}/{your-new-app}`. This would help us maintain a consistent pattern for tenant applications, making Digital Central easy to maintain.  
Note that the route configured in Mons should be identical to the HTTP path URI for your REST APIs. For example, refer to the Launch Acceleration backend APIs:
  * Mons route configured [internal link removed: monster.mons]: `/api/{launch/apps}/{your-new-app}`
  * Mons backend config [internal link removed: monster.mons]
  * REST API paths: [\[1\]][21], [\[2\]][22], [\[3\]][23]
 * For permissions:
  * Use IAM roles to grant Mons permissions to access asset buckets and API Gateway endpoints.
  * You can also use CloudAuth for backend Coral services.
* Implement your frontend application by leveraging the common Digital Central components [package DigitalCentralAppCoreComponents] and Meridian [internal link removed: meridian] UI assets.  
**Effort estimate:** Up to you :)
* Test your changes by hitting your route within Digital Central. If everything works as expected, you should see your assets being rendered. Sample URLs:
 * **Beta:**[Digital Central beta page /features/your-app-name]
 * **Prod:**[Digital Central prod page /features/your-new-app]
### Registering the application with Digital Central
Once you’ve set up your application’s frontend stacks, you can register it with Digital Central using our onboarding console [Digital Central prod page /onboard].
[image: Screenshot 2025-06-12 at 11.18.13 AM.png]_**Fig 4:** The Digital Central onboarding console - list of registered applications_
Go to the console and click on “Register Application”. On the registration form, select the “type of application” to be “Native Application”. Enter the application name and other self-explanatory fields. The application name is important, and should be case sensitive. _\(We will circle back to it in the following section.\)_
​
The UI application details you provide will be used to dynamically render the ingress for your application on the Digital Central nav bar, and the (soon to be released) updated Home Page. No additional effort would be required to implement an ingress to your application from the home page, and make it discoverable.
​
Subsequently, you would see a section specific to “Native Applications” called “Application Links and Metadata”. In this section, provide the route to your application that you’ve registered in Mons, and the weblab you will be using to gate your application.
You also have an option to provide details specific to access control. _\(More on this in the following section.\)_
​
We also have a section for you to document all the use cases that your application supports, along with the corresponding sub-route. This information will be ingested into our knowledge base, and once _Parker - Digital Central’s virtual assistant - _is launched later this year, it will be able to route users to specific locations within your application based on the information you provide.
[image: Screenshot 2025-06-12 at 11.18.44 AM.png]_**Fig 5:** Application registration form_
​
[image: Screenshot 2025-06-16 at 11.37.59 AM.png]_**Fig 6:** Application links, metadata, and use case sections_
​
Finally, you have a section to provide documentation around your application. Here, you can provide wikis relevant to your application, which will be ingested into _Parker’s_ knowledge base as well. This will form the basis for _Parker’s _responses to queries users have about your application.
[image: Screenshot 2025-06-12 at 11.44.56 AM.png]_**Fig 7:** Application documentation section_
​
At this point, you’re ready to submit and register your application with DC.
​
> **Note:**
> As of June 2025, we haven’t yet implemented a mechanism to sync Prod data to Beta, for the applications that have onboarded to Prod. So once you’ve registered your application, ping our oncall and we’ll copy the data over to Beta to unblock development work.### Enabling tenant-level access control
Digital Central supports tenant-level access control for applications using a solution built on top of BRASS, that will let teams manage permissions to their applications using a bindle. If you want to enable this for your application, i.e. if you want to control which users can view your application, you need to follow these steps:
* In the onboarding SIM [SIM create] you cut us, provide the exact application name (case sensitive) and the levels of permissions you want to have for your application. Using this information, we will create a resource type for your application in B4A, and configure the various operations you want to support.  
To give you an example, let’s continue using the “Dochub” example from above. For this application, we wanted a simple “Can View” permission that a user must have to access launch documents. So we created a “Dochub” resource type with a single operation.
* We will create this resource type to have the same name as your application. So ensure consistency when you register the application.
_**Fig 8:** Resource types in B4A, used to represent Digital Central tenant applications_
[image: Screenshot 2025-06-12 at 12.14.49 PM.png]* Circling back to the “Application Links and Metadata” section. Once the resource type has been created by us, you can select the “does your application require access control” toggle, and provide the conditional inputs: Beta Bindle ID, Prod Bindle ID, and the list of operations that have been configured in B4A (comma-separated).
[image: Screenshot 2025-06-16 at 11.38.38 AM.png]**_Fig 9:_**_ Application links and metadata section with access control details_
* Once you submit this information, our API will create “resources” in those bindles by calling BRASS. Once the resources have been created, you can grant permissions to users via your bindle.
[image: Screenshot 2025-06-12 at 12.57.02 PM.png][image: Screenshot 2025-06-12 at 12.58.27 PM.png]**_Fig 10 and 11:_**_ Example: Managing permissions for “Dochub” using a bindle_
* These permissions then form the basis for UI state management on Digital Central. When you land on DC, we make calls to our access control APIs, and store the response in the form of cookies. You can leverage the `DigitalCentralAppLayout` [package DigitalCentralAppCoreComponents, file src/components/layout/digital-central-app-layout/digital-central-app-layout.tsx]**\(recommended\) **or `CookieBasedAccessLayout` [package LaunchAccelerationApplicationWebsite, file src/components/documents/LaunchDocumentsPage.tsx L117-L127] component, available in `DigitalCentralAppCoreComponents [package DigitalCentralAppCoreComponents]` package, to wrap your application. If the required operation is not present for a given user, we will render the soft-landing CX. If they have access, your application will be rendered.
* Refer to this example [package LaunchAccelerationApplicationWebsite, file src/components/App.tsx L50,L68,L84,L124,L116] which uses `DigitalCentralAppLayout` for permission state management at the application route level.
* If your application requires component level state management, such as disabling a button when a user doesn’t have _Can edit_ permissions, you can utilize `useDigitalCentralCookieContext [package DigitalCentralAppCoreComponents, file src/utils/cookies/provider.tsx L106]` hook for evaluating business level and tenant level permissions.
[image: Screenshot 2025-06-12 at 1.05.40 PM.png]**_Fig 12:_**_ Soft-landing CX for users who don’t have access to a tenant application_
​
**Protecting your backend APIs \(server-side authorization\)**
​
The steps above control what the **UI** renders. They do not stop a caller from invoking your backend APIs directly. To enforce the same Digital Central permissions on your backend, bind your browser-facing API Gateway operations to `DigitalCentralConsoleAuthorizer`, the Lambda authorizer owned by Digital Central. It verifies the DC-signed cookies (`dc-bops-token` / `dc-uops-token`), reads the target business from a header or query parameter, and allows or denies the request before your service runs. Launch Acceleration has enforced it in prod since September 2026.
​
Follow Digital Central: Backend Authorization for Tenant APIs [Chorus doc kVxsIIksCELR]. It covers:
* The decisions to make first (which operations, business vs tenant permissions, how each request names its business, rollout gate).
* Changes in your own packages: API Gateway authorizer declaration, header/query identifiers, Mons route and forwarded headers, frontend error handling.
* Changes in the authorizer packages: registering your tenant's operations and allowing your API Gateway to invoke the authorizer. Your team makes these changes; the Digital Central team reviews and approves the CRs.
* A per-stage verification checklist.
Every step links to Launch Acceleration's implementation as an example.
## Ownership Model
#### [💬](#comment-3)Platform Team \(i.e. Digital Central\) Ownership
We own the following resources/components:
* **The Digital Central home page.** If you as tenants want to add components to the Digital Central home page, cut us a SIM. [SIM create] We will evaluate the requirements and propose solutions on a case-by-case basis, as we continue to enhance the home page.  
In some cases, those components might need to be federated. Some information on how we can achieve this has been provided [Quip doc isIkAotX8iBQ], **but component-level federation is not yet supported.** Detailed instructions and guidelines on component/module federation within Digital Central will be provided later, once we prioritize it.
* **[💬](#comment-4)Navigation - header and footer.** Tenant applications SHOULD NOT have their own header, navigation bar, or footer. If you need to add any new feature related to navigation, reach out to our PM - @heshamid - and/or cut us a SIM. [SIM create]
* Documentation, and page templates that teams can use to generate them. _\(Coming soon\)_
* Access control APIs, and the corresponding permissions shared with tenant applications.
* Common Digital Central components, [package DigitalCentralAppCoreComponents] built on top of Meridian.
#### Tenant Ownership
The resources that the tenants would own are:
* Packages containing the React components.
* Backend APIs, if any.
* CDK generated pipelines for both frontend resources and backend APIs.
* CDK generated resources, i.e. S3 buckets, CDN, CFN stack etc.
* A new Mons application, mapped to their Bindle.
Tenants would also be operationally responsible for their federated applications. In addition to the backend CloudWatch/Carnaval monitors they create, they would need to create Carnaval monitors for the Mons application. Mons provides some metrics out-of-the-box for every tenant. These metrics can be site-level, application-level or configuration-level. For more information, refer to the Mons metrics documentation. [wiki: Mons / Onboarding / User_Guide / Metrics]  
  
Tenants need to create monitors for application-level metrics, which can be filtered based on the application name (i.e. `methodName` in iGraph):

```
// Beta  
servicename=$MonsControlPlane$ dataset=$Test:Prod$ marketplace=$NA-Beta$   
schemaname=Service methodname=$YourApplicationName$   
metric=(($Mons OR .Fault$ OR .Time$ OR .Error$))  
  
// Prod  
servicename=$MonsControlPlane$ dataset=$Prod$ marketplace=$NA-Prod$   
schemaname=Service methodname=$YourApplicationName$   
metric=(($Mons OR .Fault$ OR .Time$ OR .Error$))
```
At the very least, tenants should follow Mons’ guidance on alarming:
> You should be alarming on
> `Backend.Faults`
> at a sev-2 level. This will include timeouts and connection issues to your backend application as well as 5xx errors the backend application returns. If you only alarm on fatals from within the backend stack, you would not be alarming on full customer impact caused by your page.## Launching New Tenant Applications
Please refer to our feature gating guidelines on launching new features or tenant applications, leveraging Weblabs: Feature Gating in Digital Central \(Work in Progress\) [Quip doc GUzbAzfruj42]  
  
_\(More information to be added\)_
## Appendix
### Contact Us
* Digital Central Onboarding Request SIM Template [SIM create]
* Slack Channel: __[_#digital-central-interest_](https://amazon.enterprise.slack.com/archives/C078FUST04F)
* ClientX Office Hour [internal link removed: prod.office-hour-scheduler.tools]
### Documentation
* Digital Central: Tenets for Federated Development \(Work in Progress\) [Quip doc xsClAQoLZfuw]
* Digital Central: UI Architecture and Federation [Quip doc isIkAotX8iBQ]
* Digital Central: How is it Built? \(Work in Progress\) [Quip doc ICnFAvwASHEZ]
* Feature Gating in Digital Central \(Work in Progress\) [Quip doc GUzbAzfruj42]
* Mons Onboarding Guide [wiki: Mons / Onboarding / Site]
* Mons Metrics [wiki: Mons / Onboarding / User_Guide / Metrics]
* Digital Central: Backend Authorization for Tenant APIs [Chorus doc kVxsIIksCELR]
### Digital Central Resources
* Bindle: DigitalCentralApplication [bindles page]
* Domain registed on SuperNova [internal link removed: supernova]: `[Digital Central digital-central page /]`
* Digital Central Mons site:[internal link removed: monster.mons]
* Applications:
 * Digital Central Home Mons Application:[internal link removed: monster.mons]
 * Launch Acceleration Mons Application:[internal link removed: monster.mons]
* Digital Central Routes [internal link removed: monster.mons]
* Digital Central UI core components: DigitalCentralAppCoreComponents [package DigitalCentralAppCoreComponents]
---
**NOTE:** This document has been exported to wiki. Please do not edit this file any longer. Make edits to the wiki directly, as Quip might just go away entirely at some point.
​
_--wiki-sync: "__DigitalAcceleration/ClientX/DigitalCentral/Onboarding_ [wiki: DigitalAcceleration / ClientX / DigitalCentral / Onboarding]_"--_
​


## Comments

### Comment Thread 1 {#comment-1}

> digitalCentral

Prashant Brahme: Do we need a child application owner's group for this?

Nitish Sekar: I didn't think so. Tenants would own their own applications and configs on Mons, mapped to their bindle. They would only require permissions to register a route to their application on digitalCentral, for which temporary access to our bindle should suffice.

Prashant Brahme: Hmm, I was thinking temporary access can be managed better with a single TEAM or a posix group. What are your thoughts?

Nitish Sekar: Ya I'm okay with creating a new Team for it. I don't feel too strongly either way.

### Comment Thread 2 {#comment-2}

> Onboarding Steps

Bhubaneswar Bisi: Can we add a tentative estimate on the onboarding step with an assumption of the state of application.

Prashant Brahme: To begin with can we add examples for each step? Launch acceleration would be perfect as we already have it

Would really help someone what the end state of that step would look like if they have never worked on Mons

Nitish Sekar: Sure, I can add some images to the doc

### Comment Thread 3 {#comment-3}

> Platform Team (i.e. Digital Central) Ownership

Aditi Karkhanis: I am wondering if this ownerships should be at the start clearly defining what needs to be followed by the clients ?

### Comment Thread 4 {#comment-4}

> Navigation - header and footer

Prashant Brahme: Should we add a `Coming Soon` for the common core components that can be reused across too?

Nitish Sekar: Highlighted above, but I'll add it here too.

Aditi Karkhanis: https://quip.com/KMd9EAYFiL0: Shouold we update this part now ?

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | isIkAotX8iBQ |
| Quip doc | xsClAQoLZfuw |
| Quip doc | cCauAbWjmcGl |
| Quip doc | GUzbAzfruj42 |
| Quip doc | ICnFAvwASHEZ |
| Chorus doc | kVxsIIksCELR |
| Package | LaunchAccelerationDataManagementServiceModel |
| Package | DigitalCentralAppCoreComponents |
| Package | LaunchAccelerationApplicationWebsite |
| Wiki page | Mons/Onboarding/Site |
| Wiki page | Mons/Monster/ |
| Wiki page | Mons/Onboarding/User_Guide/Metrics/ |
| Wiki page | DigitalAcceleration/ClientX/DigitalCentral/Onboarding |
| SIM | create |
