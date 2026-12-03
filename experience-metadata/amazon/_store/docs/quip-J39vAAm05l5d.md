# DA [💬](#comment-1)Application Migration on Digital Central

| Field | Value |
|---|---|
| Type | Quip document |
| ID | J39vAAm05l5d |
| Project | Federated KB (linked) |
| Words | 8471 |
| Depth | 1 |
| Found from | zUq6A37Plsyc |

## Outline

- Objective
- Digital Central Offerings
  - Why Migrate to Digital Central?
- Migration Approaches: Full Migration vs. Hybrid Integration
- Mental Model For Migration
  - [💬](#comment-11)Core Tenets
  - Migration Decision Dimensions
- [💬](#comment-18)Recommended Applications to Migrate
- Applications with proven workflows:
- [💬](#comment-19)1. SubsHub \(Commerce\)
- [💬](#comment-21)2. DigiCon \(Digital Order Dumper - Ordering\)
- [💬](#comment-22)Journey Consolidation and Migration
- 3. DPMC
- 4. LifeCycle Promotions and Vendisto - [Quip doc fGZ9EAMFFkX]Hesham Darwish [Quip doc fGZ9EAMFFkX] to define journeys \[Section WIP\]
- [💬](#comment-25)5. DPCentral \(Digital Publishing Central - Royalty and Contracts\)
- New Applications Developed in 2025 that must be migrated to DC
- 6. MosaicD \(Digital Test Data Toolkit - QA\)
- 7. Shadow Control Plane \(QA\)
- Conclusion
- Appendix
- Migration Plan
  - Hybrid Integration
  - POCs Required
  - [💬](#comment-30)Data on Existing DA Applications
  - \[1\] Migration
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
  - Comment Thread 31 {#comment-31}
  - Other Comments

## Content

## Objective 
Digital Acceleration currently operates over 40 applications and 50+ external services, functioning as a collection of separate products serving various aspects of the digital commerce system. These applications operate on various technology stacks, hosting platforms, and user experience paradigms. This fragmented approach contradicts DA's strategic vision of operating as a unified product organization, where a single, cohesive platform should seamlessly serve the entire digital commerce ecosystem. By consolidating these applications into one cohesive DA product, we can create a unified platform that seamlessly serves the entire digital commerce ecosystem, strengthening our product centric approach and delivering greater value to our customers. Digital Central (DC) is a unified hub that enables customers to discover DA capabilities through integrated journeys leveraging core capabilities like unified authentication, shared UI components, integrated navigation, monitoring, and modern development framework. We have successfully launched multiple new applications demonstrating the ability to deliver seamless experiences that benefit both customers and development teams. Building on this momentum, we aim to expand DC's scope by migrating additional high-value applications.
​
This document recommends the migration of[💬](#comment-2) high-priority applications representing 100K+ monthly active users across DA clients. [💬](#comment-3)These applications are selected through an evaluation against multiple decision criteria, prioritizing high-value customer experiences towards productization goal, operational efficiency gains, and technical debt reduction. This migration will establish a foundation that enables DA clients to launch and grow their businesses with a standardized and seamless experience.
---
## Digital Central Offerings
Digital Central provides a centralized foundation for DA customer facing applications. It offers:
* **Unified Authentication & Authorization:**Single sign-on experience across all _native \(integrated with DC\)__DA applications_, with consistent permission models.
* **Shared Component Library:**Pre-built, tested UI components that accelerate development and ensure consistency
* **Integrated Navigation:**Seamless transitions between applications without context switching
* **Monitoring and Operational Excellence:**Standardized monitoring and logging with integrated clickstream metric insights.
* **Modern Technology Stack:** Meridian design frameworks to ensure consistency across DA applications.
* **Discoverability:**Centralized catalog of DA capabilities making tools easier to discover and use
* **Documentation**: Dedicated documentation website detailing application use cases, features, and service capabilities, providing customers with self-service resources to understand and leverage DA tools effectively.
* **Parker**: Intelligent assistant integrated with DC, enabling customers to get contextual help, discover relevant tools, and navigate DA capabilities through conversational interactions.
**[💬](#comment-4)Applications Successfully Launched on Digital Central:** Four applications are already launched and serving customers on DC, [💬](#comment-5)these applications include (1) Launch Acceleration, (2) FRK Console, (3) ReGen Console and (4) EYWA Console (as of November ’25)
**[💬](#comment-6)Applications Currently in Development:**(1) Caspian Console (2) DCI Hub (3) IAP Console and (4) Canopy
### **Why Migrate to Digital Central?**
The current fragmented landscape presents several interconnected challenges that impact customers, development teams, and their operational efficiency.
* **Product Strategy Alignment **[💬](#comment-7)DA's current landscape of 40+ applications presents an opportunity to accelerate our product-centric vision through consolidation and integration. Moving to a unified platform will strengthen DA's product identity, enabling us to present a connected suite of capabilities rather than individual tools. By consolidating into Digital Central, we can better align with our productization goals, create seamless user journeys, and deliver integrated value propositions to showcase DA's capabilities as one product.
* [💬](#comment-8)**Redundant Data Management **The current application landscape forces users to repeatedly enter the same information across different systems. For example, customers must manually input identical business information in both LA and DPMC, creating unnecessary duplicate work and increasing the risk of data inconsistencies. This redundancy not only results in duplicated inputs from users but also creates data synchronization challenges.
* **[💬](#comment-9)Fragmented Customer Experience **Users working across multiple DA applications encounter inconsistent experience. Each application has different navigation patterns and interaction models, forcing customer personas to familiarize with different workflows as they move between these applications. There is no unified way to discover available tools and capabilities, leaving customers unaware of solutions that could address their needs. This fragmentation increases cognitive load, slows productivity, and prevents customers from fully leveraging DA's application ecosystem.
* **Development Inefficiency **DA maintains these applications across different hosting platforms including MAWS, using various frameworks each requiring separate security, monitoring, and deployment systems. Development teams repeatedly build common capabilities like authentication, navigation, and UI components because no shared foundation exists. Legacy technology stacks including Struts, Ruby on Rails, and Vanilla HTML require specialized knowledge and are difficult to maintain. This creates security vulnerabilities that must be individually addressed, increases operational burden through framework level security requirements, and forces teams to spend time on maintenance.
---
## Migration Approaches: Full Migration vs. Hybrid Integration
Digital Central proposes two distinct approaches for bringing existing DA applications into DC. **Full Migration** involves completely rebuilding applications using DC's React/Meridian framework, shared components, and integrated infrastructure. This approach is recommended for two key categories of applications. First, applications facing significant technical constraints such as those running on legacy infrastructure (MAWS), using deprecated frameworks (AngularJS, Struts, Ruby on Rails), or carrying substantial technical debt. Second, applications that would benefit from workflow redesign to align with product journeys - for instance, tools that can be integrated into launch experiences (like DPMC) or promotion management flows, where deep integration with other DC capabilities would significantly enhance the user experience.**Hybrid Integration****[Insert Kyle's doc here]** wraps existing DA [💬](#comment-10)applications with Digital Central's navigation (See BumbleBee experience before and after in Appendix) authentication, and discovery while preserving current implementation and infrastructure. Applications become part of the DC ecosystem without requiring complete rebuilds, making this approach suitable for modern applications with specialized UI components and unique interaction patterns. Candidates for hybrid integration include Bumblebee, Odyssey and Trumpet with specialized analytics component which already use modern frameworks.
​
The decision framework in subsequent sections prioritizes applications which require full migration with significant technical debt, legacy infrastructure, or substantial user value from deep DC integration. For hybrid integration we are still evaluating technical feasibility to wrap DC navigation components to existing applications.
---
## Mental Model For Migration 
Our approach to migration decisions is based on maximizing return on investment while minimizing development and operational efforts.
### [💬](#comment-11)Core Tenets
* **Customer Journey Optimization** : Prioritize applications where CX [💬](#comment-12)workflow redesign can create maximum product impact by consolidating fragmented journeys, eliminating redundant data entry, and reducing context switching between applications.
* **User Impact Coverage** : Focus on high-user-volume applications to maximize reach of these improvements, ensuring our migration efforts deliver both immediate customer value and accelerate adoption of DA's unified product vision.
* **Consolidation/Deprecation Through Migration** Leverage the migration process to identify and merge applications with overlapping capabilities, using this transition to Digital Central as a catalyst for reducing product complexity and creating more cohesive, integrated solutions.
* **Leverage Inflection Points:**Migrate applications that already need redesign or architectural changes
* **Right-Platform Strategy:**Not all applications belong on Digital Central (e.g., internal operational tools)
### Migration Decision Dimensions
We evaluated migration candidates across 11 key dimensions adhering to core tenets
* **Application Lifecycle Status**- Is the app deprecating or being consolidated?
* **User Scale & Platform**- What is the MAU and current hosting platform (MAWS/NAWS)?
* **Redesign [💬](#comment-13)Synergy**- Does the app already have paper-cuts which could be fixed through redesign?
* **Technical Complexity**- Does it have specialized components or architecture?
* **Target Personas**- Which customer personas does it serve?
* [💬](#comment-14)**ROI Potential**- What's the expected return on investment?
* **T****echnical Debt**- Is it on deprecated technology or frameworks?
* **Infrastructure Dependencies**- What are the critical MAWS/NAWS dependencies?
* **Integration Opportunities**- Can it be part of integrated customer journeys?
* **Authorization & Security**- Does it have AuthZ gaps or security concerns?
* [💬](#comment-15)DA Productization Goal - Does it support DA's productization strategy? — journey
**What We Don't Migrate:** Migration exclusions fall into three primary categories. First, applications with deprecating future states - this includes tools on deprecation paths (like SPARK suite and Axon Operations Portal merging into FRK) and applications currently undergoing consolidation (such as Lifecycle Promotions + Vendisto). Second, applications that don't cater to DA external users, including internal-only operational consoles (Commerce Console) and low-traffic applications (<50 MAU) that require further evaluation to justify migration investment. Third, modern applications those are already built on current frameworks with appropriate user experiences and require specialized UI components for specific personas (like Trumpet and Odyssey analytics dashboards). **We will also exclude Tier-1 applications from the scope of migration.**
​
**What We Prioritize:** Our migration priorities focus on applications that offer the greatest opportunity for product experience improvements and technical modernization. Tools that already deliver complete user journeys and can be migrated without extensive UX redesign and high impact legacy applications running on MAWS infrastructure with significant user volumes (such as Subs Hub with [💬](#comment-16)100K MAU and DigiCon with 1[💬](#comment-17)0K MAU) represent critical migration targets. We also prioritize applications requiring redesign (like DPMC) for natural redesign opportunities. Additionally, we target applications running on deprecated technology stacks (Struts, Ruby on Rails, outdated Angular) where migration delivers both technical modernization and improved user experience. Special emphasis is placed on applications that can be integrated into unified workflows, eliminating redundant data entry and streamlining customer journeys.
​
**How We Decide:** Our decision framework evaluates applications through multiple lenses to ensure maximum return on migration investment. We assess product impact by examining potential workflow consolidation opportunities, user volumes, and alignment with key personas (operations teams, product managers, analytics users). Technical considerations include infrastructure modernization potential, technical debt reduction, and implementation complexity for specialized architectures. The assessment also combines operational efficiency gains, reduced maintenance burden, and customer experience improvements.
---
## [💬](#comment-18)Recommended Applications to Migrate
This section provides in-depth analysis of the applications recommended for migration to Digital Central, including their current state, strategic value, and expected benefits. These applications deliver maximum ROI through large user bases, critical CX workflows and require redesign for improved customer experience.
## **Applications with proven workflows:**
Tools that already deliver complete user journeys and can be migrated without extensive CX redesign, allowing us to focus migration efforts on technical modernization and integration benefits.
## [💬](#comment-19)1. SubsHub \(Commerce\)
SubsHub is a central debugging platform for subscription, transaction, and plan data that enables users to search and debug subscription activities using multiple identifiers (Subscription ID, Transaction ID, Service Provider ID, Customer/Device ID), manage email templates and triggers, redrive stuck workflows, and monitor SUBEN events. SubsHub serves the traffic of over 100k monthly active across multiple DA clients for X persona . The application currently runs on MAWS based Horizonte infrastructure and uses AngularJS framework for frontend that is approaching end-of-life. Migrating the existing functionalities to Digital Central can help team modernize the infrastructure, reduce risks and provide a better customer experience to DA customers.
​
The team is also working on redesign of application by slicing the [💬](#comment-20)app to expose read only functionalities and moving email template management and stuck workflow redrive functionalities to other DA apps. This initiative gives us a huge opportunity to expedite the development of new application as per DC guidance and re-use DC core functionalities like authentication, navigation, core UI components and metrics. Digital Central team can also provide guidance on structuring of the apps and migration email management and redrive stuck workflows functionalities to either already existing consoles like Launch Acceleration or a common capability console.
​
-- tools exist
## [💬](#comment-21)2. DigiCon \(Digital Order Dumper - Ordering\)
DigiCon serves 10K monthly active users as the primary operational console for troubleshooting digital orders across the DA ecosystem. Operations, support, and engineering teams use DigiCon to investigate order issues, debug payment failures, and track subscription lifecycles. The application provides order metadata, payment instrument details, subscription information, and complete order lifecycle tracking across all regions and payment methods. DigiCon runs on legacy MAWS infrastructure using the Horizonte framework with custom design patterns. Users frequently need to switch between DigiCon and related tools like SubsHub for subscription details, creating context loss during troubleshooting workflows.
​
Migrating to DC modernizes DigiCon's tech stack with React/Meridian components, eliminates MAWS infrastructure dependency, and enables integrated navigation to related operational tools. Users can move between DigiCon and other DC applications without losing context. **Since SubsHub is also migrating to DC, users will be able to seamlessly navigate between order and subscription debugging within the same platform.** This reduces the maintenance burden for the DOX team while improving troubleshooting efficiency.
## **[💬](#comment-22)Journey Consolidation and Migration**
This approach applies when existing applications contain valuable capabilities in fragmented workflows across multiple tools. Rather than migrating applications as-is, we define optimal end-to-end product journeys and extract, consolidate, and integrate relevant features from one or more existing applications.
## 3. DPMC 
DPMC is the primary console for creating and managing digital products, plans, and offers. Product managers use DPMC to configure product metadata, pricing structures, and offer details across marketplaces. It is a crucial component in product launch journey but currently independently from Launch Acceleration, creating a fragmented product launch workflow. Customers must start in LA to create container ASINs, switch to DPMC to populate product and offer details, then return to LA for downstream processes. This creates duplicate data entry, context switching, and data inconsistency risks. DPMC migration to DC is a journey consolidation opportunity. The goal is to integrate DPMC capabilities into Launch Acceleration workflows, creating a unified product launch experience. We are evaluating four integration options [Quip doc 7XpuAj8gJo4l: DPMCDC Collaboration and Strategy WIP] ranging from basic migration to fully embedded experiences where DPMC functionality appears seamlessly within LA, similar to the current Eywa integration. Connected or embedded integration where LA collects product/offer information and coordinates with DPMC systems, eliminates the need for customers to navigate between separate applications and duplicate data entry during product launches.
​
## 4. LifeCycle Promotions and Vendisto - [Quip doc fGZ9EAMFFkX]Hesham Darwish [Quip doc fGZ9EAMFFkX] to define journeys \[Section WIP\]
CALL OUT HERE WOULD BE TIER 1 APP on dc
​
some facts : DA Promotion ownership  
[@venkatnx](https://amazon.enterprise.slack.com/team/U02GDPNMS84)[@kumarxcz](https://amazon.enterprise.slack.com/team/W017SMH6P4L) - Promos UI, [💬](#comment-23)Deals, Vendisto  
[@aaky](https://amazon.enterprise.slack.com/team/U09EU73FWVB)[@askkumar](https://amazon.enterprise.slack.com/team/W017LH7NE3U) - Lifecycle promotions (LCP)  
[@ashokp](https://amazon.enterprise.slack.com/team/W017E524VE2)[@gpsriniv](https://amazon.enterprise.slack.com/team/U03FZSV61TR) - Everest (edited)
​
Lifecycle promotion can be configured in both Promos UI (owned by [@venkatnx](https://amazon.enterprise.slack.com/team/U02GDPNMS84) team) and Everest (owned by [@ashokp](https://amazon.enterprise.slack.com/team/W017E524VE2)). The core backend logic is handled by [@aaky](https://amazon.enterprise.slack.com/team/U09EU73FWVB) team. LCP doesn't have a separate UI. It depends on Everest and Promos UI.
​
Everest is a drag and drop UI to build Customer Marketing Journey. Screenshot for reference below. They have Journeys with very complex branches and multiple nodes. It would take considerable UI effort to migrate it.
​
Migration of [💬](#comment-24)Vendisto to Promos UI is ATL for 2026.
[image: image]​
## [💬](#comment-25)5. DPCentral \(Digital Publishing Central - Royalty and Contracts\)
DPCentral serves **8,200 monthly active users **including****[💬](#comment-26)external publishers and internal teams as the central platform for managing digital publishing operations, providing visibility into Caspian transactional data across business IDs, client IDs, and payment processing workflows. The application enables users to query successful, failed, and stuck transactions, perform bulk file uploads for cost overrides, track request statuses, and manually finalize disbursement buckets for payment processing. DPCentral currently runs on legacy infrastructure and users must navigate between multiple Royalty and Contracts tools for their complete workflow needs. Migrating to[💬](#comment-27) Digital Central addresses these issues through unified navigation across DA capabilities. It also creates synergy with the Caspian Console being developed on Digital Central to unify all Royalty and Contract experiences in a single ecosystem. This improves experience and efficiency for users and DA clients, reduces infrastructure maintenance overhead, and provides DPCentral users a unified contract management ecosystem through Digital Central.
​
## New Applications Developed in 2025 that must be migrated to DC
## 6. MosaicD \(Digital Test Data Toolkit - QA\)
[💬](#comment-28)MosaicD is Digital Acceleration's test data platform serving 150+ teams across Amazon with 1.3M monthly API calls, providing critical testing infrastructure for QA, UAT, and Pipeline Automation across both technical and non-technical teams. Major clients include Audible, Devices, Books, Eero, Ring, Blink, and multiple internal DA teams who rely on MosaicD for regression testing, new feature validation, and production sign-off processes. Currently built on NAWS infrastructure using the Polaris framework, MosaicD is undergoing redesign as part of the Digital Data Provider ReArchitecture program, with plans to deprecate legacy DigitalTestToolKit and establish a modern self-service platform. The application lacks discoverability teams struggle to find and adopt DA's test data capabilities, leading to duplicate effort across digital businesses. Migrating to Digital Central makes DA's test data capabilities easily discoverable to 150+ teams across Amazon through DC's unified catalog, eliminates the current discovery problem where teams can't find existing testing resources and build duplicate solutions, and establishes DA as the go-to platform for digital product testing.
## 7. Shadow Control Plane \(QA\)
Shadow Control Plane provides [💬](#comment-29)an interface for customizing comparison configurations by specifying which fields to exclude from analysis, helping eliminate non-deterministic or irrelevant fields when evaluating differences between production and shadow stacks. The application currently serves teams working on accounting migrations but has planned expansion for next year to include onboarding capabilities, enhanced triggering mechanisms, comprehensive configuration management, and reporting dashboards. Migrating to Digital Central aligns with the team's existing roadmap to expand Shadow Control Plane's capabilities and helps the platform for broader adoption across DA's migration and testing initiatives. This migration also enables Shadow Control Plane application to utilize the DC cross cutting features and shared components as the application expands it feature set.
---
## Conclusion
The migration of above DA applications serving 110,000+ monthly active users to DC represents an investment that improves customer experience, accelerates development efficiency, and modernizes platform infrastructure delivering incremental value throughout 2026. Migration of QA domain applications MosaicD and Shadow Control Plane will unify the QA domain capabilities across DA customers, and DPCentral migration will create synergy with Caspian Console development on DC, unifying core Royalty and Contracts applications on Digital Central.
---
## Appendix
## Migration Plan
||Application to be Migrated|Owning SDM|Alignment Status|Completion Timelines|DC Owner|
|---|---|---|---|---|---|
|1|SubsHub|GMS, Nacho|Aligned for 2026|​|Rainy|
|2|Promos UI|Suresh - L7|PM to reviwe PRFAQ with L8 in week of 12/19|​|Hesham|
|3|Digicon|Bala|Discussion pending|​|Rainy|
|4|QA - Mosaic|Sunil|Aligned for 2026|​|Shashank|
|5|QA - ShadowControlPlane|Karthik|Aligned for 2026|​|Shashank|
|6|DPMC|Viji|Conditional alignment|​|Shashank|

### Hybrid Integration
Digital Central Headers and Navigation on BumbleBee application. Both applications (the header, footer of DC and BumbleBee) exist as autonomous applications with independent deployment pipelines but rendered as a cohesive application when BumbleBee URL is hit. Before and After images for reference,
[image: Screenshot 2025-11-17 at 4.21.13 PM.png][image: Screenshot 2025-11-17 at 4.18.36 PM.png]### Challenges
* Another challenge is to migrate customers from custom domains to DC domain
* Convince teams to use new designs
* Potential application redesign opportunity
* Get Ops loads of these teams to justify annual effort savings post migration
* If business based authorization is sufficient for these applications
* Caspian like AuthZ or custom AuthZ requirements
* Testing challenges
* Sync with Sr SDEs or domain PEs to get their thoughts on migration feasibility, should we do it or not. What are their thoughts on re-design. What will be the ROI of this migration. What persona we are bringing on DC.
* Are there any requirements around bringing Big6 personas on DC or should we target general traffic for all apps - Hesham
### POCs Required
* Server side rendering of Nav and feasibility to inject it on any application
* Cross origin calls from Mons DC amazon.dev domain to amazon.com [internal link removed: site] and identify security concerns
### [💬](#comment-30)Data on Existing DA Applications
​
||
||
||
||
||
||
||
||
||
||
||
||
||
||
||
||
||
||
||
||
||
||
||
||Application Name|Production Link|Beta/Gamma Link|Monthly Active Users|Is Core App|UX - PMs|Operational Tool/Management Console|Domain|Owner|PM POC|Hosting Platform|Presentation Framwork|L8|2026 Roadmap|PE Notes|Launch Journey|Journey|Need DC Capabilities|ROI|To Migrate on DC|Application Code Package|
|1|TERP|[internal link removed: terp-pdx.pdx.proxy]|[internal link removed: terp-uat-pdx.pdx.proxy]|15|No|​|​|finance-automation|asusarla  
  
vijaycd|​|Vanilla UI rendered from MAWS hosts.|Vanilla HTML, CSS, JS|POC moved teams ask Feisal|[Rainy] No AuthZ|George|​|​|​|​|​|​|
|2|Lifecycle Promotion|[internal link removed: promotions-na.corp]|-|900|Yes|​|​|marketing|aaky|​|Horizonte|Katal|POC moved|[Rainy] I believe both will/should be merged [wiki: Starfire / DigitalPromotions / Migration]|Saran|​|​|​|​|​|​|
|3|Vendisto|[internal link removed: vendisto]|-|400|No|​|​|catalog-pricing|raghavia|​|MAWS|Angular|Praveen|​|ssakthiv|​|​|​|​|​|​|
|4|dFrame|[internal link removed: dframe.da]|[internal link removed: beta.dframe.da]|8|Yes|​|​|data-analytics|govinsj|​|NAWS|React, AUI|Praveen|​|Saran|​|​|​|​|​|[package MidasDFRWebApp]|
|5|Odyssey|[internal link removed: odyssey.dccs]|[internal link removed: gamma.odyssey.dccs]|350|Yes|​|​|data-analytics|kkalaive|​|NAWS|Custom|Praveen|​|Saran|​|​|​|​|​|​|
|6|Trumpet|[internal link removed: trumpet.da]|-|250|Yes|​|​|data-analytics|gravinda|​|NAWS|Custom|Praveen|​|Saran|​|​|​|​|​|​|
|7|Bumblebee|[internal link removed: bumblebee.dccs]|[internal link removed: beta.bumblebee.dccs]|4486|Yes|​|​|data-analytics|sivakub|​|NAWS|REACT MUI, Polaris|Praveen|​|Saran|​|​|​|​|​|​|
|8|DOXPlorer|[internal link removed: doxplorer.corp]|-|100|Yes|​|​|commerce|balakrus|​|MAWS|Coral|Ramya|​|Mitul|​|​|​|​|​|[package DOXPlorerUI]|
|9|DigiCon|[internal link removed: digicon]|-|10000|Yes|​|​|commerce|balakrus|​|MAWS|Coral|Ramya|​|Mitul|​|​|​|​|​|[package DigitalOrderDumperWebsiteContent]|
|10|Subs Hub|[internal link removed: subscriptions-na]|[internal link removed: subscriptions-na-beta.integ]|100000|Yes|​|​|commerce|shiwalia|​|MAWS|None|Ratish|[Rainy] No AuthZ|Nader|​|​|​|​|​|[package Yodigonuevo]|
|11|DHUI|[internal link removed: dhui-na]|[internal link removed: dhui.integ]|50|​|​|​|commerce|lirache|​|MAWS|Coral|Ramya|​|Mitul|​|​|​|​|​|​|
|12|MosaicD|-|[internal link removed: toolkit.digital]|100000  
  
10000|Not for DA Customers|​|​|quality-assurance|saahithg|​|NAWS|Polaris|Ratish|[Rainy] This is not on prod|Mitul/Raghav|​|​|​|​|[Rainy] No - app not in prod check with Sunil/Atul|​|
|13|Unified Pricing Console|[internal link removed: console.unified-pricing.dccs]|-|80|​|​|​|catalog-pricing|nkhimac|​|AWS Console Platform|AUI|Praveen|​|ssakthiv|​|​|​|​|​|​|
|14|Digital Pricing Console|[internal link removed: digital-pricing-ui.aka]|[internal link removed: digital-pricing-ui.integ]|170|​|​|​|catalog-pricing|nkhimac|​|HorizonteWebApp|AUI|Praveen|​|ssakthiv|​|​|​|​|​|​|
|15|Shadow Control Plane|[internal link removed: prod.digital-accounting-shadow.da]|-|0 only in 2025|Not for DA customers, shadow testing copy setup.|​|​|quality-assurance|karsun|​|katal|Meridian|Ratish|​|Mitul/Raghav|​|​|​|​|[Rainy] karsun@ can provide more context but most likely it is individual teams setup to copy configs.  
  
Karthik - The app was marked having 0 monthly users in Q4 and Q1 as this was created a little later probably around Q2.  
The purpose of the app is 1. to trigger shadow testing for accounting migrations (specifically for PSAA as of now, but can be expanded to support ARK migrations as well. and 2. To manage shadow testing configurations in terms of what attributes to be excluded from shadow testing.  
The intended users of this are teams that are working on accounting migrations.  
Yes it will be. We have plans next year to expand the control plane to support more options like onboarding, triggering, managing configurations as well as reporting dashboards and the plan is to get this on Digital Central. Though this plan has not been materialized yet as we are still working on wrapping up this year's goal.|​|
|16|DSOA Dashboard|[internal link removed: dsoa-dashboard-iad.iad.proxy]|[internal link removed: dsoa-dashboard.integ]|150|No|​|​|catalog-pricing|pachared|​|MAWS|Custom|Praveen|​|ssakthiv|​|​|​|​|[Shiva] No plan to migrate  
  
Catalog team only uses this tool to get audit history. We also have EVP to get the same. We will have audit history on DC and deprecate the tool/hand it over  
  
[Rainy] Potential redesign candidate|​|
|17|Live ASIN Creator Tool|[internal link removed: digital-asin-creator-iad.iad.proxy]|-|75|​|​|​|catalog-pricing|chakrid|​|MAWS|Custom|Praveen|​|ssakthiv|​|​|​|​|[Shiva] Used for ALC product creation, we moved the functionalities over to DPMC partially and took a pause.  
  
Plan would be to migrate to DC completely and deprecate the tool|[package AsinCreatorToolConsoleWebsiteContent]|
|18|DigiPubConsole|[internal link removed: digital-publishing-console]|[internal link removed: digital-publishing-console.integ]|1500|Yes|​|​|catalog-pricing|elvishkd|​|MAWS|Custom|Praveen|​|ssakthiv|​|​|​|​|[Shiva] Migrate to DC  
  
Scope hasn't been fleshed out yet|[package DigiPubConsoleWebsiteContent]|
|19|DCPQA Dashboard|[internal link removed: dcpqadashboard]|[internal link removed: dcpqadashboard.integ]|500|​|​|​|catalog-pricing|kumrpdmn|​|MAWS|Custom|Praveen|​|ssakthiv|​|​|​|​|[Shiva] Same usage as LiveAsinTool but in Beta. When we move ALC to DC, both tools can be deprecated|​|
|20|DSOA-UserInterface|[internal link removed: dsoa-ui-iad.iad.proxy]|-|75|No|​|​|catalog-pricing|abishiek|​|MAWS|Custom|Praveen|​|ssakthiv|​|​|​|​|[Shiva] Falls under DSOA Dashboard bucket above, we only own this because of our usage in DSOA dashboard. Once we fix that, this tool will be transferrred to appropriate owner|​|
|21|DPCentral|[internal link removed: dpcentral]|[internal link removed: dpcentral.integ]|8200|Yes|​|​|royalty-contracts|tanmapau|​|Horizonte|AUI|Ramya|​|George|​|​|​|​|[Dexter] Our team doesn't own DPCentral  
But we do own dvs-ops reporting portal: [internal link removed: dvs-ops.rta.digital]  
No major work planned  
We might need buId based authorization and by marketplace as well (uncertain if we need more granularity)|[package DPCentralWebsite]|
|22|RA Contract Viewer|[internal link removed: na.prod.caspian-contract-viewer.da]|-|5|Yes|​|​|royalty-contracts|dexterkw|​|katal|Meridian|Ramya|​|George|​|​|​|​|Some major work involved, but we plan on merging existing functionality into Caspian console in the near future.  
It needs buId based authorization as well.|[package RaContractViewerWebsite]|
|23|Caspian Reports|[internal link removed: dvs-ops.rta.digital]|-|100|Yes/Similar to DVS?|​|​|royalty-contracts|dexterkw|​|katal|Meridian|Ramya|​|George|​|​|​|​|​|[package DVSOpsBetaWebsite]|
|24|Caspian Payments|[internal link removed: caspian-payments.royalties.digital]|-|8200|Yes|​|​|royalty-contracts|srijon|​|katal|Meridian|Ramya|​|George|​|​|​|​|​|[package DigitalVendorPaymentsDashboardWebsite]|
|25|Digital MRG Console|[internal link removed: prod.mrg.digital]|-|10|Yes|​|​|royalty-contracts|dexterkw|​|NAWS|Custom/AUI|Ramya|​|George|​|​|​|​|No major work planned, not planning to deprecate in the near future.  
Planning to merge RA contract viewer with MRG Console  
It also needs buId based authorization|[package DSOAUserInterfacesWebsiteContent]|
|26|DVS - Digital Vendor Services|[internal link removed: dvs-ops]|-|100|No|​|​|royalty-contracts|shasans|​|tomcat, MAWS|JSP|Ramya|​|George|​|​|​|​|​|[package CostingAndPaymentOperationUtilities]|
|27|Commerce Console|[internal link removed: commerce-console.da]|-|2000|​|​|​|commerce|balakrus|​|MAWS|Coral|Ramya|​|​|​|​|​|​|[Rainy] - I dont think this should be migrated @ hesham to provide thoughts|​|
|28|Pricing Strategy Configuration Management|DC Tenant|-|-|​|​|​|catalog-pricing|vjsa|​|NA|NA|Praveen|​|ssakthiv|​|​|​|​|​|​|
|29|ReGen Console|DC Tenant|-|-|​|​|​|finance-automation|iriswzy|​|NA|NA|​|​|​|​|​|​|​|​|​|
|30|Launch Acceleration|DC Tenant|-|-|​|​|​|commerce|nitsekar|​|NA|NA|​|​|​|Yes|​|​|​|​|​|
|31|Eywa Console|DC Tenant|-|-|​|​|​|finance-automation|tulima|​|NA|NA|​|​|​|Yes|​|​|​|​|​|
|32|Canopy|DC Tenant|-|-|​|​|​|data-analytics|basalhab|​|NA|NA|​|​|​|​|​|​|​|​|​|
|33|Dochub|DC Tenant|-|-|​|​|​|commerce|kaztahsi|​|NA|NA|​|​|​|Yes|​|​|​|​|​|
|34|FRK Console|DC Tenant|-|-|​|​|​|finance-automation|iriswzy|​|Na|NA|​|​|​|​|​|​|​|​|​|
|35|Stuck Disbursements Dashboard|[wiki: StuckDisbursementsDashboard]|-|200|​|​|​|royalty-contracts|aneeshr|​|QuickSight page embedded in Wiki|Quicksight|​|​|​|​|​|​|​|No|​|
|36|DCI Hub|DC Tenant|-|-|​|​|​|catalog-pricing|vjsa|​|NA|NA|​|​|​|​|​|​|​|​|​|
|37|Caspian Contracts|DC Tenant|-|-|​|​|​|royalty-contracts|srijon|​|NA|NA|​|​|​|​|​|​|​|​|​|
|38|DPMC|[internal link removed: digital-products.corp]|[internal link removed: digital-products.integ]|150|​|​|​|catalog-pricing|shiramac|​|NA|NA|​|​|​|Yes|​|​|​|Migrate to DC|​|
|39|SPARK website|[internal link removed: spark]|-|650|​|​|​|catalog-pricing|vjsa|​|Legacy tech stack using Struts, so N/A|Custom|Praveen|​|ssakthiv|​|​|​|​|[Hesham] Deprecation Path|​|
|40|Spark Utilities|[internal link removed: spark-utilities]|[internal link removed: spark-utilities-v2.integ]|100|​|​|​|catalog-pricing|vjsa|​|Legacy tech stack using Struts, so N/A|Custom|Praveen|​|ssakthiv|​|​|​|​|[Hesham] Deprecation Path|​|
|41|Dash Website|-|[internal link removed: toolkit.digital]|100|​|​|​|quality-assurance|sunilb|​|​|​|​|​|​|​|​|​|​|​|​|
|42|Spark Heimdall|[internal link removed: sparkheimdall-iad.iad.proxy]|[internal link removed: original-cvm-sparkheimdall.corp]|20|​|​|​|catalog-pricing|vjsa|​|Horizonte|Custom|Praveen|​|ssakthiv|​|​|​|​|[Hesham] Deprecation Path|​|
|43|Axon Operations Portal|[internal link removed: axon-ops-na.aka]|[internal link removed: axon-ops.integ]|25|​|​|​|finance-automation|pgaur|​|Ruby on Rails|Ruby on Rails|Ramya|​|George|​|​|​|​|[Hesham] Getting merged into FRK|​|
|44|Everest|[internal link removed: everest]|[internal link removed: everest.integ]|1300|​|​|​|marketing|joseihf  
  
New : venkatnx|​|Angular|Angular|Praveen|​|Nader|​|​|​|​|[Confirmed from Hamir] - Might go outside DA  
  
  
Confirm with venkatnx@|​|
|45|DCI Console|[internal link removed: console.harmony]|[internal link removed: beta.console.harmony]|100|Yes|​|​|catalog-pricing|vjsa|​|Harmony|Meridian|Praveen|​|ssakthiv|​|​|​|​|[Vijay] No, we’re building the next-gen version of this known as “DCI Hub”|​|
|46|Pricing and Selection Gap Dashboard|[internal link removed: pricingselectiongapdashboard.corp]|[internal link removed: original-cvm-pricingselectiongapdashboard-alpha.corp]|162|​|​|​|catalog-pricing|vjsa|​|Spring MVC|Custom|Praveen|​|ssakthiv|​|​|​|​|[Vijay] No - deprecation is in progress|​|

​
impact across Amazon's development ecosystem.
​
​
#### Goal Alignment Status
​
[💬](#comment-31)What applications
||A|B|C|D|
|---|---|---|---|---|
|1|Application|Current Status|Who will Own the workstream/work|Next Steps for Goal Alignment|
|2|​|​|​|​|
|3|SubsHub|-Aligned with subs team on the migration  
- Team working on the mocks|Subs team|Send slack to GMS to confirm we are adding this migration in VP Goal [Aditi]|
|4|DigiCon|-synced with Sushmita, Sneha [Abhi OOTO]  
- Journey we have synced.  
- Effort: 3to 4 months  
- Can we optimize journeys from Digicon and subshub - as of now we couldn't locate it?   
-sync with Bala on their thoughts :[Why: Agentic AI , Subs thing inside DC, ]|​|Synced with Bala. There are No Plans for 2026.|
|5|DPMC|-Aligned on migrating a specific part of the journey into DC|DPMC team|Send email/slack to Heidi/Senthil to confirm on the Goal [Shashank]  
  
-Integration with DC and improvement of Clientexperience(fix D+P),   
  
-DFD: Dec19  
-|
|6|​|​|​|​|
|7|Promos UI, Deals, Vendisto|PR/FAQ for promos Review is happening this week with Ramya []|​|Check on the PR/FAQ with the PM [Shashank]|
|8|Lifecycle promotions|Vendisto was getting migrated into PromosUI, their SDM confirmed this was ATL for 2026.  
So we could have convinced them to move PromosUI to DC.  
But now, PromosUI itself might not live in DA, but they might move to AmazonPromos   
[Everything else is backend service]|​|-Ankita[PM]  
-All aps doing dulicatve tings segmented by use-cases.  
- Fix above: Vendisto deprecation  
  
- Another thing: deep dives with Marketing, drove a POC - PromosAI: How do we take inputs and make it super simple from idea to publishing of promotions: VP Goal: Improve the marketer journey:   
-Above has to be Inetgaret with DC . Right now its on Promos UI - only supports one use-case. Expand it, - marketplace, use-case and clients - success means: accessible through DC, PArkers  
- Ambiguity: How will this work with Vendsto deprecation  
- NextStep: What is the specific thing that we will select for this integration?  
  
[Books: They want to use retail tool, But Ankita looked at it and seems like we still need Digital specific tools for solving for Digital needs]|
|9|Everest|​|​|​|
|10|​|​|​|​|
|11|DP Central  
  
  
Extended scope check -   
  
RA Contract Viewer  
Caspian Reports  
Caspian Payments  
Digital MRG Console  
DVS - Digital Vendor Services|-DP Central is Not fully owned by DA or Caspain team  
-Caspian only owns certain CX workflow inside DPCentral.  
- They need to evaluate if they will be moving this inside DC inside Caspian Payments or not(keep it where it is today).  
  
- outside of DPCentral, there are all these apps/CX workflows with lower userbase - which potentially can move to DC. RA Contract Viewer(separate application) - Engineers did say that they will migrate, for others not so much|​|Check with Nam/Rajesh on their plan. RA Contract Viewer is the only thing we know of that is coming to Caspian Payments inside DC. [Shashank]|
|12|​|​|​|​|
|13|Mosaic|-Aligned with L6 SDM|Mosaic|Send email/slack [Shashank]|
|14|Shadow Control Plane|-Aligned with L6 SDM|ShadownControl|​|
|15|Eywa|​|​|​|
|16|​|​|​|​|
|17|Pricing|- 2 application on DC- confirm their plan for DC productizing  
- 4 application are deprecating - confirm were is this functionality going- if anywhere?  
- 1 is going to move under DC (as new or under existing application.)|​|Check with Deepika on their plan [Aditi]  
Check with Ryan []  
  
-only 2 business support: Books ALC, PV ALC.   
- Functions: What is the price, modeling to adjust set price, monitoring function.  
-across above different tools and UI  
- wrt Books: there is a whole Retail aspect to them, to do it better  
- Ryan is driving what is our larger Pricing strategy. What is DA's role in Pricing - do we lean and grow or do we lean out or some middle ground.   
-Thats why we are not sure.   
-Might be a bit slow:   
- Might not do much.  
-  
  
- Refer here for the lates: DCI & Pricing Console details: DCI & Pricing consoles - DC integration [Quip doc dKJAAiNd2CKe]|

#### Goal Language
Goal language: 2026 Goals : Resources and Guidance [Quip doc bMbAAaU5iE40]
​
Goal Title: Digital Central Post-Launch Business Management Ecosystem Expansion
​
Goal Description: Enhance Digital Central's (DC) post-launch business management capabilities by onboarding X high-impact customer experiences focused on business management operations. This includes complete migration of 6 applications and partial migration of 4 applications that support post-launch activities such as offer management, subscription order operational management, and shadow testing workflows. This consolidation will expand post-launch management activities within DC, complementing existing launch workflow capabilities.
​
Goal Measurement:
* Number of complete application migrations for post-launch management tools (Target: 6)
* Number of partial application migrations for post-launch management capabilities (Target: 4)
​
​
---
VP Goal: [Kingpin goal 1106939]
Sheet1: 2026 Proposed ClientX STeam and VP Goals [Quip doc x5HsAbw1b8zX]
​
---
### **\[1\] Migration**
**SubsHub\(2\):**
​
Subs journey summary shared by dev : To improve the Subscriptions client onboarding experience, we need to resolve the current issue where email onboarding is being handled through SubsHub. SubsHub is designed as a debugging tool, not an onboarding platform, and should not be used by clients for this purpose. The email onboarding process should follow the same pattern as other configuration workflows, such as service provider ID creation and other client-type configurations.
maybe we can write something like : currently SubsHub is coupled with debugging and management journeys, this initiative with decouple the journeys and simplify the SubsHub tool to handle debugging use cases only
​
2 Journeys: Debugging + Email Template Management Onboarding - both will come on DC
(Authorization , Secutiy concerns for write application - Email template vs Read application for Debuging)
​
**DPMC\(1\):**
TK
​
**QA\(1\) **
​
Mosaic: They are going to bring client onboardingID journey. ClientID creation - this is the first steps before they can do anything with Mosaic (to help create testOrders and testSubcriptions). And eventually they will be moving all of it
Camel/ShadowControlPlane: This is still in discussion
​
**Eywa\(1\)**
We are bringing standalone journey into DC
​
**Pricing\(x\) - **
Tk
​
**Royalties/C2P\(1\)**
​
[Digital Central prod page /onboard/summary]
​
​
​
* Launch Journey
* Caspian Contracts
 * [Align on the mapping, support that mapping through Dc, extend authorization to that space, they can use that mapping, then they have CX imporvements]: Application already on DC, to expose application in Nav we have some standards - we have not launched them. [why the miss: We were having discussion in 2025, but we were working in parallel - so we took some short terms solution]: [Digital Central prod page /features/caspian/contracts]
 * Upload Contract documents and view/edit contracts.
​
--
Note: Outside of these new application thta we know of
​
​
​
**Ordering Configuration\(1\) - **Our application is used to create ordering workflows (defining the steps executed when a customer initiates a digital purchase), while Digicon is used to visualize customer orders. SDE POC - tanyaln@
​
A web application providing centralized management and visualization of digital workflow configurations stored in G2S2, enabling teams to view, edit, and govern action catalogues and registries that define runtime execution for KIS-DOX-DCM (Digital Purchase Gateway) operations across Amazon's digital ordering ecosystem.
​
Certain ordering configurations in code, they want Ordering customers to manage it in DC
​
**Marketplace Insights/Midas\(1\) - Goals : **
​
**Royalties Launch Journey**
---
[2] Deliver 4 new DC capabilities (such as Extending Nav Bar and authorization capabilities, core UX components, Federated Knowledge Base Integration, etc ) to accelerate the migrations.
​
[1] NavBar:
DC: we know what we are building
we put Nav and we put some Metric Hooks,
-How many users are on Bumblebee,
-are people going from subshub to Digicon
-multiple telemtery acorss DA application
​
​
[2] authorizationCapabilties:
Caspian + DPMC:
​
DPMC: They need authZ business account/line vs business [Prime vs Prime Channel(Read) and Prime TVOD(Read/Write)]
we handle authorization business(lower level) but not at parent(business linelevel)
we opearte at business level
but we might have requirements to operate at businessLine level for [DPMC]
​
Caspian: they need more granula level -at the Contract level- even lower than business.
​
​
[3] Core UX:
DCI and Ordering teams : they wanted graph component - visualize and users can see
DPMC: Some components which will be re-used
​
​
[4] Federate KB integration
LA, Eywa,
​
[5] Federated Agentic AI integration
​
LA, Eywa
--
Cost:
Server side: Rip apart into server + clientSide and then doing Meridian
ClientSide: Meridian tranformation
​
* We did develop the MCP server with
​
---
​
​
​
​
​
​
​


## Comments

### Comment Thread 1 {#comment-1}

> Application

Shashank Agarwal: Can we add a table for Ownership: Project/Workstream, Deliverable , Owner, Alignment, Timeline

### Comment Thread 2 {#comment-2}

> high-priority applications

Bhubaneswar Bisi: Instead of focusing on 5 perticular apps. Do we want to.categorize types of applications present and give guidance based on types. And then relate it with example (may be these 5 apps) ?

Rainy Jain: Added detailed table in Appendix which is driving these decisions based on categories.

### Comment Thread 3 {#comment-3}

> These applications

Mitul Patel: Can we also take a pass at major clients asks for next year and see if any of the applications will play a major role?

Rainy Jain: Yes that would be great. We did try to ask these teams to provide a high level roadmap or plan for these apps or any critical security risks which may come but having clients asks could also help us prioritize. Are OP1 documents good source of these?

### Comment Thread 4 {#comment-4}

> Applications Successfully Launched on Digital Centra

Hesham Darwish: should we add all the applications on DC? I see we included LA but not others like intake, admin, etc?

Rainy Jain: Sure I'll add them too

### Comment Thread 5 {#comment-5}

> these applications include

Bhubaneswar Bisi: Are we projecting end of 2025 state here. If yes , lets state that. Not sure if IAPConsole and Canopy are launched.

Rainy Jain: Yes will move them to in progress as they are set to launch by 2025 end but we will have this review before

### Comment Thread 6 {#comment-6}

> Applications Currently in Development:

Hesham Darwish: Pricing strategy dashboard is code complete

And we should add the new one "Audit" that we saw earlier this week

### Comment Thread 7 {#comment-7}

> DA

Hesham Darwish: I would state somewhere early here that we are working backwards from our approved product strategy defined in DC PRFAQ and link out the PRFAQ.

### Comment Thread 8 {#comment-8}

> Redundant Data ManagementT

Hesham Darwish: do you want to make it clear that this is for 'onboarding'
👍 1

### Comment Thread 9 {#comment-9}

> Fragmented

Rainy Jain: Yes! I can add it but since we have another doc for DPMC didn't want to skew a lot. Open question : Do we want to add launch related applications merging in this doc in detail as it is valid only for DPMC (I believe thats the only app which should have synergy with LA)

Added a section of data management redundancy above

### Comment Thread 10 {#comment-10}

> applications with Digital Central's navigation (See BumbleBee experience before and after in Appendix)

Rainy Jain: True will add a relatable diagram by super imposing DC Nav on existing application like Bumblebee

Added images in Appendix

### Comment Thread 11 {#comment-11}

> Core Tenets

Hesham Darwish: Flagging out something here - should we have a tenet that Opex for maintaining applications need to decrease by migrating to DC

Rainy Jain: This is a bit tricky as applications still own pipelines but with #4 we are saying if the application is legacy or has a significant tech debt move it. Will add opex aspect to it explicitly

### Comment Thread 12 {#comment-12}

> workflow

Shashank Agarwal: may be CX journeys or CX workflow
👍 1

### Comment Thread 13 {#comment-13}

> Synergy

Rainy Jain: Updated!

### Comment Thread 14 {#comment-14}

> ROI Potential- W

Hesham Darwish: how would we calculate this?

Rainy Jain: Improving CX for number of users of the application and reducing tech debt for devs/teams

### Comment Thread 15 {#comment-15}

> DA Productization Goal-

Hesham Darwish: This is a bit vague - what do we mean bythis?

### Comment Thread 16 {#comment-16}

> 100K MAU

Hesham Darwish: did we double check this number?

### Comment Thread 17 {#comment-17}

> 0K

Hesham Darwish: same- I would double check this

### Comment Thread 18 {#comment-18}

> Recommended

Shashank Agarwal: Let's put the DPMC Application in here: https://quip.com/7XpuAj8gJo4l . With that we would have covered every domain in DA.

Mitul Patel: Another dimension to consider would be if we will migrate this applications as is or rethink their existing structure?

Rainy Jain: We are considering full lift and shift for applications mentioned in this section. For applications which do not require redesign or have specialized components like analytics dashboard in Trumpet/Odyssey we are considering add DC header for cohesiveness but they will exist as is and we will not migrate them fully (atleast in 2026)

Bhubaneswar Bisi: Howe did we got this recomendation?. Any callout from the prioritization model from each team from OP1. I think that would also be critical to decide on this.

Not sure how the UX for Promotions/Vendisto. 

DCQS, & TDGS

We should also evaluate them if we haven't yet looked into yet

### Comment Thread 19 {#comment-19}

> 1. SubsHub (Commerce)

Rainy Jain: Fact checks required - current migration from angular plan

read vs write functionality decision and drivers for it

effort to migrate

where do write functionalities fit now

Stakeholders : GMS, Shikha, Shiva

### Comment Thread 20 {#comment-20}

> app to expose read only functionalities

Shashank Agarwal: I think we can be explicit here is saying that - even for Read- they will be migrating to DC(may be as a vertical app)
👍 1

### Comment Thread 21 {#comment-21}

> 2. DigiCon (Digital Order Dumper - Ordering)

Rainy Jain: Fact checks needed - 2026 plan for Digicon

NAWS migration plan

Potential redesign if needed?

### Comment Thread 22 {#comment-22}

> Journey

Shashank Agarwal: Should we put something like that this will be an iterative journey and may be in the first iteration, these apps/journeys might not truly be connected - but it will be the first step towards going towards our vision

classic example: DPMC might choose this route.

Rainy Jain: Agree with DPMC use-case as it looking more of an outlier but I want to emphasize that this consolidation should be a natural outcome of migration. We can discuss/

### Comment Thread 23 {#comment-23}

> Deals, Vendisto

Shashank Agarwal: I kind of understood the relationship between PromosUI, Everest and LCP. But not really for Deals and Vendisto - may be can discuss in the session

### Comment Thread 24 {#comment-24}

> Vendisto

Shashank Agarwal: is it all internal users for promotions?

Rainy Jain: yes but will confirm again, they mentioned they are not Tier-1 and use Midway auth so assuming all internal

### Comment Thread 25 {#comment-25}

> 5. DPCentral (Digital Publishing Central - Royalty and Contracts)

Rainy Jain: Fact check on external publisher handling, dependency on buId

### Comment Thread 26 {#comment-26}

> external publishers a

Shashank Agarwal: external to Amazon?

nvm, I am guessing they have to be :)

### Comment Thread 27 {#comment-27}

> Digital Central

Shashank Agarwal: Sorry not sure but would DC be accessible to external publishers?
👍 1

Mitul Patel: Would we need additional auth mechanisms and much tighter access control?

Rainy Jain: We will not expose DC to external. Based on discussion with POC they plan to extract internal only functionalities (which are owned by DA team) as a separate application and need buId based authorization in future/

Shashank Agarwal: What happens to external functions?

Rainy Jain: External functions are not owned by DA team so this would be more like slicing and creating independent app owned by DA within DC for these functionalities.

Hesham Darwish: Is their a benefit of having them as a single app from Contract 2 pay standpoint?

Rainy Jain: thats the mental model the SDEs have across these teams but we can discuss do we want to recommend this approach or let these teams decide

### Comment Thread 28 {#comment-28}

> MosaicD

Shashank Agarwal: For this one, I am not sure for what part of the CX/Service interaction do they use the front-end CX vs get/integrate with the service just on the backend.

### Comment Thread 29 {#comment-29}

> an interface

Shashank Agarwal: Is this configuration done on the FE side?

### Comment Thread 30 {#comment-30}

> Data on Existing DA Applications

Bhubaneswar Bisi: Good to see the list with initial details.

### Comment Thread 31 {#comment-31}

> What applications

Shashank Agarwal: [1] Any new applications[2] Re-writing existing applications(because of Ops or anythign else) [3] Identify 3-4 high impactful use-cases which should be built in DC.


### Other Comments

> Thread 1

Shashank Agarwal: Is this for FE or BE? I am guessing in this migration- we are not going to migrate the BE infra , right?

Rainy Jain: Yes, updated to explicitly say FE

---

> Thread 2

Shashank Agarwal: I am not sure about puttin this. I thought Coral was still the most prevalent service framework at the company?

---

> Thread 3

Hesham Darwish: Is this launched?
👍 1

Is this launched?
👍 1

Is this launched?
👍 1

Is this launched?
👍 1

Rainy Jain: yes

yes

yes

yes

Hesham Darwish: Is the criteria here discoverable or just launched? 

We can take it offline but there were feedback on their CX and I was told its for internal DA not for external for now so we aligned on not making it discoverable.

Is the criteria here discoverable or just launched? 

We can take it offline but there were feedback on their CX and I was told its for internal DA not for external for now so we aligned on not making it discoverable.

Is the criteria here discoverable or just launched? 

We can take it offline but there were feedback on their CX and I was told its for internal DA not for external for now so we aligned on not making it discoverable.

Is the criteria here discoverable or just launched? 

We can take it offline but there were feedback on their CX and I was told its for internal DA not for external for now so we aligned on not making it discoverable.

---

> Thread 4

Shashank Agarwal: Actually, tbh, I am not sure what are the CX issues with SubsHub as of today. Like for DPMC - we know the papercuts because of their contracts. but for SubsHub (outside of authN/z) what else

---

> Thread 5

Hesham Darwish: I would tackle it from the vision of DC of one DA product vs the fiction and overhead

Rainy Jain: Updated the narrative please check section above

---

> Thread 6

Rainy Jain: This is specific to apps like (Lifecycle promotions and Vendisto, DPMC and Asin creator apps) these apps are being planned to get merged in existing/new apps.

Hesham Darwish: I actually disagree on this tenet - I think they should use the migration as a way to consolidate
👍 1

Lets discuss

Rainy Jain: Updated the tenets as discussed.

---

> Thread 7

Hesham Darwish: this list is missing the pricing configuration console

Rainy Jain: Marked as in development

Hesham Darwish: no this is a different app than DCI hub

---

> Thread 8

Rainy Jain: Confirm with their stakeholders on plan to merge/deprecate, if they plan not to then we can consider redesign but for few of examples stated above the 2026 scope is not very clear even to SDEs in the team.

---

> Thread 9

Mitul Patel: Isn't part of commerce console valuable for clients as well? such as list of profiles and plugins

Rainy Jain: Yes, we can take this as an exception as this will require redesign. DOT and DOX documentation hosted on Commerce Console is already copied to DC documentation website. We can consider extracting list of profiles and plugins to either a new website or merge with existing console?

---

> Thread 10

Hesham Darwish: missing Productization of DA as one of the main reasons of migration

---

> Thread 11

Hesham Darwish: I think another area is prioritizing entire journeys

For example we are prioritizing DPMC because its the missing piece in the launch journey even though its not the highest traffic

---

> Thread 12

Hesham Darwish: how accurate is this number?

Seems too high tbh
👍 1

Rainy Jain: Skews calculations as well, will check with Nacho

---

> Thread 13

Shashank Agarwal: Curious on what does "Core" mean here? Is it more like you need this at the minimum for using DA to sell subs/ALC

Rainy Jain: Means how important this app is in that particular domain.

---

> Thread 14

Shashank Agarwal: In DC Prod, but not explicitly fully exposed from DC

---

> Thread 15

Shashank Agarwal: In DC Prod, but not explicitly fully exposed from DC

---

> Thread 16

Shashank Agarwal: on deprecation path

---

> Thread 17

Shashank Agarwal: Moving to DC (under DCIHub or some new application)

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | 7XpuAj8gJo4l |
| Quip doc | fGZ9EAMFFkX |
| Quip doc | dKJAAiNd2CKe |
| Quip doc | bMbAAaU5iE40 |
| Quip doc | x5HsAbw1b8zX |
| Package | MidasDFRWebApp |
| Package | DOXPlorerUI |
| Package | DigitalOrderDumperWebsiteContent |
| Package | Yodigonuevo |
| Package | AsinCreatorToolConsoleWebsiteContent |
| Package | DigiPubConsoleWebsiteContent |
| Package | DPCentralWebsite |
| Package | RaContractViewerWebsite |
| Package | DVSOpsBetaWebsite |
| Package | DigitalVendorPaymentsDashboardWebsite |
| Package | DSOAUserInterfacesWebsiteContent |
| Package | CostingAndPaymentOperationUtilities |
| Wiki page | Starfire/DigitalPromotions/Migration/ |
| Wiki page | StuckDisbursementsDashboard |
| Kingpin goal | 1106939 |
