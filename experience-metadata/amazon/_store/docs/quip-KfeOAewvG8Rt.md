# Digital Central: Service Documentation Ingestion LLD

| Field | Value |
|---|---|
| Type | Quip document |
| ID | KfeOAewvG8Rt |
| Project | RAGAS gate (linked) |
| Words | 4737 |
| Depth | 1 |
| Found from | FXnSALyZD6X0 / BPe4Ay4coRg1 / EkKGAIhVeTYR |

## Outline

- 1. Introduction
  - 1.1. Functional Requirements
  - 1.2 Non Functional Requirements
  - 1.2. Scope
  - 1.3. Out of Scope
- [💬](#comment-4)2. Proposed Architecture Diagram
- 2.1. Other Options
  - 2.1.1. Alternative 1: Using Data Ingestion Pipeline [Quip doc MvvxAf7PooY4: Digital Central Data Ingestion Pipeline LLD]
  - 2.1.2. Alternative 2: Direct Repository Polling
- 3. Component Details and Implementation Options
  - 3.1. Implementation Options
  - 3.2. Markdown Processing Libraries Comparison
  - 3.3. How to fetch Data from Code Repository
  - 3.4. Metadata Index \(Work in Progress)
- 4. Error Handling and Recovery
  - Appendix 1: Task Breakdown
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
  - Other Comments

## Content

## 1. Introduction
This Low-Level Design (LLD) document provides detailed technical specifications for the Documentation Ingestion System. The system automatically ingests [💬](#comment-1)documentations from [internal link removed: code] repositories into an Amazon S3 Bucket when changes containing new documentations or changes in existing Documentations are merged in Code Repository Containing Documentations, making them available for Service Documentation Website of Digital Central. The main Use Case is for Storing the Documentations to the S3 is to Sync it with Parker (Digital Central ChatBot) KB.
### 1.1. Functional Requirements
**1. \[P0\] Automated Document Ingestion**
• System must automatically ingest Markdown documentation from [internal link removed: code] repositories into an Amazon S3 Bucket
• Ingestion must be triggered when changes containing new documentation or modifications to existing documentation are merged in the Code Repository
​
2. **\[P0\] CRUX Integration**
• System must integrate with CRUX (Amazon's internal code review system) to receive notifications when code reviews are merged
3. **\[P0\] Markdown Processing**
• System must process and parse [💬](#comment-2)Markdown files from the code repository.
• Must maintain the integrity and formatting of the original documentation
​
4. **\[P0\] Metadata Extraction and Storage**
• Must extract metadata from documents if present (title, author, last modified date, etc.)
• Must store metadata in a queryable format to support retrieval operations
​
5. **\[P0\] Version Management**
• Must track document versions to maintain history of changes
• Must ensure the latest version is readily identifiable
### 1.2 Non Functional Requirements
1. **\[P0\] Error Handling and Recovery**
• Must implement robust error handling for API failures, processing errors, and storage issues
• Must provide logging and monitoring for troubleshooting
​
2. **\[P1\] Search Capabilities**
• Should support searching documents by title, author, and content
• Should provide efficient query patterns for common access scenarios
3. **\[P1\] Performance Optimization**
• Should process document batches efficiently to stay within Lambda execution time limits
• Should optimize memory usage for handling large repositories
4. **\[P1\] Scalability**
• Should scale automatically with the volume of documentation changes
• Should handle repositories of varying sizes without performance degradation
### 1.2. Scope 
* Ingesting Documents from Code Repository to S3 Bucket after a CR is merged.
* All the documents getting ingested are Markdown files.
* Edits in the Code Repository is taking place only through CRUX.
* [💬](#comment-3)Initially the Code Repository is empty and is not having any Documentations.
### 1.3. Out of Scope
* Syncing the S3 bucket with the KB of Parker.
## [💬](#comment-4)2. Proposed Architecture Diagram
[image: image.png]**A brief of how the overall flow will look like:**
1. As soon as a CR is merged. And pipeline build will take place, then direct s3 bucket deploy will take place using the CDK into the rawAssetDataStore s3 bucket.
​
2. Ingestion Manager Lambda will subscribe to events from rawAssetDataStore s3 bucket. And as soon as any change happens to the bucket it will trigger the Lambda whose job would be to create an entry into the AssetIngestion Store ddb to Store MetaData.
​
3. Data Ingestion Manager will then trigger the Step Function. Which has two lambdas in it: Data PreProcessor(for storing the files along with the Meta Data into the service documentation data store s3 bucket) and Data Sync lambda(for doing the KB sync for the Parker).
## 2.1. Other Options
### **2.1.1. Alternative 1:** Using Data Ingestion Pipeline [Quip doc MvvxAf7PooY4: Digital Central Data Ingestion Pipeline LLD]
**Description:** We currently have a Data Ingestion Pipeline when a service onboards to Digital Central, we ask the service owners to provide information about the service as well as references to documentation. We have build data ingestion pipeline to onboard the client provided data sources, periodically refresh the data, process the data, and store it into a data store for post processing.
​
**[💬](#comment-5)Proposal:**
* We should reuse the existing AssetIngestion Store from Data Ingestion Pipeline and do necessary changes to the Data Store as required for Service Documentation. As this way we will be able to reuse the Ingestion Manager and Data Sync lambda from Data Ingestion Pipeline with [💬](#comment-6)some refactoring of the existing code. To do the KB sync up from the S3 bucket.
* We should use DataIngestion Manager Lambda from Data Ingestion Pipeline to subscribe to s3 events from rawAsset Bucket. And to store meta data to assetIngestion DDB.
* We are also reusing the step function from Data Ingestion Pipeline.
### 2.1.2. Alternative 2: Direct Repository Polling
**Description**: Periodically poll the code repository for changes instead of using event-driven notifications.
**Pros**:
* Simpler integration with code repository
* Less dependent on external notification systems
**Cons**:
* KB for Parker will not be in Sync with new Documentation Changes
* Unnecessary processing when no changes have occurred
**Decision**: Rejected in favor of the event-driven approach for better performance and resource efficiency.
## 3. Component Details and Implementation Options
[image: image.png]​
### 3.1. Implementation Options
##### 3.1.1. Option 1: AWS Lambda Function \(Selected\)
**Description**: Implement as a Serverless Lambda function triggered by a subscribed notification from s3.
**Pros**:
* Serverless, no infrastructure management
* Auto-scales with the volume of notifications
* Pay-per-use cost model
* Simple integration with SNS
**Cons**:
* 15-minute execution time limit
* Cold start latency
* Limited local state storage
**Mitigation Strategies**:
* Process individual files or small batches to stay within time limits
* Use provisioned concurrency to reduce cold start impacts
* Use Step Functions for complex orchestration if needed
##### 3.1.2. Option 2: Amazon ECS with Fargate
**Description**: Run as a containerized service on ECS with Fargate.
**Pros**:
* No execution time limits
* More compute resources available
* Better suited for complex processing
**Cons**:
* Higher cost than Lambda for intermittent workloads
* More complex infrastructure management
* Requires additional scaling configuration
##### 3.1.3. Option 3: EC2 Instance
**Description**: Traditional EC2 deployment with an instance listening to SNS.
**Pros**:
* Complete control over environment
* No execution time limits
* Can handle very large repositories
**Cons**:
* Highest management overhead
* Always-on cost model
* Requires manual scaling
##### 3.1.4. Option 4: Hybrid Lambda/Step Functions Approach
**Description**: Use Lambda for metadata operations and Step Functions for orchestrating complex storage operations.
**Pros**:
* Better handling of complex workflows
* More robust error handling
* Can manage long-running operations
**Cons**:
* Increased architectural complexity
* Higher cost
* Additional service dependencies
#### 3.1.5. Selected Approach 
**AWS Lambda Function** is selected for Documentation Ingestion due to its serverless nature, automatic scaling, and cost-effectiveness for event-driven workloads. The documentation changes are expected to be intermittent, making Lambda's pay-per-use model ideal.
Note: we will be using DataPreprocessor lambda from DataIngestion Pipeline for this as discussed above.
#### 3.1.7. Future Enhancement's \(If Lambda TimeOut is met\) 
1. **Option 1: Implement Batching**
• Process files in batches of 500-1000 per Lambda invocation
• Use SQS to manage the processing queue
• Have a coordinator Lambda that identifies changed files and enqueues them
2. **Option 2: Switch to Step Functions**
• Use AWS Step Functions to orchestrate the workflow
• Break down processing into multiple Lambda functions for different stages
• This allows for better error handling and retry mechanisms
​
3. **Option 3: Consider ECS with Fargate**
• As mentioned in your alternative options, ECS with Fargate might be more
suitable for larger workloads
• No execution time limits compared to Lambda's 15 minutes
​
**Recommended Option: **
Implementing the Batched Processing Approach with SQS as it provides the best balance of scalability, fault tolerance, and cost-effectiveness while requiring minimal changes to current architecture.
### 3.2. Markdown Processing Libraries Comparison
||Library|Language|Pros|Cons|Selected|
|---|---|---|---|---|---|
|1|CommonMark|Java|Fast, compliant, well-maintained|Limited extension support|✅|
|2|flexmark-java|Java|Feature-rich, extensible|Larger footprint|❌|
|3|markdown4j|Java|Simple API|Minimal features|❌|
|4|Marked|Node.js|Popular, well-maintained|Requires Node runtime|❌|

**CommonMark** is selected for its performance and standards compliance while maintaining a small footprint suitable for Lambda.
### 3.3. How to fetch Data from Code Repository 
**We have four options:**  
1. Using AWS Code Commit [internal link removed: aws] along with PicaPica. Reference: [wiki: MLPigeon / Onboarding / SetupCICPPipelineToUploadS3Files]
But we cannot use this as it is not on-boarding new packages/deprecated. Reference:
[wiki: BuilderTools / Product / PicaPica]
[wiki: AmazonWebServices / SalesSupport / DeveloperSupport / CodeCommitPlaybook]
​
[💬](#comment-7)2. Using GitFarm API’s:
References:
[internal link removed: docs.hub]
[internal link removed: docs.hub]
We can leverage these API’s to fetch data from [code browser page] API, Process it and Store it to S3 Bucket.
Sample Code Reference: [package AlexaLlmExemplarsValidationService, commit fbe0aabb]
We can use getCommit [internal link removed: docs.hub], rawDiff [internal link removed: docs.hub], and getBlob [internal link removed: docs.hub] to fetch the files from [code browser page]
​
Here is the flow of API’s:
**Step 1: Get Commit Information**
• API: GitFarmService.getCommit
• Purpose: Retrieve commit information for the branch
​
**Step 2: Identify Changed Files**
• API: GitFarmService.rawDiff
• Purpose: Get list of files that changed between two commits
​
**Step 3: Fetch File Content**
• API: GitFarmService.getBlob
• Purpose: Retrieve the actual content of each file
​
**Note**: getBlob has a limitation which is that the blob size must not exceed maximum supported size of 10MB. This could be mitigated by doing parallel fetching but this would require large number of API calls. And according to discussion with GitFarm team in OH they do not recommend making use of gitBlob if multiple api calls have to be make as it adds up to the costing as well as to the latency. So as to mitigate this the better approach to go forward for our use case could be by using [💬](#comment-8)git clone to clone the repository and then use either getCommit and rawDiff to know what all files have got changed.  
  
For git cloning of a repository in a lambda here is an example code reference: [package HelloGitFarmService]
​
**3. Hybrid Approach: GitFarm API’s + Git Clone:**  
  
This is how the flow of lambda will look like using this approach:  
1. **Receive CRUX Event**
• Lambda is triggered by an SNS notification from CRUX
• Extract repository name and commit information from the event
2. **Get Commit Information**
• Use GitFarmService.getCommit API
• Retrieve commit information for the branch
• Extract commit ID, author, timestamp
​
3. **Identify Changed Files**
• Use GitFarmService.rawDiff API
• Get list of files that changed between the current commit and previous commit
• Filter for Markdown (.md) files only
​
4. **Clone Repository**
• Instead of using getBlob API (which has 10MB limitations)
• Clone the repository using JGit to a temporary directory
• This avoids multiple API calls and associated costs/latency
​
5. **Process Changed Files**
• Access the changed files directly from the cloned repository
• Process each Markdown file (extract metadata, process content)
• Upload processed content and metadata to S3
6. **Update DynamoDB**
• Store metadata in DynamoDB for querying
• Update repository state with latest processed commit
7. **Clean Up**
• Delete the temporary repository directory
​
**4. Direct S3 Bucket Deploy using CDK \(Selected\):**
With the BucketDeployment approach, every time a CR is merged and a new build is triggered, all the markdown files from the documentation folder for a given path will be deployed to the S3 bucket.
​
This means:
* Each CDK deployment will upload all documentation files to S3, not just the changed ones
* The entire documentation set will be refreshed with each deployment
* Any files that were in the S3 bucket but are no longer in the source will be removed
### 3.4. Metadata Index \(**Work in Progress)**
#### 3.4.1 Responsibility
Stores Searchable Metadata about Documents to support querying and retrieval. For Example: List all Documents by Author Name.
​
**Amazon DynamoDB** is selected for the Metadata Index due to its fully managed nature, seamless scalability, and good integration with serverless components. It provides sufficient capabilities for indexing document metadata and supporting the required query patterns with appropriate table design.
​
As we have discussed in section 2.1.1. we will be reusing the AssetIngestion MetaData Store from the Data Ingestion Pipeline for ServiceDocumentationMetaData.
#### [💬](#comment-9)3.4.2. DynamoDB Data Model
**[💬](#comment-10)Query Patterns**
||Use Case|Access Pattern|Index Used|Used By|
|---|---|---|---|---|
|1|Get document by path|GetItem on`RepositoryPath`and`Version`|RepositoryPathVersionIndex|Documentation Ingestion Lambda to check if a specific Document exists before processing. Also path will be used for retrying Documentation Ingestion for a particular file if it failes to get ingested to S3. Digital Central Service Documentation Website to retrieve specific document   
versions.|
|2|List all documents by author|Query on`Author`and`LastModified`range|AuthorIndex|ChatBot can use this to get Author name for a particular document being reffered to, Documentation Website Search Bar, Admin/Monitoring tools to track author contributions.|
|3|Search documents by title|Query on`Title`with begins_with|TitleIndex|Documentation Website search Bar, Admin tools for content auditing.|
|4|Get latest version of a document|Query on`RepositoryPath`with limit 1, sorted by`Version`descending|RepositoryPathVersionIndex|Documentation Website to display most current content, Ingestion Lambda to check for updates|
|5|List documents in a directory|Query with`begins\_with`on`RepositoryPath`|RepositoryPathVersionIndex|Documentation Website for navigation/browsing, Chatbot for discovering related documents|
|6|​|​|​|​|

**Note:** The MetaData which are getting stored in the DDB will be getting used by the Parker KB. We will be having two files stored in the S3 bucket one for MetaData and other containing the file content. This way we can log the meta data file instead of logging the content file to understand which chunk is the parker response coming from. This will help to improve parker overall responses. Else if we don’t store these MetaData then we would have to log the file content for this which is irrelevant. Another use is parker can use these MetaData fields if needed in its responses as well. For example referring to any particular documentation it can get the author name from the MetaData.
​
Refracting of AssetIngestion Store needed for Service Documentation Ingestion are as follows:
​
Partition Key in AssetIngestionStore
serviceID- would be repo name for service documentation ingestion
Sort Key in AssetIngestionStore
[💬](#comment-11)source - would be path to document for service documentation ingestion
**New Attributes to be added in AssetIngestion Store**:
* `LastModifiedBy`(String) - Document author
* `LastModified`(String) - ISO 8601 timestamp
* `Title`(String) - Document title extracted from content
**Existing Attributes changes Required in AssetIngestion Store: **
* `DocumentMetaData`(Map) DocumentMetaData which is there in the AssetIngestion Store should store - Additional metadata as key-value pairs. Example - DocumentType, SourceUrl, ServiceName
* `IngestionStatus`(Enum) - Status of the document might be different for Service Documentation Ingestion than what we currently have in Data Ingestion Pipeline (e.g., “ingested”, “failed”)
**Global Secondary Indexes**:
**RepositoryPathVersionIndex:**
* Partition Key:`RepositoryPath`(String) - Composite key of[💬](#comment-12)`repo\_name#path/to/document` (fullURL attribute in AssetIngestion MetaData)
* Sort Key:`VersionTimestamp`(String) - Version Number of the document (This could be a new attribute in the AssetIngestion MetaData)
**AuthorIndex (Not required- but good to have):**
 * Partition Key:`Author`
 * Sort Key:`LastModified`
**TitleIndex (Not required- but good to have):**
 * Partition Key:`Title`
 * Sort Key:`RepositoryPath`
## 4. Error Handling and Recovery
[image: image.png]## APPENDIX
### Appendix 1: Task Breakdown
|Task Description|Estimate in Days|Status|Owner|SIM (TODO)|Notes|
|---|---|---|---|---|---|
|Create Service Documentation Store S3 bucket stack|1.5|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM CLIENTX-197]|​|
|Configure CDK BucketDeployment for documentation files|1.5|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM CLIENTX-198]|​|
|Configure Ingestion Manager Lambda for documentation files|1|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM CLIENTX-199]|​|
|Setup&Implement Failed Processing DLQ|1|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM CLIENTX-200]|​|
|Setup&Implement Retry Mechanism using Lambda retry/Retry Queue|2|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM CLIENTX-201]|​|
|Update Ingestion Manager Lambda for documentation workflow|3|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM CLIENTX-202]|​|
|Update Step Function workflow for documentation processing|2|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM CLIENTX-203]|​|
|Refactor AssetIngestion Store DynamoDB to support Service Documentation|2|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM CLIENTX-204]|​|
|Refractor Data Preprocessor Lambda for storing to s3 along with MetaData|2.5|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM CLIENTX-205]|​|
|Create/Reuse existing CloudWatch Metrics and Alarms|1|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|​|​|
|E2E Testing and Bugfixes|8|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|​|​|


## Comments

### Comment Thread 1 {#comment-1}

> documentations from [internal link removed: code] repositories

Phyllis Jin: Could you remind me why the service documentation should be MD files?

Vaibhav Tyagi: its not necessary to be MD files. But as per rainy's strategy for document generation. We are going to generate MD files. Thats why for ingestion as well we will be ingesting Markdown files

Kyle Short: The md/mdx files will be used in the service documentation UI. The UI though won't read from this doc store though, it will be build directly from the code repositories and deployed (proposed solution).
👍 1

### Comment Thread 2 {#comment-2}

> Markdown

Rainy Jain: Why are we limiting only to markdown

Vaibhav Tyagi: What other types of files are we looking to process other than markdown as part of service documentation? if its quip/wiki then for that we can use Data Ingestion Pipeline.

Rainy Jain: The git sync can be agnostic of documentation type.

Vaibhav Tyagi: This ingestion pipeline will work for any type of documentation. Its just for now i will be adding processing logic for markdown files. But if needed we can extend it for other documentation types as well. We would just have to create a separate processing logic depending upon the documentation type. Just like what we are currently doing in Data Ingestion Pipeline. We have different processing logic depending upon documentation type.

Rainy Jain: Ack

### Comment Thread 3 {#comment-3}

> Initially the Code Repository is empty and is not having any Documentations.

Rainy Jain: Can we backfill if this is not the case manually

Vaibhav Tyagi: Ideally all documents should go through a CR approval. But If initially the code repository is not empty and we already have some documents merged to the code repository after a CR approval. Then we can manual trigger the document ingestion lambda for the first then. Post that all documents should go through a CR approval. This way we will be able to verify as well if the documentations other team are generating are following the proper structure or not so that our KB data looks alike for similar documentation as proposed in this: https://quip.com/CYtIARb7pbgO. If not we can ask them to do so.

Rainy Jain: If this ingestion pipeline is not setup, we should be able to atleast start the campaign and sync docs later.

CR will be still there

Vaibhav Tyagi: once the ingestion pipeline is setup post that for first time we can manually trigger the Document Ingestion Lambda for this use case as this will be only one time thing. So it can sync up all files present already in the code repository. Post that CR auto sync will be taking place as soon as any modification or new documents will be added after a CR is merged.
👍 1

### Comment Thread 4 {#comment-4}

> 2. Proposed Architecture Diagram

Phyllis Jin: A paragraph to explain below system diagram would be helpful
👍 1

Vaibhav Tyagi: will add that

### Comment Thread 5 {#comment-5}

> Proposal:

Phyllis Jin: Can we update the system diagram to reflect this proposal? If I understand correctly, the new Lambda is more like a new DataConnector?

Vaibhav Tyagi: yes. I can update the diagram.

### Comment Thread 6 {#comment-6}

> some refactoring of the existing code

Rainy Jain: how much effort is this

Vaibhav Tyagi: haven't looked into that yet as the scope of this document is limited to storing to s3 bucket. Syncing to KB is out of scope in this document.

Daniel Saw: Should be small. 

Current state - DataPreprocessor can't be skipped in the step function and Data Sync points to one DataSource/KB

Refactored State -DataPreprocessor can be skipped in the Step Function and Data Sync points to the DataSource/KB from the step function input(manifest file) of the uploaded service documents.

Also from CDK, to update KB to accept a new data source (S3 bucket for service documentaiton)

### Comment Thread 7 {#comment-7}

> 2. Using GitFarm API’s:

Rainy Jain: What are the non functional limitations of this API.

Vaibhav Tyagi: These are some of the limitations for GitFarm API. For example for getBlob API - if the blob size must not exceed maximum supported size of 10MB. But this can be resolved by doing batch fetching if needed.

Rainy Jain: Can you list all of them and address mitigations

Vaibhav Tyagi: I have added a SPIKE Task for this in Task Breakdown for GitFarm Api's. And tomorrow i have OH with GitFarm team. Post that can better address this.

### Comment Thread 8 {#comment-8}

> git clone to clone the repository and then use either getCommit and rawDiff to know what all files have got changed.

Rainy Jain: Check limitations of adding repo to memory and associated cost

Vaibhav Tyagi: so as per lambda pricing: [internal link removed: aws] the price for 1GB memory lambda is $0.0000000167 per ms. We would be needing 1gb memory allocation for the lambda for our use case. No additional costing is would be there because of git clone operation as i was already estimating us to use 1gb of lambda memory even without git clone. As we are only using one lambda for fetching, processing and storage of the service documents.

### Comment Thread 9 {#comment-9}

> 3.4.2. DynamoDB Data Model

Rainy Jain: To be added, document type attribute. We will also store prompts used for generating documentation in code and would want to reuse these prompts later and sync to a different S3 for baselining

Vaibhav Tyagi: yes good point we should store document type attribute as well will add it to DDB metadata. For prompts need to understand more on how we are looking to store it? will that prompt be part of the document itself? or where exactly will that prompt be provided or needs to extracted from?

Rainy Jain: It will be a separate folder, not meant to be ingested in KB
👍 1

### Comment Thread 10 {#comment-10}

> Query Patterns

Rainy Jain: Please add the client information who will be making these queries

Vaibhav Tyagi: okay

### Comment Thread 11 {#comment-11}

> source - would be path to document for service documentation ingestion

Phyllis Jin: With these PK+SK, we won't have all historical versions?

### Comment Thread 12 {#comment-12}

> repo_name#path/to/document

Rainy Jain: Can we have same folder structure as code repo to avoid this query

Vaibhav Tyagi: The main use of this is so that Documentation Ingestion Lambda can check if a specific document exists before processing or not. So we can keep the version history of each ingested documents. Also path will be used for retrying Documentation Ingestion for a particular file. If it failed while ingesting.

Rainy Jain: How will caller know the path

Vaibhav Tyagi: using GitFarm API's code reference: [package AWSCPEntityCRUXAnalyzerJavaLibrary, file src/com/amazon/aws/cpentity/cruxanalyzer/model/FileDifference.java L37]

Also ideally we should define the path for each team and let them know to follow it before raising the CR. It should be something like repo_name/team_name/document_title.md so we have consistency and uniformity. Example : serviceDocs/LaunchAcceleration/StandardAndNonStandardFeaturesFor1PSubscriptions.md


### Other Comments

> Thread 1

Rainy Jain: For clarity and to avoid overlap you can rename to ServiceDcoumentationMetadataTable

Vaibhav Tyagi: okay

---

> Thread 2

Rainy Jain: Can we batch processing of events as well and process at a certain frequency like once a day. What is the cost breakdown for both and feasibility with Git API non functional requirements

Vaibhav Tyagi: We can do that but we should not do that as CR's will be raised at irregular intervals and if we trigger the lambda daily that is not needed since new documentations wont be getting merged daily to the code repository.

Phyllis Jin: For the CR event, are we able to get the impacted files and only process them?

Vaibhav Tyagi: yes

but there is a spike task in task breakdown where i will be evaluating whether to fetch impacted file will be better for us or simply overriding all the files will be better.

---

> Thread 3

Daniel Saw: From offline sync - we can have a separate lambda, but can reuse Asset ingestion table to use the pipeline. 

Data Ingestion pipeline steps are decoupled from each other and parts of it can be interchanged as long as we re use Asset Ingestion store.
👍 2

---

> Thread 4

Phyllis Jin: Could you remind me what is the retry logic for data ingestion pipeline?

Vaibhav Tyagi: the retry logic for data ingestion pipeline are as follows: 

we are classifying the exceptions as retryable and non-retryable exceptions. And using lambda retry as well as SQS for retrying. Even for service documentation we will be leveraging this retryable and non-retryable exception classification. But we wont be doing lambda retry instead only do SQS retries as we knowingly want retries to take place in new instance. But there is a workaround for fixing this retry logic for service documentation as well. But the main for not reusing the data connector lambda is to maintain clean seperation between different ingestion sources. This ease out the process of debugging.

---

> Thread 5

Nitish Sekar: DataConnector seems to be following a strategy pattern, with separate event handlers for DDB stream and retries. We can simply create a new handler for CRUX events right? Which is the same as implementing a dedicated CRUX handler lambda. Doesn't look like a significant refactor to me. Code: [package DigitalCentralDataIngestionJavaLambda, file src/main/java/com/amazon/digitalcentraldataingestionjavalambda/lambda/activity/DataConnectorActivity.java L76-L85]
👍 1

Vaibhav Tyagi: as highlighted in the proposal below the main reason of not using data connector for crux based events is that we want to Create a dedicated Service Documentation Lambda that maintains clean separation between different ingestion sources while still leveraging common infrastructure. Also we want to do fetch, process and storing logic in same lambda while data connector just do the fetch part.

Daniel Saw: Because Service documentation is performing a git clone, maybe it's better to have a separate lambda with more allocated memory, i.e. 512mb for Data Connector vs 1024mb for the new lambda. Correct me if I'm wrong on the best practice here.

---

> Thread 6

Nitish Sekar: We can just have a no-op strategy for processing MD files right? Should be a minor refactor. And you can reuse some of the logic to generate metadata files for each ingested doc.

But correct me if the refactor would be significant cc https://quip.com/QMT9EAnM36N

Daniel Saw: Yea, you can skip processing. 

Processing happens in the step function where we Process -> Check -> Sync to KB.

The solution here would be to directly upload the MD files to an s3 bucket and when Ingestion Manager invokes the step function, in the input, it should skip processing.

A step to skip DataPreprocessor lambda has to be added to the step function

---

> Thread 7

Prashant Brahme: So we can skip events with no approvers. I think we should def have a guardrail for this.

---

> Thread 8

Phyllis Jin: curious: is there a query case to get historical version? Otherwise, why do we care about document version? should it always be the latest one?

---

> Thread 9

Rainy Jain: Is it just the function in DataIngestion package or a separate pipeline

Vaibhav Tyagi: separate function in DataIngestion Package.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | MvvxAf7PooY4 |
| Quip doc | DdL9EAlqYct |
| Package | AlexaLlmExemplarsValidationService |
| Package | HelloGitFarmService |
| Package | AWSCPEntityCRUXAnalyzerJavaLibrary |
| Package | DigitalCentralDataIngestionJavaLambda |
| Wiki page | MLPigeon/Onboarding/SetupCICPPipelineToUploadS3Files/ |
| Wiki page | AmazonWebServices/SalesSupport/DeveloperSupport/CodeCommitPlaybook/ |
| SIM | CLIENTX-197 |
| SIM | CLIENTX-198 |
| SIM | CLIENTX-199 |
| SIM | CLIENTX-200 |
| SIM | CLIENTX-201 |
| SIM | CLIENTX-202 |
| SIM | CLIENTX-203 |
| SIM | CLIENTX-204 |
| SIM | CLIENTX-205 |
