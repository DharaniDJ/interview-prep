# Digital Central Service Data Collection Strategy

| Field | Value |
|---|---|
| Type | Quip document |
| ID | ucebAONFNXVU |
| Project | Federated KB (linked) |
| Words | 5333 |
| Depth | 1 |
| Found from | linked from BfQDAcmIPrDz, c1GxANM1bn4B |

## Outline

- Goals
- Challenges
  - Data Collection
  - Accuracy Assessment
- Proposed Approaches
- [💬](#comment-9)Preferred Approach
- Implementation Strategy
  - DA Team Support
  - Execution Plan
- Open Questions
- Appendix
- POC Results with ExternalSubscriptionSyncService
- Outbound Workflow (API-initiated)
- Inbound Workflow (Event-driven)
- Key Components
- Limitations
- Code Structure
  - Service Architecture
- System Architecture
  - Component Diagram
- Component Interactions
  - 1. API Layer
  - 2. Orchestration Layer
  - 3. Step Function Workflow
  - 4. Inbound Event Processing
- Data Flow
- Error Handling and Retry Mechanism
- Metrics and Monitoring
- Security
- Limitations
- POC Results with Launch Acceleration Team
  - Standard vs Non Standard Marketplace
- Web Subscriptions
  - Standard Features
  - Non-Standard Features
- IAP Apple Subscriptions
  - Standard Features
  - Non-Standard Features
- IAP Google Subscriptions
  - Standard Features
  - Non-Standard Features
- Feature Comparison Across Product Types
- Determining If Your Launch Requires Non-Standard Features
  - Feature and Marketplace Support
- Standard vs Non-Standard Marketplaces
  - Standard Marketplaces
  - Non-Standard Marketplaces
- Feature Support by Marketplace Type
  - Standard Marketplace Features
  - Non-Standard Marketplace Features
- Marketplace-Specific Payment Methods
- Personas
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

## Content

## Goals
_**Discovery**_Digital Central [💬](#comment-1)aims to establish itself as a comprehensive platform by incorporating all DA capabilities within its unified discovery mechanisms by the end of 2025, providing businesses with a "one pane of glass" to navigate the complex DA ecosystem. This goal involves building a centralized repository to catalog and provide a search interface for 100% of [💬](#comment-2)available client-facing DA capabilities. Through this initiative, Digital Central will address current challenges where businesses struggle with discovering the right DA features and capabilities for their use cases, which currently involves complex interactions with over 20 different teams and fragmented tools and processes.
​
_**[💬](#comment-3)Chatbot**_To enhance knowledge accessibility, Digital Central is implementing a comprehensive chatbot solution that will serve as a virtual assistant providing context-aware documentation retrieval and LLM generated response to customer queries. This initiative aims to address the challenges of steep learning curves and fragmented knowledge across multiple systems by offering features such as responses to informational queries, recommendations on capabilities, and resource linking.
​
_**DA Documentation**_Digital Central is also developing a federated documentation website that will serve as a centralized repository for all DA capability documentation, similar in structure to the AWS Documentation Website. This initiative aims to address the current challenges where DA users struggle to navigate disparate documentation sources scattered across various teams and applications.
## Challenges
### Data Collection 
Digital Central has developed an Admin Hub as an internal console for DA PMs to submit and manage information about console tools and services owned by their teams. Through initial research we have identified over 40+ consoles across different DA domains. The Admin Hub streamlines the registration process for these tools and automates their presentation on the Digital Central homepage through cards. While PM-driven campaigns can effectively capture data for the relatively smaller number of console tools to achieve 100% coverage, the [💬](#comment-4)challenge lies in collecting information for the estimated 150+ DA services that need to be documented for the chatbot and documentation website initiatives. This necessitates the development of a scalable mechanism that minimizes the documentation burden on PMs, SDMs, and SDEs (SMEs) while ensuring comprehensive coverage of service capabilities, features, and related information.
### Accuracy Assessment
Digital Central also anticipates to face a challenge in maintaining data accuracy and validation across the collected documentation and chatbot knowledge bases. As Digital Central aims to be the single source of truth for all DA capabilities, ensuring factual correctness of information is paramount for effective utilization of chatbot and documentation functionalities. The validation process must include review of information and consistency across different documentation contents. This becomes particularly complex when dealing 150+ services and 40+ console, each with their own specific configurations, use cases, and implementation details. The platform needs to implement verification mechanisms that can scale with the information while maintaining high standards of accuracy. This includes establishing systematic review and baselining processes, creating mechanisms with capability SMEs to ensure that any changes or updates are promptly reflected in the Digital Central content. The goal is to provide DA customers with reliable, up-to-date information that they can confidently use for their implementation and operational needs.
## Proposed Approaches
We propose four approaches for service documentation and content collection, arranged in order of automation and descending order of SME manual effort.
​
**_Manual SME-Driven Approach_** : A traditional documentation approach where SMEs are responsible for creating service documentation from scratch. Using templates provided by the Digital Central team, SMEs would document all aspects of their services. This includes detailed use cases, API specifications, and customer-facing documentation. Regular baselines and content updates by SMEs will ensure the documentation website and chatbot knowledge base maintain accuracy. While this approach guarantees high-quality content through direct SME involvement, it requires significant manual effort from service teams to create and maintain documentation.
​
**_Digital Central-Driven Approach_**: In this approach, Digital Central takes a proactive role by first identifying service pipelines under each L7 manager's purview and mapping them to specific domains using DA leadership documentation. The team then initiates targeted campaigns to [💬](#comment-5)gather information about critical pipelines serving external DA traffic. Digital Central generates initial [💬](#comment-6)documentation drafts and collaborates with service teams for review and validation before publishing. This approach reduces the initial burden on service teams while maintaining accuracy through review processes. While this approach streamlines the documentation process, it faces challenges with content quality due to the use of standard prompts across diverse services. The review process required to validate and refine service specific documentation may offset the initial efficiency gains.
​
**_Hybrid Assisted Approach_**: This approach leverages Gen AI technology to assist documentation creation. Digital Central provides AI tooling support and prompts that enable SMEs to generate documentation from multiple code packages. Teams can use these tools to generate initial documentation, review for accuracy, and submit to the Digital Central documentation website. The documentation is then ingested into the chatbot knowledge base. Digital Central will ensure the document quality through regular[💬](#comment-7) update campaigns and baselines. This approach [💬](#comment-8)minimizes Digital Central team effort while ensuring content accuracy through content generation and prompt customizations from SMEs. The LLM model costs are managed through DA accounts and remain negligible for approximately 30 packages per team account.
​
**_Fully Automated Approach_**: This approach involves generating documentation for all `2000+ [internal link removed: web.dogma.builder-tools]` pipelines owned by DA using standard prompts and AI automation. While this approach requires minimal initial human effort, it presents significant challenges in content quality and accuracy. The use of standard prompts across diverse services may result in inconsistent or inappropriate documentation. Additionally, without service criticality assessment, we may generate unnecessary documentation for non-critical services. This approach requires intensive SME review to ensure accuracy and incurs higher LLM costs on the Digital Central AWS account.
## [💬](#comment-9)Preferred Approach 
The Hybrid Assisted approach offer an optimal balance between automation and accuracy while maintaining cost efficiency. By providing generative AI tools and customizable prompts to DA pizza teams we are looking to enable efficient documentation generation while allowing teams to fine-tune prompts for their specific services. This approach minimizes manual effort through automation yet maintains high content quality through targeted review and verification. The solution is scalable in a manner where each team spends ([💬](#comment-10)~X hours) in creating the documentations and cost-effective with LLM costs remaining negligible as it is distributed across DA accounts. The streamlined collection journey defined by Digital Central will reduce touch-points ensuring documentation correctness and relevance making it more efficient than fully manual approaches and more reliable than fully automated solutions. Regular baseline campaigns managed by Digital Central will ensure ongoing content quality, making this approach a sustainable and practical solution for achieving DA service documentation.
## Implementation Strategy
Digital Central team will leverage an internal documentation generation tool contextualized for DA domains and package ownership structures. The tool can be installed and setup using Amazon Toolbox CLI and features built-in capabilities to parse and process internal Amazon websites. DA pizza teams SMEs install the tool and execute documentation generation commands for their core service pipelines, with the flexibility to customize generation prompts, inject additional service-specific context, and fine-tune output based on service requirements. [💬](#comment-11)Generated documentation willbe merged to centralized shared locations with automated validation ensuring consistency with DA standards and seamless integration with existing knowledge bases.
​
Through regular cadence campaigns, Digital Central will maintain the documentation freshness and synchronizations with knowledge bases, ensuring continuous updates reflect the latest service changes and improvements. The collected knowledge can also be potentially used for other DA initiatives and operational efficiency management of DA like pipeline freshness, OE report generation and more. We are yet to decide the user journey for documentation maintenance as we wait for the data points and nature of documents generated in first pass.
### DA Team Support
DA teams will need to dedicate approximately X hours for documentation generation, during which SMEs will install the documentation generation tool, learn to use customizable prompts, and execute commands for their core service pipelines. Teams are expected to review and validate the AI-generated documentation, enhance it with service-specific context and additional information as needed, and merge the approved documentation to shared locations. Additionally, teams must participate in regular baseline campaigns to ensure documentation remains current and accurate.
### Execution Plan
* _**Initial Setup**_
* Digital Central identifies service pipelines under each L7 manager.
* Map services to specific domains using DA leadership documentation.
* _**Documentation Drive**_
* Provide templates and AI tooling support to teams through Workshops.
* Set up systematic review processes for content validation.
* [💬](#comment-12)[💬](#comment-13)_**Quality Control**_
* Implement regular baseline campaigns for content updates.
* Establish verification mechanisms with capability SMEs
* Maintain documentation freshness through scheduled campaigns.
* _**Progress Tracking**_
* Monitor documentation coverage across DA services.
* Track team participation and completion rates.
* Validate content quality and consistency.
## Open Questions 
* Do we allow SMEs to create documents for knowledge base also or we should stick to service documentation generation only.
* Do we allow flexible document structures or provide predefined templates
* Are there any concerns with current approach that do not fit a team usecase
## Appendix
## POC Results with ExternalSubscriptionSyncService
**Ground Truth Wiki : [wiki: DCCS / Commerce / Subscriptions / SubsEC / ExternalSubscriptionsSyncService / ChangePrice / **]

```
# ChangePrice Workflows in ExternalSubscriptionsSyncService  
  
The ChangePrice functionality in ExternalSubscriptionsSyncService (ES3) enables changing the price of externally managed subscriptions. It consists of both outbound and inbound workflows.  
  
## Outbound Workflow (API-initiated)  
  
The outbound workflow is triggered when a client calls the ES3 API to change the price of a subscription:  
  
1. **API Entry Point**: `ChangePriceLambdaActivity` handles the initial API request:  
   - Validates the input parameters (subscription ID, new price amount)  
   - Checks if the subscription exists and is in a valid state (not cancelled or suspended)  
   - Verifies the subscription has auto-renew enabled  
   - Validates the currency denomination  
   - Checks if the subscription is locked by another workflow  
   - Verifies the external provider supports price changes (currently only Apple Partner Billing)  
   - Checks if the price is already updated in EPIC (short-circuits if it is)  
   - Sends a message to SQS to initiate the asynchronous workflow  
   - Locks the subscription with "ES3_ADD_PENDING_PLAN" status  
  
2. **Workflow Initiation**: `ChangePriceOrchestratorExecutionInitiator` picks up the SQS message and starts the Step Function workflow with the `ChangePriceOrchestratorInput` data.  
  
3. **Step Function Workflow**: The workflow executes several steps:  
  
   a. **Check if Change is Required**: `CheckChangePriceIsRequiredInEPICExecutor` verifies:  
      - If the subscription is GDPR deleted or inactive (skips if true)  
      - If the price is already updated in EPIC (skips if true)  
      - Returns whether a change in the external provider is needed  
  
   b. **Update External Provider**: If needed, `ChangePriceInEPICExecutor` calls the EMPInterfaceService to change the price:  
      - Makes the API call to update the price in the external provider (Apple)  
      - Handles any errors or retries  
  
   c. **Update Subscription Service**: `ChangePriceInSubscriptionServiceExecutor` updates the internal record:  
      - Calls Subscription Service to add the pending plan with the new price  
      - Handles GDPR deletion cases gracefully  
  
   d. **Retry Strategy**: `GetChangePriceRetryStrategyExecutor` determines how to handle failures:  
      - For Apple subscriptions in billing retry state, it sends to a retry queue  
      - For other errors, it sends to a dead-letter queue (DLQ)  
  
## Inbound Workflow (Event-driven)  
  
The inbound workflow is triggered by events from external providers:  
  
1. **Event Consumer**: `EpicChangePriceEventConsumer` processes PRICE_CHANGED events from EPIC:  
   - Validates that the event is a price change event for a subscription  
   - Currently, it doesn't take action as renewal with price change is handled by the EOD.Created event  
   - Records metrics for monitoring  
  
## Key Components  
  
1. **Input Model**: `ChangePriceOrchestratorInput` contains all necessary data:  
   - Subscription ID, request ID, external provider name  
   - Purchase handle ID, new amount  
   - Subscription service intent (for updating internal records)  
  
2. **Error Handling**:  
   - Special handling for Apple subscriptions in billing retry state  
   - GDPR deletion detection and graceful handling  
   - Retry mechanisms for transient failures  
  
3. **Idempotency**:  
   - Checks if price is already updated before making changes  
   - Uses request IDs to prevent duplicate executions  
  
## Limitations  
  
1. Currently only supports Apple Partner Billing as the external provider  
2. Only supports changing the current subscription period (contractRolloverIndex = 1)  
3. Cannot change price for subscriptions with auto-renew disabled  
4. Cannot change price for suspended or cancelled subscriptions  
5. For Apple subscriptions, price changes within the 24-hour renewal window may apply to either the current or next billing cycle  
  
## Code Structure  
  
The implementation is written in Kotlin and follows a well-structured architecture:  
  
- **API Layer**: `ChangePriceLambdaActivity` handles API requests and validation  
- **Orchestration**: Step Functions coordinate the workflow execution  
- **Execution**: Individual executors handle specific tasks in the workflow  
- **Event Processing**: Consumers handle events from external providers  
- **Error Handling**: Specialized executors determine retry strategies  
  
The workflow is designed to be resilient, with proper error handling, retries, and monitoring to ensure that price changes are propagated correctly between Amazon's systems and external subscription providers.
```
### Service Architecture 

```
# ChangePrice Architecture Overview  
  
## System Architecture  
  
The ChangePrice functionality in ExternalSubscriptionsSyncService (ES3) follows a well-structured architecture with clear separation of concerns. The system is designed to handle price changes for externally managed subscriptions, particularly for Apple Partner Billing subscriptions.  
  
### Component Diagram  
  
```  
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐  
│                 │     │                 │     │                 │  
│  API Gateway    │────▶│  Lambda         │────▶│  SQS Queue      │  
│                 │     │  (API Layer)    │     │                 │  
└─────────────────┘     └─────────────────┘     └────────┬────────┘  
                                                         │  
                                                         ▼  
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐  
│                 │     │                 │     │                 │  
│  Step Function  │◀────│  Initiator      │◀────│  Lambda         │  
│  Workflow       │     │  Lambda         │     │  (SQS Trigger)  │  
│                 │     │                 │     │                 │  
└────────┬────────┘     └─────────────────┘     └─────────────────┘  
         │  
         │  
         ▼  
┌─────────────────────────────────────────────────────────────────┐  
│                                                                 │  
│  Step Function Workflow                                         │  
│                                                                 │  
│  ┌─────────────────┐     ┌─────────────────┐     ┌─────────────┐│  
│  │                 │     │                 │     │             ││  
│  │  Check If       │────▶│  Change Price   │────▶│  Change     ││  
│  │  Required       │     │  in EPIC        │     │  Price in SS││  
│  │                 │     │                 │     │             ││  
│  └─────────────────┘     └─────────────────┘     └─────────────┘│  
│                                                                 │  
│                          ┌─────────────────┐                    │  
│                          │                 │                    │  
│                          │  Retry Strategy │                    │  
│                          │  Executor       │                    │  
│                          │                 │                    │  
│                          └─────────────────┘                    │  
│                                                                 │  
└─────────────────────────────────────────────────────────────────┘  
  
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐  
│                 │     │                 │     │                 │  
│  EPIC           │────▶│  Event Consumer │────▶│  Metrics        │  
│  Events         │     │  (Inbound)      │     │                 │  
│                 │     │                 │     │                 │  
└─────────────────┘     └─────────────────┘     └─────────────────┘  
```  
  
## Component Interactions  
  
### 1. API Layer  
  
The `ChangePriceLambdaActivity` serves as the entry point for the ChangePrice API. It:  
- Validates the input parameters  
- Checks the subscription state  
- Verifies external provider compatibility  
- Short-circuits if the price is already updated  
- Sends a message to SQS to initiate the workflow  
- Locks the subscription to prevent concurrent modifications  
  
Key interactions:  
- Calls `SubscriptionServiceProxyApiHelper` to check subscription state and lock the subscription  
- Calls `EMPInterfaceServiceProxyApiHelper` to verify purchase handle and check current price  
- Calls `EpicSupportedCapabilitiesHelper` to check if the external provider supports price changes  
- Uses `SqsMessageSender` to send a message to the SQS queue  
- Uses `MetricsService` to record metrics  
  
### 2. Orchestration Layer  
  
The `ChangePriceOrchestratorExecutionInitiator` picks up the SQS message and starts the Step Function workflow. It:  
- Processes the SQS message containing the `ChangePriceOrchestratorInput`  
- Invokes the Step Function with the input data  
- Handles execution name generation and retry logic  
  
Key interactions:  
- Extends `OrchestratorExecutionInitiator` which provides the base functionality  
- Uses `StepFunctionsClientProvider` to interact with AWS Step Functions  
- Handles `ExecutionAlreadyExistsException` for idempotency  
  
### 3. Step Function Workflow  
  
The Step Function workflow orchestrates the execution of several Lambda functions:  
  
#### a. Check If Required  
  
The `CheckChangePriceIsRequiredInEPICExecutor` determines if a price change is needed in the external provider. It:  
- Checks if the subscription is GDPR deleted or inactive  
- Compares the new price with the existing price in EPIC  
- Returns whether a change is needed  
  
Key interactions:  
- Uses `EMPInterfaceServiceProxy` to check subscription status and price  
- Uses `CheckIfEmpInterfaceServiceValidationIsRequiredHelper` to determine if validation is required  
- Uses `MetricsService` to record metrics  
  
#### b. Change Price in EPIC  
  
The `ChangePriceInEPICExecutor` executes the price change in the external provider. It:  
- Calls the EMPInterfaceService to change the price  
- Refreshes the purchase handle to force a notification  
  
Key interactions:  
- Extends `AbstractEmpInterfaceServiceLifecycleUpdateRequestExecutor` which provides common functionality  
- Uses `EMPInterfaceServiceProxy` to change the price and refresh the purchase handle  
- Uses `WorkflowIdentifiersRepository` to manage workflow state  
  
#### c. Change Price in Subscription Service  
  
The `ChangePriceInSubscriptionServiceExecutor` updates the subscription in the internal Subscription Service. It:  
- Calls the Subscription Service to add a pending plan with the new price  
- Handles GDPR deletion cases gracefully  
- Tracks processing time  
  
Key interactions:  
- Extends `TransitiveAuthAsyncHandleLambdaHandler` for authentication  
- Uses `SubscriptionServiceProxy` to add the pending plan  
- Handles `SubscriptionServiceNonRetryableException` for GDPR deleted subscriptions  
  
#### d. Retry Strategy  
  
The `GetChangePriceRetryStrategyExecutor` determines how to handle failures. It:  
- Analyzes error information to determine the cause of failure  
- Decides whether to retry the operation or send it to a dead-letter queue  
- Provides special handling for Apple subscriptions in billing retry state  
  
Key interactions:  
- Checks for specific Apple error codes and messages  
- Returns either `RETRY_QUEUE` or `DLQ` as the retry strategy  
  
### 4. Inbound Event Processing  
  
The `EpicChangePriceEventConsumer` processes PRICE_CHANGED events from EPIC. It:  
- Validates that the event is a price change event for a subscription  
- Currently, it doesn't take action as renewal with price change is handled by the EOD.Created event  
- Records metrics for monitoring  
  
Key interactions:  
- Extends `SQSMessageLambdaConsumer` for SQS message processing  
- Uses `SubscriptionServiceProxy` to get subscription information  
- Uses `MetricsService` to record metrics  
  
## Data Flow  
  
1. **API Request**: Client calls the ChangePrice API with subscription ID and new price.  
2. **Validation**: API layer validates the request and checks subscription state.  
3. **SQS Message**: API layer sends a message to SQS with the `ChangePriceOrchestratorInput`.  
4. **Step Function Initiation**: Initiator picks up the SQS message and starts the Step Function workflow.  
5. **Check If Required**: Step Function first checks if the price change is needed in EPIC.  
6. **Change Price in EPIC**: If needed, the price is changed in the external provider.  
7. **Change Price in SS**: The subscription is updated in the internal Subscription Service.  
8. **Error Handling**: If any step fails, the retry strategy executor determines how to handle the failure.  
9. **Event Processing**: EPIC sends events when the price is changed, which are processed by the event consumer.  
  
## Error Handling and Retry Mechanism  
  
The system includes a sophisticated error handling and retry mechanism:  
  
1. **API Layer**: Returns appropriate error responses for validation failures.  
2. **Step Function**: Includes error handling states for various failure scenarios.  
3. **Retry Strategy**: Determines whether to retry the operation or send it to a dead-letter queue.  
4. **Special Case Handling**: Provides special handling for Apple subscriptions in billing retry state.  
5. **GDPR Handling**: Gracefully handles cases where the subscription has been GDPR deleted.  
  
## Metrics and Monitoring  
  
The system includes comprehensive metrics collection for monitoring:  
  
1. **API Layer**: Records metrics for API requests and responses.  
2. **Executors**: Record metrics for various operations and error conditions.  
3. **Event Consumer**: Records metrics for inbound events.  
  
## Security  
  
The system includes several security measures:  
  
1. **Subscription Locking**: Prevents concurrent modifications to the same subscription.  
2. **Transitive Auth**: Uses transitive authentication for secure service-to-service communication.  
3. **Input Validation**: Validates all input parameters to prevent injection attacks.  
  
## Limitations  
  
1. Currently only supports Apple Partner Billing as the external provider.  
2. Only supports changing the current subscription period (contractRolloverIndex = 1).  
3. Cannot change price for subscriptions with auto-renew disabled.  
4. Cannot change price for suspended or cancelled subscriptions.  
5. For Apple subscriptions, price changes within the 24-hour renewal window may apply to either the current or next billing cycle.
```
​
## POC Results with Launch Acceleration Team
### Standard vs Non Standard Marketplace 

```
# Standard vs Non-Standard Features by Product Type  
  
This document outlines which features are considered standard and which are non-standard for each product type supported by LaunchAcceleration: Web Subscriptions, IAP Apple Subscriptions, and IAP Google Subscriptions.  
  
## Web Subscriptions  
  
### Standard Features  
  
1. **Subscription Management**  
   - Auto-renewal capability  
   - Free trial periods (7, 14, 30 days)  
   - Grace periods (7, 14, 29 days)  
   - Soft decline retry options (3, 5, 7 times)  
   - Retry intervals (1, 3, 5 days)  
  
2. **Payment Processing**  
   - Credit and debit card processing (Visa, MasterCard, Amex)  
   - Standard payment workflows  
   - Standard fraud prevention  
  
3. **Fulfillment Options**  
   - Optimistic fulfillment (access at order completion)  
   - Optimistic but start on pause (requires activation)  
   - Pessimistic fulfillment (access after payment authorization)  
  
4. **Commerce System Integration**  
   - DiCE (Digital Commerce Engine) integration  
   - Subscription service integration  
   - SWA (Subscription Web Application) integration  
   - Standard ASIN creation  
  
5. **Customer Experience**  
   - Standard checkout and thank you pages  
   - Detail page templates  
   - Email notifications  
   - Your Orders integration  
  
6. **Financial Systems**  
   - FRK (Financial Reporting Kernel) integration  
   - Standard accounting workflows  
   - Standard tax handling  
  
7. **Marketplace Support**  
   - Support for standard marketplaces:  
     - North America: USAmazon, CAAmazon, MXAmazon, AUDIBLE_US, AUDIBLE_CA  
     - Europe: UKAmazon, DEAmazon, FRAmazon, ITAmazon, ESAmazon, NLAmazon, BEAmazon, SEAmazon, PLAmazon  
     - Asia Pacific: JPAmazon, AUAmazon, AUDIBLE_AU, AUDIBLE_JP  
  
### Non-Standard Features  
  
1. **Subscription Management**  
   - Custom free trial periods (beyond standard options)  
   - Custom grace periods (beyond standard options)  
   - Custom soft decline retry counts  
   - Custom retry intervals  
  
2. **Payment Processing**  
   - Local payment methods (iDeal, Bancontact, etc.)  
   - Mobile Carrier Billing (Japan)  
   - Different currency payments  
   - Reload wallet for soft decline  
   - Amazon gift credit for subscription purchase  
  
3. **Geo-Gating**  
   - Billing address-based access control  
   - Country of residence (IP-based) access control  
   - Device location-based access control  
   - Geo-gating revocation capabilities  
  
4. **Commerce System Integration**  
   - DOGS (Digital Order Geo Service) integration  
   - DOX (Digital Order Experience) with chargeback enabled  
   - DPW integration for renewal callbacks  
   - ADG Order Service integration  
  
5. **Marketplace Support**  
   - Support for non-standard marketplaces:  
     - INAmazon, AEAmazon, SAAmazon, TRAmazon, BRAmazon  
     - SGAmazon, EGAmazon, ZAAmazon, NGAmazon, COAmazon, CLAmazon  
  
6. **Regulatory Compliance**  
   - DMA (Digital Markets Act) compliance  
   - DSAR (Data Subject Access Request) handling  
  
7. **Multiple Subscription Purchases**  
   - Multiple subscriptions per provider  
   - Multiple subscriptions per plan  
  
## IAP Apple Subscriptions  
  
### Standard Features  
  
1. **Subscription Management**  
   - Auto-renewal through Apple  
   - Free trial periods (3, 7, 14, 30 days)  
   - Grace periods (3, 16, 28 days)  
   - Apple-managed billing  
  
2. **Apple Platform Integration**  
   - App Store Connect integration  
   - Apple In-App Purchase configuration  
   - Apple subscription receipt validation  
   - Apple sandbox testing support  
  
3. **Commerce System Integration**  
   - Apple-specific DiCE configuration  
   - Apple-specific subscription service configuration  
   - Standard ASIN creation  
  
4. **Financial Systems**  
   - FRK (Financial Reporting Kernel) integration  
   - Standard accounting workflows  
   - Standard tax handling  
  
5. **Marketplace Support**  
   - Support for standard marketplaces where Apple App Store is available  
  
### Non-Standard Features  
  
1. **Subscription Management**  
   - Custom free trial periods (beyond standard options)  
   - Custom grace periods (beyond standard options)  
  
2. **Geo-Gating**  
   - Custom geo-restriction beyond Apple's standard capabilities  
  
3. **Commerce System Integration**  
   - Custom integration with Apple's systems beyond standard workflows  
  
4. **Marketplace Support**  
   - Support for non-standard marketplaces:  
     - INAmazon, AEAmazon, SAAmazon, TRAmazon, BRAmazon  
     - SGAmazon, EGAmazon, ZAAmazon, NGAmazon, COAmazon, CLAmazon  
  
5. **Regulatory Compliance**  
   - DMA (Digital Markets Act) compliance  
   - DSAR (Data Subject Access Request) handling  
  
## IAP Google Subscriptions  
  
### Standard Features  
  
1. **Subscription Management**  
   - Auto-renewal through Google  
   - Free trial periods (3, 7, 14, 30 days)  
   - Grace periods (7, 14, 21 days, 1 day silent)  
   - Google-managed billing  
  
2. **Google Platform Integration**  
   - Google Play Console integration  
   - Google Play Billing integration  
   - Google subscription receipt validation  
   - Google testing support  
  
3. **Commerce System Integration**  
   - Google-specific DiCE configuration  
   - Google-specific subscription service configuration  
   - Standard ASIN creation  
  
4. **Financial Systems**  
   - FRK (Financial Reporting Kernel) integration  
   - Standard accounting workflows  
   - Standard tax handling  
  
5. **Marketplace Support**  
   - Support for standard marketplaces where Google Play Store is available  
  
### Non-Standard Features  
  
1. **Subscription Management**  
   - Custom free trial periods (beyond standard options)  
   - Custom grace periods (beyond standard options)  
  
2. **Geo-Gating**  
   - Custom geo-restriction beyond Google's standard capabilities  
  
3. **Commerce System Integration**  
   - Custom integration with Google's systems beyond standard workflows  
  
4. **Marketplace Support**  
   - Support for non-standard marketplaces:  
     - INAmazon, AEAmazon, SAAmazon, TRAmazon, BRAmazon  
     - SGAmazon, EGAmazon, ZAAmazon, NGAmazon, COAmazon, CLAmazon  
  
5. **Regulatory Compliance**  
   - DMA (Digital Markets Act) compliance  
   - DSAR (Data Subject Access Request) handling  
  
## Feature Comparison Across Product Types  
  
| Feature Category | Web Subscription | IAP Apple | IAP Google |  
|------------------|-----------------|-----------|------------|  
| **Free Trial (Standard)** | 7, 14, 30 days | 3, 7, 14, 30 days | 3, 7, 14, 30 days |  
| **Free Trial (Non-Standard)** | Custom days | Custom days | Custom days |  
| **Grace Period (Standard)** | 7, 14, 29 days | 3, 16, 28, 0 days | 7, 14, 21, 1 days |  
| **Grace Period (Non-Standard)** | Custom days | Custom days | Custom days |  
| **Payment Methods (Standard)** | Credit/Debit Cards | Apple-managed | Google-managed |  
| **Payment Methods (Non-Standard)** | Local methods, MCB | N/A | N/A |  
| **Geo-Gating (Standard)** | None | Apple-managed | Google-managed |  
| **Geo-Gating (Non-Standard)** | Billing/IP/Device | Custom beyond Apple | Custom beyond Google |  
| **Multiple Subscriptions (Standard)** | Single subscription | Apple-managed | Google-managed |  
| **Multiple Subscriptions (Non-Standard)** | Multiple per provider/plan | N/A | N/A |  
| **Non-Standard Marketplaces** | Requires special handling | Requires special handling | Requires special handling |  
  
## Determining If Your Launch Requires Non-Standard Features  
  
Your launch may require non-standard features if:  
  
1. **Marketplace**: You're launching in a non-standard marketplace (INAmazon, AEAmazon, SAAmazon, TRAmazon, BRAmazon, SGAmazon, EGAmazon, ZAAmazon, NGAmazon, COAmazon, CLAmazon)  
  
2. **Payment Methods**: You need local payment methods beyond standard credit/debit cards  
  
3. **Subscription Terms**: You require custom free trial periods or grace periods outside the standard options  
  
4. **Geo-Restrictions**: You need specific geo-gating capabilities based on billing address, IP address, or device location  
  
5. **Multiple Subscriptions**: You need to allow customers to purchase multiple subscriptions per provider or plan  
  
6. **Regulatory Requirements**: Your launch has specific regulatory requirements like DMA compliance  
  
If any of these apply to your launch, the system will trigger the `NON_STANDARD_MARKETPLACE_REQUIREMENTS` task to identify additional requirements for your specific case.
```
### Feature and Marketplace Support

```
# LaunchAcceleration Marketplace Features  
  
## Standard vs Non-Standard Marketplaces  
  
Based on the analysis of the LaunchAcceleration codebase, the system distinguishes between standard and non-standard marketplaces, with specific features and requirements for each.  
  
### Standard Marketplaces  
Standard marketplaces are those that have full support for all LaunchAcceleration features without requiring additional marketplace-specific configurations. These include:  
  
- **North America Region (us-east-1)**  
  - USAmazon (United States)  
  - CAAmazon (Canada)  
  - MXAmazon (Mexico)  
  - AUDIBLE_US (Audible US)  
  - AUDIBLE_CA (Audible Canada)  
  - AMAZON_VIDEO_ROW_NA (Amazon Video - North America)  
  - PharmacyUSAmazon (US Pharmacy)  
  
- **Europe Region (eu-west-1)**  
  - UKAmazon/GBAmazon (United Kingdom)  
  - DEAmazon (Germany)  
  - FRAmazon (France)  
  - ITAmazon (Italy)  
  - ESAmazon (Spain)  
  - NLAmazon (Netherlands)  
  - BEAmazon (Belgium)  
  - SEAmazon (Sweden)  
  - PLAmazon (Poland)  
  - AUDIBLE_UK (Audible UK)  
  - AUDIBLE_DE (Audible Germany)  
  - AUDIBLE_FR (Audible France)  
  - AUDIBLE_IT (Audible Italy)  
  - AUDIBLE_ES (Audible Spain)  
  - AMAZON_VIDEO_ROW_EU (Amazon Video - Europe)  
  - AMAZON_VIDEO_ROE_EU (Amazon Video - Rest of Europe)  
  
- **Asia Pacific Region (us-west-2)**  
  - JPAmazon (Japan)  
  - AUAmazon (Australia)  
  - AUDIBLE_AU (Audible Australia)  
  - AUDIBLE_JP (Audible Japan)  
  - AMAZON_VIDEO_ROW_FE (Amazon Video - Far East)  
  
### Non-Standard Marketplaces  
Non-standard marketplaces require additional configuration and have specific requirements that need to be addressed during the launch process. These include:  
  
- **Europe/Middle East/India (eu-west-1)**  
  - INAmazon (India)  
  - AEAmazon (United Arab Emirates)  
  - SAAmazon (Saudi Arabia)  
  - TRAmazon (Turkey)  
  - EGAmazon (Egypt)  
  - ZAAmazon (South Africa)  
  - AUDIBLE_IN (Audible India)  
  
- **Asia Pacific (us-west-2)**  
  - SGAmazon (Singapore)  
  - SGPrimeNow (Singapore Prime Now)  
  
- **South America (us-east-1)**  
  - BRAmazon (Brazil)  
  
- **China (cn-north-1)**  
  - CNAmazon (China)  
  
- **Other Non-Standard Marketplaces**  
  - NGAmazon (Nigeria)  
  - COAmazon (Colombia)  
  - CLAmazon (Chile)  
  
## Feature Support by Marketplace Type  
  
### Standard Marketplace Features  
Standard marketplaces have full support for all LaunchAcceleration features, including:  
  
1. **Payment Processing**  
   - Credit & Debit Card processing (Visa, MasterCard, Amex, etc.)  
   - Standard payment workflows  
   - Standard fraud prevention  
  
2. **Subscription Management**  
   - Auto-renewal  
   - Free trial periods  
   - Grace periods for payment failures  
   - Multiple subscription purchases  
  
3. **Tax Handling**  
   - Standard tax calculation and reporting  
   - Tax invoicing (except USAmazon)  
  
4. **Customer Experience**  
   - Standard checkout and thank you pages  
   - Detail page templates  
   - Email notifications  
  
5. **Commerce Systems Integration**  
   - Standard integration with DiCE, DOX, Subscription services  
   - Standard ASIN creation and management  
  
### Non-Standard Marketplace Features  
Non-standard marketplaces require additional configuration and may have specific requirements:  
  
1. **Additional Requirements Task**  
   - A specific task (`NON_STANDARD_MARKETPLACE_REQUIREMENTS`) is triggered for non-standard marketplaces  
   - This task identifies additional marketplace-specific launch requirements  
  
2. **Payment Methods**  
   - Support for local payment methods:  
     - iDeal in Netherlands  
     - Bancontact in Belgium  
     - Japan Credit Bureau (JCB) and Mobile Carrier Billing in Japan  
     - Carnet in Mexico  
  
3. **Geo-Gating**  
   - Enhanced geo-gating requirements for access control  
   - Options for geo-gating based on:  
     - Billing Address  
     - Country of Residence (IP address)  
     - Device Location  
  
4. **Regulatory Compliance**  
   - Additional compliance requirements for specific regions  
   - DMA (Digital Markets Act) compliance for applicable marketplaces  
   - DSAR (Data Subject Access Request) handling  
  
5. **Tax Considerations**  
   - Market-specific tax rules and reporting requirements  
   - Additional tax documentation (TRD, TEBS)  
   - Tax invoicing onboarding (Beejak)  
  
## Marketplace-Specific Payment Methods  
  
The system supports various payment methods depending on the marketplace:  
  
- **USAmazon**: Credit & Debit Card: Visa, MasterCard, Amex, Discover, Diners  
- **CAAmazon**: Credit & Debit Card: Visa, MasterCard, Amex, Discover  
- **MXAmazon**: Credit Card: Visa, MasterCard, Amex, Carnet & Debit Card: Visa, MasterCard, Carnet  
- **DEAmazon**: Credit & Debit Card: Visa, MasterCard, Amex, Direct Debit (HSBC)  
- **FRAmazon**: Credit & Debit Card: Visa, MasterCard, Amex, Bancaire, Direct Debit (HSBC)  
- **ITAmazon**: Credit & Debit Card: Visa, MasterCard, Amex, International Mastero, Direct Debit (HSBC)  
- **ESAmazon**: Credit & Debit Card: Visa, MasterCard, Amex, International Mastero, Direct Debit (HSBC)  
- **BEAmazon**: Credit & Debit Card: Visa, MasterCard, Amex, Bancontact  
- **UKAmazon**: Credit & Debit Card: Visa, MasterCard, Amex, International Mastero  
- **NLAmazon**: Credit & Debit Card: Visa, MasterCard, Amex, iDeal  
- **JPAmazon**: Visa, MasterCard, Amex, Japan Credit Bureau (JCB), China Union Pay (CUP), Diners, JP Mobile Carrier Billing (MCB)  
- **AUAmazon**: Credit & Debit: Visa, MasterCard, Amex  
- **SEAmazon**: Credit & Debit Card: Visa, MasterCard, Amex  
- **PLAmazon**: Credit & Debit Card: Visa, MasterCard, Amex  
- **NZAmazon**: Credit & Debit: Visa, MasterCard, Amex
```
## Personas 
Information
Structure
Diagrams
Templates
info heirarchy
user story
domain knowledge
use case s
best output for customers
​
​
​
dcqs
​
query optimization
wikis
sim
code
[wiki: DCQS / ClientOnBoarding]
​
​
type of doc
​
features
schema
​
[wiki: DCQS / ClientOnBoarding]  
  
Chen, James's message action menu  
DCQS Service : [package DigitalCommerceQueryService] JavaClient : [package DigitalCommerceQueryServiceJavaClient] Query Schema : [package SubscriptionGraphQLSchema]  
  
Chen, James's message action menu
​
[package DCQSSubscriptionReadJavaClient]
​
process to update the
​
[SIM create]
​
@heflo  
  
Chen, James's message action menu
​
​


## Comments

### Comment Thread 1 {#comment-1}

> aims to establish itself as a comprehensive platform

Hesham Darwish: we can use stronger language here given its an S-team goal

### Comment Thread 2 {#comment-2}

> available

Hesham Darwish: specify client-facing

Rainy Jain: done

### Comment Thread 3 {#comment-3}

> Chatbot

Hesham Darwish: can we call it virtual assistant - chatbot narrows the scope

Rainy Jain: sure will make this correction throughout

### Comment Thread 4 {#comment-4}

> challenge

Hesham Darwish: can we add a challenge of maintaining the documentation as another reason why we need to automate

nevermind - thats the next challenge :)

### Comment Thread 5 {#comment-5}

> gather information

Aditi Karkhanis: what kind of information will this be ?

Rainy Jain: service name, service documentation, traffic its serving etc.

### Comment Thread 6 {#comment-6}

> documentation drafts

Aditi Karkhanis: what type of information will be a part of the auto generated documentation

Rainy Jain: we need to work on it. Open question : Should we have it as a template or should we be flexible with the document structure.

### Comment Thread 7 {#comment-7}

> update campaigns and baselines

Aditi Karkhanis: Will this be manual or automated ?

Rainy Jain: we need to define user journey

more inclined towards automated which means more work.

### Comment Thread 8 {#comment-8}

> minimizes Digital Central team

Aditi Karkhanis: wont there be tooling effort involved for AI tooling support ?

Rainy Jain: 80 percent we are gonna use available tooling. 20% we are going to customize. Depending on requirements this can change

### Comment Thread 9 {#comment-9}

> Preferred Approach

Aditi Karkhanis: What about maintenance cost ?

Rainy Jain: The tool should have minimal IMR cost after the initial SDE effort. That being said GenAI tech is changing very rapidly so we will work with a tenet to not invest heavily and reuse existing tools so that SDE cost is minimal

### Comment Thread 10 {#comment-10}

> ~X hours)

Hesham Darwish: how confident are we with this?

Rainy Jain: I changed to X hours because this may change based on nature and complexity of services.

Hesham Darwish: can we add a range?

Rainy Jain: 2-8 I would say anecdotally but I cant really give lot of data points.
👍 1

### Comment Thread 11 {#comment-11}

> Generated documentation will

Hesham Darwish: this will still follow specific templates that we define, right?

Rainy Jain: yes

for KB docs, do we want to enforce?

### Comment Thread 12 {#comment-12}

> Quality Control

Aditi Karkhanis: I think there will be effort involved on SMEs on regular cadence. Should we align with DA teams ?

Rainy Jain: We are brainstorming on ideas where we can store prompts, run them again to generate documentation or ask them to baseline if there is any diff. We can propose multiple strategies and finalize based on general consensus rather than enforcing ourselves.

### Comment Thread 13 {#comment-13}

> Quality Control

Aditi Karkhanis: I think there will be effort involved on SMEs on regular cadence. Should we align with DA teams ?

Rainy Jain: We are brainstorming on ideas where we can store prompts, run them again to generate documentation or ask them to baseline if there is any diff. We can propose multiple strategies and finalize based on general consensus rather than enforcing ourselves.

## Links found

| Kind | ID or name |
|---|---|
| Package | DigitalCommerceQueryService |
| Package | DigitalCommerceQueryServiceJavaClient |
| Package | SubscriptionGraphQLSchema |
| Package | DCQSSubscriptionReadJavaClient |
| Wiki page | DCCS/Commerce/Subscriptions/SubsEC/ExternalSubscriptionsSyncService/ChangePrice/** |
| Wiki page | DCQS/ClientOnBoarding |
| Wiki page | DCQS/ClientOnBoarding/ |
| SIM | create |
