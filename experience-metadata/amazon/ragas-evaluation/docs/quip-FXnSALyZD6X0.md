# Digital Central: Knowledge Base and Ingestion

| Field | Value |
|---|---|
| Type | Quip document |
| ID | FXnSALyZD6X0 |
| Project | RAGAS gate |
| Words | 3841 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Overview
- Scope of the Document
  - In Scope
  - Out of Scope
  - Assumptions
- Requirements
  - Functional Requirements
  - Non-functional Requirements
- Proposed Solution
  - Parsing Strategy
  - Chunking Strategy
  - Embedding Model
  - Vector Store
  - Knowledge Base Sync
- Future Enhancements
  - Experimenting with Multiple Knowledge Bases
  - Improve Relevance using Reranker
  - Separate Knowledge Bases for Images or Multimodal Data
- Open Questions/Hotly Debated Topics
- Appendix
  - Appendix 1: References
  - Appendix 2: Processed Data Source
  - Appendix 3: Knowledge Base POC
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Other Comments

## Content

## Overview
As a part of the ClientX S-team goal to launch a unified discovery experience for 100% of DA offerings on Digital Central this year, one of the critical components we will deliver is the Digital Central chatbot - _Parker_. When DA teams register their UI consoles and services within Digital Central using the Admin Console, the information provided will be used, processed and stored in knowledge bases that act as the source of truth for the chatbot.
​
The end-to-end flow for the chatbot can be split into three parts: processing the data provided using the Admin Console (_refer to the service registry  [Quip doc Ub69AXYIF9hK: Digital Central Service Registry Backend]and data ingestion pipeline  [Quip doc MvvxAf7PooY4]docs_), “ingesting” the processed data into knowledge bases (KBs), and generating the chatbot response using a Foundational Model (FM) augmented with our KBs.
​
The focus of this document is the second part: evaluating various approaches to setting up our knowledge bases and documenting the ingestion mechanism.
## Scope of the Document
### In Scope
* Retrieval of [💬](#comment-1)processed data from the data store.
* Evaluating approaches to parse, chunk and convert the data to embeddings.
* Evaluating approaches for syncing knowledge bases.
### Out of Scope
* Generating the response for queries made via the chatbot.
* Evaluating the Foundational Model (FM) to use for response generation.
* Processing [💬](#comment-2)image.
### Assumptions
* This document, and corresponding proof-of-concept (POC), builds on the Digital Central Chatbot Tech Strategy [Quip doc eDvyAjI9C8Bj] and decisions made at that point. Specifically, we’ll be leveraging Retrieval-Augmented Generation (RAG) to fetch contextual responses from the chatbot, as opposed to fine-tuning or retraining existing models.
* We assume the data is already processed by the data ingestion pipeline to be in textual form, without noise and in a supported format [AWS docs: knowledge-base-ds].
* The data ingestion pipeline should be able to create metadata files for the files present in the data source.
* The data source would be S3 [Quip doc MvvxAf7PooY4: Digital Central Data Ingestion Pipeline LLD].
## Requirements
### Functional Requirements
* **\[P0\] **Support ingestion of textual data.
* **\[P0\]** Have the ability to refresh the knowledge base in real-time, or at a defined cadence based on changes made to the service registry.
* **\[P0\]** Information retrieved from the KBs must be relevant.
* **\[P0\]** Have the ability to reference the specific document from which the most relevant information was derived.
* **\[P1\]** Support ingestion of images/multimodal data.
### Non-functional Requirements
* **\[P0\]** Data ingestion must be cost-optimal.
* **\[P0\]** Data retrieval latency must be as low as possible.
* **\[P0\]** KBs should be able to ingest data from multiple dat sources.
## Proposed Solution
To leverage Retrieval-Augmented Generation \(RAG\) [internal link removed: aws] to optimize the response we receive from the LLM, we need to create vector databases that act as our knowledge bases (KBs) and perform relevancy searches against them. For our chatbot, we will be creating the KBs using **Amazon Bedrock **(_refer to the DC chatbot tech strategy [Quip doc eDvyAjI9C8Bj: Digital Central Chatbot Tech Strategy] for context on why Bedrock is preferred_).
​
To create a KB using Bedrock, we need to consume unstructured data, convert them to embeddings using an embedding model, and store the embeddings in vector stores. Once the KB is created, we need to ensure that the vector stores are in sync with the data source. The sections below detail the preferred choice at each step.
### Parsing Strategy
Converting the source unstructured data to vectors is called "ingestion". The first step of ingestion is parsing the data present in S3. There are three options to parse data in Bedrock:
* **Default:** Text only, and free.
* **Amazon Bedrock Data Automation: **Multimodal, with a cost associated with parsing.
* **FM:** Multimodal, with a cost associated with parsing.Claude 3 and 3.5 can be used. [AWS docs: knowledge-base-supported]
When selecting how to parse data, we should consider the following:
* Whether the data is purely textual or if it contains multimodal data, such as images, graphs, and charts.
* Whether we want the option to customize the prompt that is used to instruct the model on how to parse your data.
* The cost of the parser.
Given that our P0 requirement is to ingest textual data, the [💬](#comment-3)recommendation is to go with the **Default parsing strategy.**
### Chunking Strategy
Once the data has been parsed, Bedrock will break it down into manageable chunks for efficient data retrieval. These chunks would then be converted to embeddings and written to the vector store.
​
Bedrock provides four strategies for chunking:
|Strategy|Description|Pros|Cons|
|---|---|---|---|
|No Chunking|Self-explanatory. Each document is treated a single text chunk.|N/A|Useful only if our unstructured data has been pre-processed to be in a certain format and of a certain size. Since the data ingestion pipeline doesn’t have that requirement, this is a no-go for us.|
|Standard Chunking|Documents are broken down into equal sized chunks. The default setting is to create chunks with approx. size of 300 tokens. But we can configure the max token size as well.|No computational complexity|We lose context as there is no semantic structure to the chunks.|
|Hierarchical Chunking|This strategy involves organizing information into nested structures of child and parent chunks. We can configure the max chunk size for parents and child chunks, with an acceptable overlap percentage between child chunks. During retrieval, relevancy checks are performed against the child chunks, but the parent chunks are returned for the most relevant children. This ensures that context is retained around the child chunks.|1. Efficient retrieval  
2. Context retained within chunks  
3. Well suited for documents that have hierarchical structure such as technical documentation, which is what our data source would contain.|There can be a lot of noise if parent chunk size is too big.|
|Semantic Chunking|Natural language processing is used to generate chunks along semantic lines, i.e. chunks are created around meaningful sentences with a buffer. This ensures that each chunk retains as much contextual information as possible, while adhering to the configured parameters.|1. Efficient retrieval  
2. Context retained within chunks|1. Too many chunks created can result in more storage costs in the long-term.   
2. Segments that are not semantically similar to the surrounding text but are highly relevant to it can be a challenge.  
3. Cost associated with the FM|

When selecting how to chunk data, we should consider the following:
* Whether there is an inherent structure to the textual data that’s been parsed.
* Amount of contextual, and noisy, information retained or lost in a chunk.
* How big we want the chunks to be, keeping in mind the amount of context we might lose, and the cost associated with augmenting the prompt to the chatbot LLM with the most relevant chunks. Requests to the LLM are charged per 1000 tokens, which includes the query and augmented chunks. We should consider if we want a single request to be less than 1000 tokens, configure the max chunk size and select the top N relevant chunks appropriately.
* Any additional cost associated with chunking.
The strategies and configurations evaluated as a part of the knowledge base proof-of-concept have been summarized in the appendix [Quip doc FXnSALyZD6X0: Digital Central Knowledge Base and Ingestion Work in Progress], along with observations made.
​
Based on the observations, the recommendation is to use **Hierarchical chunking** with a relatively small parent chunk size. **Semantic chunking **could also be used, as it’s output appears equally relevant, but it has the drawback of losing some context and having the additional cost of the FM used to chunk the data.
### Embedding Model
Since our data source will contain the raw textual form of our documents, we need to transform them into _vector embeddings_, which are simply a numerical representation of the data. This transformation will help with the relevancy search, as the user’s query to the chatbot will be converted to vector embeddings and compared against the data stored in our vector store.
​
The following resources are used by Bedrock to perform this conversion:
* **Embedding Model:** An FM used to convert unstructured data to vector embeddings.
* **Vector Store:** A service that stores the vector representation of the data.
Before selecting an embedding model or vector store, we need to choose the type of vector embeddings to use. There are two choices:
* Binary vectors
* Standard floating-point (float32) vectors
The table below compares the two options.
|​|Bits per dimension|Cost|Precision|Vector Store Support|
|---|---|---|---|---|
|Binary|1|Lower|Lower|Only OpenSearch supports binary vectors|
|Floating-point|32|Higher|Higher|All stores support floating-point vectors|

When it comes to selecting the Embedding Model, Bedrock currently only provides 4 options, as detailed below.
|Model|Vector Type|Modality|Max No. of Dimensions|Max Text Input Tokens|Multi-lingual Support|
|---|---|---|---|---|---|
|Amazon Titan Embeddings G1 - Text|Floating-point|Text|1536|8192|No|
|Amazon Titan Text Embeddings V2|Floating-point, binary|Text|256, 512, 1024|8192|English (100+ languages in preview)|
|Cohere Embed (English)|Floating-point, binary|Text, Image|1024|512|No|
|Cohere Embed (Multilingual)|Floating-point, binary|Text, Image|1024|512|Yes|

Based on the comparisons above, the recommended choice would be to use **floating-point vector embeddings**, generated using **Amazon Titan models.** For the POC, we used Amazon Titan Embeddings G1 - Text, with the assumption that we’d only have textual data in English.
### Vector Store
With the preference of going with NAWS or internal solutions, we’ve evaluated various options for the vector store as a part of the DC Chatbot tech strategy [Quip doc eDvyAjI9C8Bj: Digital Central Chatbot Tech Strategy] and the proof-of-concept [Quip doc FXnSALyZD6X0: Digital Central Knowledge Base and Ingestion Work in Progress]. The recommendation is to leverage **OpenSearch **vector stores, as opposed to the main alternatives: **Kendra GenAI **vector stores and **Amazon Neptune Analytics ** [AWS docs: knowledge-base-build-graphs]vector stores.
​
The table below compares the options.
|Vector Store|Description|Ease of Use|Flexibility in Configuring KB|Response Size|**Latency**|Feature Status|
|---|---|---|---|---|---|---|
|OpenSearch Serverless|OpenSearch Serverless collection is a group of OpenSearch indexes that work together to support a specific workload or use case.|Easy|Provides Flexibility|Configurable|Low. ~380ms [wiki: Users / kabekhan / Quip / AWSKendravsEmbeddingsLLMOpenSearch]|Live in Production|
|Kendra GenAI|A fully managed service that uses natural language processing and advanced machine learning algorithms to provide semantic search capabilities based on indexed documents and search queries.|Easy|Doesn't Provide Flexibility|Up to 100 passages, each up to 200 token words.|High. ~700ms [wiki: D2AS / Pegasus / AMASearch / Design / RetrieveAPI]|Live in Production|
|Amazon Neptune Analytics|A vector store built for graph data.|Moderate|Provides Flexibility|Configurable|Low|In Preview|

The reasons for recommending OpenSearch are as follows:
* OpenSearch vector stores give us more flexibility in configuring the data ingestion process. Kendra doesn’t allow that.
* The `Retrieve` API provided by Kendra can only retrieve 100 semantically relevant passages and each passage of up to 200 tokens. This significantly reduces the context window.   
OpenSearch doesn’t have such restrictions. The only restrictions on chunk sizes come from the embedding model used, which could range from 512 tokens (Cohere models) to 8k tokens (Titan).
* As the amount of data increases in our data sources, the cost for Kendra would increase more than it would for OpenSearch.
* Based on analyses done by other teams (doc 1 [wiki: Users / kabekhan / Quip / AWSKendravsEmbeddingsLLMOpenSearch], doc 2 [wiki: D2AS / Pegasus / AMASearch / Design / RetrieveAPI]), retrieval latency is higher for Kendra than it is for OpenSearch.
Amazon Neptune Analysis provides us the same benefits as OpenSearch, and could potentially give us more accurate responses. But it is currently “in preview” and subject to change. It also restricts data sources to S3 currently, which could limit future enhancements.
### Knowledge Base Sync
Every time the data source has its information updated, the knowledge base needs to be sync'd. Syncs can be manually triggered via the console, or via APIs provided by Bedrock.
​
There are two main APIs that we can leverage:
* `StartIngestionJob`: Send a `StartIngestionJob` request with a Agents for Amazon Bedrock build-time endpoint (as per Bedrock documentation). Specify the `knowledgeBaseId` and `dataSourceId`. Based on the POC, this request can be made from any Lambda. This job scans each document in the connected data source and verifies whether it has already been indexed into the vector store set up for the knowledge base. If it hasn't, it becomes indexed into the vector store.
* `IngestKnowledgeBaseDocuments`: The API request contains a list of `KnowledgeBaseDocuments` which contain references to the document location - S3 or CUSTOM - that are to be “directly ingested” into the vector store.
The recommendation is to leverage `IngestKnowledgeBaseDocuments` from the data ingestion pipeline once we have the S3 keys for the processed documents. The `DataProcessorLambda` [Quip doc MvvxAf7PooY4: Digital Central Data Ingestion Pipeline LLD] in the data ingestion pipeline could invoke this API as it would have the S3 keys required to create the `KnowledgeBaseDocuments` list. This might be more efficient than scanning all documents in the data source and syncing the updated ones.
​
**Note:** Both `StartIngestionJob` and `IngestKnowledgeBaseDocuments` are build-time APIs for Bedrock Agents. As a part of the POC though, we were able to test the `StartIngestionJob` API my invoking it from a Lambda. So we should be able to invoke the `IngestKnowledgeBaseDocuments` API from a Lambda as well, if we choose not to create a Bedrock Agent.
## Future Enhancements
### Experimenting with Multiple Knowledge Bases
_More information here: Digital Central: Model and Knowledge Base and Evaluation [Quip doc 5QnhAJ6NOVET]_
### Improve Relevance using Reranker
Bedrock provides access to reranker models  [AWS docs: rerank]that you can use when querying to improve the relevance of the retrieved results. The model ranks the documents/chunks returned by the `Retrieve` API based on relevance with respect to the user’s query and reorders them. Reranking can only be applied to textual data.
​
There are a couple of limitations to using reranking:
* Currently, reranker models are only available in 4 regions [AWS docs: rerank-supported]. Importantly for Digital Central, it is only available in `us-west-2` in NA, and not `us-east-1`. This means that we can’t use reranking for the DC Chatbot in Prod (`us-east-1`).
* There is added cost to reranking the retrieved chunks. Reranking currently has two models, with pricing per 1000 queries (_see below_). Each query can contain up to 100 document chunks.
 * **Amazon-rerank-v1.0:** $1.00 per 1000 queries
 * **Cohere Rerank 3.5:** $2.00 per 1000 queries
### Separate Knowledge Bases for Images or Multimodal Data
If we want to support ingestion of image data in the future, to be vended out via the chatbot or to be queried for the documentation website, we would need to create separate S3 data sources for images extracted by the data ingestion pipeline, and then leverage multi-modal parsing strategies and embedding models to create the corresponding knowledge base.
​
The overall ingestion process would remain the same.
## Open Questions/Hotly Debated Topics
## Appendix
### Appendix 1: References
* Digital Central - Data Ingestion Pipeline LLD [Quip doc MvvxAf7PooY4]
* Digital Central Chatbot Tech Strategy [Quip doc eDvyAjI9C8Bj]
* Digital Central Chatbot Design Decisions [Quip doc Hlz8ASdqQZJF]
* SPIKE SIM: [SIM P197000945]
### Appendix 2: Processed Data Source
As covered in Dan’s Data Ingestion document, [Quip doc MvvxAf7PooY4: Digital Central Data Ingestion Pipeline LLD] the data source we are going to use for the Digital Central Knowledge Bases is going to be S3. The document links provided by DC users will be parsed into two files:
* **Data:** The processed data will be stored in a file with the naming convention `{fileName}.{extension}`. The file can have one of the supported file formats documented here [AWS docs: knowledge-base-ds]. Realistically, we will have `.txt` files.  
Each file can have a max size of 50MB.  
**Example:**`Digital Central Tenets.txt`
* **Metadata:** Each file will have a corresponding metadata file, that should be processed for additional insights on the data source. The file should follow the naming convention `{fileName}.{extension}.metadata.json`, and follow the structure documented below.  
**Example:**`Digital Central Tenets.txt.metadata.json`

```
{  
  "metadataAttributes": {  
    "sourceUrl": {  
      "value": {  
        "type": "STRING",  
        "stringValue": "[Quip doc xsClAQoLZfuw: Digital Central Tenets for Federated Development]"  
      },  
      "includeForEmbedding": true  
    },  
    "applicationName": {  
      "value": {  
        "type": "STRING",  
        "stringValue": "Digital Central"  
      },  
      "includeForEmbedding": true  
    },  
    ...  
  }      
}
```
### Appendix 3: Knowledge Base POC
The proof-of-concept (POC) builds on the Digital Central Chatbot Tech Strategy [Quip doc eDvyAjI9C8Bj] and decisions made at that point. Specifically, we’ll be leveraging Retrieval-Augmented Generation (RAG) to fetch contextual responses from the chatbot, as opposed to fine-tuning or retraining existing models.
​
The POC also looks predominantly into **Amazon Bedrock **knowledge bases leveraging** OpenSearch **vector stores, as opposed to **Kendra GenAI **vector stores. The reasons are highlighted above.
The POC doesn’t include **Amazon Neptune Analytics  [AWS docs: knowledge-base-build-graphs]**vector stores because building KBs using Amazon Neptune is “in preview” and subject to change.
​
We can always revisit Kendra and Neptune if the relevance of OpenSearch retrieval responses isn’t as good as we’d want for the chatbot.
​
The POC uses the AWS account: 440744236994 [internal link removed: iad.merlon]
#### Data Used for the POC
The data source used for the POC - `digital-central-knowledge-base-poc-source [AWS console page]` - is an S3 bucket containing documents pertaining to Digital Central and Launch Acceleration, along with the corresponding metadata files. Each metadata file contains the source URL that is to be included with the embeddings, along with other fields.
#### Knowledge Base Configuration
**Vector Embeddings:**_Floating-point _(32-bit dimensions).
**Data Parsing:**_Default_. Text-only, and free.
**Chunking:** The three main chunking strategies have been evaluated: _Default_ (fixed chunk size), _Hierarchical_, and _Semantic_.
**Embedding Model:**_Amazon Titan Embeddings G1 - Text v1.2_. This model supports floating-point vectors, with max. num of dimensions as 1536 and max. chunk size of 8k tokens. This gives us the most flexibility with our configurations.
​
The four knowledge bases created:
* `digital-central-knowledge-base-poc-vector` [AWS console page]
 * Default Chunking strategy, with 300 token default.
 * **Observations:**The chunks are small, which results in more chunks in the response. We might lose some context as a result. The relevance of the ranking wasn't accurate.
* `digital-central-knowledge-base-poc-hierarch-chunk-vector` [AWS console page]
 * Hierarchical Chunking strategy.
  * Parent chunk size 2000
  * Child chunk size 500
  * Overlap 100
 * **Observations:**The parent chunks are what the KB returns when we query, and 2K tokens is a pretty massive size. It might end up adding a lot of noise to the chunks retrieved and sent to the FM. Also, larger chunks mean fewer chunks returned in the response. Given the amount of documentation teams might realistically provide, this would result in poorer results. We might want to have parent chunk size be closer to 500, with smaller child chunks. We might lose some context, but the response would be less noisy. Also, the relevance of the ranking wasn't improved as compared to default chunking.
* `digital-central-knowledge-base-poc-small-hierarch-chunks` [AWS console page]
 * Hierarchical Chunking strategy
  * Parent chunk size 800
  * Child chunk size 300
  * Overlap 50
 * **Observations:**Smaller chunks returned with less noise, and more chunks included in the response. The responses are more relevant than the previous hierarchical model.
* `digital-central-knowledge-base-poc-semantic` [AWS console page]
 * Semantic Chunking strategy
  * Max Chunk size 300
  * Buffer: 1
  * Breakpoint threshold: 95%
 * **Observations:**Chunks have relevance similar to hierarchical model, for the amount of data we have. The strategy could result in smaller chunks depending on the data provided, resulting in lost context.
**Recommendation:** Use _Hierarchical chunking_ with a relatively small parent chunk size. Semantic appears equally relevant, but has the drawback of losing some context and having the additional cost of the FM used to chunk the data.
#### Testing the Knowledge Bases
The data store used for the POC contains documents for Launch Acceleration and Digital Central. To test the response from the KBs, either open the aforementioned KB links and check the response chunks returned for a given query, or invoke the POC Lambda to view the response provided by the `anthropic.claude-v2` FM using the top 2 chunks.
​
Here are sample commands to test the Lambda:

```
// Install wscat and run the following command  
wscat -c "wss://3jtplly68j.execute-api.us-west-2.amazonaws.com/beta"  
  
// Use the following payloads  
{"message": "what is Digital Central","knowledgeBaseName": "Basic"}  
{"message": "what is Digital Central","knowledgeBaseName": "LargeHierarchy"}  
{"message": "what is Digital Central","knowledgeBaseName": "SmallHierarchy"}  
{"message": "what is Digital Central","knowledgeBaseName": "Semantic"}
```
#### Testing the Knowledge Base Sync
Leveraging the aforementioned Lambda, sync KBs by running the following commands, which would trigger a `StartIngestionJob` request.

```
// Install wscat and run the following command  
wscat -c "wss://3jtplly68j.execute-api.us-west-2.amazonaws.com/beta"  
  
// Use the following payloads  
{"action":"sync","knowledgeBaseId":"RJOCXQ56NX","dataSourceId":"CTHP6BAQSK"}  
{"action":"sync","knowledgeBaseName":"Basic"}
```


## Comments

### Comment Thread 1 {#comment-1}

> processed data

Prashant Brahme: I'm assuming this is the same processed data that is mentioned in Dan's doc. And your doc is a continuation of what happens with that data?

Nitish Sekar: Correct

### Comment Thread 2 {#comment-2}

> image

Prashant Brahme: or rather all types of media?

Nitish Sekar: Based on the docs I've read, not sure we can process videos. But static multimodal content in general, yes.

### Comment Thread 3 {#comment-3}

> recommendation is to go with the Default parsing strategy.

Shashank Agarwal: If needed, Is it easy to switch to a different model later on?

Nitish Sekar: Yup


### Other Comments

> Thread 1

Daniel Saw: Custom chunking may be good to explore as a future enhancement when we have a standard defined structure for documentation in DC as documents can be pre-processed into a defined format that is optimal for retrieval.
👍 1

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | xsClAQoLZfuw |
| Quip doc | Ub69AXYIF9hK |
| Quip doc | MvvxAf7PooY4 |
| Quip doc | eDvyAjI9C8Bj |
| Quip doc | 5QnhAJ6NOVET |
| Quip doc | Hlz8ASdqQZJF |
| Wiki page | Users/kabekhan/Quip/AWSKendravsEmbeddingsLLMOpenSearch/ |
| Wiki page | D2AS/Pegasus/AMASearch/Design/RetrieveAPI/ |
| SIM | P197000945 |
