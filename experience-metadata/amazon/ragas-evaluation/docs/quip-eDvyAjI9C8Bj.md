# Digital Central Chatbot Tech Strategy

| Field | Value |
|---|---|
| Type | Quip document |
| ID | eDvyAjI9C8Bj |
| Project | RAGAS gate |
| Words | 5944 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Objective
- Problem Statement
- Chatbot QnA Use Cases and Personas
- Functional Requirements
- Non Functional Requirements
- Risks
- Solution Approach
  - 1. Data Ingestion and Processing
  - 2. Search Association and Retrieval
  - 3. Interface development and Integration
  - 4. Feedback Loop \(CSAT reuse\)
- Deep Dives
  - 1. Alternative to building custom solution
  - 2. Technology Choice for LLM
  - 3. Technology Choice for RAG Orchestrator Vector Store
  - 5. Data Ingestion Design
  - 6. Feedback Loop and User Facing APIs
  - 7.Security
- Execution Plan
  - P0 Scope
  - Design
  - Design
- Glossary
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}
  - Comment Thread 5 {#comment-5}
  - Comment Thread 6 {#comment-6}
  - Comment Thread 7 {#comment-7}
  - Comment Thread 8 {#comment-8}

## Content

## Objective 
This document outlines the high-level technical strategy and implementation plan for the Digital Central chatbot. We focus on critical decisions, technology choices, and essential components for chatbot delivery. The strategy addresses key dependencies on stakeholders and Digital Acceleration teams for data collection, and identifies specific use cases targeted for 2025. By providing a clear roadmap, we aim to guide the development and deployment of a chatbot solution aligned with Digital Central's S-team goals.
​
> This document is not a detailed technical high-level design. It serves as a strategic guide to inform subsequent phases of planning and development, including more detailed architectural and design documents. The decisions with respect to technology choices are two way door as of now to visualize the integrations and co-ordination of various components. Specifically AI design choices to power the chatbot is a one way door decision which needs to be revisited prior implementation to accommodate evolution in underlying technologies (for example, LLM model) and feasibility and cost effectiveness to implement and use the technology.---
## Problem Statement
Digital Acceleration (DA) provides products and services for business clients in the commerce space. DA serves the needs of client businesses across Amazon through the entire commerce lifecycle, from content ingestion through accounting solutions. DA tools help businesses create and streamline processes and tools to make commerce a seamless experience. With a steep learning curve and fragmented knowledge across multiple systems, business users and internal DA teams struggle to efficiently navigate documentation, understand tool interactions, and identify appropriate use cases. The proposed chatbot will serve as an intelligent assistant that provides near real time, context-aware documentation retrieval, personalized guidance, and standardized understanding of tool capabilities.
## Chatbot QnA Use Cases and Personas
[💬](#comment-1)**As a user new to DA, I should be able to query for .... **
​
* **_Definitional Responses_**: Provide clear, concise definitions for DA-specific terms and concepts.
 * _What is a D+P bundle?”_
* [💬](#comment-2)**_Informational Responses_**: Offer detailed information about processes, prerequisites, and DA SOPs.
 * _“What are the pre-requisites for launching a Digital product”_
* **_Recommendation Responses_**: Suggest tools or solutions based on specific use cases or requirements.
 * _“I have a Subscription billing and chargeback use-case for my product, do you recommend any tool that solves this use-case”_
* **_Resource Linking_**: Provide direct links to relevant tools or resources.
 * _“What is the link to SubsHub tool”_
* **_Contact Information Retrieval_**: Offer contact details or CTI information for specific teams.
 * _“What is the CTI information of team that manages tools for financial record keeping”_
**[💬](#comment-3)As an existing business user of DA, I should be able to query for ....**
​
* _**Process Guidance**_: Guide users through decision-making processes for various scenarios.
 * _“I am launching a new marketplace for X product, do I need a new GL”_
* _**Use Case Analysis**_: Analyze and provide insights on specific use cases or scenarios.
 * _“We've identified an Everest use-case where our marketing wants to experiment with sending notifications through Sonar to understand the impact and potential advantages before doing overall campaign migration.”_
* _**Timeline Estimations: **_Provide rough timelines for various DA processes or projects.
 * “I have a Prime Video product to be launched in CN marketplace, how long will it take?”
* Project Plan - timelines for specific milestones
CSAT
**As a DA team user, I should be able to perform and query .... \[Future\]**
​
* **_Document Summarization_**: Summarize lengthy documents like QBRs, MBRs, and other DA-restricted assets.
 * “_Summarize my QBR, MBR and other DA restricted assets”_
* _**Action-Oriented Responses: **_Trigger specific actions or processes within connected systems based on user requests. [P2]
 * _“I am able to trigger issue creation APIs for troubleshooting”_
* _**Access-Aware Responses**_: Tailor responses based on the user's role (new user, existing business user, DA team user) and access level.
---
## **Functional Requirements**
* [💬](#comment-4)Support a wide range of file formats, including .txt, .xlsx, .docx, .pdf, and .csv, allowing users to upload assets in various formats for analysis and retrieval.
* Have the ability to refresh its knowledge library in real-time/or at a defined cadence based on changes made to the assets within a specific library. This ensures that the information retrieved remains up-to-date and accurate.
* Be equipped with a reinforcement learning mechanism, to continuously improve the performance. [💬](#comment-5)User feedback will be collected and used to optimize the accuracy and efficiency over time.
* Provide a mechanism to seamlessly integrate its user interface with Digital Central and other websites offering a user-friendly and accessible experience.
* Reference the specific document and section from which the retrieved answer was derived ensuring transparency and traceability in the information provided.
domain specific KB
## ** Non Functional Requirements**
* Comply with Amazon's generative AI and open-source policies, ensuring ethical and legal usage of AI models and technologies.
* Prioritize data privacy and must maintain isolated systems to store the knowledge libraries. This ensures that sensitive information remains secure and accessible only to authorized users.
* Deliver high accuracy in document analysis and information retrieval, providing reliable and precise answers to user queries.
* Be designed for speed, quickly analysing and retrieving information from assets with minimal latency enhancing user productivity.
* Be frugal with resource utilization by optimizing its usage of AWS resources, minimizing cost spendings while delivering optimal performance.
---
## Risks
Builderhub does not recommend [internal link removed: docs.hub] development of new domain specific chatbots as of now.
​
> There’s concern about the proliferation of point solution chatbots across the company. Efforts are underway to develop unified chatbot solutions that will allow federated contributions at an enterprise level. As these unified solutions emerge, the aim is to encourage teams company-wide to integrate their chatbots into this centralized ecosystem. Meanwhile, we discourage building chatbots. Therefore, the GenAI Golden Path only focuses on the single-turn text generation use cases.​
With development of common tooling across Amazon for GenAI usecases there is no baked solution which can be leveraged for development of a domain specific chatbot and search recommended for use by SDO. This implies we would need to build the infrastructure and services from scratch and in future, if there is a recommended tool we might have to deprecate the built infrastructure. However, we could not find any documents or info if any common
---
## Solution Approach 
### 1. Data Ingestion and Processing
The first step is to identify the DA data and available data assets. The data sources need to be plugged into a pipeline to automate the data collection process. The list can [💬](#comment-6)include:
* [💬](#comment-7)Wikis and Quips - documentation, runbook, SOPs (_Callout: These documents should be accessible to internal Amazon employees as per data classification._)
* Ticket SIMs
* Logs
* Code repos
[💬](#comment-8)Next we clean the data and structure it to a common format which will help create a structured vector database of the data. The ingestion process will also encompass data acquisition, deduplication and indexing steps. Depending on the use case and database solutions employed, we may generate and store various knowledge representations, such as tokens, embeddings or knowledge graphs. The ingested data, along with any generated knowledge representations, will be stored in specialized databases like vector databases for efficient retrieval and search.
### 2. Search Association and Retrieval 
DA has diverse sources of unstructured data assets such as PDFs, quip documents, internal wikis, technical documents, internal websites, and knowledge bases. To create a foundation model capable of answering questions about this data, we have several options.
* Train a new foundation model using DA assets and other relevant data. - Not recommended as cost to train is significantly high (10+ million)
* Fine-tune an existing foundation model with data from DA assets.- Not ideal for QnA use cases as it requires training datasets for supervised learning.
* Employ in-context learning by passing a document to the model when asking a question. - Not recommended for multiple document querying. Works well for a set of assets. Internal tools like Cedric, Amazon Q can be used.
* Utilize a Retrieval Augmented Generation (RAG) approach. This methodology is particularly useful in scenarios where accuracy of information and depth of context are crucial. RAG can pull relevant data or facts before generating an answer, ensuring that the responses are not only linguistically correct but also factually accurate. - **Preferred**.
**High level LLM and RAG architecture.**
​
Technology choices for each component are discussed and recommended in Deep Dives section.
[image: Chatbot.png]​
### 3. Interface development and Integration
After ingesting and vectorizing DA documentation into a structured data store, we will develop a user-facing interface designed to handle text-based queries as Slack integration or a UI widget using QnAIntent of Amazon Lex which can be embedded in DC and any DA website. The interface will serve as a translation layer, transforming user queries into semantic searches against our vector database, generating contextually relevant responses, and delivering them seamlessly to the user. The architecture will be a stateless interaction model where user query is semantically encoded, matched against vector-embedded knowledge base and synthesized into a response. As a future scope, we can also accommodate multimodal query types, including image, voice, or hybrid input mechanisms.
### 4. Feedback Loop \(CSAT reuse\)
Feedback loop is essential for LLM based solution as it enables continuous improvement and adaptation to user needs. By collecting and analyzing user interactions and responses, we can enhance its accuracy, relevance, and overall performance over time. This mechanism allows the chatbot to refine its responses and better align with the diverse requirements of different user personas within the DA ecosystem. We can evolve on the mechanisms for feedback by starting with relevancy score and feedback forms to systematic analysis of results in history and applying reinforcement learning in later phases. -- survey and accuracy
---
## Deep Dives 
### 1. Alternative to building custom solution
ChatOPS [wiki: EThOS / Products / ChatOPS] is an AI-powered assistant designed for Amazon's operations teams, capable of answering questions about processes, best practices, and systems across operations. It leverages content from START, Policy2.0, and Amazon Wiki to provide information on various aspects of Customer Fulfillment, ATS, GTS, AMZL, Supply Chain, AMXL, R2L, and AGL/Fresh operations.
For DA use case, ChatOPS could be valuable in quickly accessing relevant information, summarizing documents, and answering complex questions related to your specific domains. However, it has content limitations where very technical assets (like software team runbooks or low-level designs) are not included in its knowledge base which is crucial for DA use-case. Also it is focussed on operations so we are not sure how the team will segregate DA related information.
​
SIM ticket for further discussions : [SIM IRIS-26670]
### 2. Technology Choice for LLM 
The selection of technology for RAG implementation is a critical one-way door decision because it fundamentally determines our entire chatbot architecture, from data ingestion strategies to user interface integration along with development effort.
* Amazon Q Business [AWS docs: what-is] (LLM + Orchestrator + KB) is a fully managed AI assistant that answers questions, generates content, and completes tasks using enterprise data. It integrates with Amazon Kendra, Amazon S3 and 40+ other applications to provide immediate and relevant information, streamlining tasks and problem-solving.
Although Q Business fits the DA chatbot use cases and would have the least effort to deliver in production we** do not recommend **the use of this solution as it is charged per user per month and would incur a significant cost (3k+ USD) per month considering the chatbot is generally available for Midway authenticated users. Following is the detailed cost breakdown as per 2024 pricing.
​
Estimating for 1000 monthly average users, assuming DA has 1000 documents with size of each document as 5 MB on average. Pricing reference : [internal link removed: aws]
User Subscriptions for 1000 users, we have two options:
 * Amazon Q Business Lite: $3 per user/month = $3,000 per month
 * Amazon Q Business Pro: $20 per user/month  = $20,000 per month
Index Pricing for 1000 documents of 3MB each.To determine the number of index units needed: 3 GB / 200 MB per unit = 15 units = $0.264 per hour * 15 units * 24 hours * 30 days = $2,851.20 per month
​
> No data point is available to refresh the indexing with diff or updates only so I have considered the price for indexing per hour for all documents. Also the indexing cost is ambiguous as frequency of indexing appears to be non-customizable. If we are able to customize the frequency of indexing and index only diff then the indexing price can be reduced significantly. \[To confirm from Q Business team\]​
Total Estimated Price:
With Amazon Q Business Lite: $3,000 (user subscriptions) + $2,851.20 (index) = $5,851.20 per month
With Amazon Q Business Pro: $20,000 (user subscriptions) + $2,851.20 (index) = $22,851.20 per month
​
Also Amazon Q Business does not have infra as code support which is critical for a production ready application. If integrated with DC website, Q will not support midway based authentication as it only supports SAML as of now while Midway requires OIDC protocol support. -
* Amazon SageMaker [AWS docs: whatis] (LLM) is a comprehensive machine learning (ML) platform that enables the entire ML workflow from data preparation to model deployment. It offers various tools like SageMaker Studio for developing and training models in a Jupyter-based environment.
To ensure efficient and rapid delivery of the chatbot we will exclusively focus on managed solutions that abstract the complexities of model customization and fine-tuning rather than investing development effort in fine tuning models and hence **we do not recommend **SageMaker for the initial releases of DA chatbot.
* Amazon BedRock [AWS docs: what-is-bedrock](LLM) offers a fully managed service providing high-performing foundation models (FMs) through a unified API. Users can select from various FMs tailored to their needs, with capabilities for building generative AI applications. Bedrock is recommended as the preferred LLM technology choice for the DA chatbot due to its balance of advanced capabilities and practical implementation. As a fully managed service, it offers high-performing FM through a unified API, simplifying the development process. Bedrock likely offers more favorable scaling and cost management options compared to Amazon Q Business, making it a more sustainable long-term solution for the DA chatbot's evolving needs. [ Preferred ]
### 3. Technology Choice for RAG Orchestrator Vector Store
* Amazon Kendra  [internal link removed: aws](KB) is a fully managed service that uses natural language processing and advanced machine learning algorithms to provide semantic search capabilities based on indexed documents and search queries. It provides the Retrieval API that was specifically design to work with LLMs as part of RAG workflow. Kendra requires less integration effort and provides better infrastructure-as-code support than its alternatives. Kendra, under the hood, utilizes a different approach than vector embeddings for document storage.
Kendra cost assessment based AWS pricing [internal link removed: aws]. Assuming we get 1000 queries per day for 1000 documents
GenAI Enterprise Edition:
 * Base Index ($0.32/hour) covers up to 20,000 documents and 8,000 queries per day.
 * Monthly cost: $0.32 * 24 * 30 = $230.40
Basic Enterprise Edition:
 * Base Index ($1.4/hour) covers up to 100,000 documents and 8,000 queries per day.
 * Monthly cost: $1.4 * 24 * 30 = $1,008
Basic Developer Edition:
 * Base Index ($1.125/hour) covers up to 10,000 documents and 4,000 queries per day.
 * Monthly cost: $1.125 * 24 * 30 = $810
The most cost-effective option that meets our requirements is the GenAI Enterprise Edition at $230.40 per month. This option provides sufficient capacity for both your document storage (1,000 documents) and query volume (1,000 queries per day) needs.
* Amazon BedRock KnowledgeBase [AWS docs: knowledge-base] (KB) While FMs have general knowledge, we can further improve their responses by using RAG. With Amazon Bedrock Knowledge Bases, we can integrate proprietary information into Gen-AI applications. When a query is made, a knowledge base searches in custom data to find relevant information to answer the query. Bedrock KB are significantly new and lack infrastructure as code support which is a critical functionality gap for production application.
The cost assessment is based on tokens and would also involve OpenSearch serverless database cost depending upon the document sizes. Kendra is not supported by Bedrock KB as of now so only viable option would be OpenSearch. Bedrock query ranking, OpenSearch store and retrieval would add to the cost. We can perform detailed cost analysis once the limitations are resolved.
* Clue [wiki: WWPS_SharedServices / Portfolio / Clue] (Orchestrator + KB + LLM) is an internal solution that allows teams to search and generate content sourced from team specific assets and/or public assets. Clue supports a number of different use cases through flexible APIs that teams can onboard to. Behind the scene, Clue uses Kendra as the knowledge source and Bedrock for LLM hosting. Clue is in active development and is a promising tool for internal content search, but is not scoped for tier-1 workload.
Clue comparison with Amazon Q, Kendra and OpenSearch. [wiki: WWPS_SharedServices / Portfolio / Clue / comparison]
* **Bedrock for Generate with OpenSearch for Retrieve**(KB + LLM) is essentially a custom deployment of Knowledge Base for Amazon Bedrock [wiki: AWS / Teams / Proserve / CustomerEngineering / Tooling / PMT / Architecture / FeatureDesign / ChatbotLLD], trading off a streamlined offering to facilitate more control and customization. An orchestration layer sends ingested assets to embeddings generator model in Bedrock, and stores the vectors it receives as indexes along with the chunks in OpenSearch. On receiving input from the user, the orchestrator converts the input to embeddings, and uses these vectors to search OpenSearch. The user input and the results are combined with a prompt and are sent to a model in Bedrock to generate a response to the user.
#### **Pros:**
 * More flexibility over aspects of ingestion and indexing versus Knowledge Base
 * Manual RAG orchestration allows more control over prompt versus Knowledge Base
 * Separating Generate stage from Retrieval supports using any LLM versus Knowledge Base
#### **Cons:**
 * Added complexity on ingestion and retrieval requiring embeddings generation
 * Manual data chunking strategy required, which has high impact on quality of response
 * Manual RAG orchestration requires more setup and maintenance versus the single KnowledgeBase RetrieveAndGenerate API
####  Cost 
When we create a new Knowledge Base in Bedrock and allow a vector database to be created, a new collection is created and OpenSearch Compute Units (OCUs) are allocated to support that. There is a minimum of 4 OCUs allocated when creating a collection with redundant active replicas enabled. With redundant active replicas disabled, the minimum is 2 OCUs for the first collection. Additional collections can share OCUs. As per latest pricing [AWS docs: cost], OCUs cost 0.24 USD per hour.
​
Minimum Knowledge bases for Amazon Bedrock costs due to OpenSearch
 * Monthly cost with Redundant Active Replicas enabled = $720
 * Monthly cost without Redundant Active Replicas enabled = $360
​
While Builderhub recommends [internal link removed: docs.hub] Kendra for its managed nature and current IaC support, anecdotal evidence suggests cost and accuracy concerns. Cost assessment is provided below. Kendra can also provide access control on the assets. Bedrock Knowledge Base appears more aligned with our needs in terms of accuracy and management but the current lack of IaC support is a critical gap for our production requirements. Bedrock has ~$100 higher cost than Kendra but it will reduce the development effort and is more managed in terms of APIs for embedding and chunking which we will need to manage with Kendra. Another critical deciding factor would be the accuracy of the approaches which we can determine through POCs based on our data set as both Kendra and Bedrock use different technologies for RAG retrieval, NLP and vector embedding search respectively.
​
Next Steps before finalizing the architecture choice:
* Confirm IaC support timeline for Bedrock Knowledge Base. [SIM GP-1580] mentions 6/12 but no official documentation has been released.
* Initiate discussions with Clue to gather missing information. From wiki, they have suspended new onboardings.
Update : Clue team solves the semantic search in document use-case out of the box can also be extended to solve domain specific chatbot use-case. However, the team has suspended new onboarding and is not clear on their future plans until 1/31/25 I will create a SIM in their backlog to be in queue for onboarding if they start next year. Clue spends 30K USD/month on open-search indexes already and can accommodate DA free of cost as they already have infrastructure.
* Confirm if Kendra is approved for SDO. Based on region flex decisions it is not approved for SDO use. [wiki: Region_Flexibility / Regions / Services]
* POCs for Bedrock KB vs Kendra for accuracy measurements.
#### High Level Design 
Bedrock for Generate with OpenSearch for Retrieve is preferred approach of of now as we confirm above limitations for other approaches.
​
[image: image.png]### 4. Chat Interface 
Amazon Lex [AWS docs: streaming-progress] as frontend for orchestrator. Amazon Lex [internal link removed: aws] provides advanced conversational interfaces using voice and text channels. It features natural language understanding capabilities to recognize more accurate identification of user intent and fulfills the user intent faster. The GenAI capability of QnAIntent in Amazon Lex [AWS docs: built-in-intent-qna] securely connects FMs to Bedrock and custom Knowledge base for RAG. QnAIntent provides an interface to use enterprise data and FMs on Amazon Bedrock to generate relevant, accurate, and contextual responses. With [established patterns](https://catalog.us-east-1.prod.workshops.aws/workshops/5a58b6a0-7af6-49ce-a907-1a28568eeca1/en-US) with lambda Lex can simplify response streaming, prompt validation, intent identification for DA chatbot and also supports embedding a chatbot widget in websites. However, as of now Lex is **not ****recommended****** [wiki: Region_Flexibility / Regions / Services]to use within SDO and teams have received Shepherd risks [internal link removed: sage] for the use of Lex which requires security engagement and L10+ approval for SDO use. The approval can significantly simplify the development of DA bot but we are not considering this option for current scope.
​
API Gateway + Lambda  [AWS docs: services-apigateway]is a standard approach for user where API Gateway acts as the entry point and Lambda functions process requests and interact with large language models (LLMs). However, this setup faces several challenges when working with LLMs, including timeout limitations in both API Gateway (30 seconds) and Lambda (15 minutes), which may be insufficient for complex LLM processing. Latency issues can arise from cold starts and LLM inference time. The architecture is also inefficient with response streaming and maintaining conversation context due to Lambda's stateless nature. Additionally, payload size limitations, potential cost escalation for frequent LLM interactions, and scalability complexities also contribute to the considerations of this solution. [ Preferred ]
​
Lambda Function URLs [internal link removed: aws] for response streaming, context and session management. Lambda Function URLs canindeed address several challenges faced in the API Gateway + Lambda approach. By providing a direct HTTP(S) endpoint for Lambda functions, they simplify the architecture, allow for longer timeouts (up to 15 minutes), reduce latency by eliminating an API Gateway hop, support WebSocket APIs for real-time communication, and allow larger payload sizes. This approach can potentially lower costs and simplify deployment. However, Lambda Function URLs don't completely solve issues like statelessness, cold starts, or the need for custom response streaming implementations. While they offer improvements over the traditional setup, they still lack some specialized features provided by Amazon Lex for building conversational interfaces.
​
RetrieveAndGenerateStream [internal link removed: aws] API Bedrock now supports RetrieveAndGenerateStream API in Bedrock Knowledge Bases. This new streaming API allows Bedrock Knowledge Base customers to receive the response as it is being generated by the LLM, rather than waiting for the complete response.
​
Next steps
* Perform a POC to check the feasibility of this API integration with Mons and DC frontend website as this API is fairly new (released on Dec 1) so support and references would be minimum and works only with Bedrock KB (to confirm)
As of now, the only viable option seems to be API Gateway + Lambda despite its limitations it is cost-efficient starting point with least learning curve. Lambda function URL approach seem to work but given its limited use in similar architectures we are skeptical and will need a POC to confirm its working end to end and find limitations and challenges.
### 5. Data Ingestion Design
Based on the above choices we are taking the assumption that the data needs to be collected from DA teams and moved to S3 bucket. Data processing would involve validation of file type, conversion to .txt format for processing. PII redaction, removal of deny-listed keywords with cleanup techniques like image and attachment removal. We will support manual upload of assets and will later evolve to Quip and Wiki connectors based on the cadence of document uploads and updates.
#### Ingestion Flow
* **Initiate Ingestion**: DA users initiates the data ingestion process by sending assets to the Ingest-Document API exposed by the UI interface layer.
* **Ingestion Orchestration**: The Ingestion Orchestrator receives the ingested data and coordinates the subsequent processing stages:
 * Data deduplication
 * Data cleanup and translation
 * Knowledge representation generation
* **Knowledge Enrichment**: The input data is sent for generation of knowledge representations such as tokens, embeddings and knowledge graphs. Amazon Titan Embeddings [AWS docs: titan-embedding-models] are preferred to generate the vector embeddings database of the assets.
* **Persistence**: The enriched data, including knowledge representations and associated metadata is persisted. Storing the data as vector embeddings allows for semantic similarity searching [internal link removed: aws] of the assets to retrieve the context of the question posed by the user.
* **Notification**: Upon successful ingestion the Ingestion Orchestrator sends a notification to the UI interface layer, which in turn notifies the user about the completion of the ingestion process.
The component and service design will depend on the RAG orchestrator design. Considering OpenSearch as vector database we will need custom implementation of translation, data cleanup, validation, tokenization and knowledge representation components. NLP libraries can be used for implementation.
### 6. Feedback Loop and User Facing APIs
The component will implement a dedicated service focused on enhancing user experience through interaction tracking and feedback mechanisms. The system will leverage standard architecture using ECS or Lambda for compute capabilities, API Gateway for API management, and DynamoDB as the primary data store. The solution will implement multi-modal feedback mechanisms, including in-line response ratings and contextual survey prompts, enabling real-time quality assessment and adaptive model refinement. The service will support detailed conversation logging, allowing for retrospective analysis and continuous improvement of conversational models. Unlike LLM orchestration and RAG this component does not require any high level decisions and should be pretty straightforward in implementation.
### 7.Security
The solution must adhere to GenAI security policies [internal link removed: policy]. We will need a Business Line Lawyer (BLL) approval for production launch of the solution. We will also need to ensure the security classification of documents ingested to LLM is highly confidential and authenticated internal users are authorized to access the assets.
​
Input validation and sanitization is crucial as lack of it can expose the system to various threats, including injection events, data tampering, adversarial events, and data poisoning events. These vulnerabilities can lead to compromised model outputs. The data ingestion and UI interface layer will implement Bedrock Guardrails [internal link removed: aws] along with input sanitization and validations.
---
## Execution Plan
### P0 Scope 
* Implement Slack integration as a user interface for chatbot.
* Implement prompt handling capability with 0 context information. The limitation would be that users always need to provide new queries and query history will not be available for users.
* Implement RAG architecture with Amazon Bedrock model + OpenSearch/Bedrock KB (if feasible)
* Implement ingestion lambda which is triggered by manual document uploads to S3 bucket. The document uploads and processing would be manually performed by DC team to ensure assets are in correct format and validated for PII data or large images or any other highly confidential + data.
* Offline feedback mechanism.
The solution will be quick to deliver to begin feedback collection and can be used by DA internal teams to verify accuracy of chatbot responses and the approach.
### Design
[image: image.png]### P1 Scope 
* Implement chat history and audit capabilities.
* Fine tune Knowledge base indexing capabilities for accurate results.
* Implement systematic document collection process.
* Implement document collection, PII redaction and validation.
* Implement a user interface for the chatbot and integrate it with Digital Central application.
* Implement feedback collection and storage service with insight capabilities on feedback.
### Design
[image: image.png]### Future Scope
* Implement bedrock agents for actionable responses, for example, creating a ticket on users behalf.
* Implement features for context aware and personalized responses using Langchain.
* Implement access control on assets and retrieve response based on access level of user.
* Implement integrations with Quip/Wiki for auto refresh and indexing of assets on updates or a regular frequency using Amazon Glue ETL.
---
## Glossary 
****Large Language Model \(LLM\) [internal link removed: policy]****: An artificial intelligence model that can achieve general-purpose language understanding and generation. The goal of a Large Language Model is to generate language that sounds natural and is easy to understand.
​
**Embeddings [internal link removed: docs.hub]**__are meaningful vector representations of unstructured text such as documents, paragraphs, and sentences. The ability of a model to infer relationships within and classify text can be used for many purposes such as categorization, retrieval, and translation, among others.
​
**Vector database** is a database that stores and manages data as vectors, which are numerical representations of data objects. Vector databases are used to store and query unstructured data like text, images, and audio.
​
**Retrieval-Augmented Generation [wiki: Users / lukbud / RecommendationsForBuildingLLMbasedSystems]** (RAG) is a technique that allows injecting external domain-specific documents into the prompt at runtime. RAG is used to augment model’s knowledge and achieve higher quality on knowledge-intensive tasks.
​
**Semantic Search** At its core, RAG uses semantic search to find the true meaning behind a user's query, rather than just keyword matching. This ensures that the results are closely aligned with the user's intent.  
  
**Embedding Models **These convert data into numerical vectors that capture the essence of the input, making it searchable and comparable.
**Context Window** The text an LLM uses during generation. During RAG, we combine the prompt (instructions) with additional relevant information as input. This ensures the LLM is basing its answer on vetted sources of information, reducing the risk of hallucinations.
​
​
---
_--wiki-sync: "__Users/jainrain/Quip/DigitalCentralChatbotTechStrategy_ [wiki: Users / jainrain / Quip / DigitalCentralChatbotTechStrategy]_"--_
​


## Comments

### Comment Thread 1 {#comment-1}

> As a user new to DA, I should be able to query for ....

Rainy Jain: https://quip.com/fGZ9EAMFFkX can we have some examples for the expectations for these personas.

### Comment Thread 2 {#comment-2}

> Informational Responses:Offer detailed information about processes, prerequisites, and DA SOPs.

Samarth Singhal: We should also think of supporting our Console workflows- basic info on fields/jargons used, implication of selecting a non-standard marketplace, etc

Rainy Jain: We can add

Understand workflow and implications of doing a step.

### Comment Thread 3 {#comment-3}

> As an existing business user of DA, I should be able to query for  ....

Prashant Brahme: How about historical launch data that we collect? Timelines for previous launches, features selected etc?

Rainy Jain: For that source would be issue folder, right? Do we have that data as of now or should we wait for sufficient launches in LA

### Comment Thread 4 {#comment-4}

> Support a wide range of file formats, including .txt, .xlsx, .docx, .pdf, and .csv, allowing users to upload assets in various formats for analysis and retrieval.

Prashant Brahme: Do we have any existing use case for this?

Samarth Singhal: is this section focused on the tooling aspect? What would a user mean here- our team?

Rainy Jain: If we solve a use case for downloading a project plan as an output from bot. Not considered in P0 scope but need guidance from https://quip.com/FBT9EAJFl5n and Hesham on should that be something which people will use the chatbot/like a USP for chatbot and should we consider it as a use case.

### Comment Thread 5 {#comment-5}

> User feedback will be collected and used to optimize the accuracy and efficiency over time.

Prashant Brahme: What if users themselves do not know if information provided is accurate or not? What else can we rely on to calculate accuracy and track hallucinations?

### Comment Thread 6 {#comment-6}

> include

Prashant Brahme: Let's also add the denormalized launch data that the MIDAS team uses. Ofcourse there's not much data there yet but quite useful for later?

Rainy Jain: Sure. I would need more understanding of how to fetch or which team owns

### Comment Thread 7 {#comment-7}

> Wikis and Quips

Samarth Singhal: Do we have a single source of truth?

### Comment Thread 8 {#comment-8}

> Next we clean the data and structure it to a common format which will help create a structured vector database of the data. The ingestion process will also encompass data acquisition, deduplication and indexing steps. Depending on the use case and database solutions employed, we may generate and store various knowledge representations, such as tokens, embeddings or knowledge graphs. The ingested data, along with any generated knowledge representations, will be stored in specialized databases like vector databases for efficient retrieval and search.

Prashant Brahme: Should this data pipeline be generic enough for DA such that it can be used to build KBs for any other teams and use cases?

Also, does something like this already exist within Amazon considering the data sources you have listed are quite common?

Rainy Jain: Yes! For chatbot also one of the future usecases which I was thinking could be selecting the domain before querying.

## Links found

| Kind | ID or name |
|---|---|
| Wiki page | EThOS/Products/ChatOPS/ |
| Wiki page | WWPS_SharedServices/Portfolio/Clue/ |
| Wiki page | WWPS_SharedServices/Portfolio/Clue/comparison// |
| Wiki page | AWS/Teams/Proserve/CustomerEngineering/Tooling/PMT/Architecture/FeatureDesign/ChatbotLLD/ |
| Wiki page | Region_Flexibility/Regions/Services/ |
| Wiki page | Users/lukbud/RecommendationsForBuildingLLMbasedSystems/ |
| Wiki page | Users/jainrain/Quip/DigitalCentralChatbotTechStrategy |
| SIM | IRIS-26670 |
| SIM | GP-1580 |
