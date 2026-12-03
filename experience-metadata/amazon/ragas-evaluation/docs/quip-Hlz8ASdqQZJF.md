# Digital Central Chatbot Design Decisions

| Field | Value |
|---|---|
| Type | Quip document |
| ID | Hlz8ASdqQZJF |
| Project | RAGAS gate |
| Words | 6137 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- [💬](#comment-1)Objective
- Use Cases
- [💬](#comment-3)Architecture
- Decisions
  - API Layer
  - Key Considerations
  - Architecture Choices
  - WebSocket API GW
  - Lambda Response Streaming
  - Server Sent Events
- Recommendation
- Tech Choice
  - Python vs Java
- InvokeModelWithResponseStream vs ConverseStream API
- Comparison for Chatbot use case.
- Recommendation
- Entities
- API
  - Decision : Session API as REST vs WebSocket Chat API for Session Management
  - Recommendation
- API
  - Session Management
  - WebSocket API for Chat
  - Data Flow
  - Feedback
- Data Model
  - Queries
- Appendix
  - BuilderHub Recommendation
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
  - Other Comments

## Content

## [💬](#comment-1)Objective 
Through this document, we will establish our high-level design decisions for DA GenAI solutions development, focusing on creating an extensible architecture that accommodates both current requirements and potential future use cases. We will structure our design choices to ensure maximum flexibility, allowing us to adapt and scale as new requirements emerge.
​
In POC phase, we will use these design principles to validate technical unknowns, test integration points and confirm our selected technologies can support our final solution effectively. By maintaining this forward-looking approach during our initial design and POC stages, we will identify potential challenges early and ensure our architectural decisions create a clear pathway to our production implementation. Our goal is to minimize redesign efforts while discovering and addressing technical uncertainties that could impact our final solution.
---
## Use Cases
* _**Domain-Specific Question Answering**_ - DA specific knowledge layer to augment to the queries for contextual response.
* **_Content Synthesis_** - Leverage the DA knowledge to consolidate unstructured data present in multiple documents and wikis to a structured and template style documents, potentially simplifying knowledge sharing and onboarding friction.
* [💬](#comment-2)**_Agentic UseCase_** -
---
## [💬](#comment-3)Architecture
[image: image.png]​
​
---
## Decisions 
### API Layer 
The API layer bridges the client and the backend architecture, providing an interface for interacting with knowledge and inference layer. This interface will go beyond traditional request-response APIs because Gen AI use cases are often best served by streaming responses in real time. When a user asks a question, an LLM may generate an answer one token at a time. The entire response may take a long time to generate; however, we can stream the LLM response data so that the user can begin reading the tokens as they are generated. [💬](#comment-5)API Gateway timeouts (29 seconds) also pose a significant challenge - if we attempted to wait for the complete LLM response before sending it back through the Gateway, many requests would fail due to these timeout limitations. Additionally, users would experience a bad CX where they'd see nothing until the entire response is ready.
### **Key Considerations**
**API Gateway Limitations**: REST/HTTP APIs do not support streaming responses or chunked transfer encoding. WebSocket APIs are the only native option for real-time streaming.
​
**Fargate Integration**: Fargate can host WebSocket servers or backend services for SSE/Lambda streaming.
​
**Timeouts**: API Gateway WebSocket APIs have idle connection timeouts (default 29s, max 5 mins). Keep-alive messages or connection management is required for long-lived streams.
### Architecture Choices 
### **WebSocket API GW **
WebSockets are a communications protocol that provides full-duplex communication channels over a single TCP connection. It enables two-way communication between a client and a server, allowing for efficient real-time data transfer in both directions simultaneously. With this API, we can send messages to a server and receive event-driven responses without having to poll the server for a reply.
#### Architecture
[image: image.png]​
#### **Pros**
**Real-Time Communication**: This is a communications protocol providing full-duplex communication channels over a single TCP connection.
**Scalability**: Compute like Lambda or Fargate auto-scales; API Gateway manages WebSocket connections.
**Mons Compatibility**: Mons supports websocket APIs (need POC to confirm with current setup)
#### **Cons**
**Complexity**: Requires setting up WebSocket API, Fargate tasks/Lambda and VPC networking.
[💬](#comment-6)**Cost**: Pay for WebSocket API actions, compute, and data transfer.
**Timeouts**: API Gateway enforce[💬](#comment-7)s idle connection timeouts (5 mins).
​
### Lambda Response Streaming
AWS Lambda functions can progressively stream response payloads back to the client, including payloads larger than 6MB, helping improve performance for applications. The function URLs can be exposed directly [💬](#comment-8)or through API GW to the frontend.
#### **Pros**
**Low Latency**: Streams responses incrementally (TTFB < 100ms).
**No API Gateway Limits**: Bypasses API Gateway’s 10MB payload and timeout restrictions.
#### **Cons**
**No API Gateway**: Loses benefits like throttling, monitoring, and security (WAF).
**Direct Exposure**: Lambda Function URL must be secured with custom authentication. We can use HHTP PROXY connection with API Gateway but that would not solve the stream and timeout problems then. Websocket API GW would work or GraphQL APIs using AWS AppSync with subscriptions.
**Tech Stack**: Only supports NodeJS runtimes.
### **Server Sent Events**
Server-Sent Events (SSE) is a standard that describes a way to establish a persistent, unidirectional communication channel from a server to a client over a single HTTP connection. It allows servers to push data to web clients in real-time, without the need for the clients to constantly poll the server for updates. The server can then decide to send data whenever a new “chunk” of data is available. It can be considered as a one-way _publish-subscribe_ model.
#### **Pros**
**Simplicity**: Unidirectional streaming (server-to-client) with standard HTTP.
**Control**: Full customization of the server implementation in compute.
#### **Cons**
**Unidirectional**: Clients cannot send data back. Not required for the use-case.
**Concurrent connections**: Only 6 concurrent connections can be established.
**No API Gateway: **_Loses benefits like throttling, monitoring, and security. __The approach does not provide a streaming solution and API GW timeout problem for API Layer. We cannot expose ALB directly to frontend in current setup as it is at Network Layer. Custom polling using AppSync can help solve the problem but that would be significant architecture change to implement polling and we will lose the benefits of API Gateway._
## Recommendation 
WebSocket API Gateway is recommended primarily to address two critical challenges: API Gateway timeout limitations and the need for streaming LLM responses and is recommended by [💬](#comment-9)Builderhub (Appendix 1). The key advantage of this approach is its ability to stream tokens as they're generated, allowing users to see responses immediately rather than waiting for complete generation. This solves both the timeout constraint and enables real-time streaming through API Gateway. The solution maintains compatibility with Fargate/Lambda backend services while preserving API Gateway's security and monitoring features.
​
To address the complexity and cost considerations of WebSocket implementation, we can look into efficient connection management and cleanup as the number of users increase. While WebSocket implementation is more complex than traditional REST APIs, this tradeoff is necessary to overcome the fundamental limitations of API Gateway to achieve streamlined user experience.
---
## Tech Choice 
### Python vs Java 
For GenAI development, the recommended solution(GenAI Golden Path [internal link removed: builderhub.corp]) is to build a Java web service and a separate Python micro-service to interact with LLM. Because Python is the most commonly used language for machine learning and natural language processing, there are more Python libraries and framework for LLM compare to Java. For example: LangChain, the recommended library to integrate with Bedrock, is only available in Python. Each FM has it’s own request and response format, with LangChain we can call any model in the same way, LangChain will handle the difference in format. If we want to do it in Java, we will need to handle the nuance of integration with model by ourselves so it is recommended we start with Python for LLM interactions. If required we can consider utilizing Java for ETL and indexing usecases but I would prefer to have consistent stack for the GenAI development with Python as tech.
---
## InvokeModelWithResponseStream vs ConverseStream API
InvokeModelWithResponseStream [AWS docs: API_runtime_InvokeModelWithResponseStream] API invokes the specified Amazon Bedrock model to run inference using the prompt and inference parameters provided in the request body. The response is returned in a stream. It is a straightforward, stateless approach to interacting with AI models. and treats each request as an independent transaction, processing input and returning output without maintaining any memory of previous interactions.
​
ConverseStream [AWS docs: API_runtime_ConverseStream] API sends messages to the specified Amazon Bedrock model. ConverseStream provides a consistent interface that works with all models that support messages. This allows developers to write code once and use it with different models. If a model has unique inference parameters, we can also pass those unique parameters to the model. It returns the response in a stream. The API is designed specifically for maintaining ongoing conversations by tailoring conversation specific response. It keeps track of the conversationIds for audit purposes but does not store history for the conversationId.
​
## Comparison for Chatbot use case.
​
|Requirement|InvokeModelWithResponseStream|ConverseStream|Preferred|
|---|---|---|---|
|​|​|​|​|
|Conversation State Management|Manual management at application level. Requires explicit handling of history and context.|Still requires manual management. We will need to include previous messages in each request. The conversationId is for tracking but doesn't store history. The response is conversational.|Neutral|
|Token Usage|Similar token usage as both require sending full conversation history with each request.|Similar token usage as both require sending full conversation history with each request.|Neutral|
|**Interface Standardization**:|Requires model-specific formatting (e.g., Human:/Assistant:)|Uses a consistent, standardized message format (role-based)|Converse|
|**API Abstraction Level**|Low-level API requiring model-specific payloads|Higher-level API with standardized interface|Converse|
|Context Value|Fine-grained control over context. Can selectively include/exclude information.|Limited control over context and prompt structuring. Standard structure needs to be followed, cannot use advanced prompting.|Invoke Model|
|Latency|Model-specific payload construction might add complexity but generally similar.|Lower initial latency as streaming starts immediately.|Neutral|
|Cost Input Tokens|Higher costs due to repeated sending of context with each request.|Lower input token costs as context is managed efficiently.|Converse|
|Integration Complexity|Requires model-specific knowledge and formatting. More complex implementation for RAG with custom prompt structures.|Simplified interface with standardized message format. Easier to implement basic RAG by adding context to messages array.|Converse|
|Scalability|Better scalability as stateless operations are easier to distribute.|May have limitations with concurrent conversations due to state management.|Invoke Model|
|KB Integration|Explicit integration required for each call.|Can be added as needed, not required for every call.|Implementation dependent.|

## Recommendation
Generally, for conversational AI use cases, Converse is likely the better choice due to its ease of implementation, [💬](#comment-10)automatic conversation management and cost efficiency for longer interactions. It's particularly well-suited for applications where maintaining conversation context is crucial and abstracts the complexity of managing the conversations with specific model types. For applications that require precise control of model parameters over each interaction, have specific latency requirements, or need to scale to a very large number of concurrent users, InvokeModel might be the preferred option. It's better suited for applications where each interaction is relatively independent (like FAQ bot) and doesn't require extensive historical context.
​
For Digital Central Chatbot use case I recommend using Converse API for the initial phases. This approach offers advantages including implementations independent of underlying foundational models.  including built-in conversation history management essential for maintaining context during interactions and reduced operational costs through efficient token usage by eliminating the need for repeatedly sending the context.
From a risk management perspective, this choice maintains flexibility as a two-way door decision. The current POC implementation with InvokeModel serves as a proven fallback option, and the potential migration effort between APIs would be minimal (2 weeks) given that we make the API models flexible. The streaming capability already addresses any latency concerns by reducing time to first byte ensuring minimal perceived latency. The decision is 2 way door and we can maintain the flexibility to evolve our API choice as the chatbot matures. This decision can be reassessed based on actual usage patterns, performance metrics, cost analysis, and scaling requirements.
​
---
## Entities
_**User : **_User entity, representing individuals engaging with the chatbot. A user can have multiple independent active sessions (in different browser tabs from UX perspective). As a forward looking plan a user can also be associated with a profile entity which encapsulates the user preferences, access and domain information for agentic use-cases.
​
**_Session : _**Session entity represents a conversation instance for a user and the chatbot. Each session encapsulates the messages exchanged between the user and the bot. The session is only active for a browser session and has an associated TTL if the chatbot is ideal. The session will also maintain multiple Context entities that evolve throughout the conversation, capturing the changing user intents and conversation flow to help the chatbot maintain coherence and relevance in its responses. At the end of each session, users may provide Feedback for the interaction's effectiveness. [💬](#comment-11)The chat history for a session is persisted, while not directly accessible to users in future sessions will enable DC teams to analyze conversation patterns, track compliance requirements and improve overall chatbot performance based on the feedback.
​
**_Message : _**Message entity is atomic communication unit for each interaction. Each message is associated to a session and can have an associated [💬](#comment-12)feedback entity. The entity encapsulates unique identifier, content and enriched information like the model and model parameters used, context and intent, traces, tokens used, response time, chunk sizes etc for analytical queries. If the content blob is large we will use S3 as a datastore to persist the query or response content. Only text is supported as of now, we do not plan to support multimodal queries with current UX user flow.
​
**_Feedback : _**The Feedback entity functions as a crucial measurement and improvement mechanism, capturing user responses about their interaction experiences. Each feedback instance will be associated to a message and session for a user. The entity captures multiple dimensions including boolean metrics, quantitative metrics like numerical ratings and qualitative data through comments. Metadata associated with the feedback will be used for analytical queries and accuracy improvements.
​
_**Context \[P1\] : **_ The Context entity maintains the current state of the conversation, including user intent and conversation history, enabling the chatbot to provide relevant responses. If the user switches context in between the session, the response may not be accurate. For example, if the user is talking about FRK and switches to ordering domain the response might be inaccurate unless we detect intent for each message and then identify if the intent matches with previous messages. This could be evolution of chatbot responses in future based as we dive into intent focussed knowledge base use cases. The current assumption is each session will have one context.
​
_**UserProfile**__**and**__**InteractionHistory**** \[P2\]: **_These entities work in tandem to create a comprehensive view of user engagement. The UserProfile stores essential user preferences such as domain, client information. The InteractionHistory maintains a chronological record of a user's journey with the chatbot, summarizing key interactions, common topics discussed, and patterns in user behavior.
---
## API
### Decision : Session API as REST vs WebSocket Chat API for Session Management 
[ Product Guidance Required on the timeouts ]
#### **Approach 1: REST API + WebSocket \(Hybrid\)**
**Flow**:
* [💬](#comment-13)Create session via REST → Get sessionId
* Connect to WebSocket with sessionId
* Session persists even if WebSocket disconnects
#### **Approach 2: WebSocket-Only**
**Flow**:
* Connect _to_ WebSocket → Session created automatically
* Session lifecycle tied _to_ WebSocket connection
* Session may be lost on disconnection _unless_ explicitly persisted
|Criteria|REST Session Management + WebSocket for Chat|WebSocket-Only API with Session Handling|Winner|
|---|---|---|---|
|​|​|​|​|
|**Session Tracking**|Stored in DynamoDB or another persistent store|Stored in DynamoDB or in-memory (in-memory will not be scalable due to stateless nature of lambda)|Neutral. This also depends on implementation. WebSocket can achieve equivalent recovery by storing sessionIds client-side and implementing a recovery message type.|
|Session Loss|If WebSocket disconnects, new WebSocket connection must fetch session data from REST|Requires WebSocket reconnect logic and session restoration from storage|REST + WebSocket (easier persistence and recovery)|
|Connection Timeouts|Session remains valid even if WebSocket disconnects, allowing reconnections|If WebSocket disconnects, session data may be lost unless explicitly stored. WebSocket connection durations is 2 hours and idle connection timeout is 10 mins which impose same limitations for the chatbot.|REST + WebSocket|
|Scaling|REST API scales independently, handling large concurrent users with auto-scaling Lambda/ECS backend|WebSocket API Gateway concurrent connections must be managed with a limit as a [best practice](https://blog.pixelfreestudio.com/best-practices-for-optimizing-websockets-performance/) to reduce connection pool overhead for concurrent sessions.|REST + WebSocket|
|Latency|Initial session setup requires extra API call, adding minor overhead|Lower latency since session setup is part of WebSocket connection|WebSocket|
|Cost|REST API Gateway calls add cost per request, but scales well|WebSocket costs are per connection, but API Gateway limits require additional scaling strategies|WebSocket|
|**Implementation Complexity**|Requires managing two APIs but keeps session handling modular and scalable|Simpler API model but requires robust session handling within WebSocket|Neutral . The WebSocket approach has fewer components but requires more sophisticated session handling within that single component.|

### Recommendation
Implementing a hybrid approach that leverages both REST APIs for session management and WebSocket connections for WebSocket chat communication. The REST API approach for session management provides connection lifecycle control allowing sessions to persist independently of WebSocket connection state. This separation of concerns handles network interruptions and browser refreshes. When a WebSocket connection drops, the session remains intact enabling recovery without losing conversation context. While this approach does introduce a small latency overhead for initial session establishment, this trade-off is justified by the significant improvements in connection resilience and session control.
​
---
## API 
We will create 3 new API endpoints to interact with the UI client. First endpoint `/session` will handle the creation and management of the session. `/chat` will be used to generate response from the virtual assistant. As each response is generated by the virtual assistant users will have capability to provide feedback for the response. Third endpoint `/feedback` will be responsible for collecting feedback on the response. The feedback can be boolean or in the form of detailed notes.
### Session Management 
#### Data Flow 
* UI client calls /session/create (REST)
* Returns session token.
* UI client connects to WebSocket with token
* Chat happens over WebSocket
* UI client calls /session/disconnect (REST)
[image: image.png]​
#### API Model

```
// GET /sessions  
interface [💬](#comment-14)GetSessionsRequest {  
  userAlias: string;  
  status?: 'ACTIVE' | 'CLOSED';  
  [💬](#comment-15)limit?: number;  
  nextToken?: string;  
}  
  
// GET /sessions/{sessionId}  
interface GetSessionByIdRequest {  
  sessionId: string;  
}  
  
interface SessionResponse {  
  sessionId: string;  
  userAlias: string;  
  status: 'ACTIVE' | 'CLOSED' | 'EXPIRED';  
  startTime: number;  
  endTime?: number;  
  lastActivityAt: number;  
  messageCount: number;  
  duration?: number;  
    
  modelConfig: {  
    model: string;  
    temperature: number;  
    maxTokens: number;  
    systemPrompt?: string;  
    topK?: number;  
    topP?: number;  
    stopSequences?: string[];  
  };  
    
  context: {  
    applicationName?: string;  
    pageUrl?: string;  
  };  
    
  metrics?: {  
    totalTokensUsed: number;  
    totalCost: number;  
    averageResponseTime: number;  
    userMessageCount: number;  
    botMessageCount: number;  
    errorCount: number;  
  };  
    
  connection?: {  
    isConnected: boolean;  
    lastConnectedAt: number;  
    reconnectCount: number;  
  };  
    
  feedbackSummary?: {  
    averageRating: number;  
    feedbackCount: number;  
    positiveFeedbackCount: number;  
    negativeFeedbackCount: number;  
    lastFeedbackAt?: number;  
  };  
    
  lastMessage?: {  
    messageId: string;  
    content: string;  
    role: 'USER' | 'BOT';  
    timestamp: number;  
    intent?: string;  
  };  
}  
  
  
interface GetSessionsResponse {  
  sessions: SessionResponse[];  
  nextToken?: string;  
}  
  
// POST /sessions  
interface CreateSessionRequest {  
  userAlias: string;  
  metadata: {  
    source: string;  
    pageUrl?: string;  
  };  
  modelConfig?: {  
    temperature?: number;  
    maxTokens?: number;  
    systemPrompt?: string;  
    topK?: number;  
    topP?: number;  
    stopSequences?: _string_[];   
  };  
}  
  
interface CreateSessionResponse extends SessionResponse {  
  websocketUrl: string;  
}  
  
// POST /sessions/{sessionId}/disconnect  
  
interface [💬](#comment-16)DisconnectSessionRequest {  
  sessionId: string;  
  reason?: 'USER_INITIATED' | 'TIMEOUT' | 'SYSTEM' | 'COMPLETED';  
  feedback?: {  
    rating?: number;  
    categories?: {  
      helpful?: number;  
      accurate?: number;  
      efficient?: number;  
    };  
    comment?: string;  
    tags?: string[];  
  };  
}  
  
interface DisconnectSessionResponse {  
  sessionId: string;  
  status: 'DISCONNECTED';  
  endTime: number;  
  summary?: {  
    duration: number;  
    messageCount: number;  
    totalTokens: number;  
    totalCost: number;  
  };  
  connectionStatus: 'DISCONNECTED' | 'DISCONNECT_FAILED';  
}
```
### WebSocket API for Chat
### Data Flow
[image: image.png]​
#### API Model

```
//Websocket /chat  
  
interface WebSocketRoutes {  
  // Route Selection Expression: $request.body.action  
  routes: {  
    $connect: string;     // Connection handler  
    $disconnect: string;  // Disconnection handler  
    chat: string;        // Chat message handler  
    ping: string;        // Connection health check  
  }  
}  
  
// Chat message  
interface ChatRequest {  
  [💬](#comment-18)action: 'chat';  
  [💬](#comment-19)messageId: string;        
  sessionId: string;  
  content: string;  
  // actorType: 'USER' | 'BOT'  
  metadata?: {  
    [💬](#comment-20)temperature?: number;    
    maxTokens?: number;  
    previousMessageId?: string;  
    topK?: number;  
    topP?: number;  
    stopSequences?: string[];   
  };  
}  
  
// Ping  
interface PingRequest {  
  action: 'ping';  
  sessionId: string;  
  timestamp: number;  
}  
  
// Stream Response  
 interface StreamResponse {  
  type: 'stream';  
  messageId: string;  
  sessionId: string;  
  parentMessageId?: string;  
  role: 'USER' | 'BOT';  
  sequence: number;  
  status: 'PENDING' | 'STREAMING' | 'COMPLETED' | 'FAILED';  
    
  chunk: {  
    content: string;  
    index: number;  
    isDone: boolean;  
    traces: string[];  
  };  
    
  [💬](#comment-21)metadata?: {  
    model: string;  
    tokens?: {  
      promptTokens: number;  
      completionTokens: number;  
      totalTokens: number;  
    };  
    finishReason?: 'stop' | 'length' | 'content_filter' | 'error';  
    performance?: {  
      processingTime: number;  
      firstTokenTime: number;  
      tokensPerSecond: number;  
    };  
    quality?: {  
      intent?: string;  
      confidenceScore?: number;  
    };  
  };  
}  
}  

```
​
### Feedback 
#### API Model

```
interface BaseFeedback {  
  feedbackId: string;  
  userAlias: string;  
  sessionId: string;  
  messageId: string;  
  timestamp: number;  
  source: 'CHAT_WIDGET' | 'SURVEY_FORM';  
}  
  
[💬](#comment-22)type FeedbackType =   
  | 'MESSAGE_FEEDBACK'  
  | 'SESSION_FEEDBACK'  
  
type FeedbackCategory =  
  | 'HELPFUL'  
  | 'NOT_HELPFUL'  
  | 'INCORRECT'  
  | 'INCOMPLETE'  
  | 'UNCLEAR'  
  | 'OTHER';  
  
interface MessageFeedbackRequest {  
  type: 'MESSAGE_FEEDBACK';  
  messageId: string;  
  sessionId: string;  
  userAlias: string;  
  source?: 'CHAT_WIDGET' | 'SURVEY_FORM';  
    
  rating: {  
    score?: number;  
    categories?: {  
      helpfulness?: number;  
      accuracy?: number;  
    };  
    reason?: string[];  
  };  
    
  feedback?: {  
    comment?: string;  
    suggestedCorrection?: string;  
    tags?: string[];  
    isHelpful?: boolean;  
    requiresFollowUp?: boolean;  
  };  
    
  context?: {  
    previousMessageId?: string;  
  };  
}  
  
interface MessageFeedbackResponse {  
  feedbackId: string;  
[💬](#comment-23)  status: 'RECEIVED' | 'PROCESSING' | 'ACTION';  
  timestamp: number;  
  acknowledgement?: {  
    message: string;  
    actionTaken?: string;  
  };  
  
interface SessionFeedbackRequest {  
  type: 'SESSION_FEEDBACK';  
  sessionId: string;  
  overallRating: number;   
  categories: {  
    accuracy: number;        
  };  
  feedback?: {  
    comments?: string;  
  };  
  metadata?: {  
    sessionDuration: number;  
    messageCount: number;  
    completionRate: number;  
  };  
}  
  
interface SessionFeedbackResponse {  
  feedbackId: string;  
  status: 'RECEIVED';  
  timestamp: number;  
  summary?: {  
    averageRating: number;  
    categoryScores: Record<string, number>;  
  };  
}
```
---
## Data Model
### Queries
* Get latest sessions for a user
* Get session by id
* Get Active sessions for user
* Get latest N messages in session
* Get all messages for a session
* Create/Update session
* Submit message feedback
* Submit session feedback
* Chat
* Get message by id
​

```
interface ChatItem {  
  PK: string;  
  SK: string;  
  GSI1PK: string;  
  GSI1SK: string;  
  GSI2PK?: string;  
  GSI2SK?: number;  
  Type: 'SESSION' | 'MESSAGE' | 'FEEDBACK';  
  CreatedAt: number;  
  UpdatedAt: number;  
  TTL?: number;  
  Data: SessionData | MessageData | FeedbackData;  
}  
  
interface [💬](#comment-24)SessionData extend ChatItem {  
  PK: 'USER#{userAlias}';  
  SK: 'SESSION#{sessionId}';  
  GSI1PK: 'USER#{userAlias}';  
  GSI1SK: 'SESSION#{timestamp}';  
  GSI2PK: 'STATUS#{status}';     
  GSI2SK: {timestamp};  
  
  SessionId: string;  
  UserAlias: string;  
  Status: 'ACTIVE' | 'CLOSED' | 'EXPIRED';  
  StartTime: number;  
  EndTime?: number;  
  LastActivityAt: number;  
  MessageCount: number;  
  Duration: number;  
  
  ModelConfig: {  
    Model: string;                
    Temperature: number;         
    MaxTokens: number;           
    TopP: number;               
    TopK?: number;              
    SystemPrompt?: string;  
    StopSequences?: string[];  
    RepetitionPenalty?: number;  
    PresencePenalty?: number;  
  };  
  
  [💬](#comment-25)Metrics: {  
    TotalTokensUsed: number;  
    TotalCost: number;  
    AverageResponseTime: number;  
    UserMessageCount: number;  
    BotMessageCount: number;  
    ErrorCount: number;  
  };  
  
  Context: {  
    PageUrl?: string;  
    ApplicationName?: string;  
  };  
  
  Connection: {  
    ConnectionId?: string;  
    ConnectedAt?: number;  
    LastConnectedAt: number;  
    DisconnectedAt?: number;  
    DisconnectReason?: string;  
    ReconnectCount: number;  
    IsConnected: boolean;  
  };  
  
  FeedbackSummary?: {  
    AverageRating: number;  
    FeedbackCount: number;  
    PositiveFeedbackCount: number;  
    NegativeFeedbackCount: number;  
    LastFeedbackAt?: number;  
  };  
}  
  
interface MessageData {  
  
  PK: 'SESSION#{sessionId}#MSG#{messageId}';  
  SK: 'MSG#{timestamp}';  
  GSI1PK: 'USER#{userAlias}';  
  GSI1SK: 'MSG#{timestamp}';  
  GSI2PK: 'SESSION#{sessionId}';  
  GSI2SK: {timestamp};  
  
  MessageId: string;  
  SessionId: string;  
  ParentMessageId?: string;  
  IsAnswered: boolean;  
  Content: string;  
  Role: 'USER' | 'BOT';  
  Sequence: number;  
  Status: 'PENDING' | 'STREAMING' | 'COMPLETED' | 'FAILED';  
  Type: 'TEXT'  
  
  ContentStorage: {  
    Type: 'INLINE' | 'S3';  
    Preview?: string;         // First 1000 chars for large messages  
    Size: number;          // Content size in bytes  
    Metadata:              // For manual evaluation   
    S3Location?: {  
      Bucket: string;  
      Key: string;  
      Version: string;  
      ContentType: string;  
    };  
  };  
  
  ModelUsage: {  
    Model: string;  
    PromptTokens: number;  
    CompletionTokens: number;  
    TotalTokens: number;  
    PromptCost: number;  
    CompletionCost: number;  
    TotalCost: number;  
  };  
  
  Performance: {  
    StartTime: number;  
    EndTime: number;  
    ProcessingTime: number;     
    FirstTokenTime: number;      
    TokensPerSecond: number;  
    TotalLatency: number;  
    ChunkCount?: number;        
    StreamDuration?: number;     
  };  
  
  Quality: {  
    ConfidenceScore: number;  
    RelevanceScore: number;  
    CoherenceScore: number;  
    Sentiment: 'POSITIVE' | 'NEUTRAL' | 'NEGATIVE';  
    Intent?: string;  
    Keywords: string[];  
    EntityDetection?: {  
      Entities: Array<{  
        Text: string;  
        Type: string;  
        Score: number;  
      }>;  
    };  
  };  
  
  FeedbackSummary?: {  
    FeedbackId?: string;   
    HasFeedback: boolean;  
    Rating?: number;  
    Categories?: string[];  
    LastUpdated?: number;  
  };  
}  
  
interface FeedbackData {  
  
  PK: '{entityType}#{entityId}';      
  SK: 'FEEDBACK#{timestamp}';  
  GSI1PK: 'USER#{userAlias}';  
  GSI1SK: 'FEEDBACK#{timestamp}';  
  GSI2PK: 'FEEDBACK#{feedbackId}';  
  GSI2SK: {timestamp};  
  
  FeedbackId: string;  
  Type: 'MESSAGE_FEEDBACK' | 'SESSION_FEEDBACK';  
  UserAlias: string;  
  SessionId: string;  
  MessageId?: string;  
  Timestamp: number;  
  Source: 'CHAT_WIDGET' | 'SURVEY_FORM';  
  Status: 'RECEIVED' | 'PROCESSING' | 'ACTION';  
  
  Rating: {  
    Score: number;              
    Categories: {  
      Helpfulness: number;      
      Accuracy: number;        
    };  
    Reason?: string[];  
  };  
  
  Feedback: {  
    Comment?: string;  
    SuggestedCorrection?: string;  
    Tags: string[];  
    IsHelpful: boolean;  
    RequiresFollowUp: boolean;  
  };  
}  

```
---
## Appendix 
### BuilderHub Recommendation 
AWS API Gateway [internal link removed: aws] is a fully managed service that provides many features; load balancing is just one of them. It is recommended over using an Application Load Balancer [AWS docs: introduction] for its built-in support for SigV4, rate limiting via API Key, and request validations.  
Choose between REST API and WebSocket depending on your use case. WebSocket allows your application to have more instant feedback to users and longer response time, but at a cost of more complex infrastructure and application logic. REST API is easier to manage but its response time is limited to 29 seconds, rendering it unsuitable for high-latency LLMs
---
_--wiki-sync: "__Users/jainrain/Quip/DigitalCentralChatbotDesignDecisions_ [wiki: Users / jainrain / Quip / DigitalCentralChatbotDesignDecisions]_"--_
​


## Comments

### Comment Thread 1 {#comment-1}

> Objective

Shashank Agarwal: Nit: Should we explicitly pose the different questions/choices we are trying to make? [Trying to see what are all the questions- options and recommendation]

Rainy Jain: We may not have all the decision points as we start, so thinking to have this as a running doc as we uncover more use cases we dd them here.

### Comment Thread 2 {#comment-2}

> Agentic UseCase

Prashant Brahme: What is this one?

Rainy Jain: Hesham is working on this to identify some of the API calls which we can make from within the chatbot to perform operation or get data

### Comment Thread 3 {#comment-3}

> Architecture

Daniel Saw: Is the orchestrator responsible for indexing vector stores or are we using Bedrock as a solution.

Rainy Jain: Ingestion is out of scope for this diagram.

### Comment Thread 4 {#comment-4}

> 

Prashant Brahme: Why do we need an orchestrator? These are async calls?

Rainy Jain: for handling connections to API and fetching contexts for LLM

Sriram Thirunagari Parthasarathi: This orchestration layer is something that we are planning to build, or does this come out of the box by using downstream i.e Bedrock etc.

Rainy Jain: It will have multiple functionalities like ensuring connection establishment and close for APIs, maintaining conversation history and (feedbacks maybe) retrieving context from sources etc. As of now added as a blackbox but could be multiple services working in conjunction to solve a usecase.

Bhubaneswar Bisi: Hoping we are re-using the magnum / existing orchestrator ?

Do we also want to add the data capture & Ingestion layer in the overall architecture diagram ?

Nitish Sekar: I don't think we should use Magnum here. A simple lambda-based orchestrator would suffice. Especially since we might want to move to an agentic solution in the future.

Daniel Saw: I feel that it is already represented in the knowledge store layer or is out of scope for this diagram as this diagram represents only the direct components interacting with the chatbot.

### Comment Thread 5 {#comment-5}

> API Gateway timeouts (29 seconds) also pose a significant challenge

Prashant Brahme: Good callout. I was reading up on how PSCentral chatbot is set up. I notice they have evaluated API-G and WebSocket APIs and gone ahead with API-G with latency added as a risk. Would be interesting to hear their experience so far?

[wiki: Bin / view / PayStation / MachineLearning / PayStationAda / AdaChatUIDesign]
👍 1

Derrick Loke: Is 29 seconds for a single complete response within the realm of expectation from a product standpoint?

Rainy Jain: With streaming it should be acceptable as the user is not viewing idle screen.
👍 1

### Comment Thread 6 {#comment-6}

> Cost: Pay for WebSocket API actions, compute, and data transfer.

Prashant Brahme: Do we have more details on how much it would cost per transaction? vs the other options

Rainy Jain: Messaging Cost

Total messages per month = (100 (sent msgs) + 500 (received msgs)) * 1000 (users) * 30 (days) = 18M

_Total messaging cost_ = 18,000,000/1,000,000 * $1.00 (per million) = $18

*Connectivity Cost*

Total connection minutes per month = 1000 (users) * 12 (hrs) * 60 (mins) * 30 (days) = 21,600,000

_Total connectivity cost_ = 21,600,000/1,000,000 * 0.25 (cost per million) = $5.40

*Total Cost = $18 (Messaging cost) + $5.40 (Connectivity cost) = $23.40*

Lambda costs would be separate.

### Comment Thread 7 {#comment-7}

> s idle connection timeouts (5 mins).

Shashank Agarwal: What would this mean in terms of CX?

Rainy Jain: any response taking longer than 5 mins would timeout and we would need error handling to handle.

Prashant Brahme: Maybe this shouldn't even be a con if our non-functional reqs have a lower response time right?

Rainy Jain: Ideally response time should be less than 5 this is more on API GW limitations for all use cases.

### Comment Thread 8 {#comment-8}

> or through API GW

Sriram Thirunagari Parthasarathi: but API GW doesn't support streaming response right ?

nvm you're talking about just exposing the lambda fn url

Rainy Jain: Yes through CloudFront or AppSync

### Comment Thread 9 {#comment-9}

> Builderhub (Appendix 1)

Tianyu Qi: Thanks for providing the reference! I checked the golden path recommendations, and noticed that BuilderHub does not discourage building chatbots while they work on providing unified chatbot solutions. Maybe we want to check with them, understand their progresses, and see how to reduce duplicate (or future migration) effort if we ever want to integrate into the centralized system.

Rainy Jain: Yes we have called out this risk as part of our chatbot strategy since this is part of S team goal we are taking a stance to build a domain specific chatbot.

### Comment Thread 10 {#comment-10}

> automatic conversation management

Nitish Sekar: Looking at the code examples provided by Bedrock, this statement seems misleading: [AWS docs: conversation-inference-examples]

The API provides conversational responses taking the conversation history into consideration. But we would need to still feed in the entire conversation history as an input in `messages`, and provide the `context` within the `system_prompts` for each turn of the conversation. 

Agreed that this API is probably the right choice for us. But we would need to manage the conversation ourselves, and store the history. And decide how to handle the `context` for each turn (simply retrieve from the KBs every turn?).

### Comment Thread 11 {#comment-11}

> The chat history for a session is persisted

Prashant Brahme: Where do we plan to persist this?

Tianyu Qi: is there any privacy concerns? would there be an incognito mode option?

Nitish Sekar: The general pattern is to add disclaimers to the chat asking users not to provide critical data. From a privacy and security pov, Rainy mentioned storing this in DDB for instance should be fine.

Rainy Jain: Yes we can add disclaimers that the chatbot is only approved for data classification lower than highly confidential. We do not have requirements for incognito mode as of now and I don't anticipate we would wanna go that route in future also.

### Comment Thread 12 {#comment-12}

> feedback entity

Phyllis Jin: Curious: should we only ask for feedback on message from bot?

Or the feedback should apply to the entire session not a single message?

Rainy Jain: We are trying to collect maximum feedback, so it can be applied to both message and session. In longer run, depends on CX decision though.

### Comment Thread 13 {#comment-13}

> Create session via REST → Get sessionId

Nitish Sekar: Why create an API to simply initiate a session? Ideally, we should leverage the Mons session ID, so that a conversation is tied to the lifetime of a user session/tab. It also has the benefit of reducing the overall latency.
👍 1

Rainy Jain: We also need to attach the session to messages and need the session persisted in database for future audits. Identifier we can use Mons' sessionId.

Phyllis Jin: Or it's possible that a single Mon session could have multiple chat sesssions

Nitish Sekar: We would need to persist it, yes. And sessionId can map to conversation ID. But we wouldn't need a separate API for it. /chat should persist the data as expected.

>Or it's possible that a single Mon session could have multiple chat sesssions

From a CX point of view, I think single Mons sessions should equate to a single conversation. But a fair question, to ask Hesham and Samarth.

Rainy Jain: My assumption was that it will not be necessarily true hence this recommendation of having session as different entity but open to discuss.

### Comment Thread 14 {#comment-14}

> GetSessionsRequest

Phyllis Jin: Curious: what are the use case for this API?

### Comment Thread 15 {#comment-15}

> limit

Kyle Short: what is limit used for?
👍 1

Rainy Jain: Pagination

### Comment Thread 16 {#comment-16}

> DisconnectSessionRequest

Prashant Brahme: For our scope this year, what are the use cases where disconnect session would be requested?

Rainy Jain: To close the session from browser.

### Comment Thread 17 {#comment-17}

> 

Rainy Jain: Yes for audit

Phyllis Jin: For the newly sent message, we first fetch all historical messages, then sent to Bedrock to generate response. At the very end, we store this newly sent message into DDB?

Rainy Jain: Yes to fetch the context but this strategy will also depend on how Nitish implements multi turn chats.

### Comment Thread 18 {#comment-18}

> action: 'chat';

Phyllis Jin: Is this redundant? Or we will have a abstract OperationRequest which is extensible to other actions?

NVM, I saw PingRequest below

### Comment Thread 19 {#comment-19}

> messageId: string;

Nitish Sekar: The lambda should create the message ID, and store it in the conversation store, mapped to the ongoing conversation/session.

Rainy Jain: Discusses with https://quip.com/MWe9EAuVE7W it would be easier for him to send it from the UI. But flexible to change if not required on the frontend

Nitish Sekar: I feel this is a bit of an anti-pattern. Can discuss this further.

Kyle Short: Yeah, it makes it easier to manage tracking messages in the provider client side if the client can originate the message id

It could also be a function of how the third party web socket hook I've been using for the PoC works - but definitely open to discussion

### Comment Thread 20 {#comment-20}

> temperature?: number;      maxTokens?: number;

Nitish Sekar: These configurations aren't set on the client side usually. The chatbot's backend implementation should be isolated from front-end consumption. If we want to experiment with multiple configs, maybe we'd want to persist weblab treatments instead?

Rainy Jain: I see, I was thinking more in terms of how we tweak the params for UI and test but agree weblab will make more sense here.

### Comment Thread 21 {#comment-21}

> metadata

Daniel Saw: Are we planning on sending back the source (aka the url of where the response was referenced from) in the response if applicable?

Or maybe list of sources

Rainy Jain: Yes as part of traces field in response chunk.

Nitish Sekar: And by chunk, we're referring to chunks of the stream? Or chunks fetched from the KB?

Rainy Jain: Stream chunks in this context.

Used the terminology from bedrock APIs for this model
👍 1

### Comment Thread 22 {#comment-22}

> type FeedbackType =   | 'MESSAGE_FEEDBACK'  | 'SESSION_FEEDBACK'type FeedbackCategory =  | 'HELPFUL'  | 'NOT_HELPFUL'  | 'INCORRECT'  | 'INCOMPLETE'  | 'UNCLEAR'  | 'OTHER';

Nitish Sekar: Should we work backwards from the feedback CX? Prevalent CX is to have simply feedback signals (thumbs up or down), linked to the immediate message. These seems more comprehensive. Although we'd learn more, the CX wouldn't be as great.

Rainy Jain: I guess for initial phases we should capture maximum feedback. Working with Samarth to identify short term and long term CX so that we dont miss the feedback in short term

And since we have internal teams and DA internal audience in POC and until we release end to end trade off between CX and data is justified.

### Comment Thread 23 {#comment-23}

> status: 'RECEIVED' | 'PROCESSING' | 'ACTION';

Derrick Loke: Will a successful MessageFeedbackRequest yield multiple MessageFeedbackResponses? When are we sending a 'PROCESSING' response?

Rainy Jain: Yes with different stream chunks.

This will be a websocket api

### Comment Thread 24 {#comment-24}

> SessionData

Nitish Sekar: Inline with my comment above, I don't think we need a session store. The session comes from the front-end. We should instead have a conversation store and a feedback store. 

Open to discuss this further.

### Comment Thread 25 {#comment-25}

> Metrics: {    TotalTokensUsed: number;    TotalCost: number;    AverageResponseTime: number;    UserMessageCount: number;    BotMessageCount: number;    ErrorCount: number;  };

Nitish Sekar: Why store these metrics in a DDB store? I haven't taken a look at exactly how other chatbots are handling metrics, but pretty sure they're not persisting it in their conversation stores.

Rainy Jain: For analytical queries, will check if theres a better way to get these from bedrock.


### Other Comments

> Thread 1

Phyllis Jin: Is this a hard requirement for DC chatbot? Many existing chatbot I used if I disconnect, the session cannot be restored.

---

> Thread 2

Nitish Sekar: We might need to take a another pass a the criteria, based on our stance on the chat session.

---

> Thread 3

Phyllis Jin: Should we set session TTL?

Rainy Jain: Yes we have a TTL field for session. Exact value we can determine based on discussion with product.

## Links found

| Kind | ID or name |
|---|---|
| Wiki page | Users/jainrain/Quip/DigitalCentralChatbotDesignDecisions |
| Wiki page | Bin/view/PayStation/MachineLearning/PayStationAda/AdaChatUIDesign/ |
