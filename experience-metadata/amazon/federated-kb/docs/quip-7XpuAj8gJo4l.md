# DPMC/DC Collaboration and Strategy \[WIP\]

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 7XpuAj8gJo4l |
| Project | Federated KB (linked) |
| Words | 3000 |
| Depth | 2 |
| Found from | linked from J39vAAm05l5d |

## Outline

  - Objective
  - Strategies and Options
  - Risk Mitigation and Dependencies
  - Common DC Concepts/functionalities and Benefits:
  - Appendix

## Content

### **Objective**
To outline the strategy and options for integrating DPMC (Digital Product Management Console) into Digital Central (DC) for 2026 use-cases, while defining its collaboration model with Launch Acceleration (LA).
​
**_\[Note: This is a WIP doc as of now\]_**
​
---
### **Strategies and Options**
_\[Note: The options presented in this document represent a spectrum of high-level integration approaches for incorporating DPMC into Digital Central (DC) and establishing its interaction patterns with Launch Acceleration (LA). These options have been formulated from the perspective of the DC/LA/DPMC integration, acknowledging our limited visibility into DPMC's internal architecture and customer experience nuances._
_The intention in presenting these options is to illustrate the range of possibilities available for integration, from basic incorporation to full embedding, while recognizing that the final implementation may need to be adjusted based on deeper insights into DPMC's architecture and constraints. We want to ensure that neither DC nor LA architectural patterns become blocking factors in achieving the desired integration, and that there is flexibility in how we approach this collaboration._
_These options should serve as conversation starters and strategic frameworks rather than definitive solutions, allowing for refinement and adaptation as we gain better understanding of DPMC's systems and requirements.]_
​
​
**Option1: True Lift and Shift, Disjointed LA/DPMC \[O1\]**
[image: Screenshot 2025-11-10 at 10.43.28 AM.png]​
​
This represents the most basic integration approach - simply moving DPMC into the DC ecosystem while keeping everything else largely the same. This option prioritizes minimal disruption over system improvements, making it the most straightforward but least transformative choice.
​
Detailed Implementation: The frontend implementation involves taking the existing DPMC frontend user experience and translating it to DC using corresponding Meridian components, maintaining the same functionality but within the DC framework. The backend system remains completely unchanged, continuing with the current set of integrations, contracts, and associated advantages and limitations.
​
The LA and DPMC integrations and wiring remain independent, with no connection between the two systems. This results in customers having to enter duplicate information across both platforms, such as Plan Details.
The LA customer experience journey follows a specific path: LA passes information (including merchantId, GL, marketplace, and namespace) to DA Catalog through the Rosetta workflow. DA Catalog then creates the artifact containers, specifically six ASINs - three in beta and three in production, following the Parent → Term → Tier structure. These serve as container ASINs only. Customers must then navigate to DPMC to populate these container ASINs with actual product and offer values. Following this, customers return to LA to complete their onboarding journey, as LA requires the DPMC step for subsequent Eywa and Monera processes.
Key Impact:
* Minimal technical risk
* Quickest implementation timeline
* Maintains existing pain points in customer experience
* No improvement to system efficiency
​
​
**Option2: Improved DPMC, Disjointed LA/DPMC \[O2\]**
[image: Screenshot 2025-11-10 at 10.45.09 AM.png]​
This option takes the integration a step further by not just moving DPMC but also improving its core functionality. While systems remain separate, the DPMC experience itself becomes significantly better for users through enhanced validation and error handling.
​
Detailed Implementation: This option involves recreating the current DPMC user journeys in DC using Meridian-based components while simultaneously rewriting the existing contracts and integration patterns to address current DPMC limitations. Specific improvements include implementing early-stage validations to preemptively identify disallowed inputs, rather than failing after extended processing times. The system will provide more detailed failure information and resolution steps, replacing the current practice of directing users to extensive SOPs.
​
The LA and DPMC integrations remain independent, maintaining separate systems. The LA customer journey remains identical to Option 1, while the DPMC customer journey becomes more user-friendly due to the optimized contracts and improved error handling.
​
Key Impact:
* Enhanced user experience within DPMC
* Improved error handling and validation
* Maintains system separation
* Better customer feedback mechanisms
​
**Option3: Improved DPMC, Connected LA/DPMC \[O3\]**
​
[image: Screenshot 2025-11-10 at 10.45.43 AM.png]​
This option introduces true system connectivity while maintaining separate interfaces. It represents a significant step toward integration, allowing systems to share data while maintaining their distinct identities. This balance of integration and independence offers substantial customer experience improvements without complete system overhaul.
Detailed Implementation: This option maintains the same frontend and backend improvements as Option 2 but introduces connectivity between LA and DPMC. While the frontend interfaces remain separate, LA can now collect Product/Offer/Other information required by DPMC during the business/product launch process, eliminating the need for redirection to DPMC.
The backend systems share information through integrated workflows. For example, LA passes the necessary Product/Offer information to DPMC through the Rosetta workflow, enabling container creation with actual values needed for ASINs/Offers. Customers retain direct access to DPMC for product and offer management.
​
Key Impact:
* Reduced duplicate data entry
* Streamlined workflows
* Improved data consistency
* Better system integration while maintaining separate interfaces
​
​
**Option4: Improved DPMC, Connected-Embedded LA/DPMC \[O4\]**
​
[image: Screenshot 2025-11-10 at 10.46.17 AM.png]​
​
This is the most streamlined/integrated approach, creating a truly unified experience for users. It represents the optimal customer experience where DPMC functionality appears seamlessly within LA, similar to the successful Eywa integration model.
​
Detailed Implementation: The frontend maintains the improvements from Option 2, but DPMC journeys and pages are now embedded within LA specifically for the Business/Product creation process. While DPMC maintains ownership of these pages and components, the customer experiences them as part of a single, unified application, similar to the current Eywa pages within LA. The backend systems maintain robust information sharing as customers navigate through their respective consoles. The product creation experience becomes seamless, with DPMC functionality appearing as a natural extension of the LA interface.
​
Key Impact:
* Seamless user experience
* Complete elimination of context switching
* Fully integrated workflow
* Optimal customer journey
​
---
### Risk Mitigation and Dependencies 
* For 2026 use-cases, we will not take a dependency on BPCS
* For 2026 use-cases, we will not take a dependency on SubPop
### **Common DC Concepts/functionalities and Benefits: **
****\[1\] Unified UX using Meridian****  
 A key tenet of Digital Central is to deliver a cohesive user experience as customers navigate the many services offered by the organization. To realize this, Digital Central leverages Meridian framework as the preferred solution for rendering the user interface components. Meridian is a collection of design tools and reusable coded components with clear standards - that can be assembled together to build any number of applications.
​
****2\] Federated Applications using Mons****  
 Our mental model for Digital Central wiring is to adopt a federated architecture - where individual tenant teams will own and maintain their federated applications. Digital Central employs Mons framework for enabling application-level federation. Mons is designed to be agnostic of the hosting-framework, allowing it to seamlessly route to and host applications built on diverse underlying frameworks. Mons also serves as Digital Central’s Logic layer for common site-wide concerns including- **Scalability**: Provides Multi tenancy - which allows every path, infra, pipeline to be owned by different team/services – as such, it is much easier to scale. **Reverse Proxy**: Mons is a reverse proxy engine and helps a website owner route the request that comes to Mons to a specific back end based on mons config modules. **Page Composition**: Header/Footer can be provided by the same service and Mons enables us to ensure that these elements are consistently applied across all paths within a website. This allows us to have a consistent user experience across a website. **Consistent Customer AuthN & AuthZ** : Mons will ensure that we have the same customer identity being injected to all the pages on Digital Central.
​
****\[3\] Hosting Framework for Digital Central using Katal Build Deploy****  
 For hosting Digital Central, we use Katal Build and Deploy tool. This is one of the many offerings from the Katal Product Suite (KPS) - it enables us with a pipeline that automatically builds, packages, deploys, tests, and releases new code changes using continuous delivery best practices. Katal application is hosted on the CloudFront [internal link removed: aws] CDN from AWS - which replicates the static assets (HTML files, JS, CSS, string resources, images, etc.) globally, enabling users to download these with minimal latency and packet loss, & reduce download times.
​
****\[4\] Tenant Apps: Hosting Framework and App onboarding Guidance: ****
Our strong recommendation for hosting Digital Central tenant’s single-page applications (SPAs) within the Digital Central ecosystem is to leverage the Katal Build and Deploy platform. This solution has been thoroughly vetted and is the preferred option (covered above). However, we do recognize that individual tenant teams may have specific needs or preferences, and therefore we afford those teams the freedom to explore alternative hosting solutions, so long as they ensure compatibility and integration with the Mons framework that underpins the Digital Central architecture.   
 Extending from the above mental model, Digital Central team has also published a detailed Digital Central Onboarding Guide [wiki: DigitalAcceleration / ClientX / DigitalCentral / Onboarding] to the prospective tenants. This onboarding is very lightweight - which should only require one SIM intake to the Digital Central team to get a quick consultation and the necessary permissions to create Mons routing configuration. If the tenant team decides to use Katal Build and Deploy for hosting their application - the Digital Central team can provide guidance on this setup as well - and the team should be able to complete the wiring within 1 week.
​
****\[5\] Digital Central Generic Components:****
For continuing to build on Meridian and develop commonly used components - Digital Central actively solicits contributions from our user community. We welcome and encourage inputs from designers and developers to enhance the system for our entire customer base. If a team has the capacity to develop an idea/module, we will provide a process to facilitate such contributions. Our Mental model for deciding if we should import or build a generic component in Digital Central:
* Adhere to the vision: The component  needs to be consistent with Digital Central tenets and vision
* Uniqueness: The component should  provide a unique function and not just replicate an existing functionality
* Usefulness: The component/pattern  should be useful and applicable across multiple DA tenant teams
* Ownership: All common components and  contributions - whether design assets, code, or documentation, will be  owned and maintained by the Digital Central team to ensure consistency and  quality across our platform. As such, contributions must adhere to the  same high standards we uphold for our offerings to all Digital Central  customers.
​
We have already started with a central repository for these types of components here in DigitalCentralAppCoreComponents [package DigitalCentralAppCoreComponents].
​
**\[6\] Access Control:**
The new access control architecture for Digital Central is built upon a **Bindle-based Permission System**, leveraging **BRASS** (Bindles Resource Authorization Support System) at its core. This represents an improvement over the previous lock/unlock model, introducing further granular control (two primary operations as of now: "Can View" and "Can Edit"). The system operates on a **Two-Level Permission Model**, combining business-level and tenant-level permissions. At the business level, permissions are managed in business-owned bindles and apply universally across all applications under that business (for example, Ring users accessing Ring-specific data across applications). The tenant level allows applications to maintain their own permission structures through tenant-owned bindles, either complementing or overriding business-level permissions as needed. **Centralized Management**: Digital Central offers a centralized platform for managing access and permissions across all tenant applications, eliminating the need for tenants to build and maintain separate access control systems. This federated management model allows tenants to independently manage user access and assign permissions through their bindles while leveraging the core infrastructure provided by Digital Central.
​
**\[7\] Nav Bar and HomePage:**
Digital Central provides navigation capabilities that enable tenant applications like DPMC to establish direct access points through both the homepage and navigation bar. Domain owners can effectively organize their applications and use-cases under defined domains, improving discoverability for customers. This structured navigation system allows DPMC to consolidate its offerings in a way that makes sense to users, creating a more intuitive browsing experience.
​
**\[8\] Service and Application Docs:**
DPMC can leverage Digital Central's documentation framework to create comprehensive, in-depth documentation for its customers. This documentation can detail:
* Available use-cases and their solutions
* Application interaction guidelines
* Customer-facing service descriptions and usage instructions
The documentation system ensures that customers have access to clear, structured information about DPMC's capabilities and how to effectively utilize them.
​
**\[9\] AI Agent: Parker:**
Digital Central's AI agent, Parker, offers sophisticated interaction capabilities for DPMC customers. There are multiple ways DPMC can integrate with Parker:
* Direct Documentation Integration: DPMC can feed its documentation directly into Parker's knowledge base
* Custom Knowledge Base Connection: DPMC can maintain its own knowledge base and connect it to Parker for domain-specific queries about Products and Offers
* Custom Agent Development: DPMC has the flexibility to create specialized AI agents that integrate within the Parker framework, focusing specifically on the Product/Offer domain
This AI integration ensures that customers can receive immediate, intelligent responses to their queries about DPMC's products and offers, enhancing the overall user experience and reducing the need for manual support intervention.
​
Each of these benefits contributes to creating a more integrated, user-friendly experience while maintaining DPMC's ability to control and customize its presence within the Digital Central ecosystem.
​
​
---
_=============================You can Stop Reading Here============================_
---
### **Appendix**
O1:
* Frontend UX: Just take the front end UX from existing DPMC, find corresponding Meridian components and move the UX over to DC as it is with Meridian based components.
* Backend: Remains the same. No changes. DPMC continues with the current set of integrations and contracts and associated pros/cons/papercuts.
* LA/DPMC Integrations & Wiring: These continue to be independent with no connection between the two. Customers will continue to have to enter duplicate information in LA and DPMC like Plan Details.
 * LA CX Journey:
  * LA will continue to pass information(eg merchantId, GL, marketplace, namespcae) to DA Catalog through Rosetta workflow. DA Catalog will create the aretafcts[6 ASINs- 3 in beta and 3 in Prod - Parent → Term → Tier] . But these are just container ASINs
  * Customers will need to go to DPMC to actually fill in the values into these container ASINs - create product and offers.
  * Customers will need to come back to LA to continue their journey of onboarding. LA needs the DPMC step in between, because for the next steps of Eywa and Monera.
 * DPMC CX journey:
  * These will continue to remain the same as the CX today, except that they will exisit inside DC
O2:
* DPMC Front-end and Backend: Re-create the current DPMC user journeys in DC with Meridian based components. At the same time re-write the current contracts and integration patterns in DPMC to fix the existing problems/papercuts in DPMC. For example: [1] Adding validations early on in the customer journey so that we can let them know certain inputs are not allowed - rather then failing after X hours [2] Giving customers more information on why things failed and how they can fix it, rather than pointing them to a big SOP
* LA/DPMC Integrations and Wiring: These continue to be independent with no connection between the two.
 * LA CX Journey: Same as O1
 * DPMC CX Journey: Much more customer friendly(compared to current state) because of the contract optimizations called above.
O3:
* DPMC Front-end and Backend: [Same as O2] Re-create the current DPMC user journeys in DC with Meridian based components. At the same time re-write the current contracts and integration patterns in DPMC to fix the existing problems/papercuts in DPMC. For example: [1] Adding validations early on in the customer journey so that we can let them know certain inputs are not allowed - rather then failing after X hours [2] Giving customers more information on why things failed and how they can fix it, rather than pointing them to a big SOP
* LA/DPMC Integrations and Wiring
 * FE : LA and DPMC FE are disjointed. But, LA application can take in the Product/Offer/Other information that DPMC needs for product/offer creation such that LA does not have to re-direct customers to DPMC during business/product launch process.
 * BE: LA & DPMC BE share information with each other as needed to pass around the above information(for example: LA will take the needed information for Product/Offer and pass it to DPMC through the Rosetta workflow. This will allow us to create the container with the actual values needed to create those ASINs/Offers etc)
 * Customers will directly go to DPMC to manage their products and offers.
​
O4:
* DPMC Front-end and Backend: [Same as O2] Re-create the current DPMC user journeys in DC with Meridian based components. At the same time re-write the current contracts and integration patterns in DPMC to fix the existing problems/papercuts in DPMC. For example: [1] Adding validations early on in the customer journey so that we can let them know certain inputs are not allowed - rather then failing after X hours [2] Giving customers more information on why things failed and how they can fix it, rather than pointing them to a big SOP
* LA/DPMC Integrations and Wiring
 * FE: For Business/Product launch, DPMC journeys/pages are built/embedded inside LA(only for the creation part ). DPMC owns the page/components - but from CX perspective, its acting as the same application (this is similar to the operation model we have for Eywa pages within LA) . LA and DPMC are sharing information on the FE side
 * BE: LA and DPMC Backends share information with each other as customers go through their independent consoles


## Links found

| Kind | ID or name |
|---|---|
| Package | DigitalCentralAppCoreComponents |
| Wiki page | DigitalAcceleration/ClientX/DigitalCentral/Onboarding/ |
