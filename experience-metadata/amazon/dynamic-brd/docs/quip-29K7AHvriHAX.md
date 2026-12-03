# Digital Central Strategy \[WIP\]

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 29K7AHvriHAX |
| Project | Federated KB / Dynamic BRD |
| Words | 2025 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- 1. Objective
- 2. Summary
- 3. Tenets
- 4. Business Problem Statement
- 5. Problem Formalization
- 6. Solution Approach
  - Federated Platform
  - Capability Manager
  - Task Manager
  - Insights
  - Data Integration and Interoperability \[Future Scope/Proposition\]
- Architectural Plan
  - Milestone 1
  - Milestone 2
  - Milestone 3
  - ​
- Solution Approach
- ​
- Appendix
- KPIs
- Tenets
- Components
- ​

## Content

## 1. Objective
The primary objective of this document is to provide a 3 year strategic plan for the development of the Digital Central platform to address the challenges faced by businesses in launching and managing their digital product offerings.
## 2. Summary
Digital Central is a centralized platform developed by Digital Acceleration (DA) team to empower digital businesses (henceforth referred to as "clients") to seamlessly launch, scale and manage their digital product offerings across Amazon platforms.
​
The primary objective of Digital Central (DC) is to cater to various internal Amazon digital businesses as its clients that are responsible for managing their product offerings. At its core, DC abstracts the inherent complexity of the different DA and non-DA systems, services, and teams that clients would traditionally have to navigate to bring their digital products to market. By providing a unified self-service portal, DC enables clients to discover, onboard and manage the suite of DA features required to power the complete launch lifecycle - from marketing and discovery to sign-up, customer management, royalty payments etc.
​
Clients can leverage DC’s centralized user experience and automated workflows to compose the optimal combination of features while benefiting from pre-approvals, automated configurations and compliance management which significantly reduces the time cost and technical expertise required to launch and scale digital products on Amazon platforms.
​
Furthermore, DC empowers clients to monitor the operational health of their digital offerings, troubleshoot issues, and access valuable business insights - all from a unified and centralized platform. By eliminating the traditional barriers to entry DC aims enabling them to rapidly innovate and deliver digital experiences to customers.
​
The document first formalizes the problem statement and then presents with the solution approach and architecture to meet the needs followed by an architectural plan.
​
## **3. Tenets**
* Security and Privacy is quintessential
* Have a platform mindset
* Robust yet Nimble
* Generalization over Customization unless proven necessary
* Scaling up must be baked in the design
* Ease of Migration for existing systems with minimal friction.
* Model cross cutting functionalities to re-use across product suite and agnostic specific process/workflow unless proven necessary.
​
## 4. Business Problem Statement
Digital businesses, such as Blink, Audible, Wondery etc are currently hindered by significant challenges when launching or expanding their digital product offerings on the Amazon platform. These challenges stem from the inherent complexity of navigating the fragmented systems, teams, and processes across the organization, resulting in the following key problems:
​
**Increased Time-to-Market**: Launching a new digital product to market or scaling an existing one takes an average of 5+ months as teams have to coordinate across 20+ pizza teams to understand varied intake processes and configure the necessary systems and services. \[Time for customer to discover the relevant tools and features \]
​
**High Resource Overhead**: Digital teams invest significant calendar time and resources (e.g., 125+ tickets, 600+ messages per month) just to learn how to stitch together the requisite service functions across 30+ DA and non-DA systems diverting focus from core product development.
​
**Fragmented Process Management and Approvals:** DA teams currently lack a centralized platform to manage the various approvals, compliance, financial and tax data required to launch their products. They rely on siloed SIM intake mechanisms which creates significant churn and delays as teams navigate different approval workflows and providing necessary data and artifacts in format requisite by the teams.
​
**Inconsistent Customer Experience**: The current siloed approach results in an inconsistent customer experience across digital acceleration offerings as each team develops its own processes and interfaces.****\[Ease of understanding the capabilities and integration points of the DA tools]
​
## 5. Problem Formalization
Enabling businesses to seamlessly launch a digital product is a pretty open-ended business problem statement hence there is a strong need to formalize the problem statement.
​
The life cycle of a digital product along with the Key Performance Indicators for each stage of the life-cycle are
mapped in table below. The solution approach works towards optimizing each KPIs of the launch and management life-cycle.
​
|​|Stage|Digital Product Life cycle|Key Performance Indicator (KPI)|
|---|---|---|---|
|1|Discovery|1. Customers understand the available features, services and technical capabilities that can be leveraged to launch and market their digital product.|Time to Discover DA capabilities.|
|2|Adoption|1. Customers identify the capabilities required to launch their specific product.  
  
2. Customers visualize a launch workflow and gather requisite data for each step in workflow.  
  
3. Customers provide necessary information to initiate a step to launch.|Ease of adoption of a capabilitiy.  
  
  
Success in providing necessary information to initiate the step.  
  
Consistency in customer experience.|
|3|Launch|1. DA teams initiate workflows.  
  
2. DA teams request additional data and approvals.  
  
3. DA teams facilitate integrations.  
  
3. Customers view their launch progress.  
  
4. Customers manage the tasks and approvals.  
  
5. Customers perform UAT testing prior to launch.  
  
6. Customers approve launch.|Time to onboard a digital product.  
  
Time to deploy the product.   
  
Time to launch a digital product.  
  
Ease of development of new capability.|
|4|Management|1. Customers view launch insights.  
  
2. Customers view the logs for failures.  
  
3. Customers scale and modify their products.|Ease of making updates.  
  
Visibility into post launch details.|
|​|​|​|​|

## 6. Solution Approach 
The section captures roles and responsibilities of each architectural component and the KPIs associated with them and problem solving approach to be taken for each component.
### Federated Platform
The responsibility of the module is to provide customers a centralized platform to facilitate the launch of a digital product.
It enables customers with a user interface to identify WHAT features are present in DA. WHAT features are required to launch a specific product type and also provides a visibility into WHAT actions are required from the customers thereby providing them with an overall visibility into the process. The module acts as an entry point for all DA offerings.
​
The module owns the KPI 1\_Time to Discover DA capabilities 2\\Consistency in customer experience. 3\\Time to launch a digital product._
### **Capability Manager **
The responsibility of the module is to register and manage the available DA capabilities to enable customers identify WHAT features are present in DA. The module also exposes mechanisms for DA developer teams to register their capabilities with associated metadata and enables free text search on them to enhance capability discovery for business users.
​
The module owns the KPI 1\_Time to discover DA capabilities 2\\_Ease of adoption of a capability 3\Consistency in customer experience
### Task Manager
The module is responsible to manage actionable tasks for users and provide users a consolidated view of tasks related to DA capabilities for business users personas and also DA operations persona. It enables business users to take actions such as approvals, providing data etc for DA capabilities ensuring the users get a consolidated view of tasks and actions.
The module could be extended to cater to use cases of DA developers or operation personas by providing them aggregated actionable tasks.
​
The module owns the KPI 1\Time to onboard a digital product and 2\Time to launch a digital product.
### Insights
The module aims to cater to both business users and DA developer personas by developing data collection, aggregation and visualization strategy to provide business users a visibility into digital product launch and management stages and associated insights. The module also covers the Insights associated to the integrated DA capability applications. For example
​
For brevity, the name of the module is kept as Insights for now. However based on persona the module is catering to technical solution can differ. Tenet would be to maximize re-use if possible.
​
The module owns the KPI 1\Visibility into post launch details.
### Data Integration and Interoperability \[Future Scope/Proposition\]
The integration of different DA capabilities often requires data from business teams. Traditionally, the necessary data has been provided in the requisite format such as BRDs, TRDs, as well as identifiers for insights. However this approach leads to a fragmented user experience as each capability may have its own data format and integration process.
​
To module aims to address this challenge and is responsible for establishing a standardized data integration process across all DA capabilities. By centralizing the integration of common data fields the module can ensure a consistent and streamlined user experience where data is available and accessible to all the necessary capabilities. thereby also reducing the burden on business teams.
​
The module could own the KPI 1\Consistency in customer experience. 2\Ease of making updates.
## Architectural Plan 
The business milestones are still awaited on the outcome of Digital Acceleration capabiltiies business and technical research [Quip doc INejAhUyinMT: Digital Acceleration Capabilities Research], there needs to be one more parse to tune the plan to achieve convergence between business and architectural plan. However the section captures the architectural milestones based on current understanding.
### Milestone 1
The first milestone focusses on creating individual components towards a minimum lovable product. A federated user interface architecture can support integrations and onboarding of new web applications built as DA capabilities such as LA, FRK console. The milestone will also focus on building component blocks that can be plugged into DA capabilities which include Authentication and Authorization capabilities.
​
The milestone will also impose one way door architectural decisions and strategize the responsibilities of DC platform teams and tenant teams which will define the foundation for subsequent milestones.
​
The success criteria for the milestone is to have individual components in some adequate shape with 2 applications onboarded to the platform to plan features for further milestones.
### Milestone 2
The success criteria for the milestone is to facilitate development of new web applications across DA by providing pluggable cross cutting functionalities thereby enhancing developer productivity for DA developers. The milestone expects different maturity level of each module, for example feasibility and support for migration on federated user interface and also builds foundations for data integration along with added cross cutting functionalities like notifications.
### Milestone 3
### ​
​
-- Please stop reading from here —
​
---
customer lens : business customer
tenenats
​
​
## Solution Approach
​
capability registry
capability search
​
centralized ui
cross cutting functionalities
authN
authZ
team registry
​
tenancy model
​
​
centralized capability discovery /regsitry
​
developmenmt of cross cutting functionalities
​
task management, notifications and insights
​
central workflow
​
launch request creation component
​
integrated ui for all subsystems
​
​
## ​
​
## Appendix 
Centralized User Management
Authentication
Access Control
1 click website setup for new websites
Notifications
Insights
Documentation federation
​
## KPIs
* **\[Customers\] Reduce time on launch a subscription.**
* [DA Developers] Reduce time to build new website under DA
* [Customers] Increase discoverability of DA components
* [Customers] Automate processes within DA, how we can expose or facilitate a light weight automation framework on enhance DA productivity and reduce time to onboard.
​
## Tenets 
* Ease of onboarding
* Ease of migration to Digital Central.
* Externalization as a marketplace product.
​
## Components 
​
BYOC support for meridian components
​
feature discovery
​
feature registry
​
centralized state mgmt for common components
​
business registry
​
notifications
​
task mgmt
​
common ui components
​
​
|​|Stage|Digital Product Life cycle|Key Performance Indicator (KPI)|Current Systems|
|---|---|---|---|---|
|1|Discovery|1. Customers understand the available features, services and technical capabilities that can be leveraged to launch and market their digital product.|Time to Discover DA tools and capabilities.|dc|
|2|Adoption|1. Customers identify the capabilities required to launch their specific product.  
  
2. Customers visualize a launch workflow and gather requisite data for each step in workflow.  
  
3. Customers provide necessary information to initiate a step to launch.|Ease to adoption of a capabilitiy.  
  
  
Success in providing necessary information to initiate the step.  
  
Consistency in customer experience.|dc|
|3|Launch|1. DA teams initiate workflows.  
  
2. DA teams request additional data and approvals.  
  
3. DA teams facilitate integrations.  
  
3. Customers view their launch progress.  
  
4. Customers manage the tasks and approvals.  
  
5. Customers perform UAT testing prior to launch.  
  
6. Customers approve launch.|Time to onboard a digital product.  
  
Time to deplot the product.   
  
Time to launch a digital product.|LA  
FRK Console|
|4|Management|1. Customers view launch insights.  
  
2. Customers view the logs for failures.  
  
3. Customers scale and modify their products.  
  
customizing debugging, learning how to use|Ease of making updates.  
  
Visibility into post launch details.|Jarvis|
|​|marketing|pricing and promotions and dpmc catalogs and ml products for data odesse|​|​|

​
## ​
​
​
​
​
​
​
​
​
​
​
​
​
​
​
​
​


## Links found

| Kind | ID or name |
|---|---|
| Quip doc | INejAhUyinMT |
