# Digital Central Portal’s Functional Capabilities V2

| Field | Value |
|---|---|
| Type | Quip document |
| ID | Guq1AZilNeP1 |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 3987 |
| Depth | 2 |
| Found from | linked from 00UGAPIaaEmw |

## Outline

- Comments
  - Comment Thread 1 {#comment-1}
  - Other Comments

## Content

​
​
[💬](#comment-1)**Objective: **Review the draft of stack-ranked list of functional capabilities that will comprise the new Digital Central Portal.
​
**Stack Ranked High Level User Stories: **
We first work backwards from the _high level_ user stories we’d want to achieve via the portal, to ultimately help inform the portal’s functional capabilities. We seek leadership feedback and alignment on the below stack rank of the user stories.
|#|Stack Ranked High level User Stories|​|​|
|---|---|---|---|
|​|As a...|I can...|So that...|
|1|As a digital client product leader who wants to launch a new subscription (e.g., new business, new marketplace, new channel like IAP),|I can self-service discover why and what I need to do to setup my business to operate in a legally and financially compliant manner, be able to make informed decisions about my business setup, then track the progress of approvals from Accounting, Tax, Legal, and Payments teams,|So that I can launch my subscription as fast as possible, and do not need to spend cycles and unnecessary churn dealing with various Accounting, Tax, Legal, and Payment teams to generate requirement artifacts.|
|2|As a digital client product leader who wants to launch a new subscription (e.g., new business, new marketplace, new channel like IAP),|I can self-service discover all of DA’s features, make informed choices about whether to pursue standard vs customizations, and track progress of the adoption of those features,|So that I can launch my subscription as fast as possible, and am abstracted from DA’s low level details.|
|3|As a digital client developer who wants to launch a new subscription (e.g., new business, new marketplace, new channel like IAP),|I can self-service discover all of DA’s service functions and domains, be informed about which ones have extensions points made available for me to customize the default behavior via plugins, and track progress of my adoptions of service functions,|So that I can launch my subscription as fast as possible, with the flexibility to extend existing DA features.|
|4|As a DA leader who wants to add a new business setup module, DA feature, DA service function/domain, or add existing DA tool to Digital Central Portal,|I can easily discover and utilize appropriate component libraries, UX templates, tools, code samples, SDKs, etc,|So that I can make incremental and federated updates to Digital Central Portal as fast as possible|
|5|As a digital client product leader or developer who has already launched a subscription,****|I can self-service edit or make updates to my subscription (at either feature or service function level),|So that I can easily iterate on previously launched subscription as fast as possible.|
|6|As a digital client marketer who has already launched a subscription,|I can self-service run promotions and create marketing campaign journeys,|So that I can drive customer adoption of my digital products.|
|7|As a digital client leader who has already launched a subscription|I can self-service find and dive-deep into customer data,|So that I can evaluate adoption, inspect performance of my offerings, and prioritize future investments|
|8|As a digital client developer who has already launched a subscription,****|I can self-service visualize and troubleshoot eventing workflows, and dive-deep into service logs,|So that I can manage the operational lifecycle of my digital products and troubleshoot and debug specific customer issues.|

**Stack Ranked Functional Capabilities: **
We now review the stack-ranked Functional Capabilities of the Portal, informed by the stack-ranked high level stories and learnings from internal workshops with product, tech, and UX design leaders across DA ClientX and DA Digital Commerce. The Portal’s functional capabilities we define will ultimately help unblock both 1) finalization of the tech strategy for the Portal (11/24/2023) and 2) identification of high level timelines of the Portal (ETA: 11/24/2023).
​
|#|Stack Ranked Functional Capabilities|Justification (WIP)|
|---|---|---|
|1|**Authentication and Authorization: **Handles centralized authentication via Midway, since that's what widely used across Amazon internal tools.   
  
Note: Midway is also what's used for Harmony, Mons/Katal, which is leveraged by existing DA tools. By using Midway, Digital Central will be able to support better integrations with exisitng DA tools.   
  
1. access midway (Authentication)  
2. access to services using midway token (Authorization)|​|
|2|**User Accounts based on line of business: **Access control and permissions to start new onboardings (and view prior ones) based on line of digital business.   
  
E.g., Amazon employees that roll up under Blink line of business should the same access control and permissions.   
  
Authorization to Launch Acceleration features. Need to create client level account structure, and mgmt to that account. (Don't assume LDAP). This is important due to DMA.|​|
|3|**Component library and federated UX framework: **DA teams are able to create new features, pages, widgets, or modules independently by leveraging common and resuable components libraries, templates, and federated UX frameworks.|​|
|4|**Navigation: **Top level navigation, as defined by UX mocks, is implemented which includes appropriate left menu bars, header, and footer. These are visible on all screens. Context in nav bars are available by child modules so that programmatic redirects can be implemented across modules (e.g., a business setup screen redirects users to accounting setup).  
  
Multi-tier navigation is supported. E.g., user first navigates to a page from left menu bar. On that page, user can then navigate through various sequential modules. (See UX mocks for more).|​|
|5|**Basic User home page: **Implement a user homepage or landing page for the overall Digital Central application, with content to be defined by UX mocks|​|
|6|**Help menu: **Persistent help menu with info on documentation and contact information for clients or users of the portal|​|
|7|**Logging and Metrics: **Capture client onboarding metrics and provide tracking to users of the portal. Capture client adoption metrics of the service functions and features discoverable to users. Capture user engagement metrics across all pages, modules, nav, widets, search, etc. made available in the portal.|​|
|8|**User Feedback: **Ability to users to provide customer satisfaction ratings and anecdotes/feedback through an omnipresent widget.|​|
|9|**Search framework:** Ability for users to search for DA features, DA service functions, and DA domains. Search results should be sorted in a way that will help users identifying most-useful information based on given search terms.  
  
(DA developers should be able to tag DA features, DA service functions, and DA domains in a manner that can be used for filtering and/or narrowing down Search results.)|​|
|10|**Developer Documentation: **Documentation for both DA and Partner teams for best practices to develop in the framework. This should include guides to integrate with APIs, code review process, etc.|​|
|11|**Notifications: **Supports notifications within the portal that can be triggered via events (e.g., alerts client of onboarding issue that requires their attention/action, hand-offs to/from SIM tickets), or by DA teams (e.g., check out this new capability we released, here is an ongoing LSE)|​|
|MLP Cut Line|​|​|
|12|**User Accounts based on roles: **Access control and permissions to start new onboardings (and view prior ones) based roles (e.g., LDAP groups, Amazon levels) instead of only based on line of business.****|​|
|13|**Federated modules for home page: **Ability for any module to register some portion of their module to be displayed on the portal's homepage as a widget or card. Frameworks has cards.|​|
|14|**"Action required": **Various modules can register that a user needs to take an action, with a global dashboard where users can see a task list of the actions they need to complete.|​|
|15|**Optimized views based on personas: **A use can select their personas (e.g., product manager, developer, marketer) and then we optimize the portal information hierarchy and UX modules/layouts for that persona. Note: These aren’t permissions, just view based).|​|
|16|**Non-logged in home page: **Implement a non-logged to User Account landing page, with content to be defined by UX|​|
|17|**Portal discoverable on Internal Search: **Digital Central should appear on Amazon internal search ([internal link removed: is])|​|
|18|**"What's new": **Digital Central builders can register new updates and they appear in "What's new" module on the homepage and/or as notifications|​|
|19|**Bookmarking feature:** Ability for user to favorite some portion of the digital central app and have it be displayed by default on their home page|​|
|20|**Change Logs menu:** Persistent information menu, with info on version, change logs is implemented|​|
|21|**Account Activity feature: **Includes both UX and a framework that modules use to log their user actions as "account activity". E.g., actions user last took, updates,). Potential notifications on new activities.|​|
|22|**Personalizationed experiences: **Here's something you can learn from another user account that's similar to yours.|​|

**Appendix A: Calendar of Product & Tech artifacts for enabling Launch Acceleration capability**
|#|Artifacts|Objective|Owner|**Priority **|ETA|
|---|---|---|---|---|---|
|1|**Portal functional capabilities - requirements doc:** Stack-ranked Functional Components/capabilities of new Portal (e.g., navigation, search, auth and user accounts, logging/metrics, settings, UX frameworks)|Drive prioritization conversations about "what" we should build for the portal infra (and how that infra will be leveraged) with DA decision makers.  
  
Unblock the finalization of **tech strategy for DAIS **|[Quip doc QKF9EAAoLE5]Mochi [Quip doc QKF9EAAoLE5]|P0|11/10/2023|
|2|Detailed user journeys for Launch acceleration capability|Unblock the finalization of **tech strategy for Launch Acceleration capability**|[Quip doc fGZ9EAMFFkX]Hesham [Quip doc fGZ9EAMFFkX]|P0|11/17/2023|
|3|**Tech strategy for DAIS - ****Portal infra and application shell**, which needs to reflect the P0 portal functional capabilities - requirements doc.|Unblock the finalization of **2024 execution roadmap** / project plan with milestone timelines/ETAs for launch acceleration capability.|[Quip doc NNG9EAjAeGI]Hongtao [Quip doc NNG9EAjAeGI]|P0|11/24/2023|
|4|**High level timelines \(at quarter level\) for Portal infra and application shell, **based on current 2024 resource allocations.|Finalize the **draft 2024 Launch Acceleration goals** to help us take appropriate trade-offs|[Quip doc NNG9EAjAeGI]Hongtao [Quip doc NNG9EAjAeGI]|P0|11/24/2023|
|5|**1-Pager that surfaces options for making progress on Launch Acceleration in 2024, **based on high level timelines of the Portal. Will evaluate opportunities to right-size the team to accelerate timelines as well.|​|[Quip doc QKF9EAAoLE5]Mochi Li [Quip doc QKF9EAAoLE5]|P0|11/30/2023|
|6|Tech strategy for domain model for Subscriptions|Unblock the finalization of **tech strategy for Launch Acceleration capability**|[Quip doc NTe9EA6wE8t]Ganesh [Quip doc NTe9EA6wE8t]|P0|12/22/2023|
|7|**Draft 2024 launch acceleration goals** (inclusive of potential shared goals with DST)|Unblock the kick-off to deliver **2024 execution roadmap** / project plan with milestone timelines/ETAs for launch acceleration capability.|[Quip doc XKd9EAaonCI]Kim [Quip doc XKd9EAaonCI]|P0|12/22/2023|
|8|**Tech strategy for Launch Acceleration capability** (covers both long term state and incremental deliverables)|Unblock the finalization of **2024 execution roadmap** / project plan with milestone timelines/ETAs for launch acceleration capability. - will finalize work for all domain services in 2024+.|[Quip doc NTe9EA6wE8t]Ganesh [Quip doc NTe9EA6wE8t]|P0|2/23/2024|

​
**Appendix B: Raw Insights from Oct ’23 Workshops**
|Navigation|Search|Auth / User Accounts|Logging / Metrics|Settings|Workflows|UX Building / All Else|
|---|---|---|---|---|---|---|
|\[KS\] - Top level navigation \(as defined by UX mocks\) is implemented which includes appropriate menu / nav bars / footers as defined in those mocks \(P0\)|\[ML\] Search framework for DA features, DA service functions, and DA domains \(P0; P1 if we bootstrap DC with only acceleration\)|\[ML\] Each user should have a roles and permission, with a default \(probably being ability to read/write onboardings from same GL\). Line of business account. Accounts. \(P0\) Role Based access controls. \(P1\) Personas. \(P1\)|\[ML\] Ability for users to provide customer satisfaction ratings and feedback. \(P0\)|\[HD\] Notifications: Support of event-based notifications for users and builders of the portal \(aka DA teams, business partner teams, clients\). This should include email notifications and notification on the portal. \(P1\)|Approval workflows to Tax, Accounting, Payments, Legal for business setup|\[ML\] There should be default component libraries and templates for DA teams to surface features / services information \(Duplicate\)|
|\[SK\] Information hierarchy ordered by HVAs and defined by persona role category \(P1\)|\[HD\] Ability to categorize content and features in tags that could be used for filtering and narrowing down search \(P0, P1 if Search framework is P1\)|\[KS\] - User accounts can be tagged to one or more personas, which various UX modules can use to determine layout. UI is implemented to enable a user to select their personas \(these aren’t permissions, just view based\). \(P1 - duplicate\)|All||\[KS\] - Account Activity feature \(e.g. actions user last took, updates, changes\) is implemented \(both the UX and a framework that modules use to log their user actions as “account activity”\) - With notifications on new activity. \(P2\)|\[ML\] Dynamic rending of UX based on updates to Biz Setup registry? \(duplicate\)|
|\[KS\] - Nav widgets \(menus / side bars / header / footer etc.\) are visible on all screens. Context in these bars is available by child modules so that programmatic redirects can be implemented across modules. \(All nav is visible by default, need way to access contents of navigation.. e.g., I’m on biz setup screen, and redirect users to accounting setup screen\). \(P0\)|\[SK\] Sort by \(most relevant, most used\) that will easily identify most-useful information based on given search terms. P1|**\[HD\]Authentication:**********Handles the centralized authentication, we should use Midway as an authentication mechanism since its whats used for Harmony, Mons/Katal - will have better integration with current DA portals. P0|\[SK\] Standard set of operational health metrics \(P1\)||\[KS\] - Account action feature, where various modules can register that a user needs to take an action, with a dashboard where users can see the actions they need to do. See a task list that you need to complete. Global feature. \(P1\)|\[ML\] What You See is What You Get \(WYSIWYG?\) \(P2\)|
|\[KS\] - Help menu with info on documentation, contacts, etc. is implemented \(P0\)|\[HD\] Integration with Amazon Search. [internal link removed: is] \(P1\)|\[HD\] Support for 2-level accounts: Support the concept business Account and attach users with roles are permissions to edit different areas \(Duplicate - P1\)|\[HD\] Reporting and Analytics for 1\) client onboarding progress 2\) monitor client engagement \(P0\)||\[HD\] Feature Registration: \(This is probably ClientX Work\) Ability for PMs to create a new feature and add documentation and configurations needed with no engineering effort|\[HD\] Components should be reusable. Not only rely on the standard design system \(Meridian\) since Meridian has different options for same behavior components and we want the client experience to feel that is 1 product built by 1 team \(Duplicate\)|
|\[KS\] - Info menu, with info on version, change logs, links to updates, etc. is implemented. \(P2\)|||\[SK\] Capture engagement metrics \(most visited, drop-offs, etc.\) for pages, links, launched features, category areas \(P0\)||\[SK\] Component discovery mechanisms to maximize reusability. \(here’s something another team did \(best practice, golden path\), do you want to try it\). \(P1 \)|\[HD\] Documentation for DA and Partner teams for best practices to develop in the framework. This should include guides to integrate with APIs, code review process, etc. \(P0\)|
|\[KS\] - Ability for user to favorite some portion of the app and have it be displayed by default on their home page \(P2\)|||||\[HD\] Ability to create a new page with reusable components in less than 1 day of development. Since will enable creating different views for different partner business teams to see the information that they need for approvals. Common and reusable component library, so teams don’t need to implement triggers/controls from scratch. \(P0\) Ability to attach UX renderers to data models. \(P1\) When tax changes guidance or decision tree on compliance registry, how do we dynamically update UX. \(P1\)||
|\[KS\] - Implement a user home page / landing page for the overall Digital Central app, with content to be defined by UX mocks. \(P0\) Ability for any module to register some portion of their module to be displayed on the home page. Frameworks has cards. Rayman doesn’t need to make update to put card on homepage \(P1 - can hardcode to start\)|||||\[HD\] Ability for DA teams to contribute to DC \(new features, new pages, new widgets\) independently leveraging common component libraries and federated UX frameworks. \(P0\)  develop custom features that are needed for their usecases and requires integrations with their systems.||
|\[KS\] - Implement the “non-logged in to client Account” home page / landing page for Digital Central, with content to be defined by UX \(P1\) New Card|||||||
|\[HD\] Ability to update Home Page experience based on the User Role and Team \(Duplicate\)|||||||
|\[HD\] Ability to have focused navigation based on the area of focus. e.g. in launch acceleration, there should be a launch. Multi-Tier navigation framework. \(P0\)|||||||
|What’s new card to drive adoption \(P1\)|||||||

​


## Comments

### Comment Thread 1 {#comment-1}

> Objective:Review the draft of stack-ranked list of functional capabilities that will comprise the new Digital Central Portal.

Heidi Smeller: please add a definition of the portal and some light context for how it fits into our larger DA strategy


### Other Comments

> Thread 1

Hesham Darwish: we should add to this user story the ability to iframe existing tools

---

> Thread 2

Kim Stewart: Against the whole app or a single module within the app

Against the whole app or a single module within the app

Mochi Li: maybe both.

maybe both.

Kim Stewart: Oh yeah, I meant both :)

Oh yeah, I meant both :)

---

> Thread 3

Kim Stewart: Also includes implementation of the UX for a user to log-in, and the display of non-logged in status

Also includes implementation of the UX for a user to log-in, and the display of non-logged in status

Mochi Li: oh good point. Yes

oh good point. Yes

---

> Thread 4

Mochi Li: can incur tech debt ; single point solution -> global

can incur tech debt ; single point solution -> global

---

> Thread 5

Mochi Li: https://quip.com/fGZ9EAMFFkX - did ;we interpret this correctly?

https://quip.com/fGZ9EAMFFkX - did ;we interpret this correctly?

Hesham Darwish: Yes!

Yes!

---

> Thread 6

Mochi Li: on rayman's roadmap

---

> Thread 7

Kim Stewart: We should make the DMA tie in on this explicit. This is the same LOB used for DMA.
👍 1

Mochi Li: Yes agree, will do

Hongtao Chen: backend feature

Kim Stewart: https://quip.com/NNG9EAjAeGI - Can you expand?

---

> Thread 8

Tim Barber: Implementation wise, I think this might be the same as 12. Your line of business personal are probably represented by LDAP groups anyway.

Kim Stewart: AFAIK, there isn't an LDAP, or org. structure, or other existing unit that defines who has access to a LOB. This is a missing auth. definition across Amazon. https://quip.com/bNR9EABikDm can help deep dive into this.

---

> Thread 9

Heidi Smeller: I'm not sure I follow what we're saying here. What customer data would Launch Acceleration / Digital Central have knowledge of? Why do we think that's the right model?

Mochi Li: these would ideally be funnel performance metrics against the digital offerings, so that clients can make data-driven decisions on what to do.

---

> Thread 10

Heidi Smeller: Think there's a use case where the client can visualize/understand what DA services/capabilities their using. Could be separate or combined with this use case.
👍 1

Mochi Li: yeah 100% agree.

---

> Thread 11

Kim Stewart: Flagging for discussion on what is cross-cutting versus scoped to Launch Acceleration here.
👍 2

---

> Thread 12

Hongtao Chen: UX framework enables federated complement development but it won't restrict the UI framework in each component.

Hesham Darwish: The Component Library should restrict UI framework tho, no?

Kim Stewart: These are requirements for the Digital Central portal, not the framework.

Steven Ketchum: https://quip.com/NNG9EAjAeGI please expand. I don't believe we'd advocate a CX that contains multiple different UIs.

---

> Thread 13

Tim Barber: There are multiple levels to this. 

Midway authentication will authenticate the site and our api gateway will pass through this token to downstream services. This ask sounds like its just talking about the authentication to the website and not centralized authentication to downstream services.

Mochi Li: Good call-out. It should be both levels of authentication, per Rayman's point?
👍 1

Heidi Smeller: Please add to the explanation and a "so what/that" to further clarify what constitutes delivery
👍 1

---

> Thread 14

Kim Stewart: Just sanity checking. Without this in the MLP, this means anyone in a LOB will have the ability to update a launch (to the extent that launch acceleration supports updates).

Mochi Li: yes correct

Prashant Brahme: Looking at how broad the LOBs are here, isn't it risky to allow access control across a LOB?

[package LineOfBusinessModel, file model/LineOfBusiness.xml L23]

---

> Thread 15

Hongtao Chen: backend feature

Kim Stewart: https://quip.com/NNG9EAjAeGI - Can you expand?

Heidi Smeller: similar to hongtao's comment, we need both front end and back end functional work to deliver (e.g., where will we store, are we using an existing AMZN customer sentiment collection mechanism?)

Hongtao Chen: the feature requires a frontend component but more backend support, like service and storage.

Kim Stewart: Thanks - I wasn't taking any of these requirements as front-end only. They are all functional requirements.
👍 1

---

> Thread 16

Heidi Smeller: for which audience?

Mochi Li: for clients who are using the portal.

Heidi Smeller: state that explicitly. might also need to call out what we need to deliver for our DA teams as well? any tools and/or documentation we want to generate?

Tim Barber: I think this will be similar to search. We can provide the means for teams to connect help content to different parts of the application, but actually providing the content is up to contributing teams.

---

> Thread 17

Kim Stewart: Per earlier discussion - This is a global search function (with global search results), not searching within a distinct application context hosted on Digital Central with search results local to that context.
👍 1

Mochi Li: Kim - when you say "global", you mean DA-wide correct?

Kim Stewart: I mean within the scope of the Digital Central app.

Mochi Li: yes makes sense

Tim Barber: I think another way to think about this is that we will provide:

1. A searchbar component in the application header

2. Both short and full page result views when a term is entered

3. A federated "fan out" search mechanism where teams may provide search implementations. These implementations may reach out to 'n' services to fulfill the search results

4. A built in search mechanism that allows contribution based results. ie a user searches for "Axon" and is directed to the proper experience under the FRK area.

---

> Thread 18

Tim Barber: I think we should understand this as 2 things. 

1. DAIS will provide support to any application to load a component as the "home page' experience, when using a standardized layout (like digital central).

2. Once the above is enabled, the content in that homepage may come from multiple teams depending on its design. We can commit to creating the base experience, but not necessarily to providing its content (again, contingent upon the UX design)

---

> Thread 19

Prashant Brahme: I feel previewing CX feature selections should be a capability too considering clients will configure CX for TYP, Detail Pages

Mochi Li: Yes will add. Will be below MLP cut line though.
👍 1

---

> Thread 20

Kim Stewart: I assume this is a polished version of the info that can be used for the future. Some of this info is critical to launch acceleration getting started, but heard that Tim will share that next week :)

---

> Thread 21

Kim Stewart: Discussed expanding this - Be more clear on backend event types, persistence, etc.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | QKF9EAAoLE5 |
| Quip doc | fGZ9EAMFFkX |
| Quip doc | NNG9EAjAeGI |
| Quip doc | NTe9EA6wE8t |
| Quip doc | XKd9EAaonCI |
| Package | LineOfBusinessModel |
