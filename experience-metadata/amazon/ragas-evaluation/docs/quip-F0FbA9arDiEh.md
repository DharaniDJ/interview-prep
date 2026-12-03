# Threat Model for QDeveloperMaestro

| Field | Value |
|---|---|
| Type | Quip document |
| ID | F0FbA9arDiEh |
| Project | Federated KB / RAGAS gate (linked) |
| Words | 8331 |
| Depth | 1 |
| Found from | linked from c1GxANM1bn4B |

## Outline

- High Level Design
  - Key Libraries and Frameworks
  - Additional Artifacts and Points
  - User Interface
  - Authentication / Authorization
- Data Flow Diagrams
  - Preface
  - High-Level Data Flow
- Assets
  - Customer Data
  - Business Data
  - Maestro Artifacts
- Threat Actors
- Security Anti-Patterns
- Purpose
- Project background
- Service Overview
- Security Tenets
- Assumptions
- Admin
  - Baseline Security Control Mitigations
  - System Specific Mitigations
- Security Tests
- References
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

POC: [Quip doc TGF9EAYaXj5]Yaksh Patel [Quip doc TGF9EAYaXj5], [Quip doc ROH9EAHBQna]Alexander Richey [Quip doc ROH9EAHBQna]
​
_Thanks for working with AppSec! This template focuses on building a threat model that get you and your stakeholders all on the same page. Fill out the template as best as you can, and link to/include content from other sources. Modify this document as you see fit: the best threat model format is the one that works for your team. For more information on Threat Modeling including other templates, visit the __AWS Threat Modeling_ [wiki: AWS_IT_Security / Security_Reviews / Threat_Modeling]_ wiki. This template has bias towards AWS builders working on AWS services and features \(versus our friends in ProServe and Solutions Architecture, for example\).  
_
​
_You can delete the italic help text if you find it useful to do so._
​
Do not delete: This threat model is from the AWS Threat Model template [Quip doc U68gAawbeZbB: AWS Threat Model Template]. Feedback [ticket create].
​
# What is Maestro’s Goal?
[💬](#comment-1)Maestro’s purpose is to provide high-quality answers to customers’ natural-language queries about AWS generally, their AWS resources, troubleshooting, code generation, and more. Leveraging the Phoenix SDK [Quip doc vQWLAC5Tj8rG: Phoenix SDK], Maestro is a stateless micro-service that orchestrates among multiple _extensions_ and _tools_—essentially, internal and external AWS APIs—calling them in parallel and synthesizing their results, in a step-by-step reasoning pattern, in order to generate high-quality answers.
# [💬](#comment-2)System Architecture
This section answers “What are we building?” . The intent is to help the reader understand the system that is being modeled.
## High Level Design
_<Explain the service architecture at a high level. What are all the major components and how do they fit together? Include design patterns that are common to the entire system. For example, ‘’all APIs are modeled in Smithy“, ”customer facing APIs are authenticated with sigv4>._
​
Maestro is a component within Q Developer that powers the conversational chat experience within the AWS Console. The key API that Maestro supports is `q:SendMessage`. This API accepts natural language as input from customers and returns streaming responses containing generated text, code, and structured data. The models describing this API’s input and output can be found in **AWSVectorConsolasRuntimeServiceModel** [package AWSVectorConsolasRuntimeServiceModel, file model/lochness/sendMessageStreaming.smithy] and **AWSVectorConsolasPlatformModel** [package AWSVectorConsolasPlatformModel, file model/types/conversation_types.smithy].
​
When requests to `q:SendMessage` are made, they are first received by **AWSVectorConsolasRuntimeService** (RTS) [code [package AWSVectorConsolasRuntimeService], pipeline [pipeline AWSVectorConsolasRuntimeService]], a gateway service that handles SigV4 authN/Z, CloudTrail logging, and syntactic input validation.
​
Requests are then forwarded to **AwsLochnessDialogManagerLambda** (DialogManager) [code [package AwsLochnessDialogManagerLambda], pipeline [pipeline AwsLochnessDialogManagerService]], which carries out further validation and processing. In particular, DialogManager is responsible for conversation management. It creates or retrieves conversation records from its DynamoDB database, handles AuthZ, and applies input guardrails. It also saves generated responses to its database to support conversation persistence (Conversation Persistence: Technical Design [Quip doc jObYA7vNRSOt]), that is, being able to retrieve conversations via `q:ListConversations` and `q:GetConversation`.
[image: maestro-data-flow.png]Next, requests are forwarded to **QDeveloperMaestro** [code [package QDeveloperMaestro], pipeline [pipeline QDeveloperMaestro]], which executes the logic to generate responses to customer-given queries. The application logic of QDeveloperMaestro is divided into two key code repositories that are containerized and deployed, respectively, to a single ECS Service running on an ECS Fargate Cluster. Requests first reach **QDeveloperMaestro **(Java Container) [code [package QDeveloperMaestro]], a Java codebase that houses a Coral application. This Coral application handles AuthN/Z and syntactic input validation and makes a local HTTP request to **QDeveloperMaestroPythonSidecar** (Python Container) [code [package QDeveloperMaestroPythonSidecar]], a Python codebase, which, finally, executes the core business logic to generate responses.
​
The Python Container processes requests by calling Bedrock’s ConverseStream API [AWS docs: API_runtime_ConverseStream] through **AWSVectorConsolasModelProxyService** (MPS) [code [package AWSVectorConsolasModelProxyService], pipeline [pipeline AWSVectorConsolasModelProxyService]], which, critically, applies output guardrails and code-reference tracking to the outgoing event stream. The Python Container also calls **_extensions_**, which are internal APIs owned by separate service teams that equip Maestro with different functionalities. For example, the Python Container may call Nikebird, an internal service that can, on the basis of natural language, introspect AWS resources within customer accounts. The Python Container calls `q:PassRequest` to retrieve credentials to call extensions according to the extensions auth model: Q Builder Extensions - Auth model [Quip doc f4rnAnrq0EgV]. Information about available extensions is retrieved from an AppConfig instance containing the contents of **AwsLochnessExtensionDefinitions** [code [package AwsLochnessExtensionDefinitions], pipeline [pipeline AwsLochnessAppConfig]].
​
One special case is the Q&A extension, which is implemented by **MynahChat** [code [package MynahChat]], an internal service that also powers the conversational chat experience in Q Developer in the IDE. Unlike other extensions, MynahChat is not listed within AwsLochnessExtensionDefinitions. It is integrated directly within the Python Container and called with SigV4.
​
The response generation strategy implemented within the Python Container is described in Somewhat Lower Level Technical Design: Maestro [Quip doc XLNgANUtkEnH]. This strategy is built on top of the “agentic-loop” strategy, developed as part of the Phoenix SDK (Phoenix SDK [Quip doc vQWLAC5Tj8rG]), which Maestro takes as a dependency. In brief, this strategy is to call Bedrock’s ConverseStream API and to execute requested tools in a loop. “Extensions” are treated as “tools” from the perspective of the ConverseStream API. Output from the ConverseStream API is then streamed out to the customer through all of the intermediate layers of the system. A key consequence of this strategy is that the output of any “tool", for example, MynahChat, is **_not_** streamed to the end user. Rather, it is injected into the prompt for another call to `bedrock:ConverseStream` and it is the output of this second call that is streamed to end users. Therefore, output guardrails and reference tracking are applied to this second output stream. This is done via MPS, which calls **AWSVectorConsolasRiskMitigatorService** (RMS) [code [package AWSVectorConsolasRiskMitigatorService]] for guardrails and **AWSVectorConsolasOriginTrackerService** (OTS) [code [package AWSVectorConsolasOriginTrackerService]] for reference tracking.
[image: phoenix-loop.png]### High-Level Components
* **AWSVectorConsolasRuntimeService** (RTS) [code [package AWSVectorConsolasRuntimeService], pipeline [pipeline AWSVectorConsolasRuntimeService]], a gateway service that handles SigV4 authN/Z, CloudTrail logging, and syntactic input validation.
* **AwsLochnessDialogManagerLambda** (DialogManager) [code [package AwsLochnessDialogManagerLambda], pipeline [pipeline AwsLochnessDialogManagerService]], which carries out further validation and processing. In particular, DialogManager is responsible for conversation management.
* **QDeveloperMaestro** [code [package QDeveloperMaestro], pipeline [pipeline QDeveloperMaestro]], which executes the business logic to generate responses to customer-given queries. This component is comprised of two code bases: **QDeveloperMaestro**, which handles AWS auth,****and **QDeveloperMaestroPythonSidecar** [code [package QDeveloperMaestroPythonSidecar]], which houses the business logic of the service.
* **AWSVectorConsolasModelProxyService** (MPS) [code [package AWSVectorConsolasModelProxyService], pipeline [pipeline AWSVectorConsolasModelProxyService]], which applies output guardrails and code-reference tracking to outgoing event streams.
* **MynahChat** [code [package MynahChat]], a conversational chat service.
* **Extensions**: Extensions are vended by various service teams throughout AWS. Extensions implement a common API model **AwsLochnessExtensionModel** [code [package AwsLochnessExtensionMode]] and register in **AwsLochnessExtensionDefinitions** [code [package AwsLochnessExtensionDefinitions], pipeline [pipeline AwsLochnessAppConfig]]. Once registered and onboarded to Maestro, Maestro will have the ability to call the given extension as a “tool” when processing user-given requests. Requests to extensions are secured via SigV4. Customer credentials are encrypted according to Q Builder Extensions - Auth model [Quip doc f4rnAnrq0EgV].
### Key Libraries and Frameworks
* **PhoenixSDK** (Phoenix SDK [Quip doc vQWLAC5Tj8rG]), an SDK that vends an internal Python library **QDeveloperExtensionSDK** [code [package QDeveloperExtensionSDK]] to help implement“agentic-loops.”
* **Extensions Framework**, a pattern where extensions implement a common API model **AwsLochnessExtensionModel** [code [package AwsLochnessExtensionMode]] and register in **AwsLochnessExtensionDefinitions** [code [package AwsLochnessExtensionDefinitions], pipeline [pipeline AwsLochnessAppConfig]].
### Additional Artifacts and Points
* **Maestro Technical Artifacts [Quip doc nQ6MAEK3NYpC]**
* All APIs are modeled in Smithy and authenticated with SigV4.
### User Interface
Users interact with Maestro through various clients, including, primarily, the AWS Console, as well as the ACMA mobile app, and AWS docs and marketing pages. All of these clients call `q:SendMessage`.
[image: q-dev-ui.png]​
### Authentication / Authorization
_< As part of your design, implement authentication [internal link removed: www.aristotle] and implement authorization [internal link removed: www.aristotle]. Please include details here >_
​
Maestro implements SigV4 authN/Z.
* [package QDeveloperMaestro, file src/main/java/com/amazon/qdevelopermaestro/guice/guice/AuthenticationModule.java]
* [package QDeveloperMaestro, file src/main/java/com/amazon/qdevelopermaestro/guice/guice/AuthorizationModule.java]
## Data Flow Diagrams
_<In addition to architecture diagrams, call flow diagrams, and other types, we recommend you use a [data flow diagram](https://catalog.workshops.aws/threatmodel/en-US/what-are-we-working-on/data-flow-diagrams). This section is important to support subsequent threat modeling sections. See the __AWS threat model wiki,_ [wiki: AWS_IT_Security / Security_Reviews / Threat_Modeling / How]__[_Threat modeling the right way for builders_](https://catalog.workshops.aws/threatmodel/en-US/what-are-we-working-on/data-flow-diagrams)_, and _[_wikipedia_](https://en.wikipedia.org/wiki/Data-flow_diagram)_ for more information on data flow diagrams.__>_
### Preface
Maestro orchestrates between different tools and extensions using the `event\_loop\_cycle` method exposed by the PhoenixSDK ([package QDeveloperExtensionSDK, file src/q_developer_extension_sdk/event_loop/event_loop.py L32]) when generating responses to customer queries. It currently uses Anthropic’s Claude Sonnet 3.5 v2. Maestro is deployed to ECS Fargate. Dialog Manager calls a single API exposed by Maestro called ConverseStream (see details about API below [Quip doc F0FbA9arDiEh: Threat Model for QDeveloperMaestro]). Within Maestro, there is a Java Wrapper Container (QDeveloperMaestro [package QDeveloperMaestro]) that calls the PythonSidecar container (QDeveloperMaestroPythonSidecar [package QDeveloperMaestroPythonSidecar]) with the core application logic. This diagram [Quip doc WIH7AmgcEuzq: Threat Model for Maestro Data Insights and Evaluation] shows the more details on Maestro’s infrastructure.
### High-Level Data Flow
[image: maestro-data-flow.png]### Inside Maestro Component
[image: maestro-zoom-in.png]### Phoenix “Agentic Loop” inside Python Container
[image: phoenix-loop.png]## APIs
_<List all the API endpoints that your system supports. If it’s easier, you can reference your primary API documentation. If you are threat modeling changes to a system, use the status column and describe the change to the API. This table can be ported into your pentest scope.>   
_
​
|API|Method|Status|Mutating/  
Non-Mutating|Functionality|Callable from Internet|Authorized Callers|Comments|
|---|---|---|---|---|---|---|---|
|converseStream|POST|New|Mutating|Exposed by Maestro, provides a streamed response using the Phoenix SDK that is built on top of bedrock converse stream api, alongside all the tools and extensions that will help provide this streaming response to Dialog Manager|No|Only Maestro SPs|API Links:  
  
  
1. [package QDeveloperMaestro, file src/main/java/com/amazon/qdevelopermaestro/activity/ConverseStreamActivity.java L21]  
  
  
2. [package QDeveloperMaestroPythonSidecar, file src/q_developer_maestro_python_sidecar/main.py L53]|

## Assets
_<Describe each asset in the system. These should be simple nouns or noun phrases. Ensure that these assets are included in the data flow diagram. Documenting your assets helps you think about what you are trying to protect. Use AWS’ data type definitions [internal link removed: policy] to categorize your data.>_
### Customer Data
This data comes from Dialog Manager to Maestro via the ConverseStream API. **None of this data is persisted.**
* `accountId`
* `principalId`
* `identity`
* `encryptedPassRequestFasCreds` [Sensitive String not logged or persisted]
* `conversation`
 * `question` [Sensitive String not logged or persisted]
 * `answer` [Sensitive String not logged or persisted]
Reference: [package QDeveloperMaestroModel, file model/operations/converseStream.smithy]
### Business Data
There is no business data
### Maestro Artifacts
Maestro Technical Artifacts [Quip doc nQ6MAEK3NYpC]
## Threat Actors
_<Optionally, describe the potential adversaries you think might attack your system. This section is included to ensure the people enumerating threats are thinking about the type of actors that may attempt to influence your system.>_
* A threat actor from the internet
* A threat actor acting with AWS customer permissions
* A threat actor with service development team permissions
## Security Anti-Patterns
_<Review the Security Anti-Patterns [internal link removed: www.aristotle] article and identify any that are relevant to the design of the system that is in-scope for this threat model. Try to identify any threats related to these Security Anti-Patterns. This will help you decide whether you should avoid the Security Anti-Pattern, or whether it is acceptable in the context of your system to proceed with it. If it’s helpful, you can copy/paste the Security Anti-Pattern helper table [Quip doc t5QdAZ0fFgoU: AppSec Security Anti Pattern helper template] to help you track your work.>_
​
There are no in-scope security anti-patterns used.
# Threat Model Overview
## Purpose
A [threat model](https://catalog.workshops.aws/threatmodel/en-US) answers four questions: What are we working on? What can go wrong? What are we going to do about it? Did we do a good job? The purpose of a threat model document is to ensure your reader can understand the answers to these questions for the system being modeled.
​
Maestro’s purpose is to provide high-quality answers to customers’ natural-language queries about AWS. Leveraging the Phoenix SDK, Maestro is a stateless micro-service that orchestrates among multiple _extensions_ and _tools_ when generating answers to customer queries about AWS. There are several areas that could go wrong when building and executing this service in production, which are addressed in this document.
## Project background
_<Optionally, describe the reasons for your project. Talk about the problem\(s\) you’re solving.>_
​
Based on the information provided, the main reasons for the Maestro project and the problems it aims to solve are:
* Overcoming limitations of the current "intent-based" routing: The existing Q-Chat system relies on a simpler routing approach that may not handle complex or ambiguous queries effectively. Maestro aims to introduce a more sophisticated response generation strategy.
* Addressing architecture overload: The current DialogManager component is overloaded with responsibilities, which makes it difficult to maintain and evolve. Maestro will take over some of these responsibilities, particularly generating responses for the customer’s query when q:SendMessage is called with the help of various Extensions and Tools, using the PhoenixSDK.
* Improving development velocity: The current cross-team ownership model of DialogManager, with about 40+ SDEs contributing to one codebase, slows down development and makes it challenging to maintain a robust operational posture. Maestro aims to decouple concerns among teams and codebases.
* Solving domain overlap issues: Currently, multiple extensions can handle the same types of queries, leading to potential conflicts or inefficiencies. Maestro's design aims to address this problem by implementing more sophisticated routing and orchestration techniques.
* Enhancing scalability: The current system has limitations on the number of extensions that can be accurately routed to. As more extensions are added, routing accuracy tends to deteriorate. Maestro is designed to improve this scalability.
* Enabling experimentation and optimization: By introducing the ResponseGenerator interface and supporting A/B testing, Maestro will allow for easier experimentation with different response generation strategies, leading to continuous improvement of the user experience.
* Leveraging advanced AI capabilities: Maestro incorporates the Phoenix SDK and its "agentic-loop" paradigm, aiming to take advantage of the latest advancements in large language models for more intelligent and context-aware responses and the ability to call multiple tools for a single response.
* [💬](#comment-3)[💬](#comment-4)Improving AWS-specific query handling: With potential direct access to AWS APIs through tools like use_aws alongside Q’s Action Engine to actually validate and execute the apis, Maestro aims to enhance Q-Chat's ability to handle AWS-related queries more effectively and accurately.
In summary, Maestro is being developed to solve architectural, performance, and scalability issues in the current Q-Chat system while also positioning it for future improvements and capabilities in AI-driven customer interactions.
## Service Overview
_<Describe your product or service at a high level. What is your service going to do when it’s complete? If you have a PR FAQ, quote or reference it to help establish how this service is helping your customers.>_
​
Maestro is designed to be a central component in Q-Chat's architecture that sits between the existing DialogManager and downstream extensions. Its primary purpose is to generate responses to user queries by leveraging a combination of AI-powered decision making and existing Q-Chat extensions. Key aspects of Maestro include:
* Response Generation: Maestro will take over the responsibility of calling extensions and generating [💬](#comment-5)final responses for end users. It uses an interface called ResponseGenerator that can be implemented with different strategies, allowing for experimentation and optimization. The Dialog Manager will have a few input and output guardrails that will help dictate the very final response sent to every q:SendMessage request.
* Hybrid Approach: Maestro proposes a "hybrid" strategy that combines a new "agentic-loop" paradigm (based on the Phoenix SDK) with the existing "intent-based" routing. This allows Maestro to leverage the power of large language models while maintaining compatibility with existing Q-Chat extensions.
* Extension Integration: Maestro will intelligently decide whether to use extensions as "tools" within its AI-driven loop or to "break out" and call them directly, based on factors like latency and response type.
* Flexibility and Experimentation: The design allows for A/B testing of different response generation strategies, enabling continuous improvement of the user experience.
* AWS Integration: Maestro aims to provide enhanced capabilities for AWS-related queries, potentially including direct access to AWS APIs through specialized tools.
[💬](#comment-6)When complete, Maestro should enhance Q-Chat's ability to provide more accurate, context-aware, and helpful responses to user queries, while maintaining the strengths of the existing system. It's designed to improve the overall user experience by making Q-Chat more intelligent and capable in its interactions.
## Security Tenets
_<List your service’s security specific tenets [wiki: Tenets] here. Security at AWS is the top priority, so you should have at least one. These can drive good decision making for the builders who are working on your system. If you don’t have one yet, think about what security guarantees your customers would want in your service. For example, having a tenet related to the data isolation goals you have for your customers may be a good start. >  
_
​
Here are Maestro’s security tenants.
* [💬](#comment-7)[💬](#comment-8)Customer data protection is paramount: We ensure strict isolation and protection of customer data throughout all interactions with Maestro and its connected extensions.
* Least privilege access: Maestro and its components operate with the minimum necessary permissions to perform their functions, reducing potential attack surfaces.
* End-to-end encryption: All communications between Maestro, DialogManager, and extensions are encrypted in transit and at rest to maintain data confidentiality.
* Robust authentication and authorization: We implement strong authentication mechanisms and fine-grained authorization controls to ensure only authorized entities can access Maestro's functionalities.
* Continuous security monitoring: We proactively monitor Maestro's operations for potential security threats and anomalies, enabling rapid detection and response to incidents.x
* Security by design: Security considerations are integrated into every stage of Maestro's development lifecycle, from design to deployment and ongoing operations.
* Regular security audits and updates: We conduct frequent security assessments and promptly apply necessary updates to maintain Maestro's security posture against evolving threats.
These tenets emphasize the importance of security in Maestro's design and operation, focusing on data protection, access control, encryption, monitoring, and continuous improvement of security measures. They provide guiding principles for the team to ensure security remains a top priority throughout Maestro's development and deployment.
## Assumptions
_<You can make assumptions about design considerations, threats, and mitigations. Assumptions help you focus your effort and avoid wasting time on design considerations that might be irrelevant, threats that may be out of scope, or the effectiveness of common mitigations. If an assumption is invalidated later, you can always revisit those parts of the threat model. __Optionally, include mitigations for your assumptions. >_
|ID|Assumption|Comments|Potential Mitigation|
|---|---|---|---|
|A-01|AWS authentication (SigV4) and authorization (IAM) work correctly and are trusted methods to authenticate/authorize IAM principals|This is a standard AWS security assumption|Regularly review and update IAM policies; implement least privilege access|
|A-02|The Phoenix SDK is secure and does not introduce vulnerabilities as it has been pen tested. Here is the talos ticket for it: [internal link removed: talos.security.aws]|Phoenix SDK is an internal library used for implementing the "agentic-loop"|N/A|
|A-03|Existing Extensions called by Maestro are secure and do not introduce vulnerabilities as they have been pen tested|Maestro relies on various extensions for functionality|N/A|

## Admin
* **AppSec Review link:**[internal link removed: talos.security.aws]
* **Team Code Name:**_ q_
* Design documentation (Thanks to [Quip doc ROH9EAHBQna]Alexander Richey [Quip doc ROH9EAHBQna]):
 * High Level: High Level Technical Design: Orchestration Service \(a.k.a. Maestro, CEO\) [Quip doc jhn2AF3LrG1M]
 * Low Level: Somewhat Lower Level Technical Design: Maestro [Quip doc XLNgANUtkEnH]
​
# Threats
This section answers the question “[What can go wrong?](https://catalog.workshops.aws/threatmodel/en-US/what-can-go-wrong)”. The intent is to help the reader understand the threats relevant to the system. Unless you have a preferred way to write threats, use [AWS’ threat grammar](https://catalog.workshops.aws/threatmodel/en-US/what-can-go-wrong/threat-grammar). If using threat grammar feels difficult, use Threat Composer [internal link removed: threat-composer.security] (wiki [wiki: Threat-composer]).
​
_<Describe the threats to your system. It’s okay to have a lot of threats! Many find it easiest to create several tables for different parts of your system. You may also wish to a table for high level threats and/or threats that apply in many different places in your system. The priority column can help you sort your table. Focus on the threats that are the most impactful to your customers and their data. Ensure you document threats that have no or limited mitigations and raise them with your AppSec engineer.>  
_
​
|Priority|Threat|[STRIDE](https://catalog.workshops.aws/threatmodel/en-US/what-can-go-wrong/stride)|Mitigations|Status|
|---|---|---|---|---|
|​|Maestro (Design Doc [Quip doc XLNgANUtkEnH: Somewhat Lower Level Technical Design Maestro]) (Talos [internal link removed: talos.security.aws])|​|​|​|
|Low|A threat actor with access to system configurations can manipulate the system prompt or tool configurations passed to the Phoenix SDK, which leads to unexpected behavior or unauthorized actions, negatively impacting the integrity of the Maestro service.|Tampering|Mitigated by CR review process and CRV in the pipeline|MITIGATED|
|Low|A malicious user can exploit the recursive nature of the Phoenix agentic-loop to create an infinite loop, which leads to excessive resource consumption, negatively impacting the availability of the Maestro service.|Denial of Service|Maestro will utilize the EventLoopLimiter construct exposed by the SDK to limit the number of loops, the duration per loop, the number of unique tools being used, and the total tools being used: [package QDeveloperExtensionSDK, file src/q_developer_extension_sdk/event_loop/event_loop_limiter.py L23]|MITIGATED|
|High|An attacker can try to manipulate the LLM with prompt injection to execute a API through "use_aws" tool, which leads to actions beyond intended permissions, negatively impacting the security of AWS resources.|Elevation Privilege (EOP)|Maestro team will work with QAE team to provide a list of apis that should be blocked from executing: [package QDeveloperSycamoreExtensionPythonSidecar, file src/maestro_lite/data/qae_api_denylist.json]. There will also be a secondary layer of a fas policy path used by QAE that will block specific apis from being called aside from the static block list. QAE Validate and Execute will be utilized for the validation and execution of all of the aws apis.|MITIGATED|
|Medium|An attacker can overwhelm the system through concurrent invocation of multiple tool extensions, which leads to resource exhaustion, negatively impacting the availability of the service.|Denial of Service|Maestro will set the correct configurations in place: correct number of min/max tasks based on testing, token limits from bedrock, utilize the EventLoopLimiter, throttling based on accountId, etc|MITIGATED|
|Low|A threat actor can exploit insufficient sanitization of LLM outputs, which leads to exposure of internal system details or sensitive information, negatively impacting the confidentiality of system and user data.|Information Disclosure|Maestro will mark sensitive data as SensitiveString (eg. utterances) and will inspect the outputs of specific extensions and tools to see whether any of that information needs to be sanitizied. The system prompt [package QDeveloperMaestroPythonSidecar, file src/q_developer_maestro_python_sidecar/prompts/system_prompt.py L21] also has to be tested throughly to ensure there is no leaking of internal information.|MITIGATED|
|High|A malicious user can craft input for prompt injection attacks, which leads to the LLM impersonating a system administrator or other privileged entity, negatively impacting the integrity of the response generation process.|Elevation Privilege (EOP)|Will work with AppSec Engineer and team to address as many prompt injections as possible. [Quip doc BbZ9EAh9Nyk]Nikita Moiseyev [Quip doc BbZ9EAh9Nyk] provided some docs: [wiki: Users / nikimois / Quip / GenAIGuidanceonCalibratingPromptInjections] and  
[Quip doc vIlnA6VgQmqw]|NOT_MITIGATED|
|Low|Maestro can provide code to the user that is harmful or inaccurate, causing security issues when the customer uses it|Elevation Privilege (EOP)|We will need to do thorough testing of the code generation capability. We will also include Mynah chat as a capability to ensure code generation is sufficient and secure. They have addressed several threats themselves in this regard.|NOT_MITIGATED|
|Low|A malicious user can manipulate the quota management system, which leads to bypassing usage limits or denying service to legitimate users, negatively impacting the availability and fairness of the service.|Tampering|Maestro will fully test this via unit and integration tests to ensure that the quota management system is working as expected.|MITIGATED|
|Medium|A threat actor can exploit the system's reliance on external services, which leads to service disruptions if these external services fail, negatively impacting the availability of the Maestro service.|Denial of Service|Maestro will have testing different scenarios on its dependencies on bedrock and QAE to ensure Maestro has the right throttling limits and token/TPM limits from bedrock.|MITIGATED|
|High|An unauthorized user can exploit inadequate authentication and authorization mechanisms, which leads to unauthorized access to the Orchestration Service, negatively impacting the confidentiality and integrity of the system.|Elevation Privilege (EOP)|Maestro will fully test the Service Principal based allowlisting auth mechanism that is provided by Amazon. It has worked for other services including SycamorePhoenix and Nikebird just well.|MITIGATED|
|High|A threat actor can exploit vulnerabilities in the data handling solution, which leads to leakage of sensitive information to DataHub, negatively impacting the confidentiality of user and system data.|Information Disclosure|Will be addressed in the separate threat model for Observability of Maestro|MITIGATED|
|Low|An attacker can exploit inconsistencies in output guardrails between DialogManager and Orchestration Service, which leads to bypass of security checks, negatively impacting the integrity of the system's responses.|Elevation Privilege (EOP)|Maestro will create guardrails and test different scenarios end to end.|MITIGATED|
|Low|A malicious user can bypass throttling mechanisms, which leads to overwhelming the system with a high volume of requests, negatively impacting the availability of the service for legitimate users.|Denial of Service|q:SendMessage at RTS level has a throttling in place for 1 TPS per account. We will also have throttling in place that is secure and fully tested at the Maestro level so there is no Denial of Service for customers.|MITIGATED|
|Low|A threat actor can exploit the lack of response validation from Extensions, which leads to provision of inaccurate answers to customers, negatively impacting the integrity of the information provided.|Information Disclosure|Work with extension teams to provide more visibility into the internals of each invocation. This can include metrics about the event_loop_cycle, number of retries, apis called on behalf of the customer, latency, tools used, etc  
  
Extension output is passed to MPS for further processing by another LLM. The output of this second LLM call has MPS-level output guardrails applied.|MITIGATED|
|Medium|Multiple Extensions provide conflicting responses, which leads to inconsistent or inaccurate information being shown to the user, negatively impacting the reliability and integrity of the service.|Information Disclosure|Although not a security threat per say, this will have to be manually tested by Maestro to prove that conflicting responses from extensions do not occur and if they do, ensure the correct response is provided to the customer. We also have an evaluation framework coming from Science to address this.|NOT_MITIGATED|
|Medium|Specific Extensions or Tools may require a human in the loop interaction to confirm any mutative or high security risk action. These can be masked and or properly shown to the user if not implemented or tested correctly.|Elevation Privilege (EOP)|Maestro's Console tenant does not have permission to perform any mutative actions.|MITIGATED|
|Medium|Since q:PassRequest will be called by Maestro directly, Maestro will need to carefully handle and send the correct set of encrypted credentials to the appropriate extensions or tools.|Elevation Privilege (EOP)|Will implement the same learning and strategies as in the previous threat model for q:PassRequest: AWS Q Authentication for Tools Specific Threats: Amazon Q Chat \(LochNess\) Threat Model [Quip doc Q4UbA8Xbxeny]|MITIGATED|
|Medium|Maestro can hallucinate given the nature of LLMs, especially with large context windows, which can provide inaccurate information being displayed to the user, which may have insecure recommendations provided to customers|Information Disclosure|Science team is working on a framework that can evaluation the quality and correctness of answers provided by Maestro. See design doc here: [A Comprehensive Evaluation Framework for Maestro \[WIP\]][72]|NOT_MITIGATED|
|Medium|Threat actors in a privileged network position can use side channel attacks (https://blog.cloudflare.com/ai-side-channel-attack-mitigated/) to determine the nature and content of users' interactions with Maestro.|Information Disclosure|Mitigated by using the coral event streaming format and interaction components.|MITIGATED|
|Medium|An attacker can gain access to user utterances and/or data while making requests in the multi-tenant environment.|Spoofing|Strategy 2: A single thread per connection; do everything (related to handle the request) within a single thread.  
Essentially we don't want to have two threads operate on the same object resources.  
One thread per request object. Do not share request objects between threads. Multiple threads per network connection objects are allowed but they must not share request objects.|​|

# Mitigations
This section answers “[What are we going to do about it?](https://catalog.workshops.aws/threatmodel/en-US/what-are-we-going-to-do-about-it)”. The intent is to help the reader understand the security strategy. Mitigations reduce the likelihood and/or impact of the occurrence of threats.
​
<_The mapping of threats to mitigations is many-to-many. Consider using multiple mitigations for a threat for defense-in-depth.>  
_
### Baseline Security Control Mitigations
The Baseline Security Controls [wiki: AWS_IT_Security / AppSec / ETSE / BaselineSecurityControls] (BSCs) are a set of controls that, when applicable, must be implemented in AWS services.
_<You can delete BSCs that aren’t applicable for you. You may optionally delete the whole table if it’s not helpful for you, as BSCs will be assigned to you via your Talos security review._>
​
BSCs to be handled in Talos
### System Specific Mitigations
Mitigations noted in table above
## Security Tests
_<Testing and canaries are super important. The longer we exist as an organization, the stronger our conviction is that having a robust set of tests will prevent the occurrence of regressions into production and a robust set of canaries will identify the presence of regressions, security or otherwise in your production environment.  
_
​
_See the following guidance: __Write security focused test cases_ [internal link removed: aristotle.corp]_, __build integration and unit tests for security_ [internal link removed: www.aristotle]_, implement canaries as an out-of-band continuous auditing mechanism [internal link removed: www.aristotle]. Identify mitigations that are testable and document your intended test coverage. Think about which mitigations are covered by __Taj_ [wiki: AWS_IT_Security / Secure / AppSec / ASAT / Taj / TajTests]_ or __Bliss_ [wiki: AWS_IT_Security / Secure / AppSec / Bliss]_, and which are unique to your service.>_
​
Will paste a link to the Taj tests here once implemented
## References
The table below lists related threat models, design documents, PRFAQs, security reviews, pentests, or other documents.
||Reference|Comments|
|---|---|---|
|1|Prompt Injections|[wiki: Users / nikimois / Quip / GenAIGuidanceonCalibratingPromptInjections]|
|2|BSCs on Agentic Behavior in LLMs|[Quip doc vIlnA6VgQmqw]|
|3|​|​|
|4|​|​|
|5|​|​|
|6|​|​|

​


## Comments

### Comment Thread 1 {#comment-1}

> Maestro’s purpose is to provide high-quality answers to customers’ natural-language queries about AWS generally, their AWS resources, troubleshooting, code generation, and more. Leveraging the Phoenix SDK, Maestro is a stateless micro-service that orchestrates among multiple extensions and tools—essentially, internal and external AWS APIs—calling them in parallel and synthesizing their results, in a step-by-step reasoning pattern, in order to generate high-quality answers.

Yaksh Patel: https://quip.com/VfW9EAr1z0o The threat model updates have been completed as per the comments you have raised. Please let me know if you require anything else before filling out the Guardian Evaluation section on the Talos ticket so we can submit the ticket to get assigned ([internal link removed: talos.security.aws]) cc: https://quip.com/ROH9EAHBQna https://quip.com/BcP9EAvWddW

### Comment Thread 2 {#comment-2}

> System Architecture

Yaksh Patel: https://quip.com/VfW9EAr1z0o This format was from the template provided directly by AppSec. I don't mind moving it up if we feel strongly.

https://quip.com/VfW9EAr1z0o This format was from the template provided directly by AppSec. I don't mind moving it up if we feel strongly.

https://quip.com/VfW9EAr1z0o This format was from the template provided directly by AppSec. I don't mind moving it up if we feel strongly.

Moved

### Comment Thread 3 {#comment-3}

> Improving AWS-specific query handling: With potential direct access to AWS APIs through tools like use_aws alongside Q’s Action Engine to actually validate and execute the apis, Maestro aims to enhance Q-Chat's ability to handle AWS-related queries more effectively and accurately.

Yaksh Patel: https://quip.com/VfW9EAr1z0o Not definitive but I am calling it out here early since we are still in experimenting with various approaches with our different ResponseGenerator implementation: [package QDeveloperMaestroPythonSidecar, file src/q_developer_maestro_python_sidecar/main.py L42,L45]

Claudiu Popa: https://quip.com/TGF9EAYaXj5 Why is that boto3 and not QAE ? :)

Yaksh Patel: that is something we are still working on

Updated to include QAE

### Comment Thread 4 {#comment-4}

> Improving AWS-specific query handling: With potential direct access to AWS APIs through tools like use_aws alongside Q’s Action Engine to actually validate and execute the apis, Maestro aims to enhance Q-Chat's ability to handle AWS-related queries more effectively and accurately.

Yaksh Patel: https://quip.com/VfW9EAr1z0o Not definitive but I am calling it out here early since we are still in experimenting with various approaches with our different ResponseGenerator implementation: [package QDeveloperMaestroPythonSidecar, file src/q_developer_maestro_python_sidecar/main.py L42,L45]

Claudiu Popa: https://quip.com/TGF9EAYaXj5 Why is that boto3 and not QAE ? :)

Yaksh Patel: that is something we are still working on

Updated to include QAE

### Comment Thread 5 {#comment-5}

> final responses for end users

Davis Arthur: Nevermind, see its addressed later in the doc

Yaksh Patel: https://quip.com/SQR9EAcTE4r Nevertheless, still a good callout. I will make it explicit

### Comment Thread 6 {#comment-6}

> When complete, Maestro should enhance Q-Chat's ability to provide more accurate, context-aware, and helpful responses to user q

Alexander Richey: I think a lot of this would be hard for an AppSec engineer new to the project to understand. Perhaps we should have a more broad service overview with a diagram here. We might want to explain where RTS fits in, how requests go through four layers (RTS, DM, Maestro, and Extensions) and what the scope of this particular threat model is—i.e., just the Maestro service.

Yaksh Patel: Agreed. Will add the diagram

### Comment Thread 7 {#comment-7}

> Customer data protection is paramount: We ensure strict isolation and protection of customer data throughout all interactions with Maestro and its connected extensions.

Claudiu Popa: https://quip.com/ECE9EAXza3X We can review that one separately than this one, I think the surface is quite large to cover properly in a single threat model.

Jeremiah Bill: sounds good, i'll create a separate talos engagement as well. and setup a review meeting for after the holidays.

Yaksh Patel: +1. That makes sense to me as well

### Comment Thread 8 {#comment-8}

> Customer data protection is paramount: We ensure strict isolation and protection of customer data throughout all interactions with Maestro and its connected extensions.

Claudiu Popa: https://quip.com/ECE9EAXza3X We can review that one separately than this one, I think the surface is quite large to cover properly in a single threat model.

Jeremiah Bill: sounds good, i'll create a separate talos engagement as well. and setup a review meeting for after the holidays.

Yaksh Patel: +1. That makes sense to me as well


### Other Comments

> Thread 1

Claudiu Popa: Have we explained so far in the doc what is RTS? Please describe it.

Also with the data flow diagram, I want to have 1/ what already exists 2/ what's new 3/ what are the new data boundaries (e.g. new services that "trust each other", where does the data flow, which service has access to which service etc)
👍 1

Have we explained so far in the doc what is RTS? Please describe it.

Also with the data flow diagram, I want to have 1/ what already exists 2/ what's new 3/ what are the new data boundaries (e.g. new services that "trust each other", where does the data flow, which service has access to which service etc)
👍 1

---

> Thread 2

Claudiu Popa: Have we explained so far in the doc what is RTS? Please describe it.

Also with the data flow diagram, I want to have 1/ what already exists 2/ what's new 3/ what are the new data boundaries (e.g. new services that "trust each other", where does the data flow, which service has access to which service etc)
👍 1

---

> Thread 3

Claudiu Popa: What does this and the other graph tells us? Is it relevant for the purpose of the threat model?
👍 1

What does this and the other graph tells us? Is it relevant for the purpose of the threat model?
👍 1

Yaksh Patel: These graphs give context on how the agentic loop works. It is not directly related to the threat model but provides useful context.

These graphs give context on how the agentic loop works. It is not directly related to the threat model but provides useful context.

---

> Thread 4

Claudiu Popa: What does this and the other graph tells us? Is it relevant for the purpose of the threat model?
👍 1

Yaksh Patel: These graphs give context on how the agentic loop works. It is not directly related to the threat model but provides useful context.

It doesn't hurt to provide this useful context on the internal looping logic of Maestro, as reference

---

> Thread 5

Claudiu Popa: What makes this mutating? From the fact of being a POST API?

What makes this mutating? From the fact of being a POST API?

---

> Thread 6

Claudiu Popa: What makes this mutating? From the fact of being a POST API?

---

> Thread 7

Claudiu Popa: Where is this API defined? Which new component exposes it? Is it Maestro?

If the answer is yes, then let's call out it appropriately.

Yaksh Patel: https://quip.com/VfW9EAr1z0o Yes, updated and added links to the API

---

> Thread 8

Claudiu Popa: Where is this API defined? Which new component exposes it? Is it Maestro?

If the answer is yes, then let's call out it appropriately.

Where is this API defined? Which new component exposes it? Is it Maestro?

If the answer is yes, then let's call out it appropriately.

Yaksh Patel: https://quip.com/VfW9EAr1z0o Yes, updated and added links to the API

https://quip.com/VfW9EAr1z0o Yes, updated and added links to the API

---

> Thread 9

Claudiu Popa: I don't think this is sufficient. Assets are data you want to protect, such as customer data, infrastructure, accounts, code etc. We can't say Maestro is just stateless.

Yaksh Patel: Updated the assets section

---

> Thread 10

Yaksh Patel: https://quip.com/VfW9EAr1z0o It's at the bottom of the doc

https://quip.com/VfW9EAr1z0o It's at the bottom of the doc

---

> Thread 11

Yaksh Patel: https://quip.com/VfW9EAr1z0o It's at the bottom of the doc

---

> Thread 12

Claudiu Popa: Let's please add these :) I can't make a reasonable judgement for AppSec without all the details. I suggest we review this again in January once the threat model is completed.

Yaksh Patel: Done

---

> Thread 13

Yaksh Patel: https://quip.com/VfW9EAr1z0o Updated

https://quip.com/VfW9EAr1z0o Updated

---

> Thread 14

Yaksh Patel: https://quip.com/VfW9EAr1z0o Updated

---

> Thread 15

Claudiu Popa: What does in progress means if we don't have the mitigations in place?

Yaksh Patel: https://quip.com/VfW9EAr1z0o Sure, updated it back to NOT_MITIGATED and will update each one accordingly

---

> Thread 16

Yaksh Patel: https://quip.com/VfW9EAr1z0o sure will take an AI to expand here. for the model, I included a link to be explicit

---

> Thread 17

Yaksh Patel: https://quip.com/VfW9EAr1z0o sure will take an AI to expand here. for the model, I included a link to be explicit

---

> Thread 18

Claudiu Popa: Is the final architecture defined yet? Isnt' Maestro leveraging Q Actions or Q Actions Engine to take actions? In that case we can refer to Q Actions threat model on how to solve the unauthorized AWS API calls threat. 

Also I am not sure what `use_aws` concretely is, but if this is `boto3` I strongly urge to not use it and prefer something like QAE instead.

Doesn't need access to use_aws, brute forcing with dangerous operations could causes issues if use_aws is not implemented properly.

Yaksh Patel: Yep we will use QAE Validate and Execute. will add that to the mitigations

---

> Thread 19

Alexander Richey: What is the attack vector for this threat?

Yaksh Patel: https://quip.com/ROH9EAHBQna Hm I guess the only way that a threat actor can have access to the configuration is to have access to our code/deployment which has many layers of protection.

---

> Thread 20

Alexander Richey: As https://quip.com/VfW9EAr1z0o pointed out, we haven't decided to use `use_aws` itself yet. We might use QAE. So I'm not sure this applies.

I'm also not sure what the attack vector would be here for this specific threat. Another related threat would be a programming error where we pass the wrong creds to QAE or Boto3.

---

> Thread 21

Claudiu Popa: How does this apply? How are extensions impersonated?

Yaksh Patel: This is not a threat. deleted the row

---

> Thread 22

Claudiu Popa: I don't fully understand the risk here.

Alexander Richey: I also don't see security risk here. We'll write our code such that we have consistent logging no matter which response generation strategy we choose.

---

> Thread 23

Claudiu Popa: Do we have any threats listed for model exploitation? e.g. leveraging vulnerabilities with existing LLMs for malicious purposes.

Yaksh Patel: https://quip.com/VfW9EAr1z0o Is there a website that has the latest threats listed that we can consider? Maybe https://quip.com/BbZ9EAh9Nyk or another security engineer can help us obtain one if there is one.

Spoke with https://quip.com/BbZ9EAh9Nyk offline and he provided some docs on model exploitation. Listed them below: https://quip.com/F0FbA9arDiEh#temp:C:WIf12493d45821d42d4bad74e3b0

---

> Thread 24

Claudiu Popa: This is not low, it should be high.

Yaksh Patel: AI: Talk with https://quip.com/BbZ9EAh9Nyk on best mechanism for prompt injection avoidance

---

> Thread 25

Alexander Richey: 3P isn't going to be integrated into Maestro in our first release—at least that's the plan now. So I'm not sure this should be included. We can add this when we add 3P support to Maestro.

Yaksh Patel: makes sense. for now, i will delete this row since 3P is OOS

---

> Thread 26

Claudiu Popa: Does Maestro generate code? if so how does it plan to sandbox and execute it?

This is not low, this is high.

Yaksh Patel: no execution of code. just generation. updated the threat to be more explicit

---

> Thread 27

Alexander Richey: I'm not sure this is a treat. This sounds like a programming error.

Yaksh Patel: yep. removed it.

---

> Thread 28

Claudiu Popa: Isnt the data used for personalization the current's user data? or we're talking about identities in a single account here?

Alexander Richey: How would an attacker get access to this info?

Yaksh Patel: AI: Talk with https://quip.com/Vab9EACVZ5x on personalization

and its associated threats

eg. cross account information somehow?

---

> Thread 29

Claudiu Popa: Do we have anything about hallucinations in here? How do we prevent incorrect information being summarized or synthesized by the orchestrator?

Also anything about denial of service for the model itself? e.g. an attacker coming with more and more complex queries to consume capacity from the service.

Anything we need to consider for too much agency? e.g. are there any threats missing for more human in the loop mechanisms?

Yaksh Patel: Good call. we have throttling and a EventLoopLimiter in Sycamore we can reference

Code: [package QDeveloperExtensionSDK, file src/q_developer_extension_sdk/event_loop/event_loop_limiter.py L23]

something to think about: limiter at the multiple account level

eg. human in the loop for a specific extension. do we ignore or show it to the user? AI - add a threat

---

> Thread 30

Davis Arthur: Should this threat move to Jeremiah's observability threat model

Yaksh Patel: sure

cc: https://quip.com/ECE9EAXza3X

Jeremiah Bill: moved ✅

---

> Thread 31

Alexander Richey: Is this a security threat or a bug we'll have to fix if it happens?

Yaksh Patel: Good question. More of a bug or unintended consequence of having overlapping tools/extensions, but will keep it here as a threat for visibility since we want the system to be reliable and consistent

---

> Thread 32

Yaksh Patel: links already provided in doc under API definitions table

---

> Thread 33

Yaksh Patel: links already provided in doc under API definitions table

---

> Thread 34

Yaksh Patel: yes, will add a diagram

---

> Thread 35

Yaksh Patel: yes, will add a diagram

yes, will add a diagram

---

> Thread 36

Claudiu Popa: https://quip.com/TGF9EAYaXj5 I suggest considering QAE fully instead. Please work with https://quip.com/WCf9EAMfl23 if Maestro has gaps that QAE can't fullfill right now. CC https://quip.com/BcP9EAvWddW https://quip.com/NKV9EAW8Pin

use_aws is likely not a secure mechanism as is without reimplementing QAE's safety routines.

Yaksh Patel: Yes we will use QAE

---

> Thread 37

Max Rattray: Is this the doc you are referring to? https://quip.com/WIH7AmgcEuzq

Jeremiah Bill: yes that is the correct doc

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | vIlnA6VgQmqw |
| Quip doc | TGF9EAYaXj5 |
| Quip doc | ROH9EAHBQna |
| Quip doc | U68gAawbeZbB |
| Quip doc | vQWLAC5Tj8rG |
| Quip doc | jObYA7vNRSOt |
| Quip doc | f4rnAnrq0EgV |
| Quip doc | XLNgANUtkEnH |
| Quip doc | nQ6MAEK3NYpC |
| Quip doc | WIH7AmgcEuzq |
| Quip doc | t5QdAZ0fFgoU |
| Quip doc | jhn2AF3LrG1M |
| Quip doc | BbZ9EAh9Nyk |
| Quip doc | Q4UbA8Xbxeny |
| Quip doc | hr6IATmWa4aw |
| Package | QDeveloperMaestro |
| Package | QDeveloperMaestroPythonSidecar |
| Package | QDeveloperMaestroModel |
| Package | QDeveloperExtensionSDK |
| Package | QDeveloperSycamoreExtensionPythonSidecar |
| Package | AWSVectorConsolasRuntimeServiceModel |
| Package | AWSVectorConsolasPlatformModel |
| Package | AWSVectorConsolasRuntimeService |
| Package | AwsLochnessDialogManagerLambda |
| Package | AWSVectorConsolasModelProxyService |
| Package | AwsLochnessExtensionDefinitions |
| Package | MynahChat |
| Package | AWSVectorConsolasRiskMitigatorService |
| Package | AWSVectorConsolasOriginTrackerService |
| Package | AwsLochnessExtensionMode |
| Pipeline | AWSVectorConsolasRuntimeService |
| Pipeline | AwsLochnessDialogManagerService |
| Pipeline | QDeveloperMaestro |
| Pipeline | AWSVectorConsolasModelProxyService |
| Pipeline | AwsLochnessAppConfig |
| Wiki page | Users/nikimois/Quip/GenAIGuidanceonCalibratingPromptInjections |
| Wiki page | AWS_IT_Security/Security_Reviews/Threat_Modeling/ |
| Wiki page | AWS_IT_Security/Security_Reviews/Threat_Modeling/How/ |
| Wiki page | Tenets/ |
| Wiki page | Threat-composer/ |
| Wiki page | AWS_IT_Security/AppSec/ETSE/BaselineSecurityControls/ |
| Wiki page | AWS_IT_Security/Secure/AppSec/ASAT/Taj/TajTests/ |
| Wiki page | AWS_IT_Security/Secure/AppSec/Bliss/ |
