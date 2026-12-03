# [💬](#comment-1)Digital Central Documentation Search

| Field | Value |
|---|---|
| Type | Quip document |
| ID | KIlFAO45C6QP |
| Project | Federated KB (linked) |
| Words | 6640 |
| Depth | 1 |
| Found from | DigitalCentralSearchService |

## Outline

- 1. Objective
- 2. Problem Statement
  - Searchable Entities
  - In Scope
  - [💬](#comment-2)Out of Scope
- 3. Requirements
- 4. Architecture
- 5. Deep Dives
- 5.1 Document Ingestion
- [💬](#comment-6)5.2 Document Indexing
- 5.3 Metadata Association
  - Parker Impact
  - 5.4 REST vs WebSocket API for AI Response
  - Current Architecture
  - Problems
  - Solution Approach
  - High Level Design
  - Recommendation
  - Low Level Design
  - [💬](#comment-21)Transition from Search to Parker Flow
- Proposed REST API Contract
- 6. API Schema
  - 6.1 Search API
  - 6.2 GetSearchSuggestions
  - 6.3 SubmitSearchFeedback API
  - 6.4 Data Models
  - FilterInput
  - PaginationInput
  - PageInfo
  - SearchResult
  - FacetValue
  - Highlight
  - SuggestionResult
  - ClickFeedback
- Search Metrics
- Appendix
- Implementation Plan
  - Appendix 1: API Request Response examples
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
  - Other Comments

## Content

## 1. Objective 
The Digital Acceleration platform requires an advanced search capability that allows users to find relevant documentation quickly using natural language queries. This high-level design outlines a semantic search solution that understands user intent, provides contextually relevant results, and enhances the overall DC website and documentation experience.
## 2. Problem Statement
Digital Acceleration currently offers an ecosystem of 40+ UI consoles and 80+ services across multiple domains. Currently, clients face challenges in efficiently discovering and accessing these capabilities. By creating a unified search platform that indexes all DA services and integrates Parker AI's contextual intelligence, we will enable users to discover any capability across DA ecosystem within seconds through a single search interface, while delivering personalized recommendations and direct deep-linking to relevant tools based on the query context. This search architecture will fundamentally restructure the user experience from navigating disparate, siloed systems to seamlessly traversing a cohesive platform ecosystem, significantly reducing time-to-value and increasing feature adoption across our entire offering catalog.
### Searchable Entities
Digital Central Search will provide a unified search experience across all DA capabilities, allowing users to discover and access applications, services, and documentation through a single interface. The search functionality will be accessible globally within the DC header.
### In Scope
**Application Detail Pages** - Complete application information including descriptions, capabilities, and associated actions will be searchable, enabling users to find specific applications based on their functionality or purpose.
​
**Applications** - Direct matches with application names will provide immediate links to those applications, allowing users to quickly navigate to specific applications they know by name.
​
**Service Documentation** - Technical documentation for all 90+ services will be indexed and made searchable, providing developers and technical users quick access to APIs, service specifications, and onboarding guidelines.
### [💬](#comment-2)Out of Scope
**Internal Wikis and Quips Ingested **- Knowledge base content from internal wikis and Quips documents will be ingested into the search index, making wiki knowledge readily discoverable through the DC search interface.
## 3. Requirements 
Digital Central Search BRD [Quip doc fot4Ayb4Q9IU]
## 4. Architecture 
[image: image.png]### 4.1 Search API: Service Hosting Decision
The Digital Central Search service will be hosted as a separate service on [💬](#comment-4)ECS infrastructure, which is well-suited for handling low-latency API operations. This characteristic is crucial for search features where quick response times directly impact user experience. ECS, with its Application Load Balancer integration, provides the performance characteristics needed to maintain responsive search functionality.
​
The service will be hosted in the existing AWS accounts that currently support other Digital Central components including [💬](#comment-5)registry, data ingestion, and GenAI assistant (Parker). This decision is primarily driven by the locality of resources - the Kendra index will need access to the documentation source buckets and knowledge base components that already exist in these accounts. Additionally, having the search service in the same account as the data sources simplifies access management and reduces cross-account complexities.
​
Given that the user traffic and scaling requirements are expected to remain steady, ECS provides the right balance of performance.
## 5. Deep Dives
## 5.1 Document Ingestion
For our search documentation implementation, we will leverage the existing data ingestion pipeline and service documentation strategy as outlined in our Digital Central - Data Ingestion Pipeline LLD [Quip doc MvvxAf7PooY4]. This decision aligns with the common ingestion approach established in Digital Central MLP Tech Strategy [Quip doc 8OPuA5vmQjkR] ensuring consistency across our platform while maximizing reusability of ingestion infrastructure.
## [💬](#comment-6)5.2 Document Indexing
DC Search - Tech Approach Evaluation [Quip doc UGQ6AHM0yzON]
​
After evaluating Kendra and OpenSearch for Digital Central's search implementation, Kendra emerges as the recommended solution. While both services can meet our core search requirements, Kendra offers significant advantages through its built-in features for analytics, relevance tuning, and faceted search, reducing development overhead and long-term maintenance. The POC demonstrated Kendra's effectiveness in handling specific use cases, from intelligent search results to proper metadata handling. Although OpenSearch offers more flexibility, it requires substantial custom development for features that Kendra provides out of the box, including analytics, feedback processing, and document ingestion. Given the requirements and resource considerations, Kendra's managed service approach would minimize both development effort and ongoing maintenance while providing the robust search capabilities needed for Digital Central.
## 5.3 Metadata Association 
#### **[💬](#comment-7)Current State**
DC Data Ingestion Pipeline implements different processing strategies based on document type ingested. Service documentation maintains original markdown formatting with minimal processing and metadata.json files containing attributes like serviceName, domain, title, and version, with includeForEmbedding flags specifically optimized for the Parker knowledge base are generated. Conversely, console documents undergo processing including HTML parsing and text normalization to extract meaningful content from parsed wiki documents, producing metadata with collected fields like capabilityName, primaryDomain, secondaryDomain, and sourceType.The current metadata generation approach utilizes a typed attribute system with selective embedding optimization, but generates output structures designed for Bedrock consumption.
#### Problem
While the current metadata structure serves Parker use cases, it requires restructuring to meet Kendra's specific format requirements. The existing metadata uses a nested structure where each field is an object containing "value", "type", and "includeForEmbedding" properties (e.g., {"serviceName": {"value": "LaunchAcceleration", "type": "STRING", "includeForEmbedding": true}}). However, Kendra expects a flattened key-value structure in its Attributes array, along with specific required fields like DocumentId, Title, ContentType, and optional AccessControlList. This structural mismatch requires [💬](#comment-8)a layer to convert our current format into Kendra's expected schema, mapping our nested values to direct key-value pairs and adding Kendra-specific required fields.
​
#### Service Documentation Metadata Example 

```
{  
"documentType": {  
"value": "SERVICE_DOCUMENTATION",  
"type": "STRING",  
"includeForEmbedding": false  
},  
"sourceUrl": {  
"value": "[package DigitalAccelerationDocumentation, file src/app/docs/commerce/launch-acceleration/page.md]",  
"type": "STRING",  
"includeForEmbedding": false  
},  
"serviceName": {  
"value": "LaunchAcceleration",  
"type": "STRING",  
"includeForEmbedding": true  
},  
"title": {  
"value": "Commerce Launch Acceleration Guide",  
"type": "STRING",  
"includeForEmbedding": true  
},  
"domain": {  
"value": "Commerce",  
"type": "STRING",  
"includeForEmbedding": true  
},  
"version": {  
"value": "1.2.0",  
"type": "STRING",  
"includeForEmbedding": false  
},  
"lastModified": {  
"value": "2025-08-26T02:29:24.341Z",  
"type": "STRING",  
"includeForEmbedding": false  
}  
}
```
#### Console Metadata Example 

```
{  
"sourceUrl": {  
"value": "[internal link removed: wiki]",  
"type": "STRING",  
"includeForEmbedding": false  
},  
"capabilityName": {  
"value": "Digital Central Service Registry",  
"type": "STRING",  
"includeForEmbedding": true  
},  
"primaryDomain": {  
"value": "UI Application",  
"type": "STRING",  
"includeForEmbedding": true  
},  
"secondaryDomain": {  
"value": "DC Tenant",  
"type": "STRING",  
"includeForEmbedding": true  
},  
"sourceType": {  
"value": "API Documentation",  
"type": "STRING",  
"includeForEmbedding": true  
}  
}
```
#### Expected Metadata For Kendra

```
{  
"DocumentId": "S3 document ID, the S3 path to doc",  
"Attributes": {  
"_category": "document category",  
"_created_at": "ISO 8601 encoded string",  
"_last_updated_at": "ISO 8601 encoded string",  
"_source_uri": "document URI",  
"_version": "file version",  
"_view_count": number of times document has been viewed,  
"custom attribute key": "custom attribute value",  
additional custom attributes  
},  
"AccessControlList": [  
{  
"Name": "user name",  
"Type": "GROUP | USER",  
"Access": "ALLOW | DENY"  
}  
],  
"Title": "document title",  
"ContentType": "For example HTML | PDF. For supported content types, see Types of documents."  
}
```
#### Bedrocks Processing Requirements

```
{  
  "field": {  
    "value": "actual value",  
    "type": "STRING",  
    "includeForEmbedding": true/false  
  }  
}
```
#### Solution Approaches for Metadata Files For Parker and Search
**Single Metadata File **
This approach would attempt to combine both Kendra and Bedrock requirements into a single structure, potentially nesting Bedrock's metadata under a dedicated key while maintaining Kendra's required flat structure at the root level. For example, the file would contain Kendra's required fields (DocumentId, Title, ContentType, Attributes) at the top level, while preserving Bedrock's embedding-enabled structure under a nested `parkerMetadata` key. While this approach would provide a single source of truth and simplified version control, it presents significant technical challenges. [💬](#comment-9)Bedrock's strict requirements for field level embedding flags and type definitions will lead to potential embedding quality issues and errors. Additionally, the combined structure would be more coupled and complex to maintain and evolve.
**  
 Metadata Files Specific to Search and Parker**
This approach maintains separate files optimized for use-case specific requirements. The Bedrock metadata file would retain its current structure with typed attributes and embedding flags (e.g., `{"serviceName": {"value": "LaunchAcceleration", "type": "STRING", "includeForEmbedding": true}}`), while the Kendra metadata file would use the required flat structure with direct key-value pairs (e.g., `{"DocumentId": "s3://path", "Title": "Guide", "Attributes": {...}}`). This separation allows de-coupling of metadata required for Parker and Search use cases with ease of evolvability. However, this will now require ingestion component to add metadata specific to search use case. This approach will also require [💬](#comment-10)managing two files and ensuring synchronization between them.
**Recommendation**
Given Bedrock's structural requirements for embedding flags and the fundamental differences in metadata processing between the services, **specific metadata files approach is recommended.** This solution provides the separation of concerns, eliminates potential processing errors, and allows each service to operate with its optimal metadata structure. The additional storage and synchronization overhead is justified by the reduced complexity and risk in metadata processing, making it the more robust and maintainable solution for long-term operation.
#### Handling File Naming Conflicts 
The Data Ingestion Pipeline can effectively support both Bedrock and Kendra without file naming conflicts due to their different metadata storage approaches. Bedrock requires a metadata.json file adjacent to each content file in the same S3 prefix, containing typed attributes with embedding flags. Kendra operates differently by using a configurable metadata prefix that maps document locations to metadata file locations. Kendra appends the document's S3 key to a separate metadata prefix and suffixes it with .metadata.json. For example, if a document is located at s3://bucket/docs/document.md and the metadata prefix is configured as s3://bucket/kendra-metadata/, Kendra would look for metadata at s3://bucket/kendra-metadata/docs/document.md.metadata.json. This separation eliminates any conflict with Bedrock's requirements.
​
**Proposed Structure**
​
**Document Location**: s3://bucket/docs/document.md
**Bedrock Metadata**: [💬](#comment-11)s3://bucket/docs/document.md.metadata.json
**Kendra Metadata**: s3://bucket/kendra-metadata/docs/document.md.metadata.json
​
This approach will allow both services to operate independently with their optimal metadata structures while avoiding any file naming conflicts.
#### Handling Data Exclusions 
The DC Data Ingestion Pipeline ingests content from multiple sources including Wiki documents. This content is currently processed and used for Parker's knowledge base, to provide UI application context for Parker responses. However, these external sources are not in scope of DC search as DC search will only look up for applications and service documentation rendered on DC documentation website. [💬](#comment-12)DC Application landing page is also in scope of search along with use cases but we will not search for internal wiki and quip documents provided by teams during Console onboarding. To exclude parsed wiki content from search we will add a new metadata field `EXCLUDE\_FROM\_SEARCH `for all the documents to be indexed in Kendra.
### Parker Impact
The requirement to exclude parsed documents will not always guarantee similar responses of Search and Parker. Product discussion to check if search page AI search should include wiki pages is pending.
​
### 5.4 REST vs WebSocket API for AI Response
### **Current Architecture **
The real-time chat streaming is supported through web socket API in Parker. When users connect and send messages, Parker retrieves conversation history to maintain multi-turn context, performs query normalization for follow-up questions, and searches through the knowledge base to find the most relevant document chunks to invoke Bedrock models. The responses are streamed through streaming chunks allowing users to view the response in real-time. Parker also supports function calling capabilities that can invoke LaunchAcceleration APIs to fetch data about launches when the model determines information is needed about the launches. These interactions are also logged in DynamoDB with full conversation metadata.
### ** Problems**
The conversational architecture creates unnecessary latency, resource consumption, and complexity for search use cases, resulting in suboptimal user experience and inefficient performance when users simply need direct immediate answers from the knowledge base.
​
[💬](#comment-13)**No Streaming Benefits** - The streaming capability provides no tangible benefits for search use cases due to UI component limitations. The frontend needs to merge chunks to display the complete response as per current mocks, which actually increases perceived latency rather than improving it. This makes the WebSocket streaming infrastructure an unnecessary overhead for search scenarios.
​
**Architectural Mismatch for Search Use Cases - **Search users expect single-query interactions with immediate (with latency <5 second), summarized responses directly from the knowledge base but the current multi-turn conversation architecture with WebSocket connections, conversation history retrieval, and context management introduces unnecessary complexity for standalone search queries.
​
**Performance Overhead from Unnecessary Processing - **[💬](#comment-14)Query normalization steps consume additional Bedrock API calls without providing value for first-time search queries. [💬](#comment-15)Function calling to LaunchAcceleration APIs also adds latency when users expect direct knowledge retrieval rather than tool-assisted responses. Real-time streaming chunks provide minimal benefit for search scenarios where users prefer complete, immediate answers although they improve perceived latency.
​
**Suboptimal Resource Utilization- **[💬](#comment-16)Persistent WebSocket connections consume resources unnecessarily for stateless search interactions
​
**Missing Search-Specific Analytics - **[💬](#comment-17)Current conversation-focused logging doesn't capture search-specific metrics needed for analytics and optimization as there is no mechanism to persist and analyze search query patterns separate from conversational interaction
### Solution Approach
The solution introduces an architecture that combines a REST API for search with Parker's existing WebSocket infrastructure for conversational chat. Users can retrieve search results with lower latency through a dedicated search endpoint that delivers AI-generated response and then can seamlessly transition to Parker's full page conversational CX when they need deeper exploration with tools, multi-turn context, and real-time streaming.
### High Level Design 
**REST Search Endpoint **- A dedicated REST search endpoint will provide synchronous, stateless search responses specifically optimized for single-query interactions. This approach eliminates WebSocket connection overhead, conversation history retrieval, and multi-turn context management that currently add unnecessary complexity for search use cases. The stateless REST model will significantly improve response times and reduce resource consumption for search scenarios.
​
**Search-Optimized Processing** - The processing will skip query normalization for first-time searches, since there's no existing conversation context to normalize against. Function calling will be disabled by default to provide direct knowledge base answers without the LaunchAcceleration API latency that search users don't expect or need. The API will return complete responses instead of streaming chunks, for a better CX to provide immediate search results over responses building incrementally.
​
**Search-Specific Analytics** - Dedicated search metrics will capture query patterns, response times, and result relevance separate from existing conversational analytics. We can also track search-to-Parker transition rates to measure how effectively the search capability drives users into full conversational experiences, providing insights into user journey effectiveness and overall feature adoption.
### Recommendation 
Given the problems with the current WebSocket solution, we should implement the REST API in the longer term to address latency and resource consumption issues. However, this comes with the cost of maintaining two separate API endpoints with underlying optimizations, requiring dual evaluations regular testing cadence for both APIs.
​
[💬](#comment-18)**Data Parity Limitation** - Parker's current scope is limited to launch-specific data and ground truth evaluation for launch data. Implementing a search API for broader service documentation would mean deploying functionality we cannot properly evaluate or validate for accuracy across all ingested content. Without ground truth for service documentation queries, we have no mechanism to measure response accuracy.
​
Based on usability metrics and user feedback, we can determine if AI generated [💬](#comment-19)search functionality is widely adopted before committing to [💬](#comment-20)full REST API implementation. However for search use cases in 2025 as we would committing to building and maintaining AI generated summary feature for use cases we cannot properly evaluate beyond the launch data domain.
### Low Level Design
### [💬](#comment-21)Transition from Search to Parker Flow
The transition from REST search to WebSocket Parker leverages existing conversation infrastructure without requiring changes to Parker's core logic. When users perform searches, the REST API creates a conversationId and logs the search interaction to DynamoDB with MessageSource: "SEARCH". The search response includes this conversationId, which the frontend uses to construct a Parker URL with query parameters including conversationId. When user redirects to Parker, the WebSocket connection handler accepts the conversationId parameter and connect method updates the conversation metadata from Source: "SEARCH" to Source: "TRANSITIONED" to indicate a hybrid conversation. The handoff occurs when users send their first Parker message - the existing functionality already retrieves all messages for the conversationId, including the original search query and AI response, and incorporates them into the conversation context. Parker's response generation incorporates this [💬](#comment-22)search history as conversation context, creating continuous conversation where the search becomes the opening message of a deep dive conversation. This approach does not require changes to Parker's WebSocket handlers, conversation management, or response generation logic, as the search context appears indistinguishable from regular conversation history in the database structure.
[image: image.png]### [💬](#comment-24)ConversationId Flow
**Search Phase** - REST API generates unique conversationId and stores conversation metadata in DynamoDB with Source: "SEARCH". Both user query and AI response are logged as separate message records with MessageSource: "SEARCH" field to distinguish from chat messages.
​
**Transition Phase** - Frontend passes conversationId via URL parameters to Parker. Parker's existing WebSocket connection logic accepts the conversationId without any code changes. Conversation metadata gets updated from Source: "SEARCH" to Source: "TRANSITIONED" indicating hybrid conversation.
​
**Parker Continuation** - Parker's get_chat_history() automatically retrieves all messages for the conversationId, including original search context. New Parker messages are logged with MessageSource: "PARKER" to maintain source. The search context seamlessly becomes part of conversation history for response generation.
9179an be reused for Search use case, handling the source update and disabling tool calling will already require changes
## Proposed REST API Contract
**Request Structure**
​
**POST /search**

```
{  
"query": "How do I configure payment settings?",  
"userAlias": "testuser",  
"messageId": "msg_12345",  
"searchOptions": {  
"maxResults": 10,  
"includeMetadata": true  
}  
}
```
​
**Response Structure**
​

```
{  
"searchId": "search_67890",  
"conversationId": "search_session_abc123",  
"messageId": "response_54321",  
"parentMessageId": "msg_12345",  
"userAlias": "testuser",  
"role": "assistant",  
"content": "To configure payment settings, navigate to the Settings menu and select Payment Options...",  
"status": "COMPLETED",  
"timestamp": "2024-08-27T06:45:00.000Z",  
"processingTime": 1.8,  
"metadata": {  
"sourceDocuments": [  
{  
"source": "payment-configuration-guide.pdf",  
"relevance": 0.89,  
"content_preview": "Payment configuration requires admin access..."  
}  
],  
"modelUsed": "us.anthropic.claude-3-5-sonnet-20241022-v2:0",  
"totalResults": 5  
}  
}
```
​
## 6. API Schema 
### 6.1 Search API
The Search API serves as a streamlined wrapper around Amazon Kendra's Query API [AWS docs: API_Query], providing a simplified interface for Digital Central's search functionality. It transforms the simplified search request into Kendra's format, handling index configuration and authentication internally, while processing Kendra's response into a more consumable format for DC's frontend. The API manages faceted search through Kendra's AttributeFilter and preserves pagination and highlighting capabilities.
|Operation  
metadata|​|​|​|
|---|---|---|---|
|​|Operation name|Search|​|
|​|HTTP method|GET|​|
|Input|​|​|​|
|Type|SearchRequest|​|​|
|Parameter|Type|Constraints|Description|
|query|string|* Required|The text string to search for in the index|
|userAlias|string|* Required|The identifier of the user performing the search|
|filters|FilterInput [Quip doc KIlFAO45C6QP]|​|List of filters to apply to the search results|
|pagination|PaginationInput [Quip doc KIlFAO45C6QP]|​|Parameters for paginating through search results|
|Output|HTTP status code|200|​|
|Type|SearchResponse|​|​|
|Parameter|Type|Constraints|Description|
|queryId|string|* Required|Unique identifier for the search request, used for feedback and analytics|
|totalResults|int|* Required|Total number of results matching the search criteria|
|pageInfo|PageInfo [Quip doc KIlFAO45C6QP]|​|Information about the current page and pagination state|
|results|SearchResult [Quip doc KIlFAO45C6QP]|* Required|List of search results matching the query|
|facets|Map<String, FacetValue [Quip doc KIlFAO45C6QP]>|​|Available filter values and their counts for refining search|
|Errors|The following exceptions would be modeled as per the AWS guidelines [wiki: AWS / API_Standards / Exceptions]|​|​|
|​|ValidationException | InternalServerException | ThrottlingException|​|​|

e.g Request/Response Search API [Quip doc KIlFAO45C6QP]
### 6.2 GetSearchSuggestions
The GetSearchSuggestions API wraps Kendra's GetQuerySuggestions API  [AWS docs: API_GetQuerySuggestions]to provide query completion suggestions as users type. It simplifies the interface by accepting just the query text and user context, handling all Kendra-specific configurations internally. The API returns relevant query suggestions along with highlighting information to show where the input text matches in the suggestions, enabling the frontend to implement a user-friendly autosuggest experience.
|Operation  
metadata|​|​|​|
|---|---|---|---|
|​|Operation name|GetSearchSuggestions|​|
|​|HTTP method|GET|​|
|Input|​|​|​|
|Type|GetSearchSuggestionsRequest|​|​|
|Parameter|Type|Constraints|Description|
|query|string|* Required|The text string to get query suggestions for|
|userAlias|string|* Required|The identifier of the user requesting suggestions|
|Output|HTTP status code|200|​|
|Type|GetSearchSuggestionsResponse|​|​|
|Parameter|Type|Constraints|Description|
|queryId|string|* Required|Unique identifier for the suggestion request, used for tracking and analytics|
|suggestions|SuggestionResult [Quip doc KIlFAO45C6QP][]|* Required|List of query suggestions based on the input|
|Errors|The following exceptions would be modeled as per the AWS guidelines [wiki: AWS / API_Standards / Exceptions]|​|​|
|​|ValidationException | InternalServerException | ThrottlingException|​|​|

e.g Request/Response GetSearchSuggestions [Quip doc KIlFAO45C6QP]
### 6.3 SubmitSearchFeedback API
The SubmitSearchFeedback API provides a simplified interface to Kendra's SubmitFeedback API [AWS docs: API_SubmitFeedback], focusing specifically on click feedback for search results. It captures user interactions with search results by accepting the query ID, result information, and click timestamp. This feedback helps Kendra's learning-to-rank model improve search result relevancy over time by understanding which results users find most helpful for specific queries
|Operation  
metadata|​|​|​|
|---|---|---|---|
|​|Operation name|SubmitSearchFeedback|​|
|​|HTTP method|POST|​|
|Input|​|​|​|
|Type|**SubmitSearchFeedback**Request|​|​|
|Parameter|Type|Constraints|Description|
|queryId|string|* Required|The identifier of the search query from which the result was clicked - queryId [Quip doc KIlFAO45C6QP]|
|userAlias|string|* Required|The identifier of the user submitting the feedback|
|clickFeedback|ClickFeedback [Quip doc KIlFAO45C6QP]|* Required|Information about the clicked search result|
|Output|HTTP status code|200|​|
|Type|SubmitSearchFeedbackResponse|​|​|
|Parameter|Type|Constraints|Description|
|success|boolean|* Required|​|
|Errors|The following exceptions would be modeled as per the AWS guidelines [wiki: AWS / API_Standards / Exceptions]|​|​|
|​|ValidationException | InternalServerException | ThrottlingException|​|​|

e.g Request/Response SubmitSearchFeedback [Quip doc KIlFAO45C6QP]
### 6.4 Data Models
### FilterInput
|Field|Type|Description|
|---|---|---|
|​|​|​|
|attribute|string|The field name to filter on|
|values|string[]|List of values to filter by for the specified field|

### PaginationInput
|Field|Type|Description|
|---|---|---|
|​|​|​|
|pageSize|int|Number of results to return per page|
|pageNumber|int|The page number to retrieve|

### PageInfo
|Field|Type|Description|
|---|---|---|
|​|​|​|
|pageSize|int|Number of results in current page|
|pageNumber|int|Current page number|
|nextPage|int|Next page number if available|

### SearchResult
|Field|Type|Description|
|---|---|---|
|​|​|​|
|id|string|Unique identifier for the result|
|title|string|Document title|
|url|string|Document URL|
|snippet|string|Relevant excerpt from document|
|highlight|Highlight [Quip doc KIlFAO45C6QP]|Highlighted terms in the document|
|metadata|Map<string, list>|Document metadata (e.g., domain, category)|
|feedbackToken|string|Token required for submitting click feedback|
|relevanceScore|string|Result confidence score (e.g., "VERY_HIGH")|
|isFeatured|boolean|Indicates if this is a featured result|

### FacetValue
|Field|Type|Description|
|---|---|---|
|​|​|​|
|value|string|Filter value (e.g., "Royalty")|
|count|int|Number of results with this value|

### Highlight
|Field|Type|Description|
|---|---|---|
|​|​|​|
|beginOffset|int|Start position of highlight in text|
|endOffset|int|End position of highlight in text|

### SuggestionResult
|Field|Type|Description|
|---|---|---|
|​|​|​|
|value|string|The suggested query text|
|highlight|Highlight [Quip doc KIlFAO45C6QP]|Highlights showing where the query matches in the suggestion|

### ClickFeedback
|Field|Type|Description|
|---|---|---|
|​|​|​|
|resultId|string|Id of the clicked result - id [Quip doc KIlFAO45C6QP]|
|feedbackToken|string|FeedbackToken from the search result - feedbackToken [Quip doc KIlFAO45C6QP]|
|submitTime|timestamp|ISO timestamp when the click occurred|

## Search Metrics
The BRD [Quip doc fot4Ayb4Q9IU: Digital Central Search BRD] outlines comprehensive analytics requirements including search usage rates, success/failure metrics, search term analysis, filter usage patterns, and Parker invocation tracking. While Kendra's built-in analytics would provide valuable insights such as search terms, failure rates, CTR, and most clicked documents, this capability is currently unavailable in Kendra GenAI index, which we need for maintaining a common index for both search and Parker implementations.
​
Given this limitation, we will implement the necessary metrics using the Katal metrics library, as outlined in the DC Metrics Instrumentation Design [Quip doc gXvLAMdbOTYB]. This approach will cover essential metrics including search success/failure rates, filter usage patterns, frequently used search terms, and Parker invocations from search results.
​
Click-through rate (CTR) tracking, which requires more complex user interaction monitoring, has been deprioritized based on the product team's confirmation that it's not a P0 requirement and can be implemented in a future iteration if needed.
​
Basic metrics such as search usage, failure rates, and search terms are straightforward to implement with our chosen approach. When Kendra's analytics dashboard becomes available for GenAI index in the future, we can use it as a supplementary source of insights, particularly for metrics like most clicked documents that are more complex to track independently.
​
## Appendix
## Implementation Plan
||Task|Status|Assignee|Estimated Effort (days)|Start date|End Date|
|---|---|---|---|---|---|---|
|1|​|​|​|​|​|​|
|2|[Infra] Setup personal stacks|Done|Sachin|​|​|​|
|3|[Infra] Setup DC search service infra using ECS golden path|Done|Sachin|​|​|​|
|4|[Infra] Set up Kendra GenAI Index using CDK|Done|Rainy|​|​|​|
|5|[Infra] Configure Kendra S3 Connector using CDK|In Progress|Rainy|3|​|9/23/2025|
|6|[Infra] Configure Kendra Field Mappings|Done|Sachin|2|09/18/2025|9/19/2025|
|7|[Infra] Add file patterns and sync config for Kendra S3 data connector|Done|Sachin|2|9/23/2025|9/24/2025|
|8|[Config] Create Mons routes for DC Search backend|Done|Tahsin|1|9/25/2025|9/26/2025|
|9|Update Data Ingestion Lambda for generating Kendra Metadata|Done|Vaibhav|​|​|​|
|10|Enhance Data Ingestion Processing for Search|Done|Vaibhav|1|​|9/18/2025|
|11|Implement Search API Handler|Done|Sachin|2|​|9/19/2025|
|12|Implement GetSearchSuggestions API|In Progress|Rainy|3|​|9/30|
|13|AWS Kendra client integration with Search Service|Done|Sachin|1|​|​|
|14|Implement SubmitSearchFeedback API|In Progress|Rainy|3|​|9/30|
|15|Update Service Documents Links to DC Service Documentation Website Links|​|Rainy|2|​|10/2|
|16|Update ingestion for service document metadata with updated fields in metadata|​|Rainy|2|​|10/2|
|17|Exclude service documentation ingestion in Parker|​|Rainy|2|​|10/2|
|18|Kendra metadata file generation refactoring for application data|Done|Sachin|2|9/25/2025|9/28/2025|
|19|Create backfill Kendra metadata files for already ingested documents|In Progress|​|3|9/24/2025|9/28/2025|
|20|POC for Parker Component in Search Page using Websocket API|Done|Vaibhav|​|​|​|
|21|POC for Parker Data Quality|​|Rainy|​|​|10/7|
|22|[UI] Add Parker integration in search results (deep-dive button)|​|Rainy|5|​|​|
|23|[UI] Integrate Search API with existing search UI components|Done|Vaibhav/Tahsin|3|9/24/2025|9/27/2025|
|24|[UI] Integrate GetSearchSuggestions API with search box component|Done|Tahsin|3|9/25/2025|9/29/2025|
|25|[UI] Implement SubmitSearchFeedback API Integration|Done|Tahsin|3|9/30/2025|10/7/2025|
|26|[UI] Fix Search Page Styling Issues & Add WebLab Treatment|Done|Vaibhav|3|9/22/2025|9/24/2025|
|27|[UI] Implement search metrics using Katal library|Done|Tahsin|5|10/2/2025|10/6/2025|
|28|[Prod Readiness] Deploy to prod pipeline stage|Done|​|1|9/22/2025|9/23/2025|
|29|End-End Testing -- Code Complete|​|Sachin/Vaibhav/Tahsin|3|​|​|
|30|​|​|​|​|​|​|
|31|Total|​|​|55|​|​|
|32|​|​|​|​|​|​|
|33|Ready for QA|​|​|​|​|​|
|34|[Prod Readiness] Bug Fixes|​|​|3|​|​|
|35|[Prod Readiness] Implement Integration Tests|​|​|5|​|​|
|36|[Prod Readiness]Search service monitoring|​|​|3|​|​|
|37|[Prod Readiness] DCSearchService - ASR|​|​|3|​|​|
|38|​|​|​|​|​|​|
|39|Total|​|​|14|​|​|

### Appendix 1: API Request Response examples
#### Search API 

```
Request  
{  
    "query": "launch documentation",  
    "userAlias": "skariyat",  
    "filters": [  
        {  
            "attribute": "domain",  
            "values": ["Royalty"]  
        },  
        {  
            "attribute": "category",  
            "values": ["Documentation - Service"]  
        }  
    ],  
    "pagination": {  
        "pageSize": 10,  
        "pageNumber": 1  
    }  
}
```

```
Response  
  
{  
    "queryId": "1234-5678-abcd",  
    "totalResults": 25,  
    "pageInfo": {  
        "pageSize": 10,  
        "pageNumber": 1,  
        "nextPage": 2  
    },  
    "results": [  
        {  
            "id": "doc-1",  
            "title": "Caspian Service Documentation",  
            "url": "[internal link removed: digital-central]",  
            "snippet": "Caspian provides comprehensive contract management and royalty payment processing...",  
            "highlight": [  
                {  
                    "beginOffset": 0,  
                    "endOffset": 7  
                }  
            ],  
            "metadata": {  
                "domain": ["Royalty"],  
                "category": ["Documentation - Service"]  
                "usecases": ["Create launch|/launch/create", "Delete launch|/launch/delete"]  
            },  
            "feedbackToken": "feedback-token-1",  
            "relevanceScore": "VERY_HIGH",  
            "isFeatured": true  
        }  
    ],  
    "facets": {  
        "domain": [  
            {  
                "value": "Royalty",  
                "count": 15  
            },  
            {  
                "value": "Commerce",  
                "count": 5  
            }  
        ],  
        "category": [  
            {  
                "value": "Documentation - Service",  
                "count": 20  
            },  
            {  
                "value": "UI Application",  
                "count": 5  
            }  
        ]  
    }  
}
```
#### GetSearchSuggestions

```
Request  
{  
    "query": "casp",  
    "userAlias": "skariyat"  
}
```

```
Response  
{  
    "queryId": "sugg-1234-abcd",  
    "suggestions": [  
        {  
            "value": "caspian contracts",  
            "highlight": {  
                "beginOffset": 0,  
                "endOffset": 4  
            }  
        },  
        {  
            "value": "caspian royalty documentation",  
            "highlight": {  
                "beginOffset": 0,  
                "endOffset": 4  
            }  
        }  
    ]  
}
```
#### SubmitSearchFeedback

```
Request  
{  
    "queryId": "1234-5678-abcd",  
    "userAlias": "skariyat",  
    "clickFeedback": {  
        "resultId": "doc-1",  
        "feedbackToken": "feedback-token-1",  
        "submitTime": "2023-08-17T14:30:00Z"  
    }  
}
```

```
Response  
{  
    "success": true  
}
```


## Comments

### Comment Thread 1 {#comment-1}

> Digital Central Documentation Search

Bhubaneswar Bisi: Also would like to see some analysis on 

-IMR 

-Latency,

Not sure if its covered in any other doc. It would be good to put it in appendix or link to the document if any.

### Comment Thread 2 {#comment-2}

> Out of Scope

Bhubaneswar Bisi: Why this is Out of scope.. due to requirement or timelines ?. It would be good to search and give the link to users.

Rainy Jain: Requirements

### Comment Thread 3 {#comment-3}

> 

Vaibhav Tyagi: Minor: for service documents we have a separate bucket named as ServiceDocumentationStoreBucket. Only UI Apps docs goes to the ProcessedBucket. However, both the buckets are synced to the same KB.

Rainy Jain: Ack just wanted to give a picture of high level ingestion here will update this as service doc bucket.

Bhubaneswar Bisi: Good to see the overall data flow. Can we highlight which all the changes/new components w.r.t search design changes. (I believe its dotted box with search label , but its not clearly differentiable).

Rainy Jain: We will need to make changes in ingestion and Parker components will update the diagram.
👍 1

### Comment Thread 4 {#comment-4}

> ECS infrastructure

Bhubaneswar Bisi: Did we evaluated interms of cost/IMR on the infra getting used for this

Sachin Kariyattin: We had to choose between lambda fronted by API gateway vs ECS. Making this decision based on the core non functional requirements for latency rather than cost. A similar cost analysis had already been done for evaluating the DigitalCentralService use case https://quip.com/ITqRAJGCApcb

### Comment Thread 5 {#comment-5}

> registry, data ingestion, and GenAI assistant (Parker)

Prashant Brahme: Are all these hosted in the same aws account?

Vaibhav Tyagi: yes

### Comment Thread 6 {#comment-6}

> 5.2 Document Indexing

Bhubaneswar Bisi: I know we were also evaluating Kendra vs Kendra GenAI. Where can I see the analysis and decision made ?

Sachin Kariyattin: Its in the same doc attached below

https://quip.com/UGQ6AHM0yzON#temp:C:VKC97f8179e155643688689763fc
👍 1

### Comment Thread 7 {#comment-7}

> Current State

Phyllis Jin: Curious: what if we used the shared Kendra index for both search and Parker?

Rainy Jain: https://quip.com/FVT9EAVsIzn has evaluated this here

Phyllis Jin: I mean, if we used the shared index, we don't need separate metadata files?
👍 2

### Comment Thread 8 {#comment-8}

> a layer to convert our current format

Prashant Brahme: where would this layer exist? to help with both console doc as well as service doc

Rainy Jain: in DataIngestion lambda

### Comment Thread 9 {#comment-9}

> Bedrock's strict requirements for field level embedding flags and type definitions will lead to potential embedding quality issues and errors.

Prashant Brahme: I'm not sure I fully understand this. Because you also say that bedrock's embedding structure would be preserved as is under another key

Is it due to additional parsing logic?

Rainy Jain: Bedrock requires structure similar to this : {

 "field": {

 "value": "actual value",

 "type": "STRING",

 "includeForEmbedding": true/false

 }

} this will not be compatible with kendra requirements as it requires flat structure.

### Comment Thread 10 {#comment-10}

> managing two files and ensuring synchronization between them

Deepika Balam: I see that this approach is recommended, what is the mechanism for maintaining sync between these files?

### Comment Thread 11 {#comment-11}

> s3://bucket/docs/document.md.metadata.json

Nitish Sekar: This will be `s3://bucket/docs/document.md.metadata.json`

Rainy Jain: yes updated

### Comment Thread 12 {#comment-12}

> DC Application landing page is also in scope of search along with use cases but we will not search for internal wiki and quip documents provided by teams during Console onboarding.

Nitish Sekar: Let's get Hesham's input on this, because going by the mocks, we might have to tag application documentation with the use case metadata. Which might also require additional changes to our data ingestion logic: https://www.figma.com/design/N9Jqfl0vcks2DRfxzvLVXe/DC-Platform?node-id=3676-8000&t=Hk1zeUJqvpaAnnth-4
👍 1

Rainy Jain: Yes I am thinking to add application data content as pages to retrieve in search response as there is no document for applications where we can associate metadata to.

Vaibhav Tyagi: where will the application data content as pages go? i dint clearly understand where are we storing it? and how will Kendra index fetch data for applications from?

Rainy Jain: We will store it as files similar to use cases. The metadata will ensure the users are redirected to application page.

Sachin Kariyattin: We will have to ingest application data (description, short description etc) similar to the use case data files.

Vaibhav Tyagi: are we manually going to do that? if not how are we doing that? are we updating our ingestion pipeline for this?

Rainy Jain: Using ingestion pipeline

### Comment Thread 13 {#comment-13}

> No Streaming Benefits - The streaming capability provides no tangible benefits for search use cases due to UI component limitations. The frontend needs to merge chunks to display the complete response as per current mocks, which actually increases perceived latency rather than improving it. This makes the WebSocket streaming infrastructure an unnecessary overhead for search scenarios.

Bhubaneswar Bisi: Is there a way to fetch all the chunks at the same time keeping lower latency which can benefit search ?

### Comment Thread 14 {#comment-14}

> Query normalization steps consume additional Bedrock API calls

Nitish Sekar: Non-issue. Query normalization would not be triggered for first turn messages, which is what a search request would be.
👍 1

### Comment Thread 15 {#comment-15}

> Function calling to LaunchAcceleration APIs also adds latency

Nitish Sekar: We can simply disable function calling for first turn messages from search. If the tool config is empty, there is no latency implication.
👍 1

Bhubaneswar Bisi: Agree , since Search dont need tooling support, We should skip calling APIs/Tools.

### Comment Thread 16 {#comment-16}

> Persistent WebSocket connections consume resources unnecessarily for stateless search interactions

Nitish Sekar: Could you elaborate what the cons are here? I would debate a search request is not stateless when we want to provide a "dive deep" feature that immediately would expect conversation state management.

Rainy Jain: That will be only for deep dive with Parker features, for other search queries if the user does not click on Show more we will end up with idle websocket connections.

Nitish Sekar: The hook we use disconnects the connection if it is idle for a few minutes (https://quip.com/MWe9EAuVE7W can provide the exact value). And the cost for open websocket connections is $0.25 per million connection minutes. This isn't really a problem.

Kyle Short: disconnect happens sometime between 5-10 minutes I'll have to double check the exact value. We also have the ability to detect active/inactive tabs. If this does become a major issue in the future, we could update the websocket connection to auto-disconnect when the tab is no longer active (but that could have unintended side-effects if the user is navigating between multiple tabs on purpose). I think the 5-10 minute timeout should be sufficient though

### Comment Thread 17 {#comment-17}

> Current conversation-focused logging doesn't capture search-specific metrics needed for analytics and optimization as there is no mechanism to persist and analyze search query patterns separate from conversational interaction

Nitish Sekar: What are the search-specific metrics were currently missing?

Adding metrics would take minimal effort, whether from Parker's backend or as CSM.

Rainy Jain: Just highlighting what we features are missing currently in this section. We will eventually need to add a source field to conversations to identify the origin.

Nitish Sekar: That's simple enough. We can just use a different prefix for the partition key.

Bhubaneswar Bisi: Good point. If we dont have , lets see how can we add more features like logging metrics and other and see if we can reuse existing.

This can be a potential enhancements based on need rather than problems .

### Comment Thread 18 {#comment-18}

> Data Parity Limitation - Parker's current scope is limited to launch-specific data and ground truth evaluation for launch data. Implementing a search API for broader service documentation would mean deploying functionality we cannot properly evaluate or validate for accuracy across all ingested content. Without ground truth for service documentation queries, we have no mechanism to measure response accuracy.

Bhubaneswar Bisi: Sure for the Launch specific data as we are optimizing the data for clients. But non-Launch data should have Parity as the data source would be the same. Any think I am missing here ?

Rainy Jain: We don't have ground truth for non launch data so we will not be able to assess the quality of response for non launch data.

### Comment Thread 19 {#comment-19}

> search functionality

Prashant Brahme: Do you mean "AI response with search" here?

Rainy Jain: sorry yes

### Comment Thread 20 {#comment-20}

> full REST API implementation

Prashant Brahme: What does this mean here? I see you mention the solution proposed is REST endpoint for search + AI response and websocket for dedicated Parker conversations. 

What does full REST API implementation mean?
👍 2

Rainy Jain: REST endpoint implementation.

### Comment Thread 21 {#comment-21}

> Transition

Shashank Agarwal: What happens in cases where the user is already interacting with Parker, then Searches for something on Search, then transitions from there to Parker

### Comment Thread 22 {#comment-22}

> search history

Prashant Brahme: Wouldn't this just be that one search query before the transition? What do we mean by search history here?

Rainy Jain: search query and Parkers response to query

### Comment Thread 23 {#comment-23}

> 

Sachin Kariyattin: nit: We are also calling the keyword search as Search API. Callout that these are 2 different end points

Rainy Jain: I'll update this

### Comment Thread 24 {#comment-24}

> ConversationId Flow

Prashant Brahme: Did we consider alternatives like embedding search context directly in Parker URL as query parameters?

Could leverage JWT token here


### Other Comments

> Thread 1

Sindhu Gummadi: would there be any case where we deny access to the user?

Sachin Kariyattin: No. Search UI will be displayed post user auth to DC
👍 1

---

> Thread 2

Sindhu Gummadi: are there any limits on length of the query?

Sachin Kariyattin: Nothing that Kendra restricts but we can add the validation on our UI text box

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | fot4Ayb4Q9IU |
| Quip doc | MvvxAf7PooY4 |
| Quip doc | 8OPuA5vmQjkR |
| Quip doc | UGQ6AHM0yzON |
| Quip doc | gXvLAMdbOTYB |
| Package | DigitalAccelerationDocumentation |
| Wiki page | AWS/API_Standards/Exceptions/ |
| Figma file | N9Jqfl0vcks2DRfxzvLVXe |
