# DC Search - Tech Approach Evaluation

| Field | Value |
|---|---|
| Type | Quip document |
| ID | UGQ6AHM0yzON |
| Project | RAGAS gate (linked) |
| Words | 5738 |
| Depth | 1 |
| Found from | linked from EkKGAIhVeTYR, KIlFAO45C6QP |

## Outline

- [💬](#comment-1)1.0 Overview
- 2.0 Amazon Kendra
  - 2.1 [💬](#comment-2)Out-of-Box Enterprise Search Features
  - 2.2 Built-in Analytics and Search Intelligence
- [💬](#comment-11)3.0 AWS OpenSearch
  - 3.1 Building Search with OpenSearch
  - 3.2 Limitations of Using Existing Bedrock OpenSearch Collections \(Used for Parker\)
- 4.0 High Level Flow
  - 4.1 Kendra Implementation
  - 4.2 OpenSearch Implementation
  - 4.3 Data Ingestion Considerations
- 5.0 Kendra vs OpenSearch Comparison
- [💬](#comment-14)6.0 Shared Kendra Index for Parker and DC Search
  - Option 1: Maintain OpenSearch for Parker + New Enterprise Index for Search \(Phased Migration\)
  - Option 2 [💬](#comment-16)[Recommended]: Full Migration to GenAI Index with [💬](#comment-17)Custom Analytics Development
- 7.0 KHub Integration Consideration
  - Data Format and Ingestion Requirements
  - Filtering and Metadata Constraints
- 8.0 Conclusion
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
  - Other Comments

## Content

## [💬](#comment-1)1.0 Overview
This document evaluates the technical approaches for implementing a unified search experience for Digital Central (DC), focusing on Amazon Kendra and Amazon OpenSearch as potential solutions. As outlined in the Digital Central Search BRD [Quip doc fot4Ayb4Q9IU: Digital Central Search BRD], the goal is to make DA's capabilities easily discoverable through search. The evaluation covers implementation complexity, search relevancy, filtering capabilities, analytics requirements, and integration considerations with existing infrastructure. Through technical analysis and POC findings, this document aims to provide a comprehensive comparison between Kendra and OpenSearch approaches, determining the most effective search solution for Digital Central.
​
Amazon Kendra [internal link removed: aws] and Amazon OpenSearch [internal link removed: aws] were selected for evaluation as they are AWS's primary search solutions, each serving distinct enterprise needs. Kendra is purpose-built for document and enterprise search with built-in ML capabilities for natural language understanding and semantic search. OpenSearch, being a fork of ElasticSearch, is a versatile search and analytics engine that supports both traditional keyword search and vector search capabilities, making it suitable for a wide range of search implementations.
## 2.0 Amazon Kendra
Amazon Kendra emerges as a strong candidate for Digital Central's search implementation, offering several features that directly align with our BRD requirements while significantly reducing development effort. Notable is Kendra's proven success within Amazon, where Internal Search [wiki: Knowledge_Ingestion_Search / Customer_Support / SearchEngineOptimization] and its embedded platforms (Broadcast, Sage and Wiki) are currently powered by an Amazon Kendra search index, demonstrating its effectiveness and reliability for enterprise-scale internal search implementations.
### 2.1 [💬](#comment-2)Out-of-Box Enterprise Search Features
**ML-Powered Search: ** Kendra leverages machine learning models to power semantic understanding and relevancy, going beyond traditional keyword matching. This enables the search to understand intent and context, delivering more accurate results even when queries don't exactly match document content. The built-in ML capabilities handle common variations and misspellings without any additional configuration or training.
​
**Intelligent Ranking and Relevance:** Kendra's learning-to-rank model continuously improves search result relevancy through user interaction signals.[💬](#comment-3) When users click on specific search results, Kendra records these interactions and uses them to improve future rankings. For example, if users consistently click on the third result for a particular query instead of the first two, Kendra learns from this behavior and adjusts the ranking accordingly. The system supports custom relevance tuning both through the console and programmatically at index or query level, allowing fine-grained control over field weights and ranking behavior without implementing complex scoring logic.
​
**Feedback Loop and Continuous Learning:** Kendra automatically incorporates user behavior signals to improve search relevancy over time. Through implicit feedback from click-through rates and user interactions, the system continuously refines its understanding of what results are most relevant for specific queries, creating a self-improving search experience. To enable this feedback mechanism, our application will need to explicitly submit user click data by calling Kendra's SubmitFeedback [AWS docs: API_SubmitFeedback] API when users interact with search results.
​
**Faceted Search and Filtering:** Kendra automatically processes document metadata to [💬](#comment-4)create intuitive filtering options, handling the [💬](#comment-5)complex backend logic required for faceted search. It dynamically updates filter counts based on the current search context and manages multiple filter combinations, all without requiring custom aggregation logic or additional development work.
### 2.2 Built-in Analytics and Search Intelligence
Kendra provides comprehensive analytics [internal link removed: aws] out of the box, eliminating the need for custom analytics implementation:
​
**Search Performance Metrics**
* Search usage rate tracking
* Success/failure rate monitoring
* Zero-result queries identification
* Query volume trends and patterns
**[💬](#comment-6)User Behavior Analytics**
* Click-through rates per result
* [💬](#comment-7)Result position effectiveness
* Popular search terms and trends
This analytics suite provides immediate visibility into search performance and user behavior, directly addressing the BRD [Quip doc fot4Ayb4Q9IU: Digital Central Search BRD] requirements for comprehensive search metrics and continuous improvement.
[image: Screenshot 2025-08-20 at 10.52.56 AM.png]### 2.3 Proof of Concept Results
To validate Kendra's capabilities for Digital Central's search requirements, I conducted a POC using sample documentation and application data. The POC demonstrated several key features that align with our search requirements.
​
**Give it a try**: Login to [internal link removed: iad.merlon] (us-west-2)→ Amazon Kendra → test-skariyat-developer-poc [AWS console page]→ Search indexed content (only a few set of sample docs and application metadata has been ingested)
[image: Screenshot 2025-08-17 at 10.42.10 PM.png][image: Screenshot 2025-08-17 at 10.41.05 PM.png][image: Screenshot 2025-08-17 at 10.40.40 PM.png][image: Screenshot 2025-08-17 at 10.39.16 PM.png][image: Screenshot 2025-08-17 at 10.38.48 PM.png]* **Intelligent Search Results**The POC showed Kendra's ability to return relevant results across different content types. For example:
 * Searching for "DC applications" returned applications like ReGen Console, Launch Acceleration, and Dochub with their descriptions and direct links
 * "Documentation for tests" surfaced relevant TDGS documentation, showing Kendra's ability to understand context and return appropriate results
* **[💬](#comment-8)Search Suggestions**The POC demonstrated Kendra's ability to [💬](#comment-9)provide intelligent query suggestions:
 * [💬](#comment-10)When typing "launch", Kendra suggested "launch acceleration"
 * Suggestions are ranked by popularity and relevance
* **Faceted Search and Filtering**The search results demonstrated automatic categorization and filtering capabilities:
 * Results were automatically categorized by type (Application, Documentation)
 * Domain-based filtering (Quality Assurance, Accounting, Royalty & Contracts)
 * Dynamic result counts per filter (e.g., Documentation (6), Application (4))
* **Metadata-Aware Results**Search results showed proper handling of metadata:
 * URLs correctly mapped to DC website links instead of source locations
 * Proper categorization of content types
 * Relevant document snippets in results
## [💬](#comment-11)3.0 AWS OpenSearch
Amazon OpenSearch [internal link removed: aws] is a distributed, open-source search and analytics suite derived from Elasticsearch. It offers powerful full-text search capabilities, along with the ability to ingest, search, and analyze large volumes of data quickly and in near real-time. OpenSearch supports both traditional keyword-based search and vector search for semantic similarity, making it versatile for various search implementations.
### 3.1 Building Search with OpenSearch
OpenSearch requires proper configuration of indices with appropriate mappings for document fields and analyzers to enable effective full-text search capabilities. This includes flattening nested metadata structures, configuring text analysis for flexible searching, and setting up appropriate field types for filtering and aggregations. While our existing ingestion pipeline already processes and stores documents in S3 for Bedrock knowledge bases, we would need additional processing to prepare this data for OpenSearch indexing.
​
We would need to build an ingestion component that:
* Reads the pre-processed content and metadata from S3
* Transforms the data structure to align with OpenSearch requirements
* Indexes the processed documents into OpenSearch
This data transformation and indexing process can be implemented through various AWS services, ensuring our documents are properly structured and indexed for search functionality while maintaining all necessary metadata for filtering and faceting capabilities.
#### 3.1.1 Other Features to Build
While OpenSearch provides robust search infrastructure, it does not include built-in support for search analytics, user behavior tracking, or relevance optimization. Unlike Kendra, which provides these capabilities out of the box, with OpenSearch we would need to build and maintain several additional components:
​
**Search Analytics and Behavior Tracking**
* Implement logging system for search queries and user interactions
* Build storage and processing pipeline for tracking click-through rates
* [💬](#comment-12)Create dashboards for monitoring search effectiveness and patterns
* Develop mechanisms to identify failed searches and zero-result queries
**Ranking and Relevance Optimization**
* Design custom scoring logic to boost results based on metadata, popularity, and recency
* Build feedback loops to incorporate user behavior into result ranking
* Implement tools for manual relevance tuning and testing
**Query Suggestions**
* Create a system to track and analyze common search patterns
* Build and maintain a suggestions index
* Implement logic to provide relevant query suggestions
These features would require significant development effort and ongoing maintenance, as compared to managed solutions that provide these capabilities as part of their service offering.
### 3.2 Limitations of Using Existing Bedrock OpenSearch Collections \(Used for Parker\)
While we have existing OpenSearch collections created by Bedrock for Parker functionality, using these directly for document search presents several challenges:
​
**Chunked Data Structure** The collections store content in small chunks optimized for RAG rather than complete documents. This means search results would return fragments instead of full documents, and a single document might appear multiple times in search results through different chunks.
​
**Ranking Challenges** Relevancy scoring would work at the chunk level rather than document level, making it difficult to implement meaningful document-level ranking, boosting, or aggregations.
​
For effective document search, we would need a separate index optimized for complete document storage, proper metadata organization, document-level filtering, and coherent result presentation, rather than the current chunk-based structure optimized for RAG.
​
**Detailed Decision here OpenSearch for Digital Central Document Search [Quip doc jfg5AgZEDiz5]**
## 4.0 High Level Flow 
### 4.1 Kendra Implementation 
[image: DC Search Service-Page-1.jpg]​
​
The Kendra approach requires minimal new component development. The primary component needed is a Search API layer that interfaces with Kendra's services. This API would handle queries, filters, and result presentation while leveraging Kendra's built-in capabilities for analytics, ranking, and feedback processing. Kendra's native S3 connector handles document ingestion and indexing automatically.
### 4.2 OpenSearch Implementation
[image: DC Search Service-Page-2.jpg]The OpenSearch approach requires development of multiple new components:
* Search API for query handling and result presentation
* Search Analytics system for tracking metrics and user behavior
* User Behavior Feedback Processor for incorporating interaction data
* [💬](#comment-13)Custom S3 ingestion component for transforming and indexing content into OpenSearch (unlike Kendra's native connector)
### **4.3 Data Ingestion Considerations**
Both approaches would require modifications to our existing DC data ingestion pipeline to generate appropriate metadata:
* For Kendra: Metadata structure aligned with Kendra's indexing requirements
* For OpenSearch: Flattened metadata structure optimized for search and filtering
## 5.0 Kendra vs OpenSearch Comparison
||Feature|Amazon Kendra|OpenSearch|BRD Req#|
|---|---|---|---|---|
|1|Search Capabilities|ML-powered search that combines semantic understanding and keyword matching. Provides intelligent query suggestions based on content and user patterns. Results include relevant document snippets and hierarchical context.|Basic keyword search capabilities. Query suggestions and result snippets require custom development.|#1 [Quip doc fot4Ayb4Q9IU: Digital Central Search BRD]|
|2|Document Processing|Native S3 connector automatically handles document ingestion, including metadata extraction and content parsing. Supports multiple document formats and maintains proper document structure without additional development. Automatic index updates when documents change.|Requires implementing a custom connector to ingest documents from S3 into OpenSearch. While the documents are already processed and stored in S3, additional development is needed to transform and index this content into OpenSearch cluster.|#9 [Quip doc fot4Ayb4Q9IU: Digital Central Search BRD]|
|3|Analytics & Feedback|Comprehensive analytics dashboard tracking search volume, zero-result queries, and click patterns. Click tracking available via SubmitFeedback API. Provides insights into failed searches, popular queries, and result effectiveness. Built-in tracking of filter usage and search patterns.|Requires building custom analytics system from scratch. Need to implement logging for queries, clicks, and user interactions. Custom development needed for tracking search effectiveness and user behavior. Custom dashboards needed for visualization.|#11 [Quip doc fot4Ayb4Q9IU: Digital Central Search BRD]|
|4|API Integration|Comprehensive API suite including Query, QuerySuggestions, and SubmitFeedback APIs. Search responses are optimized for search UI with relevant snippets, highlighted text, and document attributes. QueryResult includes ScoreAttributes and TextWithHighlights, making it easy to display search results. Simple integration for search implementation and feedback collection. Built-in support for filtering, pagination, and faceting through API parameters. Analytics API for search metrics.|Basic search APIs provided. While OpenSearch returns full document matches, additional processing is needed to extract relevant snippets, highlight matching text, and format results for search UI. Must build custom APIs for advanced features like suggestions, feedback collection, and analytics.|#12 [Quip doc fot4Ayb4Q9IU: Digital Central Search BRD]|
|5|Relevance & Ranking|ML-based ranking system that automatically improves through user interactions. Click feedback and user behavior automatically influence future search rankings. Supports both automatic and manual relevance tuning through console and API. Relevance tuning can be applied at index level or per-query basis. Index learns from successful queries and adapts ranking accordingly.|Basic text relevancy scoring using BM25 algorithm. Custom implementation or plugins [AWS docs: personalize-opensearch] needed for advanced ranking mechanisms. Manual development required for incorporating user feedback into ranking. Boosting and custom scoring need explicit implementation. No automatic learning or adaptation.|#8 [Quip doc fot4Ayb4Q9IU: Digital Central Search BRD]|
|6|Customization & Control|Limited control over search algorithm and ranking logic. Customization mainly through configuration and API parameters.|Complete control over search implementation. Highly customizable ranking algorithms and scoring mechanisms.|#10 [Quip doc fot4Ayb4Q9IU: Digital Central Search BRD] - P2|
|7|Development Effort|Minimal custom development needed. Primary focus on integration and configuration. Built-in support for most enterprise search features. Reduced maintenance overhead.|Significant custom development required. Need to build multiple components: analytics, feedback processing, custom ingestion. Ongoing maintenance of custom components needed.|​|
|8|Cost Structure|**Includes** analytics, feedback loop and data connector(ingestion) infra  
  
$810 - External Pricing - [internal link removed: aws]  
  
 Internal Pricing - [internal link removed: fiat.fintech.aws] (~90% discount- IMR)  
  
GenAI Edition: Upto 4K queries/day, 20K documents (200 Mb) - **$69.12/month**  
  
Basic Developer Edition: Upto 4K queries/day, 10K documents (should suffice for DC use case)  
**$57.6/month **  
  
Enterprise Edition: Upto 8K queries/day, 100K documents (safe option if we do not want to migrate later)  
**$107/month  
**|**Excluding** analytics, feedback loop and data connector(ingestion) infra  
  
t3.small instance should suffice for our use case. Includes Storage and instance costs   
  
$56.57/month - External Pricing - [internal link removed: aws]  
  
**~$10/month** - Internal Pricing - [internal link removed: fiat.fintech.aws]|​|

## [💬](#comment-14)6.0 Shared Kendra Index for Parker and DC Search
Based on AWS documentation for Kendra GenAI Index [AWS docs: hiw-index-types] and its enhanced semantic search capabilities [internal link removed: aws], it's clear that a single Kendra GenAI index can support both traditional document search and RAG implementations. This aligns with AWS's recommended architecture in the BuilderHub Golden Path for GenAI RAG implementations ([internal link removed: docs.hub]), which suggests using Kendra as the knowledge base for both search and RAG applications.
||Aspect|Separate Index|Consolidated Approach (Kendra GenAI)|
|---|---|---|---|
|1|Infrastructure|Separate OpenSearch collections and Kendra index requiring individual setup and maintenance|Single shared index supporting both search and RAG capabilities|
|2|Cost Model|Individual costs for OpenSearch collections and Kendra index|Single index cost shared across both use cases - $69.12/month with internal pricing [Quip doc UGQ6AHM0yzON: DC Search Tech Approach Evaluation]|
|3|Development Overhead|Multiple integration points for data ingestion to different indexes. (Kendra S3 connector is needed for kendra index)|Single integration point with varied metadata|
|4|Semantic Search|Different semantic capabilities across systems|Enhanced semantic understanding for both use cases|

This consolidation would simplify our architecture, reduce maintenance overhead, and potentially improve both search and RAG capabilities through Kendra's enhanced semantic understanding, all while maintaining the existing functionality of both DC Search and Parker.
​
**However, a significant limitation **has been confirmed by AWS Support: Kendra GenAI indexes do not support analytics functionality, including the [💬](#comment-15)GetSnapshots API. I have [reached out to the Kendra team](https://amzn-media.slack.com/archives/C018201PMEX/p1756146730031529) regarding their roadmap for analytics support in GenAI indexes, but haven't received a response yet. This information is crucial as it would help determine if any custom analytics implementation would be temporary. Without this clarity, we need to evaluate two approaches:
### Option 1: Maintain OpenSearch for Parker + New Enterprise Index for Search \(Phased Migration\) 
This approach maintains the current OpenSearch collections for Parker while implementing DC Search with a Kendra Enterprise index. This allows us to leverage Kendra's analytics capabilities for search while maintaining existing RAG functionality. Once analytics support is added to GenAI indexes, both systems can be migrated to a single GenAI index.
**Pros**:
* Immediate access to Kendra's analytics capabilities for search
* No need for custom analytics implementation
* Risk-free path to eventual consolidation
**Cons**:
* Higher cost due to Enterprise index pricing + cost of Opensearch serverless
* Maintains separate infrastructure temporarily
* Requires future migration effort
### **Option 2 [💬](#comment-16)[Recommended]: Full Migration to GenAI Index with **[💬](#comment-17)**Custom Analytics Development**
[💬](#comment-18)This approach involves moving both Parker and DC Search to a Kendra GenAI index immediately, while building our own analytics solution to track search metrics. This achieves immediate infrastructure consolidation but requires additional development effort.
**Pros**:
* Immediate infrastructure consolidation
* Lower cost with GenAI index pricing + consolidated index for both parker and search
* Single source of truth for content
**Cons**:
* Additional development effort for custom analytics. We will be investing in building a new API to log all the required metrics [Quip doc fot4Ayb4Q9IU: Digital Central Search BRD].
 * Search usage and session tracking (Low complexity - CloudWatch logging)
 * Search result Click-through rates and result clicks (Medium complexity - Frontend events + backend correlation)
 * Failed searches and zero-result queries (Low complexity - CloudWatch logging)
 * Search terms analysis (Low complexity - Query logging)
 * Filter usage patterns (Medium complexity - Filter selection tracking)
 * Parker deep-dive integration tracking (Low complexity - Event logging)
* Risk of redundant work if Kendra adds analytics support soon
A simplified analytics implementation using CloudWatch would provide the essential metrics we need with reasonable development effort. Given that the core metrics (search usage, click tracking, and failed searches) can be implemented with simple CloudWatch logging, and the benefits of infrastructure consolidation with GenAI index are significant, , Option 2: Full Migration to GenAI Index with Custom Analytics Development [Quip doc UGQ6AHM0yzON] emerges as the more practical choice. While we await clarity on Kendra's analytics roadmap, proceeding with a focused custom analytics solution allows us to realize the immediate benefits of a unified infrastructure while maintaining visibility into critical search metrics.
​
## 7.0 KHub Integration Consideration
Digital Central's search implementation could potentially leverage KHub's (Internal Search) existing infrastructure instead of setting up our own Kendra index. KHub provides a managed search solution with pre-built APIs and infrastructure, which could reduce operational overhead. However, there are important considerations that impact this decision.
​
Onboarding doc: [wiki: Knowledge_Ingestion_Search / Customer_Support / KHub_Onboarding_Guide]
### **Data Format and Ingestion Requirements**
The primary challenge with KHub integration lies in its data format requirements. While we already have a data ingestion pipeline that processes and publishes content to S3, this data is currently formatted for Bedrock knowledge base consumption. KHub would require us to reformat and republish these documents in their specified structure [wiki: Knowledge_Ingestion_Search / Customer_Support / KHub_Onboarding_Guide / KHub_S3_Datasync_Onboarding], essentially maintaining two different formats of the same content. Additionally, we would need to build and maintain new infrastructure either for S3 data sync [wiki: Knowledge_Ingestion_Search / Customer_Support / KHub_Onboarding_Guide / KHub_S3_Datasync_Onboarding] or service integration [wiki: bin / viewrev / Knowledge_Ingestion_Search / Customer_Support / KHub_Onboarding_Guide / KHub_Service_Integration] as per KHub's onboarding requirements, adding complexity to our existing ingestion pipeline.
### **Filtering and Metadata Constraints**
KHub's approach to filtering and metadata is standardized across all its consumers, which presents constraints for our specific needs. Our search functionality requires specific filtering capabilities based on DC's domain categories (like Royalty, Commerce) and application types (UI Applications, Documentation - Service). We need granular control over metadata fields to support DC-specific categorization and faceted search, which might be difficult to achieve within KHub's standardized framework. Custom metadata fields and filtering capabilities are crucial for providing relevant search results in the DC context.
## 8.0 Conclusion
After evaluating Kendra and OpenSearch for Digital Central's search implementation, Kendra emerges as the recommended solution. While both services can meet our core search requirements, Kendra offers significant advantages through its built-in features for analytics, relevance tuning, and faceted search, reducing development overhead and long-term maintenance. The POC demonstrated Kendra's effectiveness in handling specific use cases, from intelligent search results to proper metadata handling. Although OpenSearch offers more flexibility, it requires substantial custom development for features that Kendra provides out of the box, including analytics, feedback processing, and document ingestion. Given the requirements and resource considerations, Kendra's managed service approach would minimize both development effort and ongoing maintenance while providing the robust search capabilities needed for Digital Central.


## Comments

### Comment Thread 1 {#comment-1}

> 1.0 Overview

Mitul Patel: Are there any benefits of using Amazon internal search over our custom solution?

Rainy Jain: We have a plan to index DC documents on amazon internal search as well to solve the problem of discoverability. This initiative is to enable search only within DigitalCentral ecosystem.

### Comment Thread 2 {#comment-2}

> Out-of-Box

Prashant Brahme: What do we mean by OOB here? That Kendra provides ready to use APIs for each of these?

Again, unclear what the integration would look like considering in the diagram below we only have a search API defined
👍 1

Sachin Kariyattin: "Kendra provides ready to use APIs for each of these"

Correct.

### Comment Thread 3 {#comment-3}

> When users click on specific search results, Kendra records these interactions and uses them to improve future rankings.

Rainy Jain: Is this an API? Curious how Kendra collects the clickstream metrics.

Sachin Kariyattin: Yes. SubmitFeedback API link is in the below section

### Comment Thread 4 {#comment-4}

> create intuitive filtering options,

Rainy Jain: How flexible is filter customization capability here. If I want to re-rank results based on an updated date or entity type or domain, 1. is it possible 2. feasibility?

Sachin Kariyattin: Filtering is allowed as long as the attribute is ingested as part of metadata when building the index. 

By default results are sorted based on relevancy. We can customize sorting based on other indexed fields if required

### Comment Thread 5 {#comment-5}

> complex backend logic

Shashank Agarwal: The metadata used - does it have to be structured and defined, vs it can be anything?

Sachin Kariyattin: There is a metadata format that Kendra expects - [AWS docs: s3-metadata]

We need to provide the fields that we are interested in the above format for filtering

Rainy Jain: It needs to be structured as per Kendra requirements

### Comment Thread 6 {#comment-6}

> User Behavior Analytics

Shashank Agarwal: It seems like Kendra provides a number of performance and user metrics. Are these the metrics we want to use for this product's success? Or is it something else?

Sachin Kariyattin: Yes. But there is a limitation -https://quip.com/UGQ6AHM0yzON#temp:C:VKCd6c4fc6d50494432ba5fa9bd2. We have figured out an alt path for this. We can discuss

### Comment Thread 7 {#comment-7}

> Result position effectiveness

Shashank Agarwal: Curious on what does this mean - is it ranking or somethign else?

Sachin Kariyattin: This is basically how Kendra adjusts the search result position based on the click rate. If a result that is displayed 2nd is clicked more, then Kendra adjusts it to display as first result

### Comment Thread 8 {#comment-8}

> Search Suggestions

Vaibhav Tyagi: will DC search bar show these search suggestions as the user is typing? if yes how many at max?

Sachin Kariyattin: Yes. How many- can be configured

[AWS docs: API_GetQuerySuggestions]

### Comment Thread 9 {#comment-9}

> provide intelligent query suggestions

Prashant Brahme: What would this integration look like with our UI component? A little confused about that.

Sachin Kariyattin: We will basically expose an API to get suggestions. A wrapper on [AWS docs: API_GetQuerySuggestions]

### Comment Thread 10 {#comment-10}

> When typing "launch", Kendra suggested "launch acceleration"

Shashank Agarwal: Interesting, Wondering what's the UPL for this wiring ? Also, how will this work when the user is typing in the characters.

Sachin Kariyattin: We will be integrating with GetSuggestions API to retreive the results. [AWS docs: API_GetQuerySuggestions]

### Comment Thread 11 {#comment-11}

> 3.0 AWS OpenSearch

Shashank Agarwal: Wondering what kind of use-cases/applications/websites choose OpenSearch over Kendra? [trying to see if we see ourseleves having similar use-cases in the future]

### Comment Thread 12 {#comment-12}

> Create dashboards for monitoring search effectiveness and patterns

Nitish Sekar: Doesn't open search already provide UI dashboards?

Sachin Kariyattin: OpenSearch does not provide out of the box dashboards for analyzing search engine specific data. We would have to capture and ingest the date (requires separate implementation)

### Comment Thread 13 {#comment-13}

> Custom S3 ingestion component for transforming and indexing content into OpenSearch (unlike Kendra's native connector)

Nitish Sekar: why is this different from how we are already ingesting documents and associated metadata?

Rainy Jain: We are ingestion to S3 buckets and then run a sync job to KB which ingests documents to OpenSearch. Since we will not have KB for search we will need a custom connector

### Comment Thread 14 {#comment-14}

> 6.0 Shared Kendra Index for Parker and DC Search

Rainy Jain: This should be also influenced by how we plan to evolve Parker but choosing between GenAI vs Enterprise Index is I believe the decision which could potential block search design. From the analysis below if we are getting all the use cases solved for Search with GenAI Index we should go ahead with it so that if we decide to migrate Parker, it is extensible.

### Comment Thread 15 {#comment-15}

> GetSnapshots API

Shashank Agarwal: Sorry, what is this API for?

Sachin Kariyattin: I will add the link. This is the API that Kendra provides out of the box for retrieving search metrics

### Comment Thread 16 {#comment-16}

> [Recommended]

Rainy Jain: We will also need to assess the impact on quality of results as both technologies use different. Open search is mostly keyword based search engine so relevance heavily depends on how we have indexed chunked and query, retrieval will be similar to vector similarity search while Kendra applies its own semantic search models and ranking.

Sachin Kariyattin: These options mainly assume Kendra for Search regardless. Are you concerned about Kendra for Parker use case?

Rainy Jain: Parker.

Nitish Sekar: +1. We need to properly evaluate the impact of moving from the OSS vector store to Kendra GenAI Index. We are essentially dev complete for Parker, and have made design decisions around parsing/chunking strategy, context retrieval latency, and cost. Our evaluation strategy is based on these decisions, and we will come up with baseline metrics that we be required to measure the performance of OSS vs Kendra's GenAI Index.

While there are merits to consolidating the vector store, we can't consider a full migration without evaluating how the current RAG application performs against production queries.

So any migration must be phased, where we gate traffic between two KBs equally, and compare Kendra's evaluation metrics against OSS' baseline.

Sachin Kariyattin: Agree on the evaluation aspect. Not recommending a migration if we cannot meet the timelines. We can discuss
👍 1

### Comment Thread 17 {#comment-17}

> Custom Analytics Development

Rainy Jain: What P0 and P1 features for Search and Metrics are impacted if we do not invest in building custom analytics.

Sachin Kariyattin: https://quip.com/fot4Ayb4Q9IU#temp:s:temp:C:ABPb9c64a4418664477ba911d08c;temp:C:ABP9c3524f9d8234f8c976567f96

All the Search specific analytics mentioned here will need to be implemented by us. Kendra enterprise edition provides success, failure and CTR metrics out of the box

Rainy Jain: Lets discuss this with Kendra team as this was a crucial data point when we evaluated Kendra and OpenSearch

Sachin Kariyattin: Yes. I have reached out https://amzn-media.slack.com/archives/C018201PMEX/p1756146730031529

While analytics was one datapoint, additional dev effort required for feedback processing and ingestion still hold true for opensearch.

### Comment Thread 18 {#comment-18}

> This approach involves moving both Parker and DC Search to a Kendra GenAI

Rainy Jain: What is the cost of migration of DC GenAI document store to a centrally managed store owned by EP team.

Nitish Sekar: We shouldn't conflate potential EP consolidation effort as a part of this evaluation. As is, we will have a separate discussion regarding it.

But we should wait to see how the EP consolidation discussion pans out, which would be another benefit of a phased migration post 10/30.

A rushed total migration now, only to potentially do another migration to a consolidated vector store, would not be ideal.


### Other Comments

> Thread 1

Rainy Jain: Can we elaborate here what ML component is out of the box.

Sachin Kariyattin: Briefly explained here https://quip.com/UGQ6AHM0yzON#temp:C:VKC7e42ac048f314084b1e899b0b
👍 1

---

> Thread 2

Rainy Jain: Lets make sure all the P0, P1 requirements are handled by tweaking API parameters, since this is a one way door decision we should think about future use cases here for search to make sure we will be able to address them.

Sachin Kariyattin: The only usecase which would require custom implementation layer is the user role and page context based relevant results. 

This is marked as P2 in the BRD and I am treating this as an advanced feature which we can implement later if required - https://quip.com/fot4Ayb4Q9IU#temp:s:temp:C:ABPa66c01c516714ba4844661b49;temp:C:ABP9c3524f9d8234f8c976567f96

To support this, we would have to build a custom re-rank logic in our API layer based on the user input.

Rainy Jain: As long as Kendra supports custom re-reranking logic we should be good. How it is incorporated in the feedback is something we should disambiguate. In general you can also add a comparison criteria based on What we are missing if we use Kendra over OpenSearch that should answer all the queries.

Sachin Kariyattin: The main comparison here is what Kendra provides out of the box for our requirements vs what we need to implement for opensearch. Everything that kendra supports can be implemented using opensearch + advanced custom algo ranking (which we may not require).

---

> Thread 3

Prashant Brahme: Are all the BRD reqs covered in this table?

---

> Thread 4

Phyllis Jin: Are we able to reuse the data ingestion bucket?

Rainy Jain: Yes all of ingestion will be reused as is with modifications to metadata required for search

---

> Thread 5

Phyllis Jin: What about search suggestions and feedback submission?

if it's out of the box, my assumption is the Kendra returned result url invoke the SubmitFeedback API with required metadata in the parameter? Or do we need to implement this logic?
👍 2

Sachin Kariyattin: The API is available out of the box. [AWS docs: API_SubmitFeedback]

We will still be invoking it from our API layer

Same goes for GetSuggestions API

Rainy Jain: is it on each click we invoke this api, unable to visualize clickstream feedback flow

Sachin Kariyattin: Yeah. I think the diagram needs update.

Basically each search result will have a unique token. Based on which one the user clicks, our UI can call the SubmitFeedback API by passing that token.

Rainy Jain: this explains!

same for pagination i believe?
👍 1

Sachin Kariyattin: Updated the diagram

---

> Thread 6

Rainy Jain: Based on Parker's production costs right now and potential scale post release can we compare the cost savings in terms of those numbers
👍 1

Nitish Sekar: Yes, let's see what the production costs are for Parker based on actual engagement. 

An interesting factor would be additional cost per number of queries. Because search would drive additional traffic to Parker as well.

Sachin Kariyattin: Linking our current Opensearch costs in beta. Its around ~$200 per month.

---

> Thread 7

Nitish Sekar: NIT: We should also call out processing overhead for document ingestion. Reading through the documentation, it appears Kendra doesn't let us sync specific documents in a data source, as Bedrock does with OSS index. Kendra would need to scan the whole index and check for diffs. 

Would be a factor as the number of documents in the KB increases over time.

---

> Thread 8

Shashank Agarwal: So it's ~100$ vs ~10$ :)

Sachin Kariyattin: Its $69 vs $10. But I recently checked our IMR dashboard and discovered that Opensearch is costing around $200 per month. Check screenshots here https://quip.com/UGQ6AHM0yzON#VKC9DA0tKDM

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | fot4Ayb4Q9IU |
| Quip doc | jfg5AgZEDiz5 |
| Wiki page | Knowledge\_Ingestion\_Search/Customer\_Support/KHub\_Onboarding\_Guide/ |
| Wiki page | Knowledge_Ingestion_Search/Customer_Support/SearchEngineOptimization/ |
| Wiki page | Knowledge_Ingestion_Search/Customer_Support/KHub_Onboarding_Guide/ |
| Wiki page | Knowledge_Ingestion_Search/Customer_Support/KHub_Onboarding_Guide/KHub_S3_Datasync_Onboarding/ |
