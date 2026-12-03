# Digital Central - Data Ingestion Pipeline LLD

| Field | Value |
|---|---|
| Type | Quip document |
| ID | MvvxAf7PooY4 |
| Project | Federated KB |
| Words | 8540 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- 1.1 Problem Statement
- 1.2 Glossary
- [💬](#comment-1)1.3 Functional Requirements
- 1.4 Non-Functional Requirements
- [💬](#comment-9)1.5 Scope
- 1.6 Assumptions
- 2.1 High Level Architecture Diagram
- 2.2 Onboarding Data Sources
  - 2.2.1 Detailed Architecture Diagram - Data Source Onboarding Flow
  - 2.2.2 Service Registry DynamoDB Stream
  - 2.2.3 Data Connector Lambda - Data Source Onboarding Implementation
  - 2.2.4 Asset Ingestion Data Store
- 2.3 Connecting to Data Sources
  - 2.3.1 Data Connector Lambda - Data Source Fetching Implementation
  - 2.3.2 Alternate Solution 1 - EC2 Data Connector Service
  - 2.3.3 Alternate Solution 2 - Multiple Data Connector Lambdas and SQS Queues
  - 2.3.4  [💬](#comment-31)Periodic Invocations to Data Connectors
  - 2.3.5 Data Refresh Implementation
  - 2.3.6 Data Refresh Optimization
  - 2.3.7 Raw Data Storage
- 2.4 Orchestrating Data Processing
  - 2.4.1 Detailed Architecture Diagram - Invoking Data Processing
  - 2.4.2 Processed Data Storage
  - 2.4.3 Orchestration Mechanism
  - 2.4.4 Ingestion Manager Lambda Implementation
  - 2.4.5 Data Synchronizer \(Formerly Post Ingestion\) Lambda Implementation
- 3.1 List of New Infrastructure to Build
  - 3.1.1 Task Breakdown Full Details
- 4.1 Manual Uploads to Trigger Data Ingestion
  - References
  - Change Log
  - Meeting Notes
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
  - Other Comments

## Content

02/11/2025******\- \(Review 2\) **The scope of this meeting is to address concerns on data preparation from the previous meeting and review data processing. Data Processing begins on Section 2.4.  
02/06/2025******\- \(Review 1\) **The scope of this meeting includes the overview, requirements, architecture, and data preparation (up to section 2.3). Orchestrating the data process and task breakdown will be covered in a follow up meeting.
# 1. Overview
This document is a low level design for ingesting data for LLMs (Large Language Models) to reference via knowledge bases. At a high level, RAG (Retrieval Augmented Generation) architecture optimizes LLM responses by referencing information outside of training data, which in this case, is information related to Digital Central.
## 1.1 Problem Statement
Digital Central is building a chatbot using LLMs. This chatbot provides clients a way to navigate through ingested documentation and ask questions about Digital Acceleration. However, LLMs do not have knowledge about Digital Acceleration. When a service onboards to Digital Central, we ask the service owners to provide information about the service as well as references to documentation. We need to build data ingestion pipeline to onboard the client provided data sources, periodically refresh the the data, process the data, and store it into a data store for post processing.
## 1.2 Glossary
* **RAG** - Retrieval Augmented Generation
* **DA** - Digital Acceleration, an org responsible for accelerating digital launches.
* **DC **- Digital Central, a unified platform that contains services under Digital Acceleration org.
* **LLM** - Large Language Model
* **ETL** - Extract, Transform, Load
* **PII **- Personal Identifiable Information
* **KB** - Knowledge base, which is a vector store which can be used by Bedrock agents for information retrieval.
* **SIM ** - Simple issue management
* **DCSR **- Digital Central Service Registry
* **GSI **- Global secondary index
* **DDB **- DynamoDB
* **DLQ **- Dead Letter Queue
* **Training Data** - Anything used to train a LLM to achieve it’s current state. Note that this doesn't include Digital Central related data.
## [💬](#comment-1)1.3 Functional Requirements
* **P0 - **As an ingestion pipeline, data sources can be onboarded for data ingestion.
* **P0 - **[💬](#comment-2)As an ingestion pipeline, data sources can be connected to fetch raw data from Quip and Wikis.
* **P0 - **As an ingestion pipeline, the ingestion status and [💬](#comment-3)metadata must be persisted and accessible.
* **P0 - **As an ingestion pipeline, the ingestion must be configurable to perform ETL on [💬](#comment-4)text based data.
* **P0 - **As an ingestion pipeline, pipeline steps must be modular so that each step can be retried in case of failure modes.
* **P0 - **As an ingestion pipeline, data processing must[💬](#comment-5) sanitize confidential and PII fields.
* **P1****\- **As a DC admin, I must be notified when a data ingestion job [💬](#comment-6)completes.
* **P2 - **As an ingestion pipeline, if some processed data becomes irrelevant, it can be deleted and have knowledge bases re-synced.
## 1.4 Non-Functional Requirements
* Data ingestion job metadata must be logged for auditing purposes.
 * Examples of metadata includes uploader alias and file type.
* Data ingestion job must be cost optimal.
* [💬](#comment-7)[💬](#comment-8)Data ingestion job should support at minimum 5 document links per onboarded service.
* Data ingestion job should support refreshing 100+ data sources.
## [💬](#comment-9)1.5 Scope
**1.5.1 In Scope  
**
* [💬](#comment-10)Onboarding data sources (i.e. Service Information and documentation URLs) from DCSR.
* Refreshing onboarded data sources.
* Retrieving raw data from data sources.
* For data sources that require a connection, Wikis and Quips are in scope.
* Data processing formats only textual data.
**[💬](#comment-11)1.5.1 Out of Scope  
**
* For data sources that require a connection, SIMs, logs, and codebases are out of scope.
* Data transformation, such as chunking and transformation to text embeddings or multi-model embeddings is out of scope.
* Processing images is out of scope.
* Data processing implementation is out of scope as this doc covers the infrastructure to support it.
## 1.6 Assumptions
* There is existing documentation on specific DA services which can be found on [💬](#comment-12)Wikis and quips.
* References to documentation for services onboarded onto Digital Central can be retrieved from Digital Central Service Registry DynamoDB table.
* [💬](#comment-13)Service documentation is not frequently updated. As a P0, data fetching will be performed weekly to check for updates.
* Service metadata is not frequently updated.
* DCSR (Digital Central Service Registry) filters DDB streams to determine if the stream qualifies for ingestion.
---
# 2. Proposed Design 
As a key design decision, a data ingestion pipeline should maintain a clear separation of concerns at each step. The objective of this pipeline is to efficiently fetch data, process data, and persist the processed data while ensuring modularity and maintainability. In case of failure modes, each step must be debuggable or can be retried.
​
[💬](#comment-14)Therefore, this pipeline can be modularized into 3 main steps as listed below.
## 2.1 High Level Architecture Diagram
[image: data_ingestion_highLevel2.drawio.png]* **Data Onboarding**
 * When a service is registered to Digital Central via Digital Central Service Registry, a DDB stream is produced and is consumed to onboard data sources.
* **[💬](#comment-16)Data Retrieval**
 * A data connector lambda performs a fetch action against a data source.
 * Data is periodically refreshed by fetching from onboarded data sources.
* **Data Processing**
 * Process and sanitize raw data, and persist processed data.
 * Inform Digital Central admins the status of an ingestion job.
## 2.2 Onboarding Data Sources
Before data can be ingested, data sources must be onboarded for ingestion. This happens when a service is registered onto Digital Central via DCSR (Digital Central Service Registry).
* DCSR owns a dynamoDB table that holds information on metadata for services in Digital Central which includes references to service documentation.
* This DDB stream indicates that a new service has been onboarded to Digital Central or information about some existing service in the form of a DDB record has changed.
* A data source exists as URLs to service documentation.
* Service information exists in the form of a JSON object from the DCSR DDB stream.
### 2.2.1 Detailed Architecture Diagram - Data Source Onboarding Flow
[image: dc_data_ingestion_v5.drawio.png]* Service Registry Stream  
**Section 2.2.2**
* DataConnectorLambda  
**Section 2.2.3**
* AssetIngestionTable  
**Section 2.2.4**
* Raw Asset Data bucket  
**Section 2.3.7**
* DLQ  
**Section 2.3.1**
​
### 2.2.2 Service Registry DynamoDB Stream
**DCSR DDB Table Schema **
Referenced from - Digital Central: Service Registry Backend \(Work in Progress\) [Quip doc Ub69AXYIF9hK]

```
Partition:          String          // Partition Key, Format: {ApplicationType}#{ApplicationSubType}#{hash}  
ApplicationId:      String          // Sort Key, could be {UUID}#{Version}  
                                    // We want to store the version in the sort key because we would had multiple versions to support edits + approvals.  
ApplicationType:    Enum            // Values: Service, UI Application  
ApplicationSubType: Enum            // Values: DC_Tenant or DA_External for UI, REST, GraphQL, EVENT_DRIVEN etc for Service  
ApplicationName:    String  
ShortDescription:   String          // 250 characters max.  
LongDescription:    String          // Rich text, converted to JSON by front-end framework we use for a rich text editor  
ConsoleType         Enum            // Enum with values: Management Console, Analytics Dashboard, Configuration Tool, etc  
                                    // This field will only exist for UI items, and can be used to create a sparse GSI for querying specific kinds of UI tools  
PrimaryDomain:      Enum            // Values: Subscription, Marketing, Data, Catalog, etc  
SecondaryDomain:    Enum            // Values: Subscription, Marketing, Data, Catalog, etc  
UseCases:           List  
Ownership:          Map             // Contains ownership details such as Email, CTI, Slack channel  
TenantApplicationMetadata: Map      // Only for UI and DC_Tenant  
ExternalDocumentation: List         // List of links to external documentation  
ExternalResources:  Map             // Additional external links.   
                                    // Relevant for services to store links (eg. to coral divers), but UI tools could use it too  
ApprovalStatus:     Enum            // Values: Pending Approval, Rejected,   
IsTestData:         Boolean         // An optional flag we might use to identify records created via the Admin console in Beta.  
AuditInfo:          Map             // Contains info such as created by, created at (timestamp), last edited by, last edited at (timestamp)
```
From this schema, the following fields are useful for data ingestion...
* **ExternalDocumentation** contains a list of URLs to service documentation such as quips, wikis, or other. These URLs tell the data connector lambda where and how to fetch data.
* **ApplicationType, ApplicationSubType, ShortDescription, LongDescription, PrimaryDomain, SecondaryDomain, UseCases, **and** Ownership**, contains relevant information about the onboarded service that is useful to the knowledge base. This data can be persisted directly into the raw asset data S3 bucket.
* **Partition **can be used as a sort key for the asset ingestion store.
* **ApprovalStatus **determines if the record is ready for data ingestion. Only approved records should be ingested. Knowledge bases should not reference non-approved services.
* **IsTestData **is useful for branching knowledge bases. A prod knowledge base should not contain non-prod data.
### 2.2.3 Data Connector Lambda - Data Source Onboarding Implementation
The **DataConnectorLambda **is responsible for onboarding data sources and fetching from the data sources. For data source onboarding, this lambda consumes DCSR streams and classify the stream into asset metadata. The assumption is that at the DCSR layer, streams will already be filtered for approved services only.
​
This lambda must perform the following for the data source onboarding strategy...
* Parse DCSR DDB streams into service documentation URLs and service information.
* Persist service information into raw asset data S3 bucket.
* Write service information metadata to asset ingestion DDB with `READY\_TO\_PROCESS` ingestion status.
* [💬](#comment-18)Normalize URLs.  
The example below is a use case where normalizing is useful.  
**Raw URL** - [wiki: DCCS / LaunchAcceleration]  
**Raw UR**L -  [wiki: DCCS / LaunchAcceleration]  
**Raw URL **-  [wiki: DCCS / LaunchAcceleration]  
**Normalized URL** - [wiki: DCCS / LaunchAcceleration]
* [💬](#comment-19)Hash the normalized URLs with SHA-256 hash algorithm to ensures the length will always be 64 bytes. DDB primary key has a size limit of 2048 bytes and sort key with a size limit of 1024 bytes.
* Write documentation URLs as a data source with the full URL as a field into the asset ingestion store DDB with `PENDING` ingestion status.
Refer to **Section 2.3** for post onboarding data retrieval from data sources.
​
**Ingestion Status Enums**

```
[💬](#comment-20)PENDING,                      // Data asset is onboarded  
READY_FOR_RETRIEVAL,          // Data asset is ready for retrieval  
NOT_READY_FOR_INGESTION,      // Data ingestion has not been built yet for this asset type  
READY_TO_PROCESS,             // Data ingestion is available for this data asset.  
PROCESSING,                   // Data is processing  
[💬](#comment-21)PROCESSED,                    // Data processing is finished  
READY_TO_SYNC,                // Data is transformed and ready to be synced to knowledge bases.  
KB_SYNCED,                    // Data is synced successfully  
FAILED,                       // Ingestion process failed  
```
**[💬](#comment-22)Sequence Diagram for DCSR Stream Consumption  
**
[image: dc_data_onboard_v3.png]​
### 2.2.4 Asset Ingestion Data Store
A suitable data store for an asset ingestion store use case is **DynamoDB**.
**Pros**
* Flexible schema allows for storing varying asset types such as Wiki links, Quip links, and service information.
* Global secondary indexes can be created for efficiently querying by ingestion status.
**Cons**
* DDB queries are simple key based and complex queries are inefficient.
* Primary keys have a 2048 byte limit.
* Sort keys have a 1024 byte limit.
The assumption is that write requests are infrequent as new entries are added only when services are onboarded to DC. Scheduling data ingestion jobs make DDB traffic predictable. Key based querying and GSI make efficient reads for data assets by type or status.
​
The schema and GSI were determined based on the following query patterns.
* Data refresh lambda must efficiently query for all data sources by asset type.
 * **GSI **- assetTypeIndex  
**PK **- assetType  
**SK **- serviceId
* [💬](#comment-23)Data connector lambda must ensure that there are no duplicate sources when persisting records.
 * **SK **- source: hashed URLs or partition from DCSR
* Post ingestion lambda to query for all assets the were ingested to notify Digital Central admins.
 * **GSI **-workflowIndex  
**PK **- workflowId  
**SK **- ingestionStatus
* **\(Future Enhancement\) **- Data sources that are not ready for ingesting can still be persisted into the Data Asset Store DDB. We do not restrict the type of URLs a client provides. But once ingestion is ready for new data sources, data assets that were not ready for process should be queryable to start ingestion.
 * **GSI **- statusIndex  
**PK **- ingestionStatus  
**SK **- ingestionDate
* **\(Future Enhancement\) **- Admin portal to display ingestion status of all data assets for monitoring or debugging purposes.
 * **GSI **- statusIndex  
**PK **- ingestionStatus  
**SK **- ingestionDate
* **\(Future Enhancement\) **- Admin portal to display all assets owned by the service owner.
 * **PK **- serviceId  
**SK **- source
​
**Primary Key**
The primary key is the serviceId without the version number from the DCSR stream. This serves as an identifier to map services to assets.
​
**Type Enums**

```
WIKI,                       // Wiki links for web crawling/scraping  
QUIP,                       // Quip API execution  
[💬](#comment-24)SERVICE_INFO,               // Client persisted info when registering to DCSR  
OTHER,                      // Asset types that are not ready for ingestion.
```
**Sort Key**
The sort key is either the partition key value from the DCSR stream or a normalized SHA-256 hashed URL. The hashed URL helps for deduplication as sort keys become comparable. Hashing ensures that the sort key size limit of 1024 bytes is not exceeded and that the hashed URL is always 64 bytes. However, hashing is irreversible so we will still need to store the full URL in another field. A DDB item (PK, SK, and other fields) has a maximum size of 400Kb which is more than enough to support storing full URLs. A drawback is that the sort key is not human readable and therefore hard to query, but there is no use case for querying individual items.
​
**AssetIngestionStore Schema**

```
serviceId    (PK)   : String      // ApplicationId from DCSR stream without version  
source       (SK)   : String      // Partition from DCSR stream or hashed URL.   
assetType           : Enum        // [💬](#comment-25)Type of asset such as WIKI, QUIP, SERVICE_INFO, etc...  
fullURL             : String      // Full URL of the data source only for WIKI and QUIP asset types.  
ingestionDate       : Timestamp   // Last time this asset attempted ingestion.  
rawDataS3Key        : String      // Location of the raw data  
processedDataS3Key  : String      // Location of the processed data  
ingestionStatus     : Enum        // Determined by specific steps in the pipeline.  
workflowId          : String      // This allows mapping what workflow was used for ingestion  
fetchTimeInMs       : Number      // Time taken to fetch from data source  
metadata            : Map         // Optional data such that could be useful for auditing or ingestion. 
```
**AssetIngestionStore Global Secondary Index \(GSI\)**

```
assetTypeIndex     (GSI name)     // Query by asset type for Data Refresh.  
assetType          (PK)            
serviceId          (SK)  
-------------------------  
statusIndex        (GSI name)     // Optional future enhancement to query ingestion statuses for debugging/monitoring purposes.  
ingestionStatus    (PK)  
ingestionDate      (SK)  
-------------------------  
pDataIndex         (GSI name)     // Override ingestion status when processing.  
processedDataS3Key (PK)            
serviceId          (SK)  
-------------------------  
workflowIndex      (GSI name)     // Query all assets by workflow  
workflowId         (PK)            
ingestionStatus    (SK)
```
​
## 2.3 Connecting to Data Sources
For connecting to data sources, the **DataConnectorLambda** can be used for fetching data from a data source and persisting it in the raw asset data S3 bucket. This lambda follows a strategy pattern that can be extendable to support multiple types of data sources such as APIs, web crawlers, and as a future enhancement - AWS service integrations (DynamoDB, S3, RDS, etc...).
​
### 2.3.1 Data Connector Lambda - Data Source Fetching Implementation
A data connector fetch strategy must perform the following for **happy path**.
* **\(Refresh\)** Validate invocation from DataRefreshLambda or  
(**Onboarding\) **Consume event from DCSR stream.
* Parses the event to get the full URL.
* [💬](#comment-26)[💬](#comment-27)Performs fetch strategy. (i.e. Quip API execution or Wiki crawling).
* Persist raw data in the raw asset data S3 bucket.
* Update status field of the [💬](#comment-28)failed asset in Asset Ingestion Store table with `READY\_TO\_PROCESS` status.
A data connector fetch strategy must perform the following for **failure mode**.
* **\(Refresh\)** Validate invocation from DataRefreshLambda or  
(**Onboarding\) **Consume event from DCSR stream.
* Parses the event to get the full URL.
* Performs fetch strategy. (i.e. Quip API execution or Wiki crawling).
* If fetching fails, send this event message to the DLQ.
* Update status field of the failed asset in Asset Ingestion Store table with `FAILED` status.
​
**Handling Failure Modes**
If DataConnectorLambda fails to fetch from a data source, it will push the failed message to a **DLQ** (Dead Letter Queue).
The advantages of having a DLQ are...
* [💬](#comment-29)The message that contains the asset record used to fetch from a data source is not loss.
* Failed messages can be retried.
* Retry criteria is configurable.
* CloudWatch alerts and monitor dashboards can be created to help with debugging.
CloudWatch alarms can be configured to monitor breaches in the failure threshold. This notifies to developer evaluate the DLQ and perform debugging steps as necessary.
​
**Sequence Diagram for Fetching from Data Sources  
**
[image: dataConnector_revised.png]​
### **2.3.2 Alternate Solution 1 - EC2 Data Connector Service**
Instead of subscribing to a SQS, the DataConnectorLambda can also be invoked from an AssetIngestionStore DDB stream. The DDB stream tells us the URLs to fetch. For periodic refreshes, a scheduled invocation from event bridge can be used to invoke the DataConnectorLambda. This tells the lambda to query for URL asset types and fetch them. However, a drawback is that lambdas timeout after 15 minutes. [💬](#comment-30)This is not scalable as a single lambda can not fetch thousands of URLs because network calls and web crawling can cost a significant amount of time.
​
As an alternate solution, an EC2 instance can be used to run data fetch jobs.
**Pros**
* No hard timeout for running ingestion jobs.
* Allows for consolidating the ingestion job into a single service.
**Cons**
* More maintenance as EC2 instances require configuration (i.e. Auto Scaling policies and memory configuration).
* This instance will always be running although the ingestion job is not frequent.
Mature Java libraries such as Spring Batch can be used to consolidate the ingestion job. Spring Batch is a framework that offers ingestion state management (Start, Stop, Restart), chunk based data processing, parallel processing, and retry configurations. However this is not a recommended solution because it becomes a single point of failure for an ingestion job if the instance crashes.
​
### **2.3.3 Alternate Solution 2 - Multiple Data Connector Lambdas and SQS Queues**
Over time, as data fetching solutions evolve, having separate lambdas to handle them is preferred as it follows the principle of single responsibility so that we do not over complicate a single lambda. However, with multiple types of lambdas, there also needs to be multiple SQS queues that these lambdas can be subscribed to. This can concur more cost and creates more maintenance for developers. For our use case, a single lambda with two branching fetch strategies is sufficient. We can always start with a single lambda and scale to multiple lambdas with different functionality when the ingestion job evolves to support more complex data sources.
### 2.3.4  [💬](#comment-31)Periodic Invocations to Data Connectors
[image: dc_data_ingestion_v4.drawio (1).png]* Event Bridge   
**Section 2.34**
* DataRefreshLambda   
**Section 2.3.5**
* (Optional) SQS  
**Section 2.3.6**
To ensure that data is always up to date, the **DataRefreshLambda** must be invoked periodically. To achieve this, **Event Bridge** can be used to schedule periodic invocations to this lambda.
**Pros**
* Event bridge provides out of the box of integration with Lambda functions.
* Scheduled events limits the number of data connector lambda invocations to a defined number. This helps prevents burst in lambda invocations and traffic is predictable.
* Having another lambda for responsible for querying data sources and pushing to SQS follows the same pattern as data onboarding.
**Cons**
* Knowledge bases will not provide real time context as data fetching is polled and not subscribed.
The assumption is that documentation, wikis and quips are not frequently updated and therefore knowledge bases do not necessarily benefit from real time updates. Even if the data sources are updated, the updated information may not necessarily be related to service documentation.
​
The timing of the scheduled event is experimental and should be adjusted based on ingestion output trends. If data sources are infrequently updated or is updated with irrelevant information, a data ingestion job should not be frequently scheduled. To start with, data ingestion can be a weekly process.
​
### 2.3.5 Data Refresh Implementation
The **DataRefreshLambda **is the component responsible for querying for data sources and pushing them into the SQS for the DataConnectorLambda to consume. The DataRefreshLambda is to be periodically invoked so that data is still fetched from sources in case of updates. Pushing URL assets to the SQS will allow the DataConnectorLambda, which is subscribed to it, to be invoked.
​
**Sequence Diagram for Refreshing Data  
**
[image: dataRefresh1.png]​
### 2.3.6 Data Refresh Optimization
Having the Data Connector Lambda fetch a single data source per invocation is not optimal. Optimization techniques can be applied to reduce cost.
​
DataRefreshLambda can batch multiple data sources into a single invocation. This formula below calculates how many data sources are sent per batch.

```
Variable Definitions  
----------------------  
Num of Data Sources   | N  
Max Lambda Runtime    | MLR = 900 seconds  
Runtime Buffer        | Rb  = 120 seconds (Adjustable in consideration of cold starts)  
Average Time to Fetch | ATF   
Fetch Buffer          | Fb  = 10% of ATF (Adjustable based on latency trends)  
----------------------  
  
Dynamic Batching Formula  
----------------------  
N = (MLR - Rb) / (ATF + Fb)  
----------------------  
  
Example: Assuming Average Fetch Time of the Data Sources is 5 seconds  
----------------------  
N = (900s - 120s) / (5s + 0.5s)   
N = 141 data sources per invocation for parallel fetching  
----------------------  
  
Max batch size per invocation can introduced based on perf metrics  
(i.e. Heap size, Memory usage trends, etc..)
```
Max Lambda Runtime and Runtime Buffer are defined per Lambda limitations. The time taken fetch a single data source is recorded in the Asset Ingestion Store DDB (**Section****2.2.3**) in the `fetchTimeInMs` field.  Fetching strategies can also be ran in parallel to optimize runtime as Lambdas have a 15 minute runtime.
​
A SQS is not required in the beginning when there is a low number of data sources. DataRefreshLambda can directly invoke DataConnectorLambda with smaller batch sizes. SQS can be introduced if a more controlled retry policy is required or the number of data sources increases significantly.
​
### 2.3.7 Raw Data Storage
The purpose of having a raw data store is that it provides a breakpoint. Having a raw data store decouples data fetching and data processing. The benefit of decoupling is that it prevents creating a****point of failure for an ingestion job. A suitable choice for a raw data store is **S3**.
**Pros**
* Achieves separation of concerns by decoupling fetching and processing data by acting as a breakpoint in between.
* Raw data can be replicated into backups.
* Data connectors and data processors can scale independently.
* Data connectors and data processors can handle failure modes separately.
* S3 lifecycle rules to delete objects after processing.
**Cons**
* Additional cost for storing raw data. But this can be mitigated by configuring lifecycle rules for object deletion.
* Increases complexity to maintain another bucket.
Currently, there is no use case to keep the raw data after processing has been completed. However, keeping raw data could be useful when executing processing against different [💬](#comment-32)data transformation strategies without the need to fetch again. Different transformation strategies are experimental and could provide a more accurate knowledge base. But for the initial launch, we can utilize S3 lifecycle rules to delete items in the raw asset data bucket post processing.
​
**Paths for Onboarding Workflow and Refresh Workflow**
To optimize for batch processing, the prefix of the path should either be `onboarded` or `refreshed` to allow the data processor to start a workflow (**Section 2.4.2**)
* [💬](#comment-33)[💬](#comment-34)`/raw\_asset\_data/onboarded/{serviceId}.txt`
* `/raw\_asset\_data/refresh/{serviceId}.txt`
​
## 2.4 Orchestrating Data Processing
After fetched data has been persisted into the raw asset data S3 bucket, data processing can begin. Data processing is the steps to structure and sanitize data into a transformable format. The goal of data processing is to move data from the **raw** asset data s3 bucket to a **processed** asset data s3 bucket.
### 2.4.1 Detailed Architecture Diagram - Invoking Data Processing
[image: dc_data_processing_v2.drawio.png]* Processed Data Bucket  
**Section 2.4.2**
* Step Function  
**Section 2.4.3**
* Ingestion Manager Lambda  
**Section 2.4.4**
* Post Ingestion Handler Lambda **Section 2.4.5**
### 2.4.2 Processed Data Storage
The purpose of having a processed data store is that is serves as a breakpoint between data processing and data transformation. The advantage of decoupling data processing and transformation is that different transformation strategies can be applied to the processed data without the need of going through the processing steps again such as structuring and sanitization. This data store is responsible for holding processed data only. A suitable data store for this use case is **S3**. The S3 key that references the path of the processed data can be queried from Asset Ingestion Store DDB (**Section 2.2.3**).
​
To support different transformation strategies, data transformers should be able to reference specific types of processed data. Examples of processed data types includes text based and multi-model based processed data. The path names of this bucket should reflect the type of data stored, textual or image.
​
**[💬](#comment-36)Bucket Contents**
* `/processed\_asset\_data/{serviceId}.metadata.json`
 * Having a metadata file helps Bedrock agents reference the full URL of the source, application name(s), source type (i.e. Wiki, Quip), and document type to be included in the LLM response.
* `/processed\_asset\_data/{serviceId}-textual.txt`
 * Includes only processed text data.
* `/processed\_asset\_data/{serviceId}-image-{iterator}.{txt, png, or jpg}`
 * **\(P1 or Future Enhancement\) **Image assets is stored in base64 encoding, png, or jpg depending on data transformer limitations.
​
**Considerations**
* Image input max size is 25mb for Amazon Titan Multi Model G1 embedding. Although extracted images from documents should not necessarily be larger than 25mb, if we encounter any image size limitations in the future, image compression can be added into the data processing workflow as an enhancement for the data ingestion pipeline.
### 2.4.3 Orchestration Mechanism
For our use case of processing data into knowledge bases, as a key design decision, data processing steps should be modular, extensible, and can be re-triggered. A suitable orchestration mechanism that supports this use case is **Step Functions**.
​
**[💬](#comment-37)Advantages of using a Step Function**
* A task in a Step Function workflow can be re-triggered in case of failure modes.
* New tasks can be added in a Step Function workflow for extending processing solutions.
* Out of the box orchestration for lambdas that require a separate lambda execution to be finished as a pre-requisite.
* Data transformation and knowledge base syncing can be consolidated into the same workflow as data processing.
​
**Invoking the Step Function**
There are two ways data ingestion starts.
* When a new service is onboarded and approved via DCSR stream.
 * [💬](#comment-38)Only a few files is uploaded to the raw asset data s3 bucket.
* When the Data Refresh Lambda is invoked to refresh all data sources.
 * New files for all data sources are uploaded to raw asset data s3 bucket.
The data processing step function should be invoked when new raw data is persisted, but is not optimal to be invoked per single file upload event. To solve this, we can utilize the prefix of the uploaded object in the raw asset data s3.
* `/raw\_asset\_data/onboarded-{serviceId}/...`
 * Workflow is triggered to begin processing files in the onboarded path which is the files of a **newly** onboarded service.
* `/raw\_asset\_data/refresh/...`
 * Workflow is triggered to begin processing files in the refresh path which is all the files from **all** services.
​
### 2.4.4 Ingestion Manager Lambda Implementation
The **IngestionManagerLambda **is responsible for consuming S3 events and determining when to invoke batched data processing by invoking the step function.
​
The criteria to begin processing is when asset ingestion status is either **READY\_FOR\_INGESTION** or **FAILED** status for all assets in either the onboarded folder or refreshed folder based on the event.
* We don’t want to start data processing if an asset is in **PENDING** status as fetching is still in progress.
* If an asset failed fetching, that should not gate data processing as other assets are ready for ingestion. **FAILED** assets are filtered out before processing.
**Sequence Diagram  
**
[image: dc_ingestion_manager_v1.png]​
​
### 2.4.5 Data Synchronizer \(Formerly Post Ingestion\) Lambda Implementation
The **PostIngestionLambda **is responsible for gathering the ingestion status for all the the assets that attempted ingestion. An email notification is created and sent to Digital Central admins with all the asset ingestion metadata.
​
**Sequence Diagram  
**
[image: dc_postIngestion_v1.png]​
​
---
# 3. Task Breakdown
Data preparation (**Section 2.2** and **Section 2.3**) and processing (**Section 2.4**) can be implemented in parallel once the common denominator between these two, Raw Asset Data S3 bucket (**Section 2.2.4**) and the Asset Ingestion Store DDB (**Section 2.2.3**), has been set up.
## 3.1 List of New Infrastructure to Build
|#|**Infra Name**|**Type**|Data Preparation Workstream|Data Processing Workstream|Document Section|
|---|---|---|---|---|---|
|1|Data Connector|Lambda|Yes|No|2.3|
|2|Data Refresh|Lambda|Yes|No|2.3.5|
|3|Ingestion Manager|Lambda|No|Yes|**2.4.4**|
|4|Post Ingestion Handler|Lambda|No|Yes|2.4.2|
|5|Data Processor|Lambda|No|Yes|2.4.2|
|6|Processed Asset Data Store|S3|**No**|**Yes**|2.4.2|
|7|Raw Asset Data Store|S3|Yes|Yes|2.3.7|
|8|Asset Ingestion Store|DynamoDB|Yes|Yes|2.2.3|
|9|Data Ingestion Workflow|Step Functions|**No**|**Yes**|2.4.2|
|10|Failed Fetch DLQ|DLQ|**Yes**|No|2.3.1|

### 3.1.1 Task Breakdown Full Details
Refer to this Link for full task breakdown details - DC - Data Ingestion Pipeline Task Breakdown [Quip doc Qkz8AwyQMqTP]
---
# 4. Potential Enhancements
## 4.1 Manual Uploads to Trigger Data Ingestion
As a potential enhancement, Digital Central admins can upload a single or multiple files to the raw assets S3 bucket from Digital Central’s admin portal.
​
**DigitalCentralService** or a new CLE (Coral Lambda Endpoint) can be leveraged to expose a **POST** endpoint to dynamically generate pre-signed URLs for uploading files to the raw assets S3 bucket.
​
A new lambda will be responsible for processing the CreateAssetUploadUrl request and perform the following.
* Create an entry with TTL in the Asset Ingestion Store DDB table for each URL. The TTL is within the same time range as the Pre-Signed S3 URL expiration.
**Sample Record**

```
{  
   "assetType": "MANUAL_UPLOAD",  
   "sortKey": "filename#uuid",  
   "rawDataS3Key": "raw/data/02-06-2025/filename",  
   "ingestionDate": "02/06/2025",  
   "ingestionStatus": "AWAITING_UPLOAD",  
   "metadata": {  
        "uploaderAlias": "someAlias",  
        "fileExtension": "pdf"  
   }  
}
```
* Create Pre-Signed S3 URLs to be sent back in the response.
This lambda can be supported as an API endpoint in the Digital Central CLE.
​
**API Model**

```
@http(code: 200, method: "POST", uri: "/admin/data/create-asset-upload-url",)  
operation CreateAssetUploadUrl {  
    input: CreateAssetUploadUrlRequest  
    output: CreateAssetUploadUrlResponse  
    errors: [InvalidInputException, DependencyFailureException]  
}  
  
structure FileMetadata {  
    @required  
    fileName: String  
    @required  
    fileExtension: String  
    metadata: StringMap  
}  
  
list FileMetadataList {  
    member: FileMetadata  
}  
  
structure CreateAssetUploadUrlRequest {  
    @required  
    uploaderAlias: String  
    @required  
    files: FileMetadataList  
    expiration: Timestamp  
}  
  
structure PreSignedUrlMetadata {  
    s3Key: String  
    url: String  
}  
  
list PreSignedUrlMetadataList {  
    member: PreSignedUrlMetadata  
}  
  
structure CreateAssetUploadUrlResponse {  
    presignedUrls: PreSignedUrlMetadataList  
}
```
**Pros**
* Uploading files via Pre-Signed URLs allows for secure uploads as pre-signed URLs have an expiry time.
* File uploads happen directly to S3 without the need to pass through some backend service.
* Allows flexibility for setting restrictions such as file size, expiry, and content type.
**Cons**
* File size is limited to a maximum of 5 gigabytes.
* Frontend is responsible for file metadata validation.
The assumption is that manual uploads will be minimal and the file(s) will be less than 5 gigabytes. The type of files expected for manual upload are mainly text based documentation previously stored in local machines.
---
### References
* Digital Central Chatbot Tech Strategy [Quip doc eDvyAjI9C8Bj]
* Digital Central: Service Registry Backend \(Work in Progress\) [Quip doc Ub69AXYIF9hK]
---
### Change Log
|**Date**|**Changes**|
|---|---|
|03/31/2025|Renamed PostIngestionHandler to DataSynchronizer lambda|
|02/17/2025|Notifications is not a requirement|
|02/13/2025|Changed textual.json to textual.txt as Bedrock KB does not accept JSON format.|
|02/11/2025|Moved detailed architecture diagrams into subsections related to it. Revised data processing orchestration section.|
|02/10/2025|Revised DataAssetClassifier section to move responsibilities to DataConnector. Updated Data Processing section 2.4. Added new ingestion status enums. Added cost optimization strategy section 2.3.6. Added task breakdown.|
|02/07/2025|Revised problem statement to convey Business impact. Currently problem statement is too technical and can be moved to lower sections. Updated Data onboarding arch diagram based on feedback. Added section map in arch diagrams to help navigate through details.|
|02/06/2025|Reduced the scope to persisting the proessed data. Data transformation can get complex and is irrelevant to how data was processed. Architecture change to consume DCSR stream from DataConnectorLambda. Change name of sort key to "source".|

---
### Meeting Notes
02/11/2025
* Reviewed Section 2.4 onwards and addressed concerns on previous sections.
* Step Function is not really justifiable for now as the processing steps are simple and well defined. Need to look into how feasible it would be to have this outside of the Step Function for now. This should be worked backwards from what is required to make optimal data transformations.
* Ingestion Manager Lambda to listen to Asset Ingestion Store stream instead of subscribing to S3.
* May require a security team consultation.
* May need another one pager for how we want to handle test data vs prod data.
​
02/06/2025
* Initial review of high level architecture.
* The scope of this document will be up to persisting processed data into the processed data bucket.
* DataClassifierLambda is not needed as filtering can be done at the stream layer.
* DataConnectorLambda to ingest DCSR streams instead of DataClassifierLambda.


## Comments

### Comment Thread 1 {#comment-1}

> 1.3 Functional Requirements

Rainy Jain: Better to have this as a configuration or parameter to tweak later based on future reqs

### Comment Thread 2 {#comment-2}

> As an ingestion pipeline, data sources can be connected to fetch raw data from Quip and Wikis.

Daniel Saw: added scope in Section 1.5

### Comment Thread 3 {#comment-3}

> metadata

Daniel Saw: will add examples below

### Comment Thread 4 {#comment-4}

> text based data.

Daniel Saw: Updated scope to text based data.

### Comment Thread 5 {#comment-5}

> sanitize confidential and PII fields.

Nitish Sekar: Should we also sanitize the scraped data to remove xWiki headers, and non-textual data like URLs? This will help ensure that subsequent parsing and chunking results in relevant data.

Rainy Jain: +1 Also, for PII redaction should we rely on users to not upload any Highly Confidential + document and skip the redaction?

Daniel Saw: That's a good point. I'll note that

There redaction solutions that I want to deep dive before we make that call. That'll be handled separately in a one pager as it's not relevant to the infra.
👍 1

### Comment Thread 6 {#comment-6}

> completes

Daniel Saw: Not a pipeline deploy so we'll need to configure this. I'll add more details below.

### Comment Thread 7 {#comment-7}

> Data ingestion job should support at minimum 5 document links per onboarded service.

Rainy Jain: Lets also add number of documents we are looking to ingest and process and their size

ballparks

Daniel Saw: Sure, will update

### Comment Thread 8 {#comment-8}

> Data ingestion job should support at minimum 5 document links per onboarded service.

Rainy Jain: Lets also add number of documents we are looking to ingest and process and their size

ballparks

Daniel Saw: Sure, will update

### Comment Thread 9 {#comment-9}

> 1.5 Scope

Prashant Brahme: One liner on whether these are out of scope for this document or for the deliverable this year?

Daniel Saw: Yea I can add that. Will update

### Comment Thread 10 {#comment-10}

> Onboarding data sources

Rainy Jain: How this is different from #3

Daniel Saw: Onboarding is when we consume the DCSR stream. Retrieving is when we fetch the data source from the consumed stream. 

Retrieval is used for both onboarding and refresh triggers.

### Comment Thread 11 {#comment-11}

> 1.5.1 Out of Scope

Rainy Jain: Thanks for adding this, clarifies lot of questions.

### Comment Thread 12 {#comment-12}

> Wikis and quips.

Daniel Saw: Added a scope section below to highlight what data sources are in scope and what is not.

### Comment Thread 13 {#comment-13}

> Service documentation is not frequently updated. As a P0, data fetching will be performed weekly to check for updates.

Daniel Saw: Added to data fetching will be performed weekly to check for updates.

### Comment Thread 14 {#comment-14}

> Therefore, this pipeline can be modularized into 3 main steps as listed below.

Daniel Saw: good idea, will add high level diagram.

### Comment Thread 15 {#comment-15}

> 

Prashant Brahme: Thanks for adding this!

### Comment Thread 16 {#comment-16}

> Data Retrieval

Rainy Jain: This could be consumer to streams for processing the data directly from Service Registry but shouldn't we also use this component for data refresh?

Daniel Saw: Yes this is also used for Data Refresh. I forgot to explicitly mention it in the bullet points but its covered in the sections below. Will add a bullet point.

### Comment Thread 17 {#comment-17}

> 

Nitish Sekar: Just to confirm, by "service info raw data" you mean the `metadata.json` files that the KB would consume?

Daniel Saw: No, the metadata.json should belong in the processed bucket. 

This bucket is for raw data only. 

In this case, service info raw data refers to the DCSR stream record values.

Rainy Jain: Then is this info same as the one in asset table, sorry not able to connect this step. Rest diagram is super clear

Daniel Saw: Yes, SERVICE_INFO asset type is what we get from DCSR stream and does not require any sort of fetching. 

the metadata.json Nitish was referring to is specific for how bedrock includes data source URLs in the response.

Rainy Jain: What is the use case for persisting Service Info.

Daniel Saw: DCSR has some valuable fields about the application such as Application Type, name, description, primary domain, secondary domain, etc.

These fields are aggregated into a text file as a SERVICE_INFO asset type

Prashant Brahme: I'm guessing things like ownership? CTI? Office hours etc? These should also be persisted as part of service_info

### Comment Thread 18 {#comment-18}

> Normalize URLs

Daniel Saw: Besides the regex format, It's hard to determine if a URL is actually valid without hitting it. At that point we might as well perform the action along with it. 

To mitigate this the best we can do is normalize it.

### Comment Thread 19 {#comment-19}

> Hash the normalized URLs with SHA-256 hash algorithm to ensures the length will always be 64 bytes. DDB primary key has a size limit of 2048 bytes and sort key with a size limit of 1024 bytes.

Rainy Jain: I think the terminology used in document is ASSET_TYPE which I'm referring to as SOURCE in above comment.

### Comment Thread 20 {#comment-20}

> PENDING,                      // Data asset is onboardedREADY_FOR_RETRIEVAL

Rainy Jain: How the status will change from PENDING to READY_FOR_RETRIEVAL

Daniel Saw: PENDING is when data sources are onboarded from DCSR stream.

READY_FOR_RETRIEVAL is after raw data is persisted into the raw data s3 bucket.

### Comment Thread 21 {#comment-21}

> PROCESSED,                    // Data processing is finishedREADY_TO_SYNC,

Rainy Jain: How they are different?

Daniel Saw: PROCESSED refers to when data is in the processed data bucket. 

READY_TO_SYNC is after all the transformation is done such as vectorization.

### Comment Thread 22 {#comment-22}

> Sequence Diagram for DCSR Stream Consumption

Rainy Jain: putServiceInformation is not clear in terms of why is it needed and what we are persisting.

Daniel Saw: Service Information is 

*ApplicationType, ApplicationSubType, ShortDescription, LongDescription, PrimaryDomain, SecondaryDomain, UseCases,* and *Ownership*,

from the DCSR stream. Will make it clear here.

These are information that we directly receive from DCSR stream and don't have to fetch from some data source.

### Comment Thread 23 {#comment-23}

> Data connector lambda must ensure that there are no duplicate sources when persisting records.

Rainy Jain: If someone wants to update a URL of a wiki/quip which has updated content, what is our ingestion mechanism. At frequency set by us or real time?

Daniel Saw: At a frequency set by us for P0. As P1 or maybe future enhance, I can take a look at options to subscribe to update events.

### Comment Thread 24 {#comment-24}

> SERVICE_INFO

Daniel Saw: This asset type does not requiring fetching from some external data source. 

Service Info is information that we parse from the DCSR stream and can be directly persisted into the raw asset data s3 bucket.

### Comment Thread 25 {#comment-25}

> Type of asset

Nitish Sekar: Should the partition be similar to the DCSR PK, since we might want to tie the DCSR records to the corresponding ingestion records. Based on the current schema, I don't see a way to do that. The PK could be application specific maybe.

With DDB, we want the partitions to be granular enough that the same partition isn't queried often.

### Comment Thread 26 {#comment-26}

> Performs fetch strategy. (i.e. Quip API execution or Wiki crawling).

Tahsin Kazi: Is there a consideration for throttled responses due to the number of requests when scraping?

### Comment Thread 27 {#comment-27}

> Performs fetch strategy. (i.e. Quip API execution or Wiki crawling).

Tahsin Kazi: Is there a consideration for throttled responses due to the number of requests when scraping?

### Comment Thread 28 {#comment-28}

> failed

Tianyu Qi: typo

Daniel Saw: 😅 oops

### Comment Thread 29 {#comment-29}

> The message that contains the asset record used to fetch from a data source is not loss.

Prashant Brahme: Any concerns with max 14 day retention period for DLQ?

Daniel Saw: Hmm, if a message still persists in the DLQ for that long, the fetch functionality itself is probably broken and no amount of retries will fix this. 

This is going to require dev intervention and if we could have this logged in an alert, it can be used for debugging. So it doesn't have to be in the DLQ for long.

### Comment Thread 30 {#comment-30}

> This is not scalable as a single lambda can not fetch thousands of URLs because network calls and web crawling can cost a significant amount of time

Sriram Thirunagari Parthasarathi: Can data refresh just get the list of URL and invoke the data connector lambda for each of it, so that it can be something like a fire and forget kind of a mechanism but the tradeoff for that would be multiple invocations of lambda would be needed, N invocations fro N urls.

oh nvm, this is only writing to the sqs.

### Comment Thread 31 {#comment-31}

> Periodic Invocations to Data Connectors

Daniel Saw: Will bring it up in office hours to determine priority.

From Product office hours, this is P0.

### Comment Thread 32 {#comment-32}

> data transformation strategies

Prashant Brahme: Can you give examples?

Daniel Saw: Based on meeting conclusion, this is now out of scope. But essentially these strategies determine how to store data. 

i.e. Semantic chunking, hierarchical chunking, standard chunking.

Also for embedding it could it text model or multi model (text and pictures).

A data transformer follows one of these strategies and a different strategy may be better for different use cases.

### Comment Thread 33 {#comment-33}

> /raw_asset_data/onboarded/{serviceId}.txt

Tahsin Kazi: Would all documents be stored in .txt format. If so, how does the Markdown formatting in wiki's translate to .txt in terms of retaining relevant context?

Daniel Saw: That'll be handled in the Data Processor. The assumption is that all the fetched data is just in plain text.

This decouples fetching and processing logic.

### Comment Thread 34 {#comment-34}

> /raw_asset_data/onboarded/{serviceId}.txt

Tahsin Kazi: Would all documents be stored in .txt format. If so, how does the Markdown formatting in wiki's translate to .txt in terms of retaining relevant context?

Daniel Saw: That'll be handled in the Data Processor. The assumption is that all the fetched data is just in plain text.

This decouples fetching and processing logic.

### Comment Thread 35 {#comment-35}

> 

Phyllis Jin: curious, what if there are two uploads where the second upload is triggered when the first is not finished yet?

Daniel Saw: Nothing will happen as the criteria to invoke the step function has not been met. 

We know the serviceId from the upload event which allows us to query DDB for assets with the serviceId. 

The record has a field for ingestion status. 

Only if the ingestion status is READY_FOR_PROCESS for all the data sources, then the step function will be invoked.

Phyllis Jin: Makes sense. My follow up questions are:

1. How to hold the second event till the first processing finished?

2. curious what is the primary key of the query ingestion status table?

Daniel Saw: 1. Ah I see your point. Let me think a bit more about that but as a naive solution, we can add delays. 

2. Primary key is serviceId which is coming from DCSR stream.

Prashant Brahme: Why can't 2 state machine executions run in parallel for the same service id?

Sriram Thirunagari Parthasarathi: Instead IngestionManagerLambda querying the DDB table after the S3 event from raw storage, can we process the DDB stream from the AssetIngestion table itself ?

Phyllis Jin: To Prashant, I guess we don't want the old version to override new version if it delayed in processing.

Sriram Thirunagari Parthasarathi: Do we notify the DC Admin if something fails with the ingestion as well ?

Daniel Saw: That would great as it'll simplify things if its possible. Will take a look but if it isn't we'll have to use this lambda to gate Step Function invocations.

Phyllis Jin: Is this Lambda subscribing to ingestion status DDB stream?

Daniel Saw: Yes, the email template i'll cover in a one pager, but the email should contain all info from the ingestion job.

This lambda is not subscribed to anything. Its the last component of the step function and if its triggered it means all ingestion statuses in the DDB is up to date.

### Comment Thread 36 {#comment-36}

> Bucket Contents

Nitish Sekar: FYI for the KB to correctly consume the processed data, the filenames should be as follows:

Text file: `{fileName}.{extension}` 

Metadata: `{fileName}.{extension}.metadata.json`

Example:

`Digital Central Tenets.pdf`

`Digital Central Tenets.pdf.metadata.json`
👍 1

Also, textual data can't be in JSON format: [AWS docs: knowledge-base-ds]

Daniel Saw: Good call out. Will note it here

### Comment Thread 37 {#comment-37}

> Advantages of using a Step Function

Derrick Loke: What are the advantages of using a step function over an SQS between IngestionManagerLambda and DataProcessorLambda?

### Comment Thread 38 {#comment-38}

> Only a few files is uploaded to the raw asset data s3 bucket.

Prashant Brahme: Will it process only the `net new` files or all the files associated with the application/service?


### Other Comments

> Thread 1

Tianyu Qi: is the AssetIngestionTable for storing job records? If yes, then is this QUERY or another WRITE?

If there are other fields for this table, a scheme might help to understand the role of the table.

nvm, it's in later sections

---

> Thread 2

Daniel Saw: I was thinking either hashed URL or DCSR partition because DCSR provides valuable information for the KB with service information. That can directly stored into S3. Since its not a URL I was thinking of using the partition.

---

> Thread 3

Tianyu Qi: Are we simply creating a new folder here for the new service?

Daniel Saw: Not by service. I was thinking by asset type (i.e. Wiki, Quip, other)

---

> Thread 4

Tianyu Qi: A comparison between the options can be helpful. (I'm new to all of them.)

---

> Thread 5

Tianyu Qi: What is the benefit of having an SQS in the middle if one lambda can call the other lambda directly?

Daniel Saw: Having a SQS is useful for scalability. 

When we need to refresh data, there should be some queue that we can push data sources to. 

Without a queue, we'll need to process all data sources in a single invocation. 

Or we can have complex solutions such as batch processing by processing a certain set of URLs at a time. But its hard to determine if one URL contains data with the size of thousands of Kb vs if one URL contains maybe 100 bytes of data.

I think SQS provides the best solution as a hosted queue which Data Connectors can subscribe.

---

> Thread 6

Phyllis Jin: We should be more careful about the invocation. I discussed with Nitish on it for the data parity in his design doc. Since AdminHub user will submit data in Prod, and even though we add an approval to validate the input, but we can't reply on human actions. 

Additionally, users only provide links, but the updates on the content itself do not need approval. I think it would be helpful to introduce data validation in the workflow

---

> Thread 7

Daniel Saw: See if I can remove this lambda and let DataConnector handle this

---

> Thread 8

Daniel Saw: Base on meeting conclusion, data transformation is going to be out of scope for this doc so this will be covered in another doc

---

> Thread 9

Daniel Saw: Sounds good, will add that section below.

---

> Thread 10

Daniel Saw: Ideally it should, but this is now out of scope and will be covered by data transformation.

---

> Thread 11

Daniel Saw: good idea, will add high level diagram.

good idea, will add high level diagram.

---

> Thread 12

Rainy Jain: Digital Acceleration :)

---

> Thread 13

Rainy Jain: Is KB sync in scope?

Daniel Saw: Not in scope particularly for this doc, but will be part of the step function. I want to work backwards from data transformation to determine when KBs should be synced.

Prashant Brahme: is there an API vended out to sync KB to data sources?

Daniel Saw: Need to look into it, but I think Bedrock agent API does. Will investigate

Nitish Sekar: There are APIs for it. It'll be covered in my doc re: the KB

---

> Thread 14

Prashant Brahme: super nit: Maybe use ClientX as that's the team name.

---

> Thread 15

Nitish Sekar: Correction: DDB Stream or (probably) Kinesis stream

Daniel Saw: Good catch, will update here

---

> Thread 16

Rainy Jain: How are we getting events in SQS?

Daniel Saw: Ah I didn't update this. SQS is not required for now as I don't see URL sizes to be large. Will update this diagram.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | Ub69AXYIF9hK |
| Quip doc | Qkz8AwyQMqTP |
| Quip doc | eDvyAjI9C8Bj |
| Wiki page | DCCS/LaunchAcceleration |
| Wiki page | DCCS/LaunchAcceleration/ |
