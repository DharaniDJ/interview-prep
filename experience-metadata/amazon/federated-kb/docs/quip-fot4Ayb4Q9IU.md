# Digital Central Search BRD

| Field | Value |
|---|---|
| Type | Quip document |
| ID | fot4Ayb4Q9IU |
| Project | Federated KB (linked) |
| Words | 2914 |
| Depth | 1 |
| Found from | DigitalCentralSearchService |

**Doc details as stated in the doc:**

- **Version Control**

## Outline

- 1. Background
  - 1.1 Purpose
  - 1.2 Key Definitions & Prioritization
  - 1.3 Objectives
- 2. Requirements
- [💬](#comment-4)3. UX Visuals
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}
  - Comment Thread 5 {#comment-5}
  - Comment Thread 6 {#comment-6}
  - Other Comments

## Content

**Version Control**
||A|B|C|D|
|---|---|---|---|---|
|1|#|Description|Status|Date|
|2|1|Initial BRD|Completed|8/1/2025|
|3|2|Initial Mocks|In-progress|8/4/2025|
|4|​|​|​|​|
|5|​|​|​|​|

## 1. Background
### 1.1 Purpose
The purpose of this document is to present high-level requirements and UX mock-ups for Digital Central Search, which will serve as the main discovery mechanism for accessing DA's capabilities (40+ UI consoles and 150+ services).
​
### 1.2 Key Definitions & Prioritization
* P0 Prioritization: Denotes requirements that are must-have
* P1+ Prioritization: Denotes requirements that are expected to be required for future iterations based DC’s evolution )
* Global Menu: Main navigation menu providing access to capabilities, applications, and services
* Search Results Page: The dedicated page displaying results of user searches
* Relevancy: The measure of how closely a search result matches the user's search intent
### 1.3 Objectives
* [💬](#comment-1)[💬](#comment-2)Create an intuitive search experience that makes 100% of client facing DA's capabilities (40+ UI consoles and 150+ services) discoverable through search
* Reduce time spent discovering DA capabilities from weeks to seconds through effective search functionality
* Support DA's vision of becoming a unified product rather than a collection of separate services
* Integrate Parker AI to provide enhanced search assistance and context-aware recommendations
## 2. Requirements
#### [💬](#comment-3)2.1 User Stories and Acceptance Criteria
|Req #|P#|Req Type|Feature/Components|User Stories|Acceptance Criteria|Visual|
|---|---|---|---|---|---|---|
|1|P0|User-Facing|Search Bar|As a DC user, I want to be able to search for anything within Digital Central through the global search bar, so that I can quickly find specific features, applications, or service documentation|* Search bar should be accessible from any page in Digital Central
* Search bar should have a placeholder text "Search for..."
* Search should trigger when user presses Enter key or clicks the search icon
* Search should support partial word matches
* Search should have a minimum of 3 characters to initiate search|​|
|2|P0|User-Facing|Search Results Page|As a DC user, I want to see relevant search results on a dedicated search results page, so that I can easily browse and navigate to what I'm looking for|* Search results page should display after user initiates a search
* Search term should be displayed at the top of the results page
* Results should be paginated with 10 results per page by default
* Each result should include title, short description, and link
* Each result that is a UI console, should include actions that are relevant to the search
* Results should be sorted by relevancy by default
* Empty state should be displayed when no results are found
* Search results count should be displayed|​|
|3|P0|User-Facing|Pagination|As a DC user, I want to navigate through search results with pagination controls, so that I can browse through all available results|* Pagination controls should be displayed at the bottom of search results
* Previous" and "Next" buttons should be available when applicable
* Page numbers should be displayed and clickable
* Current page should be visually highlighted
* Results per page selector should allow users to choose 10, 20, 30, 40, or 50 results per page|​|
|4|P0|User-Facing|Result Links|As a DC user, I want search results to link directly to applications or services, so that I can quickly access what I've found|* Application results should link directly to native applications External application results should link to their landing pages
* Service results should link to their respective landing pages
* Links should open in the same window, maintaining Digital Central navigation context|​|
|5|P0|User-Facing|Parker AI Summary|As a DC user, I want to see a quick summary from Parker at the top of my search results, so that I can get immediate AI-assisted context about my search|* Parker AI summary should appear at the top of search results
* Summary should be relevant to search terms
* Summary should be concise \(maximum 6 sentences\), with an expand icon to show more detailed response.
* Summary should include actionable information when possible
* "Dive deeper with Parker" button should be available next to the summary|​|
|6|P0|User-Facing|Parker Integration|As a DC user, I want to dive deeper with Parker from the search results, so that I can get more detailed AI assistance|* Clicking "Dive deeper with Parker" should open Parker in full-screen mode
* Full-screen Parker should maintain context from the original search
* Parker should provide extended information related to the search
* Users should be able to ask follow-up questions to Parker
* Users should be able to return to search results from Parker mode|​|
|7|P0|User-Facing|Search Filters|As a DC user, I want to filter search results by type and domain, so that I can narrow down results to what's most relevant to me|* Filter controls should be displayed on the left side of search results
* Filters should include result type \(application, service, document\)
* Filters should include domains \(Catalog & Pricing, Commerce, Royalty, etc.\)
* P1- Filters should include product type \(1P/Web subscriptions, IAP subscriptions, subscription bundles, one-time purchase \(ALC\)\)
* Applied filters should be visually indicated
* Filters should be applied immediately without page refresh
* Multiple filters can be applied simultaneously|​|
|8|P0|User-Facing|Relevency|As a DC user, I want search results to be sorted based on relevancy to the search term, so that the most relevant results appear first|* Search Keywords or phrases in search term should influence relevancy
* If relevancy score is the same, prioritize results by 1\) Application, 2\) Service page,|​|
|9|P0|Backend|Search Indexing|As DA, I want all DC content to be properly indexed, so that search results are comprehensive and up-to-date|* All DC applications, services, and documentation must be indexed
* Index should update automatically when new content is added to DC
* Index should include metadata such as tags, domains
* Index should support full-text search and partial matching
* Search should use fuzzy matching to account for typos|​|
|10|P2|User-Facing|Contextual Relevancy|As a DC user, I want search results to be sorted based on contextual relevancy to my role and history, so that the most relevant results appear first|* Search results must be sorted in order of relevancy given the user's context \(role, history\)
* Current page URL where search was initiated should factor into relevancy
* Recently visited applications should have higher relevancy
* User's role and permissions should influence relevancy scoring|​|
|11|P0|Backend|Logging & Metrics|As a DC PM, I want analytics on search usage, so that I can optimize the search experience based on data|* Search usage rate should be logged - % of DC users who used search in a session
* Search success rate should be logged - % of searches that result in a click on a search result
* Search Failure rate should be logged
* Search terms should be logged \(anonymized\) so that we understand what users are searching for
* Search result click-through rates \(CTR\) should be tracked - track how many times a URL was clicked on Search Results
* Failed search terms- \( search terms with no results\) should be logged
* Failed search rate -% of searches that returned no results \(show empty state\)
* Filtering usage patterns should be tracked - % searches per filter type - % of users that used a given filter type \(we will have 3 total\)
* Parker AI usage from search should be tracked - how many times users go to Parker deepdive through Search|​|
|12|P0|Backend|Performance|As a DC user, I want search to be fast and responsive, so that I can quickly find what I'm looking for|* Search results should display within 3 seconds. It's okay to load search results before Parker summary.
* Search suggestions should appear within 1 second
* Filtering should apply within 1 second
* Parker AI summary should load within 5 seconds
* Search should remain responsive even with large result sets|​|

## [💬](#comment-4)3. UX Visuals
https://www.figma.com/design/N9Jqfl0vcks2DRfxzvLVXe/DC-Platform?node-id=3624-6936
​
[image: no caption][image: no caption]## ​
​


## Comments

### Comment Thread 1 {#comment-1}

> Create an intuitive search experience that makes 100% of client facing DA's capabilities (40+ UI consoles and 150+ services) discoverable through search

Bhubaneswar Bisi: Can we add more details w.r.t coverage. Do we want to have only client facing items or everything ? As these may not have console/ services user internally and not exposed to clients.

### Comment Thread 2 {#comment-2}

> Create an intuitive search experience that makes 100% of client facing DA's capabilities (40+ UI consoles and 150+ services) discoverable through search

Bhubaneswar Bisi: Can we add more details w.r.t coverage. Do we want to have only client facing items or everything ? As these may not have console/ services user internally and not exposed to clients.

### Comment Thread 3 {#comment-3}

> 2.1 User Stories and Acceptance Criteria

Hesham Darwish: Past searches

### Comment Thread 4 {#comment-4}

> 3. UX Visuals

Bhubaneswar Bisi: 1. How the mocks looks like for non-DA search relevance to Ordering domain like Payments ?

2. How the UX looks like for general search for non-DA domain ?

Nitish Sekar: At a high level, I assume we'd want to use the same vector store as Parker's as the source for the search results. In which case, we need to discuss how to search the ingested data that isn't sync'd with Parker, i.e. the more technical service documentation.
👍 1

Hesham Darwish: https://quip.com/TVM9EAR4Myz, I think we are missing an empty state mock, but not sure of mocks for your 2 items

Bhubaneswar Bisi: Both are same .. I think empty .. (#1 was more like the dependency links like payments which is also a non-DA)

### Comment Thread 5 {#comment-5}

> 

Kyle Short: NIT: Hide/Show is more intuitive with a collapse icon/component instead of a button.

### Comment Thread 6 {#comment-6}

> 

Kyle Short: NIT: User should still have an option to hide the content. This would be fixed by using the collapse/show icon/text pattern instead.
👍 2

Nitish Sekar: I'd suggest maintaining the same CX for references and action buttons, to simplify transition to "deep dive"/chat mode.

Prashant Brahme: I like how internal search does it

Kyle Short: Google's new search pattern is also really clean


### Other Comments

> Thread 1

Kyle Short: Just want to clarify, search action should always redirect user to search page. I assume that's the behavior but just want to make sure
👍 1

Nitish Sekar: Since you mention search upon hitting enter, and also "partial work matches", I'm gonna assume you do not wanna support auto-complete.

Prashant Brahme: Maybe auto-complete could be something we add in the future?
👍 1

Also, by default suggesting past searches for a user when they start typing into the search bar
👍 1

Hesham Darwish: I would love supporting auto-complete as a P0

need info on tech implementation

Bhubaneswar Bisi: For partial words .. are we also proposing word suggestion./ auto-complete here .. If yes .. i dont see anything in the mocks.

Kyle Short: We should follow Meridian's search pattern here:
👍 1

Rainy Jain: Enter key trigger could be P0, autocomplete will require additional tech implementations

Can you give example of partial word matches?

Rakshit Rao: How should we handle special characters in search?

Should we have a maximum length for search strings so that user does not paste full paragraphs?

What should be the behaviour when the user is in a page there is a possibility of data loss like creating an intake or creating a new launch?

---

> Thread 2

Kyle Short: This doesn't include any information about Parker/GenAI generated response being included in the results (at the top). Does that mean that's considered out of scope for this year?

I see it's included in the lower section.
👍 1

---

> Thread 3

Kyle Short: Just to clarify, what do you mean by service landing pages? I assume this will be the service page in the service documentation website?

Hesham Darwish: yes

---

> Thread 4

Sachin Kariyattin: In my experience with similar search implementations , users often rely more on direct search queries rather than using filters. Do we have any user research data supporting the need for comprehensive filtering options? If not we should consider this as P1
👍 1

Hesham Darwish: I don't know if I agree with this, Search filters are a standard Search UX, especially on sites with large amounts of information

Kyle Short: are we talking about pre-search filtering (as part of search request) or post-search filtering, i.e. results fitlering?

---

> Thread 5

Aditi Karkhanis: Should we consider providing AI summary by default like how wiki does it today ?

nvm I saw the screen shot ! That answers my question

Nitish Sekar: We'd need to analyze what sort of technical boundaries we'd wanna place with respect to users moving in between these two modes, as it would have implications w.r.t how we store the conversation history.
👍 1

Rakshit Rao: How will we manage the Parker context when moving to deep- dive with parker? Will we provide only the search term as context or the search term + parker summary as context?

If it is later then is it 1 turn of conversation already and user has just 2 turns before parker starts loosing context?

---

> Thread 6

Nitish Sekar: What does "Dive deep" entail?

Nvm, I see the next line lol
👍 1

Rakshit Rao: Should Parker AI Summary also be visible in page 2 and so on?

If yes, should the Parker AI summary consider the links/data displayed in the current page only (1, 2, 3 ..)

---

> Thread 7

Sachin Kariyattin: should we consider boosting application links in search results alongside keyword relevancy, since users often search for direct application access?

Hesham Darwish: great idea, thats definitely something worth exploring

Rakshit Rao: Will we store search history for the users? if yes, we can use that to provide better and quicker search results for our users.

---

> Thread 8

Nitish Sekar: NIT: We *probably* won't see search results with the same relevancy score. But we discuss tech details.

Hesham Darwish: it could be within X range

Rainy Jain: What is external document?

---

> Thread 9

Prashant Brahme: I understand the importance of filtering between domains. Not quite sure an end user cares about the filters between application, service etc?

Hesham Darwish: Agreed - moving to P1

Rainy Jain: Since we have lot of cross domain dependencies do we want to add a filter based on domain.

a filter on entity type could be something to consider

---

> Thread 10

Nitish Sekar: I'd suggest to keep the actual search operation simple, and add contextual improvements to the Parker features, because we will be building contextual conversations that would support some of these points.

Bhubaneswar Bisi: "Recently visited applications should have higher relevancy"

Do we mean with in the same session/tab .. or based on user history here ?

Sachin Kariyattin: I have some questions around this

Why are current page URL and recently visited apps important for search relevancy? If a user explicitly searches for something, shouldn't we prioritize their search intent over their current context?

Hesham Darwish: add CTR for relevancy

---

> Thread 11

Sachin Kariyattin: This is marked as P1, but what specific use cases require role-based search results? Wouldn't standard keyword search (Req #8) already serve most user needs effectively?

Hesham Darwish: the details in the next cell has types of relevancy related to role

Vaibhav Tyagi: I am assuming, if we store user history then we can end up showing results in search containing information like: recently visited/viewed. And based upon that we can recommend search results to the user, looking at the history of the user.

---

> Thread 12

Sachin Kariyattin: Long running joke 

"The best place to hide a dead body is on the second page of search results"

---

> Thread 13

Sachin Kariyattin: If user is directly searching for an application, a CX improvement here is to directly display the application links as a list below the search bar as soon as the user types the keyword.

Hesham Darwish: https://quip.com/fGZ9EAMFFkX - figure out application Search

---

> Thread 14

Rainy Jain: This is a bit confusing, we have 4 entities which include 1/application landing page 2/ service landing page 3/ application itself in case of native apps 4/ service documentation landing page. Please add a requirement section on which entity should be prioritized in what scenarios.

We should also add where the links should route to like application or application landing page etc.
👍 1

How should conflicts be handled.

---

> Thread 15

Rainy Jain: How will the CX look like here, are filter options present on search bar or search page.

---

> Thread 16

Rainy Jain: Is #2 a hard req?
👍 1

---

> Thread 17

Rainy Jain: https://quip.com/fGZ9EAMFFkX does this take into account filters applied on page. Did a quick search on [internal link removed: is] and they dont seem to append filters in AI response but wanted to check your thoughts here

Wikis which we ingested are out of scope for search so should they also be out of scope for AI response or is it fine for AI generated search to point to external wiki but actual search points to other docs which could be superset/subset of wikis.

## Links found

| Kind | ID or name |
|---|---|
| Figma file | N9Jqfl0vcks2DRfxzvLVXe |
