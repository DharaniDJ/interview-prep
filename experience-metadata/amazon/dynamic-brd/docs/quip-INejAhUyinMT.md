# Digital Acceleration Capabilities Research

| Field | Value |
|---|---|
| Type | Quip document |
| ID | INejAhUyinMT |
| Project | Federated KB / Dynamic BRD |
| Words | 1814 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Objective
- Research
- Comments
  - Comment Thread 1 {#comment-1}
  - Other Comments

## Content

## Objective 
The document aims to catalog and evaluate the current suite of capabilities [💬](#comment-1)offered by the Digital Acceleration (DA) teams. It aims to identify the current product vision, technical infrastructure and operational and customer pain points of the DA capabilities that support the launch and management of digital businesses. This research will provide Digital Central team a strategic roadmap for the development of Digital Central platform which aims to provide a centralized self-service interface for digital businesses to leverage the necessary DA capabilities. The research may also influence the long term and short term decisions for Digital Central platform.
## Research
|S.No.|**Capability Name  
**  
A capability that is something that can be adopted by client - could be UI Console Tool/backend|Capability Type|Domains|**Discovery Mechnaism/ Entry point**  
How clients discover your capability|Customer Personas|Onboarding Mechanism|# of Onboardings in 2024|**Customer Jouney**|Customer Pain Points|Vision/Planned Features|Planned 2025 Investments (OP1)|Technical Infrastructure - Backend (If applicable)|Technical Infrastructure - Frontend (If applicable)|**Identifiers   
  
**How is business defined/identified for your capability|Current TPS/Requests|POC|Link to documentation|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|1|Launch Acceleration|UI Console/Tool|Subscription|Digital Central Website   
  
[Digital Central prod page /]|Users onboarding a new digital business  
  
Users onboarding a new digital business in new marketplace.|​|Not in production yet|​|Not in production yet.   
  
Launch date : 9/30|The Launch Acceleration (LA) application aims to simplify the complex and time-consuming launch processes for Digital Acceleration (DA) clients.|N/A|Lambdas for compute and API GW for CRUD operations.|React website hosted on Mons.   
  
AuthN handled by Mons.  
  
custom AuthZ using bindles.|DC Business Identifier  
  
[Digital Central Business Identifier \[WIP\]][2]|N/A|pbrahme@  
  
shagarwa@|PRFAQ :  
  
  
Design : Launch Acceleration Tech Architecture [Quip doc 1tafAnci9zzV]|
|2|Odyssey|UI Console/Tool|Data Analytics|[internal link removed: odyssey.dccs]|Marketing and Product Managers  
Data Engineers|​|​|​|​|Self-serve analytics and data visualization product that enables users to create rule based cohorts and run several types of analyses to understand customer acquisition, engagement and retention levers|​|​|​|UserID - Not tied to any business.|N/A|allwinp@  
kkalaive@|​|
|3|BumbleBee|UI Console/Tool|Data Analytics|[internal link removed: bumblebee.dccs]|Data Engineers,  
BI Engineers,  
Analysts,  
Program Managers|​|​|​|​|Metadata, data lineage and compliance management solution for Redshift datasets|​|​|​|Teams - Each Team will onboard their database.|N/A|aravamb@  
dakshinn@|​|
|4|Trumpet|UI Console/Tool|Data Analytics|[internal link removed: trumpet.da]|Data Engineers|​|​|​|​|Data Quality solution that detects and flags DQ failures based on checks/rules configured by the user|​|ARest, Lambda|React|Teams|N/A|allwinp@  
gravinda@|​|
|5|dFrame|UI Console/Tool|Data Analytics|[internal link removed: dframe.da]|Data Engineers and Data Scientists|​|​|​|​|Scalable and configurable  data framework with built-in privacy and data handling controls, to  orchestrate the machine learning (ML) data lifecycle across Digital  businesses.|​|Lambdas for Compute, API Gateway, Step Functions for workflow|​|Teams|N/A|jiabhis@|​|
|6|Acid - Legacy of FRK|UI Console/Tool|Accounting Automation|[internal link removed: axon-ops-na.aka]  
  
Onboarding guides on wikis that link to these websites for FRK and Royalities|Engineers|​|​|​|​|​|Potential deprecation - not planned as of now|Ruby on Rails|Ruby on Rails|UserID - Not tied to any business.|​|​|​|
|7|DPCentral|UI Console/Tool|Royalties|[internal link removed: dpcentral]|Engineers|​|​|​|​|​|​|Horizonte|JSP AUI|Caspian Business Unit Id authenticated via custom ABAC roles|​|PM - srijon@|​|
|8|Caspian Console|UI Console/Tool|Royalties|[internal link removed: beta.caspian.console.da]|Engineers|​|​|​|​|​|​|Graphql|React / Katal / Mons / Harmony|UserID - Not tied to any business.|​|PM - srijon@|​|
|9|Caspian Contracts [Launch in Nov 2024]|UI Console/Tool|Royalties|[Digital Central beta page /features/caspian/contracts/]|Vendor Managers  
Business  
Finance,  
PMs|​|​|​|​|3 new websites in 2025|​|ECS coral service|React / Katal / Mons|UserID - Not tied to any business. Will be tied to LDAP groups for acess (BUID+GL code)|​|PM - srijon@|​|
|10|Caspian Payments|UI Console/Tool|Royalties|[internal link removed: caspian-payments.royalties.digital]  
  
DAPR Approval (on path to deprecation) - [internal link removed: dapr]|Vendor Managers  
Business  
Finance,  
PMs|​|​|​|​|​|​|Lambda -> ECS|React / Katal / Mons|BUID+GL code|​|PM - rinashc@|​|
|11|Caspian Reports|UI Console/Tool|Royalties|[internal link removed: dvs-ops.rta.digital]|Vendor Managers  
Business  
Finance,  
PMs|​|​|​|​|​|​|TBD|React / Katal / Mons|TBD|​|PM - rinashc@|​|
|12|DCHS Overrides (to be integrated with Caspian Contracts in 2025-26)|UI Console/Tool|Royalties|[internal link removed: dvs-ops]|Vendor Managers  
Business  
Finance,  
PMs|​|​|​|​|Planing to Deprecate|​|Codigo service|​|Teams|​|PM - srijon@|​|
|13|Caspian RA Viewer (beta)|UI Console/Tool|Royalties|[internal link removed: na.beta.caspian-contract-viewer.da]|Vendor Managers  
Business  
Finance,  
PMs|​|​|​|​|​|​|ECS coral service|React / Katal / Mons|Bindle locks for the BUID|​|srijon@|​|
|14|Caspian DOcumentation|UI Console/Tool|Royalties|[internal link removed: console.harmony]|Engineers, PMT|​|​|​|​|​|​|Evergreen|Evergreen|UserID - Not tied to any business.|​|srijon@|​|
|15|DART Tools|UI Console/Tool|Royalties|[internal link removed: dart-tools.integ]|Engineers|​|​|​|​|​|​|ARest|Angular 7|UserID - Not tied to any business.|​|srijon@|​|
|16|FRK Console  
  
Allow users to understand if transaction is booked in Amazon GL  
  
Ensure GL has information that is booked correctly|UI Console/Tool|Accounting Automation|N/A|Engineers, PMT, Operational Accountants|1. Operations  
  
2. Non tech and non engineer|​|​|​|Compose accounting treatments through UI|First Persona|Coral Http|React / Katal / Mons - DC recommended stack|DC Recommended|​|[kelklau](https://amzn-fgbs.slack.com/team/U01N4SJGACU)|​|
|​|Regen  
  
Tool to generate ARD|UI Console/Tool|Accounting Automation|Digital Central|FBI team using tool to generate ARD  
  
LA Clients calling Regen APIs|​|In production in Oct|Nice to have - Restrict access to FBI team  
  
Restrict to certain FBI members to manage accounting data/config|​|​|​|APIGateway + Lambda|DC recommended stack|DC Recommended|​|kelklau|​|
|17|EYWA  
  
UAT Automation tool, primarily focussed on accelerating accounting UAT|UI Console/Tool|Accounting Automation|LA Orchestration|Engineers|​|​|​|​|​|​|APIGateway + Lambda|React + DC recommended stack|DC Recommended|​|[kelklau](https://amzn-fgbs.slack.com/team/U01N4SJGACU)|​|
|18|MYCD|UI Console/Tool|Subscription|Post purchase management platform for all the Ala Carte Digital Orders.  
  
And Devices.  
  
For example, troubleshooting experiences, book read gift etc.  
  
Tier 1|Amazon Customers|​|​|​|​|​|​|​|Amazon Retail Page   
  
React + Horizonte   
  
[internal link removed: www]|Amazon customerId|​|fguglani|[wiki: MYX-V2]|
|19|YMS|UI Console/Tool|Subscription|UI tool where customers manage subscriptions.   
  
Prime/Audible/Ring|Amazon Customers|​|​|​|​|​|​|​|Horizonte + JSP|Amazon CustomerId|​|​|[internal link removed: www]  
  
  
[wiki: YourMembershipsAndSubscriptions]|
|21|Cancel Flow|UI Console/Tool|Subscription|Similar to YMS|Amazon Customers|In Production|​|​|​|​|​|​|​|​|​|​|[Quip doc 1gs9AaWxrwam]|
|20|SubsHub|UI Console/Tool|Subscription|[internal link removed: subscriptions-na]|Developers   
  
SDMs   
  
PMs of subscription APIs|No onboarding|​|​|​|Deprecating Angular and merging to BundlesHub|​|EC2|Angular + EC2hosts|User   
  
Yellow data so no need for access control  
  
Access Control is required for config changes/onboarding - POSIX groups.|​|Sr SDE : meljason@|[wiki: Subscriptions / Yodigo / 2.0]  
  
[wiki: DCCS / Commerce / Subscriptions]|
|21|Jarvis|UI Console/Tool|​|[internal link removed: jarvis-console]|​|​|​|​|​|​|​|​|​|​|​|​|​|
|22|Promotions|UI Console/Tool|Marketing & Promotions|[internal link removed: promotions-na.corp]|1. PMs - non DA  
  
2. Marketers - Internal users|Business Group Allowlisting|​|​|​|​|​|​|​|Bindle Locks for AuthZ  
  
Midway AuthN|​|​|[wiki: Starfire / DigitalPromotions / Promos_UI]|
|23|Everest  
  
LCP - Lifecycle Promotion Do X get Y  
  
Listen to   
  
DBPS|UI Console/Tool|Marketing & Promotions|[internal link removed: everest]  
  
Marketing automation tools.  
  
Customer Engagement lifecycle, send emails, nudge customers, award offers.|1. PMs - non DA  
  
2. Marketers - Internal users|Business Group Allowlisting through bindles and SIM  
  
[wiki: DREAM / Everest / UserOnboarding]|100+|1200+|​|​|​|Lambda|React & Node.js|Bindle for AuthZ  
  
Midway AuthN  
  
  
Businesses are onboarded - Event emitters are onboarded.|NA - 10k TPS for event listeners|​|[wiki: Starfire / DigitalPromotions]|
|24|Digital Discovery Onboarding|Backend Capability|Marketing & Promotions|Amazon Retail Page Widgets|​|​|Not in production.|​|​|​|​|​|​|​|​|​|​|
|25|BundlesHub - To be merged in SubsHub|UI Console/Tool|Subscription|[internal link removed: ui.beta.na.hub.bundle-authority.dccs]|​|​|​|​|​|​|​|Serverless|React|​|​|​|​|
|26|Subscription APIs|Backend Capability|Subscription|Create and Manage Subscriptions.  
  
Coral and Doc based|​|​|​|​|​|​|​|​|​|​|​|​|​|
|27|Commerce Console|UI Console/Tool|Ordering|[internal link removed: commerce-console.da]|​|​|​|​|​|​|​|​|​|​|​|​|​|
|28|Digicon|UI Console/Tool|Ordering|[internal link removed: digicon.integ]|​|​|​|​|​|​|​|​|​|​|​|​|​|
|29|Digital Pricing|UI Console/Tool|Catalog and Pricing|[internal link removed: digital-pricing-ui.aka]|​|​|​|​|​|​|​|​|​|​|​|​|​|
|30|DCPQADashboard|UI Console/Tool|Catalog and Pricing|ASIN Creator [wiki: DCPQA / DCPQADashboard]|​|​|​|​|​|​|​|​|​|​|​|​|​|
|31|DPCentral|UI Console/Tool|Catalog and Pricing|[internal link removed: dpcentral]|​|​|​|​|​|​|​|​|​|​|​|​|​|
|32|DPP Console|UI Console/Tool|Catalog and Pricing|[internal link removed: digital-publishing-console]|​|​|​|​|​|​|​|​|​|​|​|​|​|
|33|ML86 Override Tool|UI Console/Tool|Data Analytics|[internal link removed: console.harmony]|​|​|​|​|​|​|​|​|​|​|​|​|​|
|34|ActionLoggingTransparencyTool|UI Console/Tool|Data Analytics|[internal link removed: beta.console.harmony]|​|​|​|​|​|​|​|​|​|​|​|​|​|
|35|Digital Media Reports on Vendor Central|​|Royalties|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|36|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|37|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|38|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|39|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|40|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|​|

**Definitions:**
​
Capability name: a capability that is something that can be adopted by client - could be frontend/backend
Discovery mechanism/entry point: how clients discover your capability now
Customers: clients who are leveraging this capability today
Link to documentation: could be wikis/quips/etc
Domain -
Technical infrastructure - add examples
​
POCs
​
||A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|1|Domain|Financial Health (R4A)|Royalty|FRK/ Accounting|Catalog & Publishing|Pricing|Data Analytics (Odysey, bumblebee, DSI)|Customer Discovery, Marketing and Personalization|Promotions|Bundles|Ordering|Subscriptions Service|Subscription content and device management (YMS)|Content Library and Devices Page (MYCD)|Detail Page (CX)|
|2|L7 Leader|Sudhir|Rajesh Parab|Sakina|Anand|Suresh|PSrini|Rajesh Rana|Rajesh Rana|Renga|Sudhir|Sajeev|Parag Chheda|Parag Chheda|Renga|
|3|L6 SrSDE|nikhiku@, tridhab@|chatabhi@|lucchg@, tasvinde@|ramapras@, ajith@|rengasar@|dasarath@|ryyaduva@|ryyaduva@|mjay@|sukhwanp@, tridhab@|meljason@|buftk@|buftk@|mjay@|
|4|PE|​|​|​|​|​|​|​|​|​|​|​|​|​|​|
|5|PM|​|​|​|​|​|​|​|​|​|​|​|​|​|​|


## Comments

### Comment Thread 1 {#comment-1}

> offered by the Digital Acceleration (DA) teams.

Nader Shirazie: Worth checking with QA teams. There's a number of tools (dash, tigris, valix) that are a mix of UI and service.

The QA team had some lists of tools on wiki somewhere. It was quite long

Ah, this: [wiki: DCPQA / Tools3]


### Other Comments

> Thread 1

Rainy Jain: QA

---

> Thread 2

Srijon Sil: https://quip.com/UGO9EApgmBW not sure what this is. Need confirm with https://quip.com/JEE9EA7EyNf /https://quip.com/HGG9EAXpq4r

Rainy Jain: Sure Srijon

George Lucchese: Operations UI

Srijon Sil: What's the URL? If it's the evergreen link, we have it in row 14

George Lucchese: oops. Adding

Added

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | 1gs9AaWxrwam |
| Quip doc | ZtYZAuNqTicc |
| Quip doc | 1tafAnci9zzV |
| Wiki page | MYX-V2 |
| Wiki page | YourMembershipsAndSubscriptions/ |
| Wiki page | Subscriptions/Yodigo/2.0 |
| Wiki page | DCCS/Commerce/Subscriptions/ |
| Wiki page | Starfire/DigitalPromotions/Promos\_UI/ |
| Wiki page | DREAM/Everest/UserOnboarding/ |
| Wiki page | Starfire/DigitalPromotions/ |
| Wiki page | Starfire/DigitalPromotions/Promos_UI/ |
| Wiki page | DCPQA/DCPQADashboard |
| Wiki page | DCPQA/Tools3/ |
