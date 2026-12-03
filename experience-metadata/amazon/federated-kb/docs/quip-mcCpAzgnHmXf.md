# Digital Central Admin Requirements

| Field | Value |
|---|---|
| Type | Quip document |
| ID | mcCpAzgnHmXf |
| Project | Federated KB (linked) |
| Words | 2336 |
| Depth | 2 |
| Found from | linked from Ub69AXYIF9hK |

**Doc details as stated in the doc:**

- **Version Control**

## Outline

- 1. Summary
- 2. Objectives
- 3. User Personas
- 4. Access Control
- 5. High-level Requirements
- 6. Detailed Requirements
- 7. Mocks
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
  - Other Comments

## Content

**Version Control**
||A|B|C|D|
|---|---|---|---|---|
|1|#|Description|Status|Date|
|2|1|Initial High Level Requirements - Reviewed w/team|Completed|1/17/2025|
|3|2|Detailed Requirements with Mocks|In-Progress|1/31/2025|
|4|​|​|​|​|
|5|​|​|​|​|
|6|​|​|​|​|

## 1. Summary
The Digital Central Admin Console enables DA teams to register and manage their UI consoles and services within Digital Central. This self-service application main goal is to collect up-to-date information about DA’s services and UI tools. This project supports ClientX S-team goal to create a unified discovery experience in Digital Central
## 2. Objectives
* Enable registration of 100% of DA UI consoles and services in Digital Central by Q2 2025
* Provide a self-service way for DA teams to maintain their supported use-cases and documentation
* Support DC’s Navigation, Search, and Agent experience - which will improve discoverability of all DA tools and services
## 3. User Personas
Primary user for this phase is DA teams including:
* Product Managers
* SDMs
* Senior SDEs
## 4. Access Control
* Internal DA Access Only
* All DA teams should have access to register new services/consoles
* [💬](#comment-1)All DA teams should have access to view all already registered services/consoles
* All DA teams should be able to update information for [💬](#comment-2)any service/console
## 5. High-level Requirements 
* As a DA member, [💬](#comment-3)I want to register a new UI console/service in Digital Central so that clients can discover and use our offering
 * I want to specify use cases for my service/console so that clients can understand when to use it
 * I want to add all documentations about my service/console so that clients understand how to use it effectively
 * [💬](#comment-4)I want to manage my team's contact information so that clients know how to reach us
* As a DA member who already registering the information, I should be able to submit this information for approval so it can be used in DC’s navigation, search.
 * [💬](#comment-5)Require review from a POC (to be added by the person insterted, and clientX team)
 * Approval SLAs
* As a DA member, I want to edit/update existing documentation and information about my service/console so that clients always have current information
**Sample \(Not complete/final list\) of inputs:**
​
[💬](#comment-6)Console Information:
 * Console Name
 * Short Description (250 chars max)
 * [💬](#comment-7)[💬](#comment-8)Long Description (supports rich text)
 * Primary DA Domain (dropdown for Navigation top level category: Subscription, Marketing, Data, Catalog, etc.)
 * Secondary DA Domain (text based to see how else can they organize the data)
 * Console URL [💬](#comment-9)(beta/prod) - beta is optional
 * Console Type (dropdown: Management Console, Analytics Dashboard, Configuration Tool, etc.)
 * [💬](#comment-10)[💬](#comment-11)Primary UseCase
  * URL per usecase (if applicable)
 * [💬](#comment-12)Additional Use Cases (can add multiple) - optional
  * URL per usecase (if applicable)
 * Target Persona (PM, engineer, marketing, vendors,etc)
 * Support Info (team email, slack channel, oncall link, cti)
 * Roadmap (Link?) - link to a doc or wiki - optional
 * [💬](#comment-13)Audit control of entry (who last edited it and when)
​
[💬](#comment-14)Service Information:
 * Service Name
 * Short Description (250 chars max)
 * Long Description (supports rich text)
 * Primary DA Domain (dropdown for Navigation top level category: Subscription, Marketing, Data, Catalog, etc.)
 * Secondary DA Domain (text based to see how else can they organize the data)
 * Service Type (REST API, GraphQL, Event-driven, etc.)
 * Primary UseCase
 * Additional Use Cases (can add multiple) - optional
 * API Documentation URL - links to explorer ([💬](#comment-15)prod/beta/gamma)
 * Service Dependencies - free text - optional
 * Integration requirements - free text - optional
 * Monitoring/service health url - jarvis, cloud monitoring etc
 * [💬](#comment-16)Documentation - Links to all docs that could be helpful for our clients - need to enter atleast 1 doc
  * [💬](#comment-17)Integration guide
  * architecture diagram
  * migration guide (if applicable)
  * Additional documentations - can add alot of links here
 * Support Info (team email, slack, oncall link)
 * [💬](#comment-18)[💬](#comment-19)Roadmap - optional
 * Version control of entry (who last edited it and when)
P1 - baseline audit/approval
## 6. Detailed Requirements
|Req #|P#|Req Type|Feature/Components|User Stories|Acceptance Criteria|Visual|
|---|---|---|---|---|---|---|
|1|P0|User-Facing|Register UI Application|As a DA team member, I want to register a a native DC UI console so that clients can discover and use our offering.|* I can access the registration form from the Digital Central Admin Console homepage.
* I can select the type of capability \(Application or Service\).
* I can choose between External Application or Digital Central Native Application.
* I can input the following details: Application/Service name, Application type \(dropdown selection\), Short description \(max 250 characters\), Long description \(max 5000 characters\), Category and sub-category, Target persona, Search keywords \(max 10\)
* I can add up to 10 use cases with descriptions and optional links.I
* can add route for the application on DC
* The system saves my registration as a draft until submitted for approval|https://www.figma.com/design/N9Jqfl0vcks2DRfxzvLVXe/DC-Platform?node-id=280-4280|
|2|P0|User-Facing|**Register UI Application**|As a DA team member, I want to register an external DC UI console so that clients can discover and use our offering.|* I can access the registration form from the Digital Central Admin Console homepage.
* I can select the type of capability \(Application or Service\).
* I can choose between External Application or Digital Central Native Application.
* I can input the following details: Application/Service name, Application type \(dropdown selection\), Short description \(max 250 characters\), Long description \(max 5000 characters\), Category and sub-category, Target persona, Search keywords \(max 10\)
* I can add up to 10 use cases with descriptions and optional links.I
* can add application links for different environments \(e.g., prod, beta\).
* I can specify the hosting platform and presentation framework.
* The system saves my registration as a draft until submitted for approval|​|
|3|P0|User-Facing|Register Service|As a DA team member, I want to register a DA service so that clients can discover and use our offering.|Requirements Pending based on Automation|​|
|4|P1|User-Facing|Approval|As a DA team member, I want to submit my registered information for approval so it can be used in Digital Central's navigation and search.|​|​|
|5|P0|User-Facing|Edit|As a DA team member, I want to edit existing documentation and information about my service/console so that clients always have current information.|​|​|
|6|P0|User-Facing|View|As a DA team member, I want to view all registered services and consoles so that I can understand what capabilities are available in Digital Central.|​|​|

## 7. Mocks
https://www.figma.com/design/N9Jqfl0vcks2DRfxzvLVXe/DC-Platform?node-id=280-4280


## Comments

### Comment Thread 1 {#comment-1}

> All DA teams should have access to view all already registered services/consoles

Nitish Sekar: Will this not implicitly be handled by the DC Home Page?
👍 1

### Comment Thread 2 {#comment-2}

> any

Nitish Sekar: Any or their?
👍 4

Prashant Brahme: I'm unsure about allowing access across due to data integrity concerns

Rainy Jain: With shared ownerships among PMs and Devs, do we want to own the overhead of identifying right people? Since this is internal and assuming we have audits and approval we can rely on best interest of people rather than managing permissions at service level.
👍 1

Hesham Darwish: I was thinking about this - trading off the guardrail of this vs approval

if we have approval, do we need this?

### Comment Thread 3 {#comment-3}

> I want to register a new UI console/service in Digital Central

Sriram Thirunagari Parthasarathi: as a tenant right, like for ex. Caspian/Eywa registering their console to DC ?

Hesham Darwish: not only as a tenant - anyone in DA who owns a console or service - even who is not a tenant of DC

### Comment Thread 4 {#comment-4}

> I want to manage my team's contact information so that clients know how to reach us

Aditi Shukla: Will clients need to reach out to all teams to get access?

Hesham Darwish: Yes, because most UI consoles will have their own access control in the begining

### Comment Thread 5 {#comment-5}

> Require review from a POC (to be added by the person insterted, and clientX team)

Prashant Brahme: Maybe a hybrid option as well with an internal signoff and then a ClientX signoff?

### Comment Thread 6 {#comment-6}

> Console

Samarth Singhal: Are we calling them application or consoles?

Hesham Darwish: Im fine with both - I think application is more general, right?

Samarth Singhal: I'm using application so far with any UI, service for non-UI, and capabilities - to depict core offerings (only LA so far)

Hesham Darwish: then we go with application

you can register an application or a service

### Comment Thread 7 {#comment-7}

> Long Description (supports rich text)

Kyle Short: Would be helpful in the mocks/low-level design to know what rich-text features should be supported

### Comment Thread 8 {#comment-8}

> Long Description (supports rich text)

Kyle Short: Would be helpful in the mocks/low-level design to know what rich-text features should be supported

### Comment Thread 9 {#comment-9}

> (beta/prod) - beta is optional

Nitish Sekar: Since DC only has Beta and Prod endpoints, is the expectation going to be that (for apps not hosted on DC) each stage will route to the corresponding stage/endpoint for the DA tools?

Rainy Jain: we can add this a note and rely on owners to identify based on nature of their apps?

Hesham Darwish: Yes - For clients they will always be routed to Prod

### Comment Thread 10 {#comment-10}

> Primary UseCase

Samarth Singhal: Is this tied to URL? or a free text to list use-cases at the console level

Hesham Darwish: yes I want them to enter a usecase then a corresponding url if it exists
👍 1

### Comment Thread 11 {#comment-11}

> Primary UseCase

Samarth Singhal: Is this tied to URL? or a free text to list use-cases at the console level

Hesham Darwish: yes I want them to enter a usecase then a corresponding url if it exists
👍 1

### Comment Thread 12 {#comment-12}

> Additional Use Cases (can add multiple) - optional

Nitish Sekar: I assume some DA tools can have different URLs for different use cases they support. To save the user some time and clicks, should we store use cases optionally mapped to the corresponding URL? This could let us render multiple ingress cards to a single UI tool, similar to LA on DC.
👍 1

Hesham Darwish: Yes! This assumes that all the tools support this but I like this alot

Rainy Jain: I would be more inclined to register the other tool as a new tool though.

domain can be same

Hesham Darwish: its the same tool in this case

but have 2 different usecase - aka launch a IAP subscription vs launch a bundle

### Comment Thread 13 {#comment-13}

> Audit control of entry (who last edited it and when)

Rainy Jain: Audit vs Version. Do we have a use case where user wants to go back to previous version?

Hesham Darwish: Audit!

updated

Samarth Singhal: Does every edit trigger the approval workflow (a new approval required)?

### Comment Thread 14 {#comment-14}

> Service Information:

Nitish Sekar: How do we envisage using this information initially?

I assume this would feed into our documentation website eventually. But I'm curious about the short-term

Aditi Shukla: We could use the service registry to determine access for users, so could we use it to store bindles related info as well?

Nitish Sekar: ^ I assume we would, for the "tenant registry" use cases in our access control requirements. But that should be required for federated apps in DC, not external UI tools. We can have that as a field in the console.
👍 1

### Comment Thread 15 {#comment-15}

> prod/beta/gamma

Prashant Brahme: I'm guessing these are urls to their explorers

If not, we should add

Samarth Singhal: This feels duplicate from Docs

### Comment Thread 16 {#comment-16}

> Documentation - Links to all docs that could be helpful for our clients - need to enter atleast 1 doc

Prashant Brahme: Can we also allow random documentation dump that we eventually feed to the Chatbot KB?

Reason being some services might have a lot of documentation that wouldn't fall under these categories

Hesham Darwish: agreed

Samarth Singhal: Is this captured as links?

Hesham Darwish: yes

### Comment Thread 17 {#comment-17}

> Integration

Kyle Short: Is this embedded documentation or an external link?

Hesham Darwish: external links for this phase

We will add embedded documentation when with the ability to automate documentation for services

Rainy Jain: Note for Samarth - Lets also add info button to request access and have alll child wikis/docs listed separately.

### Comment Thread 18 {#comment-18}

> Roadmap - optional

Kyle Short: Do you envision this to be an image that they upload, or would we want to generate an interactive roadmap from what they provide? I'm guessing image to start?

Rainy Jain: Quip?

Hesham Darwish: yea we will force a specific format

dont have clarity and preference on that yet - Im running a survey for PMs/SDMs
👍 1

### Comment Thread 19 {#comment-19}

> Roadmap - optional

Kyle Short: Do you envision this to be an image that they upload, or would we want to generate an interactive roadmap from what they provide? I'm guessing image to start?

Rainy Jain: Quip?

Hesham Darwish: yea we will force a specific format

dont have clarity and preference on that yet - Im running a survey for PMs/SDMs
👍 1


### Other Comments

> Thread 1

Sriram Thirunagari Parthasarathi: not clear on this part, the documentation is intended for internal DA or the clients using the application ?

Hesham Darwish: for clients - I think i need to specify here

---

> Thread 2

Rainy Jain: What is the supported format of this documentation, quips/wikis/pdfs/doc.x

## Links found

| Kind | ID or name |
|---|---|
| Figma file | N9Jqfl0vcks2DRfxzvLVXe |
