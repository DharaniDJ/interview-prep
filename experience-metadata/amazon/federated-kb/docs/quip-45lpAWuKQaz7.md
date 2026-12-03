# [💬](#comment-1)Subscription Hub Revamp Design

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 45lpAWuKQaz7 |
| Project | Federated KB / RAGAS gate (linked) |
| Words | 7308 |
| Depth | 1 |
| Found from | linked from vZ6mAQNmFzm6 |

**Doc details as stated in the doc:**

- * Status History

## Outline

- Introduction
  - Project background
  - Requirements
  - Non-Functional Requirements
- Scope
  - [💬](#comment-20)What This Design Addresses:
  - [💬](#comment-22)What Is Not Addressed:
  - [💬](#comment-25)Overview of solution
  - Intended audience and required reviewers
- [💬](#comment-29)Architectural and component-level design
  - Hosting and Hardware Costs
- Operational and QA considerations
  - Metrics, diagnostics, and business reporting
  - [💬](#comment-37)Alarms
  - _ Maintenance_
- _Development plan_
  - _[💬](#comment-38)Story Breakdown_
  - _Launch / Dial-up_
- Alternate designs considered
  - 1. Hosting Platform
  - 2. Technology Stack Options
- Relevant Links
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
  - Comment Thread 20 {#comment-20}
  - Comment Thread 21 {#comment-21}
  - Comment Thread 22 {#comment-22}
  - Comment Thread 23 {#comment-23}
  - Comment Thread 24 {#comment-24}
  - Comment Thread 25 {#comment-25}
  - Comment Thread 26 {#comment-26}
  - Comment Thread 27 {#comment-27}
  - Comment Thread 28 {#comment-28}
  - Comment Thread 29 {#comment-29}
  - Comment Thread 30 {#comment-30}
  - Comment Thread 31 {#comment-31}
  - Comment Thread 32 {#comment-32}
  - Comment Thread 33 {#comment-33}
  - Comment Thread 34 {#comment-34}
  - Comment Thread 35 {#comment-35}
  - Comment Thread 36 {#comment-36}
  - Comment Thread 37 {#comment-37}
  - Comment Thread 38 {#comment-38}
  - Comment Thread 39 {#comment-39}
  - Comment Thread 40 {#comment-40}
  - Other Comments

## Content

## Introduction 
The Subscriptions Hub is an internal dashboard designed to provide comprehensive insights into subscription information for both non-technical clients and development teams. It enables users to search for subscriptions, view detailed subscription information, and access service provider details. The primary purpose of SubsHub is to serve as an operational tool, which can be used by team to access subscription information and debug. The system integrates with multiple internal services to aggregate and present subscription data in a user-friendly interface.
### Project background 
We already have an existing SubsHub application([internal link removed: subscriptions-na]). Some of the challenges with the old application are as follows:
​
1. **Technology Stack Issues**: It is on old tech stack (Angular+Java) and is deployed in MAWS.
2. **Multiple Regional Deployments**: The existing SubsHub requires separate stacks for different regions (NA, EU, FE), making it more complex and costly to maintain. The revamp aims to "have a single stack and be able to search
subscriptions ids in all realms through that.“
[💬](#comment-2)3. **Limited Search Capabilities**: The current system requires both customer ID and service provider ID to search for subscriptions, which limits usability. The revamp plans to enable searching "all subscriptions for a customer"
without needing the service provider ID.
[💬](#comment-3)4. **Limited Workflow Visibility**: The current system only shows the top 50 workflows, limiting visibility into subscription events. The revamp plans to "paginate the SEHS/LAO workflows" for better data access.
​
5. **Lack of Modern Features**: The current system lacks features like AI-generated summaries, bulk export capabilities, subscription comparison, and chatbot functionality that are planned for the revamp.
6. **Higher Infrastructure Costs**: Current SubsHub uses multi-region stack and is deployed on EC2. We plan to use ECS for the new SubsHub along with a single stack, which would result in significant cost savings.
​
[💬](#comment-4)7. **User Experience Limitations**: The revamp includes plans for a more modern UI with Meridian components (which is suggested by Digital Console Team) and light/dark mode support.
### Requirements
* **Parity with existing SubsHub functionalitie**s.
 * Search for subscription by subscription id or a combination of customer id and service provider id.
 * Show subscription details page (Example - [internal link removed: subscriptions-na-beta.integ]) with following details:
  * Summary
  * Status History
  * Plan History
  * Period History
  * Transactions
  * Event Workflows
  * Problems
  * Beneficiaries
  * Annotations
  * Tags
  * Metadata
 * Show a list of service provider ids (Example - [internal link removed: subscriptions-na-beta.integ]).
 * Show service provider id detail page (Example - [internal link removed: subscriptions-na-beta.integ])
 * Show Plan details page (Example - [internal link removed: subscriptions-na-beta.integ])
 * [💬](#comment-5)[💬](#comment-6)Email Management : Can be moved to Digital Central as it’s write.
 * [💬](#comment-7)[💬](#comment-8)SUBEN Dashboard : Will deprecate as it is not used.
 * [💬](#comment-9)[💬](#comment-10)Redrive Stuck workflows : Doesn’t make sense to move to DC. Design for this to be taken up separately.
 * EMP Data Aggregator : Can be done along with the bulk export functionality (#5).
* **Have a****single stack** and be able to search subscriptions ids in all realms through that. This will help in :
 * Discoverability : Sometimes, users are not aware which region a particular subscription/customer id belongs to. In that case, user needs to select and search in all the 3 realms for that id.
 * Cost Savings : Instead of maintaining 3 stacks, we now need only 1. Resulting in cost reduction.
* **Search all subscriptions for a customer**. Currently we need both customer and service provider id to search. With this feature, we can search just by customer id. To implement this feature, we need to start using MPE index, which is available for all subscriptions except no-billing. No-billing subscriptions will be available after backfill is complete.
* **Enhance Event Workflows Table** :
 * Add new fields - Jarvis link, AAA application id of caller
 * Paginate the SEHS/LAO workflows
 * Merge MASLAO and SEHS workflows into single line (based on eventID de-dupe).
 * Log all the side effects in full details in LW (AI On LW Team) and then show them as part of workflows (SUM, SUBEN, EmailLink, TimerID etc.)
* **Bulk export using custom query as input**. This will take a custom DCQS query and an input file as input. The query will run against all the inputs provided and input file. [💬](#comment-11)Result will be uploaded to S3. This can be used by clients to analyze impacted subscriptions after a COE or fetch more details about subscription without engaging Subs Team engineers. Will need to add access restrictions and also limit the calls.
* [💬](#comment-12)[💬](#comment-13)**Compare subscription snapshot**. This feature will allow the user to compare what changed between multiple subscription events. This can be implemented by crawling the HERD/Orca page to get Subscription Event Message and compare them (using text-compare).
* Add natural language **AI generated summary** of subscription to summarize past and current state of subscriptions in an easily understandable format.
* **Subscriptions ChatBot**. Users can ask questions related to subscriptions like - “Analyze this subscription for fraud”, “How many times was this subscription cancelled?” etc.
* [💬](#comment-14)[💬](#comment-15)**Timeline view of Subscription**. The timeline view will show periods, key events in single graph.
* [💬](#comment-16)[💬](#comment-17)**Consolidated Period View**. Show one single entry for period and represent Billing period inside Contract.
* **Show Field Information. **Add ability to hover over subscription domain fields like "Start date" and "Next Billing Date", or "CancelReason" and get hover box with info about that field. We can either take information from existing documentation of use AI to generate static data based on subs knowledge base or existing docs. Would help reduce some client sims with questions. Also, Have (i) button beside key fields. (cancel reason, problem code, state Tx reason). And provide more information.
* **Show Json View. **Add an option to show DCQS response containing all the fields in JSON format. Also, currently not all the fields are shown on SubsHub UI. Add those as well.
* [💬](#comment-18)[💬](#comment-19)**Show Subscription Plan name**. Query ASIN metadata - And show the text of the Subscription Product. Something that can help to identify Subscriptions. (f.e. Knowing it is Prime Student Plan, HBO Plan, Which AppStore Subscription)
* **Add capability to Query Last Updated Subscriptions** from Subs Event workflow Table. Filter criteria could be - Date Range (optional), ServiceProvider (Optional), EventType (Optional) (f.e. Pause, cancel etc.). So we can query - Last 10 updated Subs for Prime US, Last 20 paused Subs., Last 20 paused subs for Prime US etc. This will be helpful in checking newly launched features.
* **Restrict Access to SubsHub** based upon a manager approved ldap group.
### Non-Functional Requirements
* SubsHub will be a Full-CD NAWS service. All deployments to devo/prod stages will done via pipelines and all AWS resources will be bootstrapped and managed via CDK.
* For testing and quality control, pipeline would have end-to-end tests.
* SubHub application will connect to all the downstreams using CloudAuth.
## Scope
### **[💬](#comment-20)What This Design Addresses:**
1. **Data Visualization**: A user-friendly interface to view subscription details including summary, status history, plan history, period history, transactions, event workflows, problems, beneficiaries, annotations, and tags. Also, display service provider and plan details.
​
2. **Search Capabilities**: Functionality to search for subscriptions by Subscription ID or by a combination of customer and service provider ID.
3. **Integration Architecture**: Connections to multiple internal services (DCQS, SEHS, SRS etc.) to aggregate subscription data.
[💬](#comment-21)4. **Technical Implementation**: Detailed design for a single application combining Spring Boot backend with React frontend, built using Brazil and deployed on NAWS.
​
### [💬](#comment-22)**What Is Not Addressed:**
1. **Data Modification**: The design focuses on displaying subscription information but does not include capabilities for performing writes. We plan to migrate all the write functionality to Digital Central.
[💬](#comment-23)2. **Advanced Analytics**: While the design includes basic data visualization, it does not address advanced analytics or reporting features beyond what was specified in the requirements.
3. **Notification System**: There is no design for proactive notifications or alerts about subscription changes or issues.
4. **Historical Data Analysis**: While the design shows historical data, it doesn't include tools for trend analysis or forecasting.
​
[💬](#comment-24)5. **Subscription Workflow Redrives** : How and where the subscriptions workflow redrives need to be supported is not part of this design. This will be taken up separately.
​
### [💬](#comment-25)Overview of solution
[image: image.png][source [internal link removed: plantuml.corp]]
[image: image.png]#### **Key Components**
1. [💬](#comment-27)**Unified Application**
• Single application combining [💬](#comment-28)Spring Boot backend with React frontend
• Built using Brazil build system
• Deploy to NAWS (ECS Fargate).
2. **Data Integration Layer**
• Integrates with DCQS for subscription data
• Connects to SEHS for event workflow information
• Retrieves service provider details from SRS
​
3. **AI Summary Generation and ChatBot integration**
• Integrates with Amazon Q API.
• Generates natural language summaries of subscription data
• Users can interact with ChatBot for getting information about the subscription.
4. **User Interface**
• Clean, functional design with light/dark mode support
• Tabbed interface for organizing different categories of information
• Paginated views for data-heavy sections like Event Workflows.
• Will use Cloudscape Design Library giving a professional, familiar look and feel that aligns with other AWS tools.
### Intended audience and required reviewers
* Subscriptions Team
## [💬](#comment-29)Architectural and component-level design
The Subscriptions Hub follows a layered architecture pattern within a single application deployment model, optimized for internal dashboard use cases:
[image: image.png][source [internal link removed: plantuml.corp]]
#### **Architectural Layers**
**1. [💬](#comment-31)Presentation Layer**
• React Frontend: Embedded within the Spring Boot application
• Component Architecture: Modular UI components for reusability
• State Management: React Context API for global state
• Routing: React Router for navigation between views
• Theme System: CSS variables for light/dark mode implementation
**2. API Layer**
• REST Controllers: Spring MVC controllers exposing RESTful endpoints
• Request Validation: Input validation and sanitization
• Response Formatting: Consistent JSON response structure
• Error Handling: Global exception handling with appropriate HTTP status codes
**3. Service Layer**
• Business Logic: Core application logic separated from controllers
• Subscription Details Service: Handles subscription data retrieval and transformation
• AmazonQ Service: Manages generation of AI-powered summaries and chatbot integration.
• Service Provider Service: Handles service provider data operations
**4. Integration Layer**
• Service Clients: Dedicated clients for each external service
• Circuit Breakers: Resilience patterns to handle service failures
• [💬](#comment-32)Retry Logic: Automatic retry for transient failures
• Response Mapping: Conversion between external service models and internal DTOs
**5. External Services**
• DCQS: Primary source for subscription data
• SEHS: Source for workflow information
• SRS: Source for service provider details
• Amazon Q API: Service for generating natural language summaries and chatbot responses.
#### [💬](#comment-33)UI
For UI, we will be using Meridian UI [internal link removed: meridian] (Amazon-internal UI Framework that provides pre-styled React components) due to following reasons:
​
[💬](#comment-34)1. **Recommended by Digital Central for consistent UI experience**: Since SubsHub will be integrated with Digital Central, we would go with DC Team’s recommendation to use Meridian UI for unified user experience. References :
* Why Meridian is being adopted across DA [Quip doc cCauAbWjmcGl]
* Digital Central: Tenant Onboarding Guide [Quip doc A9jmA0XTFQty]
2. **Comprehensive component library**: It includes all the components needed for SubsHub dashboard:
• Tables for displaying subscription lists
• Tabs for organizing subscription details
• Form components for search functionality
• Cards for displaying summary information
• Expandable sections for detailed information
3. **React integration**: Since frontend is already using React, Meridian’s React components will integrate seamlessly.
​
We also considered using CloudScape Design Library for AWS React UI Components [internal link removed: refresh.polaris] (similar look and feel of the AWS console), but decided to use Meridian UI as per DC Team’s recommendation.
​
#### Mockups \(Subscription Details Page\) 
NOTE : These following mockups use Cloudscape. Need to update to use Meridian UI but layout would be similar.
Sample project using meridian : [internal link removed: firefly.meridian]
​
Suggestion : Instead of Tabs, we can use use collapsable panels for Summary, Status History, Plan History etc for ease of comparison between different sections. Mockup depicted in Meridian UI section below.
​
**Summary Tab \(Light Mode\)**
[image: image.png]​
**Status History Tab \(Dark Mode\)**
[image: image.png]​
**Period History Tab \(Light Mode\)**
[image: image.png]Other tabs will hold all the information present in corresponding sections in current SubsHub Portal. Full UI experience can be checked by setting up this project [package SubsHubDesign, file ui-mockups/subscription-details].
​
Meridian UI Project : [package SubsHubDesign, file ui-mockups/meridian-subscription-details]
[image: image.png]​
### Hosting and Hardware Costs 
Since we are planning to maintain a single stack (only NA, instead of maintaining separate stacks per regions), which will show subscription details for subscriptions in all the regions, it will lead to cost savings.
​
We will be using ECS Fargate to host the service as it offers several advantages:
• No server management required
• Pay only for the resources you use
• Automatic scaling based on demand
• Simplified operations
​
**Compute Resources**
• 2 Fargate tasks for high availability (0.5 vCPU, 1GB RAM each)
• Cost per task: ~$0.02/hour
• Monthly cost: ~$15 per task = $30 total
​
**Storage**
• ECR Repository : Storage for container images
• Cost: ~$5/month (for storage and data transfer)
​
**Network Resources**
• Tardigrade Load Balancer : Amazon's internal load balancer service
• Cost: Internal chargeback model, typically lower than ALB
• Estimated cost: ~$10/month (based on typical internal service rates)
**Monitoring and Logging**
• CloudWatch : Metrics, logs, and alarms
• Cost: ~$15/month
**Total Monthly Cost Estimate**
||
||
||
||
||
|Resource|Monthly|​|​|
|ECS Fargate Tasks (2)|$30|​|​|
|ECR Repository|$5|​|​|
|Tardigrade Load Balancer|$10|​|​|
|CloudWatch|$15|​|​|
|**Total**|$60|​|​|

[💬](#comment-36)**Cost Comparison if we use EC2**
|Approach|Monthly Cost|Savings|​|
|---|---|---|---|
|EC2 (4 x m6i.large)|$565|-|​|
|ECS Fargate|$60|$505 (89%)|​|

**Cost Comparison if we use API Gateway + Lambda**
​
Considering avg requests/min = 34 ([short link removed])
|Resource|Cost Calculation|Monthly Cost|
|---|---|---|
|Lambda Execution|34 req/min × 60 min × 24 hr × 30 days × 0.5s × $0.0000166667/GB-s|$24.48|
|API Gateway|34 req/min × 60 min × 24 hr × 30 days × $3.50/million requests|$5.14|
|Lambda Provisioned Concurrency (2 instances)|2 instances × 1GB × 730 hours × $0.0000041667/GB-s|$18.25|
|CloudWatch|​|$15|
|Total|​|$62.87|
|Total (without Provisioned Concurrency)|​|$44.62|

The cost for AWS Lambda is actually more than ECS Fargate if we plan to use provisioned concurrency (which is used for avoiding the cold start). However, if we are ok with occasional cold starts (since its an internal dashboard), then Lambda would be cheaper than ECS.
## Operational and QA considerations
### Metrics, diagnostics, and business reporting
#### Performance Metrics
* **Page Load Time**: < 2 seconds for initial load
* **Search Latency**: < 1 second for 95% of searches
* **AI Summary Generation**: < 3 seconds for generation
#### Operational Metrics
* **System Availability**: > 99.9% uptime
* **Error Rate**: < 0.1% of requests resulting in 5xx errors
* **Deployment Success Rate**: > 99% successful deployments
### [💬](#comment-37)Alarms
1. **Service Availability Alarm**
• Monitor HTTP 5xx error rates
• Trigger when error rate exceeds 1% over 5 minutes
• Severity: 3
2. **JVM Memory Usage Alarm**
• Monitor heap usage percentage
• Trigger when usage exceeds 85% for 10 minutes
• Severity: 3
3. **External Service Integration Alarms**
• Monitor error rates for DCQS, SEHS, MASLAO, and SRS integrations
• Trigger when failure rate exceeds 5% over 5 minutes
• Severity: 3
4. **Search Functionality Alarm**
• Monitor search operation failures
• Trigger when failure rate exceeds 2% over 5 minutes
• Severity: 3
5. **Subscription Detail Loading Alarm**
• Monitor failures in loading subscription details
• Trigger when failure rate exceeds 2% over 5 minutes
• Severity: 3
​
6. **CPU Utilization Alarm**
• Trigger when CPU utilization exceeds 80% for 15 minutes
• Severity: 3
7. **Disk Space Alarm**
• Trigger when free disk space falls below 20%
• Severity: 3
### _ Maintenance_
_Sev 3+ level support to be provided by Subs-CR Team as it is an internal dashboard._
​
## _Development plan_
### _[💬](#comment-38)Story Breakdown_
The implementation will follow a phased approach:
|S. No.|Task|Comments|
|---|---|---|
|Phase 1: Core Functionality|​|​|
|1|Project setup - brazil package with React frontend and Spring Boot backend|This is part of intern project. Timelines being tracked here - [Quip doc gC6nAG7tOmdb: Project Proposal Timeline]|
|2|Create UI for search, subscription details page|​|
|3|Establish integration with DCQS to fetch subscription details|​|
|4|Populate subscription details on the UI|​|
|5|Establish integration with SRS to fetch service provider list and details|​|
|6|Create and populate UI for service provider list and details page|​|
|7|Establish integration with SEHS to fetch event workflows|​|
|8|Create and populate UI for service provider details page. Also, add pagination support for workflows|​|
|Phase 2: NAWS Deployment|​|​|
|9|Infrastructure as a Code Setup (Setup CDK, networking configuration etc.).|​|
|10|Setup CI/CD Pipeline|​|
|11|Service Deployment. Also, verify integration with downstreams|​|
|12|Set up CloudWatch logggins and Alarms.|​|
|Phase 3: AI Integration|​|​|
|13|Integrate with Amazon Q API|​|
|14|Implement subscription summary generation|​|
|15|Build chatbot functionality|​|
|Phase 4: Advanced Features|​|​|
|16|Implement bulk export functionality|Bulk export using custom query as input. Will need to add access restrictions and also limit the calls. We can upload the result in public S3 bucket.|
|17|Implement search subscription by only customer id|Prerequisite : MPE index is enabled|
|18|Implement Subscription snapshot comparision|We need to crawl the HERD/Orca page to get Subscription Event Message and compare them (using text-compare)|
|​|​|​|

### _Launch / Dial-up_
Since this is a complete revamp with separate deployment, no direct migration is needed. However, the following strategy will be used to transition users:
* Initially deploy in parallel with existing system.
* Validate functionality with a pilot user group (possibly internal subscriptions teams).
* Gradually shift traffic to the new system.
* Maintain backward compatibility for URLs where possible.
* Provide user guides and documentation for the transition.
​
## Alternate designs considered
### 1. Hosting Platform
Using Harmony (hosted platform for internal tools with step-by-step docs and a CLI): [internal link removed: console.harmony]
#### Pros :
1. **Integration Capabilities**: Harmony provides built-in integration capabilities that would simplify connecting to DCQS, SEHS, and SRS services, which are core requirements for your application.
​
2. **Frontend Support**: Harmony supports React applications, allowing to implement the UI design we've discussed, including the tabbed interface and AI summary display.
​
3. **Authentication**: Harmony handles authentication out of the box, which simplifies access control for your internal dashboard.
​
4. **Deployment Simplicity**: Deploying to NAWS becomes much simpler with Harmony as it abstracts away much of the infrastructure configuration we discussed earlier.
​
#### Cons / Why NAWS\(without Harmony\) is a Better Fit
NAWS is a more appropriate choice for the SubsHub Revamp given your requirements for complex data processing and Amazon Q API integration. NAWS provides:
* More direct control over infrastructure
* Better support for custom integrations with services like Amazon Q API
* Full access to AWS services that may be needed for complex data processing
* Fine-grained control over application scaling and resource allocation
​
### 2. Technology Stack Options
#### Backend Options
##### Option A: Spring Boot with Java
##### **Pros:**
* Strong ecosystem and library support
* Good performance characteristics
* Mature framework with established patterns
* Excellent integration capabilities with Amazon internal services
* Many Amazon teams are familiar with Spring Boot
**Cons:**
* Relatively verbose compared to some modern frameworks
* Can be heavier than needed for simpler applications
##### Option B: Node.js with Express
##### **Pros:**
* Lightweight and fast development
* JavaScript across the full stack
* Good for I/O bound applications like dashboards
* Easy integration with modern frontend frameworks
**Cons:**
* May need to wrap some Amazon Java SDK calls
* Potentially less familiar to some Amazon teams
##### Option C: AWS Lambda with API Gateway
##### **Pros:**
* Serverless architecture with minimal operational overhead
* Pay-per-use cost model
* Automatic scaling
* Fits well with read-heavy, bursty traffic patterns
**Cons:**
* [💬](#comment-39)Cold starts could impact user experience
* [💬](#comment-40)More complex local development
* Connection pooling challenges with downstream services
##### Option D: Coral
##### **Pros:**
* Amazon's internal service framework, making it the standard choice for many Amazon services and ensuring alignment with company practices.
* Excels at RPC and REST service communication, with built-in support for Amazon's internal service discovery and authentication.
* Designed to work seamlessly with other Amazon internal systems and monitoring tools.
* Follows Amazon's internal security standards and practices by default.
**Cons:**
* For a straightforward internal dashboard like Subscriptions Hub, Coral may introduce unnecessary complexity and overhead.
* Spring Boot has more streamlined support for serving static content and integrating with frontend frameworks like React.
#### Frontend Options
##### Option A: React.js with TypeScript
##### **Pros:**
* Strong type safety with TypeScript
* Component-based architecture ideal for dashboard UI
* Large ecosystem and community support
* Better long-term maintainability
**Cons:**
* Steeper learning curve compared to simpler frameworks
* Requires additional tools for state management in complex applications
##### Option B: Vue.js
##### **Pros:**
* Gentler learning curve
* Good documentation
* Lighter weight than React for simpler applications
* Built-in reactivity system
**Cons:**
* Smaller ecosystem compared to React
* Less adoption within Amazon
##### Option C: Next.js \(React-based\)
##### **Pros:**
* Built-in routing and performance optimizations
* Server-side rendering capabilities if needed
* Simplified build configuration
* Good developer experience
**Cons:**
* Some features might be overkill for an internal tool
* Adds complexity compared to pure React
#### Why Chose SpringBoot with React?
* Backend: Spring Boot with Java (Option A) for its maturity and integration capabilities
* Frontend: React with TypeScript (Option A) for its component model and maintainability
## Relevant Links
* Project Plan : [package SubsHubDesign]
---
​
**MOM - Internal Subs-CR Team Review \(6/3\)**
* In the requirements section, add requirements from Clients.
* Analyze whether the Prod stack should be in corp or prod fabric. If its corp, we would not need globalized vip.
* Add UI mockups depicting layout for subscriptions information.
* Check if we should use ECS fargate instead of EC2.
* Evaluate SpringBoot vs Coral.
* Since we are using single stack, add details about how all the dependencies will be called once realm for that particular subscription is identified.
**Comments from Jason \(6/6\)**
* Should we have a single page view rather than tabs to be able to quickly refer subscription fields.
* Consider using AWS lambda as usage is less and its an operational tool.
* In the event workflows table, add jarvis link, AAA application id of caller.
* In the plan information section, we can show the name (Eg: HBO etc.) by fetching information through ASIN (as shown in YMS currently).
* New feature suggestion : Add capability to analyze subscription operations (filter by operation name or caller). Eg: User should be able to see recently paused Prime subscriptions. This can help in quickly checking the impact after a feature launch.
* Think of ChatBot as a Gen AI Subscriptions Assistant.
**MOM - DAT Review \(6/9\) **
* Need to add more details around what were the issues with old SubsHub (tech and functional challenges) and why the Revamp is needed.
* Add more details around functional requirements. Why it is needed? What will it solve?
* Need to explore Digital Central UX design. Since SubHub would be federated through DC, the look and feel should be similar to DC. Check recommendations from DC Team.
* Need to add more details around ECS vs Lambda comparison (cost breakdown etc.). Harmony uses Lambda. Explore that as well.
* We do need workflow redrive functionality and it does not make sense to add that to DC. We need to figure out what redrives need to be supported and How. This is not in scope of this design and will be taken up separately.
* Check if we can use API Gateway instead of Tardigrade Load Balancer.
* Rather than just thinking in terms of UI, SubsHub APIs (which give aggregated data) should also be exposed so that the data can further be consumed by other tools (MCP Server etc.)


## Comments

### Comment Thread 1 {#comment-1}

> Subscription Hub Revamp Design

Prafulla Gupta: Please make sure to follow UX design and recommendation of Digital central.

Shikha Walia: DC Team suggests Meridian UI. Exploring that.

### Comment Thread 2 {#comment-2}

> 3. Limited Search Capabilities: The current system requires both customer ID and service provider ID to search for subscriptions, which limits usability. The revamp plans to enable searching "all subscriptions for a customer"

Jason D'Mello: And many other advanced search criteria => Last 10 paused subs for Prime MX. Last 10 IAP Signup for PV etc.

James Chen: would advanced search better integrate as part of AI chat bot ?

Jason D'Mello: It should be both a search functionality and that search itself should be embedded into chat bot.

Shikha Walia: For now, we are only thinking of exposing the search filters - subs id, customer id, state, service provider. Can also integrate it with chatbot.

### Comment Thread 3 {#comment-3}

> 4. Limited Workflow Visibility: The current system only shows the top 50 workflows, limiting visibility into subscription events. The revamp plans to "paginate the SEHS/LAO workflows" for better data access.

Jason D'Mello: We should be able to also add more debugging capability 

1. AAAIds 2. Jarvis Links 3. IAP Links 4. Catalogue links. (query respective catalogue to know what the actual product name is)

Shikha Walia: Yes, added that in the requirement section

### Comment Thread 4 {#comment-4}

> 7. User Experience Limitations: The revamp includes plans for a more modern UI with Meridian components (which is suggested by Digital Console Team) and light/dark mode support.

Jason D'Mello: Frame it as "Consistent UX"

### Comment Thread 5 {#comment-5}

> Email Management : Can be moved to Digital Central as it’s write.

Jason D'Mello: This is not parity. It will be moved to new UX.

### Comment Thread 6 {#comment-6}

> Email Management : Can be moved to Digital Central as it’s write.

Jason D'Mello: This is not parity. It will be moved to new UX.

### Comment Thread 7 {#comment-7}

> SUBEN Dashboard : Will deprecate as it is not used.

Jason D'Mello: What it this ?

Shikha Walia: [internal link removed: subscriptions-na-beta.integ] - could be used to monitor suben validation failures. checked with LX Team, they are not using it.

James Chen: a separate page to view the details of a SUBEN that sent in SEHS workflow

### Comment Thread 8 {#comment-8}

> SUBEN Dashboard : Will deprecate as it is not used.

Jason D'Mello: What it this ?

Shikha Walia: [internal link removed: subscriptions-na-beta.integ] - could be used to monitor suben validation failures. checked with LX Team, they are not using it.

James Chen: a separate page to view the details of a SUBEN that sent in SEHS workflow

### Comment Thread 9 {#comment-9}

> Redrive Stuck workflows : Doesn’t make sense to move to DC. Design for this to be taken up separately.

Jason D'Mello: For now keep it in Old Subs Hub. We need to better design this stuck workflows ops tool. Ideally we dont want to expose any of internal workflow impl to clients.
👍 1

### Comment Thread 10 {#comment-10}

> Redrive Stuck workflows : Doesn’t make sense to move to DC. Design for this to be taken up separately.

Jason D'Mello: For now keep it in Old Subs Hub. We need to better design this stuck workflows ops tool. Ideally we dont want to expose any of internal workflow impl to clients.
👍 1

### Comment Thread 11 {#comment-11}

> Result will be uploaded to S3.

Jason D'Mello: Should be client provided S3 bucket. OR SNS topics.

### Comment Thread 12 {#comment-12}

> Compare subscription snapshot. This feature will allow the user to compare what changed between multiple subscription events. This can be implemented by crawling the HERD/Orca page to get Subscription Event Message and compare them (using text-compare).

Jason D'Mello: Why don't just log and show SUM ?

Shikha Walia: In the workflow table?

### Comment Thread 13 {#comment-13}

> Compare subscription snapshot. This feature will allow the user to compare what changed between multiple subscription events. This can be implemented by crawling the HERD/Orca page to get Subscription Event Message and compare them (using text-compare).

Jason D'Mello: Why don't just log and show SUM ?

Shikha Walia: In the workflow table?

### Comment Thread 14 {#comment-14}

> Timeline view of Subscription. The timeline view will show periods, key events in single graph.

Jason D'Mello: In simplified way

### Comment Thread 15 {#comment-15}

> Timeline view of Subscription. The timeline view will show periods, key events in single graph.

Jason D'Mello: In simplified way

### Comment Thread 16 {#comment-16}

> Consolidated Period View. Show one single entry for period and represent Billing period inside Contract.

Jason D'Mello: Better UX. Show plans linked to status. Show contract period linked to plans. Show billing periods linked to contract periods. Just showing that relationship it helpful, instead of asking customers to figure it out.

The UX for this needs deeper dive. Some gen AI help would be better.

### Comment Thread 17 {#comment-17}

> Consolidated Period View. Show one single entry for period and represent Billing period inside Contract.

Jason D'Mello: Better UX. Show plans linked to status. Show contract period linked to plans. Show billing periods linked to contract periods. Just showing that relationship it helpful, instead of asking customers to figure it out.

The UX for this needs deeper dive. Some gen AI help would be better.

### Comment Thread 18 {#comment-18}

> Show Subscription Plan name. Query ASIN metadata - And show the text of the Subscription Product. Something that can help to identify Subscriptions. (f.e. Knowing it is Prime Student Plan, HBO Plan, Which AppStore Subscription)

Jason D'Mello: Just query client catalogue for this. OR just fetch it at runtime and show it.

### Comment Thread 19 {#comment-19}

> Show Subscription Plan name. Query ASIN metadata - And show the text of the Subscription Product. Something that can help to identify Subscriptions. (f.e. Knowing it is Prime Student Plan, HBO Plan, Which AppStore Subscription)

Jason D'Mello: Just query client catalogue for this. OR just fetch it at runtime and show it.

### Comment Thread 20 {#comment-20}

> What This Design Addresses:

Shiva Varshovi: I think every item listed here has a large scope and can be addressed in different reviews. For example the data visualization part should go through mock design and meetings with stockholders to cover all the scenarios. So are we just addressing the very high level concerns in this doc?

### Comment Thread 21 {#comment-21}

> 4. Technical Implementation: Detailed design for a single application combining Spring Boot backend with React frontend, built using Brazil and deployed on NAWS.

Jason D'Mello: Why react ? What are we using react functionality for ? 

Consider an alternative: Just Plain HTML5 + CSS and a Template Engine (like Thyme leaf). We get a JSON from DCQS and pass it to template engine to build HTML. 

We can quickly build HTML with any AI agent for cool UX by just providing them graphQL Schema.

OR Check with DC what their recommended UX is. See if that is sufficient for SubsHub. If yes, we can align. 

If DC guidelines needs improvement (given that it is fairly new) we should work with them to update it, and then align.

Shikha Walia: DC recommends to use Meridian on framework of your choice to have consistent look and feel. So, we should use that. Working on the POC and mockups and will share once ready.

### Comment Thread 22 {#comment-22}

> What Is Not Addressed:

Jason D'Mello: DOXPlorer continue to exists ? 

EC Data to have it's own Portal ?

Shikha Walia: We can link to Doxplorer and EC Data

Also, redrive is not in scope of this doc

### Comment Thread 23 {#comment-23}

> 2. Advanced Analytics: While the design includes basic data visualization, it does not address advanced analytics or reporting features beyond what was specified in the requirements.

Jason D'Mello: Aggregated / Business analytics is out of scope. (That should be with MIDAS team). 

But we should do everything per customer / subscription level.

Nilam Bari: May be we can link to Stargate AI tool that BI team demoed recently.

### Comment Thread 24 {#comment-24}

> 5. Subscription Workflow Redrives : How and where the subscriptions workflow redrives need to be supported is not part of this design. This will be taken up separately.

Jason D'Mello: Let see if we need another UX for mass workflow redrive. SubsHub is per SubscriptionID. And not per ServiceProviderID.

Ideally, i would like not to be in situation to ask clients to do workflow redrive. Avoid the problem instead of solving it.

### Comment Thread 25 {#comment-25}

> Overview of solution

Shikha Walia: BundlesHub is on deprecation path as there will be no launch on the old bundles stack (which BundlesHub uses).

Prafulla Gupta: We should have AI chat bot/conversational UI for accessing the subscription data along with web browser. Also give some thoughts around integration points for other upstream/downstream data sources such as EMP, ordering etc.

Also as thought exercise can we evaluate '[AWS docs: what-is-appsync]'

### Comment Thread 26 {#comment-26}

> 

Jason D'Mello: The traffic to SubsHub is sporadic. So why do we need continuously up compute ? Why can't we have Lambda instead ?
👍 3

Shikha Walia: With the traffic we have, there is not much of a cost difference between AWS lambda vs ECS. I can add more details on the cost breakdown in this document. So, we can use ECS since it won't have the cold start latency.

Misbah Pathan: Cold start latency usually affects real-time and latency-sensitive operations, adding up to 1–3 seconds (depending on runtime, VPC config, etc.) of delay if the function has not been invoked for some time. Would this use case be a bottleneck because of that?

Prafulla Gupta: why not use API GW ?

Kedar Kulkarni: Lambda cold start issue has multiple fixes like snapStart, using provisioned capacity. Cold start should not be a concern here

### Comment Thread 27 {#comment-27}

> Unified Application

Shiva Varshovi: For the front-end have you looked at what Harmony offers? We were using it in my previous team for various benefits. In summary it allows to build and maintain our own hosting infrastructure for the frontend. Common maintenance concerns (e.g. policy engine violations) would be managed for us.Frontend metrics with Kibana dashboards in Harmony App Dashboards ([internal link removed: console.harmony]). Harmony provides a ready-made dashboard, but also allows app owners to customize their own dashboards in Kibana using the metrics/logs that Harmony stores in their hosted ES domains.

Shikha Walia: I explored Harmony. More details are added in the "alternate designs considered" section. Ruled it out mostly to have more flexibility.

### Comment Thread 28 {#comment-28}

> Spring Boot backend

Shikha Walia: For UI application, I believe spring boot is better suited. Coral is more useful when applications need to expose its own APIs for other services to consume.

Shiva Varshovi: Why not separating frontend and backend code? By separating frontend from backend we have a better separation of concerns
👍 2

Misbah Pathan: for backend, why not API-gateway + lambda?
👍 1

can we have pros/cons listed for each one?

Shikha Walia: It's in the "Alternate designs considered" section.

### Comment Thread 29 {#comment-29}

> Architectural and component-level design

James Chen: Worth to mention how single stack can be used to retrieve multiple regions data, especially , how would the plan details/suben/SUM diff that require a new redirect work

### Comment Thread 30 {#comment-30}

> 

Kedar Kulkarni: Is the the same for Devo as well, that makes about 6 parallel calls, is that right ?

### Comment Thread 31 {#comment-31}

> Presentation Layer

James Chen: we also want to have basic validation here, like length check , and no special character etc

### Comment Thread 32 {#comment-32}

> Retry Logic: Automatic retry for transient failures

James Chen: do we need retry ?

### Comment Thread 33 {#comment-33}

> UI

James Chen: what part is regionalized , and what part is globalized, those needs to be mentioned. For example, list of SPID can have regionalized tab, but search CID or SubsID is globalized

### Comment Thread 34 {#comment-34}

> 1. Recommended by Digital Central for consistent UI experience: Since SubsHub will be integrated with Digital Central, we would go with DC Team’s recommendation to use Meridian UI for unified user experience. References :

Jason D'Mello: AWS Console is mainly an Admin Console. Whereas, Subs UI is a Dashboard. Can we get UI that is more tuned to Dashboard use case ? (From AWS UI or otherwise)

### Comment Thread 35 {#comment-35}

> 

Jason D'Mello: I am unsure, if split screens are useful for faster debugging. We should put a tenet on number of clicks one need to do to gather information. It should be minimal.

Anna Eilertsen: This could be incorrect. Should we have a disclaimer? What kind of mechanism will there be to report possibly incorrect info?

### Comment Thread 36 {#comment-36}

> Cost Comparison if we use EC2

Kedar Kulkarni: Could we have cost comparison for lambda too

### Comment Thread 37 {#comment-37}

> Alarms

Shikha Walia: These can be low Sev

### Comment Thread 38 {#comment-38}

> Story Breakdown

Jiazhi Chen: nit: maybe give estimates on each task's effort in days?

### Comment Thread 39 {#comment-39}

> Cold starts could impact user experience

Misbah Pathan: Is it latency-sensitive or real-time application? Usually, its 1-3secs with Java. For internal apps shouldn't be a problem.

Kedar Kulkarni: [AWS docs: snapstart]

### Comment Thread 40 {#comment-40}

> More complex local development

Misbah Pathan: It would provide good Native integration for future - DynamoDB, S3, SQS, EventBridge, and more. Easily extensible.

Kedar Kulkarni: [internal link removed: docs.hub] 

[internal link removed: docs.hub] 

might be helpful to address this concern


### Other Comments

> Thread 1

Shikha Walia: Yes, we will redirect the old url to the new one once the new SubsHub is ready

Jiazhi Chen: 👍

Shiva Varshovi: If we want to keep parity then we should also support the write operations

Jason D'Mello: Technically - We can use the same URL, we dont even need to re-direct.

---

> Thread 2

James Chen: can we use Fargate ? EC2 , we need to maintain it

---

> Thread 3

Shikha Walia: Need to check : if we need to use globalized vip if we setup in prod fabric. Also, compare setting up prod stack in crop vs prod fabric

Jason D'Mello: Highlight what the problem is - 1) N stacks to YY$ IMR 2) Discoverability. 

In solution we should highlight, if we are building anything (like Global Index) for facilitating single stack query.

---

> Thread 4

Shiva Varshovi: Can you clarify this plz

Jason D'Mello: +1 What is the problem with current tool. Why it is hard to maintain. Is it just tech issue or architecture issue ?

f.e. tech issue => Old Java, Angular, 

Architecture issue => Multiple Layers, Mapping, Complex functionality that is not needed (f.e. form submission, AJAX etc.)

Shikha Walia: Old Stack (Angular), deployed on MAWS, multi-region deployment (can only search for subscription in that region).

---

> Thread 5

Shiva Varshovi: So we want to offer redrive/self-serve tools or email configurations. Are those going to DC as well?

Jason D'Mello: All self serve for onboarding should be with DC. I want to know the redrive tools here. IMO with tightening of contract, we shouldn't need re-drive tools.

But it is important distinction to have - Do we want to host other tools apart from just read presentation layer on the new Subs Hub.

---

> Thread 6

Misbah Pathan: What are the limitations and challenges with the existing SubsHub application?

Shikha Walia: It's on an old tech stack (Angular, MAWS etc.)

---

> Thread 7

Jason D'Mello: It's primary purpose is to serve as Operational tooling for Subscriptions. There are other UIs which also vend Subs information such as YMS, CSCentral etc. with different purpose.

---

> Thread 8

Lei Zhang: Is this covered in the project? As we still need the feature to clients.

Jason D'Mello: +1. I am assuming this is being moved to DC. So not needed.

---

> Thread 9

Nilam Bari: It would be good to add limitations section so we know why we need a revamp

---

> Thread 10

Nilam Bari: Does DC also allow redrive tools?

---

> Thread 11

Jason D'Mello: What is this ?

---

> Thread 12

Nilam Bari: Jarvis will be super helpful.

---

> Thread 13

Nilam Bari: Current SubsHub shows IAP fields also. Please see that they are also maintained.

Anna Eilertsen: Can we add ability to hover over subscription domain fields like "Start date" and "Next Billing Date", or "CancelReason" and get hover box with info about that field? Should be simple to implement, either take from existing documentation of use AI to generate static data based on subs knowledge base or existing docs. Would help reduce some client sims with questions.

Shikha Walia: Sure.. we can add that. Would be helpful.

---

> Thread 14

Jason D'Mello: Should we do that ? Why not control it should just 1 manager controlled ldap group ?

---

> Thread 15

Anna Eilertsen: Can we also link to Jarvis search?

Jason D'Mello: My list 

1. Add a timeline view of Subscription. Something that show periods, key events in single graph. (Like how stock graphs shows key events)

2. AAA, Jarvis and other Ops Links.

3. Represent Billing period inside Contract.

4. Have (i) button beside key fields. (cancel reason, problem code, state Tx reason). And provide more information.

5. Show all Subs data. Currently we hide some. Maybe a (json view) type button would help.

6. Merge MASLAO and SEHS workflows into single line (based on eventID de-dupe).

7. Log all the side effects in full details in LW (AI On LW Team) and then show them as part of workflows (SUM, SUBEN, EmailLink, TimerID etc.)

8. Query ASIN metadata - And show the text of the Subscription Product. Something that can help to identify Subscriptions. (f.e. Knowing it is Prime Student Plan, HBO Plan, Which AppStore Subscription)

9. Query Last Updated Subscriptions from Subs Event workflow Table. Filter criteria could be 

1. Date Range (optional)

2. ServiceProvider (Optional)

3. EventType (Optional) (f.e. Pause, cancel etc.)

So we can query 

1. Last 10 updated Subs for Prime US 

2. Last 20 paused Subs.

3. Last 20 paused subs for Prime US.

10. [Minor] Not having to have drop down for domain/ realm. Just give single click hyperlink.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | gC6nAG7tOmdb |
| Quip doc | cCauAbWjmcGl |
| Quip doc | A9jmA0XTFQty |
| Package | SubsHubDesign |
