# Digital Central MLP Tech Strategy

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 8OPuA5vmQjkR |
| Project | Federated KB (linked) |
| Words | 10240 |
| Depth | 2 |
| Found from | linked from KIlFAO45C6QP, Ub69AXYIF9hK |

## Outline

- Objective
- MLP Goals
- Features
  - 1. Content collection and ingestion
  - 2. Digital Central Service Registry
  - 3. Digital Central Documentation Website
  - 4. Digital Central Home Page
  - 5. Logging and metrics
  - 6. Tenant Support
  - [💬](#comment-25)7. Navigation in DC
  - 8. DA Intake
- Dependencies, Risks and Ambiguities
- Appendix
  - [💬](#comment-28)MLP Milestones
  - [💬](#comment-30)Draft Gantt Chart for Tech Milestones
  - Milestone Dependencies
  - Federated Documentation Examples
  - Overlay Header PoC
  - Meeting Notes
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
  - Comment Thread 29 {#comment-29}
  - Comment Thread 30 {#comment-30}
  - Other Comments

## Content

## Objective 
This document outlines the critical components essential for the Minimum Lovable Product (MLP) launch of Digital Central. We focus on critical decisions, technology choices, and essential components for chatbot delivery. The strategy addresses key dependencies on stakeholders and Digital Acceleration teams for data collection, and identifies specific use cases targeted for 2024. By providing a clear roadmap, we aim to guide the development and deployment of a chatbot solution aligned with Digital Central's S-team goals.
​
## MLP Goals 
The MLP aims to deliver a secure central platform for DA users. The platform offers cross cutting features like authentication, analytics, and hosting options to applications integrating with DC, eliminating the need for separate web tools across DA. Our goal is to surface 100% of DA tools and services enhancing their discoverability. Additionally, the documentation website will feature [💬](#comment-1)semantic search solving the issue of scattered and elusive information. With these offerings we aim to to simplify and enhance the experience for both end-users accessing DA tools and services and website developers integrating with DC platform.
## Features 
Prioritized in In order of, how fast we can start delivering value to DA users while resolving dependencies.
### 1. Content collection and ingestion 
In this section we decide on the data collection initiatives to run across DA for service registry and chatbot. In later sections we will discuss the technical design.
​
DC platform should be able to effectively collect and ingest data from the 100% DA teams. With [💬](#comment-2)over 40+ UI tools and [💬](#comment-3)services under DA's purview, our primary [💬](#comment-4)challenge is to gather information that will enhance discoverability, streamline documentation, and enable semantic search and chatbot capabilities. To achieve this, we need to implement a streamlined approach to data collection. We propose creating a standardized DA template that will capture both structured and unstructured information about each tool or service.
#### Categories of Data 
Unstructured data assets will encompass a wider range of documents, including design documents, process documents, SOPs, run-books, relevant Slack conversations, and even QBR and MBR documents.
​
The structured data will include critical details such as use cases, target personas or teams, and primary applications of the tool and is required for the DA documentation website _\(more information below\)_. We will create a construct and publish guidelines around the structure of documentation. Example applications on appendix. [💬](#comment-5)DA teams then need to re-structure their existing documents to be published on documentation website.
#### [💬](#comment-6)What data needs to be collected
[💬](#comment-7)To ensure comprehensive and up-to-date information, we will implement a template with key attributes for each DA tool. This will include supported use cases, CTI data, feature request information, SIM issue folders, onboarding documents, and SOPs. We plan to launch targeted campaigns across DA to collect this information and establish baselining mechanisms to ensure accuracy and freshness of the content.
#### [💬](#comment-8)Mechanism for data collection 
For the actual data collection process, we are considering two primary approaches. The first is to develop an internal website (or admin console) accessible only to DA teams within Digital Central. This website would serve as a systematic mechanism for collecting and updating information related to DA tools. We estimate the development of a production-ready admin website would take approximately two weeks, with an additional week for implementing template form UX and document upload capabilities bringing the total development time to three weeks. While this approach requires more upfront investment, it provides a robust platform for ongoing data management and regular baselining.
​
[💬](#comment-9)Alternatively, we could utilize Quip for initial data collection, which would significantly reduce development time. This approach would only require about two days to migrate the collected data to Digital Central's data stores. However, it lacks the systematic approach and long-term baselining benefits of a dedicated internal website.
​
Other approach is to collect the data in Quips which can save the 4 week of development effort. It would be only 2 days effort to migrate Quip data to DC data stores.
​
[💬](#comment-10)In both approaches we would need to run a DA-wide campaign to request stakeholders for information. The website would be more systematic approach as now that we have a forward looking plan of baselining the information through the website. We recommend developing the admin website for DA data collection for systematic and accurate mechanism.
---
### 2. Digital Central Service Registry 
As a part of the Digital Central MLP, we want to bring all DA UI tools over to DC, with the aim of Digital Central being a "single pane of glass". To do so, we have to split the problem into two parts:
* Identifying the features/tools, and the data we need to collect in order to display them on Digital Central.
* Based on the data collected, we need to dynamically render the Digital Central home page.
As touched upon above, to solve the first part we would build a new self-service console within Digital Central that users can access to "onboard" their UI tools or services to Digital Central. This console can be specific to this purpose, or a part of the broader [💬](#comment-11)admin console.
​
The information collected would be stored in the service registry. To start, the features can be categorized broadly as:
* **[💬](#comment-12)External UI tools:** UI tools that already exist outside of Digital Central. These are tools that might not be migrated yet to be federated apps within DC, but the user should still be able to discover them while on DC.
* **Federated Digital Central UI tools:** UI tools that will be newly created should be hosted on Digital Central as federated apps. As an improvement on the current onboarding process, we can have tenants provide technical information regarding the new app using the self-service console. Once tenants have configured their applications on Mons, and set up routes within DC, they can use the self-service console to provide technical information, some basic documentation, and feature gating information to the service registry. Then, instead of having manually pushing code to add an ingress card and configure their weblab, the DC home page would read the service registry to fetch the information required to render the ingress cards (or any future ingress CX we build).
* **Other DA services: **The service registry would store information on backend tools and services as well, even though the user won't be engage with the tool directly from DC. This information could be used for documentation and discovery via search.
**Effort:** Adding to what’s mentioned above, building a self-service console would involve **2 weeks on the frontend**, and **2-4 weeks** on the backend. Factors that affect the effort:
* Scope of the self-service console, and how much it overlaps with the aforementioned requirement of content collection for documentation.
* Whether this console is exposed to users in devo alone, with a [💬](#comment-13)mechanism created to propagate the information to prod without granting users access to submit information to prod directly.
* Definition of the backend API, and data schemas.
---
### 3. Digital Central Documentation Website
With a steep learning curve and fragmented knowledge across multiple systems, business users and internal DA teams struggle to efficiently find and navigate documentation. The proposed federated documentation website will help centralize documentation for DA systems, improve search capabilities, and will serve as an additional source of information for the DC chatbot. A more in-depth analysis can be viewed [Quip doc 8inRAaI20WiA: Digital Central Federated Documentation Website Tech Strategy]. To start, the features can be categorized broadly as:
* [💬](#comment-14)DA teams should be able to:
 * Create/manage their documentation in the digital central documentation website without having to deploy any code. Changes to documentation should be managed entirely [💬](#comment-15)though the website using markdown and allow users to add appropriate headings, links, and embed images and videos
 * [💬](#comment-16)Create new documentation for services/APIs based on templates to ensure that documentation adheres to standards set by the digital central team (markdown templates would be select-able as part of the page creation process)
 * Add tags to their documentation to improve search, indexing, and discoverability
* New or existing business users should be able to:
 * Search the documentation and get the most relevant results (either through a stand-alone search capability or through the digital central chatbot)
 * View documentation that they have adequate permissions to view [P1]
 * See recommended documentation based on previous searches or see a curated view based on most commonly accessed documentation
#### Risks
* Documentation storage and implementation is a 1-way door decision. Documentation tools like evergreen for example support managing markdown through code deployments [💬](#comment-17)while a more robust system might support storing documentation directly in S3 and using a dynamic routing system to render documentation content, instead of explicitly defining routes in code.
* As the documentation store itself grows, especially within a single rendered page, the potential for increased render latency could be exacerbated. In order to improve render times and overall site performance, it might be necessary to implement server-side rendering, which will add a lot of additional technical complexity to the federated documentation website.
* Markdown supports adding raw HTML as part of the document. In order to support videos, the only way to embed a playable [💬](#comment-18)video in the page would be to use an iframe. While this requires a little more technical knowledge than standard markdown, with proper examples/instructions it’s something that a non-technical person could add without too much trouble but this may require additional investigation into feasibility. Another approach would be to use image links that link to an external video player, like broadcast.
**Effort**: Effort for this task will be dependent on a few core decisions that will have to be made as part of the design for the documentation website, but tasks can be broken up into the following phases:
* **Phase 1: **Setup the documentation website, storage implementation, and templates: **8 weeks**
* **Phase 2: **Setup standalone search functionality if chatbot is not going to be leveraged for search: **12 weeks**
* **Phase 3**: Implement server-side rendering/routing: **6 weeks**
---
### 4. Digital Central Home Page
The Digital Central home page would query the aforementioned service registry to get information on all UI tools discoverable via Digital Central, and render the user experience.
Contrary to the current UX, where we have hard-coded ingress cards and categories, we would dynamically categorize the tools. Once we have customer engagement metrics being logged, we can take that into consideration and rank the tools based on criteria such as "most visited by DC users", "[💬](#comment-19)recently visited by the user", "most relevant to the user" etc in addition to basic criteria such as "recently added".
​
Upgrades to the home page can be done in phases.
* **Phase 1:** Dynamically render the UI tool ingresses with basic categorization, based on the response from the service registry alone. [💬](#comment-20)Differentiate between federated DC apps vs external apps.
* **Phase 2: **Integrate with a backend API that provides insights on the UI tools based on engagement, and render a “smarter” layout for the home page.
The new home page could also support component federation, with tenants building custom ingress or notification cards. Enabling such a micro-frontend setup would give more ownership to tenant teams and enable a more curated user experience on Digital Central. But we would need to look into module federation  [Quip doc isIkAotX8iBQ: Digital Central UI Architecture and Federation]and how we should set it up within Digital Central. As a part of this effort, we would need to:
* Set up the appropriate webpack configuration in the Digital Central application website.
* Define guidelines for remote entry point configuration for any federated component. We would need to register the remote entry points in the Digital Central application website for every new component.
* Build core UI components that will act as layouts or templates for these federated components. One of the main problems we would need to solve, if we enable module federation, is the integration of federated components without providing a disjointed user experience. A unified user experience is one of Digital Central’s tenets, so we should provide templates and common UI components for tenants to leverage.
* Define a contract for federated components that is consistent with the information provided by the service registry. i.e. federated components that provide custom CX should be able to do so with the information available in the service registry.
* Set up integration tests to test the successful mounting of federated components on the Digital Central home page.
* Document clear guidelines on the ownership model vis-a-vis federated components. Tenants’ responsibilities should be well defined, to avoid CX degradation and enable the successful shared ownership of the Digital Central Home Page experience.
​
**Effort:** Frontend effort for the first two phases mentioned above would be **4 weeks**. But there would be a dependency on logging and metrics _\(see below\)._  
But, as highlighted above, there would be non-trivial effort required to support module federation and custom components. A low-confidence estimate for the task breakdown above would be **~14 weeks**.
---
### 5. Logging and metrics
Mons provides out-of-the-box support for logging and metrics. Currently in Digital Central and Launch Acceleration, metrics are primarily being used [package LaunchAccelerationApplicationWebsite, file src/logger.ts L21] for faults and error boundaries (which occur when there are errors rendering components). Logging is primarily being used to track API calls and responses, specifically to track 400 and 500 errors. The additional metrics that would need to be captured include:
* What are the most common searches performed by users (this would be dependent on the documentation/search functionality) - or just general search metrics
* Page views/button clicks to navigate to tools/views in digital central
* Number of daily active users
* Most visited pages
Mons already exposes a lot of the metrics needed through [💬](#comment-21)spectrometer [internal link removed: spectrometer.corp]and access to the spectrometer metrics andes table [internal link removed: datacentral] can be provided so that we can have access to more granular data and expose that data to Digital Central. [💬](#comment-22)In order to enable more bespoke user experiences for the digital central homepage, we would need to get access to the spectrometer andes table and build an API that combines our other collected metrics with the spectrometer data so that card placement on the DC homepage can be arranged based on popularity of tools.
​
**Effort: **Front-end effort for this task would be **2-4 weeks **but implementation could take longer if there are complications with module federation (which is dependent on the Digital Central Homepage task).
A low confidence estimate to expand the current metrics we’re collecting, access the andes spectrometer table, and build an API to expose the metrics data to the Digital Central homepage would be **6-8 weeks. **
---
### 6. Tenant Support
#### Onboarding New Tenant Applications
The existing Digital Central: Tenant Onboarding Guide [Quip doc A9jmA0XTFQty] will be updated based on the lessons learnt as part of the tenants onboarded in 2024, namely Caspian contract viewer and FRK console. The updated guide, along with the aforementioned effort towards a “single pane of glass”, should be thorough enough that tenants require minimal assistance or intervention from the ClientX team while setting up their federated application and corresponding ingress from Digital Central.
​
**Effort: 2-4 weeks** to update our onboarding documentation to be more comprehensive, and include new enhancements we make in 2025 (such as access control and service registry). Beyond that, the ClientX oncall bandwidth should ideally be enough for this purpose.
#### Access Control
When it comes to tenant support, there will be additional effort required from our end to support two initiatives:
* to support tenants’ requirements for authorization (AuthZ), that isn’t already covered by existing DC access control capabilities.
* to leverage the Digital Acceleration Config Store [Quip doc dTU1AI8jaNiL: Digital Acceleration Business Profile Config Store Design] (DACS) - currently a work in progress - to fetch business identifier information.
As of Q4 ’24, Digital Central’s access control ca t user profiles/personas, and granular permissions (such read only permission, read and write, etc).
* [💬](#comment-23)Create the aforementioned unified config store - DACS) - that will contain more comprehensive business identifier information. This will include metadata such as GL and service provider information (and other attributes) mapped to regional and/or global configuration for a given business identifier. \(Refer to the config schemas here\) [Quip doc dTU1AI8jaNiL: Digital Acceleration Business Profile Config Store Design]
But, we have already seen tenants prefer to go with their own solution for AuthZ - such as the Caspian contract viewer [SIM fdc0c5a8-0ee0-44c1-bf03-c8bfeadb38ee]. Moving forward, we should pitch our access control solution to tenants, and potentially extend it to support bespoke AuthZ requirements that they have. We should also try to bring existing tenants to the fold.
​
**Effort:** Keeping the aforementioned initiatives in mind, we estimate:
* **8-10 weeks** effort to extend our current access control capabilities to support user profiles/personas, and granular permissions. This involves creating a new [💬](#comment-24)backend registry for tenants and their corresponding bindles to enforce granular permissions, integrating with Digital Central’s frontend to persist a user’s permissions, and building generic higher-order components that tenant applications can use to conditionally render their CX based on the user’s permissions. Refer to Extend Authorization Model [Quip doc 4YEPAbRF4tJS]_\(Work in Progress\)_ for more information.
* **6-8 weeks** to support more comprehensive business identifiers via Digital Acceleration Config Store (DACS). This effort includes 3-4 weeks to set up DACS - and create at least the DA Business Config and DA Business Registration schemas - and 3-4 weeks to migrate off of the DynamoDB `BusinessBindleConfigTable` used by Digital Central for access control currently.
 * We also estimate an additional **3 weeks** to reach consensus on the current businessId structure before proceeding with development.
* Additional ad hoc effort required to accommodate custom requirements from tenants.
---
### [💬](#comment-25)7. Navigation in DC
As part of the initial proof-of-concept for implementing the Side Menu navigation in Digital Central, it was determined that in order to simplify the integration between the TRIM website (which is rendered on every page of Digital Central and contains the top navigation masthead) t[💬](#comment-26)hat it would be better to use an overlay menu (pictured in the appendix [Quip doc 8OPuA5vmQjkR: Digital Central MLP Tech Strategy WIP]). The problem with using a side menu that is built into the meridian app layout itself, is that in order for it to render correctly, tenant teams would be required to include the menu as a component in their own applications. The benefit of the overlay menu is that it can be safely rendered within the Digital Central TRIM website, which would ensure that the menu is consistent and present on every tenant application page within Digital Central. As far as managing the content rendered within the side menu, the intention would be to leverage the service registry to determine what links and in what order the links should be rendered within the menu. Factors that will impact the scope of this task are:
* If we don’t align on using the overlay menu and instead opt for using the AppLayout menu, the scope of work to create a connected component (connected to the service registry) would be much greater
 * We would have to develop a shareable menu component that can be rendered within tenant applications, specifically within the App Layout of their application
 * The shareable component would have to have build-in integration to read from the service registry to determine what links should be rendered and in what order. Integration would not be required though if we go with a hard-coded onboarding approach
* If we use the service registry to dynamically render links and determine the order in which those links are rendered, will also increase the scope than if the links are just hard-coded. This would increase the scope of work independently from whether or not we use the AppLayout menu or the overlay menu in the TRIM website.
**Effort**: There are two basic approaches we can take to setup the side-navigation in DC central, to either use an overlay navigation that will be built directly into the TRIM website or to build a shareable component that is built into tenant application. The phase two enhancement to use dynamically generated links can be applied to either approach and would require a similar level of setup.
* **Phase 1:**
 * Hardcoded links in an overlay side-menu in the trim website: **2 weeks**
 * Hardcoded links in the a shareable side-menu component that will be built into the tenant applications AppLayout: **4 weeks**
* **Phase 2:** Dynamic link generation based off of the digital central service registry: **6 weeks**
---
### 8. DA Intake
As a part of the Digital Central MLP, we want clients to come to Digital Central for all their DA needs. To enable this, the DC Intake process will orchestrate the intake requests to the correct teams within DA. This will replace the existing intake process via Swayam V1. For more information, refer to this document: DA Intake on Digital Central 1-Pager [Quip doc dDiFAMshHKuR]
​
**Effort:** 16 weeks
---
## Dependencies, Risks and Ambiguities 
* **Overlap between Digital Central service registry and content ingestion for documentation.** Though both require an admin/self-service console to collect information, their purposes differ. We need product input on how we envisage the console - whether it’d be a single console or separate ones - and we need to decide on the backend solution(s) accordingly.
* **Digital Central structured documentation guidelines.** We envisage the documentation application to be similar to Paystation’s website, but we need to look into whether their solution can be leveraged by us or if we need to create our own templates and guidelines. This is because Paystation asks document owners to publish their documents in markdown format via automated CRs. We need to:
 * Evaluate if that is the right approach for Digital Central, or if we need documents to be [💬](#comment-27)federated as well.
 * Look into rendering markdown content using Meridian. if markdown can’t be supported, we need to come up with our own templates.
* **Module Federation.** As mentioned above, supporting custom federated components would be a non-trivial requirement. Currently, we don’t have any explicit requirements for this to be supported on the DC home page, but we’re aware that this might be needed for LA and Eywa’s shared CX. So, we might need to prioritize this accordingly. Needs PM input.
* Scope of the engagement metrics required to render the MLP home page. We don’t have all the requirements yet, and that would influence the final effort required to build any backend solution.
---
## Appendix 
### [💬](#comment-28)MLP Milestones
The milestones have been ordered keeping dependencies in mind. For the effort estimate, we’re taking the upper bound wherever applicable.
|#|Deliverable|Description|Tech Milestone(s)|Dependencies|Effort (SDE Weeks)|Comments|
|---|---|---|---|---|---|---|
|1|Access Control and User Accounts Management|Access control and permissions based on user persons/profiles and line of digital business. E.g., Amazon employees that roll up under Prime Video line of business should the same access control and permissions.|​|1. Custom access control requirements of tenant applications. To start with: Caspian contract management console.   
2. Centralized config store design.|21 weeks|​|
|2|Content collection and ingestion (DA documentation and chatbot)|DC platform should be able to effectively collect and ingest data from the 100% DA teams. With over 40 UI tools and services under DA's purview, our primary challenge is to gather information that will enhance discoverability, streamline documentation, and enable semantic search and chatbot capabilities.|​|​|8 weeks|​|
|3|Digital Central Service Registry|Build a self-service tool to register DA UI tools to DC, with the aim of Digital Central being a "single pane of glass".|​|1. Admin console mentioned under Content collection and ingestion|6 weeks|There is overlap between this line item and the one above - a single admin console could be used for both purposes, but we would still need specific resources allocated to support each use case. We could potentially parallelize these items.|
|4|Digital Central Documentation Website|Documentation for DA systems, this should including building templates that teams could use to document Services, APIs, code review process, etc.|​|1. Content collection and ingestion - can be done in parallel
2. Chatbot search functionality would be required if not committing to standalone search functionality \(maybe not required as a P0, but then doc website would have to launch without search functionality\)|8 weeks to setup the documentation website, storage implementation, and generate templates  
  
12 weeks to implement standalone search  
  
6 weeks to implement server-side rendering/routing|The scope of this will be dependent on whether standalone serach functionality will be required for the documentation website, or if the chatbot would serve as the search mechnanism.   
  
If server side rendering is also determined to be the correct long term approach for routing/rendering content, will also add to the scope. SSR could be implemented though at a later date as a P1 requirement.|
|5|Digital Central Tenants Onboarding|The work required to support new tenant onboarding onto Digital Central|​|1. Access control enhancements  
2. Self-service console to register new applications to the feature/service registry|4 weeks + oncall|​|
|6|Digital Central Home Page and Navigation|Implement a user homepage or landing page for the overall Digital Central application, that should include cards for top visited tools, cards for what was added recently to Digital Central, etc.  
  
Top level navigation, as defined by UX mocks, is implemented which includes appropriate left menu bars, header, and footer.|​|1. Digital Central Service Registry to be ready, so that the home page can be dynamically rendered.|8 weeks for home page  
  
2 weeks for overlay navigation with hardcoded links approach  
  
4 weeks for AppLayout shareble component approach  
  
6 weeks to implement dynamic link generation for either overlay or AppLayout approach|Logging and Metrics could also be considered a dependency for the home page, since we eventually want to provide a more bespoke experience for the user. But integration with engagement metrics can be split into it's own tech milestone.  
  
Incorporating module federation would be a further enhancement. A separate line item for this has been included below.|
|7|Logging and Metrics|Capture user engagement metrics across all pages, modules, nav, widets, search, etc. made available in the portal.|​|​|12 weeks|​|
|8|DA Intake|Clients will come to Digital Central for all their DA needs, and DC intake will orchestrate the intakes to the correct teams within DA|​|​|16 weeks|DA Intake on Digital Central 1-Pager [Quip doc dDiFAMshHKuR]|
|9|Module Federation in Digital Central|Implement support for custom federated components, and document standards and guidelines for tenants.|​|​|14 weeks|Nice to have; potentially required.   
  
This isn't an explicit dependency for the DC home page, but we might have to implement this irrespective, keeping in mind Eywa's shared CX with LA.|

#### [💬](#comment-29)Tech Milestones
**_Note:_**_ The milestones below do not include the additional effort required to build the DC chatbot, which is also a part of the MLP. This dedicated document has more information on that: Digital Central Chatbot Tech Strategy [Quip doc eDvyAjI9C8Bj]_
​
Below is a breakdown of the technical milestones and sub-tasks for delivering the Digital Central MLP.
|Tech Milestone|Description/Subtask Details|LOE (Weeks)|Status|Start Date|Estimated End Date|Comments|
|---|---|---|---|---|---|---|
|Milestone 0|Content Ingestion: Define data ingestion mechanism|4|​|​|​|​|
|​|​|​|​|​|​|​|
|Milestone 1|Content Ingestion: Build backend infrastructure|6|​|​|​|As a part of Milestone 0, we should disambiguate the work involved in milestones 1, 2, 5 and 6. There is potential overlap between these initiatives.|
|​|​|​|​|​|​|​|
|Milestone 2|Content Ingestion: Build admin console for data ingestion|6|​|​|​|As a part of Milestone 0, we should disambiguate the work involved in milestones 1, 2, 5 and 6. There is potential overlap between these initiatives.|
|​|​|​|​|​|​|​|
|Milestone 3.1|Access Control: Create backend registry to support User Profiles and Granular Permissions|4|​|​|​|Ad hoc effort to support bespoke authZ requirements from tenants can be added under this milestone.|
|​|​|​|​|​|​|​|
|Milestone 3.2|Access Control: Integrate new tenant registry with Digital Central to persist user permissions|4|​|​|​|Depends on Milestone 3.1 [Quip doc 8OPuA5vmQjkR]|
|​|​|​|​|​|​|​|
|Milestone 3.3|Access Control: Create higher-order UI components to render CX based on user permissions|4|​|​|​|Depends on Milestone 3.2 [Quip doc 8OPuA5vmQjkR]|
|​|​|​|​|​|​|​|
|Milestone 4.1|Access Control: Reach consensus on business identifier structure.|4|​|​|​|​|
|​|​|​|​|​|​|​|
|Milestone 4.2|Access Control: Set up DA Config Store|6|​|​|​|This involves setting up DACS, creating at least the DA Business Config and DA Business Registration schemas, and back-filling business registration and config information.  
  
Depends on Milestone 4.1 [Quip doc 8OPuA5vmQjkR]|
|​|​|​|​|​|​|​|
|Milestone 4.3|Access Control: Leverage DA Config Store|6|​|​|​|Depends on Milestone 4.2 [Quip doc 8OPuA5vmQjkR]|
|​|​|28|​|​|​|​|
|Milestone 5|Build Digital Central Service Registry backend|6|​|​|​|As a part of Milestone 0, we should disambiguate the work involved in milestones 1, 2, 5 and 6. There is potential overlap between these initiatives.|
|​|​|​|​|​|​|​|
|Milestone 6|Build self-service console for Digital Central Service Registry|5|​|​|​|As a part of Milestone 0, we should disambiguate the work involved in milestones 1, 2, 5 and 6. There is potential overlap between these initiatives.|
|​|​|​|​|​|​|​|
|Milestone 7.1|Digital Central Documentation Website: Setup website/storage infrastructure|6|​|​|​|This will rely, in part, on Milestone 2 as the data ingestion task will seed the initial documentation for the website. Depending on the format of documentation ingested, some work migh thave to be done to update documentation to match the expected markdown format.  
  
**Caveat:** The effort here is assuming that the documentation will be non-federated|
|​|​|​|​|​|​|​|
|Milestone 7.2|Digital Central Documentation Website: Setup website routing/rendering for markdown|6|​|​|​|​|
|​|​|​|​|​|​|​|
|Milestone 7.3|Digital Central Documentation Website: Create Markdown templates|2|​|​|​|​|
|​|​|​|​|​|​|​|
|Milestone 8.1|Digital Central Documentation Website: Implement Standalone Search Query, Indexing Functionality|8|​|​|​|**Caveat:** This will be required if it is determined that standalone search functionality will be required instead of using the chatbot as the search mechanism for the documentation. This assumes that documentation search will be a separate functionality.|
|​|​|​|​|​|​|​|
|Milestone 8.2|Digital Central Documentation Website: Implement Standalone Search UI Functionality|6|​|​|​|​|
|​|​|​|​|​|​|​|
|Milestone 9|Digital Central Documentation Website: Implement Server-Side Rendering|8|​|​|​|This isn't a mandatory milestone. Whether we require this or not will be defined by the design for the documentation website.|
|​|​|​|​|​|​|​|
|Milestone 10|Digital Central Tenants Onboarding|4|​|​|​|Onboarding process improvements for new tenants, as well as bringing existing tenants under the fold.  
  
Depends partly on access control improvements and service registry console.|
|​|​|​|​|​|​|​|
|Milestone 11|Render Digital Central Home Page based on Service Registry|8|​|​|​|Depends on the service registry being set up|
|​|​|​|​|​|​|​|
|Milestone 12|Emit engagement metrics from DC frontend|6|​|​|​|​|
|​|​|​|​|​|​|​|
|Milestone 13|Build backend API to vend engagement insights to DC|8|​|​|​|We're adding some buffer because we would need to evaluate user vs cumulative metrics vended by the API|
|​|​|14|​|​|​|​|
|Milestone 14|Home Page customized based on engagement insights|6|​|​|​|Depends on Milestone 13 [Quip doc 8OPuA5vmQjkR]  
  
**Caveat:** confirm with PMs on visualization and specific metrics|
|​|​|​|​|​|​|​|
|Milestone 15|Digital Central Navigation: Setup Overlay Menu in TRIM|3|​|​|​|**Caveat: **This assumes that the approach that we will take to setup the DC central side navigation will use the overlay approach. i.e. Trim-based approach.   
  
If we go with the AppLayout approach LOE will need to be doubled.|
|​|​|​|​|​|​|​|
|Milestone 16|Digital Central Navigation: Enable Dynamic Link Generation|8|​|​|​|This will be dependent on completion of Milestone 6 [Quip doc 8OPuA5vmQjkR]. The scope for this task will largely be the same regardless of whether we user the Overlay TRIM method or the AppLayout method.|
|​|​|​|​|​|​|​|
|Milestone 17.1|DA Intake: Data ingestion and backend infrastructure setup|10|​|​|​|Detailed breakdown here: Task Breakdown: DA Intake on Digital Central 1-Pager [Quip doc dDiFAMshHKuR]|
|​|​|​|​|​|​|​|
|Milestone 17.2|DA Intake: Frontend integration and launch readiness|6|​|​|​|Detailed breakdown here: Task Breakdown: DA Intake on Digital Central 1-Pager [Quip doc dDiFAMshHKuR]|
|​|​|​|​|​|​|​|
|Milestone 18.1|Module Federation: Come up with design, set up webpack config, and write guidelines for configuring remote entry points|4|​|​|​|​|
|​|​|​|​|​|​|​|
|Milestone 18.2|Module Federation: Create core UI components (templates for federated components)|6|​|​|​|​|
|​|​|​|​|​|​|​|
|Milestone 18.3|Module Federation: Write integration tests, and document ownership model for tenants|6|​|​|​|​|
|​|​|​|​|​|​|​|
|Milestone 19|Notification|32|​|​|​|Breakdown is 14 for email notifications and 18 for federated UX notifications and aggregations|
|​|​|​|​|​|​|​|
|Milestone 20.1|Digital Central Chatbot : Complete POCs to identify RAG databse feasability and analyse accuracy of Kendra vs Bedrock KB|6|​|​|​|​|
|​|​|​|​|​|​|​|
|Milestone 20.2|Digital Central Chatbot : Ingestion and processing of documents collected|8|​|​|​|Dependent on Milestone 0,1,2 for unstructured data. Documentation website ingestion for structured data but not blocking the task as we already have unstructured data. This task assumes we have data but for LLM to consume we will need additional processing, tokenization and removal of images, tables etc.|
|Milestone 20.3|End to end infrstructure for Chatbot POC with backend integrations. Frontend could be slack as we might not have APIs.|4|​|​|​|This is to assess feasability of using backend components, impact on cost and accuracy and security implications.|
|Milestone 20.4|Implementation or documentation of informal feedback mechanism|1|​|​|​|1. Assuming DC CSAT is not in production/usable state.   
  
2. 20.1->20.3->20.4 should be continous. 20.2 can be implemented in parallel after its dependencies are complete.|
|Milestone 20.5|Infrastructure setup and low level design on LLM parameters and configurations based on above feedback.|6|​|​|​|​|
|Milestone 20.6|Backend implementations and integration with data processing and knowledge base and implementation of backend APIs|8|​|​|​|​|
|Milestone 20.7|Chatbot frontend interface and integrations with DC - backend|16|​|​|​|​|
|Milestone 20.8|Chatbot frontend interface and integrations with DC UI - frontend|6|​|​|​|​|
|Milestone 20.9|Security Reviews|2|​|​|​|​|
|Milestone 20.10|Integrations and customizations with DC CSAT|3|​|​|​|Assuming DC CSAT supports basic feedback metric use cases. We would still need tailored surveys for chatbot usecase|
|​|​|57|​|​|​|​|

### [💬](#comment-30)Draft Gantt Chart for Tech Milestones
|Workstream|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sept|Oct|Nov|Dec|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|DC MLP|Milestone 3.1 [Quip doc 8OPuA5vmQjkR]: Access control design + tenant registry|Milestone 3.2 [Quip doc 8OPuA5vmQjkR]: Integrate access control registry with DC|Milestone 3.3 [Quip doc 8OPuA5vmQjkR]: Access control front-end components|Milestone 11 [Quip doc 8OPuA5vmQjkR]: DC Home Page|Milestone 11 [Quip doc 8OPuA5vmQjkR]: DC Home Page|Milestone 8.1 [Quip doc 8OPuA5vmQjkR]: Documentation search indexing|Milestone 8.1 [Quip doc 8OPuA5vmQjkR]: Documentation search indexing|Milestone 8.2 [Quip doc 8OPuA5vmQjkR]: Documentation search UI|Milestone 8.2 [Quip doc 8OPuA5vmQjkR]: Documentation search UI|Bug bashes and Launch Readiness|​|​|
|​|Milestone 1 [Quip doc 8OPuA5vmQjkR]: Data ingestion backend infra|Milestone 1 [Quip doc 8OPuA5vmQjkR]: Data ingestion backend infra|Milestone 16 [Quip doc 8OPuA5vmQjkR]: DC Nav (Dynamic)|Milestone 16 [Quip doc 8OPuA5vmQjkR]: DC Nav (Dynamic)|Milestone 12 [Quip doc 8OPuA5vmQjkR]: Identify and emit engagement metrics|Milestone 4.3 [Quip doc 8OPuA5vmQjkR]: Leverage DC config store|Milestone 17.1 [Quip doc 8OPuA5vmQjkR]: DA Intake backend|Milestone 17.1 [Quip doc 8OPuA5vmQjkR]: DA Intake backend|Milestone 17.1 [Quip doc 8OPuA5vmQjkR]: DA Intake backend + launch readiness|​|​|​|
|​|Milestone 2 [Quip doc 8OPuA5vmQjkR]: Admin console front-end|Milestone 2 [Quip doc 8OPuA5vmQjkR]: Admin console front-end + back-end|Milestone 4.1 [Quip doc 8OPuA5vmQjkR]: Access control biz identifier|Milestone 4.2 [Quip doc 8OPuA5vmQjkR]: Set up DA config store|Milestone 13 [Quip doc 8OPuA5vmQjkR]: Backend API to vend enagagement metrics|Milestone 13 [Quip doc 8OPuA5vmQjkR]: Backend API contd|Milestone 14 [Quip doc 8OPuA5vmQjkR]: Customize home page based on engagement metrics|Milestone 14 [Quip doc 8OPuA5vmQjkR]: Customize home page based on engagement metrics|Milestone 17.2 [Quip doc 8OPuA5vmQjkR]: DA Intake front-end|​|​|​|
|​|Milestone 0 [Quip doc 8OPuA5vmQjkR]: Define data ingestion mechanism + guidelines|Milestone 5 [Quip doc 8OPuA5vmQjkR]: Service registry back-end|Milestone 5 +  Milestone 6 [Quip doc 8OPuA5vmQjkR]: Service registry front-end on admin console|Milestone 10 [Quip doc 8OPuA5vmQjkR]: Tenant onboarding docs|Milestone 7.1 [Quip doc 8OPuA5vmQjkR]: Documentation website start|Milestone 7.2 [Quip doc 8OPuA5vmQjkR]: Set up website routing|Milestone 7.3 [Quip doc 8OPuA5vmQjkR]: Create doc templates|Milestone 9 [Quip doc 8OPuA5vmQjkR]: Documentation website - server side rendering|Milestone 9 [Quip doc 8OPuA5vmQjkR]: Documentation website - server side rendering|​|​|​|
|​|​|Milestone 15 [Quip doc 8OPuA5vmQjkR]: DC Nav (Trim)|Chatbot POC|Milestone 18.1 [Quip doc 8OPuA5vmQjkR]: Module federation design|Milestone 18.1 [Quip doc 8OPuA5vmQjkR]: Module federation design|Milestone 18.1 [Quip doc 8OPuA5vmQjkR]: Module federation design|Milestone 18.1 [Quip doc 8OPuA5vmQjkR]: Module federation design|​|​|​|​|​|
|​|Chatbot POC|Chatbot POC|Chatbot POC + Accomodating feedback|Chatbot Implementation|Chatbot Implementation|Chatbot Implementation|Chatbot Implementation|Chatbot Implementation|Chatbot Implementation|​|​|​|

### Milestone Dependencies 
|Milestone|Dependency|Need By|Comments|
|---|---|---|---|
|Milestone 2 [Quip doc 8OPuA5vmQjkR]: Admin console front-end|UI Mocks + Requirements|Jan|We need the requirements for this ASAP, as this would impact data ingestion and the service registry|
|Milestone 15 [Quip doc 8OPuA5vmQjkR]: DC Nav (Trim)|UI Mocks|Jan|Need guidelines on DC's navigation|
|Chatbot|UI Mocks + Requirements|Jan|​|
|Milestone 16 [Quip doc 8OPuA5vmQjkR]: DC Nav (Dynamic)|UI Mocks + Requirements|Feb|Need guidelines on DC's navigation|
|Milestone 11 [Quip doc 8OPuA5vmQjkR]: DC Home Page|UI Mocks|Mar|​|
|Milestone 18.1 [Quip doc 8OPuA5vmQjkR]: Module federation|UI Mocks + Requirements|Mar|Need input from product on how we envisage federated components. This would influence the design for Eywa's unified CX.  
  
We also need UX input on what sort of templates/layouts we should create for federated components on the home page.|
|Milestone 12 [Quip doc 8OPuA5vmQjkR]: Identify and emit engagement metrics  
  
Milestone 13 [Quip doc 8OPuA5vmQjkR]: Backend API to vend enagagement metrics|Requirements|Apr|Need requirements for the engagement metrics we need to emit/record, and how we wnt the home page to be rendered based on them.|
|Milestone 7.1 [Quip doc 8OPuA5vmQjkR]: Documentation website  
  
Milestone 8.1 [Quip doc 8OPuA5vmQjkR]: Documentation search indexing|UI Mocks + Requirements|Apr|Need requirements for DC documentation website.   
  
Ideally, we need high-level feedback on the website ASAP. Such as whether we want federated docs or not, and whether we need stand-alone search.|
|Milestone 17.1 [Quip doc 8OPuA5vmQjkR]: DA Intake form|UI Mocks + Requirements|Jun|​|

### Federated Documentation Examples
[internal link removed: docs.paystation]
[image: Screenshot 2024-12-17 at 11.53.37 PM.png]​
[internal link removed: docs.paperwork]
[image: Screenshot 2024-12-17 at 11.52.55 PM.png]​
​
We will discuss the pros and cons of owning the documentation package at DC level or delegating the ownership of document packages to DA teams in later section in detail. With a tenet to minimize development effort for DA teams.
​
### Overlay Header PoC
[image: image.png]### ​
​
### Meeting Notes 
**12/27, Attendees: **Rainy, Kyle, Nitish.
* Need input on documentation search vs chatbot search from Hesham
* documentation website data ingestion - 1. preconfigured templates for onboarding and edits 2. onboarding steps and md files — Hesham/Bisi
* Open question: federated documentation vs standalone (one way door and implications of changing this decision going forward)
* Scope of the admin console: unstructured data and structured data for service registry. Structured data for documentation will be handled by the documentation website.
* https://amzn-fgbs.slack.com/archives/C01UWQ217CJ/p1734408686932419
* Example module federation design: [wiki: AWS / SNP / Stratos / Architecture / Microfrontend]
* Open question: nesting in side nav
* Open item: service registry schema
​
1**2/31:**
​
Add milestones in user story form in demo-able form.
6 head counts
businessId identifier and profile - ATL
dependencies
​
​
​
​
​


## Comments

### Comment Thread 1 {#comment-1}

> semantic search

Rainy Jain: Open question for stakeholders as of now.

Bhubaneswar Bisi: I think Hesham was also aligned to remove it. But lets discuss the detail missing in chatbot and ways to acheive the same through chatbot.

Rainy Jain: Yes I'll take a note. We have an open question in documentation website section also.

### Comment Thread 2 {#comment-2}

> over 40+ UI tools

Aditi Karkhanis: We will need to determine exact number of these UI tool.

Rainy Jain: Yes, Hesham is working on this https://quip.com/INejAhUyinMT to get more information.
👍 1

And get it vetted by PMs.

Hesham Darwish: I dont think we need to know exactly the number of the UI tools since we are creating the mechanism for registration.

Rainy Jain: Exact number may change, this was only to give an understanding on scale.

### Comment Thread 3 {#comment-3}

> services

Hesham Darwish: do we have a rough idea of how many services across DA?

Rainy Jain: I think 8, will confirm from Prashant.

### Comment Thread 4 {#comment-4}

> challenge

Aditi Karkhanis: Also identifying the number of UI tool we are dealing with for 2025

Rainy Jain: I'll take a note for this.

### Comment Thread 5 {#comment-5}

> DA teams then need to re-structure their existing documents to be published on documentation website.

Prashant Brahme: Do we know if DA teams would have bandwidth to help us with this?

Rainy Jain: PMs and SDMs of DA teams we are assuming. Ideally they should already be having this information.

Aditi Karkhanis: Good call out Prashant. https://quip.com/TVM9EAR4MyzWe should call it out in our OP2 doc that we would need support from DA teams in Q1

Rainy Jain: Yes. We are taking a tenet to minimize developer effort for tenant tools but there would be definitely some effort for PMs and SDMs to provide this inofrmation.

Bhubaneswar Bisi: We should start with PMs. Hesham can drive on this.
👍 1

### Comment Thread 6 {#comment-6}

> What data needs to be collected

Prashant Brahme: This is good. A lot of this data will help with DA intake as well.

Rainy Jain: Sure please feel free to suggest what else we can include here.

### Comment Thread 7 {#comment-7}

> To ensure comprehensive and up-to-date information, we will implement a template with key attributes for each DA tool. This will include supported use cases, CTI  data, feature request information, SIM issue folders, onboarding documents, and SOPs. We plan to launch targeted campaigns across DA to collect this information and establish baselining mechanisms to ensure accuracy and freshness of the content.

Aditi Karkhanis: 1 piece of ambiguity is also determine additional key data attributes common among DA systems (if any).

### Comment Thread 8 {#comment-8}

> Mechanism for data collection

Aditi Karkhanis: Will this be one time effort ?

Rainy Jain: It would be continuous for baselining and update activities. Hesham agreed on driving it with the help of Ivan across PM community given that we provide a sophisticated website and not quips.
👍 1

### Comment Thread 9 {#comment-9}

> Alternatively, we could utilize Quip for initial data collection, which would significantly reduce development time. This approach would only require about two days to migrate the collected data to Digital Central's data stores. However, it lacks the systematic approach and long-term baselining benefits of a dedicated internal website.

Aditi Karkhanis: We could also use the amazon questioner (I believe its some internal amazon build in) for data collection

### Comment Thread 10 {#comment-10}

> In both approaches we would need to run a DA-wide campaign to request stakeholders for information. The website would be more systematic approach as now that we have a forward looking plan of baselining the information through the website. We recommend developing the admin website for DA data collection for systematic and accurate mechanism.

Prashant Brahme: +1. Also, I'm assuming this won't be a one and done mechanism. For continuous data gathering a website makes more sense

Aditi Karkhanis: +1. Note to self : OP2 call out

Bhubaneswar Bisi: we might wanted to work backwards and create the process to guide others on the data collection.
👍 1

Hesham Darwish: aligned with the recommendation, but we should have this as an application. While quip might save few weeks in the beginning but will cause more churn and will not be as effective in making edits and updates.

Rainy Jain: Yes, we are recommending to develop a website for this purpose as it is not a one time activity considering regular baselining is required for the information.

### Comment Thread 11 {#comment-11}

> admin console.

Samarth Singhal: 1. Could we define what admin console means here in terms of functionality? 

2. Would this live under DC?

Nitish Sekar: 1. Refer to the mechanism of data collection above. In terms of functionality, we'd need some input from product here. But the way we're thinking of it, we'd need a self-service console that would be used by folks within DA to provide the data that we need to ingest for the chatbot, and to register UI tools within DA with DC (whether that's simply registering an external UI tool so that we can render the ingress card on DC's home dynamically, or a new federated app within DC with feature gating information). 

2. Yes, it would be under DC

Samarth Singhal: Thanks https://quip.com/KMd9EAYFiL0

### Comment Thread 12 {#comment-12}

> External UI tools:

Prashant Brahme: Would access control be self service too?

Rainy Jain: Thats a good point which we can think of, current mental model was to only develop the features for access control but did not think on making it self serve.

Prashant Brahme: Also, I'm assuming we would need guardrails in place before any of these integrations go live?

Rainy Jain: Can you please elaborate on guardrails, is it like what tools go on DC?

Nitish Sekar: 1. Potentially, access control could be self-service via this console for tenant applications. But there'd still be some manual work involved. We can dive into this further as a part of Aditi's doc. 

2. Ya, we'd need guardrails, but we need some product input on how this console should be exposed. i.e. in both beta and prod with access controlled, or just in beta with some mechanism to propagate the config to prod.

But to clarify, access control could be self-service for tenant apps in DC. Not external tools, as highlighted here.
👍 1

### Comment Thread 13 {#comment-13}

> mechanism created to propagate the information to prod

Hesham Darwish: aligned

### Comment Thread 14 {#comment-14}

> DA teams should be able to:

Hesham Darwish: need to add here how we are leveraging tech to simplify service documentation

Rainy Jain: We would also need more information and examples and how many services DA currently has which do not have documentation at all, how are they handling on-boardings as of now. One thing to note here is that services might already have the documentation, we STRUCTURE it as per our template. Other aspect is we GENERATE the docs based on their code. In order to generate the docs from code, this is to some extent achievable for API docs but I do not think we have accurate examples of LLM generating architectures from code as code could span across multiple packages. Also if these teams do not have anything yet, how are they facilitating the onboardings as of now.

If only API documentation is to be generated, we also have supporting tools like [internal link removed: console.harmony] which we can leverage to generate the documentations. However they require us to follow a specific structure to generate accurate results, but with LLMs I assume we should be able to generate the API documentation if thats the ask.

Caspian teams hosts their documentation here : [internal link removed: console.harmony] We can take this as a reference to identify what content needs to be generated and what needs to be restructured.

### Comment Thread 15 {#comment-15}

> though the website

Prashant Brahme: Which website? The data collection or we're saying textual changes can be made on the actual website and they would go live?

Rainy Jain: Documentation website in this case.

Kyle Short: I think this would happen in two parts. As part of the data collection process we would seed the documentation store. That could either be done through the website or through a manual process. Future updates/creates though of new documentation would be able to be done directly through the website, if that's the design approach we take. For example, if documentation will be manged through code, we'd have to setup those code packages instead.

Rainy Jain: A school of thought here, should we be having guidelines around how the documentations look like similar to Paystation like recommendations around API documentations, what should be part of documentation website and what is not recommended. This way we can have a structured and consistent experience. But this also demands dedicated effort which I think a technical writer is putting in for Paystation. To start with we can go with all existing documentations and evolve our guidelines based on the nature of tools DA exposes and common templates which we can create for them.

### Comment Thread 16 {#comment-16}

> Create new documentation for services/APIs based on templates to ensure that documentation adheres to standards set by the digital central team (markdown templates would be select-able as part of the page creation process)

Prashant Brahme: What if teams already have up to date and structured wikis? Are we saying they still have to come in here and use templates?

Kyle Short: No, templates would be an option for new documentation. The idea for existing documentation would be to lift and shift.
👍 1

Rainy Jain: We can convert their existing wikis to markdown.

### Comment Thread 17 {#comment-17}

> while a more robust system might support storing documentation directly in S3 and using a dynamic routing system to render documentation content, instead of explicitly defining routes in code.

Prashant Brahme: Do we have current examples within Amazon that use this approach?

Kyle Short: Not entirely sure - the main examples we have use a code based approach. The only dynamic updates I've seen are with amazon wiki, so we'd have to investigate how they're managing the documentation on the backend

Rainy Jain: We can also discuss in detail code vs dynamic as most examples we came across are using code based approach which might be a fit for the scale of our usecase.

Prashant Brahme: Yes, same here. Just curious if we've explored and know possible pitfalls and why others have not chosen it

Kyle Short: Yeah, one of the major pitfalls, as called out by Rainy in the standalone doc, is the lack of 2PR for the dynamic store (S3). We would have to build our own solution for change gating in that case. Another thing we need to look into for the code based approach, is how that would work with semantic search. We might end up having to create a process where the in-code documentation is written to S3 anyway in order to enable use with Kendra for example
👍 1

Prashant Brahme: Also, would audit history be maintained?

Rainy Jain: We are considering it as a functional requirement in documentation website strategy doc. There are still some open questions for product.

Kyle Short: Yeah, as long as we use versioned objects in S3 we would have audit history out of the box

For in-code documentation, we'd have the audit history in code.amazon but we'd have to figure out how to translate that/display that information in the website somehow

Rainy Jain: We can discuss with product as we will have CR mechanism and only admins would be allowed to merge how useful audits will be.

### Comment Thread 18 {#comment-18}

> video

Prashant Brahme: What external storage would we want users to leverage for videos/images?

Kyle Short: We should be able to leverage S3 for storage for those assets

### Comment Thread 19 {#comment-19}

> recently visited by the user

Prashant Brahme: Do we have this data out of box or this would need some investment? I mean user level data

### Comment Thread 20 {#comment-20}

> Differentiate between federated DC apps vs external apps.

Prashant Brahme: What do you mean by external apps? Why do we need to differentiate? Access control?

Nitish Sekar: Potentially, yes. My assumption here is that all tools will have an ingress card on the home page. External tool cards would just redirect you to an external site, possibly with a corresponding visual cue. But DC tenants might have some additional CX implications because of access control.

For example, we would always display the ingress card for DPMC. But we might decide to enable access control for Regen console and render it for FBI and FRK folks alone.

Rainy Jain: Can this be a requirement for other tools too. For examples, canopy might not want to expose their ML models to everyone.

### Comment Thread 21 {#comment-21}

> spectrometer

Prashant Brahme: This is cool

### Comment Thread 22 {#comment-22}

> In order to enable more bespoke user experiences for the digital central homepage, we would need to get access to the spectrometer andes table and build an API that combines our other collected metrics with the spectrometer data so that card placement on the DC homepage can be arranged based on popularity of tools.

Prashant Brahme: Do we see any risks here? Tech feasibility?

Kyle Short: It seems pretty straightforward to get access to the andes table itself. Where there might be some more ambiguity/complexity would be if we have to add custom metrics to spectrometer not already captured out of the box

Nitish Sekar: I think the main risk is having a backend API fetch data from an Andes table (not sure that's a pattern I've seen before), to vend insights to the frontend. But since Katal emits these metrics via Sushi, there should be ways in which we can fetch the metrics without depending on Andes. And we can always emit custom metrics via Sushi.
👍 1

### Comment Thread 23 {#comment-23}

> Create the aforementioned unified config store - DACS) - that will contain more comprehensive business identifier information. This will include metadata such as GL and service provider information (and other attributes) mapped to regional and/or global configuration for a given business identifier. (Refer to the config schemas here)

Prashant Brahme: I think if not the low level configuration data we should atleast get the business identifier and key attributes part done soon
👍 1

Rainy Jain: Will update this after discussion with Phyllis most of it should be done for DICE requirements.

### Comment Thread 24 {#comment-24}

> backend registry

Prashant Brahme: How will this be managed?

Nitish Sekar: This is an open question that I've called out in Aditi's doc. To start with it could be managed manually, depending on how many tenant apps we onboard in 2025. But we could have the service registry console register this information as well. Need product input on the user experience and take it from there.

### Comment Thread 25 {#comment-25}

> 7. Navigation in DC

Samarth Singhal: This is placed number 7 on this list while the gantt chart depicts this needs to be delivered by Jan. Could we clarify this?

Nitish Sekar: The numbering on this list is not indicative of priority. it's just the order we followed based on the OP2 doc. 

Refer to the tech milestones and Gantt chart for a better reflection of the priority (based on current assumptions)
👍 1

### Comment Thread 26 {#comment-26}

> hat it would be better to use an overlay menu

Samarth Singhal: https://quip.com/fGZ9EAMFFkX Have we decided on this approach? or open to changing the global nav.

I'm thinking more broader than our side menu for navigation of capabilities across DC. Utilizing the search to surface services within DC.

Kyle Short: I don't think we accounted for searching registry services, but I think that would fall under the service registry scope. Navigation in this context was isolated to the side menu navigation, but let us know if we need to expand this to include top level navigation as well. Search functionality should probably be placed as part of the top navigation.
👍 1

We also would need to determine if we would want to surface services through the chatbot as well or if we need a stand alone search (similar to standalone search for documentation)

### Comment Thread 27 {#comment-27}

> federated

Prashant Brahme: Do you mean 1 pipeline per team for documentation?

Rainy Jain: Yes

### Comment Thread 28 {#comment-28}

> MLP Milestones

Aditi Karkhanis: Can we group the deliverables into measurable/Demo able milestones?

### Comment Thread 29 {#comment-29}

> Tech Milestones

Bhubaneswar Bisi: I see these milestones are somewhat like stories.

Can we group related / smaller milestones .. and create a deliverable milestones ?

Nitish Sekar: That's what we intended the section above to be.

Aditi Karkhanis: +1 to bisi

Prashant Brahme: Curious to know how these estimates compare to the OP2 estimates we already have

Nitish Sekar: Discounting the effort required for the chatbot (since that's not covered here and has its own doc), the OP2 doc estimated 144 weeks for MLP. We're estimating 112 here.

Rainy Jain: We still have some open questions and might need to add or subtract few weeks of effort depending on product teams recommendations.
👍 1

### Comment Thread 30 {#comment-30}

> Draft Gantt Chart for Tech Milestones

Aditi Karkhanis: Assuming 6 HC

Milestone 19 is not a part of gantt chart

https://quip.com/UGO9EApgmBW to add breakdown of notification without HC constraint.

Artifact Delivered Row Month over month.


### Other Comments

> Thread 1

Aditi Karkhanis: Will this effort change if more UI tools are discovered ?

Rainy Jain: No. This might change if we realize we need more information from teams and need to update our forms mid way.

---

> Thread 2

Aditi Karkhanis: Can we add the entire scope of access control that we will deliver in 2025 ? My understanding is there will be rollover from Q4 as well. 

If you be good to understand what all are we delivering from entire access control perspective.

---

> Thread 3

Aditi Karkhanis: If I understand this is 4 weeks of one time effort plus on-demand effort from on-calls

Rainy Jain: Yes. This does not include if there are major deviations from current features and support though.

---

> Thread 4

Aditi Karkhanis: Based on your comments this 4 weeks is excluding the work involved with milestone 0 ?

Rainy Jain: Yes.
👍 1

---

> Thread 5

Nitish Sekar: Might have to be pulled forward by a couple of months if Eywa unified CX needs to be federated.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | 8inRAaI20WiA |
| Quip doc | isIkAotX8iBQ |
| Quip doc | A9jmA0XTFQty |
| Quip doc | dTU1AI8jaNiL |
| Quip doc | 4YEPAbRF4tJS |
| Quip doc | dDiFAMshHKuR |
| Quip doc | eDvyAjI9C8Bj |
| Package | LaunchAccelerationApplicationWebsite |
| Wiki page | AWS/SNP/Stratos/Architecture/Microfrontend |
| SIM | fdc0c5a8-0ee0-44c1-bf03-c8bfeadb38ee |
