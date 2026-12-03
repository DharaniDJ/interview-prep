# Digital Central and DAIS: Framework Analysis

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 00UGAPIaaEmw |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 5662 |
| Depth | 1 |
| Found from | isIkAotX8iBQ |

## Outline

- Overview
- Glossary
- Assumptions
- Requirements
  - Architecture
  - Functional Capabilities
  - UX Requirements/Mocks
- Candidate Frameworks
  - DAIS
  - Katal + Mons + Federation One
  - Comparison
- Recommendation
- Open Questions/Hotly Debated Topics
- Appendix
  - Appendix 1: References
  - Appendix 2: Frameworks Explored
  - Appendix 3: Application Federation via Mons - Example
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

## Content

## Overview
**_What is Digital Central?_**
Digital Central is intended to be a comprehensive portal that enables Digital Acceleration’s (DA) clients to launch and grow their digital products across the full e-commerce lifecycle in a self-service manner. The portal will enable discovery, and adoption of DA features through federated user interfaces, APIs, and plugins. To learn more about why this is important, refer to the Digital Central PRFAQ [internal link removed: share].
​
**_What is DAIS?_**
DAIS [Quip doc Vt7oAkaHoDll] - Digital Acceleration’s Application Integration System - is a new federated architecture framework that acts as the foundation for Digital Central. It aims to address the pitfalls of common federated architecture frameworks, and problems related to product proliferation within DA. As things stand, the Digital Central technical strategy seem so be tightly coupled with DAIS: Digital Central Portal Technical Strategy [Quip doc kaWEAeuN7l4P]
​
**_What problems does DAIS aim to solve?_**
As documented in the aforementioned tech strategy, Digital Central and DAIS aim to solve the following problems within DA:
* **Customers don't trust DA with their full eCommerce product lifecycle.** Current a[💬](#comment-1)doption statistics for 30 of DA’s biggest customers show that clients have opted to use their own solutions rather than DA provided ones in nearly 50% of use cases.
* **The CX status quo is expensive.** 10-20% of effort spent by teams is towards maintenance.
* **The current CX landscape is unmaintainable.** Applications are being built within DA in a monolithic manner.
From a technical point of view, the common problems encountered with micro front-end frameworks that DAIS wants to address have been documented in DAIS and The Problems of Micro Architecture [Quip doc Wo0nAmQaaz5P].
​
**_What previous analysis was performed vis-a-vis UI architecture?_**
In August ’23, a deep-dive was conducted on the potential UI architecture of Digital Central, and the various front-end frameworks that could be leveraged to implement it: Digital Central UI Architecture [Quip doc U271ABIEVclF].
Although the recommendation [Quip doc U271ABIEVclF: Digital Central UI Architecture] at the time was to leverage **Katal + Mons + Federation One** as the frameworks of choice, a [💬](#comment-2)decision was eventually made to leverage **DAIS**.
​
[💬](#comment-3)**_Why is this analysis required?_**
Although DAIS has its advantages over other frameworks (as has been documented [Quip doc U271ABIEVclF: Digital Central UI Architecture], and will be examined again below), it doesn’t address all the problems it calls out. For instance, one of the main problems Digital Central and DAIS as a framework aim to address is the amount of effort teams spend towards maintenance (10-20%). [💬](#comment-4)But it has come to light that we will not have any operational support for it moving forward. This would mean that the entire operational burden would be on the teams hosting their features on Digital Central. [💬](#comment-5)Such a situation would be untenable.
​
The purpose of this document is:
* To revisit the benefits of leveraging DAIS as the foundational framework for Launch Acceleration hosted on Digital Central
* To evaluate alternative UI frameworks and check how they hold up against DAIS and the latest functional requirements for Launch Acceleration and Digital Central.
## Glossary
* **DA**: Digital Acceleration
* **DAIS** [Quip doc Vt7oAkaHoDll]: Digital Acceleration’s Application Integration System - A framework for micro frontend applications.
* **Harmony**: Website hosting framework used to create internal tools.
* **Katal:** Framework to create and deploy React applications, initially created for Seller Central applications.
* **Mons:** Internal UI federation framework, initially built for Seller Central applications.
## Assumptions
For the purpose of this document, the following assumptions are being made:
* Digital Central will leverage client-side rendering.
* Digital Central will leverage Meridian to render the UI components.
## Requirements
### Architecture
Digital Central - and Launch Acceleration, by extension - will have a micro front-end architecture enabling federated development. Based on the most recent UX mocks, we can envisage Digital Central leveraging two levels of federation:
* **Application level federation:** Digital Central can host several applications belonging to [💬](#comment-6)different domains, where each application can be a micro front-end. For instance, Launch Acceleration is a federated application within Digital Central that provides features to launch digital products.
* **Component level federation:** Each application can contain several child components, each rendering a customized view to the user based on the context passed to it by the parent component/application. Each component can be federated, with explicit contracts. For example, the BRD creation form and launch dashboard can be individual components, which can be broken down further.
**[💬](#comment-7)Update: **Based on discussion with the team, we will focus more on application level federation while evaluating frameworks. Although leveraging frameworks with support for component level federation would let us build more advanced architectures, it might be over-engineering in case of[💬](#comment-8) Launch Acceleration. As things stand, based on the current mocks for LA, we don’t envisage other applications on Digital Central leveraging UI components built for LA, and advanced features such as event-based communication between components might not be required. Having said this, we will get PM feedback on this assumption.
​
For more information on federated development in Amazon, refer to the documentation on Federated Development Principles [wiki: CEH / Federated_Development].
### Functional Capabilities
The functional requirements for Digital Central, along with the user stories they support, have been documented in this quip: Digital Central Portal’s Functional Capabilities V2 [Quip doc Guq1AZilNeP1]
In this document though, we will focus on the requirements relevant to the [💬](#comment-9)analysis of UI frameworks.
​
**[💬](#comment-10)Functional Requirements:**
* Handle authentication and authorization via Midway.
* Support access control and permissions for DA feature[💬](#comment-11)s via Bindles.
* [💬](#comment-12)Support federated development.
 * (Nice to have) Dynamic component discoverability
 * (Nice to have) Event based communication between federated components
* Support logging and metrics.
* (Nice to have) Be technology agnostic.
**Non-functional Requirements:**
* Active operational support.
* Minimal infrastructure cost.
* Easy-to-moderate learning curve.
* Tools to improve dev experience.
* (Nice to have) Support for custom domains.
### UX Requirements/Mocks
As of March 19th, the UX mocks for Launch Acceleration haven’t been finalized. But the draft mocks can be found at [this Figma link](https://www.figma.com/file/r3hWYNite1MAXnCzsl0GAZ/Launch-Acceleration-UX?type=design&node-id=1364-9882&mode=design&t=0I4DjrxpEGunpiBu-0).
## Candidate Frameworks
In this section, I’ve detailed the benefits and features provided by the most relevant frameworks for Digital Central/Launch Acceleration, followed by a comparison of all the frameworks explored.
A summary of all frameworks considered can be found in Appendix 2: Candidate Frameworks [Quip doc 00UGAPIaaEmw]
### DAIS
As mentioned above, DAIS is a new federated architecture framework that acts as the foundation for Digital Central. It was created to address the problem of product proliferation within the DA domain, and some of the common pitfalls of micro front-end architecture [Quip doc Wo0nAmQaaz5P]. To do so, DAIS was designed to provide the following benefits:
* A package hosting service (PHS), that removes the burden of hosting resources from the onboarding teams. The PHS enables teams to publish their packages to the relevant S3 buckets, and then exposes the package catalog to the application hosts via CloudFront.
* Dynamic component discoverability during runtime.
* Event-based communication between components, instead of direct coupling.
* A side-loader component, that allows client-specific overrides for where components are loaded from. This helps with development and testing.
* A Browser CLI that contains additional developer and testing tools.
* CDK constructs to help with development and deployment.
* BuilderHub create templates to get started with development quickly.
* ... and several additional features.
But DAIS has the following drawbacks:
* There is a bit of a learning curve involved, as DAIS introduces several new concepts (such as contributions, contribution points, contribution keys etc) and components unique to its architecture (such as the DAIS Engine, Shell etc). This in itself wouldn’t be a drawback. But the fact that DAIS documentation is a work in progress makes it so: Diving Deeper: DAIS - Overview [Quip doc Vt7oAkaHoDll]. We’d need continuous support from a dedicated DAIS team to ramp up quickly and meet our timelines.
* Also, without a dedicated DAIS team, some of the assumptions made in the DAIS technical strategy would remain “good intentions” that can’t be enforced:
 * Onboarding teams would not receive the required operational support, and the objective of improving the “CX status quo” (10-20% of effort spent towards maintenance) can’t be achieved.
 * One of the main problems DAIS aims to address is product/component proliferation. But, a framework that encourages component level federation, with loose coupling between components, could lead to a situation where teams within DA publish more and more components to the catalog, as DAIS adoption increases. As a result, there could be several instances where teams publish components with overlapping features. DAIS’ recommendation is to provide “ongoing oversight” of the catalog, and provide training (via opt-in design reviews, documentation and office hours) to onboarding teams on having a “mosaic mentality” while building applications. Such a solution can’t be easily enforced at scale, and would require a dedicated team. Otherwise, we would end up in a state where product/component proliferation remains a problem for the DA domain. (**Note:** This problem wouldn’t be specific to LA, but Digital Central as a whole)
### Katal + Mons + Federation One
Amongst the various alternate frameworks  [Quip doc 00UGAPIaaEmw]available to create internal web applications, **Katal** is often recommended as the ideal choice. The Katal Product Suite (KPS) is a collection of tools - initially built for Seller Central - that can be used to build internal web applications quickly. It comes with the following benefits:
* Extensive documentation and a large knowledge base, by virtue of being the foundational framework for Seller Central.
* Well supported operationally.
* Supports authentication via Midway, access control, metrics, logging, and weblab triggers out of the box.
* Supports customer domains.
* Provides BuilderHub Create templates.
The drawback with using Katal alone is that it doesn’t provide support for federation, which is a functional requirement for Digital Central and Launch Acceleration. But this can be addressed by using Katal in conjunction with Mons [Quip doc 00UGAPIaaEmw].
​
**Mons** provides application level federation, by linking together independent applications within the same domain, each mapped to a different route. It is technology agnostic, has operational support, and has no significant learning curve. Katal provides BuilderHub templates  [internal link removed: katal]to create new applications hosted behind Mons.   
The only drawback for Mons is that it doesn’t support component level federation. But as mentioned above, component level federation might not be required for Launch Acceleration.
​
If we were to implement component level federation, we’d need to leverage one more UI framework - Federation One (F1). It is a component federation framework built on top of Webpack, that was created for Marathon 1x1/Seller Central. But, there are some drawbacks and ambiguities  [Quip doc 00UGAPIaaEmw: Digital Central and DAIS Framework Analysis]to leveraging this framework.
### Comparison
|​|​|Hosting + Federation Framework|​|Hosting Framework|​|Federation Framework|​|​|​|​|
|---|---|---|---|---|---|---|---|---|---|---|
|​|​|DAIS|Harmony|Katal|Vanilla NAWS|Mons|Webpack Module Federation|Federation One|Single SPA|Comment|
|Framework Category|​|Hosting + Federation|Hosting + Federation|Hosting|Hosting|Federation  
  
(Reverse-Proxy)|Federation|Federation|Federation|​|
|Authentication|​|Midway|Midway|Midway|Midway|Midway|N/A|N/A|N/A|​|
|Access Control|​|Via Bindles|Via Bindles|Via Bindles [internal link removed: sage]|Via Bindles|Via Bindles|N/A|N/A|N/A|​|
|Support UI Federation|​|Yes|Yes. Via Harmony Actions|No. Requires additional federation framework|No. Requires additional federation framework|Yes|Yes|Yes|Yes|​|
|​|Application level federation|Supported|Supported|N/A|N/A|Supported|N/A|N/A|Yes|​|
|​|Component level federation|Supported|Supported|N/A|N/A|Not Supported|Supported|Supported|Yes|​|
|​|Component Discoverability|Supported|Not Supported|N/A|N/A|Not Supported|Not Supported|Supported|Not Supported|​|
|​|Event-based Communication between Components|Supported|Supported|N/A|N/A|N/A|Not Supported out-of-box|Supported, but requires boilerplate.|Not Supported?|​|
|​|Integration with Additional Federation Frameworks|Not Required|Not Required|Required|Required|Required for Component Federation|Not Required|Not Required|N/A|​|
|​|UI Framework Agnostic|Yes|Yes [internal link removed: console.harmony]|Not entirely. [internal link removed: katal]  
  
Supports Angular, React and Vanilla JS|Yes|Yes|Yes|No?  
  
Supports React|Yes|​|
|Metrics|​|CloudWatch (and other destinations)|CloudWatch and PMET|CloudWatch and PMET|Not available out-of-box|CSM and PMET|N/A|N/A|N/A|​|
|Logging|​|CloudWatch (and other destinations)|CloudWatch|CloudWatch|Not available out-of-box|RTLA|N/A|N/A|N/A|​|
|Infrastructure and Operation|​|​|​|​|​|​|​|​|​|​|
|​|Infrastructure Ownership|DAIS  
  
(But uncertain)|Harmony|Owned by onboarding team|Owned by onboarding team|Owned by onboarding team.  
  
(No infra. Mons is a reverse proxy)|Owned by onboarding team|Owned by onboarding team|Owned by onboarding team|​|
|​|CI / CD Support|Pipelines|AWS CodePipeline|Pipelines|Pipelines|N/A|Pipelines + Manifest Lambda|Pipelines + Manifest Lambda|Effort Required to integrate with existing CI/CD|​|
|​|Infrastructure Cost|None|None|Low|Low|N/A|Low|Low|Low|​|
|​|Active Operational Support|No|Yes [internal link removed: cti]|Yes [internal link removed: katal]|No|Yes [wiki: Mons / team / contact]|No. External, open-source|Yes [internal link removed: oncall.corp]|No. External, open-source|​|
|​|Supporting team size|1 member|18 members|12 members|N/A|10 members|N/A|15 members|N/A|​|
|​|Roadmap|Present [Quip doc a5JDAal1TCFG], but uncertain|Present [internal link removed: console.harmony]|Present [internal link removed: katal]|N/A|Present [wiki: Mons / RoadMap], but not active|N/A|No documentation on Roadmap [wiki: SPSX / BUILT / SPIL]|N/A|​|
|Learning Curve|​|High|Low|Low|Low|Low|Medium|Medium|High|​|
|Developer Tools|​|​|​|​|​|​|​|​|​|​|
|​|Side-loading|Supported|Not Supported|N/A|N/A|Supported [wiki: Mons / Onboarding / Testing_Guide]|Supported, when hosted behind Mons|Supported, when hosted behind Mons|Supported|​|
|Custom Domains Supported|​|Supported|Not Supported|Supported|Supported|N/A|N/A|N/A|N/A|​|

## Recommendation
DAIS is a comprehensive framework with an elaborate technical strategy, that addresses all of the functional requirements for Digital Central and Launch Acceleration. With the right level of investment and a dedicated team to own/maintain the framework, it could become a viable framework for Digital Central. But given that we might not have a dedicated DAIS team to provide operational support [💬](#comment-13)and guidance to onboarding teams, and the evolving nature of the documentation around using DAIS, we might be better served leveraging a framework that is established, with a significant knowledge and user base, that has been used to build federated applications within Amazon.
​
With this in mind, while a decision is being made on whether to proceed with DAIS as the framework of choice for Digital Central, our recommendation would be as follows:
* Leverage **Katal Product Suite \(KPS\)** to build the application for Launch Acceleration. The work that has already been done to implement LaunchAccelerationConsole [code browser page] would not be throwaway, because:
 * As mentioned above, Meridian is going to be the UI framework of choice.
 * The current implementation hasn’t leveraged any of the core DAIS components yet. So the lift-and-shift should be simple enough.
* Leverage **Mons** to configure the domain for [💬](#comment-14)Digital Central, and the routes to individual applications within DC. The effort to set up the application in Mons will be pretty low [💬](#comment-15)and it won’t be a one-way door decision.
If a decision is made to not proceed with DAIS, **Katal + Mons** can be leveraged for Digital Central as a whole, similar to how it has been used for Seller Central and Vendor Central.
​
[💬](#comment-16)The overall effort to create the **Katal + Mons** application should be 2-3 dev weeks max.
## Open Questions/Hotly Debated Topics
* [💬](#comment-17)How many applications do we foresee onboarding to Digital Central eventually?
* Do we foresee us implementing component level federation? Theoretically we could, but I want to discuss this with folks who have worked on the Digital Central front-end.
* Given that Federation One was built for Marathon 1x1/Seller Central, would it be a good fit for us to build a non-seller application?
## Appendix
### Appendix 1: References
* Digital Central Documentation
 * Digital Central PRFAQ [internal link removed: share]
 * Digital Central Functional Requirements [Quip doc Guq1AZilNeP1: Digital Central Portals Functional Capabilities V2]
 * Digital Central UI Architecture [Quip doc U271ABIEVclF]
 * Digital Central Portal Technical Strategy [Quip doc kaWEAeuN7l4P] (WIP)
* DAIS Documentation
 * DAIS - Overview [Quip doc Vt7oAkaHoDll]
 * DAIS and The Problems of Micro Architecture [Quip doc Wo0nAmQaaz5P]
 * DAIS - Terminology [Quip doc uDKtAj6HWqJq]
 * DAIS Roadmap [Quip doc a5JDAal1TCFG]
* Generic documentation:
 * [Micro Front-end](https://micro-frontends.org/) Architecture
 * Federated Development Principles [wiki: CEH / Federated_Development]
### Appendix 2: Frameworks Explored
We’ve evaluated the following frameworks that support website hosting and UI federation capabilities. This section contains a summary of each framework along with their limitations, links to documentation, and previous evaluations.
#### Harmony
Harmony is a hosted platform built specifically for internal tools. It comes with several out-of-the-box benefits, such as authentication, authorization, elaborate documentation, CLI, metrics and logging. Developers can create single page applications in a matter of minutes, and have flexibility when it comes to development as Harmony is framework agnostic.
​
Federation is supported via Harmony Actions [internal link removed: console.harmony].
​
**Drawbacks**
* Doesn’t provide custom domains. All apps must live at`[internal link removed: console.harmony]`.
* Harmony nav-bars will be displayed on all Harmony apps. We need an exception from their team to remove them.
* Committing to Harmony is a one-way door. We can’t migrate our components to an alternate framework later on.   
Also, we can’t move existing applications built on different frameworks to Harmony as federated applications.
* Harmony Actions leverage IFrames, which are resource intensive. Depending on the complexity of the Launch Acceleration console, we might need to render several components on the same page. Since IFrames spin up a completely separate window context in the browser instead of just a new execution scope, they might not be a good fit.
**Previous deep-dive: **5.1.1 Harmony: Digital Central UI Architecture [Quip doc U271ABIEVclF]
**Documentation: **[internal link removed: console.harmony]
​
#### Vanilla NAWS
Single page applications (SPAs) can be deployed using internal tools - such as Pipelines, Bindles, authorization via Midway etc - and AWS services, as shown in this BuilderHub documentation [internal link removed: builderhub.corp].
​
**Drawbacks:**
* Application teams would end up owning all the infrastructure.
* Very few features are available out of the box. Quite a bit of effort and boilerplate would be required to set up metrics, logging, weblab support etc.
* Doesn’t support federation out of the box. Need to leverage another framework on top of this.
​
#### Katal Product Suite \(KPS\)
The Katal Product Suite (KPS) is a unified toolset that helps you design, develop and build front-end web experiences quickly, reliably and efficiently. It is the default application solution for Seller Central. It is actively developed and maintained, so it’d be a good option for teams that require strong guidance.
​
Katal provides BuilderHub templates  [internal link removed: katal]to create new applications hosted behind Mons or Midway.
​
Katal also has the added benefit of Katal Design System [internal link removed: katal] (previously called Flo), which can be used in place of Meridian, if we were so inclined.
​
**Drawbacks:**
* KPS only provides us the tools required, but we would need to own all the infrastructure.
* Doesn’t provide federation out-of-the-box. Not a drawback as such; we would just need to leverage another framework on top of Katal (such as Mons).
* Can’t use Allegiance-onboarded AWS accounts to host Katal applications. All Katal applications come bundled with Katal Logger. An automated scanner auto-cuts SEV-2 tickets when Katal Logger is hosted with Allegiance.
* It’s not as framework agnostic as DAIS or Harmony, but that’s not necessarily a drawback if we prefer developing using React.
**Previous deep-dive:**5.1.2 Katal: Digital Central UI Architecture [Quip doc U271ABIEVclF]
**Documentation:**[internal link removed: katal]
​
#### Horizonte
Horizonte is a rendering platform that extends Spring Web MVC to add Amazon-specific features. It is the foundation for several tier-1 and tier-2 applications within Amazon. Horizonte can also be leveraged to implement micro front-end architectures, as illustrated by this example: Zaphod [internal link removed: console.harmony].
​
**Drawbacks:**
* Significant effort required to maintain Horizonte infrastructure.
* Horizonte is better suited for server-side rendering as opposed to client-side rendering, which is what Digital Central will be performing.
* Doesn’t provide application level federation out of the box. As recommended [wiki: Mons], we might need something like Mons on top of HZ anyway. In such a scenario, it might be better to build single page applications on light-weight frameworks such as Katal + Mons.
**Documentation:**[wiki: Horizonte]
​
#### Mons
Mons is a reverse proxy service that exists between the CDN and business applications. It supports application level federation by linking together independent pages, each mapped to a different route.
​
Monster [internal link removed: monster.mons] is a self-service GUI for configuring your site, applications, routes, and more without code deployments. Mons Navigation System allows you to easily create, update, and render your site’s Information Architecture.
​
Mons was initially built for Seller Central applications, but it can be used for use cases within DA as well. For instance, Digital Products Management Console \(DPMC\) [wiki: DigitalCatalog / Ingestion / DigitalProductManagementConsole / Artifacts / Federation] has leveraged Mons to implement federation.
​
**Drawbacks:**
* Application teams own the infrastructure, but this is a minor drawback.
* Only provides application level federation. Not a drawback as such; we would just need to leverage another framework on top of Mons (such as Federation One).
**Previous deep-dive:**5.2.3 Mons: Digital Central UI Architecture [Quip doc U271ABIEVclF]
**Documentation: **[wiki: Mons]
​
#### Webpack Module Federation
Webpack Module Federation is a feature built into Webpack 5 for exposing and consuming remote JavaScript modules. It enables dynamic loading of multiple versions of a module from multiple independent build systems. This allows for the creation of micro front-end style applications, where multiple systems can share code and be dynamically updated without having to rebuild the entire application. It also enables distributed teams and applications with different release cycles to share code without needing to wait for all systems to agree to and deploy a single shared version of a module.
​
**Drawbacks:**
* Knowledge of Webpack is a pre-requisite, and there is a bit of a learning curve.
* Remotely vended modules should be statically defined within the Webpack configuration during build time.
**Previous deep-dive:**5.2.4 Mons + Webpack module federation: Digital Central UI Architecture [Quip doc U271ABIEVclF]
**Documentation:**https://webpack.js.org/concepts/module-federation/
​
#### Federation One \(F1\)
A component federation framework created for Marathon 1x1/Seller Central.
​
Individual teams create their own remotely vended federated components, vended via CloudFront, and own the infrastructure to deploy the components to S3. These components are made discoverable by F1 via a manifest file or registry that contains the components’ locations. The manifest file is update by a lambda function that listens to deployment notifications.
​
**Drawbacks:**
* There is a bit of a learning curve involved, as F1 is built on top of Webpack.
* Since F1 was built specifically for Marathon 1x1/Seller Central, we would need to reach out to their team to confirm how much effort would be required to leverage their framework for our non-Seller application. In Satish’s previous deep-dive [Quip doc U271ABIEVclF: Digital Central UI Architecture], it is mentioned that we might need to invest some effort to fork the F1 packages and pipelines. If this is the case, there would be additional effort required to maintain the infrastructure. **Needs further deep dive.**
* F1 has an extensive onboarding process, as documented [wiki: SPSX / BUILT / SPIL / FederationOne]. We need to look into whether such a process would work with our timelines.
* F1 does support communication between federated components, via a common pub-sub utility. But this requires providers to set up some boilerplate in order to publish events for consumers.
* Federation One might only support React, which isn’t necessarily a drawback.
**Documentation:**Federation One \(F1\) [Quip doc PpkHAkaPD04C], F1 Wiki [wiki: SPSX / BUILT / SPIL / FederationOne]
#### Single SPA
Single SPA is an open source micro front-end architecture framework, that supports the discovery of remotely vended federated components via a manifest file (similar to F1 above). It is popular because it lets developers create applications and components that are technology agnostic, i.e. you can have Angular, React, Vue.js, etc. applications working independently within the same domain.
​
**Drawbacks:**
* There is a bit of a learning curve involved, to understand Single SPA specific concepts and underlying tools.
* Since it’s open source, there won’t be any operational support.
* There will be some effort required to set up the infrastructure from scratch.
​
**Previous deep-dive: **5.2.2 Single SPA: Digital Central UI Architecture [Quip doc U271ABIEVclF]
**Documentation: **[****https://single-spa.js.org/](https://single-spa.js.org/)
#### AWS Web Toolkit
AWS Web Toolkit (AWT) is a set of front-end developer tools that can be used to deliver reusable experiences across different AWS consoles.
​
**Drawbacks:**
* Built specifically for the AWS Console.
* Can’t host internal applications, as the underlying packages would be publicly exposed.
* There is a bit of a learning curve.
* Effort-intensive launch requirements. All applications are required to complete AppSec review and ORR review.
**Documentation:**[wiki: AWS / DeveloperResources / Console / Widgets / Toolkit]
### Appendix 3: Application Federation via Mons - Example
Using Monster [internal link removed: monster.mons], we can create configurations for our federated application (i.e. Launch Acceleration) and site from which to route to the application (i.e. Digital Central).
​
To illustrate this, lets consider the example of Seller Central and Marathon:
* The Seller Central site configuration [internal link removed: monster.mons] contains the list of domains created for the site in various marketplaces, and some additional configurations.
* From the site config, you can check the list of routes configured [internal link removed: monster.mons] for Seller Central. These routes can be used for accessing the CDN for website assets, as well as backend services and components (such as Lambdas, KatalLogger for metrics etc).   
Several routes configured would be for the Marathon application [internal link removed: monster.mons].
* If you check the Marathon application on Mons [internal link removed: monster.mons], you’d see that a federated application can be routed to by multiple sites. In case of Marathon, it is routed to by both Seller Central and Vendor Central.
**How does this help with Digital Central and Launch Acceleration?**
* We can create an application configuration for Launch Acceleration (built using Katal) on Mons.
* We can create a site configuration for Digital Central, with the required domains.
* We can create the required routes to the Launch Acceleration application. We can also redirect to the existing Digital Central assets hosted by DAIS (the root route for example: `\\`) under the same domain, while a decision is made vis-a-vis the hosting framework for Digital Central as a whole.


## Comments

### Comment Thread 1 {#comment-1}

> doption statistics for 30 of DA’s biggest customers

Bhubaneswar Bisi: Do we have the list for this and the details of the problems.

Hesham Darwish: https://quip.com/NqGaA2v0Dvwj#temp:C:YVP594d68b5c18a4932876a48d3e

### Comment Thread 2 {#comment-2}

> decision was eventually made to leverage DAIS.

Shashank Agarwal: Curious if we have any datapoints from the above docs on why the diff between the decision and recommendation ?

Nitish Sekar: I couldn't find any documentation/data points on the eventual decision to leverage DAIS as opposed to the recommendation

### Comment Thread 3 {#comment-3}

> Why is this analysis required?

Phyllis Jin: curious: what is the current status of Digital Center and LA pages

### Comment Thread 4 {#comment-4}

> But it has come to light that we will not have any operational support for it moving forward

Prashant Brahme: Can you reference the source for this?

### Comment Thread 5 {#comment-5}

> Such a situation would be untenable.

Tim Barber: Would it? While centralized operational ownership is ideal, not having it in Digital Central only means that teams contribute operational ownership of shared resources. This is still better than each team independently maintaining their own infrastructure stack.

### Comment Thread 6 {#comment-6}

> different domains

Prashant Brahme: Can these be custom domains? I guess not

### Comment Thread 7 {#comment-7}

> Update

Shashank Agarwal: +1 on the mental model described here.

### Comment Thread 8 {#comment-8}

> Launch Acceleration

Hesham Darwish: We should be thinking of Digital Central as well not only Launch Acceleration tho

Prashant Brahme: +1. From the Digital Central perspective, component level federation is an important requirement. 

I already see you have analyzed how it can be achieved without DAIS, so it would be good to mention here that it's covered in your document.

Ramya Reguramalingam: +1

### Comment Thread 9 {#comment-9}

> analysis of UI frameworks.

Shashank Agarwal: I am assuming these requirements are from the perspective of LA, and not DA.
👍 1

### Comment Thread 10 {#comment-10}

> Functional Requirements:

Prashant Brahme: Are these requirements filtered to LA's needs?

Nitish Sekar: Yes, and relevant for the framework evaluation.

### Comment Thread 11 {#comment-11}

> s via Bindles.

Shashank Agarwal: Not sure if this is P0 and may be we evolve from here.

### Comment Thread 12 {#comment-12}

> Support federated development.

Prashant Brahme: I was expecting to see requirements around federated deployment and testing cycles.

Are these implicit under federated development?

Nitish Sekar: Yes these are implicit. 

With federated applications, it is assumed that their deployments would be independent of each other. And for testing, I've considered sideloading as a requirement.

### Comment Thread 13 {#comment-13}

> and guidance to onboarding teams

Prashant Brahme: and the evolving nature of the documentation around using DAIS
👍 1

### Comment Thread 14 {#comment-14}

> Digital Central

Prashant Brahme: Do you mean LA here?

Nitish Sekar: No I mean Digital Central.

Prashant Brahme: yeah, your explanation below clarifies this.

### Comment Thread 15 {#comment-15}

> and it won’t be a one-way door decision.

Prashant Brahme: Can you elaborate on this? Let's say we have a custom domain using Mons, can we in the future integrate it within DAIS?

With the assumption that Digital Central leverages DAIS^

Nitish Sekar: Mons will be like a layer on top of all the federated applications. Individual teams can choose which framework they want to leverage to host the application. 

Lets say we configure the domain [internal link removed: prod.digital-central] with Mons. Individual federated applications would simply be configured to routes within it. Each of these applications can use different frameworks, including DAIS. So we can have something like:

/features/launch-acceleration -> LA (hosted on Katal)

/features/home -> DC home page (hosted on DAIS)

and so on...

Prashant Brahme: Understood. Curious to know what's the alternative if the parent domain for digital central is hosted on DAIS. Does it currently support integration with non-DAIS hosted domains?

Nitish Sekar: Based on my understanding, we probably shouldn't have the parent domain hosted on DAIS. That's the whole point of Mons. Since that's currently (presumably) hosted on DAIS, we should have a conversation with the DC team once a final decision is made by leadership regarding the framework of choice.
👍 1

### Comment Thread 16 {#comment-16}

> The overall effort to create the Katal + Mons application should be 2-3 dev weeks max.

Prashant Brahme: And this doesn't change anything in our execution plan as I believe we already accounted for a similar timeline for onboarding to DAIS ?

Nitish Sekar: I wasn't aware of the effort/timeline allocated to onboarding to DAIS. But this effort can be parallelized with the the other tasks we'd be working on. And, the lift-and-shift for the front-end work already done should be minimal. So this shouldn't impact our execution plan too much.
👍 1

### Comment Thread 17 {#comment-17}

> How many applications do we foresee onboarding to Digital Central eventually?

Hesham Darwish: The vision is that DC is the single client interface for all DA

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | Vt7oAkaHoDll |
| Quip doc | kaWEAeuN7l4P |
| Quip doc | Wo0nAmQaaz5P |
| Quip doc | U271ABIEVclF |
| Quip doc | Guq1AZilNeP1 |
| Quip doc | a5JDAal1TCFG |
| Quip doc | uDKtAj6HWqJq |
| Quip doc | PpkHAkaPD04C |
| Wiki page | Horizonte |
| Wiki page | Mons |
| Wiki page | AWS/DeveloperResources/Console/Widgets/Toolkit |
| Wiki page | CEH/Federated_Development/ |
| Wiki page | Mons/team/contact/ |
| Wiki page | Mons/RoadMap/ |
| Wiki page | SPSX/BUILT/SPIL/ |
| Wiki page | Mons/Onboarding/Testing_Guide/ |
| Wiki page | Mons/ |
| Wiki page | DigitalCatalog/Ingestion/DigitalProductManagementConsole/Artifacts/Federation/ |
| Wiki page | SPSX/BUILT/SPIL/FederationOne/ |
| Figma file | r3hWYNite1MAXnCzsl0GAZ |
