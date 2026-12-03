# Parker-Amplify Integration

| Field | Value |
|---|---|
| Type | Quip document |
| ID | WQbsAAduJlRr |
| Project | RAGAS gate |
| Words | 1788 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Overview
- Requirements
- Potential Solution
  - Update Existing Keyword Extraction Logic and create new Lambda
- Appendix
  - Appendix 1: References
  - Appendix 2: Amplify Invocation via Function Calling, Proof-of-concept
  - Appendix 3: Test Queries and Topics
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}

## Content

## Overview
As a part of the Digital Central chatbot implementation, we want to explore integration with data sources other than our own application registry knowledge base [Quip doc FXnSALyZD6X0: Digital Central Knowledge Base and Ingestion]. One such candidate is Amplify AI [Quip doc Zh8VAK1b7QoP: Amplify AI Product Review 116]. We have previously looked into integrating Amplify with _Parker_ - Digital Central’s virtual assistant - in its current state, and identified limitations in how SIM data is currently ingested and relevance scores are assigned. More information [Quip doc BfQDAcmIPrDz: Amplify AI Integration with Digital Central].
​
To proceed with the integration, we need to come up with a new solution for SIM data ingestion and relevance score calculation. This purpose of this document is to brainstorm different approaches for the same, and align on the solution prior to implementation. This document will also contain information on the best way to integrate with _Parker_.
## Requirements
Any integration for Amplify with _Parker_ should satisfy the following requirements:
* [P0] The Amplify API/Lambda should be able to receive a user’s query, and extract the most relevant key phrases from it, along with the corresponding score.
* [P0] The Amplify API/Lambda should be able to return the most relevant SIM IDs on the basis of these key phrases.
* [P0] The Amplify API/Lambda should only return the most recent results (let’s say SIMs from the most recent 3 years)
* [P0] The distribution of SIM IDs provided by Amplify’s API should reflect the relevance scores of the extracted key phrases. _\(Elaborated on in Solution 1: Update Existing Keyword Extraction Logic and create new Lambda [Quip doc WQbsAAduJlRr]\)_
Non-functional requirements:
* [P0] The Amplify API latency [💬](#comment-1)should not exceed 4s.
## Potential Solution
### Update Existing Keyword Extraction Logic and create new Lambda
Currently, Amplify AI uses this prompt [package AmplifyAI, file src/amplify_ai/const/prompt.py L30-L60] to extract keywords from SIM data before storing the results in DDB. The DDB records are partitioned based on the encrypted keywords, and sorted based on the “knowledge base ID”, i.e. the source SIM folder identifier. Each record contains the list of relevant SIM IDs mapped to their relevance score. There is no additional metadata around the SIM.
​
We can improve this ingestion logic as follows:
* Instead of extracting single word keywords, we can extract “key phrases” from SIM content along with the corresponding relevance score.
* We can explore generating more granular relevance scores by using prompting alone.
* Update the DDB table schema to contain additional metadata. The current schema is inefficient to query and filter SIMs based on metadata such as creation timestamp or last updated timestamp. We can partition the records based on the encrypted key phrases, but sort them based on SIM creation or update timestamp. Each record can then contain fields for KB ID, SIM ID, relevance score, timestamps etc.   
This would mean that instead of having a partition contain `M` records - `M` being the number of KB IDs, with each record containing `K` SIM IDs for the partition keyword - we will have each partition contain `M\*K` records.
Once we have the new granular DDB records, we will create a new Lambda that vends this information back to _Parker_. This lambda will have to satisfy the aforementioned requirements and return the most relevant SIM IDs.
​
Elaborating on requirement #4 above, the lambda will have to return the most relevant SIMs for the most relevant extracted key phrases. For instance, if the user says `“how can I onboard my application to digital central”`, the extracted keywords would ideally have a relevance score distribution like:

```
"digital central": 0.4  
"onboard": 0.4  
"digital" 0.1  
"central": 0.1
```
Once you have this distribution, you fetch the most relevant recent SIM IDs from DDB for each of these key phrases. Then, you sort the SIM IDs on the basis of the SIM ingestion relevance score **_weighted against_** the relevance score for the key phrases extracted from the user’s query. SIM IDs mapped to multiple key phrases will be ranked higher.
Once you have the ranked list, you return the top `N` results.
​
The Lambda can have a request-response model along the lines of:

```
Request:  
{  
    "query": string  
    "knowledgeBases": List (optional)  
    "maxKeywords": int (optional) // Max num of keywords to be extracted from the query using an FM  
    "topNResults": int (optional) // Top N results to be returned for each keyword  
}  
  
Response:  
{  
    "retrievalResults": [{  
        "id": string  
        "[💬](#comment-2)knowledgeBaseId": string  
        "score": float  
    }, ...]  
}
```
## Appendix
### Appendix 1: References
* Amplify AI Integration with Digital Central [Quip doc BfQDAcmIPrDz]
* Amplify AI - Product Review 11/6 [Quip doc Zh8VAK1b7QoP]
* Amplify v0 | High Level Design Document [Quip doc 0CCtAtq2DZY3]
* Amplify AI Pipeline [pipeline AmplifyAI]
* Amplify AWS Account (Beta): [internal link removed: iad.merlon]
* Maxis Threat Model [wiki: IssueManagement / SIMTicketing / ProgrammaticThreatModel]
Digital Central resources:
* Digital Central: Knowledge Base and Ingestion [Quip doc FXnSALyZD6X0]
* Digital Central - Data Ingestion Pipeline LLD [Quip doc MvvxAf7PooY4]
* Digital Central Chatbot Implementation Strategy [Quip doc c1GxANM1bn4B]
* Code references:
 * DigitalCentralGenAIAssistant [package DigitalCentralGenAIAssistant]: Parker backend package.
  * Follow the README [package DigitalCentralGenAIAssistant, file README.md] to set up the package locally and test.
 * Tool config definition  [package DigitalCentralGenAIAssistant, file src/digital_central_gen_ai_assistant/websocket_handler/tool/tools.py L34-L81]in `DigitalCentralGenAIAssistant`. The Amplify tool spec would be added here.
 * Tool invocation logic  [package DigitalCentralGenAIAssistant, file src/digital_central_gen_ai_assistant/websocket_handler/tool/tools.py L83-L164]would need to be updated to handle Amplify tool use.
### Appendix 2: Amplify Invocation via Function Calling, Proof-of-concept
**Owner:**[Quip doc KMd9EAYFiL0]Nitish Sekar [Quip doc KMd9EAYFiL0]
​
Parker is going to integrate with backend services and APIs by leveraging Bedrock’s function calling [AWS docs: tool-use] capabilities. We will be building a multi-turn conversational CX, where Parker will try to first answer based on context retrieved from our knowledge base. If that isn’t possible, we will try fetching from backend sources as applicable. Amplify AI would be one such use case.
​
Amplify invocation should only happen if Parker is unable to respond to a question or query based on the context fetched from the knowledge base. To test this, I tried using the following tool spec for Amplify:

```
{  
    "tools": [{  
        "toolSpec": {  
            "name": "get_relevant_issue_ids",  
            "description": "Fetch relevant references from Simple Issue Manager (SIM) for the user's most recent message, "  
                            "ONLY if you can't respond to the message based on the provided context alone. "  
                            "DO NOT use this tool if you are able to respond to a user's message based on the provided context. "  
                            "When using this tool, respond by saying that you can't directly respond to the user's message, "  
                            "and that you will try to fetch relevant SIMs.",  
            "inputSchema": {  
                "json": {  
                    "type": "object",  
                    "properties": {  
                        "query": {  
                            "type": "string",  
                            "description": "The most recent user message"  
                        }, "maxKeywords": {  
                            "const": 5  
                        }, "topNResults": {  
                            "const": 5  
                        }  
                    },  
                    "required": ["query", "maxKeywords", "topNResults"],  
                }  
            }  
        }  
    }]  
}
```
The description makes it clear that Amplify should be queried only if a definitive answer can't be provided using the KB. For the tool invocation, I tried hard-coding an error response:

```
{  
   "status": "error",  
   "content": {  
       "message": "Currently unavailable."  
   }  
}
```
With these changes in place, we get the following conversations:

```
# Scenario 1: Parker receives relevant context from our knowledge base  
# Result:     Tool use not required  
User:      how can I launch a new digital subscription?  
Assistant: Digital Central's Launch Acceleration (LA) console provides a self-service experience for launching new digital subscriptions. You can use it to launch either a 1P web subscription or In-App Purchase (IAP) subscriptions on Apple and Google...  
  
# Scenario 2: Parker can't answer based on context, and decides to call Amplify to fetch SIMs  
# Result:     Tool use was required  
User:      is pix a supported payment method for digital products?  
Assistant: I don't have enough information in the provided context to answer whether PIX is a supported payment method for digital products. Let me check if there are any relevant issues about this.  
  
(We return the hard-coded error response)  
Assistant: I apologize, but I cannot provide a definitive answer about PIX support for digital products as this information is not included in the provided context and I'm unable to fetch additional information at this time.  
  
# Scenario 3: User provides random queries that don't require KB context or Amplify invocation  
# Result:     Tool use not required  
User:      hello  
Assistant: Hello! How can I help you with Digital Central or digital product management today?
```
Based on this proof-of-concept, we can integrate Amplify's API/Lambda with Parker via function calling.
​
Once the integration is done, we still need to implement the correct approach to processing the response, i.e. whether to feed the response directly to the FM or to process it to render specific CXs such as the one I’ve documented in Appendix 2: Parker CX Proof-of-concept: Amplify AI Integration with Digital Central [Quip doc BfQDAcmIPrDz]. The intern can be guided on this at a later point.
### Appendix 3: Test Queries and Topics
**Owner:**[Quip doc KMd9EAYFiL0]Nitish Sekar [Quip doc KMd9EAYFiL0], [Quip doc QJI9EA1y7rh]Rohit Yaduvanshi [Quip doc QJI9EA1y7rh]
* Regional payment methods, such as PIX in Brazil. Test queries:
 * “is pix a supported payment method for digital products?”
 * “what is PIX?”
* ​
​
​


## Comments

### Comment Thread 1 {#comment-1}

> should not exceed 4s

Nitish Sekar: An arbitrary starting point. The rationale is that we want the UPL for each message in a chat to be 5s or lower. Def not more than 7-8 seconds. Assuming a worst case latency of 4s at Amplify, we might see an overall UPL of around 7-8s, taking into account network hops and the first token latency for the subsequent call to the foundation model.

### Comment Thread 2 {#comment-2}

> knowledgeBaseId

Rohit Yaduvanshi: what if the keyword is present in multiple knowledge bases? Should that impact the overall score?

Nitish Sekar: not necessarily. I think we should rank SIMs based on how many relevant keyphrases it contains. the different KBs those SIMs belong to shouldn't matter. But do share examples to the contrary if you can think of em.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | FXnSALyZD6X0 |
| Quip doc | Zh8VAK1b7QoP |
| Quip doc | BfQDAcmIPrDz |
| Quip doc | 0CCtAtq2DZY3 |
| Quip doc | MvvxAf7PooY4 |
| Quip doc | c1GxANM1bn4B |
| Quip doc | KMd9EAYFiL0 |
| Quip doc | QJI9EA1y7rh |
| Package | AmplifyAI |
| Package | DigitalCentralGenAIAssistant |
| Pipeline | AmplifyAI |
| Wiki page | IssueManagement/SIMTicketing/ProgrammaticThreatModel |
