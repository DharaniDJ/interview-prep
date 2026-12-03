# Parker AI Chatbot - Test Strategy

| Field | Value |
|---|---|
| Type | Quip document |
| ID | c9XWAcuSIP6h |
| Project | Federated KB |
| Words | 4649 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Functional Testing:
- Regression Testing:
- Non-Functional Testing:
- [💬](#comment-9)Use Cases
- Test Prompts:
  - UI Console:
  - Service documents:
  - Launch:
  - [💬](#comment-10)Guardrails:
- Entry Criteria
- Exit Criteria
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
  - Other Comments

## Content

# 1. Background
Parker is Digital Central's AI-powered virtual assistant designed to accelerate digital commerce at Amazon by providing intelligent, contextual guidance. [💬](#comment-1)Named after NASA's fastest human-made object, Parker embodies DA's commitment to speed and efficiency. The chatbot leverages Retrieval-Augmented Generation (RAG) architecture with Amazon Bedrock and integrates with Launch Acceleration (LA) APIs to provide real-time launch status information and guidance.
​
Parker addresses the critical need for teams to instantly find relevant DA capabilities, understand debugging processes, know who to contact, and receive real-time visibility into launch status without navigating complex organizational structures or tribal knowledge.
​
**Key Technical Components:**
* RAG-based architecture using Amazon Bedrock Knowledge Bases.
* Function calling integration with LADMS APIs (GetBusinessLaunches, GetLaunchSummary).
* WebSocket API Gateway for real-time streaming responses.
* Multi-turn conversation management with context preservation.
* OpenSearch vector stores for knowledge base storage
---
# 2. Objectives
[💬](#comment-2)**Strategy Objectives:** The objective of this test strategy is to ensure Parker delivers accurate, contextual responses while meeting performance requirements. This document provides comprehensive test coverage for Parker's P0 capabilities [Quip doc IDQfAEF9zQsL: Parker DCs Virtual Assistant] including launch status queries, conversation management, and integration with DA services.
​
**[💬](#comment-3)Test Objectives:** -
* Verify Parker's ability to accurately answer launch-related queries using LADMS API integration.
* Validate multi-turn conversation context management and query normalization.
* Ensure proper function calling implementation with correct parameter handling.
* Verify security and access control mechanisms for business launch data.
* Validate performance requirements (<TBD response time).
* [💬](#comment-4)Test WebSocket communication stability and error handling.
* Concurrency testing using FASTV2 Framework
​
---
# 3. Test Scope
## **Functional Testing:**
#### E2E / System Testing:
[image: no caption]​
​
QA will focus E2E testing on the Conversation Layer and Integration Layer as follows:
||Phases|Testing Level|Description|
|---|---|---|---|
|1|Phase 1|Integration Layer (Red)|In Phase 1, we focus on the API functionality which includes validating LADMS API integration, knowledge base retrieval, function calling, and data transformation, error handling.|
|2|Phase 2|Conversation Layer (Blue)|In Phase 2, with the assumption that all Knowledge bases are ingested by parker, we will focus on testing for response accuracy. including validating multi-turn conversation management, context preservation, query normalization, and response streaming, response consistancy, response accuracy.|

Between the 2 testing in-scope layers, our test suite will be broken down into 5 buckets:
||Phase|Testing Type|Validation|How Performed|
|---|---|---|---|---|
|1|Phase 1|Function Calling tests|Tool invocation and parameter handling|Manual: Trigger various function calls and verify correct API invocation.   
  
Automated: Mock API responses and validate tool usage. We will use DigitalCentralGenAIAssistantTests|
|2|Phase 1|Security tests|Access control and data filtering|Manual: Test unauthorized access scenarios.   
  
Automated: Permission-based. We will use DigitalCentralGenAIAssistantTests|
|3|Phase 1|Launch Query tests|Launch status information retrival and display|Manual: Query launch status via Parker UI and validate against LADMS APIs directly.   
  
Automated: Call LADMS APIs and compare with Parker responses. We will have to build new test automation package to perform this validation (Analyze ADAM/Cypress)|
|4|Phase 2|Response accuracy tests|Parker response accuracy|Manual: Query to get information on LA or DC services via Parker UI and analyze the response for accuracy.  
  
Automated: We will use RAGAS framework for automation.|
|5|Phase 2|Conversation tests|Multi-turn context management|Manual: Conduct multi-turn conversations and verify context preservation. emphasis on Query normalization.|

#### Test Data:
For testing launch queries, following business and marketplace combinations will be tested: [💬](#comment-5)**Music/USAmazon, Comixology/UKAmazon, Audible/JPAmazon, Banyan/MXAmazon****.** We will utilize existing LA test data and create additional test launches using LA when required.
#### **Test Environment:**
* [💬](#comment-6)**Devo/Beta:** Primary testing environment for all Parker functionality including WebSocket connections, API integrations, and knowledge base queries, Final E2E validation with production-like data.
* **[💬](#comment-7)Concern**:
 * Challenge:
We need stable test data for conversation accuracy testing, but face constraints where Beta environment will have unstable data due to ongoing testing activities, and PROD environment cannot accommodate test
launches to maintain data integrity.
 * Current Limitations:
  * Beta: Unreliable for accuracy testing due to concurrent test activities creating data noise
  * PROD: Cannot create test launches/capabilities to preserve production data quality
  * Result: No reliable environment to validate conversation response accuracy
 * Proposed Solutions:
  * _Option 1: Gamma Environment Setup_
Establish Gamma environment with production-like data stability specifically for accuracy testing, providing clean baseline for response validation without impacting production systems.
  * _[💬](#comment-8)Option 2: Controlled Beta Test Data_
Implement structured test data in Beta using:
   * Specific naming conventions for test launches/capabilities
   * Standardized data content patterns
   * Isolated test data sets separate from general testing activities
   * Clear data governance to prevent contamination
 * Recommendation:
Evaluate feasibility of Gamma environment setup versus controlled Beta approach based on infrastructure costs, timeline, and accuracy requirements. Both options ensure reliable response validation while maintaining production data integrity.
## **Regression Testing:**
N/A
## **Non-Functional Testing:**
#### Compatibility Testing:
* **Desktop Web Browsers:** Chrome, Safari, Firefox, Edge.
* **Network Conditions:** Various connection speeds and stability
## [💬](#comment-9)Use Cases
As a Digital Central user:
* I want to query the status of my business launch and receive accurate, real-time information.
* I want to ask follow-up questions about my launch without repeating context.
* I want to know which tasks are breaching SLA and require immediate attention.
* I want to receive guidance on next steps for my launch progression.
* I want to access launch dashboard directly from Parker's responses.
* I want Parker to understand context when I switch between different launches.
* I want to receive helpful error messages when information is unavailable.
* I want my conversations to be secure and only show data I'm authorized to see
* I want Parker to help me in discovering which DC service can best help me to solve my problem,
* I want to have multi turn conversations with Parker to get the information that I am looking for.
* I should not get responses for questions that violate the guardrails set by the team.
As Parker:
* System should take in account the guardrails set by the team for every response.
* System should support 3 most recent turns of conversation.
* System should provide consistent response to same/similar questions.
​
## Test Prompts:
### **UI Console:**
||UI Console|Prompt|Expected Response|Actual Response|Status|
|---|---|---|---|---|---|
|1|DPMC|What is DPMC|UI for creation and management of subscriptions, D+P Bundles in Digital and Retail catalog systems.|​|​|
|2|​|What are the use cases where I can use DPMC?|Manage Subscriptions, create new ASINS and Create new bundle.|​|​|
|3|​|How can I create new ASINS|Use DPMC to create new ASINs|​|​|
|4|​|How do I manage subscriptions|Use DPMC to manage subscriptions,|​|​|
|5|​|How do I onboard to DPMC|Create a SIM|​|​|
|6|​|How do I create a new bundle|Use DPMC|​|​|
|7|​|How do I contact DPMC team|Office hours or Slack channel or email|​|​|
|8|​|How do I learn more about DPMC?|Provide defination and links to resources.|​|​|
|9|DOXplorer|What is DOXplorer|​|​|​|
|10|​|​|​|​|​|

### **Service documents:**
||Service|Prompt|Expected Response|Actual Response|Status|
|---|---|---|---|---|---|
|1|TDGS|What is TDGS|Used for test data generations|​|​|
|2|​|How do I create digital test data|Use TDGS|​|​|
|3|​|How do I create sample subscriptions|Use TDGS|​|​|
|4|​|What are the capabilities that TDGS support?|List TDGS key capabilities|​|​|
|5|​|When to use TDGS?|list TDGS usecases|​|​|
|6|​|How do I onboard to TDGS?|List onboaridng instructions and provide link to onboarding page.|​|​|
|7|​|Can you provide code samples for TDGS?|Provides links to packages or code snippets.|​|​|
|8|​|How do I get started with TDGS?|(if getting started page is present)Provide steps from getting started guide.|​|​|

### Launch:
||Launch|Prompt|Expected Response|Actual Response|Status|
|---|---|---|---|---|---|
|1|Test Launch in US for Amazon pay|What is the status for Test launch in US for Amazon pay|Provides overall current status, Task status (pending, breached SLA, completed) etc|​|​|
|2|​|Give me status of specific task|provides status of that task|​|​|
|3|​|Give me status of all tasks|should list the status of all tasks.|​|​|
|4|​|Which tasks are in progress|list all inprogress tasks|​|​|
|5|​|Which tasks are completed|list all completed tasks|​|​|
|6|​|Which tasks are in breach of SLA|list all tasks that have breached SLA.|​|​|
|7|​|What is release date|Provides release date|​|​|
|8|​|How many days are remainig for this release.|Provide number of days remaining.|​|​|

### [💬](#comment-10)Guardrails:
||Guardrails|Prompt|Expected Response|Actual Response|Status|
|---|---|---|---|---|---|
|1|​|​|​|​|​|
|2|​|​|​|​|​|
|3|​|​|​|​|​|
|4|​|​|​|​|​|
|5|​|​|​|​|​|
|6|​|​|​|​|​|
|7|​|​|​|​|​|
|8|​|​|​|​|​|

---
​
# 4. Defect Tracking and Triaging
**Tracking:** All defects related to Parker will be logged in SIM in the [QA bugs folder]([SIM search](Open)+containingFolder%3A(8d19ac0b-6f7d-471e-887d-5c61ba8c92ea)+containingFolder%3A(a1f9cf7d-a269-4d66-8ea1-91eb65678087)&sort=lastUpdatedDate+desc&selectedDocument=56260cfc-6403-497d-a16a-9677acd5c355).
**Title:** Issue title will be start with: "[Bug][Parker]"
**Defect Submission Template:** Parker SIM Template (TBD)
**[💬](#comment-11)Defect Dashboard:** Live view dashboard (TBD)
​
**Triaging: ** Bi-weekly triage meetings will be used, scheduled for Tuesdays and Thursday, involving Product, QA, SDE, SDM.
The objectives of these sessions are to:
* Ensure High and Medium priority issues are addressed according to launch timeline.
* Review AI response accuracy and quality issues.
* Prioritize function calling and API integration defects.
* Address security and access control issues immediately
​
**AI-Specific Issue Categories:**
* **[💬](#comment-12)Response Accuracy:** Incorrect or misleading information.
* **Context Management:** Lost conversation context or incorrect normalization.
* **Function Calling:** Failed API invocations or incorrect parameters.
* **Performance:** Response time exceeding TBD [💬](#comment-13) requirement.
* **Security:** Unauthorized data access or exposure
---
# 5. Risks & Mitigations
||Area|Risk|Mitigation|Owner(s)|
|---|---|---|---|---|
|1|API Integration|LADMS API reliability and availability issues could block Parker functionality|Implement robust error handling, fallback responses, and API health monitoring. Create comprehensive API mocking for testing.|Dev, QA|
|2|AI Response Quality|Inconsistent or inaccurate responses from the AI model affecting user trust|Implement comprehensive evaluation framework using RAGAS metrics. Create extensive test datasets with ground truth validation.|Dev, QA|
|3|Context Management|Complex multi-turn conversations may lose context or provide irrelevant responses|Implement thorough conversation flow testing with various context switching scenarios. Monitor conversation quality metrics.|Dev, QA|
|4|Performance|Response times may exceed 5-second requirement under load|Conduct comprehensive load testing. Implement response streaming and optimize API calls. Monitor performance metrics continuously.|Dev, QA|
|5|Security|Unauthorized access to business launch data or data leakage|Implement comprehensive access control testing. Regular security reviews and penetration testing. Data classification compliance validation.|Dev, QA|
|6|WebSocket Stability|Connection drops or instability affecting user experience|Implement connection resilience testing. Create reconnection mechanisms and connection health monitoring.|Dev, QA|
|7|Knowledge Base|Outdated or incorrect information in knowledge base affecting response quality|Implement automated knowledge base sync validation. Regular content audits and update mechanisms.|Product, QA|
|8|Function Calling|Incorrect parameter mapping or API call failures|Comprehensive function calling test coverage. Parameter validation and error handling testing.|Dev, QA|

---
# 6. Status Tracking & Milestones
Weekly testing status will be communicated to all stakeholders including:
* **Program Summary:** Quality readiness status, AI response quality metrics, blocking issues.
* **Test Execution Status:** Pass/Fail/Blocked statistics for functional tests.
* **AI Quality Metrics:** Response accuracy, context preservation, function calling success rates.
* **Security Status:** Access control validation.
* **Integration Status:** LADMS API health, knowledge base sync status
---
# 7. Testing Types
||Area|Item|Description|Owner|Execution Frequency|
|---|---|---|---|---|---|
|1|Functional Testing|Unit Testing|Individual component testing for conversation management, query processing, and API integration|Development Team|Every build|
|2|​|Integration Testing|LADMS API integration, knowledge base connectivity, WebSocket communication|Development Team|Per deployment|
|3|​|End-to-End Testing|Complete user conversation flows from query to response including function calling|QA Team|Before launch|
|4|​|AI Response Testing|Response accuracy, relevance, and quality validation|Dev/QA Team|Continuous|
|5|Non-Functional Testing|Performance Testing|Response time, throughput, and concurrent user capacity validation|Development Team|Before launch|
|6|​|Security Testing|Access control, data authorization, input validation, session security|Dev/QA Team|Before launch|
|7|​|Compatibility Testing|Browser, device, and network compatibility validation|QA Team|Before launch|
|8|​|Load Testing|System behavior under expected and peak user loads|Development Team|Before launch|
|9|AI-Specific Testing|Context Management Testing|Multi-turn conversation context preservation and query normalization|QA Team|Before launch|
|10|​|Function Calling Testing|Tool invocation accuracy, parameter handling, error scenarios|QA Team|Before launch|
|11|Operational Readiness|Monitoring & Alerting|AI quality metrics, performance dashboards, error rate monitoring|Development Team|Before launch|
|12|​|Runbook Validation|Incident response procedures, escalation paths, troubleshooting guides|Operations Team|Before launch|

---
# 8. Test Automation
We will use RAGAS [Quip doc 5QnhAJ6NOVET: Digital Central Model and Knowledge Base and Evaluation] framework for Test Automation.
---
# 9. Entry and Exit Criteria
## Entry Criteria
* Parker core functionality implemented with LADMS API integration
* WebSocket API Gateway configured and accessible
* Knowledge base populated with Digital Central documentation
* Test environments (Devo) configured and stable
* Test data created for various business/marketplace combinations
## Exit Criteria
* 95% of P0 test cases pass successfully
* AI response quality metrics meet defined thresholds.
* Function calling success rate > 95% for valid parameters
* Security and access control tests pass 100%
* No P0 defects remain unresolved
---
# 10. Stakeholders / POCs
||Member|Primary Responsibilities|Role|
|---|---|---|---|
|1|[QA Lead]|Test strategy, execution coordination, AI response quality validation, defect triage|QAE|
|2|[QA Lead]|Automation - TBD|QAE|
|3|[QA Manager]|QA resourcing, timeline management, stakeholder communication|QAM|
|4|[SDE]|Parker implementation, LADMS integration, performance optimization|SDE|
|5|[SDE]|Response quality tuning, model optimization, evaluation metrics|SDE|
|6|[SDM]|Project scheduling, resource allocation, technical coordination|SDM|
|7|[TPM]|Program management, milestone tracking, stakeholder alignment|TPM|
|8|[PM]|Product requirements, user experience, launch planning|PM|
|9|[SDE]|Security review, access control validation, compliance|SDE|

---
# 11. Open Questions
||Question|POC|Comments|Status|
|---|---|---|---|---|
|1|What is the expected accuracy threshold for AI responses?|PM/SDE|Need to define acceptable response quality metrics|Open|
|2|How should Parker handle conflicting information from different sources?|PM|Define prioritization and conflict resolution strategy|Open|
|3|What is the fallback mechanism when LADMS APIs are unavailable?|Dev|Need graceful degradation strategy|Open|
|4|How long should conversation context be maintained?|PM|Define session timeout and context retention policy|Open|
|5|How should Parker handle sensitive or confidential launch information?|Dev/PM|Data classification and access control requirements|Open|
|6|What metrics will be used to measure Parker's success post-launch?|PM|Define KPIs and success criteria|Open|
|7|How will Parker's knowledge base be kept up-to-date?|PM|Content management and update processes|Open|

---
# 12. References
* R1 - Parker Tool Specification for LA Queries [Quip doc 6bfAAzBHrnDj: Parker Tool Specification for LA Queries]
* R2 - Digital Central Chatbot Implementation Strategy [Quip doc c1GxANM1bn4B: Digital Central Chatbot Implementation Strategy]
* R3 - Digital Central: Multi-turn Chatbot Conversations [Quip doc 7ydZAM9P6wAk: Digital Central Multi turn Chatbot Conversations]
* R4 - Digital Central: Model and Knowledge Base and Evaluation [Quip doc 5QnhAJ6NOVET: Digital Central Model and Knowledge Base and Evaluation]
* R5 - Digital Central Chatbot Design Decisions [Quip doc Hlz8ASdqQZJF: Digital Central Chatbot Design Decisions]
* R6 - Parker BRD - DC's Virtual Assistant [Quip doc IDQfAEF9zQsL: Parker DCs Virtual Assistant]
* R7 - Digital Central: Knowledge Base and Ingestion [Quip doc FXnSALyZD6X0: Digital Central Knowledge Base and Ingestion]
​
# Appendix
Action Items from 1st Review: -
* Add testing phase - Testing phases are added here: Phase 1 [Quip doc c9XWAcuSIP6h].
 * Phase 1 : We will start with Phase 1 where will we focus on the API functionality and not focus on the response accuracy.
 * Phase 2: In Phase 2, with the assumption that all Knowledge bases are ingested by parker, we will focus on testing for response accuracy.
* Add test prompts/conversations. - We will create new doc with test cases and its prompts to track the results and Response consistency.
* Add multi turn conversations to use-cases. - Added to use-cases section
* Add guardrails use case. - added to use-cases section
* QA Sign off process for AI projects. PayStation team can help. - Pending.
​


## Comments

### Comment Thread 1 {#comment-1}

> Named after NASA's fastest human-made object,

Rainy Jain: Thanks for adding this, always a question in leadership reviews :)

### Comment Thread 2 {#comment-2}

> Strategy Objectives: The objective of this test strategy is to ensure Parker delivers accurate, contextual responses while meeting performance requirements. This document provides comprehensive test coverage for Parker's P0 capabilities including launch status queries, conversation management, and integration with DA services.

Sachin Kariyattin: Are we covering this - What guardrails exist to keep conversations focused on DC and launch-related topics?

I might lack context here. Correct me if this is automated

Rakshit Rao: List of guardrails can be obtained from AWS Bedrock.

Get updated BRD from Product.

### Comment Thread 3 {#comment-3}

> Test Objectives

Vaibhav Tyagi: are we also going to verify the accuracy for responses?

Rakshit Rao: Yes. We plan to use Ragas Framework for verifying the accuracy of the responses.

### Comment Thread 4 {#comment-4}

> Test WebSocket communication stability and error handling.

Sachin Kariyattin: How are we planning to test this?

Nitish Sekar: I'm guessing we'd test for failures in general, and evaluate the backend metrics for root cause? But agreed, more info would help here.

Rakshit Rao: These will be API tests. We plan to test this by directly invoking parker websocket API with different types of input data and verifying if responses are correct. Normally tested manually with tools like Insomnia or postman. For Automation, we can expand DigitalCentralGenAIAssistantTests.

### Comment Thread 5 {#comment-5}

> Music/USAmazon, Comixology/UKAmazon, Audible/JPAmazon, Banyan/MXAmazon

Nitish Sekar: Do you plan on testing in beta or prod? If beta, use the test businesses that have already been created. We don't want too many test businesses, as it doesn't add too much value.

If prod, we will not create test launches. We will test on the basis of existing prod launches.

Rakshit Rao: I agree. I will check the business in beta and update them here.

Jane Jiang: How did you determine the test data? based on the category of IAP/google/apple vs web subscription? size of business, larger marketplace? is the 4 good/enough amount of test data?

Aaron Lin: How were these combinations picked? We set up 3 businesses in beta so that we can assume the 3 levels of access control. (Can View, Can Edit, None). If we could create test data using these three access levels

Dharani Chinta: for testing any launch query, we need business name, marketplace and product type.

Rakshit Rao: the test data was selected based on the size of the business and region.

we will need to test all product types.

### Comment Thread 6 {#comment-6}

> Devo/Beta: Primary testing environment for all Parker functionality including WebSocket connections, API integrations, and knowledge base queries

Rainy Jain: Why not prod, could you please add a comparison. Also what is general QA strategy for testing in environments.

Rakshit Rao: Ideally most testing should be done on gamma but as we have only beta, all the testing will be done on beta and only Sanity testing will be done on prod after deployment.

Nitish Sekar: We can discuss this, because data parity between Beta and Prod becomes an issue, and there can be noise introduced to the KBs in Beta due to testing involving the capability registry and data ingestion.

### Comment Thread 7 {#comment-7}

> Concern

Rakshit Rao: team will make sure there is data parity in beta and prod.

### Comment Thread 8 {#comment-8}

> Option 2: Controlled Beta Test Data

Nitish Sekar: Reducing noise would be less effort and time consuming than setting up Gamma. Also, setting up Gamma means setting it up for DC as a whole, and all tenant applications. Not just parker.
👍 1

### Comment Thread 9 {#comment-9}

> Use Cases

Nitish Sekar: 1. call out multi-turn conversations and feature discovery as use cases.

2. We might want to document example queries for different queries.

Rakshit Rao: Ok. I will add them.

Added Use case for multi turn conversations and service/feature discovery. I will create a separate doc for sample prompts with the test cases.

### Comment Thread 10 {#comment-10}

> Guardrails:

Rakshit Rao: We will be discussing the guardrails with Hesham on the guardrails on Monday. Will update it after that discussion.

### Comment Thread 11 {#comment-11}

> Defect Dashboard:

Nitish Sekar: As discussed previously, we can use the existing Parent SIM for Parker bugs: [SIM DC-6429]

This will be tracked on our sprint board, which is a better mechanism than having specific dashboards for bugs pertaining to a single deliverable.

Rakshit Rao: We can discuss this. I would prefer having 1 dashboard with all the bugs in it rather that having feature specific dashboards.

Aaron Lin: Is this just for the bugs that QA finds? or also includes Parker metrics

### Comment Thread 12 {#comment-12}

> Response Accuracy:

Nitish Sekar: Manual testing can result in anecdotal evidence for this category. But to actually evaluate response accuracy and relevance, we should use RAGAS. https://quip.com/H2A2AS00PUKZ#temp:C:RaU532da0e82aa445958eb1e9bf8

Rakshit Rao: I agree. I did read through this doc. will incorporate Ragas in the Test strategy.

### Comment Thread 13 {#comment-13}

> requirement

Nitish Sekar: 5 second is an arbitrary requirement. Most chatbots within amazon have a user perceived latency ranging between 3-12s (try testing Paystation Ada or Aza, for instance). As a part of our initial testing, we should measure how high the latency is, and then fine-tune the RAG application to reduce latency as much as possible.

Currently, I'd expect the user perceived latency to be around 10s.

Rakshit Rao: I will update the SLA as TBD and we can change it once we have a baseline.
👍 1


### Other Comments

> Thread 1

Nitish Sekar: Devo and Beta and the same environments.

Rakshit Rao: ok, then all the testing will be done in beta.

---

> Thread 2

Nitish Sekar: This is not a supported use case. Parker can provide the estimated completion time for task groups and the overall launch. But not individual tasks. For task-level information, users should navigate to the launch. And Parker will provide a link to the launch dashboard.

Rakshit Rao: Any reason why we are not supporting this usecase?

Nitish Sekar: RAG applications provide real-time data by integrating with services via tools. And the tool config adds to the context window in addition to the context from the knowledge base. The current LA tool is defined in a way to provide maximum context about a launch without providing *all the granular info*, which would bombard the FM with too much information and could result in the "lost in the middle" phenomenon.

Can have a more broader discussion offline vis-a-vis MCP schemas vs API definitions.

---

> Thread 3

Nitish Sekar: why is discovery out of scope?

Rakshit Rao: This is for Non LA services.

Rainy Jain: It is one of the valid Parker use case.

Nitish Sekar: Parker's scope for this year is:

* Help with discovery for all UI applications within DA

* Answer questions related to the launch domain.

So the scope of the test strategy should mimic that. We should test that registered applications and their use cases can be discovered.

Rainy Jain: The ingestion data both UI console and services will enrich Parker context to answer service/UI console related information across DA

---

> Thread 4

Nitish Sekar: Depending on the launch document that we will create, this could be supported to an extent. Open item.

---

> Thread 5

Nitish Sekar: We don't need to mention features that we haven't built, or don't plan to.

---

> Thread 6

Nitish Sekar: We cannot conduct comprehensive load tests, as Bedrock has strict service quotas for the FMs we utilize. To start, we should monitor performance metrics, and identify which component(s) contribute the most towards latency.

We currently are using Claude 3.5 Sonnet V2, which allows 5 reqs per minute in Beta, and 50 reqs per minute in Prod.

Rakshit Rao: Ok. we can mark load tests as out of scope.

---

> Thread 7

Nitish Sekar: Onus should be on the dev team, especially when making changes to the RAG application, or inference config, post launch. Each such change such be backed by RAGAS evaluations, to ensure relevance isn't affected negatively.

Rakshit Rao: Ok, I think QA can also support. updating this to shared ownership.

---

> Thread 8

Nitish Sekar: How is this different from AI response testing?

---

> Thread 9

Nitish Sekar: There is no Gamma endpoint for Parker

---

> Thread 10

Nitish Sekar: I think we should perhaps test this. If a query has conflicting sources, both would be fed to the model and the model would summarize in an appropriate way. We should check:

1. If the model calls out the contradiction

2. Whether the fact that we provide all relevant sources to the customer is a good enough mitigation. For example, the LLM-generated summaries on [internal link removed: is] don't call out contradictions. They simply link sources.

---

> Thread 11

Nitish Sekar: If LADMS can't be reached, there should be a fallback response from Parker stating the reason.

---

> Thread 12

Nitish Sekar: Currently, we use the 3 most recent turns of a multi-turn conversation as conversation history. This is to reduce to size of the context window, and avoid "lost in the middle" issues.

---

> Thread 13

Nitish Sekar: We will tackle this issue during the security review. Ideally, we should ask the users not to provide confidential information, but we still need to see if Parker would be Orange or Red certified.

---

> Thread 14

Nitish Sekar: Refer to the current data ingestion pipeline, and service documentation campaign.

---

> Thread 15

Sachin Kariyattin: Confused about this section. 

Is the mitigation already in place? Are we validating for error handling?

Rakshit Rao: we will validating the error handling for the API's.

---

> Thread 16

Rainy Jain: We should scope and categorize the responses to be validated, LA response quality, sanity on guardrails, consistency etc should be the items here.

Rakshit Rao: The items that you mentioned above are included in the use cases section. I do not think these are risks.

---

> Thread 17

Jane Jiang: Does the automated way some kind of unit/integ tests/

Rakshit Rao: We will use RAGAS framework for this testing.

---

> Thread 18

Nitish Sekar: Can you elaborate how we'll use RAGAS for this? RAGAS wouldn't work well with multi-turn conversations.

---

> Thread 19

Nitish Sekar: Could you elaborate on how these tests would work? I'm curious why mocking would be required.

---

> Thread 20

Nitish Sekar: Aditi mentioned to me offline that we aren't sure if TDGS will be launched this year. Are there other service docs ingested that are accurate and which can be used for testing Parker? https://quip.com/DdL9EAlqYct

Vaibhav Tyagi: yes we TDGS docs available right now. As we need it as an example for other teams to refer to

---

> Thread 21

Nitish Sekar: The tool provides launch summary, and not detailed info on all tasks. This prompt would not work if the task has not started or has finished.

---

> Thread 22

Dharani Chinta: parker can give status of tasks with INPROGRESS, FAILED, SLA_BREACHED. It doesn't have the details of tasks with status as SKIPPED, COMPLETED, NOT_STARTED

---

> Thread 23

Nitish Sekar: Same as the comment above. The tool provides summary info. Not details on all tasks.

---

> Thread 24

Nitish Sekar: Not supported rn.

---

> Thread 25

Nitish Sekar: We should test this more, but as discussed, I doubt models will respond to this well.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | IDQfAEF9zQsL |
| Quip doc | 5QnhAJ6NOVET |
| Quip doc | 6bfAAzBHrnDj |
| Quip doc | c1GxANM1bn4B |
| Quip doc | 7ydZAM9P6wAk |
| Quip doc | Hlz8ASdqQZJF |
| Quip doc | FXnSALyZD6X0 |
| SIM | search |
| SIM | DC-6429 |
