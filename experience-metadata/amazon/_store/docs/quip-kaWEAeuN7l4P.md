# Digital Central Portal Technical Strategy

| Field | Value |
|---|---|
| Type | Quip document |
| ID | kaWEAeuN7l4P |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 13483 |
| Depth | 2 |
| Found from | linked from 00UGAPIaaEmw |

**Doc details as stated in the doc:**

- Author: [Quip doc ZXf9EA7sToz]Timothy Barber [Quip doc ZXf9EA7sToz]
- Reviewer Group / Attendees / Date

## Outline

- Formal DA PE Review
  - Purpose
  - Notes
- Problems
- Architectural Challenges
- Approach
  - Architecture Summary
  - Architectural Benefits
- Outcomes
- Goals
- Appendix #1 DA Client Adoption Metrics
- Appendix #2 Existing framework and their limitations
  - Harmony
  - Evergreen
  - MONS
  - Webpack Module Federation \(WMF\)
  - Federation One \(F1\)
  - Katal Product Suite \(KPS\)
  - AWS Web Toolkit
  - SingleSPA
- Appendix #3: Conceptual Architecture
  - Engine
  - Reference Graph
  - Shell
  - Sideloader:
  - Browser CLI:
  - Logging and Metrics Components:
  - Isolated Component:
  - Scenario Test Harness:
  - Component Test Host:
  - CDK Constructs:
  - BuilderHub Create Templates:
  - Managing Dependencies
  - Component Governance
  - Component Proliferation
  - Component State Management
- Appendix #4: Developing a web app using DAIS.
  - Creating a DAIS Host Application \(Application Host, Pipeline, CDK, and Application Component Package\)
  - Creating an DAIS Package Application \(Pipeline, CDK, and DAIS Package\)
  - Adding a DAIS Package \(standalone package\)
  - Continuous Integration
- Appendix #5: UML Diagrams
  - Host/Shell/Engine interaction
  - Implementing a Host Application
  - Implementing a Component
- Appendix #7: Deployment Details
  - Pipeline Diagram for PHS and Application Hosts
- Appendix #8: Scalability
  - Initial Limitations
- Appendix #9: Digital Central Portal UX Design
- Appendix #10: Project Resources
  - Documents
  - Packages
  - Partner Team Packages

## Content

This document captures the technical strategy to achieve a single unified portal for all DA users called Digital Central.
​
**Skip to Document Content [Quip doc kaWEAeuN7l4P: Digital Central Portal Technical Strategy]**
---
|Draft|Review|Complete|
|---|---|---|

Author: [Quip doc ZXf9EA7sToz]Timothy Barber [Quip doc ZXf9EA7sToz]
PE: [Quip doc NNG9EAjAeGI]Hongtao Chen [Quip doc NNG9EAjAeGI]
TPM: n/a
|​|​|​|
|---|---|---|
|Reviewer Group|Attendees|Date|
|Informal Tech. Review ([early draft](https://amazon.awsapps.com/workdocs-preview/index.html#/document/1532dadad6ad1304a433133b897427cd043fd16ee7fe8d72b4a80b7ac663a770))|arunkn@ (Principal FEE), [Quip doc NNG9EAjAeGI]Hongtao Chen [Quip doc NNG9EAjAeGI], [Quip doc dDU9EAW0jMB]Rayman Aeron [Quip doc dDU9EAW0jMB]|10/17/2023|
|​|​|​|
|​|​|​|

## **Formal DA PE Review  
**
### Purpose
This document outlines a DA wide problem of product proliferation and corresponding solution. The purpose of this review is to
* Set a high bar for justification of any new customer facing experiences or APIs that can not be consolidated into Digital Central.
* Encourage the existing experiences to move toward a single portal as soon as possible in the context of their current business objectives.
### Notes
* ​
---
## Problems
**Customers don't trust DA with their full eCommerce product lifecycle.**
DA Customers interested in selling a digital product must sift through dozens of customer experiences (CX) owned by 20+ teams. This includes websites, applications, scripts, commands, configurations, wikis, manual processes, application programing interfaces (API), service calls, and many other interactions users must engage in to utilize our products. These experiences are confusing, broken, and contradictory; leading to fatigue and frustration from customers. This has contributed to a 9+ month process of discovering and onboarding to DA products. Even experienced customers onboarding subsequent new products or even just changes to an existing product may take 3-6 months to complete. DA is losing trust with our customers, opting instead to build their own solutions and further fragmenting how Amazon executes its digital business. Appendix #1 DA Client Adoption Metrics [Quip doc kaWEAeuN7l4P] shows the current adoption statistics for 30+ of DA’s biggest customers. Clients have opted to use their own solutions rather than DA provided ones in nearly 50% of these use cases.
​
**The CX status quo is expensive.**
Every CX requires a number of resources to manage and maintain it. This takes away from the available capacity of a team to build new features for customers. On average our teams are spending 10-20% of their resources on operations. Much of this falls into either maintaining duplicate resources (domains, CDN’s, etc..), manual processes (doc reviews, onboarding meetings, etc...) or bespoke one-off solutions that make up their customers experience. In all cases, the cost of these experiences can be reduced or eliminated to realize a cost savings across DA.
​
**The current CX landscape is unmaintainable.**
Our CX is typically developed to solve a specific set of use cases. However as the organization has grown and new use cases have been added, these experiences have become challenging to evolve and adapt. This stems from these applications being built in a monolithic manner, catered to the initial set of use cases. Teams looking to build new features within the domain of these applications will build a new application because its significantly easier than extending the monolithic one. Thus proliferating the number of tools and applications that increases organizational cost and creates confusion for customers. In turn this increase in applications and tools results in a growing list of service specific metadata in centralized repositories. Because of the number of entry points for this data, it makes this information error-prone, with configuration errors leading to critical incidents.
## Architectural Challenges
In business terminology this problem is labeled as “Product Proliferation”. It is caused by uncontrolled innovation and leads exactly to the three problems described in this document. In this case, the “uncontrolled innovation” comes from the convergence and divergence of products and organizations over the last 15 years that have led to the creation of DA. The prescriptive solution is to consolidate and integrate products into as few discrete units as possible. For software products, this takes the form of a single UX portal and a minimal set of API’s. We can see this solution in practice in several of the companies most successful solutions such as the retail site (amazon.com [internal link removed: site]) and the AWS Console ([internal link removed: aws]).
​
However, consolidation of products has a tendency to stifle innovation. Leading to frustration and ultimately more proliferation. In order to preserve innovation in such a system, Teams require mechanisms to extend and built on each others work while still independently adapting to their own business requirements. This capability in a system is often referred to as a “federated” or “micro” architecture. A multitude of solutions exist to tackle specific aspects of federated systems. Teams have attempted to build centralized applications from these pieces, yet these efforts have tended to perpetuate and contribute to product proliferation instead of resolve it. This is because many existing internal and external federation solutions (details in the Appendix #1 Existing framework and their limitations [Quip doc kaWEAeuN7l4P]) suffer from common federated architecture pitfalls. While no single solution is plagued by every issue, they tend to exhibit one or more of the following limitations:
* Absence of automated discovery and contribution models during runtime, resulting in tight coupling between hosting and versioning of components via their URLs.
* Insufficient enforcement of strong typing between components, leading to implicit dependencies and the potential for errors.
* A lack of a structured communication layer between components, which hinders the creation of cohesive and integrated user experiences.
* Overly stringent strategic control and rigidly enforced preferences that limit the adaptability and versatility of certain solutions.
* Sub-optimal or outdated choices in web technology, leading to performance bottlenecks that impede scalability.
* Inadequate supporting infrastructure for critical aspects like building, testing, deploying, hosting, CDK (Continuous Deployment and Continuous Integration), and common functionalities, leaving development teams burdened with repetitive and non- differentiating tasks.
A core infrastructure that tackles the entire federation architecture and solves these challenges is essential to solving the above problems above.
## Approach
To solve DA’s product proliferation problem we have built a UX portal called Digital Central [Digital Central digital-central page /] for all of DA’s CX to coexist. This portal is backed by a new federated architecture (DAIS - DA Application Integration System) that preserves and promotes innovation by adhering to the following principals":
* **Loose Coupling:** Develop features with minimal interdependence, allowing them to be rearranged flexibly.
* **Dynamic Architecture:** Create systems that can adapt to shifts in technology and organizational structure.
* **Lightweight Dependencies:** Eliminate reliance on heavy external dependencies, enabling greater agility.
* **Independent Services:** Encourage service owners to take responsibility for their configurations and changes, reducing centralization.
These principals help avoid the federation pitfalls present in other solutions and empowers teams to develop independently, reuse each others work, and integrate seamlessly into the experience.
### Architecture Summary
The DAIS architecture is built around a central "engine," which is a client-side library managing components, basically JavaScript modules. These components go through three main life stages: Loading, Active, and Destruction, managed by the engine to ensure they work smoothly and clean up after themselves. In the Loading stage, components are loaded and
prepared; in the Active stage, they do their main functions and talk to the host application; and in the Destruction stage, they're cleaned up and removed when not needed.
​
The DAIS Shell is the base for the DAIS engine. It decides which components to load first, including an "Application Component" that controls the main layout, and others that handle various functions like finding components, rendering them, supporting sideloading, and more. The architecture uses a component resolver to keep from having to hardcode URLs into the code, making configurations that contain the actual component location. It also uses a contribution model to add new features to an application through a "contribution key" and uses the strategy pattern, which lets a general component depend on additional ones for actual feature creation.
​
DAIS also has extra features and components to smooth out various processes. The Package Hosting Service (PHS) helps manage the work of hosting resources, allowing package publishing, managing the package catalog, and more, all through an API Gateway REST API. The Sideloader component helps resolve components and contributions from other endpoints, allowing client-specific overrides for where components are loaded from, making traditional development and testing easier. Additional tools like the Browser CLI provide a centralized location for different development and testing tools, while Logging and Metrics Components let both hosts and components log events and metrics. The Isolated Component helps integrate existing experiences into new ones by hosting any URL within an IFrame. DAIS also provides many tools and templates to help with developing and deploying applications and packages, including AWS Cloud Development Kit (CDK) constructs and two BuilderHub create templates.
​
DAIS uses an engine to manage components through their lifecycle, a shell to provide a base and manage initial loading, and various additional components and tools to streamline processes and facilitate development and deployment.
​
For a detailed walk-through of the architecture, please see Appendix #2: Conceptual Architecture [Quip doc kaWEAeuN7l4P].
### Architectural Benefits
In addition to solving all of the architectural challenges with other federation solutions, this architecture achieves the following benefits.
​
**Loose coupling between components and consumers**
* The DAIS component resolver queries the package hosting service to get updated component URLs instead of hardcoding them.
* The contribution model allows capabilities to be added via a key without specific implementation knowledge.
* The strategy pattern enables abstract definition of dependencies.
* The side-loading feature allows runtime overriding of component sources.
Together these features enable automated discovery of components at runtime based on configuration, rather than tight bindings between hosting and versioning locations, decoupling components for greater flexibility and automated expandability. For detailed overview on component life cycle, please see Engine [Quip doc kaWEAeuN7l4P] section of Appendix #2
​
**Integrated experiences across components using a structured communication layer**
* Events allow publishing strongly typed messages to subscribed listeners.
* Reactive streams facilitate bidirectional data flows.
* The browser CLI bundles a communication bus for tools.
* Metrics provide insights into all component interactions.
* Lazy loading promotes encapsulation while allowing limited child interactions.
* Backplane API consolidates the service interfaces and standardizes the calling pattern.
Together these mechanisms unify components through consistent, typed, observable communication channels rather than direct couplings, enabling integrated systems that remain modular, promotable, and adaptable over time.
​
**Stylistic and strategic flexibility to enable adaptable and versatile solutions**
* The component model promotes autonomous encapsulation with published contracts.
* Contributions and strategy patterns foster versatility of integrations.
* Config driven discovery facilitates run time configurability.
* The side-loading feature permits environment-based flexibility.
* Events encourage decoupled interactions. At the same time, DAIS maintains governance through its structured loader, standardized packaging, centralized hosting, defined lifecycles, and strict type safety.
This balance enables applications to remain versatile to adopt new technologies while upholding resiliency against fragmentation through its opinionated core, unlocking the ability to flexibly assemble cohesive solutions. For a detailed walkthrough of creating an app and deploying it in an environment, please see Appendix #3: Developing a web app using DAIS. [Quip doc kaWEAeuN7l4P] and Appendix #5: Code Samples [Quip doc kaWEAeuN7l4P].
​
**Ability to swap out its core runtime to adopt new web technologies**
* All of the architecture including key elements such as the engine, shell, component resolver, and side-loader can be substituted.
* The package hosting and metrics pipelines are configurable.
* Events and lazy loading allow phased migrations.
This pluggable approach future-proofs applications against legacy technology constraints, allowing incremental upgrades to emerging standards, libraries, and frameworks with minimal disruption through compartmentalized core facilities and loose component coupling. As such, DAIS enables applications to fluidly evolve across web technology generations, avoiding lock-in to temporary constraints while upholding integrity through strong contracts between components.
​
**Liberation from repetitive tasks and accelerated development velocity**
* BuilderHub templates automate initial setup.
* CLI tools ease packaging.
* The DAIS shell bundles shared facilities.
* Automated pipelines handle testing, versioning and hosting.
* CDK constructs simplify cloud assembly.
* Shared components codify best practices.
This tooling allows teams to solely focus on differentiating logic while upholding consistency, quality and security. With boilerplate extraction and automation across build, test, deploy and hosting workflows, DAIS infrastructure dismantles friction during development, allowing innovators to purely concentrate on advancing customer-facing capabilities. For detailed overview on deployment, please see Appendix #6: Deployment Plan [Quip doc kaWEAeuN7l4P]
## Outcomes
By using this architecture to implement a single experience across DA, we expect to achieve the following outcomes
​
**Increased DA Product Adoption**
By moving all DA experiences into a central portal, we expect to see an increase in the overall adoption metrics for DA products. Of course, this is not enough on its own. We need dedicated thought and design work on how each product fits and flows together and to make sure that additions to the portal do not detract form each other. However, this is been mostly solved with the architecture and designs described in this document.
​
**Reduced Startup Time**
Preparation for a new customer experience takes around 2-4 weeks for an L4/L5 engineer to research technologies, design front end services, review designs in a document, implement pipelines, and create packages before any actual feature development begins. With DAIS and Digital Central, this time is reduced to 10-30 minutes. The boilerplate tasks and decisions are abstracted and the team resources are freed to focus implementation of features that effect their customers.
​
**Faster Feature Development**
Engineers can quickly go through all the steps of making and deploying parts without having to locally deploy the whole application, which saves a lot of time each year and makes the process more efficient.
​
**Improved Collaboration**: Reducing work that doesn’t add unique value lets teams focus more on key business issues and working with other teams. This encourages a workspace where everyone works together on new and important tasks instead of spreading resources thin on general activities. Also, having clear guidelines for adding functionality to a component helps teams work together better, improving overall productivity and innovation.
​
**Enhanced User Experiences**: Allowing engineers from different teams to add to applications without being limited by organizational rules lowers the total number of applications and allows for better integration of components, which makes for a smoother user experience. Making complex workflows simpler across domains is key to improving user satisfaction and engagement.
​
**Lower Operational Costs**
Having the main DAIS team handle the core parts of application functionality keeps operational costs down because this central approach ensures better management of component hosting and provides strong testing and tools. This approach saves money and helps avoid operational problems, ensuring smoother, more reliable development cycle. As a result, resources can be wisely shifted to areas that directly help the business grow and innovate, ensuring a stable and sustainable development environment.
​
These improvements in adoption, startup time, development speed, collaboration, user experience, and cost management enhance our ability to innovate, respond to organizational changes, and ensure satisfying experiences for users while maintaining operational stability.
​
Digital Central has already realized some of the benefits of this architecture in its current incarnation hosted at [Digital Central digital-central page /]. The long term vision for this portal can be found in Appendix #8: Digital Central Portal UX Design [Quip doc kaWEAeuN7l4P]
## Goals
**Deliver MLP requirements for Launch Acceleration  
**
By March 30 2024, We will have the MLP Requirements delivered for the Launch Acceleration Team. This marks the point where the core infrastructure for Digital Central is complete and teams can reliably invest in the platform with a guarantee that we will not actively break infrastructure or contracts. This coincides with the Launch Acceleration teams goal of entering a beta release phase for their features built in digital acceleration.
​
**Deliver Operational Readiness in Q4 2024**
This milestone coincides with the Launch acceleration teams plans to achieve a kingpin goal ([Kingpin goal 763037]) by delivering the new experience for onboarding IAP subscriptions.In order for them to release reliably, Digital Central must be ready for production traffic including AppSec, ORR, and funding/headcount for supporting platform level operations.
​
**Achieve Critical Mass by EOY 2024 \(~5 teams shipping features in Digital Central\)  
**
Digital Central faces the classic “Chicken and Egg” Dilemma. Teams have a need for substantial pre-built components to demonstrate the value of the platform and entice team onboarding, while also relying on the participation of those onboarded teams to generate those components. From the framework side, nearly everything in the framework aside from the engine and shell is built from components in the same way we expect teams to contribute. We believe that having around 5 teams releasing or planning to release diverse features in Digital Central by the end of this year will accomplish this goal.
​
**Total CX Conversion by EOY 2026**
Digital Central provides a remarkably improved experience for developing UX for DA features. For our customers to have the best experience, we believe every team needs to integrate their experiences into the Digital Central portal exclusively. We believe we can achieve this through technical excellence rather than heavy handed organizational dictation. By continuing to enhance the platform, we can make the customer experience and ease of development and innovation so great, that teams within DA will choose to join Digital Central of their own accord to accomplish their business goals faster.
---
---
---
# **Appendices**
## Appendix #1 DA Client Adoption Metrics
The following is a snapshot of the 2024 Adoption Metrics as of 3/19/2024. See this doc for current metrics: 2024 DA Adoption metrics: Adoption Metrics Dashboard [Quip doc NqGaA2v0Dvwj]
||A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|1|#|Business|Royalty Calculation|Vendor Payments|FRK - Accounting|FRK – Finance Health (R4A)|Catalog & Publishing|Pricing|Competitor Monitoring|Customer Discovery, Marketing etc.|Promotions, Bundles and Upsells|A La Carte Ordering|Subscriptions|Content and Device Mgt (MYCD/YMS)|Detail Page (Monera)|Benefit Vending (Entitlement & Fulfilment)|In-App Purchase|Customer Analytics  
(Odyssey)|Changes in 2024 OP1|
|2|1|Prime|No|No|Yes|Yes|Yes|Yes|No|Yes|Yes|Yes|Yes|Yes|No|No|Yes|Yes|​|
|3|2|Prime Video|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|No|No|Yes|Yes|​|
|4|3|Music|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|No|No|Yes|Yes|​|
|5|4|Audible|No|Planned across 2024-2025|Yes|No|No|Yes|No|Yes|Yes|Yes|Yes|Yes|No|No|Yes|Yes|Yes|
|6|5|Books|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|No|Yes|No|Yes|Yes IAP onboarding|
|7|6|Appstore (mobile apps)|Yes|Yes|Yes|Yes|Yes|Yes|No|Yes|Yes|Yes|Yes|Yes|No|No|No|Yes|​|
|8|7|Devices - Echo, Fire TV, Kindle, Fire Tablets|Yes|Yes|Yes|No|No|No|No|Yes|Yes|Yes|Yes|Yes|No|No|No|Yes|​|
|9|8|Amazon kids+|Yes|Yes|Yes|Yes|Yes|Yes|No|No|Yes|Yes|Yes|Yes|No|No|Yes|No|​|
|10|9|Amazon Games Studio|Yes|Yes|No|No|No|No|No|No|Yes|No|No|No|No|Yes|Yes|Yes|​|
|11|11|Digital Software|Yes|Yes|Yes|No|Yes|Yes|No|Yes|Yes|Yes|Yes|Yes|No|No|No|No|​|
|12|12|Digital Video Games|Yes|Yes|Yes|Yes|Yes|Yes|No|No|Yes|Yes|Yes|Yes|Yes*|No|Yes|No|*DSV onboarded to Monera for a Weblab|
|13|14|Twitch, Twitch Fuel|No|No|Yes|No|Yes|Yes|No|No|Yes|Yes|No|No|No|No|No|No|​|
|14|15|IMDB|Yes|Yes|Yes|No|Yes|Yes|No|Yes|Yes|Yes|Yes|No|No|No|No|No|​|
|15|16|Alexa Teams  
Alexa Mobile|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|Yes|No|Yes|IAP onboarding request|
|16|17|Ring Subscriptions|No|No|Yes|Yes|Yes|Yes|No|Yes|Yes|Yes|Yes|Yes|Yes|No|No|No|Ring Subscriptions onboarded to Monera|
|17|18|Blink Subscriptions|No|No|Yes|No|Yes|Yes|No|Yes|Yes|Yes|Yes|Yes|Yes|No|No|No|Blink Subscriptions onboarded to Monera|
|18|19|Amazon photos (Cloud A Drive)|No|No|Yes|Yes|Yes|Yes|No|Yes|Yes|No|Yes|Yes|No|No|Yes|No|​|
|19|21|Merch by Amazon|Yes|Yes|Yes|No|No|No|No|No|Yes|No|No|No|No|No|No|No|​|
|20|22|Monthly Warranties|Yes|Yes|No|No|Yes|Yes|No|No|Yes|No|Yes|No|No|No|No|No|​|
|21|23|Prime Wireless|Yes|Yes|No|No|Yes|Yes|No|No|No|No|Yes|No|No|No|No|No|​|
|22|24|FUSE|Yes|Yes|Yes|No|Yes|No|No|No|No|Yes|Yes|Yes|No|No|No|Yes|​|
|23|25|Falkor|Yes|Yes|Yes|Yes|Yes|Yes|Yes|No|No|Yes|Yes|No|No|No|Yes|No|​|
|24|26|Digital Periodicals|Yes|Yes|Yes|Yes|Yes|Yes|No|No|No|Yes|Yes|Yes|No|No|No|Yes|​|
|25|27|CARE +|No|No|Yes|Yes|Yes|Yes|No|No|Yes|Yes|Yes|No|No|Yes|No|No|​|
|26|28|Guard +|No|No|Yes|Yes|Yes|Yes|No|Yes|Yes|Yes|Yes|No|No|Yes|No|No|​|
|27|29|Amazon Business (Marketplace)|No|No|No|No|Yes|No|No|No|No|No|No|No|No|No|No|Yes|​|
|28|30|Luna (Tempo)|Yes|Yes|Yes|Yes|Yes|Yes|No|Yes|Yes|Yes|Yes|Yes|No|Yes|No|Yes|Onboarded to Discovery|
|29|31|Grocery|​|​|​|​|​|​|​|​|​|​|Yes|​|Yes|​|​|​|Launched in Dec23|
|30|32|Pharmacy|​|​|​|​|​|​|​|​|​|​|Yes|​|​|​|​|​|​|
|31|33|Kuiper|​|​|​|​|​|​|​|​|​|​|Yes|​|​|​|​|​|​|
|32|Digital business adoption|​|18|18|23|15|23|22|5|14|22|21|26|17|4|6|9|13|​|

## **Appendix #2 Existing framework and their limitations**
We explored the following existing framework. Their limitations are summarized below.
### **Harmony**
**Documentation: [internal link removed: console.harmony]
​
Harmony is a application hosting platform bolstering managed deployments and embed-ability. Harmony allows applications to expose actions (essentially a HTML page), which can be embedded into other applications via an IFrame. Applications can communicate with actions through a communications layer built on the [HTML Window Messaging](https://html.spec.whatwg.org/multipage/web-messaging.html#posting-messages) standard.   
  
 Harmony owns the hosting costs for applications and excels at rapid application prototyping and deployment, setting up a new application in minutes through their CLI, but has some caveats that limit its use for feature rich federated applications.
#### ****Limitations****
* No discovery model. To display an Action, you must hard code information about it (location, etc) at build time and deploy your application.
* Actions are implemented using Iframes. This is fine for a couple of elements, but breaks down at scale. While it can vary depending on page contents, IFrames are generally more resource intense alternatives such as dynamic importing. Every IFrame spins up a completely separate window context in the browser instead of just a new execution scope. The communication layer is also more intense as every message must be de-serialized and re-serialized between the host and the IFrame. IFrames should only be used when isolation is truly required to load from an untrusted source.
* No custom domains. Applications live in subdirectories of [internal link removed: console.harmony].
* The inputs/outputs of actions are defined in JSON without strong typing, (This FAQ says coming someday [internal link removed: console.harmony]).
* Every harmony app is required to display the Harmony Navbar. There are exceptions with the approval of the harmony team.
* Every Harmony application, even if it only exposes actions, requires a full frontend application stack. Every library needed in the client is duplicated for each instance of the application within a page.
* The Harmony infrastructure is required for a harmony application. There is no “Breaking out” of harmony once you've committed to it.
### **Evergreen **
**Documentation: ****[internal link removed: evergreen.corp] [internal link removed: evergreen.corp]
​
Evergreen is a federated documentation platform. It enables documentation generated from code and manually written markdown documents from multiple sources to be merged into a single site with common documentation styling. Evegreen provides a variety of markdown widgets for common functionality (such as linking to phone-tool)
#### ****Limitations****
* Only allows deployment of static content. It is not designed for interactive components or forms.
* Evergreen is powered by Harmony. All the disadvantages of harmony also apply to evergreen. However, Evergreen does not support Harmony actions. Only hard coded links between applications are supported.
* Each evergreen documentation site is independent. They may link to each other, but this is done statically at build time.
### **MONS **
**Documentation: ****[wiki: Mons**] [wiki: Mons]
​
MONS is a federated proxy service that sits between the business application and the CDN allowing them to inject client code and link together of multiple independent sites.
​
MONS is Red certified to handle Critical data. The platform provides authentication, authorization, account selection, localization, and the header and footer features. MONS also provides testing frameworks to for testing local code against the frontend or backend without needing to run the other locally. MONS is useful for developing one or more websites owned by individual teams that need to be linked together, but do not cross-application integration of features.
#### ****Limitations****
* Requires each team to still own and maintain a complete independent website including server infrastructure.
* MONS supports only 35,000 TPS across all its sites [wiki: Mons] due to its nature as a web proxy. For a feature rich application with a large user base, this TPS will be consistently throttled. slowing down the application.
* There is no way to discover other page links at runtime. The links must be configured at build time.
* There is no integration between pages other than url parameters.
### **Webpack Module Federation \(WMF\) **
**Documentation: https://webpack.js.org/concepts/module-federation/**
​
Webpack module federation is an industry standard design system built into Webpack for exposing and consuming remote JavaScript modules.
#### ****Limitations****
* WMF is complex. It requires a deep understanding of webpack in both the hosting and component side.
* Must know of remote modules at build-time including precise URL. This is hard coded while compiling the application.
* Suffers from module name collisions as modules have no package or versioning concepts build in.
### **Federation One \(F1\) **
**Documentation: ****Federation One \(F1\)** [Quip doc PpkHAkaPD04C]**;**
​
F1 is a federation solution for Marathon. It is built on top of MONS and MWF with a manual component discovery service. Has the concept of a component registry, but...
#### ****Limitations****
* Lacks versioning of components
* Lacks a contribution model
* Publishing is done manually through a CLI
### **Katal Product Suite \(KPS\) **
**Documentation: ****[internal link removed: katal] [internal link removed: katal]
KPS is a toolset for rapid application development that provides tools to design, build, deploy, localize, log, measure, and test an application. It is the default application solution for Seller Central. This is a good option to build a quick, one off application for a very finite use case.
#### ****Limitations****
* Not a federated solution, Applications must provide their own federation on top of Katal.
* Provides tools, but does not host content.
### **AWS Web Toolkit **
**Documentation: ****[wiki: AWS / DeveloperResources / Console / Widgets / Toolkit] [wiki: AWS / DeveloperResources / Console / Widgets / Toolkit]
AWS Web Toolkit (AWT) is a set of front-end developer tools that can be used to deliver reusable experiences across different AWS consoles. It consists of AWT Lotus, AWT Widgets, and AWT Modules.
​
The toolkit is specifically geared toward the AWS Console. So its not a viable option for use general purposes outside of AWS. It is mentioned here because there are many parallels between the problems of the AWS console and DA. Their strategic decisions can be adequately compared.
#### ****Features****
* Provides a service (AWS Lotus) to manage packages containing widgets and exposes them through a public CDN.
* Widgets are published in versioned packages.
* Supports runtime discovery of widgets via a discovery service
* Strong support for independent deployment and deep integration of components.
* Supports lazy loaded components by default
* Allows widgets to be build with any framework, independent of the hosting application.
#### ****Limitations****
* Cannot host internal components. All packages are publicly exposed.
* Contribution model is limited to executable code modules
* Teams must go through a complex launch approval process
* requires all widgets to consume a common library that ships with each widgets code
* All widgets must be hosted on Lotus.
### **SingleSPA **
**Documentation: **[**SingleSPA**](https://single-spa.js.org/)
Single SPA is an external open source solution for application federation. It uses a static mapping names to URLs at runtime to load components. This is overridable at runtime to pull from the development environment instead the deployed application. Allowing for side-by-side independent development of components against production applications. Special consideration
#### ****Limitations****
* External client framework only, no build, test, deploy support
* Lacks versioning of components and dependencies
* Lacks a contribution model
## **Appendix #3: Conceptual Architecture**
Below is the architectural concepts of the DAIS P&P from a software engineer's viewpoint, detailing its modular structure and core components.
### **Engine**
At the heart of the DAIS P&P lies the "engine," a client-side library responsible for managing component lifecycle and communication. In DAIS, a component refers to a JavaScript module featuring a class as its default export, and its location is identified by the URL of the file containing the module, serving as a unique identifier for the component's type.
​
Components within DAIS can encompass any necessary logic. If a component implements an initialization method, the engine will invoke this method, passing a wrapper of itself to the component. This wrapper enables the component to create additional components or engage in communication with other components within the system.
​
The engine operates by receiving requests to load a component based on a provided component configuration, including the component's location and an optional container element for rendering. This initiation triggers the component's lifecycle, which can be broken down into three primary stages: Loading, Active, and Destruction, each comprising multiple phases. A diagram illustrating this lifecycle is presented below.
[image: DAIS-Component Lifecycle.drawio.png]#### ****Loading Stage****
The lifecycle's loading stage comprises three essential phases: importing, constructing, and initializing. Any failure in these phases results in a loading failure, with exceptions logged and an error component rendered in place. Throughout this stage, a renderer is utilized to display a placeholder experience on the screen.
​
****Importing Phase:**** In the importing phase, a dynamic import operation is used to load the default export of the component's entry point JavaScript file.

```
const { default: component } = await import(url);
```
If a container is specified for loading the component, this operation takes place within a script under a shadow root attached to the container element. This approach encapsulates elements rendered by the component within the shadow DOM. While this encapsulation is a solid starting point, it's important to note that it's not entirely foolproof. DAIS offers an alternative webpack-style loader implementation that prioritizes injecting styles into the shadow DOM instead of the document's head element.
​
****Construction Phase:**** During the construction phase, the DAIS engine utilizes the default export obtained in the importing step to create a new instance of the component. This phase marks the initial opportunity for the component's code to execute logic, although it's worth noting that relying on logic in constructors is generally considered an anti-pattern.

```
const componentInstance = new component();
```
****Initialization Phase:**** The initialization phase invokes the `onDaisComponentInit `method on the component if it's defined. The engine wraps a portion of its functionality into an object and provides it as an argument to this method. It's important to highlight that implementing this method is not mandatory for the component. The component can leverage the engine wrapper to load additional components, subscribe to or emit events, and access information such as the component's ID, type, version, and the container element where it should render. Following this method call, the component can proceed with its own business logic.
#### ****Active Stage****
Following the loading stage, the "Active" stage allows the component to carry out its intended functions. This involves activities such as event subscription, event emission, the loading of additional components, and executing business logic.
​
****Communication Layer:**** DAIS introduces a subscription-based communication layer that facilitates interactions between components and the host application. Components can precisely control the scope of event emissions and subscriptions, which consists of the event type, recipient type, and target. Event types differentiate events, recipient types determine event propagation through the component hierarchy (e.g., bubbling, tunneling, broadcast), and the event target specifies the component for emitting to or subscribing from.
#### ****Destruction Stage****
At a certain point, a component may become unnecessary due to a higher-order component removal or the absence of references from other components. When this happens, the engine initiates the "Destruction" Phase. During this phase, active subscriptions are de-referenced, the component is removed from the reference graph, and it receives a destruction event notification.
​
While a component cannot prevent its destruction, it can utilize the event system to emit an event to all components in a hierarchy, allowing them to declare potentially unsaved data. This pattern can be standardized into a utility library for component use. After the destruction phase, the component should no longer be referenced and can be picked up by garbage collection.
### **Reference Graph**
The engine tracks the relationship between components using a bidirectional graph. Upon creation, each component instance is given an id unique to the client session. This id is used as the nodes of the graph. Creation also triggers the creation of an edge and a reverse edge connecting the id of the calling components node to the id of the created components node. This graph serves three purposes:
* **Directional Event Routing** — Some events should travel in a hierarchical fashion until handled by another component or the end of the hierarchy is reached. This is a standard UI eventing pattern. For example, the ‘click’ event on a button can bubble up to each element in the pages hierarchy. In a similar fashion, events can travel up or down to graphs by setting the events RoutingStrategy to '“Bubbling” (walks reverse edges) or “Tunneling” (walks edges).
* **Garbage Collection** — JavaScript garbage collection is a little different for each browser, but in short an object can only be removed from memory once it is orphaned from the object tree. This can be difficult to trigger. Complex applications often use callback based mechanisms to respond to events within the application and its not always clear when these callbacks should be removed. DAIS removes this ambiguity by emitting events for components to use to know when they are being destroyed (removed from the graph) or when other components are destroyed. DAIS also automatically removes all in-system subscriptions to a component that has been destroyed without any cleanup required by the subscriber.
* **Debugging** — When problems occur, its will be helpful to know that component hierarchy. This can be used to inform engineers on the state of DAIS in an application at a moment in time.
### ****Shell****
The DAIS Shell is a client-side library used by host applications to mount the DAIS engine and specify the initial set of components to load. Typically, this includes a root component known as an "Application Component," responsible for the core layout logic. The configuration also encompasses components providing application-wide functions, such as component discovery, rendering, sideloading support, logging, and routing, tailored for different types of hosts (e.g., web, electron, nodejs).
​
****Component Resolver:**** While components can be hosted from various URLs, hardcoding these URLs into source code tightly couples the caller to versioning and hosting implementations. The component resolver, a DAIS-provided component, abstracts the component's location based on its package name, semantic version, and component name, breaking this coupling and generating a component configuration containing the actual location.
​
****Contribution Resolver:**** DAIS adopts a contribution model to simplify the addition of new features to an application. Instead of the application explicitly listing and rendering features, features are decoratively and lazily added to the application using the contribution model, facilitated by the contribution resolver component. This component resolves features from a "contribution key" to a list of implementations (called "contributions") that match a schema for the key. These contributions are JSON objects matching the schema defined by the contribution key's owner, and they can specify properties necessary for the application to use the contribution, allowing for efficient lazy loading when needed.
​
**Strategy Pattern:** Many DAIS components, including the component and contribution resolvers, adopt the strategy pattern. In this pattern, a generalized component abstracts a feature and relies on additional components to provide the actual feature implementation. The generalized component emits events that provider components, responsible for actual feature implementation, subscribe to. This approach allows the generalized component to express a concept without worrying about technology-specific details, promoting modularity and flexibility in DAIS applications.
​
****Package Hosting Service \(PHS\): ****While the resolvers have the ability to load components and contributions from various sources, it's impractical for teams to manage the operational burden of hosting these resources themselves. Additionally, having multiple endpoints for resource retrieval can complicate search and cataloging operations. To address these challenges, a centralized source for applications to access resources is essential. The Package Hosting Service (PHS) offers four key capabilities for this purpose:
​
****Enabling Package Publishing:**** The process of publishing a package involves placing its files in the appropriate location within the package repository (an S3 bucket). Package locations are consistently structured as /packages/[package name]/[package version], and package structure details are described in the dais.json file. Teams are restricted to write only to their respective package directories (S3 keys) using a resource policy applied to the S3 bucket.
​
****Exposing Package Files:**** A CloudFront distribution is set up in front of the bucket containing package files, enabling the retrieval of these files from application hosts. Midway authentication is implemented through a bindle, and all users of any DAIS application must belong to this bindle.
​
****Exposing The Package Catalog:**** The same CloudFront distribution that exposes package files is configured with limited permissions to provide access to the S3 listing APIs, effectively creating a package catalog. These APIs allow querying for a list of packages by examining the /packages key. Similarly, a list of published versions of a package can be obtained by querying the /package/[package name] key. The component resolver leverages this API (via a provider component) to resolve semantic versions to the closest matching version.
​
****Exposing Contributions by Key:**** To avoid the performance bottleneck of clients querying directory listings and reading dais.json files from each package to extract contribution data, changes to dais.json files across the entire bucket trigger an S3 Event notification, which in turn triggers a Lambda function. This Lambda examines updated dais.json files and updates files with the structure /contributions/[contribution key].json. These files contain arrays of contributions along with metadata indicating the package that provided each contribution.
​
These capabilities are encapsulated behind an API Gateway REST API. Applications authenticate users using their preferred mechanisms (e.g., midway) and then utilize an API Gateway HTTP Proxy. The proxy employs a service identity to authenticate with PHS and passes the user token to PHS, enabling PHS to apply user-specific filters to the package catalog.
[image: DAIS-DAIS Package Hosting Service 2.drawio.png]​
### ****Sideloader:****
The Sideloader is a component that offers priority component and contribution resolution from alternative endpoints in real-time. It operates by maintaining a list of URLs where individual DAIS packages are stored in the browser's local storage. When the component and contribution resolvers emit a resolution event, the Sideloader responds by providing matches from the sideloaded packages. This enables client-specific overrides for component loading sources. Regardless of the package version, sideloaded components always take precedence over any other source.
​
This sideloading capability simplifies traditional application development and testing processes, which often require the entire application or service stack to be loaded or mocked locally. Typically, this setup involves complex configurations, consuming time and requiring specialized knowledge. Sideloading streamlines this process, limiting development and testing setup to only the necessary package containing the component of interest, which can be sideloaded into a production or pre-production live application. Additionally, sideloading serves as a mechanism for previewing, demonstrating, and A/B testing early feature versions before their release into production applications.
### ****Browser CLI:****
Throughout the course of application development, teams often develop their own tools and utilities to streamline testing and development processes. These tools encompass various aspects, including accessibility, security, style scanning, testing utilities for locating or navigating specific application sections, and application configuration. However, it's not ideal for these tools to load when they're unnecessary, as they are usually deployed separately from the application, incurring additional maintenance costs.
​
The Browser CLI is a component that provides a centralized location for housing development and testing tools within an application in a lazy-loaded manner. Upon loading, the Browser CLI attaches itself to window.dev and employs a contribution point to collect potential APIs that can be loaded. Each API can be loaded on demand into a field under window.dev. For instance, the Sideloader component contributes the sideloading API. An engineer can call window.dev.load("sideloading") from the browser console to load this API into window.dev.sideloading. The CLI also offers listing and help methods to facilitate API discovery.
### ****Logging and Metrics Components:****
Logging and Metrics implementations often entail repetitive work. Both application and component owners typically require logging tailored to their respective scopes. Application owners seek a comprehensive understanding of the overall experience, including all components within it, while component owners are primarily concerned with their own components and the components they interact with.
​
The DAIS engine introduces an abstraction that allows hosts and components to log events and metrics using the strategy pattern. These logs and metrics are translated within the engine into emitted events. It's the responsibility of logging and metrics provider components to transmit these events to various destinations (e.g., CloudWatch, S3).
​
DAIS provides default components for writing logs and metrics to the browser console, primarily for debugging purposes. Metrics are also aggregated and accessible through a CLI component when loaded. Another CLI component is available for controlling and filtering which logs are displayed in the console.
​
In the future, DAIS can enhance its functionality by offering default implementations that forward logs and metrics to destinations defined by package and application owners in the Package Hosting Service (PHS).
### ****Isolated Component:****
DAIS includes a component designed to host any URL within an IFrame, enabling communication with the content in that frame via a window messaging wrapper over the engine's eventing system. In simple terms, this allows legacy applications to seamlessly integrate existing complete or partial experiences into new ones with minimal effort.
### ****Scenario Test Harness:****
The scenario test harness is a testing library that provides common operations for quickly loading and navigating within DAIS applications under test. It accepts the application endpoint and a list of sideloaded endpoints to be used during testing. This harness is compatible with Cypress and other UX testing frameworks.
### ****Component Test Host:****
While sideloading simplifies development, it introduces a dependency on a live running endpoint that may occasionally experience issues beyond the control of individual component development teams. It also involves repetitive tasks during development, such as navigating deep within an application to where the component under development is mounted. To mitigate these challenges, DAIS offers a simple host that exclusively loads sideloaded components. Users can configure one of these components to be displayed on the screen. This isolates the component being developed from the rest of the application ecosystem, enabling engineers to focus on their components in isolation. Additionally, it adds an extra layer of confidence by allowing the component to be tested against real applications using scenario tests before its integration into the production environment.
### ****CDK Constructs:****
DAIS streamlines the deployment of applications and packages by providing a set of common AWS Cloud Development Kit (CDK) constructs. These constructs cover various aspects, including publishing, deployment, scenario testing, and end-to-end testing tools.
### ****BuilderHub Create Templates:****
DAIS offers two BuilderHub templates to expedite the development of applications:
* ****DAIS Application Host:**** This template generates packages for a new application host. The application is hosted on CloudFront by default, with the option to specify a custom domain.
* ****DAIS Package:**** This template creates packages for developing new components and contributions. The pipeline is configured with permissions to publish to the Package Hosting Service (PHS) after successfully passing all tests.
### Managing Dependencies
DAIS allow components to establish loose dependencies in a specification mechanism to NPM. This specifier includes the package name, component name, and package version. The version may be variable, such as “^0.1.0” which will match the greatest patch version such as 0.1.2, 0.1.3, 0.1.17, etc. They can also specify “stable“ to return the latest non-pre-release version available or ”latest“ to get the latest version including pre-releases.
​
It is inevitable that with a dynamic version, a team will eventually publish a bad release or make breaking changes. While no system will ever prevent this issue completely, there are a few mechanisms we will use to reduce risk, mitigate impact and self heal when these issues arise.
​
* **Independent pipelines**  
Each teams packages are produced and published in their own independent pipeline. A blocking/breaking issue in one pipeline does not block another teams pipeline. However, if a breaking change or bug has been published, it will be picked up in integrated scenario tests. Its probable that these tests will rightly block the pipeline and cause a cross team issue. However, because the team owns their own pipeline, they have the ability to override the testing steps if they have confidence and urgency to do so.
* **Testing \(Unit, Isolated, scenario, end to end\)**  
Within each teams pipeline, they should gradually build confidence by performing testing with increasing levels of integration with other teams before publishing.
 * Unit testing will test individual classes and code within components. It should be run with 100% coverage and 100% pass rate before changes are allowed into the pipelines version set
 * Isolated testing will load 1 or more components from the team into the isolated hosting environment. This is a special DAIS host that only loads the specified components and provides tools for testing the input/output of components and UI testing.
 * Integrated testing consists of sideloading components from the pipeline against live production host applications and running UI tests.
 * End to End testing is owned and run by the application team. It should be exposed for teams to run on their own using live or sideloaded components. These tests can also be run on a schedule as a canary to detect problems as soon as possible.
* **Fast publishing**  
Each teams owns the quality of their packages. DAIS should never be a blocker to fixing a live site issue quickly. Therefore, we trust teams to do proper checks before publishing their packages and perform only minimal checks when publishing a DAIS package. This brings down the time from publishing a package, to consuming it in live clients to seconds. While this means that bad code will be deployed fast, it also means that fixes may be deployed equally as fast.
* **Automatic rollback**  
DAIS team owns the catalog and tracks application metrics on a per package/version/component level and requires teams to provide CTI information for each publisher. Together, this means that DAIS can smartly recognize that a new version of a component is experiencing substantially more errors than a previous version. Based on some threshold, DAIS can automatically rollback, or provide rollback tools to rollback to a previous version. Rollback in this case would consist of marking the newer version as unstable and instead returning the previous stable version.  
  
The owning team would be notified via a new CTI issue (probably at Sev 2 or 3). If automatic rollback is enabled, the issue will be often mitigated with rollback before the team even sees the ticket. THe team can then take time to properly analyze and correct the issue
### Component Governance
In the immediate future, DAIS has a small number of components that are easy to manage. As the system grows, it will become more difficult to govern component usage and avoid component proliferation (The duplication of functionality across multiple components). These concepts apply not only to the core DAIS infrastructure, but also to components that are common within a given host application.
​
At the heart of component governance is three capabilities:
* **Knowing which versions of packages are in use.**  
DAIS’s built in metrics collection tracks which components are being used. It also tracks which applications and components are creating instances of a given component and which version of the component is being used. These metrics can reliably be used to make decisions about handling governance issues with a given package.
* **Stopping one or more versions of a package from being used, without causing live site issues.**  
The first line of defense is failing forward with a fixed package and encouraging the use of the “stable” tag when specifying which version of a package is desired. The “stable” tag will ensure that the latest non-prerelease version of a package is returned. Contributions are always resolved from the stable version of a package. Combined, this will result in the majority of packages automatically moving over to the desired version automatically.  
  
When a a variable version specifier or tag is not used, the old version will still be in use. The owning team can use the metrics data and registered CTI data to ask (or force) consumers to upgrade. This should be done via a campaign or SIM ticket to the consuming package teams.  
  
The last resort is to follow the SOP for deleting package versions. This is a manual touchpoint for the DAIS on-call and is only allowed when critical security or privacy sensitive issues occur. This process will require the requesting team to own a COE for the incident. Deleting the package version will force the newer version to be returned as the closest match, even if it doesn’t strictly meet the version specifier. This will likely (but not necessarily) break consumers immediately.
* **Preventing bad \(malicious, or just poor quality\) components from being published \(without manual touchpoints or long processes\)**  
  
DAIS doesn't not provide code scanning tools or write tests on behalf of package and application owners. When a package or host is created using the DAIS BuilderHub Create templates, the resulting pipeline will automatically be enabled with CRUX reviews required for all changes. CRUX already has company and organization wide tools to automatically scan code for vulnerabilities and secrets. The pipeline will also be fully prepared to execute multiple layers of testing. A core part of the onboarding of new teams will include an emphasizing the importance of implementing and ownership model of these tests.   
  
Should the need arise, the DAIS team has the tools in place to replace or remove any package for security, privacy, or sever quality concerns. This will require high severity tickets and subsequent COE’s from the owning team to warrant such actions. These tools will be automated in the future to minimize the required touchpoints.
### Component Proliferation
DAIS’s component and contribution model strongly encourages that possible alternative implementations be implemented using the contribution model. This philosophy will necessarily result in more and more packages and components being published to the system over time. Ideally, these package will contain components that can be reused with clear purposes. However, the reality is that we cannot guarantee that teams will implement their packages in such a manner. This proliferation of undifferentiated components will make it difficult for teams to find components they need and in turn result in even more components if teams give up and roll their own version of a feature.  
  
Their is no easy answer to this problem. However DAIS does provide oversight to fight against this tendency.
* **The DAIS Component Catalog** — Every package published to DAIS will be listed in the DAIS documentation website. The listings for each package will be customizable using contributions so that every team has the opportunity to illustrate the purpose and proper use of their components. This will also include keywords and search terms that should point to a given package/component’s documentation page.
* **Ongoing Oversight — **The DAIS team will continually evaluate the packages being published to the catalog. When overlapping features exist, The DAIS team will evaluate the packages and implement or reccomend a course of action to unify the feature set.
* **Documentation and Training on “Mosaic” mentality** — The more teams understand and think about their components as pieces in a mosaic, the less likely that multiple alternative implementations will be needed to address future edge cases. DAIS will provide documentation in the documentation site and opt-in design reviews during office hours to help facilitate this shift in thinking.
### Component State Management
In DAIS, global state is strongly discouraged. Instead, state should be relegated to common component implementations. For example, lets say we want a “theme” setting to be shared throughout an application. The owner of the theme state (likely the application owner) should create a DAIS package that exposes the theme as a property. Consumers of the state should then request the component from the engine when needed using the package name, component name, and a version specifier (like: “^0.1.0“, ”stable“, etc...). The consuming component would then get an existing or new instance of the ”Theme State Component“.
​
The implementation of the theme in the ”Theme State Component“ is decoupled from the consumers. It can use a service, local storage, or any other mechanism to store its value. However, the theme state component should be aware that its state may exist in multiple versions of the component. It is responsible for synchronizing and maintaining this state in a backwards compatible fashion.
​
Ideally, DAIS will provide some basic state management components, on top of which more specialized state components could be implemented. For example, DAIS will implement a Router component that interfaces with the browser URL. Other such components may interface with browser storage, IndexDB, user context from various services, and more.
## **Appendix #4: Developing a web app using DAIS.**
### **Creating a DAIS Host Application \(Application Host, Pipeline, CDK, and Application Component Package\)**
The first step in creating a DAIS powered application is to setup the application host.
* Go to BuilderHub Create [internal link removed: create.hub] and select “Create Application”
* Select “DAIS Host Application”
* Fill out the form including your application name, aws account (for pipeline), domain name, bindle, etc...
* Create the application
* Sync the packages, build and deploy the CDK.
* By default, this package will include a standard application layout using React and Meridian that is ready for contributions to the side menu and top navigation.
### **Creating an DAIS Package Application \(Pipeline, CDK, and DAIS Package\)**
Once an application is created, teams can contribute components by creating DAIS Packages
* Go to BuilderHub Create [internal link removed: create.hub] and select “Create Application”
* Select “DAIS Package” or one of its variants such as “DAIS Meridian Package”
* Fill out the form including your package name, AWS account (for pipeline), bindle, etc...
 * Some package types will ask for the contribution key(s) you want to contribute to. This is defined by the application or component you are contributing to.
* Create the application
* Sync the packages, build and deploy the CDK.
 * The first version of your components are deployed with a pre-release version tag. This means it wont show up in any applications unless the version is updated or the version is explicitly requested by another component. Pre-release contributions only show up from sideloaded packages.
* Develop features and test your components in the package
* Release the package by incrementing the version number to a non pre-release version.
* Continue development of features and integrating with components from other teams. Breaking changes should be developed with a new pre-release version (optionally in another branch) and released in the same way.
### **Adding a DAIS Package \(standalone package\)**
Often, teams will want to split features into separate packages using the same pipeline.
* Go to BuilderHub Create [internal link removed: create.hub] and select “Create Package”
* Select “DAIS Package” or one of its variants such as “DAIS Meridian Package”
* Fill out the form including your package name, bindle, etc...
 * Some package types will ask for the contribution key(s) you want to contribute to. This is defined by the application or component you are contributing to.
* Create the package
* Sync and build the packages
* Update the CDK package from the previous examples to include the new package. (see instructions in the package Read.ME)
* Build and deploy the CDK.
* Develop features and test your components in the package in the same way you would if creating a DAIS Package Application
### **Continuous Integration**
In either example, the template will create a full CI/CD pipeline for the application/package. This includes unit testing, isolated scenario testing, integrated scenario testing, and end to end testing (for host applications). Committing new code to any of the packages created will require unit tests to pass with 100% coverage and sign off by the members of the bindle specified in the create template.
## **Appendix #5: UML Diagrams**
Here are a few UML diagrams depicting the relationships and interactions between various components of the DAIS.
### **Host/Shell/Engine interaction**
[image: Host Init Swimlanes.drawio.png]### **Simplified Architecture Diagram**
* Users interact with a static host application such as `digitalcentral.amacon.com`.
* The website itself will contain only the bare minimum code required to load the DAIS shell and mount the "Application Component"
* The Application Component is any component published to DAIS that the host wants to use as the root of the application.
* The shell configuration will contain a series of component configurations that provide application features such as component/contribution resolution, routing, logging, metrics, developer features, and more. These are called “Core Components”. Generally, the component contained in the default configuration will be adequate for most applications.
* When a component is created, it will receive a reference to the DAIS Engine and can use it to load additional components as required.
* The core component configurations are stored in the application context and can be accessed by any component. Many of these components will interact with each other and with services such as DAIS PHS.
* Engineering teams will use DAIS build tools and the CDK to create pipelines that test, deploy, and publish DAIS packages to the DAIS PHS
* The DAIS PHS is just a repository of packages with special indexing and cataloging features. The initial implementation will be an s3 bucket surfaced through a midway protected CloudFront endpoint.
[image: DAIS-Overview - with steps.drawio.png]### **Sequence Diagrams**
#### **Initializing Host Application**
[image: Host App Init.drawio.png]#### **Lazy Loading A Component**
[image: Lazy Load Component.drawio.png]#### **Resolving Component Configuration**
[image: Resolving Component Configuration.drawio.png]#### **Providing Components \(PHS\)**
[image: Providing Component (PHS).drawio.png]#### **Providing Components \(Sideloader\)**
[image: Providing Component (Sideloader).drawio.png]#### **Loading A Component**
[image: Loading A Component.drawio.png]#### Destroying a Component
[image: Destroy Swimlanes.drawio.png]#### **Consuming Contributions**
[image: Consuming Contributions.drawio.png]#### **Subscribing and Emitting Events**
The eventing system is a core engine functionality. It enables components to communicate in a decentralized manner. In DAIS events are processed occording to configuration of both the subscriber and emitter. Emitters can specify the following fields in the event to specify how the event should be processed:
* `type` — A string uniquely identifying the events type. For example: `myPackage.specialButton.clicked`
[image: Subcribing and Emitting.drawio.png]## **Appendix #6: Code Samples**
The following code samples offer an example of how an engineer might interact with this solution.
### **Implementing a Host Application**

```
import { getDefaultConfiguration, DaisShell } from "@amzn/dais-shell";  
 import { ComponentResolutionConfiguration } from "@amzn/dais-component-resolver";  
  
 (async () => {  
   // Get default configuration including core components  
   const shellConfig = getDefaultConfiguration("[internal link removed: phs.dais]");  
     
   // Load new shell instance (loads all core components  
   const shell = new DaisShell(shellConfig);  
   await shell.load();  
     
   // Mount the application component to the "root" element in the DOM  
   const root = document.getElementById("root");  
   const appComponentConfig: ComponentResolutionConfiguration = {  
     packageName: "@amzn/my-app-components",  
     packageVersion: "latest",  
     name: "App",  
   };  
   const appComponent = await shell.mount(appComponentConfig, root);  
     
   // Thats it. This is all an application needs to host dais components.  
 })();
```
### **Implementing a Component**
#### **Bare minimum example**
The only requirement of a component is that it is a class that is the default export of its module file. As long as this is achieved, the component can contain any business logic necessary.

```
export default class MyComponent {}
```
#### ****Getting an engine wrapper****
Implementing ``onDaisComponentInit`` will give the component an engine wrapper This wrapper is the components interface with the DAIS framework. This method can return ``void`` or ``promise<void>```.` If a promise is returned, the component will not be returned to the caller until the promise completes.

```
import { DaisComponent, DaisComponentEngineWrapper } from "@amzn/dais-engine";  
  
 export default class MyComponent implements DaisComponent {  
   onDaisComponentInit(engine: DaisComponentEngineWrapper): void {  
     // do business logic  
   }  
 }
```
#### ****Failing Gracefully****
A component can fail for any number of reasons and `engine.fail\(\)` provides the means to do this gracefully. Failing gracefully means that failure events will be emitted, the component will be destroyed, and if necessary, replace the content space with an error experience. In this example, we fail the component if a `componentRoot` was not provided by the parent component.

```
import { DaisComponent, DaisComponentEngineWrapper, MissingContainerError } from "@amzn/dais-engine";  
  
 export default class MyComponent implements DaisComponent {  
   onDaisComponentInit(engine: DaisComponentEngineWrapper): void {  
     if (!engine.componentRoot) {  
       engine.fail(new MissingContainerError(engine.ref.type));  
       return;  
     }  
   }  
 }
```
#### Receiving Context
Application context is provided when creating components and from the application host. Components can use this context as a snapshot of state at the time of component creation. The context is indexed with “context keys”, which are just string representing property names. Components can choose to fail if they don't receive expected context.

```
import {   
   DaisComponent,   
   DaisComponentEngineWrapper,   
   MissingContextError  
 } from "@amzn/dais-engine";  
  
 // Strong typing and exporting types is encouraged.  
 // This is the only appropriate build time dependency between components.  
 export namespace Typings {  
   export namespace ContextKeys {  
     export const myContext = "myContext";  
   }  
 }  
  
 export default class MyComponent implements DaisComponent {  
   async onDaisComponentInit(engine: DaisComponentEngineWrapper): Promise<void> {  
     // fetch the context for the context key.  
     const myContext = await engine.fetchContext<string>(  
         Typings.ContextKeys.myContext  
     );  
     // fail the component if we do not receive expected context  
     if (!myContext || typeof myContext !== 'string') {  
       engine.fail(new MissingContextError(engine.ref.type));  
       return;  
     }  
   }  
 }
```
#### Logging Messages
The engine provides a logging abstraction for components. Components can log messages at five levels: Verbose, Debug, Info, Warn, and Error. Warning and Error messages are forced to use standard Error objects so that stack traces can be automatically collected. All other types accept a string message. The actual logging implementation will come from the logging component that the Host application chooses to load.

```
import { DaisComponent, DaisComponentEngineWrapper, DaisEngineError } from "@amzn/dais-engine";  
  
 export default class MyComponent implements DaisComponent {  
   async onDaisComponentInit(engine: DaisComponentEngineWrapper): Promise<void> {  
     engine.log(LogLevel.VERBOSE, `This is a Verbose message`);  
     engine.log(LogLevel.DEBUG, `This is a Debug message`);  
     engine.log(LogLevel.INFO, `This is a Info message`);      
     engine.log(LogLevel.WARN, new DaisEngineError(`This is a Warning message`));  
     engine.log(LogLevel.ERROR, new DaisEngineError(`This is a Error message`));  
   }  
 }
```
#### Tracking Metrics
Similarly, the engine provides a metrics abstraction. Metrics are tracked with a given counter name, numeric value, and context. Metrics context is a collection of keys to string values. It is used to differentiate measurements of the same counter name. The actual logging implementation will come from the metrics component that the Host application chooses to load.

```
import { DaisComponent, DaisComponentEngineWrapper } from "@amzn/dais-engine";  
  
 export default class MyComponent implements DaisComponent {  
   async onDaisComponentInit(engine: DaisComponentEngineWrapper): Promise<void> {  
     engine.track('myCounter', 1);  
     engine.track('myCounter', 1);  
     engine.track('myCounter', 1);  
     engine.track('myOtherCounter', 5.2837, { my: "context" })  
     engine.track('myOtherCounter', 56354, { my: "otherContext" })  
   }  
 }
```
#### Accessing Component Metadata
Metadata about the component instance is available from the engine.

```
import { DaisComponent, DaisComponentEngineWrapper } from "@amzn/dais-engine";  
  
 export default class MyComponent implements DaisComponent {  
   onDaisComponentInit(engine: DaisComponentEngineWrapper): void {  
      // the config used to create this instance  
     engine.log(LogLevel.DEBUG, `${engine.config}`);  
      // our component reference to this instance  
     engine.log(LogLevel.DEBUG, `${engine.ref}`);  
   }  
 }
```
#### Emitting and Subscribing to Events
The engine wrapper provides simple eventing mechanisms for components to communicate with the rest of the application.

```
import {   
   DaisComponent,   
   DaisComponentEngineWrapper,   
   SystemEvents } from "@amzn/dais-engine";  
  
 // Strong typing and exporting types is encouraged.  
 // This is the only appropriate build time dependency between components.  
 namespace Typings {  
   export namespace Events {  
     export namespace Types {  
       export const InterestingEvent = "mypackage.interesting";  
     }  
  
     export interface InterestingEventData {  
       // ... event properties ...  
     }  
  
     export class InterestingEvent   
       extends SystemEvents.SystemComponentEvent<InterestingEventData> {  
       constructor(public details: InterestingEventData) {  
         super(Types.InterestingEvent, undefined, details);  
       }  
     }  
   }  
 }  
  
 export default class MyComponent implements DaisComponent {  
   onDaisComponentInit(engine: DaisComponentEngineWrapper): void {  
     //Subscribe to interesting event  
     const interestingSub = engine.subscribe(  
       Typings.Events.Types.InterestingEvent,   
       (data: Typings.Events.InterestingEventData) => {  
         engine.log(LogLevel.INFO, "This was interesting!");  
         //Unsubscribing is easy and will be automatically done when this   
         // instance is destroyed  
         interestingSub.unsubscribe();  
         engine.log(LogLevel.INFO, "... but now I don't care.");  
       });  
  
     // Emitting events is also easy.  
     engine.emit(new Typings.Events.InterestingEvent({}));  
   }  
 }
```
#### Working with Additional Components
DAIS provides `LazyComponent` to make working with other components simple. Components created with an engine wrapper will be linked to this component in the component reference graph. In short, when this component is destroyed, any child components will also (probably) be destroyed.

```
import { LazyComponent, LazyComponentConfiguration } from "@amzn/dais-component-resolver";  
 import {  
   DaisComponent,  
   DaisComponentEngineWrapper,  
 } from "@amzn/dais-engine";  
 import { type MyOtherComponentType } from './component/otherComponent'  
 import { type Typings } from './types'  
  
 export default class MyComponent implements DaisComponent {  
   async onDaisComponentInit(engine: DaisComponentEngineWrapper): Promise<void> {  
     const config: LazyComponentConfiguration = {  
       packageName: "@amzn/my-package",  
       packageVersion: "^1.0.7",  
       name: "MyOtherComponent",  
     };  
     const lazy = new LazyComponent<MyOtherComponentType>(engine, config);  
     // alternatively, get() can be used as a shortcut to get childRef.instance  
     // we use getRef here so that we can use that ref for event targeting below.  
     const childRef = await lazy.getRef();   
  
  
     // We *can* interact with the child component directly.  
     childRef.instance.functionOnOtherComponent();  
  
  
     // However, eventing is preferred to encourage loose coupling  
     const event = new Typings.Events.InterestingEvent({});  
     event.target = childRef;  
     engine.emit(event);  
   }  
 }
```
#### Destroying Components
Components can also destroy any component they can get a reference to. Generally, this should be used to destroy a child component when its no longer needed. It can also be used for a component to destroy itself after performing some work.

```
import { DaisComponent, DaisComponentEngineWrapper } from "@amzn/dais-engine";  
  
 export default class MyComponent implements DaisComponent {  
   async onDaisComponentInit(engine: DaisComponentEngineWrapper): Promise<void> {  
     // ... same as creating childRef above  
     engine.destroy(childRef.id); // destroy child  
     engine.destroy(engine.ref.id); // destroy self  
   }  
 }
```
#### Rendering Content
In most cases, the component will want to render something into its container. This is a example mounting a React component to the container element

```
import { DaisComponent, DaisComponentEngineWrapper } from "@amzn/dais-engine";  
 import { DaisEngineContext } from "@amzn/dais-react";  
 import React from "react";  
 import ReactDOM from "react-dom/client";  
  
 export default class MyComponent implements DaisComponent {  
   async onDaisComponentInit(engine: DaisComponentEngineWrapper): Promise<void> {  
     const root = ReactDOM.createRoot(engine.componentRoot);  
     root.render(  
       <React.StrictMode>  
         <DaisEngineContext.Provider value={{ engine }}>  
           <MyReactContent />  
         </DaisEngineContext.Provider>  
       </React.StrictMode>  
     );  
   }  
 }
```
#### Consuming Contributions
The following example is a naive implementation of a dashboard using contributions. Each contribution has a header and a list of component names to load form the same package.

```
import {  
   LazyComponent,  
   LazyComponentConfiguration,  
 } from "@amzn/dais-component-resolver";  
 import type {  
   ContributionResolver,  
   ContributionResolutionConfiguration,  
 } from "@amzn/dais-contribution-resolver";  
 import { ShellConstants } from "@amzn/dais-shell";  
 import {  
   DaisComponent,  
   DaisComponentEngineWrapper,  
   MissingContextError,  
 } from "@amzn/dais-engine";  
 import { type ThingContribution } from "./contributions/things";  
  
 // define the contract for the contribution. This type should  
 // be exported so other packages can consume the strong typings  
 export interface DashboardContribution {  
   // In this example we are expecting a  
   // header and a list of component names  
   // from the same package.  
   header: string;  
   components: string[];  
 }  
  
 // similarly, we define and export the interface we expect  
 // the contributed components to implement.  
 export interface DashboardComponent extends DaisComponent {  
   ...  
 }  
  
 export default class MyComponent implements DaisComponent {  
   async onDaisComponentInit(engine: DaisComponentEngineWrapper): Promise<void> {  
     // Get the contribution resolver config from the application context  
     const contributionResolverConfig =  
       await engine.fetchContext<LazyComponentConfiguration>(  
         ShellConstants.ContextKeys.contributionResolver  
       );  
     // fail the component if no contribution resolver config exists  
     if (!contributionResolverConfig) {  
       engine.fail(  
         new MissingContextError(  
           ShellConstants.ContextKeys.contributionResolver,  
           contributionResolverConfig  
         )  
       );  
       return;  
     }  
     const contributionResolver = await new LazyComponent<ContributionResolver>(  
       engine,  
       contributionResolverConfig  
     ).get();  
     const config: ContributionResolutionConfiguration = {  
       contributionKey: "myPackage.contributions.thing",  
     };  
     const contributions = await contributionResolver.resolve<ThingContribution>(  
       config  
     );  
  
     const components: DashboardComponent[] = [];  
  
     contributions.forEach((contribution) => {  
       // add header to DOM  
       const header = document.createElement("h2");  
       header.innerText = contribution.data.header;  
       engine.componentRoot.append(header);  
  
       // add components to the DOM  
       contribution.data.components.forEach((compName) => {  
         // create container element  
         const container = document.createElement("div");  
         engine.componentRoot.append(container);  
  
         // create component  
         const config: LazyComponentConfiguration = {  
           packageName: contribution.data.packageName,  
           packageVersion: contribution.data.packageVersion,  
           name: compName,  
           container: container,  
         };  
  
        const component = (  
           await new LazyComponent<ContributionResolver>(engine, config)  
         ).get();  
  
         components.push(component);  
       });  
     });  
  
     engine.log(LogLevel.DEBUG, `Received ${contributions.length} contributions for the dashboard containing ${components.length} components`);  
   }  
 }
```
## **Appendix #7: Deployment Details  
**
Here is the process of deploying a web app built with the DAIS
​
The P&P libraries are built with NPM Pretty Much Brazil Packages. These are deployed to a production version set that can be consumed by packages and applications in a standard pattern used across Amazon.
​
DAIS PHS and DAIS Applications will utilize 2 environments. These will be labelled BETA and PROD. Applications in both BETA and PROD will point to the PROD endpoint of DAIS PHS to resolve packages. In both cases, thorough testing in BETA will gate deployment to PROD.
### Pipeline Diagram for PHS and Application Hosts
[image: DAIS Pipeline - PHS and Hosts.drawio.png]DAIS Packages are versioned similar to framework libraries with [semantic versioning](https://semver.org/). However instead of deploying to version sets, they are deployed to the PHS’s PROD endpoint. Every commit will auto-increment the patch number of the package version before deploying. PHS will not allow the same version of a package to be deployed twice. consumers will expect breaking changes to increment the major or minor version number. Pre-release versions are only retrieved by applications when specifically requested. This makes pre-release tags a good way to experiment with changes. Intentionally making breaking changes will follow a process similar to:
* Create a new branch for the new major/minor version
* Increment the version in package.json in that branch and add a pre-release tag.
* Add the branch to the existing pipeline
* Once development is complete, remove the pre-release tag to release the changes.
* If maintenance of the old version is not required. Remove the old branch from the pipeline.
The pipeline for DAIS packages will still have 2 stages (BETA and PROD). However, the BETA stage will add a pre-release suffix of “-beta” to the version when deploying to the PHS endpoint. so if the version is “3.2.1” then “3.2.1-beta will be deployed. If the version already had a pre-release tag such as ”4.0.0-experimental” then it would become “4.0.0-experimental-beta”. Once testing is complete with the BETA version, the same package will be published again without the “-beta” suffix.
​
****Pipeline Diagram for Packages****
[image: DAIS Pipeline - Packages.drawio.png]DAIS minimizes the manual touch points where a team cannot self-service their components. While the end goal will be complete automation, the DAIS team’s on-call will need to be involved in two areas.
* **Onboarding** -- For each set of packages that a team want to own, they will need to follow an SOP directing them to update a configuration file in the DAIS PHS CDK repository. This configuration associates the teams CTI with the package name and grants their pipelines AWS account permission to write to the packages folder structure.
* **Deleting a Package Version** — The DAIS teams on-call will follow an SOP to remove a version of of package after it has been published. This will only be performed for critical or security related issues. “Deleting” a package is implemented as a soft delete, moving the package to an “archived” folder in the catalog. Teams are encouraged to make use of Automatic Rollback provided by DAIS and a Fail Forward mitigation strategy (opting to publish a new version that fixes the package)
Outside these touchpoints, The DAIS team does not control the package teams deployment process or what/when files are published. The DAIS CDK Constructs will provide tools to automate the teams pipeline and give them a full CI/CD solution out of the box.
## **Appendix #8: Scalability**
DAIS encourages organic applications that can grow and change over time. A key to this flexibility is the componentization of core infrastructure. As technology and scaling requirements change, DAIS can replace its own core components with alternate versions to address specific scaling challenges. For example, the component resolver by default uses providers for the PHS service and Sideloader. This can easily be substituted or updated for a provider that uses a service worker to cache components across multiple sessions or for a version that points to an alternate PHS implementation using new service technology. Even individual applications can replace these pieces to address their applications special needs.
​
In the same way, the implementation of PHS is decoupled with applications and pipelines through an API. The initial implementation will scale to support hundreds of applications and thousands of packages. However, should these limitations be hit the pieces are easily replaced for more scalable alternatives.
### Initial Limitations
As designed, DAIS is subject to the following scaling limitations:
​
****Max size of compiled package using CDK: ****__5 GB__.
​
The CDK uploads package files as a single compressed file. S3 has a limit of 5GB for this type of upload. It can theoretically be increased to 5 TB with multipart uploading. However packages contain mostly compressed static content. A package is not expected to exceed 100MB.
​
****Max Number of Packages: ****__500K+__
****Max Number of Packages Versions: ****__500K+__
​
S3 does not place a limit on the number of prefixes in a bucket.DAIS takes advantage of this with a `/packages/\[name\]/\[version\]` prefix structure. However, DAIS applications need to be able to list package and versions. S3 paginates this to up to 1000 entries per page. Additional pages means additional calls to fetch all pages and ultimately more processing time per load. DAIS compensates for this by caching the list of packages and package versions for each package during ingestion. This list is a simple JSON array of strings. Assuming an average package name of 50 UTF8 characters and a maximum reasonable simple file size of 150MB, this file can hold ~30 million entries. However, considering that this needs to serialize/serialize quickly in the Catalog Ingestion lambda and resolution API. A noticeable performance impact will be observed at around ~500K entries per file. An indexed solution using Athena or a database should be pursued before this point.
​
****Max Number of Contributions to a Single Key:****_500K+_
​
Contributions are aggregated by the Catalog Ingestion lambda to a single file per key. We will assume the same S3 limitations as above and a generous 1KB for each contribution (most will be less than 100B, simply specifying a component name). With these assumptions, a single contribution file may contain 150MM entries. However, as with packages and package versions, performance issues will start to appear at around 500K entries. A similar indexing solution will need to be explored.
## Appendix #9: Digital Central Portal UX Design
The following UX Designs have been establish for Digital Central and partner teams
​
[DA Client Console First Pass](https://www.figma.com/file/qCeQzrHsixsI46jNcV4UZb/DA-Client-Console_First-Pass?type=design&node-id=59-1022&mode=design&t=ylkoe5dGd4uNFp9X-0)
[Digital Central UX](https://www.figma.com/file/iDRYbu3Iqs0qq4qIBLFF3W/Digital-Central-UX?type=design&mode=design&t=Xp5mBDcw3iRXr7Xz-0)
[Launch Acceleration UX](https://www.figma.com/file/r3hWYNite1MAXnCzsl0GAZ/Launch-Acceleration-UX?type=design&node-id=794-1908&mode=design&t=MJGMadYwXlkJVDyN-0)
[CPAT Payments](https://www.figma.com/file/gDDDwbOs8DAkNp7rOUqEyO/2024_CPAT-Payments?type=design&node-id=0-1&mode=design&t=lzOMDjyS5RLKYeY2-0)  
[Contract Hub](https://www.figma.com/file/gDDDwbOs8DAkNp7rOUqEyO/2024_CPAT-Payments?type=design&node-id=0-1&mode=design&t=lzOMDjyS5RLKYeY2-0)
## Appendix #10: Project Resources
### Documents
DAIS - Overview [Quip doc Vt7oAkaHoDll]
Getting Started with Digital Central [Quip doc 96icAMzJ8bBw]
DAIS 101 [Quip doc rWqjOR8bSUvX] - A series of how-to documents using
DAIS vs Alternate Solutions [Quip doc RB9FA6Rw5gax]
DA Engineering & UX Office Hours [Quip doc xbg0Afr6qZhB]
DAIS: Resources [Quip doc RIBcAioVs5Ui]
DAIS -Roadmap [Quip doc a5JDAal1TCFG]
Search in Digital Central [Quip doc uaBgAe27EiQo]
SOPs [Quip doc CYbhOVQH3JdE]
### Packages
#### DAIS Core Framework
[package DAIS-Engine]
[package DAIS-Shell]
[package DAIS-PackageDefinitions]
[package DAIS-Packager]
[package DAIS-React]
#### DAIS Core Component Packages
[package DAIS-ComponentResolver]
[package DAIS-ContributionResolver]
[package DAIS-Sideloader]
[package DAIS-BrowserCLI]
[package DAIS-Router]
[package DAIS-RouterReact]
[package DAIS-PHSProvider]
[package DAIS-ComponentDecorator]
[package DAIS-ComponentRenderer]
[package DAIS-ComponentRendererEvents]
[package DAIS-ContributionDecorator]
[package DAIS-Meridian]
[package DAIS-Isolation]
[package DAIS-Notifications]
[package DAIS-Logging]
[package DAIS-Search]
[package DAIS-Support]
#### Digital Central Core
[package DigitalCentralCDK]
[package DigitalCental-CoreCDK]
[package DigitalCentral]
[package DigitalCentral-CoreComponents]
#### Package Hosting Service
[package DAIS-PackageHostingServiceCDK]
[package DAIS-CatalogIngestionLambda]
#### DAIS Backplane
[package DAIS-BackplaneAPICDK]
[package DAIS-BackplaneSDK]
[package DAIS-JavaLambdaSDK]
[package DAIS-BackplaneService]
[package DAIS-BackplaneServiceImage]
[package DAIS-BackplaneServiceCDK]
[package DAIS-BackplaneCDKConstructs]
#### Infrastructure
[package DAIS-DNSCDK]
[package DAIS-CoreCDK]
#### DAIS Build Tools
[package DAIS-Build]
[package DAIS-BuildWebpack]
[package DAIS-BuildReact]
[package DAIS-AppDeploymentCDKConstructs]
[package DAIS-PackageDeploymentCDKConstructs]
#### DAIS Templates
[package DAIS-Template-Application]
[package DAIS-Template-Package]
[package DAIS-Template-ReactMeridianPackage]
[package DAIS-Template-CDKPipeline]
[package DAIS-Template-PackagesCDKPipeline]
#### DAIS Example Packages
[package DAIS-ExampleCDK]
[package DAIS-Template-Application]
[package DAIS-ExamplePackage]
[package DAIS-ExampleReactMeridianPackage]
[package DAIS-ExampleComponentsCDK]
[package DAIS-ExampleSearchProvider]
### Partner Team Packages
#### Launch Acceleration
[package LaunchAccelerationConsoleCDK]
[package LaunchAccelerationConsole]
#### Digital Operations Hub
[package DA-CommerceConsoleComponentDeploymentCDK]
[package DigitalOperationsHubDAISSubComponent]
#### Financial Record Keeping
[package DAFRKDAISComponents]


## Links found

| Kind | ID or name |
|---|---|
| Quip doc | ZXf9EA7sToz |
| Quip doc | NNG9EAjAeGI |
| Quip doc | dDU9EAW0jMB |
| Quip doc | NqGaA2v0Dvwj |
| Quip doc | PpkHAkaPD04C |
| Quip doc | Vt7oAkaHoDll |
| Quip doc | 96icAMzJ8bBw |
| Quip doc | rWqjOR8bSUvX |
| Quip doc | RB9FA6Rw5gax |
| Quip doc | xbg0Afr6qZhB |
| Quip doc | RIBcAioVs5Ui |
| Quip doc | a5JDAal1TCFG |
| Quip doc | uaBgAe27EiQo |
| Quip doc | CYbhOVQH3JdE |
| Package | DAIS-Engine |
| Package | DAIS-Shell |
| Package | DAIS-PackageDefinitions |
| Package | DAIS-Packager |
| Package | DAIS-React |
| Package | DAIS-ComponentResolver |
| Package | DAIS-ContributionResolver |
| Package | DAIS-Sideloader |
| Package | DAIS-BrowserCLI |
| Package | DAIS-Router |
| Package | DAIS-RouterReact |
| Package | DAIS-PHSProvider |
| Package | DAIS-ComponentDecorator |
| Package | DAIS-ComponentRenderer |
| Package | DAIS-ComponentRendererEvents |
| Package | DAIS-ContributionDecorator |
| Package | DAIS-Meridian |
| Package | DAIS-Isolation |
| Package | DAIS-Notifications |
| Package | DAIS-Logging |
| Package | DAIS-Search |
| Package | DAIS-Support |
| Package | DigitalCentralCDK |
| Package | DigitalCental-CoreCDK |
| Package | DigitalCentral |
| Package | DigitalCentral-CoreComponents |
| Package | DAIS-PackageHostingServiceCDK |
| Package | DAIS-CatalogIngestionLambda |
| Package | DAIS-BackplaneAPICDK |
| Package | DAIS-BackplaneSDK |
| Package | DAIS-JavaLambdaSDK |
| Package | DAIS-BackplaneService |
| Package | DAIS-BackplaneServiceImage |
| Package | DAIS-BackplaneServiceCDK |
| Package | DAIS-BackplaneCDKConstructs |
| Package | DAIS-DNSCDK |
| Package | DAIS-CoreCDK |
| Package | DAIS-Build |
| Package | DAIS-BuildWebpack |
| Package | DAIS-BuildReact |
| Package | DAIS-AppDeploymentCDKConstructs |
| Package | DAIS-PackageDeploymentCDKConstructs |
| Package | DAIS-Template-Application |
| Package | DAIS-Template-Package |
| Package | DAIS-Template-ReactMeridianPackage |
| Package | DAIS-Template-CDKPipeline |
| Package | DAIS-Template-PackagesCDKPipeline |
| Package | DAIS-ExampleCDK |
| Package | DAIS-ExamplePackage |
| Package | DAIS-ExampleReactMeridianPackage |
| Package | DAIS-ExampleComponentsCDK |
| Package | DAIS-ExampleSearchProvider |
| Package | LaunchAccelerationConsoleCDK |
| Package | LaunchAccelerationConsole |
| Package | DA-CommerceConsoleComponentDeploymentCDK |
| Package | DigitalOperationsHubDAISSubComponent |
| Package | DAFRKDAISComponents |
| Wiki page | Mons** |
| Wiki page | AWS/DeveloperResources/Console/Widgets/Toolkit |
| Wiki page | Mons |
| Kingpin goal | 763037 |
| Figma file | qCeQzrHsixsI46jNcV4UZb |
| Figma file | iDRYbu3Iqs0qq4qIBLFF3W |
| Figma file | r3hWYNite1MAXnCzsl0GAZ |
| Figma file | gDDDwbOs8DAkNp7rOUqEyO |
