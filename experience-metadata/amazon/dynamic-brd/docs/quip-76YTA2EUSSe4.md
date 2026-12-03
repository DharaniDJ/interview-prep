# Launch Acceleration: Progress and Path Forward

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 76YTA2EUSSe4 |
| Project | Dynamic BRD |
| Words | 6441 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- 1. Overview
- 2. Glossary and Acronyms
- 3. High Level Components
- 4. Launch Process Simplification
  - 3.1 Strategy and Approach
  - 3.2 Current Automation Status
- 4. Current Challenges
- 5. What We Need From DA Leadership and Partner Teams
- 6. Appendix
  - 6.1 Launch Timeline & Milestones comparison
  - 6.2 Standard Marketplaces for 1P Subs
  - 6.3 Standard Marketplaces for IAP Subs
  - 6.4 Standard Features for 1P Amazon Subs
  - 6.5 Standard Features for In App Purchase Subscriptions
  - 6.6 LA Low Level Tech Architecture
  - 6.7 In-App Purchase \(IAP\) Subs Onboarding Tasks
  - 6.8 Web 1P Subs Onboarding Tasks
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}
  - Comment Thread 5 {#comment-5}
  - Other Comments

## Content

​
**Purpose: **This document provides an overview of Launch Acceleration - what we've built, what we've automated, and what challenges remain. It will help set the context for our demo and drive discussion about making digital product launches faster and simpler across DA. By understanding our current state and future needs, we can have a focused conversation about how partner DA teams can help streamline business onboarding processes and provide the expected launch support.
---
## 1. Overview
Prior to Digital Central Launch Workflows i.e. Launch Acceleration (LA), digital product launches were highly fragmented, with clients following outdated SOPs and manually coordinating across 20+ teams. While basic automation existed for around [💬](#comment-1)6-7 DA commerce systems, clients had to navigate complex dependencies across Tax, Accounting, Payments, UAT and Legal with no formal process or visibility. The process relied heavily on tribal knowledge, making it difficult to track requirements, identify bottlenecks, or measure launch progress.
​
To address these challenges, Launch Acceleration provides clients with an end-to-end orchestrated workflow that automates critical launch processes including guided BRD creation, launch document generation like ARDs (Accounting Requirements Document), JEMs (Journal Entry Mappings), and approval workflows for Tax & Accounting teams. Through its business use case driven approach and plugin-based framework, clients can easily discover and configure features while system teams can automate their configurations. The application includes a document hub, automated SLA tracking, and integration with systems like Eywa for automated UAT, providing full visibility into launch progress and standardizing processes across teams.
​
To enable this transformation, we built Launch Acceleration using a micro-services based scalable architecture designed to support automated workflows and system integrations.
​
## 2. Glossary and Acronyms
* **ARD** - An Accounting Requirements Document is a document that lays out detailed accounting requirements like use cases, amortization, fulfillment methods etc.
* **JEMs** - Journal Entry Mappings are a contractual model of how a GLPG's journal entries should be written in GL so that its financial activity can be identified and understood.
* **Eywa **- DA’s solution for Accounting, Tax, Payments UAT simplification.
* **ARK **- Accelerated Record Keeping, DA FRK’s new replacement for Axon for aggregating and transforming business activity into accounting records.
* **R4A **- Reconciliation for Amazon which provides end to end view of digital order from Ordering System to Financial System (Sub-ledger) by reconciling all related events in the ordering workflow.
* **Flare - **Amazon accounting system that transforms CBEs and book them in USL. System is owned by AFFS.
* **SUM **- Subscription Update Message notification events help clients receive updates from Subscription Service for subscription lifecycle events if they want to listen and take any action.
* **Bishop signup flow** - An alternate IAP subscription signup flow currently used by Prime & Prime Video, where subscription records are created in [💬](#comment-2)the primary subscription database immediately in a pending state, rather than using temporary storage. This differs from the default flow which creates subscription records only after payment confirmation.
* **DMA **- EU regulation that requires customer consent for sharing data across Amazon's different businesses in European markets.
* **Monera **- DA’s frontend CX platform to build business specific customized detail pages.
* **SOR **- Seller of Record is the entity that is legally responsible for selling goods and services as well as the associated tax when applicable.
* **ES3**: External Subscriptions Sync Service is responsible for consolidating all the External Managed Payments’ synchronization logic related to Subscriptions within Amazon. It handles in-bound and out-bound subscription workflows with external providers like Apple or Google.
​
## 3. High Level Components 
LA is divided into three main components: LA Console (UI), Data Management Layer, and Task Orchestration Layer.
​
[image: LA_Arch_High_Level.drawio (4).png]_**Fig 1: **Components in the LA application_
/
**LA Console** is the user interface component of the Launch Acceleration application. It provides a guided experience for clients to launch their digital products, simplifies the BRD creation process, and aims to seamlessly integrate with the Digital Central Platform. The console serves as the central hub for clients to navigate through the onboarding journey, access relevant information, and manage their launch progress.
​
**LA Data Management** Layer exposes a collection of APIs to the console that help with persisting launch specific information in the data stores as well as management of artifacts (BRDs, ARDs, TRDs, JEMs).
​
**LA Task Orchestration** component is responsible for managing and executing the launch tasks based on their dependencies and pre-conditions. It utilizes a graph-based approach, treating each task as a node in the graph and orchestrating their execution. The Task Orchestration component also includes mechanisms for measuring task durations, evaluating SLAs, notifying violations, sending approaching SLA notifications and providing real-time visibility into the launch progress.
​
For a more detailed low level architecture diagram please see Appendix: 6.6 LA Low Level Tech Architecture [Quip doc 76YTA2EUSSe4]
​
## 4. Launch Process Simplification
### **3.1 Strategy and Approach**
Over the past three years, our strategy to simplify launches and reduce calendar time has centered on two key approaches: Workflow consolidation and System configuration automation. We consolidated previously scattered launch processes from multiple SOP documents into a single graph-based workflow with capabilities like auto-cutting SIM tickets and approvals, significantly reducing client coordination overhead.
​
[image: image.png]_**Fig 2: **Task Types and use of Plugins in LA_
​
To [💬](#comment-4)drive automation, we implemented a federated plugin-based framework that enables system teams to automate their configuration processes through plugins. This federation model allowed us to move faster as service owners could develop and maintain their plugins with lightweight integration to the LA orchestrator. The framework has been successfully adopted across DA domains, particularly for systems already using remote configuration stores like DynamoDB, G2S2, and AWS App Config. For systems with code-based configurations, we adopted a common automation approach: moving static business configurations to dynamic data stores that can be managed programmatically using LA plugins. We help teams create remote configuration stores to externalize these configurations from code, then build system-owned LA plugins that integrate with these stores, enabling automated configuration management during feature adoption. This comprehensive approach has successfully reduced subscription launch times from 8+ months to 15 weeks for standard launches.
​
The** Standard Launches** follow a guided, expedited process through LA where they meet all of these criteria:
* Target a Standard Marketplace: Where all client tasks, tax/legal/compliance requirements are known, and tax has provided a TRD template
* Use an Approved Seller of Record (SOR): With pre-approved tax forms and bank letters for payment and tax onboarding
* Implement **Standard DA Features:**Features requiring minimal effort (<2 weeks) with pre-defined accounting, tax requirements, and test plans.
* Utilize Standard Payment Methods: Approved payment methods for each marketplace (credit/debit cards and bank transfer)
For these launches, while not all processes may be automated yet we have well-defined implementation paths and can guarantee SLAs. Our automation efforts prioritize these standard launch processes.
**Note:** This is DC's current standard definition, with work underway to establish unified standards across DA.
​
### 3.2 Current Automation Status 
Here's a view of what is automated and what remains manual across each domain for standard features. This breakdown illustrates both our progress and areas where we need partner team support to further reduce manual effort.
​
**Domain: FRK**
||Launch Task|Product Type|Team|2025 EOY State|Notes|
|---|---|---|---|---|---|
|1|ARD creation|Both|Regen|Automated|​|
|2|JEM creation|Both|Regen|Automated|​|
|3|ARK onboarding|Both|FRK|Partially Automated|Partially because TA (Transaction Authority) brazil config still needs allowlisting - details [Quip doc KDnpAcuYtsCp: FRK Business Synthesis Onboarding processes 2025]|
|4|Axon onboarding|Both|FRK|Manual|​|
|5|Flare onboarding|Both|FRK|Partially Automated|Partially because Flare release process for CR is manual|
|6|R4A setup|Both|Recon|Partially Automated|Partially because Tenant infra setup is manual|

**Domain: Ordering**
||Launch Task|Product Type|Team|2025 EOY State|Notes|
|---|---|---|---|---|---|
|1|DiCE EMP feature setup|IAP Subs|DiCE-PW|Automated|Reconciliation, Invoicing, Purchase Acknowledgement, External Refund|
|2|Fallback address for tax invoicing|IAP Subs|DiCE-FC|Manual|Updates required in code|
|3|DOX Geocheck setup|1P Subs|DOX|Automated|​|
|4|DOX Chargeback setup|1P Subs|DOX|Automated|​|
|5|DiCE AMP feature setup|1P Subs|DiCE-PW|Automated|​|

**Domain: Subscriptions**
||Launch Task|Product Type|Team|2025 EOY State|Notes|
|---|---|---|---|---|---|
|1|SPID creation|1P Subs|Subs-CI|Automated|​|
|2|Email suppression|IAP Subs|Subs-LX|Automated|​|
|3|SUM onboarding|1P Subs|Subs-LX|Manual|Required for Clients, YMS, DSPM|
|4|Resubscribe callback setup|IAP Subs|Subs-EC|Manual|Opt-in feature|
|5|ES3 outbound setup|IAP Subs|Subs-EC|Automated|​|
|6|Bishop signup flow setup|IAP Subs|Subs-EC|Manual|Onboarding Guide for IAP Bishop flow [Quip doc 8humA5d0MEW8]|
|7|Billing address validation|IAP Subs|Subs-EC|Manual|Prime-specific short term - [package LAOCommon, file configuration/brazil-config/global/LAOCommon.cfg L162,L167]|
|8|Email templates setup|Both|Subs|Manual|​|

**Domain: Catalog**
||Launch Task|Product Type|Team|2025 EOY State|Notes|
|---|---|---|---|---|---|
|1|DPP (Rosetta) namespace creation/update|1P Subs|Catalog Ingestion|Automated|​|
|2|SWA (Subscribe with Amazon) setup|1P Subs|RTP|Automated|​|
|3|DES Geocheck setup|1P Subs|Catalog Ingestion|Automated|Post DOGS -> DES migration|
|4|SWA DMA setup|1P Subs|RTP|Manual|SPID and LOB needs to be updated in G2S2|
|5|Google Catalog Sync|IAP Subs|Catalog Ingestion|Manual|​|

**Domain: CX**
||Launch Task|Product Type|Team|2025 EOY State|Notes|
|---|---|---|---|---|---|
|1|Monera Detail Page setup|1P Subs|Monera|Partially Automated|Automated only for standard subscription pages. ADG routing rule updates are manual|
|2|Monera checkout experience setup|1P Subs|Monera|Manual|​|
|3|YMS page setup|1P Subs|MYX|Automated|Your memberships and subscriptions|
|4|YO page setup|1P Subs|Rex|Manual|Your orders|

**Domain: QA/Eywa**
||Launch Task|Product Type|Team|2025 EOY State|Notes|
|---|---|---|---|---|---|
|1|Mosaic business setup|Both|QA|Automated|​|
|2|Accounting UAT|1P Subs|Eywa|Automated|Test plan, Test data, Test Execution, Report|
|3|Accounting UAT|IAP Subs|Eywa|Automated|Bring Your Own Data|
|4|Payments UAT|Both|Eywa|Partially Automated|Manual SIM to Eywa, Automation exists within Eywa which clients would use|
|5|Tax UAT|Both|Eywa|Partially Automated|Manual SIM to Eywa, Automation exists within Eywa which clients would use|
|6|Pre-UAT (Commerce testing)|1P Subs|Eywa/QA|Partially Automated|Manual SIM to Eywa, Automation exists within Eywa which clients would use|

**Domain: Shared Services**
||Launch Task|Product Type|Team|2025 EOY State|Notes|
|---|---|---|---|---|---|
|1|GL allowlisting|1P Subs|Storage|Manual|Config allowlisting in DigitalOrderConfig|
|2|DSAR SPID allowlisting|1P Subs|Privacy|Manual|SPID allowlisting in DRONE|
|3|DMA LOB (Line of Business) setup|1P Subs|Privacy|Manual|Updates to SPID - LOB mapping|

**Domain: Tax **
||Launch Task|Product Type|Team|2025 EOY State|Notes|
|---|---|---|---|---|---|
|1|SOR approval|Both|Tax planning|Automated|​|
|2|Product tax classification approval|1P Subs|Tax planning|Automated|​|
|3|TRD upload|1P Subs|Tax planning|Manual|​|
|4|Tacoma deployment|1P Subs|Tax Engine Business|Manual|​|
|5|TEBS doc upload|1P Subs|Tax Engine Business|Manual|Tax Engine Business Specifications|
|6|TEB intake|1P Subs|Tax Engine Business|Manual|​|
|7|Tax invoicing onboarding|1P Subs|TDMS|Manual|Only needed in BR and MX|

**Domain: Payments **
||Launch Task|Product Type|2025 EOY State|Notes|
|---|---|---|---|---|
|1|ARID intake|1P Subs|Manual|Use recs library to help fill Asana form|
|2|PD (Processing Division) intake|1P Subs|Manual|Use recs library to help fill Asana form. Provide bank letter and tax form.|
|3|Payment profile creation (BPAS)|1P Subs|Manual|Use recs library to help configure profile, processors, routing configurations|
|4|XTC onboarding|1P Subs|Manual|Use recs library to help fill XTC intake form|
|5|FROST intake|1P Subs|Manual|Use recs library to help fill Asana form|
|6|UPX onboarding|1P Subs|Manual|Use recs library to help fill RIVER form|
|7|PSAA (PayStation Accounting Authority) intake|1P Subs|Manual|​|
|8|PSS (Post Settlement Services) intake|1P Subs|Manual|​|
|9|Fraud intake|1P Subs|Manual|​|

​
## 4. Current Challenges
While we've made significant progress in simplifying launches, some challenges remain in achieving our automation goals.
* **Code-Based Configurations for New Features**: Many new features across DA systems are still implemented with code-based business configurations. This requires clients to make away team code changes, necessitating additional office hours, developer reviews, and pipeline releases. This creates a perpetual cycle where our automation efforts are offset by new manual processes, effectively moving the goalpost for our calendar time reduction goals.
* **SLA Compliance**: Meeting SLA targets for manual processes remains challenging, requiring frequent follow-ups on SIM tickets and task completion. This coordination adds overhead to the launch process that could be avoided through automation.
* **Plugin Maintenance**: As we integrate more of these system-owned plugins, we are seeing increasing issues with plugin failures due to lack of active maintenance. Ensuring plugins remain functional and up-to-date across various systems requires ongoing effort and coordination with system teams.
Addressing these challenges requires active partnership from DA teams and leadership support in key areas.
​
## 5. What We Need From DA Leadership and Partner Teams
To continue improving our digital product launch process, we need active partnership from DA teams in these key areas:
* **Support**** in Automating Existing Manual Processes: **[💬](#comment-5)We have sent OP1 requests to some DA teams, identifying specific manual processes during launches that require automation. While these items seem to be BTL for most teams, keeping them manual means DA teams will continue to incur SDE effort supporting these processes for all subscription launches in the coming year. Where possible, we're exploring auto-CR generation for simple configuration changes to reduce client SDE effort. However, we recognize that auto-CR isn't a universal solution and won't address all manual processes. We need leadership support to prioritize these automation efforts across teams to reduce this ongoing operational burden.
* **New Feature Development Guidelines: **Design features with automation-first mindset using remote stores (instead of code) for business configurations. Use defaults as much as possible to minimize client inputs during adoption. Make automation and standardization core design principles, not afterthoughts. Communicate new feature launches to LA team early for discovery and adoption planning.
* **System Plugin Ownership:** System teams are responsible for the complete lifecycle of their LA plugins - from development and testing to maintenance and updates. Teams must keep plugins current with new feature releases, monitor plugin health, and ensure continued compatibility with the LA framework. Quick resolution of plugin failures is critical to maintain launch momentum.
​
---
​
## 6. Appendix
### 6.1 Launch Timeline & Milestones comparison
Please find below the standalone subscriptions calendar time chart post reductions. Source: DA Product Launch Tracking [Quip doc mmRiAaqsba5F]
#### **Subs In-App Purchase \(IAP\)**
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
||A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|
|1|Milestone|Owner|2025|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|2|​|​|Current Timeline|Wk0|Wk1|Wk2|Wk3|Wk4|Wk5|Wk6|Wk7|Wk8|Wk9|Wk10|Wk11|Wk12|Wk13|Wk14|Wk15|
|3|BRD Creation|Client|0|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|4|BRD Review|All teams|2|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|5|Determining SOR|Tax & Accounting FBI|1|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|6|TRD|Tax|2|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|7|ARD/JEMS|Accounting FBI|2|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|8|DEP onboarding|Client/DEP|6|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|9|DA commerce onboarding|Client/DiCE, DOX, Subs|2|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|10|DA FRK onboarding|Client/DART|1|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|11|DA remittance onborading|Client/DART|1|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|12|Client Owned Tasks (CX & API integration)|​|-|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|13|Client UAT|DA QAE|2|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|14|BYOD|Client|1|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|15|Accounting UAT|Client|5|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|16|FBI Accounting UAT Sign off|FBI|2|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|17|Launch Week|Client|1|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|

#### **Subs 1P Web**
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
||A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|
|1|Milestone|Owner|2025|​|​|​|​|​|​|​|​|​|​|​|​|​|
|2|​|​|Current Timeline (in weeks)|Wk0|Wk1|Wk2|Wk3|Wk4|Wk5|Wk6|Wk7|Wk8|Wk9|Wk10|Wk11|Wk12|
|3|BRD Creation|Client|0|​|​|​|​|​|​|​|​|​|​|​|​|​|
|4|BRD Review|All teams|2|​|​|​|​|​|​|​|​|​|​|​|​|​|
|5|Determining SOR|Tax & Accounting FBI|1|​|​|​|​|​|​|​|​|​|​|​|​|​|
|6|TRD|Tax|2|​|​|​|​|​|​|​|​|​|​|​|​|​|
|7|ARD/JEMS|Accounting FBI|2|​|​|​|​|​|​|​|​|​|​|​|​|​|
|8|Tax Onboarding - Tax|Client|4|​|​|​|​|​|​|​|​|​|​|​|​|​|
|9|Payments Process onboarding|​|5|​|​|​|​|​|​|​|​|​|​|​|​|​|
|10|Payments onboarding - Tech|​|4|​|​|​|​|​|​|​|​|​|​|​|​|​|
|11|DA commerce onboarding|​|2|​|​|​|​|​|​|​|​|​|​|​|​|​|
|12|DA FRK onboarding|Client/DART|3|​|​|​|​|​|​|​|​|​|​|​|​|​|
|13|Client Owned Tasks (Checkout, email, Benefits vending)|​|-|​|​|​|​|​|​|​|​|​|​|​|​|​|
|14|CX UAT|​|2|​|​|​|​|​|​|​|​|​|​|​|​|​|
|15|Payments UAT|​|5|​|​|​|​|​|​|​|​|​|​|​|​|​|
|16|Tax UAT|​|2|​|​|​|​|​|​|​|​|​|​|​|​|​|
|17|Fraud UAT|​|3|​|​|​|​|​|​|​|​|​|​|​|​|​|
|18|Accounting UAT|​|4|​|​|​|​|​|​|​|​|​|​|​|​|​|
|19|Launch Week|Client|1|​|​|​|​|​|​|​|​|​|​|​|​|​|

​
### **6.2 Standard Marketplaces for 1P Subs**
||A|B|C|D|E|
|---|---|---|---|---|---|
|1|Marketplace|Seller of Record|Company Code|****Payment Method Types****|****Currency****|
|2|US|Amazon.com Services LLC.|2D|Visa, Mastercard, Discover, Amex, Diners|USD|
|3|UK|Amazon Media EU SARL|4Y|Visa, Mastercard, Amex, Int’l Maestro|GBP|
|4|UK|Amazon Digital UK Limited|4Y|Visa, Mastercard, Amex, Int’l Maestro|GBP|
|5|CA|Amazon.com.ca, ULC|75|Visa, Mastercard, Amex, Discover|CAD|
|6|DE|Amazon Media EU SARL (DE)|5D|Visa, Mastercard, Amex, Direct Debit (HSBC)|EUR|
|7|FR|Amazon Media EU SARL (FR)|5F|Visa, Mastercard, Amex, Bancaire, Direct Debit (HSBC)|EUR|
|8|IT|Amazon Media EU SARL (IT)|5W|Visa, Mastercard, Amex, Int’l Maestro, Direct Debit (HSBC)|EUR|
|9|ES|Amazon Media EU SARL (ES)|5S|Visa, Mastercard, Amex, Int’l Maestro, Direct Debit (HSBC)|EUR|
|10|BE|Amazon Media EU Sarl*|3L*|Visa, Mastercard, Amex, Bancontact (DD) (the renewal for DD is via Stripe)|EUR|
|11|NL|Amazon Media EU Sarl (NL)|LF|Visa, Mastercard, Amex, iDEAL (DD) (the renewal for DD is via Stripe)|EUR|
|12|SE|Amazon Media EU Sarl (SE)|B388|Visa, Mastercard, Amex|SEK|
|13|PL|Amazon Media EU Sarl (PL)|B387|Visa, Mastercard, Amex|PLN|
|14|JP|Amazon Services International Japan|6B|Visa, Mastercard, Amex, JCB, Diners, CUP, MCB|JPY|
|15|MX|Servicios Comerciales Amazon Mexico S. de R.L. de C.V|MS|Visa, Mastercard, Amex, Carnet|MXN|
|16|AU/NZ|Amazon Commercial Services Pty Ltd|HA|Visa, Mastercard, Amex|AUD|

​
### **6.3 Standard Marketplaces for IAP Subs**
||A|B|C|
|---|---|---|---|
|1|Marketplace|Seller of Record|Company Code|
|2|US|Amazon.com Services LLC.|2D|
|3|UK|Amazon Media EU SARL|4Y|
|4|UK|Amazon Digital UK Limited|4Y|
|5|FR|Amazon Media EU SARL (FR)|5F|
|6|IT|Amazon Media EU SARL (IT)|5W|
|7|ES|Amazon Media EU SARL (ES)|5S|

​
### **6.4 Standard Features for 1P Amazon Subs**
||A|B|C|
|---|---|---|---|
|1|Feature Name|Feature Description|Is Standard?|
|2|Signup|Subscription can be configured to either auto-renew or not auto-renew at the end of billing period|Yes|
|3|Cancel and Refund options|Multiple cancellation options available: End of billing period cancellation, Immediate cancellation with full refund, Immediate cancellation with prorated refund (monthly/yearly), Automatic cancellation upon chargeback. All refunds go back to original payment instrument|Yes|
|4|Cancel subscription on chargeback|Cancel customer's subscription immediately if they requested a chargeback on a card transaction.|Yes|
|5|Cancel & Refund option|Ability to offer customers a prorated or full refund even if customer did not cancel the subscription.|Yes|
|6|Resubscribe|Offer customers the ability to re-subscribe to a cancelled subscription with 1-click through YMS page.|Yes|
|7|Auto Renew|Subscription should automatically renew at the end of the billing period.|Yes|
|8|Free Trial|Offer customers a free trial period for this subscription. During the trial period, customers can cancel the subscription at anytime without penaltyMultiple free trial durations available: 7 days, 14 days, 30 days, Custom period|Yes|
|9|Grace Period|Offer subscription benefits for X days in case of payment failures to give customers time to fix payment issues without interruption. After this grace period, subscription is automatically revoked if payment is not fixed.Multiple grace period durations for payment failures: 7 days, 14 days, 29 days, Custom period|Yes|
|10|Fulfillment|Optimistic fulfillment options: Immediate access before charge success, Activation after customer activity with initial paused state|Yes|
|11|Soft Decline Retries|In case customer payment gets declined, how many times do you want to retry charging the customer? How many days you would like to wait between each retry?|Yes|
|12|Wallet Cycling|Offer wallet cycling in case of a decline on default payment method. The system will automatically use the next available payment method in customer's a.xxx account and try charging that card. This process will continue until a card in the customer's wallet is able to be charged.|Yes|
|13|Detail Page|Comprehensive detail page functionality including: Template with product information, Desktop, Mobile Web, and mShop access, Questions & Answers section, Ratings and reviews, Secondary navigation, Mobile purchase capability|Yes|
|14|Subscription in Amazon Sales Rank|Product discoverable through Amazon lists including best sellers, hot new releases, etc.|Yes|
|15|Geo Gating|Restrict purchase of this subscription to customers of the selected country/countries of launch.Multiple geographic restriction options: By billing address, By country of residence, By device location, Access restriction based on location|Yes|
|16|Multiple Purchase|Flexibility in purchase quantity: Multiple subscriptions per plan, Multiple subscriptions per provider|Yes|
|17|Price Promotion|Strike-through pricing with price override capability|Yes|
|18|Your Membership and Subscription|Complete management through YMS page including: Subscription state viewing, Payment method changes, Cancellation options, Resubscribe capability|Yes|
|19|Term of Use|B2C digital subscriptions with content limited to subscription period|Yes|
|20|Checkout and Thank You Page|Complete checkout experience including: Recurring price display, Terms & Conditions, Payment selector, Post-purchase thank you page with activation instructions. (will be standard in 2026)|No|
|21|Upgrade & Downgrade|Offer customers the ability to upgrade their subscription plan. The current plan is cancelled immediately and a new plan is started. A full or partial refund (prorated refund) is provided for the current plan.|No|
|22|Cancel with a full refund|cancel subscription with a full refund, revoke subs benefits immediately|No|
|23|Pause & Resume|Offer customers the ability to pause and resume their subscription. (will be standard in 2026)|No|
|24|Family Plan|Offer ability to share benefits of this subscription between a family plan (specified number of users).|No|
|25|Multi-currency Support|Customers can pay in a different currency other than the functional currency of the Seller of Record in this marketplace? e.g. a foreign currency|No|
|26|Use Amazon Credit or Gift Card|Do you want to offer the ability for customers to purchase the subscription using an amazon gift card/credit?|No|
|27|Promo Code|Offer the ability for customers to redeem/apply a promo code to get a discount on subscription.|No|
|28|Prime Pricing|Offer special discounted price to Amazon Prime members.|No|
|29|Additional Promotions - Promotional Credit|Offer the ability to pay for the subscription partially or completely using Amazon credits.|No|
|30|Pessimistic Fulfillment|Pessimistic fulfillment with access granted only after successful charge|No|

​
### **6.5 Standard Features for In App Purchase Subscriptions**
||A|B|C|D|E|F|
|---|---|---|---|---|---|---|
|1|Feature|BUC|BUC_id|Google|Apple|Is Standard?|
|2|Signup|The subscription is purchasable through the App and does not auto-renew at end of the billing period.|amzn.buc.signup.withoutAutoRenew|Yes|Yes|Yes|
|3|​|The subscription is purchasable through the App and does auto-renew at end of each billing period.|amzn.buc.signup.withAutoRenew|Yes|Yes|Yes|
|4|​|The subscription is renewed based on a trigger from 3P Storefront (Apple/Google)|amzn.buc.signup.autoRenewWith3pTrigger|Yes|Yes|Yes|
|5|Plan length|The subscription is renewed monthly|amzn.buc.planLength.monthly|Yes|Yes|Yes|
|6|​|The subscription is renewed yearly|amzn.buc.planLength.yearly|Yes|Yes|Yes|
|7|Free Trial|The subscription is offered as a free trial ($0) for 7 days|amzn.buc.freeTrial.7days|Yes|Yes|Yes|
|8|​|The subscription is offered as a free trial ($0) for 14 days|amzn.buc.freeTrial.14days|Yes|Yes|Yes|
|9|​|The subscription is offered as a free trial ($0) for 30 days|amzn.buc.freeTrial.30days|Yes|Yes|Yes|
|10|​|The subscription is offered as a free trial ($0) for a pre-determined custom time period|amzn.buc.freeTrial.custom|Yes|Yes|Yes|
|11|App-led Cancel|Customers can cancel the subscription from within the app at any time. If cancelled, the subscription will end by the end of current billing cycle|amzn.buc.appLedCanel.noRefund|Yes|Yes|Yes|
|12|​|Customers can cancel the subscription immediately from the app at any time. If cancelled, the subscription will be revoked immediately and a prorated refund will be issued to the customer.|amzn.buc.appLedCanel.proratedRefund|Yes|Yes|Yes|
|13|​|Customers can cancel the subscription immediately from the app at any time. If cancelled, the subscription will be revoked immediately and a full refund will be issued to the customer.|amzn.buc.appLedCanel.fullRefund|Yes|Yes|Yes|
|14|3P-led Cancel|Customers can cancel the subscription at any time through 3P storefront (Apple/Google) customer service or settings page. . If cancelled, the subscription will end by the end of current billing cycle|amzn.buc.3pLedCanel.noRefund|Yes|Yes|Yes|
|15|​|Customers can cancel the subscription immediately at any time. through 3P storefront (Apple/Google) customer service or settings page. If cancelled, the subscription will be revoked immediately and a full refund will be issued to the customer.|amzn.buc.3pLedCanel.fullRefund|Yes|Yes|Yes|
|16|Amazon CS Cancel|Customers can cancel the subscription at anytime by contacting Amazon Customer Service. If cancelled, the subscription will be revoked immediately and a prorated refund will be issued to the customer.|amzn.buc.amazonCsCancel.proratedRefund|Yes|Yes|Yes|
|17|​|Customers can cancel the subscription at anytime by contacting Amazon Customer Service. If cancelled, the subscription will be revoked immediately and a full refund will be issued to the customer.|amzn.buc.amazonCsCancel.fullRefund|Yes|Yes|Yes|
|18|Resubscribe|Customers can re-subscribe to a cancelled subscription through Google Settings|amzn.buc.resubscribe.3pSetting|Yes|Yes|Yes|
|19|Upgrade & Downgrade|Customers can upgrade their subscription plan. The current plan is cancelled immediately and new plan is started. A full or partial refund (prorated refund) is provided for current plan.|amzn.buc.upgrade.proratedRefund|Yes|Yes|Yes|
|20|​|Customers can downgrade their subscription plan. The current plan is cancelled and the new plan is started at the time of renewal.|amzn.buc.downgrade.noRefund|Yes|Yes|Yes|
|21|Family Plan|Customers can share the subscription benefits with-in their family plan|amzn.buc.familyPlan.shareSubsBenefits|No|Yes|Yes|
|22|Pause & Resume|Customers can pause and resume their subscription from within the app or 3P storefront settings.|amzn.buc.pause.resume|Yes|Yes|Yes|
|23|Grace Period|Business will allow customers with payment failure at time of renewal, to continue to enjoy subscription benefits for 7 days, so that they have time to fix payment issues without interruption to subscription benefits|amzn.buc.gracePeriod.7days|Yes|Yes|Yes|
|24|​|Business will allow customers with payment failure at time of renewal, to continue to enjoy subscription benefits for 14 days, so that they have time to fix payment issues without interruption to subscription benefits|amzn.buc.gracePeriod.14days|Yes|Yes|Yes|
|25|Alternative billing|Business will allow customers to purchase the subscription using Amazon Wallet on the app|amzn.buc.alternativeBilling.amazonWallet|Yes|No|Yes|
|26|Promotional Pricing|Business will offer promotional offers (discounted price for specified period) through 3P storefront’s console.|amzn.buc.promotionalPricing.3pStorefront|Yes|Yes|Yes|
|27|Large Catalog Sync|Business will setup a catalog sync between 3P storefront (Google) and Amazon retail catalog|amzn.buc.largeCatalogSync.3pStorefrontAmazon|Yes|No|Yes|
|28|Multi-platform Exception|As a business, I want to implement MPE eligibility check, so that I do not owe any commission to 3P storefront for an eligible sale made on the app through Amazon wallet.[DH1]|amzn.buc.multiPlatformException.noCommissions|Yes|No|Yes|
|29|Price Change|Business will be able to change price of an existing subscription at any time. This price change will take effect at time of renewal.|amzn.buc.priceChange.effectWhenRenewal|No|No|No|
|30|Coupon|Business will offer coupon-based discounts that will reduce the price by specified amount.|amzn.buc.coupon.discount|No|No|No|
|31|Cross sell|Business will offer subscription sale through different apps (such as Amazon mshop)|amzn.buc.crossSell.apps|No|Yes|No|
|32|Promotional Credit|As a business, I want to enable amazon credit-based sale where purchase is completely or partially made using amazon credits.|amzn.buc.promotiaonalCredit.amazonCredits|No|No|No|

​
### 6.6 LA Low Level Tech Architecture
[image: LA_Arch_LowLevel (1).png]​
### **6.7 In-App Purchase \(IAP\) Subs Onboarding Tasks**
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
|Sr No|Feature|System Name|Description|Changes in|Owner|Current State|2025 EOY State|2026 EOY State|Reason (If Needed)|
|1|Resubscribe|ES3 inbound|Helps ES3 call client's resubscribe APIs when resubscribed from external provider|DA|Subs-EC|Manual|Manual|Automated|Non standard feature offered only by iOS|
|2|Sync client actions on Amazon app with external provider|ES3 outbound|Helps ES3 maintain sync when client actions are in Amazon app and need to be sync'd with external provider|DA|Subs-EC|Manual|Automated|Automated|​|
|3|Reconciliation  
  
Invoicing  
  
Purchase acknowledgement|EMP DiCE|Used for EMP related use cases like Reconciliation, Invoicing|DA|DiCE|Manual|Automated|Automated|​|
|4|Email management/suppression|SRS|Used to suppress duplicate emails Amazon sends that external providers already send|DA|Subs-LX|Manual|Automated|Automated|​|
|5|Billing Address validation (Bishop Flow)|KDD, Subs|For Tax and Invoicing, address is a requirement. Hence during signup and renewals, DA needs to verify if Amazon account for customer has a valid address or not. If address is not found, DA fails the call.|DA|Subs-LW|Manual|Manual|Automated|Part of Bishop Signup flow only used by Prime|
|5|Billing Address validation (Default Signup Flow)|KDD, Subs|For Tax and Invoicing, address is a requirement. Hence during signup and renewals, DA needs to verify if Amazon account for customer has a valid address or not. If address is not found, DA fails the call.|DA|Subs-LW|Manual|Automated|Automated|Confirmed that no allowlisting should be required as for google, hierarchiy is google monthly report address, DCAS and then amazon address while for apple hierarchy is DCAS and then amazon address. Clients can also build plugins for custom ways to provide address using plugins|
|6|Payment Processing|EPIC|External Partnerships In Commerce (EPIC)|Outside DA|Client/EPIC|Manual|Manual|Manual|Outside DA|
|7|Accounting Setup|ARK|Financial Record Keeping|DA|FRK|Manual|Automated|Automated|​|
|8|ARD generation|Regen|Accounting Requirements Doc|DA|ReGen|Automated|Automated|Automated|​|
|9|JEM generation|Regen|Journal Entry Mapping Doc|DA|ReGen|Automated|Automated|Automated|​|
|10|Signup|KDD|Onboarding to KDD APIs|Client|Client|Manual|Manual|Manual|Outside DA|
|11|Payment Setup|Paystation|Updating BPAS to allow external payment methods|Outside DA|Client|Manual|Manual|Manual|Outside DA|
|12|Invoicing and TAR  
  
EMP.ProviderId refkey addition on order in SEHS service|DiCE-FC|[SIM DiCEFC-16441] This is short term fix needed for DICE to generate the invoice flow and   
TAR generation.|DA|Subs-EC|Manual|Manual|Automated|Part of Bishop Signup flow only used by Prime|
|13|Fallback address for tax invoicing|DiCE-FC|​|DA|DiCE-FC|Manual|Manual|Automated|​|

### **6.8 Web 1P Subs Onboarding Tasks**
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
|Sr No|Feature|System Name|Changes in|Owner|Current State|2025 EOY State|2026 EOY|Reason (If Needed)|Notes|
|1|Your membership and subscriptions page|YMS|DA|MYX|Manual|Automated|Automated|​|​|
|2|SUM onboarding for YMS|Subscription update messages|DA|Subs-LX|Manual|Manual|Automated|DA devs use coral explorer to provide permissions, not time consuming in terms of SDE effort or calendar effort|​|
|3|GL onboarding|DOS|DA|DOX/Storage|Manual|Manual|Automated|This is depending if clients is using ADG Order Service so it should follow the same condition like ADG Order Service   
  
Only if Client use ADG / KDD flow (Devices + Wondery + Grocery)|[package DigitalOrderConfig, file configuration/brazil-config/global/DigitalOrderValidation.cfg L185]|
|4|Geocheck|DOX|DA|DOX|Manual|Automated|Automated|​|​|
|5|Geocheck|DOGS/DEGS|DA|TOPR|Automated|Automated|Automated|​|​|
|6|Detail page setup|Monera|DA|Monera|Automated|Automated|Automated|​|​|
|7|DSAR setup|Drone Privacy|DA|Privacy|Manual|Manual|Automated|Simple DynamoDB update. Minimal SDE effort and calendar time.|​|
|8|DMA|Drone Privacy|DA|Privacy|Manual|Manual|Automated|Simple code change update. Minimal SDE effort. Privacy team plans to automate this.|Investigation on Line Of Business Mapping Update for DMA [Quip doc vHqMAjBfQlEO]|
|9|SUM onboarding for Client|Subscription update messages|DA|Subs-LX|Manual|Manual|Automated|DA devs use coral explorer to provide permissions, not time consuming in terms of SDE effort or calendar effort|​|
|10|SPID setup|Subs|DA|Subs-CI|Automated|Automated|Automated|​|​|
|11|Ordering features setup|DiCE PW|DA|DiCE-PW|Automated|Automated|Automated|​|​|
|12|Chargeback|DOX|DA|DOX|Automated|Automated|Automated|​|​|
|13|Catalog ingestion setup|DPP|DA|Catalog Ingestion|Automated|Automated|Automated|​|​|
|14|SWA (Subscribe with Amazon) setup|SWA|DA|RTP|Automated|Automated|Automated|​|​|
|15|DMA|SWA|DA|RTP|Manual|Manual|Automated|Recently added G2S2 configuration for DMA, can be updated using SWA plugin|​|
|16|GL onboarding|TDGS|DA|DOX|Manual|Manual|Automated|By default, Eywa system use a default product type `DigitalCommerce/amazon:1.0/ClientNeutralProductType:1.0` which is blocked in prod environment. We need to properly map our GL so we can create prod orders for automated test cases. Ref: [SIM Eywa-1521]  
Most of our tenants use `DigitalCommerce/amazon:1.0/SWAProductType:1.0`, if this is the case, follow CR: CR-118275131 rev 1  
If the tenant used a new productType that does not exist in this list [package SimpleDigitalOrderingClient, file src/com/amazon/digital/commerce/orderingclient/builders/delegates/EntityMetadataRepository.java L351], then reach out to subsCI team and onboard the required product type: 1. add a new enum [package SimpleDigitalOrderingClient, file src/com/amazon/digital/commerce/orderingclient/domain/ProductType.java L3]; 2. add enum <-> productType mapping [package SimpleDigitalOrderingClient, file src/com/amazon/digital/commerce/orderingclient/builders/delegates/EntityMetadataRepository.java L351]; 3. map GL<-> productType in `DigitalSubscriptionDataProvider`example CR-118275131|CR-175383056 rev 1  
  
  
GL Product Type mapping in DigitalSubscriptionDataProvider|
|17|Your Orders Page setup|Your Orders|Outside DA|Rex|Manual|Manual|Manual|​|​|
|18|Email Template setup|SubsHub|DA|Subs|Manual|Manual|Automated|UI already exists to configure|​|
|19|Financial Record Keeping using ARK|Axon/ ARK|DA|FRK|Manual|Automated|Automated|​|​|
|20|Financial reconciliation|R4A|DA|Recon|Manual|Manual|Automated|​|​|

​
​
​
​
​
​


## Comments

### Comment Thread 1 {#comment-1}

> 6-7 DA commerce systems

Sandeep Rameja: is this total or depending on the 'launch' there may be more?

Hesham Darwish: No thats not total

### Comment Thread 2 {#comment-2}

> the primary subscription database immediately in a

Sudhir Srinivasan: what is main database here?

Prashant Brahme: It's the primary subscription database, as opposed to the default signup flow where a cached document is stored in a temporary data store until payment confirmation is received.

### Comment Thread 3 {#comment-3}

> 

Kelvin Lau: This step for Flare should be abstracted in the ARK setup

Prashant Brahme: Ack. This represents the current state. But I'm aligned that we should abstract these steps in one ARK setup

### Comment Thread 4 {#comment-4}

> drive automation, we implemented a federated plugin-based framework that enables system teams to automate their configuration processes through plugins. This federation model allowed us to move faster as service owners could develop and maintain their plugins with lightweight integration to the LA orchestrator

Nader Shirazie: Common lesson we've learned is that federation approaches drive complexity, and a lot of simplification comes from data models and data flow. so would want to balance trying to write plugins with making progress on LA data model and vending, so that we don't need plugins in many systems

### Comment Thread 5 {#comment-5}

> We have sent OP1 requests to some DA teams, identifying specific manual processes during launches that require automation. While these items seem to be BTL for most teams, keeping them manual means DA teams will continue to incur SDE effort supporting these processes for all subscription launches in the coming year. Where possible, we're exploring auto-CR generation for simple configuration changes to reduce client SDE effort. However, we recognize that auto-CR isn't a universal solution and won't address all manual processes. We need leadership support to prioritize these automation efforts across teams to reduce this ongoing operational burden.

Sudhir Srinivasan: is there a list?

Sandeep Rameja: It would best to have that list with ATL/BTL status currently plan.
👍 1


### Other Comments

> Thread 1

Nader Shirazie: This is a technical integration, like registering a plugin in KDD. Is this something you want to automate?

Prashant Brahme: As of now, the client plugins are maintained in ES3 codebase. But they are re-architecting this to move it to KDD. 

So maybe not automating but ensuring changes are not required within DA code.

FYI:

Client plugins: [package ExternalSubscriptionsSyncService, file src/com/amazon/external/subscriptions/sync/service/observer/callbacks/resubscribed/clientPlugins]

and Superstar wiring in CDK:

[package ExternalSubscriptionsSyncServiceCDK, file lib/enums/AudibleMobilePurchaseAdapterServiceConfig.ts]

The goal is to not have these client configurations within DA code

---

> Thread 2

Vijay Chekravarthy Dharmavarapu: Does this include remittance booking as well?

Prashant Brahme: Confirmed with Eywa that remittance validations were deprioritized and will be taken up next year.

And it's tracked as a post-launch activity

---

> Thread 3

Nader Shirazie: For YMS/etc, SUM should go away.

For clients/dspm, would help to understand why there's sum onboarding required. i might just not be close enough to the details

Prashant Brahme: +1. We're discussing with SUM and YMS for a way to provide blanket permissions to all service providers. 

DSPM requires it for their checkout experience for device subscriptions. For clients, it's an opt-in feature.

Nader Shirazie: > DSPM requires it for their checkout experience for device subscriptions. For clients, it's an opt-in feature.

Would like to know if this reuqires SUM, or if instead they should have a DOT plugin.

Prashant Brahme: DSEL (DeviceSubscriptionEventsLambda) is using SUM events for

1. Forwarding subscription updates event to clients

2. Email notification for trigger types not supported by DA. (Standalone refund, Addon subscriptions activation, multiple payment reminders etc)

3. 12 month cancellation for paused subscriptions

https://quip.com/Vqn9ADZu9BEW

## Links found

| Kind | ID or name |
|---|---|
| CR | CR-118275131 |
| CR | CR-175383056 |
| Quip doc | KDnpAcuYtsCp |
| Quip doc | 8humA5d0MEW8 |
| Quip doc | mmRiAaqsba5F |
| Quip doc | vHqMAjBfQlEO |
| Package | DigitalOrderConfig |
| Package | LAOCommon |
| Package | SimpleDigitalOrderingClient |
| Package | ExternalSubscriptionsSyncService |
| Package | ExternalSubscriptionsSyncServiceCDK |
| SIM | DiCEFC-16441 |
| SIM | Eywa-1521 |
