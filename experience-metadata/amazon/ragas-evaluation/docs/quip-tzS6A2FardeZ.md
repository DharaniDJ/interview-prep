# Approvals Engine for Launch Orchestrator LLD

| Field | Value |
|---|---|
| Type | Quip document |
| ID | tzS6A2FardeZ |
| Project | RAGAS gate (linked) |
| Words | 7895 |
| Depth | 2 |
| Found from | linked from 1tafAnci9zzV |

## Outline

- Glossary:
- Related Documents
- Background & Context
- Problem Statements & Customer Benefits
  - Solution
- Scope
- Sequence Diagrams
  - Approvers Action event (Event handler)
  - Notify Launch Orchestrator when task is complete
  - Template renderer module
  - Idempotence Check for error handling
  - ​
- Data Model
  - Data model for ApprovalsDB
  - [💬](#comment-12)One table design \(recommended\)
  - One object design
- APIs
  - Approval Engine: CreateApprovals
  - GetApprovals
- Infrastructure
  - Resources distribution
- Open Questions
- Risks
- [💬](#comment-22)Testing & Launch
- Backlog
- Sign off
- APPENDIX
  - [💬](#comment-23)Appendix A: ReferenceID field
  - Appendix B
  - Approval task handler Sub-task types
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

## Glossary:
* Amazon approvals:  [internal link removed: approvals]Official internal tool at Amazon for approval management
* Approval Request: Entity that contains content that needs to be [💬](#comment-1)reviewed and approved
* Revision: Version of an approval request in time that needs to be approved or rejected
* LA: Launch Accelerator
* LA console: Web based console to launch new digital subscriptions
* TRD: Tax requirements document
* BST: Business Support Teams, teams that support digital launches like Tax, Finance, Legal or Payments
* Business Inputs: TODO
## Related Documents
* Taxes Specific Requirements: GuiBusiness Processes BRD Draft 1.0 [Quip doc ZahbA07dCKBT]
* Q4 tax compliance implementation Dev commit [Quip doc 0Oz8Azbd3PiS]
* Launch Workflow Orchestration Framework - LLD [Quip doc JzDBAlg9j9Ih]
* Launch Orchestrator LLD - Task Types [Quip doc cY88Akqd5x2p]
## Background & Context
Launch Orchestrator Framework [Quip doc XVUaA1gibdMq: Launch Workflow Orchestration Framework] is the initiative from DA team to build a task-based workflow framework to model onboarding steps. Launch Orchestrator initial design supports adhoc tasks [Quip doc cY88Akqd5x2p: Launch Orchestrator LLD Task Types] like SIM task, Notification task, User interaction task and some other more generic tasks where external teams can implement their own task using Service/Plugin task.
DA team has decided to build the orchestrator engine on top of Magnum framework [Quip doc aFIiA8e29RJa] which is a dependency graph executor solution. Approval Task will be modeled as a node type inside Magnum graph to allow approval requests at any point of the onboarding.
​
[image: image.png]​
​
## Problem Statements & Customer Benefits
During the subscription onboarding process, we often come across the requirement to obtain approvals from the BSTs. For instance, in Swayam, we have an approval section to facilitate the promotion of configuration changes to production. Additionally, there are approval scenarios where a BST may need to approve the business inputs submitted by the product line. It is imperative that we implement the approval feature in Launch Orchestrator in a flexible and extensible manner.
### Solution
As an effort to reduce the time required from PL and BST to reach a successful approvals assessment, we can leverage Launch Orchestrator task-base framework and implement the Approvals Task to create static or what we called standalone  approval requests at different points of the onboarding. Approval task is built to audit and track approval chains across various contexts. it will allow BSTs define on an easy configurable [Quip doc cY88Akqd5x2p: Launch Orchestrator LLD Task Types] way the approvals they want as an onboarding step.
​
Additionally we plan to implement Approval Engine initially as a library (potentially as a service see more [Quip doc OwzLAgH69336: Launch Acceleration tasks as a Service WIP]) to create and manage the approvals life cycle in the launch orchestrator and the approval tasks.
​
Approval Engine will be a wrapper of Amazon Approvals [internal link removed: approvals] tool that will know how to attach approval requests to task executions from Launch Orchestrator. We chose to utilize Amazon Approvals due to its extensive array of features that facilitate auditing approval actions, we are going to consume the APIs it offers . It also supports POSIX and ANT groups, making it easy to request approvals from external teams.
​
[image: no caption]## Functional Requirements
* The Approval Task must allow to create approval requests at any point of an onboarding
* The Approval Task must allow to listen to events from Amazon approvals and update Approval Task status accordingly
* The Approval Task must allow to create standalone approval requests from already defined templates
* The Approval T[💬](#comment-2)ask must allow to inject business inputs into approval templates
* The approval Task must notify launch orchestrator when a task is complete (Approved/Rejected)
## Scope
This design covers the implementation of Approval Tasks for standalone approvals using Approval Engine (blue components) within the Launch Orchestrator framework. Its purpose is to facilitate the creation and management of standalone approval requests throughout the onboarding process. The Swayam team will construct the Launch Orchestrator components (depicted in green) and furnish us with the foundational components to integrate the Approval Task handler as part of the onboarding workflow.
​
[image: no caption]​
​
#### Library vs Service
The only consumer of Approval Engine APIs so far is the launch orchestrator, more specifically the approval tasks [Quip doc JzDBAlg9j9Ih: Launch Workflow Orchestration Framework LLD], the reason for having AE as a library is that we don't see a short term consumer of AE API that is outside of the DA infrastructure. For simplicity of 2024 deliverables we can develop AE as a library with the option in the future to expose its API to other systems through a Coral service or any network based protocol. Building AE as a library will help us establish the core interfaces and core logic minimizing the amount of work needed for the consumers of the library in 2024.
​
|Library|​|​|Service|​|
|---|---|---|---|---|
|Pros|Cons|​|Pros|Cons|
|No need to use network based calls to the API|Consumers of the library scoped only to systems inside DA infrastructure (Swayam, Launch Orchestrator .i.e)|​|Available to any system outside of lDA infrastructure|Need to invest more resources to externalize API as consumable endpoints (API gateway, Coral lambda activities, etc)|
|No need to invest in authentication or authorization of the APIs|​|​|​|Need to invest in authentication and authorization of the APIs|
|No need to register AWS accounts in Amazon Approvals (takes around 2 weeks to get the accounts registered)|​|​|​|Need to register AWS accounts, we need to consider the two weeks it takes to have the new accounts onbaorded in Amazon Approvals|

## Sequence Diagrams
We have identified [💬](#comment-4)two use cases for an approval task in Launch Orchestrator: 1) Standalone Approvals and 2\) [💬](#comment-5)Dynamic Approvals.
​
**Standalone approval** is a single-step, basic approval task whose definition is templatized with fixed set of (approvers, due date, etc) with ability to approve content based on business use-case. To illustrate, a standalone approval could involve requesting approval for a document, seeking approval for a configuration generated from an external system or simply asking for approval to deploy code changes from one stage to another.
​
​
[image: no caption]source [internal link removed: plantuml.corp]
​
​
​
Yellow: [💬](#comment-6)components in the scope of this design
* Task handler gets the client inputs in the console using the passed onboardingId
* For Standalone approvals it gets the approvers list or template id from the task details and creates request input
* For the case of compliance approvals the adapter queries compliance definitions registry to get the list of dynamic approvers and dependencies (compliance definitions are maintained by BSTs)
 * Task handler parses each compliance definition in approval requests input similar to the approach used in the POC [package DigitalProductComplianceManagementService, file src/main/java/com/amazon/digitalproductcompliancemanagementservice/adapter/ApprovalAdapter.java L51].
* Task handler invokes createApprovals [Quip doc tzS6A2FardeZ: Approval Task for Launch Orchestrator LLD WIP] operation in amazon approvals
### Approvers Action event (Event handler)
Amazon Approvals UI offers a range of actions for approvers (refer to the table below). However, for our specific use cases, we are exclusively concerned with `APPROVE` or `REJECT` events. [💬](#comment-7)Any other event will be interpreted as a rejection and will result in marking the approval request as rejected. It's worth noting that this behavior might be subject to change if we identify opportunities to support additional approver actions in the future.
|Approvers actions|Supported by Appproval Engine|fallback|
|---|---|---|
|1. APPROVE|Yes|​|
|1. APPROVE\_WITH\_CONDITION|No|`REJECT`|
|1. RECOMMEND\_FOR\_APPROVAL|No|`REJECT`|
|1. RECOMMEND\_FOR\_REJECTION|No|`REJECT`|
|1. REJECT|Yes|​|
|1. REASSIGN|No|`REJECT`|
|1. ON\_HOLD\_APPROVAL|No|`REJECT`|
|1. RESUME\_APPROVAL|No|`REJECT`|
|1. REVERT\_APPROVAL\_DECISION|No|`REJECT`|
|1. RESTART\_APPROVAL|No|`REJECT`|

​
PERFORM_APPROVER_ACTION [wiki: AmazonApprovals / Onboarding / Notifications] is the event Amazon approvals publishes when an approver takes action on the approval request. AE subscribes to these events via the SNS topic and reacts following this logic:
* If the approver sub-action is APPROVED, the event listener on the AE updates the approver's status in ApprovalsDB. If the approval request is complete (all approvers have been approved), then the approval request status is set to APPROVED. Following this, the AE checks for the next approval requests that can now be sent for approval on the next dependency level of the approval graph.
* If the approver subaction is anything else then AE will consider it a rejection and then check the rejection reason to decide the final approval request status.
 * If the rejection reason is not empty AE sets the approval task status to REJECT_WITH_ACTION
 * If the rejection reason contains the keywords NO_ACTION or the rejection reason is empty, then AE sets the approval task to REJECT_WITH_NO_ACTION
​
[image: no caption]Source [internal link removed: plantuml.corp]
### Notify Launch Orchestrator when task is complete
​
Approval Engine event listener will invoke callback listener [Quip doc cY88Akqd5x2p: Launch Orchestrator LLD Task Types] whenever a task status changes to `APPROVED`, `REJECT\_WITH\_ACTION` or `REJECT\_WITH\_NO\_ACTION` then the callback listener will [💬](#comment-8)fetch the task token and resume the execution with the passed task output.
[image: no caption]Source [internal link removed: plantuml.corp]
### Template renderer module
The task handler will support the rendering of approval templates. [💬](#comment-10)This functionality allows BST define approval templates containing placeholders. During runtime, the task handler can replace these placeholders with business input data, facilitating the injection of relevant information. Also we will use templates to share outputs from other tasks in the onboarding with the approval task.
[image: no caption]Source [internal link removed: plantuml.corp]
* Get template from Amazon Approvals using GetTemplate [package DaenerysJavaClient, file src/com/amazonaws/approvals/request/GetSimulatedTemplateRequest.java L16] API from approvals
* Replace placeholders
* Build AE input
* Invoke amazon approvals to create approval for taskExecutionID
### Idempotence Check for error handling
As part of error handling, the Launch Orchestrator may invoke task lambdas more than once in the event of failure due to an unexpected reason. To prevent the creation of approvals for the same [💬](#comment-11)`taskExecutionId` more than once, an idempotence check is necessary. The check can be performed using the `ApprovalsDB` table. If the `taskExecutionId` is already present in the table, it indicates that the task has been executed.
​
[image: no caption]source [internal link removed: plantuml.corp]
​
​
### ​
## Data Model
​
​
[image: no caption]Based on the Launch Orchestrator framework [Quip doc 3HwnA0y5rvSb: Launch Orchestrator LLD Data Schemas], an onboarding is composed of multiple versions, which is composed of multiple tasks, which at the same time are composed of multiple task executions, this is an evident hierarchal [AWS docs: bp-sort-keys] relationship structure. An Approval Task model lives inside this hierarchy as a new task type, its single purpose is to group a set of approval requests that needs to be approved or rejected for the completion or rejection of the task. Each approval request can have dependencies on another approvals requests to be approved first.
​
​
**Structure of an Standalone Approval Task**
* **Approvals**: List of approval request to complete a task
* **Status**: Overall status of the task
 * PENDING
 * APPROVED
 * REJECTED_WITHOUT_ACTION
 * REJECTED_WITH_ACTION
**Structure of an Approval Request**
* **Approvers**: List of approvers for the request
* **Content**: Elements to approve, some content types supported are:
 * Map of attributes with primitive types (integer, string, boolean, etc)
 * Documents mostly stored externally in S3 buckets
* **Amazon****Approval**: Approval Id from amazon approvals
* **Status**: Current status of the approval request (APPROVED, PENDING, REJECTED) more details on the next sections.
​
​
​
### Data model for ApprovalsDB
ApprovalsDB is the database in which Approval Task handler will save and maintain approval task details. We present two proposals to model the data, one table design and one object design.
​
### [💬](#comment-12)One table design \(recommended\)
|Pros|Cons|
|---|---|
|Cost effective, optimize throughput potentialy reducing costs. For example if we want to query the approval overall status we can query only approval task header record.|Complex queries if the table complexity increases|
|Avoid hot partitions, using SK to query rows on demand will reduce the risk of having hot partitions|Data duplication in the sort key, we will need to replicate some data in the SK to maintain the one table structure|
|Scalability, we can extend approvalsDB table with more objects or relations in the future if we need it (like versioning)|Table scans are impacted due to increasing the number of rows of the table. We need to design the access pattern in a way to prevent using scan operations|
|No need of GSI as we can queyr all the hierarchy structure using the PK and SK|We need to pass down all the hierarchical structure in the parameters for read and write operation|
|​|​|

**ApprovalsDB schema**

```
{  
  onboardingId: String  // PK   
  sortKey: String // SK  
    
  //shared columns  
  status: StatusCode // overall status for each record level  
    
  // columns for approval task model  
  approvalType: ApprovalType // STANDALONE or COMPLIANCE  
    
  // columns for approval task execution model  
  latest: boolean // flag to know which is the latest task execution  
    
  // columns for approval requests model  
  content: Map // content to be approved used in the future for versioning  
  slaInDays: Number  
  templateId: String  
  referenceId: String // External Id saved in Amazon approvals, will be used to identify the events we received from SNS topic  
  
  approvers: { // Map Key approver id in amazon tools  
        <ApproverId>: {  
          displayName: string  
          status: String // APPROVED, PENDING, REJECTED  
        }  
  }  
    
}
```
​
**Partition key structure sample**
PK: 8d2a5efc
SK: VERSION#1#TASKID#cfbf#TASKEXEID#4f33#APPROVALRQ#456232
​
8d2a5efc: Onboarding id
**VERSION**#1 : version of the onboarding
**TASKID**#cfbf : task id
**TASKEXEID**#4f33 : task execution id
**APPROVALRQ**#456232 : approval request id from Amazon approvals
​
​
​
​
[image: no caption]double-click to zoom-in
#### Access patterns
|Access pattern|Operation|Accessed By|Query|Access type|
|---|---|---|---|---|
|Query all task executions for an onboarding version|getTask(onboardingId, version)|onboardingId|PK=onboardingId SK=version|Read|
|Query all approval requests for a task execution|getApprovalRequestsByTask(onboardingId, version, taskId, taskExecutionId)|onboardingId  
version  
 taskId  
taskExecutionId|PK=onboardingId SK=version#taskId#taskExecutionId|Read|
|Create an approval request|createApprovalRequest(onboardingId, version, taskId, taskExecutionId)|onboardingId  
version  
 taskId  
taskExecutionId|PK=onboardingId SK=version#taskId#taskExecutionId|Write|
|Update task execution status|updateTaskStatus(onboardingId, taskId, taskExecutionId)|onboardingId  
version  
taskId  
taskExecutionId|PK=onboardingId SK=version#taskId#taskExecutionId|Write|
|Update approval request status|updateApprovalRequestStatus(onboardingId, taskId, taskExecutionId, approvalRequestId, status)|onboardingId  
version  
taskId  
taskExecutionId  
approvalRequestId|PK=onboardingId SK=version#taskId#taskExecutionId#approvalRequestId|Write|
|Update approver status|updateApproverStatus(onboardingId, taskId, taskExecutionId, approvalRequestId, approvedId, status)|onboardingId  
version  
taskId  
taskExecutionId  
approvalRequestId  
approverRequestId|PK=onboardingId SK=version#taskId#taskExecutionId#approvalRequestId#approverID|write|

### One object design
One object design will keep [💬](#comment-14)all the data inside the same dynamodb row.
|Pros|Cons|
|---|---|
|Simple query structure, only query by PK and get all the data|Throughput increase, we need to load all the data for any operation on the approvals data|
|With nested data, related information is physically stored together within the same item,|Nested maps or lists to keep all the data organized increasing the complexity of the data structure|
|​|Prevents from having secondary indexes on attributes that are nested in the maps or lists objects|
|​|Not recommended for atomic transactions due to potential race conditions|
```
{  
  onboadingId: String  // PK   
  SK: String // Version#taskId#taskExecutionID  
  approvalType: ApprovalType // STANDALONE or COMPLIANCE  
  overallApprovalStatus: StatusCode // APPROVED, PENDING, REJECTED_WITH_NO_ACTION or REJECTED_WITH_ACTION  
  approvalRequests: { //Map key Approval id in amazon approvals for the approval created for the onboarding  
    <ApprovalId>: {  
      dependencies: [string] // in case of compliance approvals, empty for STANDALONE          
      status: string // status of the approval request in Amazon approvals  
      content: Map // content to be approved   
      approvers: { // Map Key approver id in amazon tools  
        <ApproverId>: {  
          displayName: string  
          status: String // APPROVED, PENDING, REJECTED  
        }  
      }  
      // ... aditional parameters needed for the approval request  
    }  
  }  
}
```
​
#### Access patterns
|Access pattern|Operation|Accessed By|Query|Access type|
|---|---|---|---|---|
|Query all task executions for an onboarding version|getTasks(onboardingId, version)|onboardingId, version|PK=onboardingId SK=version|Read|
|Create an approval request|createApprovalRequest(onboardingId, version , taskId, taskExecutionId)|onboardingId  
version  
taskId  
taskExecutionId|PK=onboardingId SK=version#taskId#taskExecutionId|Write|
|Query all approval requests for a task|getApprovalTask(onboardingId, version , taskId, taskExecutionId)|onboardingId  
version  
taskId  
taskExecutionId|PK=onboardingId SK=version#taskId#taskExecutionId|Read|
|Update task status|updateTaskStatus(onboardingId, version, taskId, taskExecutionId)|onboardingId  
version  
taskId  
taskExecutionId|PK=onboardingId SK=version#taskId#taskExecutionId|Write|
|Update approval request status|updateApprovalRequestStatus(onboardingId, version, taskId, taskExecutionId, status)|onboardingId  
version  
taskId  
taskExecutionId|PK=onboardingId SK=version#taskId#taskExecutionId|Write|
|Update approver status|updateApproverStatus(onboardingId, version, taskId, taskExecutionId, status)|onboardingId  
version  
taskId  
taskExecutionId|PK=onboardingId SK=version#taskId#taskExecutionId|write|

##  APIs
###  Approval Engine: CreateApprovals 
The Approval Engine will serve as the entry point for creating and managing approval requests in Launch Orchestrator. The initial operation we have specified is `CreateApprovals` for generating approval requests associated with a `taskExecutionId`. This API will form an integral part of the core APIs within the Approval Engine and will be utilized internally by the Approval Task handler.
`CreateApprovals` receives the task execution ID to which approval requests should be linked. It scans the request, identifies the root nodes (those without dependencies), and then invokes Amazon Approvals to create the approval requests. All newly created approvals are initially set to a 'PENDING' status, indicating that they are awaiting approval. Subsequently, they are attached and saved with the respective task execution id.”
​
Approval requests status supported in `ApprovalsDB`
​
**PENDING**: Sent for approvals and waiting for response
**APPROVED**: Approval request is approved by all the approvers
**REJECTED**: At least one approval request rejected the decision
​
**Input schema:**
|CreateApprovalsInput|Type|Comment|
|---|---|---|
|onboardingId|String|​|
|taskExecutionId|String|Unique key to identify to where to add the approval requests|
|taskId|String|task id from taskDefinitionRegitry|
|versionId|String|​|
|approvalRequests|List<ApprovalRequest>|Approval requests to create|
|​|​|​|
|ApprovalRequest|​|Comment|
|name|String (unique by graph)|This name should be unique to identify the approval request and the dependencies, could be `onboardingId + taskId + complianceDecisionId  
`|
|description|String|Approval request description in format HTML or plain text|
|approvers|List<Approver>|​|
|templateId|String (optional)|template id in Amazon Approvals, if templateId is not null then the list of approvers is ignored.|
|content|Content|More details below|
|metadata|JSON | String|allows clients to attach metadata to the approval request|
|ReferenceId|String|This field can be used to pass external ids and save it in amazon approvals.  
We will use it in the Listener events to identify which task to update|
|Approver|​|Comment|
|type|String|Team or User|
|id|String|Team name or amazon user|
|sla|String|Sla for the approval|

**Output schema:**
|CreateApprovalsOutput|Type|Comment|
|---|---|---|
|taskExecutionId|string|passed taskExecutionId|
|state|string|state of the task|
|approvalIds|List<strings>|Ids of the new approval requests|

**Exceptions**
|​|Type|Comment|
|---|---|---|
|InvalidInputException|Exception|Exception thrown when the input values are invalid, like missing templateId or ApprovalRequests|
|InvalidUserException|Exception|Approver employeeId or team name is not valid (Still need to dive deep on how to do this)|
|CircularDependencyException|Exception|Thrown when the approval requests dependencies create a circular dependency between new or existing approval requests inside the launch|

​
​
**Request flow diagram:**
​
In this sequence diagram we highlight in blue how CreateApprovals API is used in Approval Task lambda handler to create approval requests .
[image: no caption]​
​
Source [internal link removed: plantuml.corp]
* Approval Tasks handler parses the lambda input into CreateApprovalsInput object
* Build reference Id [Quip doc tzS6A2FardeZ: Approval Task for Launch Orchestrator LLD WIP] to identify task id when receiving approval events
* Invoke CreateApprovals API internally to create approval request using Amazon Approvals tool in STARTED status for each root node
* Approval Task saves the task id with the list of approval ids obtained from Amazon Approvals in `ApprovalsDB`
* Return list of new approval ids and that task status (PENDING) to the executor
​
**Dynamic approvals** encompass one or more approval requests generated dynamically based on input data. Unlike standalone approvals, dynamic approvals lack a predefined structure, utilizing a black box in the middle that takes input and generates a set of approval requests as output. Additionally, dynamic approvals support dependencies between approval requests, which is not a native feature in Amazon Approvals. Dynamic Approvals logic will be designed to be extensible and allow different implementations to generate dynamic approvals from any plugin task handler, for 2024 scope we will implement dynamic approvals for compliance plugin and tax engine plugin.
​
[image: no caption]Source [internal link removed: plantuml.corp]
​
**Content Type**
​
`CreateAppprovalInput` object has a property called content, which represents the content that needs to be reviewed. This field is optional initially and has a potential use for the edit feature in launch orchestrator. Approval task will support two types of content types, `AttributesMap` or `Document` open to extend more types.
* AttributesMap: represents a map of primitive attributes, we borrow the concept and implementation from DCCS data model  [package DigitalConfigurationManagementModel, file src/com/amazon/digital/control/configuration/model/ConfigureFeaturesPluginRequest.java L30]
* Documents: represents a document stored externally, initially we will only support files stored in S3 buckets (nice to have, not a priority in 2024)
​
### GetApprovals
Operation to query approval requests by taskExecutionId.
​
This operation will be used initially in the Approval Task handler lambda and the Event Listener lambda. Approval Task handler will query the approvals for a taskExecutionId to handle idempotence and Event Listener Lambda will query the approval tasks to check and update the overall approval task status.
​
**[💬](#comment-15)Input schema:**
|GetApprovalsInput|Type|Comment|
|---|---|---|
|onboardingId|String|​|
|version|String|​|
|taskId|String|task id from taskDefinitionRegitry|
|taskExecutionId|String|task execution id|

**Output schema:**
|Name|Type|Comment|
|---|---|---|
|approvalRequests|List<ApprovalRequestsOuput>|List of all approval requests included in an approval path|
|​|​|​|
|ApprovalRequestOutput|​|Comment|
|name|String|​|
|status|Enum|APPROVED | PENDING | REJECTED|
|amazonApprovalId|String|Internal id in Amazon approvals tool|
|approvers|List<ApproverOutput>|​|
|creationDate|Date|Date when the request was created|
|graphId|string|unique identifier|
|sla|String|​|
|content|Content|​|
|metadata|JSON | String|Metadata attached a to the approval request|
|ApproverOutput|​|​|
|type|String|Team or User|
|id|String|Team name or amazon user|
|sla|String|Sla for the approval|
|isDue|boolean|​|
|status|String|APPROVED | PENDING | REJECTED|

**[💬](#comment-16)Design decision **
​
As part of the requirements in Digital Central, we need a page to render all the approval requests created during an onboarding. We can use `GetApprovals` API to do this, but the integration between DigitalCentral an Approval task can happen in multiple ways, I list the options bellow to discuss the available alternatives
​
​
**Option 1:**** API Gateway + Launch Orchestrator  \(Recommended\)  
**
Add API Gateway inside the launch orchestrator infra to consume `GetApprovals` API from Approval engine library and return a response to external clients like Digital Central
|Pros|Cons|
|---|---|
|Launch Orchestrator will be the single point of communication between digital Central and Launch Orchestrator|We need to handler CORS and security configurations to allow Digital Central consume API Gateway endpoints|
|Approval task API sare not exposed to externally|​|
|Implement a backend service model extensible inside Launch Orchestrator|​|

**Option 2: Use ApprovalsDB table and expose getApprovals ****API from Launch Orchestrator **
Reuse getApprovaslStatus from Swayam
|Pros|Cons|
|---|---|
|Reuse existing GetApprovalsStatus API from Swayam|Mixing responsabilities, **getApprovalStatus [Quip doc JzDBAlg9j9Ih: Launch Workflow Orchestration Framework LLD]**is designed to present the approval task status in Swayam|
|No need to add new API Gateway endpoints|High risk to break current implementation in Swayam, the approvals model changed significantly|
|​|​|

​
​
​
## Infrastructure
### Resources distribution
​
The infrastructure for Approval Task and Approval Engine will live inside DA AWS account, any external plugin handlers like Compliance Plugin or Tax plugin handler will live in DSCT pipeline infrastructure.
[image: no caption]### Packages structure
Packages and infrastructure for Launch Orchestrator [Quip doc 4NB5A2Q5cLIN]
​
## Open Questions
* We don’t have clarity on the edit feature from launch orchestrator, we are waiting for DA team to complete the designs and measure how that impacts our current design
* Idempotence on edits is not clear yet, an early proposal is presented on Appendix B
* [💬](#comment-17)[💬](#comment-18)When a task execution fails unexpectedly is the task executor creating a new task execution Id or is it retrying with the same task execution Id? [Quip doc TPf9EAZE60S]Aditi Shukla [Quip doc TPf9EAZE60S]
* [💬](#comment-19)Should we include version column as part of the sort key of ApprovalsDB table?[Quip doc TPf9EAZE60S]Aditi Shukla [Quip doc TPf9EAZE60S]
* [💬](#comment-20)[💬](#comment-21)Confirm if we can invoke CallbackListener from ApprovalEngine listener to resume launch orchestrator tasks [Quip doc TPf9EAZE60S]Aditi Shukla [Quip doc TPf9EAZE60S][Quip doc KMd9EAYFiL0]Nitish Sekar [Quip doc KMd9EAYFiL0]
* Integration contracts of CallbackListener is not clear yet, we need to wait for Swayam LLDs for close this gap
* We need to clarify with Swayam team early dummy integration points and dates (dummy integrations)
## Risks
* We depend on Launch Orchestrator designs.
* Launch orchestrator designs are still in review process which any major change in the framework can impact our design.
* Launch orchestrator edit feature design is in draft stage.
## [💬](#comment-22)Testing & Launch
* Unit tests for all the code
* Integration tests for Event Listener lambda
* Integration tests for Approval Task handler lambda
* ORR for approvals in Launch Orchestrator
**Manual Testing matrix**
As part of the launch we will have a manual testing matrix to guarantee the base use cases correctness
|Test Id|Test scenario|Test case description|Test steps|Expected outcome|
|---|---|---|---|---|
|1|Standalone approvals|We should be able to register a standalone approval task in launch orchestrator and create the approvals when the task is executed|1. Register an approval task of type STANDALONE_APPROVAL in the workflow registry and workflow state machine  
2. Include a list of static approvers  
3. Invoke launch orchestrator state machine manually|1. Approval request with the list of approvers is created  
2. Starttimestamp is logged correctly for the approval task|
|2|Complete standalone approval task (Approved)|We should be able to complete an standalone approval task when the approval request is approved|1. Register an approval task of type STANDALONE_APPROVAL in the workflow registry and workflow state machine  
2. Include a list of static approvers  
3. Invoke launch orchestrator state machine manually  
4. Approve the approval request using Amazon Approvals tool|1. Approval request with the list of approvers is created  
2. Start timestamp is logged correctly for the approval task  
3. End timestamp is logges correct for the approval task  
4. Approval task is marked as complete in `ApprovalsDB`  
5. Approval task overallstatus is APPROVED|
|3|Complete standalone approval task (Rejected)|We should be able to complete an standalone approval task when the approval request is rejected|1. Register an approval task of type STANDALONE_APPROVAL in the workflow registry and workflow state machine  
2. Include a list of static approvers  
3. Invoke launch orchestrator state machine manually  
4. Reject the approval request using Amazon Approvals tool|1. Approval request with the list of approvers is created  
2. Start timestamp is logged correctly for the approval task  
3. End timestamp is logges correct for the approval task  
4. Approval task is marked as complete in `ApprovalsDB`  
5. Approval task overallstatus is REJECTED_WITHOUT_ACTION|
|9|Standalone approval with templates|Create an standalone approval with a custom template id with placeholders|1. Register an approval task of type STANDALONE_APPROVAL in the workflow registry and workflow state machine  
2. Regisert a list of static approvers and a custom approval template with placeholders in the summary section  
3. Invoke launch orchestrator state machine manually|1. Approval request with the list of approvers is created  
2. Approval request is created using the custom template id  
3. Validate all the placeholders in the template are replaces with business inputs values  
4. Start timestamp is logged correctly for the approval task|

​
## Backlog
||A|B|C|D|E|F|G|
|---|---|---|---|---|---|---|---|
|1|**No**|Task|​|​|Dependency|Task estimates (in weeks)|**Notes**|
|2|1|Approval Task|​|​|​|​|​|
|3|2|​|Approval Task Core API|Create infrastructure, packages and tables to save Approval task entities|DA team|1|​|
|4|3|​|​|[Repository] ApprovalsDB DAO (createApprovals, getApprovals, updateApprovalTask, updateApprovalRequest)|​|2|​|
|5|4|​|​|[Logic] approval request graph operations (findRoots, calculateDependencies)|​|2|​|
|6|5|​|​|[Service] CreateApprovals API implementation|​|2|​|
|7|​|​|​|[Service] GetApprovals API implementation|​|​|​|
|8|6|​|Approval Task Event Listener|[Infra] SNS event listener infrastructure|​|2|​|
|9|7|​|​|[Logic] Event listener handler main implementation|​|2|​|
|10|8|​|​|[Tests] Event listener integration tests|​|1|​|
|11|9|​|​|[Logic] Notify launch orchestrator when task is complete or rejected|​|2|​|
|12|​|​|​|Total|​|​|​|
|13|7|Task handler|​|​|​|​|​|
|14|​|​|​|[Repository] Read business inputs (getBusinessInputs operation)|DA team|​|​|
|15|8|​|Approval Task for Launch Orchestrator|[infra] Create infrastructure and packages for approval task handler (lambda)|​|1|​|
|16|9|​|​|[Logic] Implement handler: parse compliance definitions into amazon approvals inputs using business inputs|​|2|​|
|17|10|​|​|[Logic] Implement handler: Standalone approvals and build approval description with business inputs|​|2|​|
|18|​|​|​|[Tests] Task handler integration tests|​|2|​|
|19|11|​|Template renderer|[Logic] Add tags and viewers to approval requests to allow PL search approvals|​|1|​|
|20|​|​|​|[Logic] Inject variables in predefined approval request templates|​|2|​|
|21|​|​|​|​|​|​|​|
|22|​|Integration with orchestrator|​|​|​|​|​|
|23|40|​|Integration with orchestrator|[Config] Register approval task handler in launch orchestrator|​|1|​|
|24|​|​|​|​|​|​|​|

## Sign off
||A|B|C|
|---|---|---|---|
|1|Approver|Date|Comments|
|2|Shrikant Nigam [Quip doc HGH9EAEWd4K]|3/6/2024|no major comments|
|3|Prashant Brahme [Quip doc FII9EAApHAh]|​|​|
|4|Bhubaneswar Bisi [Quip doc TVM9EAR4Myz]|3/11/2024|​|
|5|Aditi Shukla [Quip doc TPf9EAZE60S]|3/6/2024|​|
|6|[Quip doc KMd9EAYFiL0]Nitish Sekar [Quip doc KMd9EAYFiL0]|3/7/2024|no major callouts|
|7|[Quip doc YGJ9EAowNve]Cruz Rene Hermosillo Godoy [Quip doc YGJ9EAowNve]|3/11/2024|no major callouts|

​
## APPENDIX
### [💬](#comment-23)Appendix A: ReferenceID field
The reference [package DaenerysActionServiceLambdaModel, file model/models/ApprovalNotification.xml L22] field is an open field in Amazon Approval requests that we can use to save any value. We plan to use this field to save a reference to the task execution id in our database so we can identify the task that needs to be updated when receiving approval events. [wiki: AmazonApprovals / Onboarding / Notifications]
​
ReferenceId sample: #ONBOARDINGID#456789865#TASKEXECUTIONID#53eb1e28#APPROVALRQ#265cb27c
​
### Appendix B
[💬](#comment-24)**The diff checker module**
​
l
`Content` interface has a set of methods to allow Approval Task handler determine when a data input has changed, each implementation of the Data interface should implement the equals and diff methods. For example in the case of `AttributesMap` any change on the attributes value is considered not equal, in the case of S3 files we compare hash values.

```
  
enum ContentType {  
   AttributesMap,  
   Document  
}  
  
interface Content {  
    //Determine if two data objecst are equal or not  
    equals(Data o) boolean;  
    //Provide the diffs between two data objects  
    diff(Data o) Object;  
}  
  
class AttributesData extends data{  
    Map<String, Variable> data; // Borrowed from DCCSCommon  
      
    equals(AttributesData o) boolean //compare attributes values   
}  
  
class S3DocumentData extends Data{  
    String s3Location;  
      
    equals(S3DocumentData o) boolean //compare document hash values  
}
```
​
### Approval task handler Sub-task types
​
Task handler for approval task will act as a **facade** to **parse** launch orchestrator inputs into approval engine inputs to create approval paths [Quip doc tzS6A2FardeZ: Approval Engine LLD]. Approval task handler will implement the Main orchestrator [Quip doc XVUaA1gibdMq: Launch Workflow Orchestration Framework] task handler contract (Not defined yet).
​
​
Adapter
[image: no caption]Source [internal link removed: plantuml.corp]
​
* Task handler calls `CreateApprovalGraphAdapter` to parse the inputs into approval engine request inputs. Based on the approval sub type task, the adapter uses `StandaloneAdapter` or `ComplianceAdapter`.
* For Standalone approvals it gets the approvers list or template id from the task details and creates approval engine input
* For the case of compliance approvals the adapter queries compliance definitions registry to get the list of dynamic approvers and use clients input to create `CreateApprovalGraph` input, similar to the approach used in the POC [package DigitalProductComplianceManagementService, file src/main/java/com/amazon/digitalproductcompliancemanagementservice/adapter/ApprovalAdapter.java L51].
* Task handler invokes CreateApprovalGraph [Quip doc tzS6A2FardeZ: Approval Engine LLD WIP] operation in ApprovalEngine
​
​


## Comments

### Comment Thread 1 {#comment-1}

> reviewed

Yogesh Ingale: reviewed*
👍 1

### Comment Thread 2 {#comment-2}

> ask must allow

Cruz Rene Hermosillo Godoy: nit: I think you meant "...Task must allow..."
👍 1

### Comment Thread 3 {#comment-3}

> 

Felipe Diaz: Ups, will fix it

It should be task executor

Cruz Rene Hermosillo Godoy: Is this going to be the standard name? I have seen this component being called Business Variables, Workflow Data Store, Client Inputs. Just out of curiosity, we will benefit in our document to have this component called the same :D

Felipe Diaz: Good point, we should standardise this. I think Prashant always call it Business Inputs, what about using that name in all docs? https://quip.com/TPf9EAZE60S

Alex Perez: 9 does not look correct, I guess you actually save after step 5?

Felipe Diaz: Good catch, yep this is out of order it should after 5

Aditi Shukla: Sure, let's align on this

### Comment Thread 4 {#comment-4}

> two

Cindy Zhang: One use case? Also, this approval task is generic, applicable to other acquisition channels too, why it is so specific for standalone subs here?

Felipe Diaz: Good point, I can rephrase this part and make it clear that the approval task is generic to any acquisition channel. Maybe Standalone approval creates confusion, but it means this is the "standard" approval not specific to any business logic
👍 1

Cindy Zhang: If I recall correctly, we started with standalone for the design, however evolved it to be generic, I'd suggest to reflect that throughout the doc. Regardless, we are implementing it as part of the framework, serving all channels.

Felipe Diaz: Sure, will modify this section and the solution paragraph to make this clear

### Comment Thread 5 {#comment-5}

> Dynamic Approvals.

Cruz Rene Hermosillo Godoy: I think this is no longer valid
👍 1

Felipe Diaz: Good catch removing

### Comment Thread 6 {#comment-6}

> components in the scope of this design

Cruz Rene Hermosillo Godoy: I see ApprovalDB component as Yellow but I don't think we have to do anything else other than save the approvals, shouldn't this be orange ?

Felipe Diaz: We will own the schema implementation of ApprovalsDB and the DAO/Repository classes that access and manipulate the data
👍 1

### Comment Thread 7 {#comment-7}

> Any other event will be interpreted as a rejection

Phyllis Jin: Curious why we are not treating some types as pending for example: RECOMMEND_FOR_APPROVAL, or REASSIGN

Felipe Diaz: Ummm this is a good point, we want to keep the door open to only APPROVE and REJECT, the Business support teams are the owners of the approvals, they should the only ones able to approve or reject. Open the possibility to the other response types will make the workflow more complex and we may not reach what we want that is reduce the onboarding time

Kevin Harwood: how did the business assess this requirement? it seems very restrictive and I'd expect the BRD to clarify. I'm sure we'll want to support a Reassign task for example.

similar to other states such as restart approval

### Comment Thread 8 {#comment-8}

> fetch the task token

Cruz Rene Hermosillo Godoy: taskToken comes from the orchestator as part of the context, if the event listener is async call, will you be storing this token in approvalDB as a parameter?

Felipe Diaz: Yes, I should be able to save it, so you suggest we should also pass the task token to the callbackListener and not wait to it to query the 

DB?

I think it will have the same effect if I save it because ApprovalEngine or CallbackListener will have to query one table to get the token

I prefer to CallbackListener to do it

Cruz Rene Hermosillo Godoy: no, my point is only that we need to store the tokenID somewhere, callback Listener needs it to send it back to LA in order to continue with the execution and that task token is only available on the taskHandler lambda as part of the context.

Felipe Diaz: I see, let me confirm with them. For SIMS, Ui and approval tasks what I see in their sequence diagram CallbackListener fetches the token. https://quip.com/cY88Akqd5x2p#temp:C:EDZae161c9d93024c979964b2225 Let me confirm if for plugin executions it will be different

### Comment Thread 9 {#comment-9}

> 

Nitish Sekar: Clarification: The callback listener wouldn't call the executor. It should make a SendTaskSuccess or SendTaskFailure request to the Step Function, with the task token.

Felipe Diaz: I see, will update the diagrams to follow this approach

Cruz Rene Hermosillo Godoy: this element has no interaction, should it be here?

Felipe Diaz: good catch, it should return the task token to the callback listener, updating

Cruz Rene Hermosillo Godoy: 👍yes this is what I was referring, having it stored somewhere

### Comment Thread 10 {#comment-10}

> This functionality allows BST define approval templates containing placeholders

Deepika Balam: Consider rephrasing, as users sounds very generic.

Felipe Diaz: Right, will change it to Business Support Teams

### Comment Thread 11 {#comment-11}

> taskExecutionId

Felipe Diaz: Aditi confirmed that during retires it will be the same, for the case of edits and redrive it may be different. I will need to extend the analysis on those scenarios in another doc once we have more information about the edits

### Comment Thread 12 {#comment-12}

> One table design (recommended)

Felipe Diaz: I changed the way to present the schema and added NoSql diagram

### Comment Thread 13 {#comment-13}

> 

Shrikant Nigam: can we evaluate adding approverInfo as a column to the approvalRequest ? instead of having a separate row for each approver.

the reason being we are duplicating a lot of data in PK

Felipe Diaz: Yeah we can do that

But the reason to having them in a single row is to make updates easy and performant. Let's discuss this

Phyllis Jin: Do we want to store ApprovalId in TaskExecution row?

Felipe Diaz: TODO: add column

### Comment Thread 14 {#comment-14}

> all the data

Alex Perez: for the same onboardingId or ALL THE DATA?
👍 1

Shrikant Nigam: https://quip.com/dcE9EAg4x4L that is a good question

Felipe Diaz: lol I meant all the approvals task data I can change it

### Comment Thread 15 {#comment-15}

> Input schema:

Haoji Wang: I didn't see version in the API contract, how are you going to get the version you want? using a helper?

Felipe Diaz: Ummm good catch I added it recently, ot should go as an additional parameter

Haoji Wang: I'm proposing to use a helper to get the version for other tables, so for Approval table I think we don't need it in this API as well.

Felipe Diaz: Can you elaborate more how this helper works and how can we reuse it?

Haoji Wang: Check this https://quip.com/oQO5AKfVto57#temp:C:HGU2647c925f1a3407cb41c07be7 Note: this helper is getting the version number, we can change it to get the inputs from the version accordingly

Felipe Diaz: sure, will evaluate how to reuse it here

### Comment Thread 16 {#comment-16}

> Design decision

Alex Perez: Is it possible to have a default renderer for all approval requests? even for dynamic approvals?

or is there a big difference between the rendering of stand alone vs dynamic?

Felipe Diaz: Umm if by renderer you mean the template renderer, yes we will have one shared components for that. Independent of the task type.

Dynamic approvals have a big different because they change in runtime, the template also could change if the values changed in runtime

### Comment Thread 17 {#comment-17}

> When a task execution fails unexpectedly is the task executor creating a new task execution Id or is it retrying with the same task execution Id? Aditi Shukla

Nitish Sekar: Ya, retries should occur at the executor/handler level. And we'll have the same task execution ID. 

In case the task is re-executed by the orchestrator, the execution ID would be different. In this case, I don't think we would have the idempotence check, but correct me if I'm wrong.

Felipe Diaz: Correct we will only have idempotence check for same execution Id

### Comment Thread 18 {#comment-18}

> When a task execution fails unexpectedly is the task executor creating a new task execution Id or is it retrying with the same task execution Id? Aditi Shukla

Nitish Sekar: Ya, retries should occur at the executor/handler level. And we'll have the same task execution ID. 

In case the task is re-executed by the orchestrator, the execution ID would be different. In this case, I don't think we would have the idempotence check, but correct me if I'm wrong.

Felipe Diaz: Correct we will only have idempotence check for same execution Id

### Comment Thread 19 {#comment-19}

> Should we include version column as part of the sort key of ApprovalsDB table?

Haoji Wang: Yes, we should include version column as part of SK

Felipe Diaz: Yeah, I just added it before the review, take a look to the Data Model API and let me know if it looks good
👍 1

Added
👍 1

### Comment Thread 20 {#comment-20}

> Confirm if we can invoke CallbackListener from ApprovalEngine listener to resume launch orchestrator tasks Aditi Shukla Nitish Sekar

Aditi Shukla: Yes, let's do it
👍 1

### Comment Thread 21 {#comment-21}

> Confirm if we can invoke CallbackListener from ApprovalEngine listener to resume launch orchestrator tasks Aditi Shukla Nitish Sekar

Aditi Shukla: Yes, let's do it
👍 1

### Comment Thread 22 {#comment-22}

> Testing & Launch

Cruz Rene Hermosillo Godoy: Only ORR for Launch but is there any specific strategy on how will it actually be launched? perhaps deploying the handler on prod as one step and updating the Workflow template with the relevant task in Prod as second step

Felipe Diaz: Ummm yeah my plan is to deploy the handlers code first and lastly register them in the launch orchestrator as independent tasks

### Comment Thread 23 {#comment-23}

> Appendix A: ReferenceID

Felipe Diaz: added

### Comment Thread 24 {#comment-24}

> The diff checker module

Shrikant Nigam: could you provide more context about which above section this appendix item refers to? where its needed and what it solves?

Felipe Diaz: This is referenced in the open questions section


### Other Comments

> Thread 1

Felipe Diaz: Based on our discussion I updated the schema

---

> Thread 2

Felipe Diaz: added to both proposals

---

> Thread 3

Shrikant Nigam: this should be SK beginsWith version, right?

Felipe Diaz: yes

---

> Thread 4

Shrikant Nigam: how do you get the taskId?

Felipe Diaz: That's also part of the parameters, I see I added it in the accessed by column but it not in the function, I'll add it there too

---

> Thread 5

Alex Perez: I guess you need to be a special type of user to create templates. What is the workflow of creating a new template?

Felipe Diaz: the BST are the only ones able to create them, we need to explain them how to do it. WE may need to define the process for that

Cruz Rene Hermosillo Godoy: also, are the templates visible to everyone or is there an ownership restriction by bindle, team or any other access control?

<also helpful for our project>

Felipe Diaz: I am not 100% sure, I can take this as an action item

---

> Thread 6

Alex Perez: Looks like a duplicate
👍 1

---

> Thread 7

Alex Perez: have you considered any alternative?

Felipe Diaz: No :p, rephrasing

---

> Thread 8

Shrikant Nigam: not really complex, based on your access pattern table. its mostly equals and &&

Felipe Diaz: Umm I agree, I can remove it from the cons as this is not impacts a lot

---

> Thread 9

Shrikant Nigam: this does not read like a con to me

---

> Thread 10

Phyllis Jin: Curious, if the status is REJECT, should we notify clients so they may need to take actions before moving to the next step?

---

> Thread 11

Shrikant Nigam: you should also added that it increases the effort estimate and we need to maintain a new service now

Felipe Diaz: good point, adding

---

> Thread 12

Shrikant Nigam: why is this a con?

Felipe Diaz: Additional effort

I will remove it, now is duplicated with the new row added

Shrikant Nigam: authentication and authorization is via AAA which is a requirement for any service. and getting approval request is not really that much extra effort to call for a con

---

> Thread 13

Shrikant Nigam: could you elaborate what resume plugin tasks mean?

Felipe Diaz: I'll extend it, is the mechanism Launch Orch uses to know when an async task is complete, for example in case of SIMS, when a sim is complete they get an SNS notification and incoke the callback listener to resume the sim task that was awaiting to get the response

I just need to confirm with Aditit that we can invoke the Callback listener from the approval engine

---

> Thread 14

Shrikant Nigam: this is not really a pro, same would have happened in either scenario

Cruz Rene Hermosillo Godoy: isn't this going to conflict with TEB team only looking at Preview Approval requests?

---

> Thread 15

Shrikant Nigam: are you suggesting to add approval service api to compliance service?

Felipe Diaz: TODO: this is not a pro just call out this

---

> Thread 16

Cruz Rene Hermosillo Godoy: to me another con is that we are also overlapping with Approval Task purpose

Felipe Diaz: Umm yeah, but I think approval task now is only for Standalone approvals, let's discuss

---

> Thread 17

Shrikant Nigam: a public service is a service exposed outside of amazon , which has a very diff security requirement

Felipe Diaz: Oh right, I mean internal public service

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | ZahbA07dCKBT |
| Quip doc | 0Oz8Azbd3PiS |
| Quip doc | JzDBAlg9j9Ih |
| Quip doc | cY88Akqd5x2p |
| Quip doc | XVUaA1gibdMq |
| Quip doc | aFIiA8e29RJa |
| Quip doc | OwzLAgH69336 |
| Quip doc | 3HwnA0y5rvSb |
| Quip doc | 4NB5A2Q5cLIN |
| Quip doc | TPf9EAZE60S |
| Quip doc | KMd9EAYFiL0 |
| Quip doc | HGH9EAEWd4K |
| Quip doc | FII9EAApHAh |
| Quip doc | TVM9EAR4Myz |
| Quip doc | YGJ9EAowNve |
| Package | DigitalProductComplianceManagementService |
| Package | DaenerysJavaClient |
| Package | DigitalConfigurationManagementModel |
| Package | DaenerysActionServiceLambdaModel |
| Wiki page | AmazonApprovals/Onboarding/Notifications |
