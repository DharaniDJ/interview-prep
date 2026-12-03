# Digital Central: Multi-turn Chatbot Conversations

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 7ydZAM9P6wAk |
| Project | Federated KB |
| Words | 6382 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Overview
- [💬](#comment-1)Requirements
  - Functional Requirements
  - Non-functional Requirements
- [💬](#comment-4)Problem Statement
- Persisting Conversation History
  - How much historical context should we consider?
- Query Normalization
- Next Steps and Future Improvements
  - Prompt Engineering
  - Evaluation of the Overall Proof-of-concept
  - Prompt Caching
- [💬](#comment-22)Open Questions/Hotly Debated Topics
- Appendix
  - Appendix 1: References
  - Appendix 2: Multi-turn Conversation Proof-of-concept
  - Appendix 3: Query Normalization Proof-of-concept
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
  - Other Comments

## Content

## Overview
As a part of the Digital Central chatbot implementation, we need to ensure that the user can have multi-turn conversations with the chatbot that result in meaningful responses. Or to phrase it in a different manner, the chatbot should be able to provide meaningful responses by taking the conversation history into account.
​
This document follows on from the  Digital Central Chatbot Tech Strategy [Quip doc eDvyAjI9C8Bj], Digital Central: Knowledge Base and Ingestion [Quip doc FXnSALyZD6X0], and Digital Central: Model and Knowledge Base and Evaluation [Quip doc 5QnhAJ6NOVET] documents, and the decisions made until this point. Specifically:
* We’ll be using Bedrock Knowledge Bases that leverage OpenSearch vector stores to store floating point vectors.
* We’ll be leveraging Retrieval-Augmented Generation \(RAG\) [internal link removed: aws] to fetch contextual responses from the chatbot, as opposed to fine-tuning or retraining existing models.
* We’ll be leveraging the Retrieval-Augmented Generation Assessment \(RAGAS\) [Quip doc 5QnhAJ6NOVET: Digital Central Model and Knowledge Base and Evaluation] framework to evaluate the responses obtained from the chatbot.
If you haven’t done so already, please go through the previous docs before starting with this one. (But it isn’t a compulsory need as long as you understand how RAG works).
## [💬](#comment-1)Requirements
### Functional Requirements
* [💬](#comment-2)[💬](#comment-3)**\[P0\] **Generate responses to users’ queries with the conversation history taken into account.
* **\[P0\]** Chatbot responses must be relevant.
* **\[P0\]** User queries with implicit intent, or references to the conversation history, must be handled successfully.
### Non-functional Requirements
* **\[P0\]** Information retrieval and response generation must be cost-optimal.
* **\[P0\]** Overall latency must be as low as possible.
## [💬](#comment-4)Problem Statement
[image: RAG (2).png]To quickly summarize Retrieval-Augmented Generation \(RAG\) [internal link removed: aws] once again, it’s a two-step process for generating contextual responses using a chatbot, without fine-tuning or retraining existing models.
​
The first step is to retrieve the `context` required from our knowledge base. The second step is to feed the `context`, along with the user’s query in the `prompt` to the foundational model (FM), to generate a meaningful response.
This works well for a single query, or the first turn of a multi-turn conversation, because the user’s query has a very specific subject or intent. For example, _“what is Digital Central?”_
​
But how would this simple two-step process work for the 2nd or 3rd (or Nth) turn of a multi-turn conversation? Consider the following conversation as an example:
> **User: **
> What is Digital Central?
> 
> 
> **Assistant:**
> Based on the provided information, Digital Central is a platform being developed by Digital Acceleration \(DA\) organization to help digital businesses launch and manage their digital products on Amazon's systems.
> 
> 
> The key points about Digital Central:
> 
> 
> ...
> 
> 
> **User:**
> Who built it?​
The query _“who built it”_ has an implicit subject which wouldn’t be clear if the conversation history was not available to the chatbot. If we follow the basic RAG process, this query would be treated in isolation, and the `context` retrieval from our knowledge bases would fetch chunks that semantically or directly match the query. Which means if we’ve ingested documents unrelated to Digital Central - for instance, related to Launch Acceleration or ReGen Console - and they contain a sentence like _“it was built by...”_, there’s a good chance the chatbot’s response would be regarding who built Launch Acceleration or ReGen Console.
​
This can be easily tested using the current chatbot proof-of-concept implementation [Quip doc FXnSALyZD6X0: Digital Central Knowledge Base and Ingestion]. Here’s the response I got for the second turn of the aforementioned conversation:
> ...
> 
> 
> **User:**
> Who built it?
> 
> 
> **Assistant:**
> Based on the information provided, it seems the Launch Acceleration \(LA\) application and system architecture was developed by Amazon's Digital Acceleration team. Some key points that indicate this:
> 
> 
> ...​
To solve this problem, and generate relevant responses at each turn, we need to address the following:
* How can we take into account conversation history while generating the chatbot’s response?
* How can we retrieve the most relevant chunks of information from our knowledge bases (KBs) at each turn?
## Persisting Conversation History
In order for the chatbot to have a meaningful conversation with the user, we need to persist the conversation history and feed it to the foundational model (FM) while generating the chatbot’s response. We have already reviewed [Quip doc Hlz8ASdqQZJF: Digital Central Chatbot Design Decisions] the various response streaming APIs provided by Bedrock - `InvokeModelWithResponseStream` [AWS docs: API_runtime_InvokeModelWithResponseStream]and`ConverseStream` [AWS docs: API_runtime_ConverseStream] - and decided to leverage the `ConverseStream` API due to the following benefits:
* The API lets us persist a list of `messages`, i.e. conversation history, that is used by the FM to generate the response.
* A unified interface to generate responses using a variety of models that support `messages`.
* Simplified prompt structures.
Since the `ConverseStream` API request requires a list of `messages`, with the each message being mapped to the corresponding actor/role and the first message required to be mapped to the role `user`, we need to persist the information in a similar manner - a list of messages, sorted by timestamp and mapped to the corresponding actor. There are two common solutions used by teams to store the conversation history:
* A **DynamoDB** table to store the conversation history, along with metadata, that is partitioned based on the conversation ID.
* **OpenSearch vector stores **to store the conversation history as embeddings. This is mainly to reduce the latency for retrieving the conversation context.
**DynamoDB would be the preferred choice **for our use case, as we’d need to[💬](#comment-5) access the conversation data for auditing and operational purposes, especially during the initial phase of development. And DynamoDB’s querying latency isn’t significantly high for us to consider vector stores at this point.
**Note:** We have had an initial proposal  [Quip doc Hlz8ASdqQZJF: Digital Central Chatbot Design Decisions]for the conversation store schema, but we’d need to revisit it after reviewing our approach to multi-turn conversations.
​
[image: RAG (4).png]At a high level, each turn of the conversation would be handled in the following way:
* The chatbot lambda would receive the user’s query. The lambda would check the conversation history to see if a [💬](#comment-6)corresponding conversation exists. If not, we create a new conversation mapped to the Mons session, and add the user’s query as the first message in the conversation.
* We then follow the standard RAG process - [💬](#comment-7)retrieve context from the KB and feed it to the FM as a part of the prompt, along with the user’s query.
* Once we start receiving the response from the FM, we stream it back to the frontend, and store it in the conversation history mapped to the role `assistant`.
The subsequent turns would see a conversation already existing, fetch the list of messages and feed it to the FM. This will ensure that the chatbot’s response is more contextual. _For more information on how the implementation would look like, refer to Appendix 2: Multi-turn Conversation Proof-of-concept [Quip doc 7ydZAM9P6wAk]._
​
But there is one major problem we need to address with this solution.
### How much historical context should we consider?
As we know, Bedrock prices requests  [internal link removed: aws]based on the number of input and output tokens. As the conversation continues across several turns, the amount of data stored for a single conversation increases. This means that if we send all the `messages` to the FM using the `Converse` API, the number of input tokens would continue increasing for each subsequent turn, increasing the overall cost.
​
To place a cap on the amount of input tokens we send, we have a couple of options.
#### [💬](#comment-8) Naive Solution: Persist N Most Recent Turns _\(Recommended\)_
Instead of persisting the whole conversation, we would persist the previous N turns of the conversation. This is a pretty naive solution, but there’s some rationale behind why this would be the preferred approach:
* [💬](#comment-9)[💬](#comment-10)Each conversation with the chatbot will be tied to the front-end session, i.e. a conversation lasts as long as a tab is open without being refreshed. This means that a conversation can last for a while. The user’s intent might change several times during this duration, which means that the first message is not likely to be about the same subject as the 10th message.
* The more unrelated information we send to the FM, the less relevant the generated response could be.
A reasonable assumption would be that the [💬](#comment-11)past two to three turns contain the most relevant information for the current turn. This would realistically restrict the overall input tokens size to less than 3000 tokens.
​
[💬](#comment-12)The inherent drawback with this approach is that if the required historical context for the current turn spans over more than the past N turns, we could get some less relevant or repetitive responses from the chatbot.
#### Summarize the Conversation History
The alternative to persisting N most recent turns would be to summarize the conversation in an efficient manner using a foundational model (FM). There are various ways to perform this (and it could warrant its own 1-pager), but the general approach would be as follows:
* Continue with the standard approach until N turns
* Once we cross N turns, we summarize the conversation history up until that point as a [💬](#comment-13)single user query and chatbot response, using a FM, and persist it separately in our conversation store.
* On the N+1st turn, we would send 3 `messages` via the `ConverseStream` API, as opposed to 2N + 1 `messages`.
**Pros:**
* We can manage the input token size up to a point, but engineering the prompt for conversation history summarization.
* [💬](#comment-14)We would potentially lose less historical context as compared to the naive approach.
**Cons:**
* [💬](#comment-15)[💬](#comment-16)We need to store summarized messages in addition to actual messages in our conversation store.
* The user perceived latency would increase for every N+1st turn, as we would introduce an additional request to the FM. Given that the UPL for each turn is already pretty high[💬](#comment-17) - anecdotally, **8-15s** - this is a pretty significant drawback.
## Query Normalization
Now, once we have the conversation history persisted, we need to ensure that the FM received the correct `context` from our KBs. As mentioned in the problem statement above, we will not be able to effectively retrieve information from the KB if the user’s query has an implicit intent or subject.
​
To address this, we need to “normalize” the query prior to making the `Retrieve` request to the Bedrock KB. We will be leveraging a foundational model (FM) for this purpose as well. By tailoring the prompt as required, we will be able to rephrase the query to contain the subject explicitly, thereby ensuring that the retrieval results are more accurate.
​
[image: RAG (5).png]The normalization would not be done for the first turn of a conversation, as the subject should be explicit already. [💬](#comment-18)If it isn’t, the chatbot would simply respond by saying that it can’t answer the question, as expected.[💬](#comment-19)Subsequent turns would see the query normalized before retrieval. Once we receive the normalized query, we should store it in the conversation store, mapped to this corresponding message ID. This will be important for auditing and debugging later on, especially if the response is flagged as unhelpful by the user’s feedback. [Quip doc Hlz8ASdqQZJF: Digital Central Chatbot Design Decisions]  
Consistent with the recommendation above, we will use the N most recent turns to normalize the query, to minimize the cost of the additional FM request.
​
We can leverage the  `InvokeModelWithResponseStream` [AWS docs: API_runtime_InvokeModelWithResponseStream]API for this purpose, as it gives us more flexibility with the prompt. _For more information on how the implementation would look like, refer to Appendix 3: Query Normalization Proof-of-concept [Quip doc 7ydZAM9P6wAk]._
## Next Steps and Future Improvements
### Prompt Engineering 
In addition to the decisions we’ve made around the RAG application itself, we need to see if we can engineer the prompt to the FM further. Currently, the responses are a bit verbose. Ideally, we need the response to be terse when applicable, and have the chatbot elaborate on it if the user asks it to.
​
[💬](#comment-20)If the context is insufficient, the chatbot’s response should be short, stating that it can’t answer the question. Currently, the response contains assumptions made by the FM.
### Evaluation of the Overall Proof-of-concept
Once we have connected the dots for the chatbot POC, we need to evaluate the actual results we get.
​
RAGAS offers `AspectCritic`, a powerful evaluation metric for assessing multi-turn conversations with binary outcomes. It helps determine whether a conversation meets predefined success criteria. `AspectCritic` evaluates responses based on predefined aspects written in free-form natural language. But, this metric isn’t currently available with the internal `Python-ragas` library. Moreover, since this metric provides binary responses, it might not be very helpful in fine-tuning our RAG model for correctness and relevance.
​
My recommendation in the short term would be to fine tune our applications in a manner that results in correct and relevant responses when evaluated for single turn explicit queries. This will ensure that the application performs well with the normalized queries. Once `AspectCritic` is [💬](#comment-21)available via the internal library, we can come up with criteria that the metric can use to evaluate the effectiveness of our multi-turn responses.
​
To evaluate our application for single-turn performance, we need to:
* Add more documents to our data source;
* Collect the corresponding ground truth data and create a dataset;
* Finally, update the RAGAS script to read the ground truth dataset and evaluate the responses. Based on the final metrics, we need to fine tune our approach and make the necessary changes when we translate the POC to the final chatbot stack.
Refer to this doc: Digital Central: Model Evaluation Pre-requisites \(Work in Progress\) [Quip doc VYrkAOBc8Lg3]
### Prompt Caching
Prompt caching  [internal link removed: aws]is a feature provided by Bedrock that is currently in preview. With prompt caching, we can cache the relevant portions of our prompt to the FM, to save on input token costs. Internal model state does not need to be recomputed either, if the prompt prefix is already cached. This saves processing time, resulting in lower response latencies.
​
Once the feature is live in production, and available in the relevant regions, we can evaluate whether it can be leveraged within our RAG application to improve the user-perceived latency without affecting answer relevance.
## [💬](#comment-22)Open Questions/Hotly Debated Topics
* We need to have a discussion with [Quip doc fGZ9EAMFFkX]Hesham Darwish [Quip doc fGZ9EAMFFkX] around what defines a session. Should it be tied to the Mons session, i.e the lifetime of a tab being open? Or should we generate a chat session ID on the frontend with a time-to-live (TTL)?
* We should have a consultation with the relevant folks around privacy/security, to see if there are any guardrails we should enforce before storing conversation data in the DynamoDB table.
* We need to gather enough data in our KB to play around with the chatbot’s config and identify the ideal value for N.
## Appendix
### Appendix 1: References
* Digital Central Chatbot Tech Strategy [Quip doc eDvyAjI9C8Bj]
* Digital Central: Knowledge Base and Ingestion [Quip doc FXnSALyZD6X0]
* Digital Central: Model and Knowledge Base and Evaluation [Quip doc 5QnhAJ6NOVET]
* Digital Central Chatbot Design Decisions [Quip doc Hlz8ASdqQZJF]
* RAGAS: https://docs.ragas.io/
* RAGAS white paper: https://arxiv.org/pdf/2309.15217
* AWS Blog Post on RAGAS:[internal link removed: aws]
### Appendix 2: Multi-turn Conversation Proof-of-concept
This proof-of-concept shows how we can store the conversation history, and invoke the `ConverseStream` API to generate the chatbot’s response. The `DigitalCentralChatbotApplication` package has been reused for this purpose, with the `multi\_turn\_conversation` [package DigitalCentralChatbotApplication, file test/evaluation/multi_turn_conversation.ipynb] Jupyter notebook walking us through the process.
​
To use the notebook [package DigitalCentralChatbotApplication, file test/evaluation/multi_turn_conversation.ipynb], follow the instructions [package DigitalCentralChatbotApplication, file test/evaluation/README.md] to set up Jupyter locally and run the server.
​
Using the notebook, I’ve tested the happy path and identified the issues highlighted in this document. Namely:
* The need to prune, or summarize, the conversation context sent as `messages`.
* The need for query normalization.
#### Need for Reducing Conversation Context
Using the notebook, you can run single turns in a multi-turn conversation, by maintaining the `ConversationId`. At the beginning of the turn, it will print the conversation history before response generation, and at the end of the turn it will print the response generated, along with the corresponding metadata. The metadata includes token and latency metrics.
​
As you add more turns to the conversation, you will see the `inputTokens` and `totalTokens` metrics increase. Here are the metrics I observed for a five-turn conversation:
|​|Turn 1|Turn 2|Turn 3|Turn 4|Turn 5|
|---|---|---|---|---|---|
|Input Tokens|1604|1754|1741|2286|2689|
|Output Tokens|236|197|269|312|226|
|Total Tokens|1840|1951|2010|2598|2915|

#### Need for Query Normalization
Consider the following conversation:
> **User:**
> What is Digital Central?
> 
> 
> **Assistant:**
> .....
> 
> 
> **User: **
> How do I onboard to it?​
The second turn’s query without normalization would yield poor chunks from the `Retrieve` request. Based on my testing, the chunks are some parts of the onboarding doc without adequate context. This results in the following response:
​
> **Assistant:**
> Unfortunately the context provided does not contain enough information to provide clear steps on how to onboard to Digital Central. However, some pointers on onboarding based on the information shared:
> 
> 
> \- It mentions Digital Central uses Mons framework for application-level federation. So onboarding would likely involve creating configurations and routes for your application in Mons using the Monster GUI.
> 
> 
> \- There are examples provided of frontend and backend routes that need to be configured in Mons to map requests to your application.
> 
> 
> \- Permissions need to be granted to Mons to access your application's assets and endpoints. IAM roles or CloudAuth can be used for this.
> 
> 
> \- New frontend apps should leverage common Digital Central components and Meridian UI assets.
> 
> 
> \- There are links provided to Mons documentation and getting started guides which may contain more details on the technical onboarding steps.
> 
> 
> \- A Mons application form needs to be filled out and approved as shown in the screenshots.
> 
> 
> ...
> 
> 
> But the exact end-to-end onboarding process is not clearly outlined in the context provided. More details would be needed to provide a complete answer.​
Now if we test the same conversation, but by providing an explicit query, we get more relevant and contextual chunks, and it yields the following response:
​
> ...
> 
> 
> **User: **
> How do I onboard to Digital Central?
> 
> 
> **Assistant:**
> Based on the context provided, here are the key steps to onboard to Digital Central:
> 
> 
> 1. Read the tenets for federated development in Digital Central to understand the principles and architecture.
> 
> 
> 2. Decide how you want to build your application frontend and backend. Digital Central recommends using Katal for frontend and Mons for routing.
> 
> 
> 3. Cut a SIM \(System Integration Manager\) request to start the onboarding process. This will provide required permissions to configure routes in Mons.
> 
> 
> 4. Join the #digital-central-interest Slack channel for support during onboarding.
> 
> 
> 5. Create the frontend and backend infrastructure for your application:
> 
> 
> \- If using Katal, the Digital Central team can help set up the CDN stack.
> 
> 
> -If using a different framework, you'll need to set it up yourself.
> 
> 
> 6. Create a new Mons application by following the Mons onboarding guide. This involves configuring routes, stacks, etc. in the Mons Monster GUI.
> 
> 
> 7. Implement the frontend using Meridian components for UI as per Digital Central UX guidance.
> 
> 
> 8. Connect the frontend and backend by mapping routes and granting IAM/CloudAuth permissions.
> 
> 
> 9. Test end-to-end and validate everything is working as expected.
> 
> 
> 10. Deploy the application within the Digital Central portal.
> 
> 
> Let me know if you need any clarification or have additional questions! The onboarding docs could provide more details on specific steps.​
As you can see, normalized queries would result in more contextual and meaningful responses.
### Appendix 3: Query Normalization Proof-of-concept
This proof-of-concept shows how a given query can be rephrased, or normalized, using a foundational model prior to retrieving chunks from the Bedrock KBs. The `query\_normalization [package DigitalCentralChatbotApplication, file test/evaluation/query_normalization.ipynb]` notebook has been created for this purpose.
​
Using the following prompt, we can use the `InvokeModel` API to rephrase the question, to make the subject and intent of the query more explicit:
> Human: You are a helpful assistant. Given the conversation history and the latest question, resolve any ambiguous references in the latest question. Only respond with the rephrased question.
> 
> 
> conversation history: {conversation\_history}
> 
> 
> 
> 
> 
> Assistant:​
Consider the initial conversation history:
​
> **User:**
> What is Digital Central?
> 
> 
> **Assistant:**
> Based on the provided information, Digital Central is a platform being developed by Digital Acceleration \(DA\) organization to help digital businesses launch and manage their digital products on Amazon's systems.​
Using the prompt above, the following example queries were successfully normalized.
​
|Query|Normalized Query|
|---|---|
|Who built it?|Who built Digital Central?|
|How do I onboard to it?|How do I onboard to Digital Central?|
|Tell me more.|What can you tell me more about Digital Central?|

Further testing can be done using the notebook to refine the prompt, and cover additional ambiguous queries.
​
One observation is that this FM request is significantly faster than the chatbot’s response generation. So the impact on UPL should be relatively low.
​


## Comments

### Comment Thread 1 {#comment-1}

> Requirements

Bhubaneswar Bisi: Do we need a session based conversation. Sometime queries might be on different topic and looking into history might lead to a different response.

Rainy Jain: This is a known limitation or I would say a cautious decision we need to take to identify intent of each message first and then create a response, which increases latency or to detect intent of a conversation session and generate response. Learning from existing examples, if intent changes mid way in the conversations chatbots still fallback to the session intent. Another idea which we can implement is to explicitly ask the user to clear chat before context switching.

Nitish Sekar: The query normalization would ensure that the context is relevant to the current turn. The conversation history is used mostly to avoid providing repetitive information.

### Comment Thread 2 {#comment-2}

> [P0]Generate responses to users’ queries with the conversation history taken into account.

Bhubaneswar Bisi: Do we need to think about providing response with option to select as a next preference on the iterative query ?

Shashank Agarwal: Curious if there is some scope to the statement ' conversation history taken into account' - is it within the same tab session or overall customer query history or something else

Rainy Jain: Within a users chat session.

Do we need to think about providing response with option to select as a next preference on the iterative query - depends if we have any agents at the backend to call an API, trivial example is book a hotel kind of action on hotel booking app. Since we are catering to informational queries primarily atleast for 2025 scope we may not have action buttons, but noted as a feedback to product to plan in future.
👍 1

### Comment Thread 3 {#comment-3}

> [P0]Generate responses to users’ queries with the conversation history taken into account.

Bhubaneswar Bisi: Do we need to think about providing response with option to select as a next preference on the iterative query ?

Shashank Agarwal: Curious if there is some scope to the statement ' conversation history taken into account' - is it within the same tab session or overall customer query history or something else

Rainy Jain: Within a users chat session.

Do we need to think about providing response with option to select as a next preference on the iterative query - depends if we have any agents at the backend to call an API, trivial example is book a hotel kind of action on hotel booking app. Since we are catering to informational queries primarily atleast for 2025 scope we may not have action buttons, but noted as a feedback to product to plan in future.
👍 1

### Comment Thread 4 {#comment-4}

> Problem Statement

Shashank Agarwal: Thank you for walking through the problem and building the storyline for quick/easy consumption.
👍 1

### Comment Thread 5 {#comment-5}

> access the conversation data

Shashank Agarwal: Is there any privacy angle to this and how do we handle this?

Rainy Jain: Since the data we are processing is highly confidential and below, no.

Nitish Sekar: We should provide a disclaimer to the user that they shouldn't provide critical information in their queries. Storing other classifications should be alright, at least based on my conversation with Rainy. https://quip.com/UGO9EApgmBW

### Comment Thread 6 {#comment-6}

> corresponding conversation exists.

Shashank Agarwal: Curious on this business logic? I guess more importantly when/how do we decide to create new conversation slots vs continuing with the some old conversation slot
👍 1

Nitish Sekar: My current proposal is to link a conversation to a user's session on the front-end. i.e. as long as you don't refresh your tab, we will treat it as a single conversation.

Prashant Brahme: I haven't looked at the mocks/reqs for the chatbot, but would we be allowing users to see their chat history or past conversations and resume any one of them?

Nitish Sekar: Nope. I remember us briefly discussing about this, and we didn't want to store a user's conversation history and display it to them.

And we don't have proper mocks for these kinds of use cases yet.

### Comment Thread 7 {#comment-7}

> retrieve context from the KB

Shashank Agarwal: Sorry I coudln't map where do we feed in the new conversation (based on the diagram above it seems to be #4 step, but I wasn't sure how does #2 work without the conversation history)

Nitish Sekar: Refer to the query normalization section.
👍 1

### Comment Thread 8 {#comment-8}

> Naive Solution: Persist N Most Recent Turns (Recommended)

Kyle Short: I'm curious if we've considered time based limitations. As you called out, questions asked in close succession to each other are more likely to be related. What if instead of limiting based directly on N, we use a combination of both time and N values. The high level thought would be that after some period of time, say 10 minutes, we assume that the context is essentially refreshed (or a new session is automatically started) but any questions asked within the time period, would include the entire context.

Aditi Karkhanis: why not consider the approach cedric uses. User can go into a conversation history and ask followup questions based on that ?

Nitish Sekar: I considered it, but I wasn't convinced that we should consider time limitations within the same conversations. If it is a concern, we should break the conversations up.

Aditi Karkhanis: 

Nitish Sekar: One think I thought of was perhaps generating the session id on the frontend and caching it with a TTL, instead of depending on the Mons session. That way, your concern is addressed. We should discuss what the definition of a session is. cc https://quip.com/UGO9EApgmBW

Kyle Short: Yeah, agreed. I think that would be really helpful

### Comment Thread 9 {#comment-9}

> Each conversation with the chatbot will be tied to the front-end session, i.e. a conversation lasts as long as a tab is open without being refreshed. This means that a conversation can last for a while. The user’s intent might change several times during this duration, which means that the first message is not likely to be about the same subject as the 10th message.

Bhubaneswar Bisi: WIll a user speciic session/history would help in improve the conversation ?

### Comment Thread 10 {#comment-10}

> Each conversation with the chatbot will be tied to the front-end session, i.e. a conversation lasts as long as a tab is open without being refreshed. This means that a conversation can last for a while. The user’s intent might change several times during this duration, which means that the first message is not likely to be about the same subject as the 10th message.

Bhubaneswar Bisi: WIll a user speciic session/history would help in improve the conversation ?

### Comment Thread 11 {#comment-11}

> past two to three turns contain the most relevant information

Bhubaneswar Bisi: Keeping last 2-3 details might remove the entire context whichis present in earlier/first query. We might need some historical data to show case this. May be we can have a short term vs long term approach.

Aditi Karkhanis: +1 to https://quip.com/TVM9EAR4Myz

Daniel Saw: Can we use a windowed approach?

Say N = 5, at turn 6, response 1 and 2 will be summarized. 3-5 will have full context. And in the following turns, the summary of 1-2 and full context of 3 will be summarized

First 5 where F is full context

[F, F, F, F, F]

[1, 2, 3, 4, 5]

After the first 5 where S is summary

[S, F, F, F, F]

[1-2, 3, 4, 5, 6]

Rainy Jain: We will be adding latency to summarize 1 and 2

Nitish Sekar: Ya a windowed approach would add latency to each turn. But as discussed during the meeting, we can have a summarization + N recent turn approach, where (if N=5) we won't summarize data until the fifth turn, but on the 6th turn have two queries:

1. the summary of queries and responses from turns 1-5

2. the query for the sixth turn. This would only add the summarization latency to every N+1th turn only.

### Comment Thread 12 {#comment-12}

> The inherent drawback with this approach is that if the required historical context for the current turn spans over more than the past N turns, we could get some less relevant or repetitive responses from the chatbot.

Rainy Jain: What are our approaches to come up with the number N. How do we evaluate the results and tweak N if required.
👍 2

Nitish Sekar: We can discuss this.

### Comment Thread 13 {#comment-13}

> single user query and chatbot response

Derrick Loke: So all the user queries are summarized into 1 message, and all the chatbot responses are summarized into 1 message, and these two processes are independent of each other?

Is it possible to summarize the entire conversation (queries + responses) into a single message, or would we lose too much context? Or is this because of the format of the ConverseStream API requiring queries and responses?

Nitish Sekar: It's the format of the Converse API request, where we need to provide `user` and `assistant` messages. So we'd need to summarize the queries and responses separately.

But as I mentioned, this could be a 1-pager all by itself, as there are several edge cases we'd need to address, such as changing subject midway through the conversation, and tuning the prompts t summarize without losing context.

### Comment Thread 14 {#comment-14}

> We would potentially lose less historical context as compared to the naive approach.

Prashant Brahme: Why though? If we are summarizing the conversation until N turns, we do retain historical context right?

Unless you're saying summarizing it loses the value of the data?

Nitish Sekar: Ya that's what I mean, as compared to the naive approach, we will retain historical context.

Prashant Brahme: Nvm, I misunderstood due to "lose less"

### Comment Thread 15 {#comment-15}

> We need to store summarized messages in addition to actual messages in our conversation store.

Derrick Loke: Do we need to store the actual messages? Or could we only store one summarized message and update it with each turn? (N being 1 in this case)

Shashank Agarwal: Is the con from the perspective from writing software to model, store these messages or something else?

Bhubaneswar Bisi: Is it really cons ? Here can we think of we adding a summary and removing individual items. I believe its a + w.r.t the above/first option

Rainy Jain: Auditing exact messages will be helpful for assessment and document enhancement later. The only con could be if the message size is large, we store it in s3. With proper retention strategy and given our current scale we should be fine.

### Comment Thread 16 {#comment-16}

> We need to store summarized messages in addition to actual messages in our conversation store.

Derrick Loke: Do we need to store the actual messages? Or could we only store one summarized message and update it with each turn? (N being 1 in this case)

Shashank Agarwal: Is the con from the perspective from writing software to model, store these messages or something else?

Bhubaneswar Bisi: Is it really cons ? Here can we think of we adding a summary and removing individual items. I believe its a + w.r.t the above/first option

Rainy Jain: Auditing exact messages will be helpful for assessment and document enhancement later. The only con could be if the message size is large, we store it in s3. With proper retention strategy and given our current scale we should be fine.

### Comment Thread 17 {#comment-17}

> - anecdotally, 8-15s - th

Shashank Agarwal: Wow, this seems pretty high. Is this normal for these kind of applications?

Nitish Sekar: Ya this is pretty standard, especially for RAG applications. The user experience isn't that bad since we will stream the response, but the overall latency will usually be high.

### Comment Thread 18 {#comment-18}

> If it isn’t, the chatbot would simply respond by saying that it can’t answer the question, as expected.

Prashant Brahme: Is this the convention?

Nitish Sekar: If you simply ask a chatbot "tell me more", you would usually get a soft-landing kinda response. As there is no context to base the response on.

### Comment Thread 19 {#comment-19}

> Subsequent turns would see the query normalized before retrieval.

Rainy Jain: Do we have some anecdotes on the latency impact of normalization. If the only benefit we are getting is to identify intent, what are pros and cons of having intent for a conversation vs message. What is percentage of users changing their intent mid way through the session and also how does that change in intent affect us. What happens to the conversation history if the intent changes completely.
👍 1

Nitish Sekar: Latency impact is relatively low (I think I called it out in the appendix). Normalization takes significantly less time as compared to the actual response generation.

The main benefit is contextual retrieval of data from our KBs.

Could you elaborate on intent for a conversation?

### Comment Thread 20 {#comment-20}

> If the context is insufficient, the chatbot’s response should be short, stating that it can’t answer the question. Currently, the response contains assumptions made by the FM.

Kyle Short: How would we determine if the content is insufficient if we're currently doing the model evaluation separately? Would it be possible to run some of analysis in real-time to determine if the answer is sufficient to return to the user?

It looks like you cover this in the next section, nvm

Nitish Sekar: The FM is usually able to figure out if the context is insufficient. The response will state it.

### Comment Thread 21 {#comment-21}

> available

Rainy Jain: Is there any ongoing plan for internal availability?

Nitish Sekar: I see periodic changes to the library, but I need to reach out to the folks maintaining it to know when they plan on making this available. But this is not an immediate priority, as we first need to evaluate the single-turn responses to fine tune the RAG application.

AspectCritic will be helpful just to improve the multi-turn user experience.

### Comment Thread 22 {#comment-22}

> Open Questions/Hotly Debated Topics

Shashank Agarwal: I 'feel' we need a section on Privacy/Security- especially if plan on persisting conversations.

Rainy Jain: We can do it for overall architecture.

Bhubaneswar Bisi: +1 on data classification 

Also may be 1) the multi-session support & 2) Last N messages for responses


### Other Comments

> Thread 1

Rainy Jain: Should we also do it explicitly. If a user query or response results in larger token sizes for the messages we may hit the token limit before N messages, what is our fallback in this case.

---

> Thread 2

Rainy Jain: Can we test this with ConverseAPI and normalized query, my understanding is if we are already passing the history do we need to explicitly normalize.

What is the prompt for InvokeModel API here.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | eDvyAjI9C8Bj |
| Quip doc | FXnSALyZD6X0 |
| Quip doc | 5QnhAJ6NOVET |
| Quip doc | Hlz8ASdqQZJF |
| Quip doc | VYrkAOBc8Lg3 |
| Quip doc | fGZ9EAMFFkX |
| Package | DigitalCentralChatbotApplication |
