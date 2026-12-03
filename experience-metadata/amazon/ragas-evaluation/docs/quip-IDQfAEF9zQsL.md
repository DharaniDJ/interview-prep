# Parker - DC’s Virtual Assistant

| Field | Value |
|---|---|
| Type | Quip document |
| ID | IDQfAEF9zQsL |
| Project | RAGAS gate |
| Words | 2521 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- 1. Background
  - 1.1 Purpose
  - 1.2 Parker P0 Objectives
  - [💬](#comment-8)1.3 Target Personas
  - 1.4 Phases
- 2. High-level Requirements
- 3. Queries Categories
- 4. CX/Visual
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
  - Other Comments

## Content

## 1. Background
### 1.1 Purpose
The purpose of this document is to present high-level requirements for Parker, Digital Central Virtual Assistant
### 1.2 Parker P0 Objectives
Parker, Digital Central's genAI-powered virtual assistant, will accelerate digital commerce at Amazon by providing intelligent, contextual guidance that eliminates the need for digital [💬](#comment-1)teams to understand organizational complexity or navigate tribal knowledge. Named after NASA's fastest human-made object, Parker embodies DA's commitment to speed and efficiency.
#### **[💬](#comment-2)Parker key objectives are:**
* **Accelerate Discovery**
 * Enable teams to instantly find relevant DA’s capabilities (consoles, services)
 * [💬](#comment-3)[💬](#comment-4)Enable teams to know how to debug issues across DA
 * Enable teams to know who to contact in DA
 * [💬](#comment-5)[💬](#comment-6)Reduce Support Volume across DA
* **Streamline Launches**
 * Guide teams through launch requirements selection
 * Guide teams through discovery of standard vs custom features to drive faster decision making
 * [💬](#comment-7)Provide real-time visibility into launch status and next steps
### [💬](#comment-8)1.3 Target Personas
* Client Product Managers
* Client SDEs
* Client Mgrs
* [💬](#comment-9)[💬](#comment-10)Client Marketers
### 1.4 Phases
This should include phases of releasing Parker on DC,
define Phase 1 and 2
## 2. High-level Requirements
|Area|#|Priority|Requirement|Details|
|---|---|---|---|---|
|Response Quality & Accuracy|1|P0|Parker should verify answers against current documentation|​|
|​|2|P0|Parker should maintan consistency across conversations|​|
|​|3|P0|Parker should provide sources as part of responses|​|
|​|4|P0|Parker should ask clarifying questions to handle ambigous queries|Need more details|
|​|5|P0|Parker should support context switching within conversations|Need more details|
|​|6|P0|Parker should handle conflicting information gracefully|Need more details|
|Contextual Intelligence|7|P0|Parker should maintain conversation history with-in a session|Need more details|
|​|8|P1|Parker should maintain conversation history for a user for up to X weeks/months|​|
|​|9|P0|Parker should understand launch context when asked about specific launch|​|
|​|10|P0|Parker should understand business profile context|add more details if user has more than 1 business profile - primary selected business -|
|​|11|P0|Parker should understand marketplace specific context when asked about business launch|​|
|​|12|P1|Parker should have contextual ingress, know from where is the user interacting with Parker e.g. if a user interacts with Parker while they are in launch acceleration application, then most likely they are asking about a launch, vs if they are on a service documentation page|​|
|Security & Access Control|13|P0|Parker should not provide in progress business launch information to non-authorized users|​|
|​|14|P0|Parker should be able to provide information regarding completed launches through DC|​|
|​|15|P1|Parker should not provide any details about confidential launches to non-authorized users|​|
|​|16|P0|Parker should comply with Amazon's data classification and handling policies.|​|
|Performance & Reliability|17|P0|Parker should respond to any query in under 5 seconds|​|
|​|18|P0|Parker should have a fallback error handling mechanism to ensure clients are directed to a way to solve their need through an intake|​|
|​|19|P0|Parker should have logging to track it's performance|​|
|​|20|P0|Parker should have a response indicator that shows the user that Parker is thinking|​|
|​|21|P0|Parker should have a brief response delay to create a more natural and trust worthy interaction (2 seconds)|​|
|Integration Capabilities|22|P0|Parker should have access to real-time launch status data|​|
|​|23|P0|Parker should have access to historical launch data|​|
|​|24|P0|Parker should have access to client selections|​|
|​|25|P0|Parker should have access to all documentation|​|
|​|26|P0|Parker should have access to sim folders queries and answers through Engineering Productivity KBs|​|
|​|27|P0|Parker should have access to DA's global level documents such as OP1, 3Y, QBRs|​|
|Metrics|28|P0|Number of total interactions|​|
|​|29|P0|Number of total unique users|​|
|​|30|P0|Retention: Number of users who return to interact again with Parker|​|
|​|31|P0|User engagement rate: % of DC users who also used Parker in the same session|​|
|​|32|P0|Average response time|​|
|​|33|P0|Average conversational length - duration and # of messages per session|​|
|​|34|P0|Number of Likes and dislikes for responses should be tracked|​|
|​|35|P0|Number of questions per category should be tracked|​|
|​|36|P0|Actual questions that Parker could not answer and pointed user to fall back mechanism should be tracked|​|

## 3. Queries Categories
|Category|Sub-Category|Details|Priority|Examples|Is this ready functionally?|What is remaining?|
|---|---|---|---|---|---|---|
|Launch|General Launch|Queries about the process, cost, etc|P0|How much SDE bandwidth would be required from my team to launch X product type?  
  
Hey Parker, I want to launch Kindle Unlimited subscription on Apple App Store in UK and Germany. What are the steps and timeline?  
  
What are the dependencies to start UAT?  
  
Parker, what's the fastest way to launch Amazon Music subscription in France?  
  
__How much SDE investment do I need to launch a subscription in JP?__  
  
Why does launching a web subscription take less time than Apple or Google|Yes|​|
|​|Launch Requirements|Queries about available features (standard vs custom), includes any questions to decide if they want to select this feature or not, or where to get the data needed|P0|__Parker, how did Audible implement mshop purchases on their subscriptions?__  
  
Is subscription gifting an available feature  
  
Do I choose optimistic or pessimistic fulfillment in IN?  
  
__Parker, I am trying to enable Blik payment for PV in Germany. Is this considered standard?__  
  
I need to expand my launch to UK, can I use the same merchant ID like US?|Yes|​|
|​|Launch Specific|Query about a specific launch that is in progress in LA, this includes any queries for status, next steps, etc|P0|Provide me with a status update for my Wondery UK launch?  
  
When will be able to start UAT on my X launch?  
  
Can we launch our Comixology IAP subscription by October 1st?   
  
How can I update by seller of record for my US launch? What are the implications?|No|​|
|​|Quick Start- BRD-LA|As part of LA, ask for BRD link, then automate the selections of features and add custom requirements|P0|Can you take this BRD and create a launch for me  
  
Can you expand my Comixology launch to UK, DE, NL, ES, FR, IT using same reqirements|No|​|
|​|Parker BRD - chatbot|Ability to get a doc and tell the user what is standard vs custom - link out to LA to start a launch as a suggestion|P1|Use|No|​|
|Discovery|Find Right Capability|Help user find DA services that are relevant|P0|I want to add subscription gifting, what are DA services available for me to use?   
  
I want to add a new offer on my existing subscription, where do I start  
  
I want to update the grace period on my subscription, which team to contact  
  
How do I update the subscription price?  
  
How can I improve customer retention for Wondery subscriptions on [A.com](http://A.com)|No (soon)|UI/Service Registeration|
|​|Capability Inquiry|Help answer specific capability questions|P0|What is the order of execution of services after user checkouts a digital product using DA ordering Service?   
  
What integrations are available within Monera?  
  
Can I add a custom cancel flow through YMS?  
  
How do I call this service?|No|UI/Service Registeration|
|​|Debugging|Help find the right tools for debugging|P0|_Help me troubleshoot why a customer subscription got cancelled?  
  
Help me find out why the transactions are not flowing to the ledger?_|No|UI/Service Registeration|
|Fall Back|Find Right POC|Help users find right POC in DA if we cant get an answer|P0|__Who do I contact for updating my subscription management actions on YMS?  
  
__  
__Which team in DA is responsible for X?__|No|Documentation (intake)|
|​|Intake|Help users who couldnt find an answer for their query to create an intake|P0|I want to add the abiility for customers to pay for subscriptions per usage - who should I create an intake for? - forward to intake|No|Intake to be ready|

​
​
## 4. CX/Visual
Use Meridian basic chatbot components for now
​
[image: no caption]​


## Comments

### Comment Thread 1 {#comment-1}

> teams

Prashant Brahme: should we expand that the focus is on digital businesses?
👍 1

Hesham Darwish: done - I will add target personas too

Prashant Brahme: +1. We need to position how we are different from the other chatbots showing up within DA

### Comment Thread 2 {#comment-2}

> Parker key objectives are:

Rainy Jain: More usecases will be appended i guess as we evolve. Should be classify into general capabilities and then LA capabilities.

Hesham Darwish: True

### Comment Thread 3 {#comment-3}

> Enable teams to know how to debug issues across DA

Bhubaneswar Bisi: Hoping this is just the high level / debug SOPs .. As we dont have a automated debugging ability for ordering flow as of now .

Hesham Darwish: This is the key objectives but from a granular requirements - the debugging level we have to offer as P0 is just to navigate the user to the right tool / team for debugging

e.g.- if a user is having an issue with subs order - navigate them to subshub

### Comment Thread 4 {#comment-4}

> Enable teams to know how to debug issues across DA

Bhubaneswar Bisi: Hoping this is just the high level / debug SOPs .. As we dont have a automated debugging ability for ordering flow as of now .

Hesham Darwish: This is the key objectives but from a granular requirements - the debugging level we have to offer as P0 is just to navigate the user to the right tool / team for debugging

e.g.- if a user is having an issue with subs order - navigate them to subshub

### Comment Thread 5 {#comment-5}

> Reduce Support Volume across DA

Bhubaneswar Bisi: How are we planning to measure it ? Is it only on FAQ / Code reference .. or we want a further more granular level. ?

Hesham Darwish: 2 ways, first: how clients are using DC - the metrics below in HL reqs show more details. second the intake FAQ frequency

### Comment Thread 6 {#comment-6}

> Reduce Support Volume across DA

Bhubaneswar Bisi: How are we planning to measure it ? Is it only on FAQ / Code reference .. or we want a further more granular level. ?

Hesham Darwish: 2 ways, first: how clients are using DC - the metrics below in HL reqs show more details. second the intake FAQ frequency

### Comment Thread 7 {#comment-7}

> Provide real-time visibility into launch status and next steps

Nitish Sekar: Is this a P0 capability? i.e. would the user be expected to get launch status summary via the chatbot, and not just be redirected to LA?

Hesham Darwish: Yes!

### Comment Thread 8 {#comment-8}

> 1.3 Target Personas

Rainy Jain: I agree with having all Client personas but then we will need to establish some mechanism where teams provide potential queries and solutions and we evaluate response against them. This is because client feedback should not be the only source of feedback, we should also have some self evaluation strategies.

### Comment Thread 9 {#comment-9}

> Client Marketers

Prashant Brahme: Should they be authorized to use DC i.e have to go through business onboarding (register businessID or gain access to a new one) before using Parker?

Hesham Darwish: No they dont have to because discovery is available for all amazonians - they will not be able to get launch specific info unless they have access to a business profile tho

### Comment Thread 10 {#comment-10}

> Client Marketers

Prashant Brahme: Should they be authorized to use DC i.e have to go through business onboarding (register businessID or gain access to a new one) before using Parker?

Hesham Darwish: No they dont have to because discovery is available for all amazonians - they will not be able to get launch specific info unless they have access to a business profile tho


### Other Comments

> Thread 1

Rainy Jain: How do we define a session, is it a session when user opens up Parker widget. This will be not be persisted if the user switches browser. This is how we are implementing currently but open to discuss.

Hesham Darwish: what do you mean by switch browser?

I assume as long as the user has access to the same user session on DC - still authorized then the chat should persist.

---

> Thread 2

Prashant Brahme: Any? How about fine grained access like timelines for X business's launch in Y marketplace is possible but BRD maybe not?

This is for cross business queries

Rainy Jain: This is tricky to implement might require some deep dive before commitments.
👍 1

---

> Thread 3

Prashant Brahme: What is a category here?

Hesham Darwish: defined below

---

> Thread 4

Prashant Brahme: Anything similar for the entire session?

Hesham Darwish: good question - yes, need to add

Nitish Sekar: Are all these metrics eventually going to be displayed in a quicksight dashboard, similar to LA BI? If so, we'd need to model the information such that we can create a data pipeline later on.

---

> Thread 5

Bhubaneswar Bisi: this might not be just a quick answer, rather it might end up with a workflow on providing multiple options. Might need to understand on the limit of ambiguity

Nitish Sekar: This needs to be elaborated on, as this has implications on how the RAG application would be configured, and the prompts we feed to the FM.

Hesham Darwish: Phase 1 not P0, Phase 2 not P0

---

> Thread 6

Bhubaneswar Bisi: Do you mean cross question with different session. or same sessions ?

Hesham Darwish: same session

Nitish Sekar: We need to discuss our mental model when it comes to session vs conversations.

---

> Thread 7

Nitish Sekar: Could you elaborate on this? Do you mean if we have documents provided by two teams with conflicting information in our knowledge base? What should be the expected response from Parker in such cases?

---

> Thread 8

Nitish Sekar: We might need to baseline our UPL first, before committing to a latency goal. Most chatbot responses I see (for AIDA and AtoZ) have UPL around 5-10s, and this is the latency until the response streaming begins. And latency can be influenced by other factors such conversation history.

---

> Thread 9

Nitish Sekar: My understanding was that this launch-specific integration wouldn't be P0 for this year. We haven't looked into setting up such (structured) knowledge bases for the chatbot. 

cc https://quip.com/UGO9EApgmBW

Rainy Jain: The P0 here is July end and not POC phase.

---

> Thread 10

Nitish Sekar: We'd need to work with Amplify if this is a P0 req. 

cc https://quip.com/UGO9EApgmBW

Rainy Jain: Yes I'm discussing with Rohit, after their session on GenAI in learning series.

---

> Thread 11

Hesham Darwish: Priority per phase

---

> Thread 12

Kyle Short: Could you elaborate? Using the question tell me about my launches, would that mean Parker would only return information for the selected business for example?

## Links found

_No links found._
