# Parker Conversation History - Low Level Design

| Field | Value |
|---|---|
| Type | Quip document |
| ID | d4EnAuhNVhaM |
| Project | Federated KB |
| Words | 4306 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- 1. Overview
  - 1.1. Problem Statement
  - 1.2. Design Principles
  - 1.3. Assumptions
- 2. Current State
  - 2.1. DDB Schema \(Conversation Table\)
  - 2.2. Existing GSI
  - 2.3. Current Source Flow
- 3. Proposed Changes
  - 3.1 Store EmbeddedApplication at Conversation Level
  - 3.2 New GSI for Per-App Queries
  - [💬](#comment-3)3.3 Parker Native vs Embedded History (Mutual Exclusivity)
- 4. API Design
  - 4.1. Pagination Approach
  - 4.2. List Conversations
  - 4.3. Get Conversation Messages
  - 4.4. Delete Conversation \(Future\)
- 5. Data Migration
- 6. Open Questions
  - Fine-Grained Filtering by Tool Name \(Requires Product Input\)
- Appendix
  - References:
  - 2. Estimates
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}
  - Comment Thread 5 {#comment-5}
  - Comment Thread 6 {#comment-6}
  - Comment Thread 7 {#comment-7}
  - Comment Thread 8 {#comment-8}
  - Other Comments

## Content

## 1. Overview
This document defines the design for Parker's Conversation History API - enabling both the **Parker Embeddable Component** (per-app scoped history) and **Parker's native chat** (full user history) to retrieve past conversations.
### 1.1. Problem Statement
When native apps (e.g., PromosAI, Launch Acceleration) embed Parker via the embeddable component, their users need to see conversation history [💬](#comment-1)scoped to that app only. A PromosAI user should only see their promotion-related conversations not all Parker conversations.
​
Additionally, Parker's native chat UI will need a full conversation history feature (north star). The API and DDB schema must support both use cases without re-architecture.
### 1.2. Design Principles
* **Extensible**: Supports per-app history today and full user history tomorrow
* **Efficient**: Each query pattern has a dedicated GSI, no scan/filter at scale
* **Backwards-compatible**: No breaking changes to existing conversation storage or retrieval
* **Self-service**: Source identification is set by the embedding app at connection time
### 1.3. Assumptions
* Parker native history and embedded application history are **mutually exclusive,** Parker's history view should not show embedded app conversations, and vice versa.
* Conversation history retention period is not defined yet, no TTL for P0.
* A user will not have a very high volume of conversations per app (< 100 within typical usage). Pagination is included as a safety mechanism.
* The MONS app name (`a2z:mons\_app\_name`) is the canonical identifier for the source application.
## 2. Current State
### 2.1. DDB Schema \(Conversation Table\)
**Primary Key:**`PartitionKey` (String), `SortKey` (String)
#### 2.1.1. Record Types
**Conversation Metadata **PK: `CONVERSATION#{conversationId}`, SK: `METADATA`
||Attribute|Type|Description|
|---|---|---|---|
|1|Type|String|"CONVERSATION"|
|2|ConversationId|String|Unique conversation identifier|
|3|UserAlias|String|User who owns the conversation|
|4|Status|String|ACTIVE or ARCHIVED|
|5|CreatedAt|Number|Timestamp (ms) when conversation started|
|6|UpdatedAt|Number|Last update timestamp|
|7|StartTime|Number|Conversation start time|
|8|LastActivityAt|Number|Last message timestamp|
|9|MessageCount|Number|Total messages in conversation|
|10|ConversationMetadata|Map|ConnectedAt, LastConnectedAt, ReconnectCount, WeblabTreatments|

**Message** PK: `CONVERSATION#{conversationId}`, SK: `MSG#{timestamp}#{messageId}`
||Attribute|Type|Description|
|---|---|---|---|
|1|Type|String|"MESSAGE"|
|2|MessageId|String|Unique message identifier|
|3|ConversationId|String|Parent conversation|
|4|ParentMessageId|String|Message this responds to|
|5|Content|String/Map|Message content|
|6|Role|String|"user" or "assistant"|
|7|Sequence|Number|Message sequence number|
|8|Status|String|PENDING, STREAMING, COMPLETED, FAILED|
|9|UserAlias|String|Message author|
|10|CreatedAt|Number|Timestamp (ms)|
|11|UpdatedAt|Number|Last update timestamp|
|12|Performance|Map|TotalLatency, FirstTokenTime, TokensPerSecond, TotalTokens, TimeOutOccurred|
|13|ResponseMetadata|Map|ContentFiltered, EndTurn, GuardrailIntervened, GuardrailBlocked, GuardrailMasked, MaxTokensReached, ToolUseRequired|
|14|MessageMetadata|Map|Source (app name for KB reranking), Origin (component/CX)|
|15|NormalizedQuery|String|Rewritten query for multi-turn context|
|16|NormalizationMetrics|Map|Latency, token counts, guardrail action|

**JWT Tokens** PK: `CONVERSATION#{conversationId}`, SK: `JWT`
||Attribute|Type|Description|
|---|---|---|---|
|1|ConversationId|String|Parent conversation|
|2|UserAlias|String|Token owner|
|3|JwtTokens|Map|dcBopsToken, dcUopsToken|
|4|CreatedAt|Number|Timestamp (ms)|
|5|UpdatedAt|Number|Last update timestamp|
|6|ExpiresAt|Number|TTL - auto-deletion time|

### 2.2. Existing GSI
||GSI Name|Partition Key|Sort Key|Purpose|
|---|---|---|---|---|
|1|UserHistoryGSI|`UserAlias` (String)|`CreatedAt` (Number)|List all conversations for a user|

**Note:** Only METADATA records have `UserAlias` at the top level, so only they appear in this GSI (sparse index).
### 2.3. Current Source Flow
* `source` arrives in `body.queryContext.source` with each WebSocket message
* Stored per-message in `MessageMetadata.Source` used for KB retrieval reranking
* **NOT** stored at the conversation METADATA level
* Not passed during `$connect`
## 3. Proposed Changes
### 3.1 Store EmbeddedApplication at Conversation Level
**Change**: When a conversation originates from an embedded component, store an `EmbeddedApplication` attribute on the conversation METADATA record. This attribute is **only set for embedded component conversations** - Parker native conversations do not have it.
​
**Why**: Teams embedding Parker (e.g., PromosAI) need to filter conversation history to show only conversations from their app. Storing this at the conversation level enables GSI-based queries without scanning messages.
​
**How source is determined**: The embeddable component automatically reads the app name from the host page's MONS meta tag `<meta name="a2z:mons\_app\_name" content="AppName">`. Host apps don't need to explicitly pass it, it's derived from their existing MONS registration:

```
document.querySelector('meta[name="a2z:mons_app_name"]')?.getAttribute("content")  

```
This is passed as a query parameter on WebSocket connect:

```
wss://api.example.com?userAlias=jdoe&conversationId=abc123&weblabTreatments=...&EmbeddedApplication=PromosAI
```
**DDB METADATA record** (new attribute `EmbeddedApplication`):

```
{  
  "PartitionKey": "CONVERSATION#abc123",  
  "SortKey": "METADATA",  
  "Type": "CONVERSATION",  
  "UserAlias": "jdoe",  
  "EmbeddedApplication": "PromosAI[💬](#comment-2)#1716900000000",  
  "CreatedAt": 1716900000000,  
  "LastActivityAt": 1716900060000,  
  "MessageCount": 5,  
  "Status": "ACTIVE",  
  "ConversationMetadata": { ... }  
}  

```
**Key points:**`EmbeddedApplication` value is a composite: `{appName}#{createdAt}` (e.g., `"PromosAI#1716900000000"`). Only set for embedded component conversations
​
**New attributes on METADATA record:**
||Attribute|Type|When populated|Description|
|---|---|---|---|---|
|1|`EmbeddedApplication`|String|Only for embedded component conversations|Composite value: `{appName}#{createdAt}` (e.g., `"PromosAI#1716900000000"`)|
|2|`Title`|String|After first user message|First user message truncated to 100 chars. Set once using `if\_not\_exists`.|

### 3.2 New GSI for Per-App Queries
||GSI Name|Partition Key|Sort Key|Purpose|
|---|---|---|---|---|
|1|EmbeddedAppHistoryGSI (new)|`UserAlias` (String)|`EmbeddedApplication` (String)|List conversations for a user filtered by app|

**How it works:**
- PK: `UserAlias` same user identifier as existing GSI
- SK: `EmbeddedApplication` composite value like `{appName}#{createdAt}` (e.g., `"PromosAI#1716900000000"`)
- Query with `begins\_with\("PromosAI#"\)` to get all conversations from PromosAI, sorted by time
#### 3.2.1. Query Patterns Supported
||Use Case|GSI Used|Query|
|---|---|---|---|
|1|All conversations for a user (north star)|UserHistoryGSI|PK = `{userAlias}`, SK descending|
|2|Per-app conversations (embedded)|EmbeddedAppHistoryGSI|PK = `{userAlias}`, SK `begins\_with\("{appName}#"\)`, descending|
|3|All messages in a conversation|Main table|PK = `CONVERSATION#{id}`, SK `begins\_with\("MSG#"\)`|
|4|Conversation metadata|Main table|PK = `CONVERSATION#{id}`, SK = `METADATA`|

### [💬](#comment-3)3.3 Parker Native vs Embedded History (Mutual Exclusivity)
#### Approach A: FilterExpression on existing GSI
* **Parker native history**: Query `UserHistoryGSI` with `FilterExpression: attribute\_not\_exists\(EmbeddedApplication\)` returns only conversations without the attribute
* **Embedded app history**: Query `EmbeddedAppHistoryGSI` with `begins\_with\("{appName}#"\)` sparse GSI only contains embedded conversations
* `EmbeddedApplication` is only set for embedded component conversations
||Pros|Cons|
|---|---|---|
|1|No backfill required existing records work as-is|FilterExpression reads all items then filters post-query (DDB still consumes read capacity for filtered items)|
|2|Simple embedded conversations opt-in to the attribute|With `limit: 10`, may return fewer items than requested if some get filtered out (inconsistent page sizes)|
|3|Sparse GSI only embedded records indexed|Two different query patterns for the same conceptual operation (list history)|

#### Approach B: Store MONS app name for ALL conversations \(including Parker native\)
* **Parker native history**: Query `EmbeddedAppHistoryGSI` with `begins\_with\("DigitalCentralHome#"\)`
* **Embedded app history**: Query `EmbeddedAppHistoryGSI` with `begins\_with\("PromosAI#"\)`
* ALL conversations get `EmbeddedApplication` set (Parker native = `"DigitalCentralHome#<createdAt>"`)
||Pros|Cons|
|---|---|---|
|1|Single GSI, single query pattern for all history views|Requires backfill for existing conversations (add `"DigitalCentralHome#<createdAt>"` to all existing METADATA records)|
|2|No FilterExpression consistent page sizes with `limit`|Every conversation writes to the GSI (no sparse optimization)|
|3|Clean API: same parameter (`embeddedApplication`) for both Parker and embedded apps|Naming is slightly misleading `EmbeddedApplication` for non-embedded conversations|
|4|MONS app name already available on all pages (`DigitalCentralHome`)|Backfill script needed before Parker native history can work|

#### Summary
||A|Approach A (FilterExpression)|Approach B (All conversations in GSI)|
|---|---|---|---|
|1|Backfill needed|No|Yes|
|2|Query pattern|Two different patterns|Single pattern|
|3|Page size consistency|Inconsistent (filter post-query)|Consistent|
|4|GSI writes|Only embedded conversations|All conversations|
|5|Complexity|Simpler setup, complex query|Complex setup (backfill), simple query|

---
## 4. API Design
### 4.1. Pagination Approach
We use **cursor-based pagination** (`nextToken` + `hasMore`) instead of offset-based pagination (`currentPage`, `numberOfPages`). This is the standard pattern for DynamoDB-backed APIs and aligns with industry practice for conversation/chat APIs.
​
**Why cursor-based:**
- DynamoDB natively returns a `LastEvaluatedKey` cursor maps directly to `nextToken`
- No total count query required (offset-based needs total to calculate pages)
- Consistent performance regardless of dataset size
​
**Industry references:**
- **AWS DynamoDB** uses `LastEvaluatedKey` / `ExclusiveStartKey` for pagination. No total count, no page numbers. (docs [AWS docs: Query.Pagination])
- **Slack API** (`conversations.history`) uses `next\_cursor` + `has\_more`. No `totalCount` or `currentPage`. ([docs](https://docs.slack.dev/reference/methods/conversations.history))
### 4.2. List Conversations
**Endpoint**: `GET /conversations`
​
**Query Parameters**:
||Parameter|Type|Required|Description|
|---|---|---|---|---|
|1|userAlias|String|Yes|User identifier|
|2|embeddedApplication|String|No|Filter by embedded app name (e.g., "PromosAI"). If omitted, returns all conversations using UserHistoryGSI|
|3|limit|Number|No|Max items to return per page (default: 10)|
|4|nextToken|String|No|Cursor for fetching next page of results|

**Response** (200 OK):

```
{  
  "conversations": [  
    {  
      "conversationId": "abc-123",  
      "title": "How do I create a promotion for...",  
      "createdAt": 1716900000000,  
      "lastActivityAt": 1716900060000  
    }  
  ],  
  "nextToken": "eyJQSyI6...",  
  "hasMore": true  
}  

```
**Notes**:
* Results sorted by `CreatedAt` descending (most recent first)
* `title` is the first user message (truncated to 100 chars) stored on the conversation METADATA record on first message
* When `embeddedApplication` is provided, queries `EmbeddedAppHistoryGSI` with `begins\_with\("{appName}#"\)`
* When omitted, queries `UserHistoryGSI` for all conversations
* `limit` maps directly to DynamoDB's `Limit` parameter (controls items per page)
* `nextToken` is a base64-encoded `LastEvaluatedKey` from DynamoDB
* `hasMore` indicates whether more results exist beyond the current page (true when DDB returns a `LastEvaluatedKey`)
### 4.3. Get Conversation Messages
**Endpoint**: `GET /conversations/{conversationId}`
​
**Path Parameters**:
||Parameter|Type|Required|Description|
|---|---|---|---|---|
|1|conversationId|String|Yes|The conversation to retrieve messages for|

**Response** (200 OK):

```
{  
  "conversationId": "abc-123",  
  "messages": [  
    {  
      "messageId": "msg-001",  
      "role": "user",  
      "content": "How do I create a promotion?",  
      "createdAt": 1716900000000  
    },  
    {  
      "messageId": "msg-002",  
      "role": "assistant",  
      "content": "To create a promotion in DC...",  
      "createdAt": 1716900005000  
    }  
  ]  
}  

```
**Notes**:
​
- Returns all messages in the conversation sorted by timestamp ascending (chronological order)
- Query: Main table with `PK = CONVERSATION#{conversationId}`, `SK begins\_with\("MSG#"\)`
- No pagination conversations are expected to have low message count (avg <3 turns)
- **Authorization**: Backend validates that the requesting user's `userAlias` matches the conversation's `UserAlias` on the METADATA record. Users can only view their own conversations.
​
### 4.4. Delete Conversation \(Future\)
**Endpoint**: `DELETE /conversations/{conversationId}`
​
Sets conversation Status to ARCHIVED (soft delete). Not in scope for Phase 1 but the schema supports it.
---
## 5. Data Migration
For existing conversations (created before this change):
* They have no `EmbeddedApplication` attribute they won't appear in `EmbeddedAppHistoryGSI`
* They WILL still appear in `UserHistoryGSI` (existing GSI, unchanged)
**Migration depends on approach chosen \(see Section 3.3\):**
* **Approach A \(FilterExpression\)**: No migration needed. Existing records have no `EmbeddedApplication` attribute, so they naturally show up as Parker native conversations and are excluded from embedded app queries.
* **Approach B \(All conversations in GSI\)**: Requires a backfill script to set `EmbeddedApplication = "[💬](#comment-4)DigitalCentralHome#<createdAt>"` on [💬](#comment-5)all existing METADATA records. Without this, existing conversations won't appear in Parker native history (since it would query `EmbeddedAppHistoryGSI` with `begins\_with\("DigitalCentralHome#"\)`).
---
## 6. Open Questions
* Should `preview` (first message snippet) be projected into the GSI, or fetched lazily on list?
* Max conversation retention period? (TTL on old conversations)
* [💬](#comment-6)[💬](#comment-7)Should we support conversation "titles" (auto-generated from first message)?
### Fine-Grained Filtering by Tool Name \(Requires Product Input\)
**Question**: Should users be able to filter conversation history by which tool/agent was invoked? For example, show only conversations where the PromosAI agent was triggered (vs all conversations from the PromosAI app).
​
**Use case**: A user has 20 conversations in PromosAI some were just KB questions, others actually invoked the PromosAI agent. Should the history view allow filtering to show only agent-invoked conversations?
​
**Proposed approach \(if needed\)**: - Store a `ToolsInvoked` attribute (String Set) on the METADATA record - Updated each time a tool is invoked in the conversation (e.g., `\["PromosAI\_\_\_createPromotion", "LaunchAcceleration\_\_\_getLaunchStatus"\]`) - List Conversations API adds optional `toolName` parameter uses `FilterExpression: contains\(ToolsInvoked, :toolName\)`
​
**Trade-offs**: - Extra DDB write on every tool invocation (update METADATA record). FilterExpression reads all items then filters same pagination inconsistency as Approach A: FilterExpression on existing GSI [Quip doc d4EnAuhNVhaM] - Adds complexity to the API surface
​
**Recommendation**: Start with coarse-grained filtering (by `EmbeddedApplication`) for P0. Add tool-level filtering as P1 if product confirms the requirement.
---
## Appendix
### References:
[AWS docs: Query.Pagination]
https://docs.slack.dev/reference/methods/conversations.history
https://docs.slack.dev/apis/web-api/pagination/
​
> STOP READING FROM HERE### 1. Implementation Details 
#### 1.1 Backend Changes
**WebSocket Handler \(handle\_request in websocket.py\)**
​
Extract `source` from query params during `$connect`:

```
# In handle_request, $connect route  
source = query_string_parameters.get("source", "Parker")  

```
Pass to `register\_connection`:

```
self.connection_mgr.register_connection(  
    connection_id,  
    conversation_id,  
    user_alias,  
    weblab_treatments,  
    jwt_tokens=jwt_tokens,  
    source=source,  
)  

```
**Connection Manager \(register\_connection in connection.py\)**
​
Add `source` parameter and store in METADATA:

```
def register_connection(self, ..., source: str = "Parker") -> None:  
    # In new conversation creation:  
    self.conversation_database.put_item(  
        Item={  
            ...  
            "Source": source,  
            "UserAlias#Source": f"{user_alias}#{source}",  # GSI2 PK  
            ...  
        }  
    )  

```
**New History Lambda**
​
A separate Lambda function handling the REST API:

```
def list_conversations(user_alias, source, limit, next_token):  
    if source:  
        # Use GSI2  
        response = table.query(  
            IndexName="UserSourceHistoryGSI",  
            KeyConditionExpression="#pk = :pk",  
            ExpressionAttributeNames={"#pk": "UserAlias#Source"},  
            ExpressionAttributeValues={":pk": f"{user_alias}#{source}"},  
            ScanIndexForward=False,  
            Limit=limit,  
            ExclusiveStartKey=decode_token(next_token) if next_token else None,  
        )  
    else:  
        # Use GSI1 (all conversations)  
        response = table.query(  
            IndexName="UserHistoryGSI",  
            KeyConditionExpression="UserAlias = :pk",  
            ExpressionAttributeValues={":pk": user_alias},  
            ScanIndexForward=False,  
            Limit=limit,  
            ExclusiveStartKey=decode_token(next_token) if next_token else None,  
        )  
    return response  

```
#### 1.2 CDK Changes
**Conversation Table \(conversationStack.ts\)**
​
Add GSI2:

```
globalSecondaryIndex: [  
  {  
    indexName: ConversationTableAttributes.[💬](#comment-8)GSI1_NAME,  
    partitionKey: ConversationTableAttributes.GSI1PK,  
    partitionKeyType: ConversationTableAttributes.GSI1PK_TYPE,  
    sortKey: ConversationTableAttributes.GSI1SK,  
    sortKeyType: ConversationTableAttributes.GSI1SK_TYPE,  
  },  
  {  
    indexName: ConversationTableAttributes.GSI2_NAME,  
    partitionKey: ConversationTableAttributes.GSI2PK,  
    partitionKeyType: ConversationTableAttributes.GSI2PK_TYPE,  
    sortKey: ConversationTableAttributes.GSI2SK,  
    sortKeyType: ConversationTableAttributes.GSI2SK_TYPE,  
  },  
],  

```
**Constants \(constants.ts\)**
​
Add GSI2 attributes:

```
export enum ConversationTableAttributes {  
  // ... existing ...  
  GSI2_NAME = 'UserSourceHistoryGSI',  
  GSI2PK = 'UserAlias#Source',  
  GSI2SK = 'CreatedAt',  
  GSI2PK_TYPE = 'STRING',  
  GSI2SK_TYPE = 'NUMBER',  
}  

```
New REST API Stack

```
const historyLambda = new Function(this, 'HistoryLambda', { ... });  
const httpApi = new HttpApi(this, 'HistoryApi', {  
  corsPreflight: {  
    allowOrigins: ['[internal link removed: dc]'],  
    allowMethods: [HttpMethod.GET],  
  },  
});  
httpApi.addRoutes({  
  path: '/conversations',  
  methods: [HttpMethod.GET],  
  integration: new HttpLambdaIntegration('ListConversations', historyLambda),  
});  
httpApi.addRoutes({  
  path: '/conversations/{conversationId}/messages',  
  methods: [HttpMethod.GET],  
  integration: new HttpLambdaIntegration('GetMessages', historyLambda),  
});  

```
#### 1.3 Frontend Changes \(Embeddable Component\)
On chat panel open:

```
const { conversations } = await fetch(  
  `/api/conversations?userAlias=${alias}&source=${appName}`  
).then(r => r.json());  

```
Display conversation list. On select, load messages:

```
const { messages } = await fetch(  
  `/api/conversations/${conversationId}/messages`  
).then(r => r.json());  

```
### 2. Estimates
||Task|Dev Days|
|---|---|---|
|1|CDK: Add GSI2 + constants|1|
|2|Backend: source on $connect + register_connection|1|
|3|Backend: History Lambda (list + get messages)|3|
|4|CDK: REST API Gateway + Lambda stack|2|
|5|Frontend: Conversation list UI in embeddable component|3|
|6|Testing: Integration tests + unit tests|2|
|7|Buffer|8|
|8|**Total**|20 dev-days|


## Comments

### Comment Thread 1 {#comment-1}

> scoped to that app only

Phyllis Jin: What is the criteria? Conversation happened within the app or the conversation content related to the app?

Vaibhav Tyagi: teams like Promos AI has a requirement that they want to show conversation history of parker for the conversations which happened via the parker embedded component inside their native app. 

https://quip.com/kdsCA7gjU60O#temp:C:WUc19e1fe1fad7f4c66a7d68ef44

Nitish Sekar: Requirements aren't final yet. We can assume that each embedded component will be mapped to a tool specific to that application. So we would either:

1. filter based on app of origin (coarse grained)

2. filter based on conversations that trigger said tool + the app of origin (fine grained)

### Comment Thread 2 {#comment-2}

> #1716900000000

Deepika Balam: why timestamp in embedded application name?

Vaibhav Tyagi: so that sorting based upon timestamp becomes easier. Lesser latency

### Comment Thread 3 {#comment-3}

> 3.3 Parker Native vs Embedded History (Mutual Exclusivity)

Deepika Balam: What is your recommended approach?

Vaibhav Tyagi: B

### Comment Thread 4 {#comment-4}

> DigitalCentralHome

Nitish Sekar: NIT: I'd prefer DigitalCentralTrim or Parker. If in the future, we want to add an embedded component on the DC home app, this would no longer work.
👍 1

### Comment Thread 5 {#comment-5}

> all existing METADATA records.

Nitish Sekar: This can't be applied to all records. For conversations with the first message being of the format `What is the launch status of clientOnboardingId=`, the embedded application would be `LaunchAcceleration`. We should also update the embedded component for the LA summary to add the query param mentioned above, as a pre-requisite.
👍 1

### Comment Thread 6 {#comment-6}

> Should we support conversation "titles" (auto-generated from first message)?

Kyle Short: so looking again at Gemini, it looks like it is just the first query message is the conversation "title". Same for AtoZ. AtoZ does support renaming the conversation, but if we want that that should be a P1 requirement

Nitish Sekar: I'd push back against ever adding that as a req. No justifiable ROI against the effort

Kyle Short: yeah, it would mostly just be an argument of should we try to get as much parity with AtoZ or not honestly

### Comment Thread 7 {#comment-7}

> Should we support conversation "titles" (auto-generated from first message)?

Kyle Short: so looking again at Gemini, it looks like it is just the first query message is the conversation "title". Same for AtoZ. AtoZ does support renaming the conversation, but if we want that that should be a P1 requirement

Nitish Sekar: I'd push back against ever adding that as a req. No justifiable ROI against the effort

Kyle Short: yeah, it would mostly just be an argument of should we try to get as much parity with AtoZ or not honestly

### Comment Thread 8 {#comment-8}

> GSI1_NAME

Phyllis Jin: Can we use the actual name as the enum key not the GSI1 and GSI2?
👍 1


### Other Comments

> Thread 1

Kyle Short: let's also be specific on the mechanism for determining source as well, i.e. MONS app metadata

NVM, I see you specified that further down in the section

---

> Thread 2

Kyle Short: I'd also recommend adding a time based filter, i.e. fetch conversations within the last 30 days (current AtoZ pattern)

or, we just manage that based on our retention period

Vaibhav Tyagi: i would recommend us to provide last 30 days chat history something similar to what AtoZ does.
👍 1

Nitish Sekar: Maybe a product question too? How long do we want to retain conversation history moving forward? If we will have a fixed TTL, we could just have pagination.
👍 1

---

> Thread 3

Kyle Short: If we're providing the nextToken, the response should also support pagination variables as well.
👍 1

i.e. currentPage, numerOfPages, nextPage

Vaibhav Tyagi: yes, can add that as well.

---

> Thread 4

Kyle Short: AtoZ keeps messages for the last 30 days, we should figure out what the industry standard is

Nitish Sekar: This would also be impacted by requirements tenant teams have. Would Promos AI need a history beyond 1 month?

Kyle Short: yeah, fair enough

---

> Thread 5

Phyllis Jin: If I remember correctly, even for GSI, the partition key has to be exact match, if you only provide userAlias, it can't return the full history

Vaibhav Tyagi: will be using existing UserHistory GSI for that: https://quip.com/d4EnAuhNVhaM#NVD9CA7Z91p

---

> Thread 6

Kyle Short: What is the optional enhancement? We might want to generate the preview based on a summary of the conversation instead of just the first query message. Not sure what the LOE for that would be or what the industry practice is

Vaibhav Tyagi: i can look into this, will add more details.

Kyle Short: I think that can be added a P1 enhancement (unless we get direct requirements from product)
👍 1

Nitish Sekar: I think the first user query suffices, but we can bring this up with Hesham.
👍 1

Kyle Short: yeah, that makes sense. I could be wrong, but I think gemini for example does summarize the conversation (to some extend). Probably worth investigating the enhancement as a follow up and depending on what product says

---

> Thread 7

Nitish Sekar: Would we then remove `source` from the message records? We wouldn't be able to do that as it was a requirement to ensure a conversation can have valid reranked chunks if it spans a user's session across applications. 

Given these two differing scopes for how we record `source`, I'd recommend a different field - like `EmbeddedApplication` maybe?

---

> Thread 8

Nitish Sekar: Rationale for this? What if we have DC-specific documentation that should be reranked?

Vaibhav Tyagi: we can store as DigitalCentralHome as well. Either works, and now when i think about it storing as DigitalCentralHome is better if we add DC specific documents such as on-boarding guides. But currently we dont have it.

---

> Thread 9

Kyle Short: Just a NIT, probably should just simplify to `/conversations/{conversationId}` (without the messages string unless we think there will be additional methods required that require the full suite of CRUD operations. I think having the singular endpoint with just `GET/DELETE` simplifies the API definition
👍 2

---

> Thread 10

Phyllis Jin: HL: can we show the full table schema and better understand what are the columns we propose to add?
👍 1

---

> Thread 11

Nitish Sekar: This means we would need to create a new attribute to store values in the format `userAliasn#source`?

Vaibhav Tyagi: yes

---

> Thread 12

Phyllis Jin: If I understand correctly, we are proposing to add new column - source following pattern UserAlias#Source, so we can use it to build the second GSI. 

If yes, then this seems duplicated TBH, can we just have UserAlias to be the PK and Source to be the SK?

Vaibhav Tyagi: Are you saying we should update our existing GSI? our existing GSI already has a SK. If am not wrong DDB doesn't allow to update the SK once active right?

---

> Thread 13

Nitish Sekar: I think we need a way to differentiate between conversations initiated from embedded applications, and organic multi turn conversations. 

For instance, in the north start history component, I don't want to see the conversations which are just LA summaries on the dashboard.

---

> Thread 14

Nitish Sekar: I think limit is overkill as a P0 requirement. We've seen that organic conversations with Parker avg. < 3 turns. Which is an acceptable payload size. Unless we see the avg. turns per conversation exceed 10 or 20, we don't need a limit. It would also simplify the frontend rendering logic.

---

> Thread 15

Nitish Sekar: I don't think we need a backfill for `Parker`, but we need a backfill for the launch summary component.

---

> Thread 16

Aaron Lin: How does this work for teams that own multiple Mons applications? For example, we own DCHome, DCIntake, DCFeatureHub etc. Do we want to treat these all as individual applications? What if a team wants the conversation history to be consolidated across multiple applications.

Vaibhav Tyagi: For DC - Parker overall History will be used.

For LA - embedded components like LaunchSummary will have its own history.

So, each native applications will have its own history. DCIntake,DCFeatureHub etc all lies under DC

Aaron Lin: Ah got it, it's only for embedded components, not for parker chats performed on different tenant applications. 

But for further clarification on LA Launch Summary Parker component, you will just be able to see all the history of every launch in one view? and do we care which embedded component produced the message if we plan on having multiple embedded components per app?

Vaibhav Tyagi: we have made an assumption that we don't care which embedded component produced the message. As we dont see use-cases of teams having multiple embedded components per application. As chat interaction should be done once.
👍 1

---

> Thread 17

Phyllis Jin: Can we have both? Since each conversation has a TTL, so all old records will be removed someday. For new conversation, we have the DigitalCentralHome# as the prefix, but we can have a concurrency query with filter expression

Then the filter expression can be removed some day

Another benefit I can see for this option is when the requirement for native history changed, we can add the native tag to other conversations as well. it could be NATIVE#APP#TIME

Vaibhav Tyagi: my recommendation is to only use Approach B. Back-filling is doable and is not that hard in implementation. We can create one script for the back fill. With this approach the overall latency will be reduced.

---

> Thread 18

Kyle Short: I don't think this would always be the case. LA for example would be LaunchAcceleration# since we don't use the embedded component there

Vaibhav Tyagi: yes, if we have embedded component of parker inside LA then it will be LaunchAcceleration# otherwise if we interact with parker then it wont be an embedded component so it will default to Parker/DigitalCentralHome. We set this only for embedded components.

Kyle Short: got it, so for the native parker case, we wouldn't care/read the application metadata at all, is that correct?

Vaibhav Tyagi: yes
👍 1

---

> Thread 19

Kyle Short: is there a corresponding recommended user CX for this pattern. Without current page/page numbers our current pagination CX won't work natively out of the box. We could investigate an "infinite" scroll type cx for this, but should match this to the industry standard CX for token based pagination

Vaibhav Tyagi: i have referred to industry standards for pagination.

Ddb recommends to use cursor based pagination. 

ref:

[AWS docs: Query.Pagination]

https://docs.slack.dev/reference/methods/conversations.history

https://docs.slack.dev/apis/web-api/pagination/

Kyle Short: oh my comment is more related to "how does a user request the next page"

I'm not pushing back against the approach, I just want to understand if we know what the user CX will be using the token approach

## Links found

_No links found._
