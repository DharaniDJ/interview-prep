# Digital Central Feature Adoption Journeys

| Field | Value |
|---|---|
| Type | Quip document |
| ID | I76UAUWoPaqG |
| Project | Dynamic BRD |
| Words | 2587 |
| Depth | 0 |
| Found from | seed: projects.md index |

**Doc details as stated in the doc:**

- Version Control

## Outline

- 1. Background
  - 1.1 Purpose
  - 1.2 Key Definitions & Prioritization
  - 1.3 Objectives
- [💬](#comment-7)2. Requirements
- 3. UX Visuals
- [💬](#comment-8) List of Features
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}
  - Comment Thread 5 {#comment-5}
  - Comment Thread 6 {#comment-6}
  - Comment Thread 7 {#comment-7}
  - Comment Thread 8 {#comment-8}
  - Other Comments

## Content

**  
2/15 review AIs**
* Add Priority on List of features
* Update mocks based on feedback (comments in prototype) - edit/country/
* Supporting Edit
* Defining the user experience for Standard vs non-standard (what is the minimum bar)
----------------------
Version Control
||A|B|C|D|
|---|---|---|---|---|
|1|#|Description|Status|Date|
|2|1|BRD 1.0 with Mocks|Completed|4/15/2026|
|3|​|​|​|​|
|4|​|​|​|​|

## 1. Background
### 1.1 Purpose
The purpose of this document is to present high-level requirements and UX mock-ups for Post-launch feature adoption in Digital Central.  Post-Launch Feature Adoption is a 2026 Big Rock and part of Digital Central S-team goal in 2026.
### 1.2 Key Definitions & Prioritization
* P0 Prioritization: Denotes requirements that are must-have
* P1+ Prioritization: Denotes requirements that are expected to be required for future iterations based DC’s evolution )
* Global Menu: Main navigation menu providing access to capabilities, applications, and services
* Business Profile: A business identifier
### 1.3 Objectives
* Enable Client PMs to have a guided experience (automated in case of standard features) to adopt any DA supported feature without manual/offline coordination across DA, Tax, Accounting, or compliance teams.
* [💬](#comment-1)[💬](#comment-2)Reduce post-launch feature adoption calendar time
* [💬](#comment-3)[💬](#comment-4)Support all Amazon digital businesses — including those that did not use DC for their initial launch
* [💬](#comment-5)[💬](#comment-6)Build the system generically so that any DA feature is automatically available for adoption through this experience.
* Surface all onboarding tasks, approvals, and system configuration statuses in a single feature dashboard so Client PMs can track progress and take action without navigating multiple tools.
## [💬](#comment-7)2. Requirements
#### 2.1 User Stories and Acceptance Criteria
|Req #|P#|Req Type|Feature/Components|User Stories|Acceptance Criteria|
|---|---|---|---|---|---|
|1|P0|User-Facing|Feature Discovery|As a DC user I should be able to discover any feature through different routes in LA|1. Through Search and Parker  
2. Through Feature Hub  
3. Through Business Hub (Not defined yet)   
4. Through DC Navigation (Not defined yet)|
|2|P0|User-Facing|Feature Hub|As a Client PM, I need a Feature Hub page showing all available DA features so that I can browse, search, and select a feature to adopt.|Page displays a grid of feature cards for all features registered in DC.   
  
Users should be able to filter by outcome (All, Retention, Acquisition, Growth, Management) .  
  
Users should be able to search by feature  
  
Each feature card displays: feature name, short description, business outcome tag, star rating, and a "standard" badge for features that are standardized and offer automated onboarding through DC.|
|3|P0|User-Facing|Feature Detail Page|As a Client PM, I need to land on a Feature Detail Page so that I can understand a DA feature's capabilities and configurations before initiating adoption.|Page displays: feature name, tagline, description, eligible product types, and a "Start onboarding" CTA. Page content is sourced from the Feature Registry. Breadcrumb: Digital Central > Feature Hub > [Feature Name].|
|4|P0|User-Facing|Feature Detail Page — Parker Insights|As a Client PM, I need to see a contextual AI insight about the feature so that I can understand its relevance for my business before I start onboarding.|A Parker Insights panel is displayed on page load with a context-aware recommendation (e.g., "Similar subscription businesses use this feature to reduce churn. Recommended for marketplaces with higher seasonal churn."). Panel includes a timestamp and is dismissable by the user.|
|5|P0|User-Facing|Feature Detail Page — Available Configurations|As a Client PM, I need a read-only preview of all configuration categories before I start onboarding so that I understand what I will be setting up.|Displays all configuration categories for the selected feature in a card grid, sourced from the Feature Registry. Each card shows: category name and short description.. Clicking on each of the cards open up the card for more detailed descriptions and options available|
|6|P0|User-Facing|Feature Detail Page — Feature Preview|As a Client PM, I need to see a visual preview of the customer-facing UX for this feature so that I understand what subscribers will experience.|A Feature Preview panel displays a visual representation of the customer-facing UI related to this feature. This is just a screenshot and will not change per business or per configurations|
|7|P0|User-Facing|Feature Detail Page — Marketplace Readiness|As a Client PM, I need to see the availability of this feature across marketplaces, whether its standard or not, and estimated timeline so that I can plan accordingly before initiating onboarding.|Marketplace Readiness table displays: Marketplace, Onboarding Type (Standard / Non-standard), Estimated Onboarding Time, and Notes. Standard marketplaces display ~2 weeks. Non-standard marketplaces display "Varies" with a note that additional tax, accounting, or payment setup is required outside DC. A footnote explains: "Standard marketplaces have pre-configured tax, accounting, and payment setups. All other marketplaces require additional setup outside Digital Central."|
|8|P1|User-Facing|Feature Detail Page — Related Features|As a Client PM, I need to see related DA features on the Feature Detail Page so that I can discover complementary capabilities for my product.|A Related Features section displays up to three related feature cards (same format as Feature Hub cards). Related features should be in the same category (Retention, Conversion, Customer Experience)|
|9|P1|User-Facing|Feature Detail Page — Contact Feature Owner|As a Client PM, I need to know who to contact to get more info about this feature before starting onboarding.|Three support options are displayed: (1) File an intake on DC — opens a DC Intake; (2) Ask on Slack — opens DC help Slack channel; (3) FAQ — opens a feature-specific FAQ page (shown only if it exists)|
|10|P0|User-Facing|Onboarding Entry — Marketplace & Date Modal|As a Client PM, I need clicking "Start onboarding" to open a modal collecting my target marketplace (showing only the marketplace where my business is launched and this feature do not exist) and desired launch date so that I can initiate onboarding without leaving the Feature Detail Page.|Clicking "Start onboarding" opens a modal titled "Select a marketplace." Modal contains: (1) Marketplace dropdown pre-filtered to only launched marketplaces, with helper text "Only launched marketplaces are shown."; (2) Desired launch date date picker (MM/DD/YYYY) with helper text "This helps us estimate your onboarding timeline and track progress. You can change this later."; (3) Cancel and "Continue to configuration" CTAs. Cancel returns user to Feature Detail Page without saving. Clicking "Continue to configuration" navigates to the Feature Configuration page.|
|11|P0|User-Facing|Feature Requirements|As a DC user who initiated an onboarding, you should see all the configurations/requirement options for you to select from|This should be exactly similar to LA  
  
These requirements/configurations should have standard/non-standard tags and should be the same experience like LA|
|12|P0|User-Facing|Review Feature Configuration|As a DC user who selected requirements/configs for my feature, I should be directed automatically to the review page so that I can validate and share with shareholders before confirming|This should be exactly similar to LA|
|13|P0|Backend|Logging & Metrics|As a DC and Feature owner PM, I need all key user actions and system events logged so that we can measure adoption rates and identify workflow bottlenecks.|Metrics:  
  
1. # of users landed on a feature page  
2. # of onboardings started  
3. # of launch workflows started (submitted requirements)   
4. Time to adopt each specifc feature  
5. Time to complete each task group within a feature onboarding|
|14|P0|Backend|Feature Config updates|As a DC PM, I should be able to update feature landing page and configurable sections so that features are continously up to date|Tech to define how the edit can happen - config file/selfsservice|

## 3. UX Visuals
Link to Figma Prototype: https://www.figma.com/proto/CXrgUqiVPmgkzKvGBpk95U/130-DC-Feature-Adoption-North-Star?node-id=4155-36043&t=6wMhSHYYokdf6kDD-0&scaling=contain&content-scaling=fixed&page-id=48%3A1791&starting-point-node-id=4260%3A64907
​
​
[image: Frame 2 (1).png][image: Frame 5.png][image: Frame 6.png][image: Feature Detail Page.png]​
[image: Modal example.png][image: Feature Launch Dashboard.png]​
## [💬](#comment-8) List of Features
​
final list:
​
[https://amazon-my.sharepoint.com/:x:/r/personal/heshamid\_amazon\_com/\_layouts/15/Doc.aspx?sourcedoc=%7B3C5934A5-584B-4968-B056-B9EEA7F5F080%7D&file=DC\_2026\_Feature\_Onboarding\_Matrix\_v3.xlsx&action=default&mobileredirect=true&DefaultItemOpen=1&wdwpf=c](https://amazon-my.sharepoint.com/:x:/r/personal/heshamid_amazon_com/_layouts/15/Doc.aspx?sourcedoc=%7B3C5934A5-584B-4968-B056-B9EEA7F5F080%7D&file=DC_2026_Feature_Onboarding_Matrix_v3.xlsx&action=default&mobileredirect=true&DefaultItemOpen=1&wdwpf=c)
​
​
All potential features
|#|Category|Features|Standard|Product Type|Product Owner|
|---|---|---|---|---|---|
|1|Subs|Pause & Resume|Standard in 2026|1P Subscription|Sandeep|
|2|​|Pause Subscription during Payment Failure|Standard in 2026|1P Subscription|Sandeep|
|3|​|Plan Transitions Prorations|Standard in 2026|1P Subscription|Sandeep|
|4|​|Plan Transitions Capabilities (Downgrade & Upgrade)|Standard in 2026|1P Subscription|Sandeep|
|5|​|Plan Transitions Prorations|Standard in 2026|IAP Subscription|Nick|
|6|​|Plan Transitions Capabilities (Upgrade/Downgrade)|Standard in 2026|IAP Subscription|Nick|
|7|​|Cancellations and Refunds|Standard in 2026|1P Subscription|Sandeep|
|​|​|UCB|Standard|IAP Subscription|Nick|
|8|​|Subscription Gifting|Standard in 2026|1P Subscription|Britta|
|9|​|Family Plan|Non-Standard|1P Subscription|TBD|
|10|​|Family Plan|Non-Standard|IAP Subscription|Nick|
|11|​|Multi-currency support|Non-Standard|1P Subscription|TBD|
|12|​|Prime Pricing|Non-Standard|1P Subscription|TBD|
|13|​|Resubscribe|Standard|IAP Subscription|Nick|
|14|​|Free Trial|Standard|1P Subscription|Sandeep|
|15|​|Free Trial|Standard|IAP Subscription|Nick|
|16|​|Cross Sell|Non-Standard|IAP Subscription|Nick|
|17|​|Wallet Cycling|Standard|1P Subscription|Jason/Sandeep (TBD)|
|18|​|Monthy Payment Installments for annual plans|Non-Standard|1P Subscription|Sandeep|
|19|​|IAP Notifications|Non-Standard|IAP Subscription|Nick|
|20|​|New Subscription Tiers and Offers|Standard|1P Subscription|Aji (My Products)|
|21|ALC|Pre-order|Non-Standard|1P ALC|TBD|
|22|​|Borrowing|Non-Standard|1P ALC|Britta|
|23|​|ALC gifting|Non-Standard|1P ALC|Britta|
|24|​|Cross Sell|Non-Standard|IAP ALC|Nick|
|25|​|Add to Cart|Non-Standard|1P ALC|TBD|
|26|Royalty|Recoupable Advance|Non-Standard|Royalties|Sage|
|27|​|Minimum Revenue Guarantee|Non-Standard|Royalties|Sage|

​
​
​


## Comments

### Comment Thread 1 {#comment-1}

> Reduce post-launch feature adoption calendar time

Phyllis Jin: This should be in the scope of automation? But the P0 is to create guided workflow first?

Hesham Darwish: Yes, but even the guided experience should reduce adoption calendar time

### Comment Thread 2 {#comment-2}

> Reduce post-launch feature adoption calendar time

Phyllis Jin: This should be in the scope of automation? But the P0 is to create guided workflow first?

Hesham Darwish: Yes, but even the guided experience should reduce adoption calendar time

### Comment Thread 3 {#comment-3}

> Support all Amazon digital businesses — including those that did not use DC for their initial launch

Bhubaneswar Bisi: We might need to have a way to manually choose if its already launched or not as a P0 till we built that capability to fetch the existing onboarding configs.

Hesham Darwish: Hopefully we dont need to do that

### Comment Thread 4 {#comment-4}

> Support all Amazon digital businesses — including those that did not use DC for their initial launch

Bhubaneswar Bisi: We might need to have a way to manually choose if its already launched or not as a P0 till we built that capability to fetch the existing onboarding configs.

Hesham Darwish: Hopefully we dont need to do that

### Comment Thread 5 {#comment-5}

> Build the system generically so that any DA feature is automatically available for adoption through this experience.

Bhubaneswar Bisi: How do we get this data? .. Are we suggesting to comeup with a template/interface kind of mechanism for adding new feature.

Hesham Darwish: Yes - I didnt want to specify feature registry here :)

### Comment Thread 6 {#comment-6}

> Build the system generically so that any DA feature is automatically available for adoption through this experience.

Bhubaneswar Bisi: How do we get this data? .. Are we suggesting to comeup with a template/interface kind of mechanism for adding new feature.

Hesham Darwish: Yes - I didnt want to specify feature registry here :)

### Comment Thread 7 {#comment-7}

> 2. Requirements

Hesham Darwish: standard vs non-standard - what is the minimum bar for adopting the features.

### Comment Thread 8 {#comment-8}

> List of Features

Phyllis Jin: Can we also add priority for each feature? I remember we have 2 phases this year to release all these features
👍 1

Hesham Darwish: Yes I can do that!

Rushikesh Nalla: Would we be getting any mocks on how the inputs should look like for new features that are getting standardized like Pause and Resume etc?

Bhubaneswar Bisi: one is priority order. and 2nd is P0 vs P1 based on impact/usage. This will give us clarity on what to focus first and check for feasibility based on our launch timelines

Hesham Darwish: No we will not get mocks for all the features. But we will get configurations information with what type of component (single select, multi-select, dropdown, etc)

Rushikesh Nalla: That should work!


### Other Comments

> Thread 1

Bhubaneswar Bisi: For #3,4 as its not defined yet. Is it still tracked as P0 .. or can be P1 for launch ?

Hesham Darwish: Navigation is a P0 for sure, business hub we could discuss once we have all the information

---

> Thread 2

Rushikesh Nalla: Would all the non standard features/marketplaces have the same note? Or it varies based on feature?

Hesham Darwish: footnote? that would be all the same

---

> Thread 3

Phyllis Jin: Would it better just cut the SIM in owner's folder?

Hesham Darwish: We would want to track these so DC intake Question type could be perfect for this

Bhubaneswar Bisi: Based on User stories details.. I think we need to provide a POC kind of info which can be in a FAQ . But agree with all three items.
👍 1

---

> Thread 4

Bhubaneswar Bisi: Will it be just a static mocks .. or something config based ?

Hesham Darwish: static - see Acceptance Criteria
👍 1

---

> Thread 5

Phyllis Jin: https://quip.com/dDR9EAmF380 Let's use ACS for feature registry?
👍 1

Prashant Brahme: Because PMs can manage it instead of us having to maintain a separate UI?
👍 1

---

> Thread 6

Prashant Brahme: Can this be a fast followup considering timelines? The first set of write is anyway vetted by the PMs. 

Ideally there shouldn't be immediate edits required?
👍 2

Hesham Darwish: yes could be - but should be something that is easy for us to update at a minimum

Bhubaneswar Bisi: +1 .. I think this can be a P1. This need few other items as well.. Like will it be config/ template /UI based approaches .. I think we haven't prioritized it for this launched for now

---

> Thread 7

Bhubaneswar Bisi: As discussed in Mocks, Lets also have away to select country for ROW based business launches. And similarly the CXid/similar/prodid for firefly launch approaches.
👍 1

---

> Thread 8

Prashant Brahme: https://quip.com/dDR9EAmF380 https://quip.com/FbA9EAkbXGp Good to give Midas a headsup about this
👍 3

## Links found

_No links found._
