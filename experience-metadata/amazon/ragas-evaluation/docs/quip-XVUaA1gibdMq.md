# Launch Workflow Orchestration Framework HLD

| Field | Value |
|---|---|
| Type | Quip document |
| ID | XVUaA1gibdMq |
| Project | RAGAS gate (linked) |
| Words | 7679 |
| Depth | 2 |
| Found from | linked from 1tafAnci9zzV, Ub69AXYIF9hK |

## Outline

- 1. [💬](#comment-1)Problem Statement
- 2. Scope
- 3. Glossary
- 4. Impact
- 5. Requirements
- 6. Proposed Framework
  - 6.1 High[💬](#comment-2) Level Design
  - 6.2 Task Invocation Strategy
  - 6.3 Types of Tasks
  - 6.4 [💬](#comment-17)Data[💬](#comment-18)Schema
  - 6.5 Task Execution
- 7. Hotly Debated Topics
  - 7.1 What technology should be used for orchestration?
- 8. Managing the launch workflow
  - 8.1 Registering a new Task Type
  - 8.2 Registering a new Task
- 9. Next Steps \(Please stop reading here\)
- 9. Appendix
  - Review Logs:
  - LA Product Launch Flow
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
  - Other Comments

## Content

​
## 1. [💬](#comment-1)Problem Statement
Currently, tasks related to compliance, non-DA onboarding, prerequisite setup, and UAT for subscription launches are inadequately captured, leading to a lack of insights and an inability to track timelines. This results in significant time and effort invested in addressing client requests, requiring coordination across multiple teams. It also conceals the true launch lifecycle journey, thus making it difficult for us to identify the long pole tasks. The focus is on addressing the gaps in the current approach, including undefined ownership, lack of SLA information, and insufficient tracking mechanisms. The proposed launch orchestrator aims to bridge these gaps by defining ownership, improving task visibility, and capturing critical metrics.
​
## 2. Scope
The scope encompasses the high level design of a launch orchestrator to orchestrate different types of tasks, define individual tasks, their ownership, and capture timeline metrics to execute them. The document uses digital subscription & launch workflow as an example to deep dive and propose the framework, however the framework can be extended to support bundles, à la carte products and other types of digital product launches.
​
## 3. Glossary
* **BRD/TRD/ARD:** Business/Tax/Accounting requirement documents.
* **DA**: Digital Acceleration
* **SLA**: Refers to the predefined and agreed-upon timeframes outlined in a Service Level Agreement (SLA). These timeframes set expectations for the completion of specific tasks, responses to inquiries, or resolution of issues between a service provider and a customer.
* **Task Owners**: The teams that are responsible for completion of the task. They will receive notifications for nearing SLA and SLA violations. Eg: FRK team is the task owner for the Accounting Onboarding task.
* **JEM**: Journal Entry Mappings involve the systematic assignment or correlation of financial transactions to their respective entries in the general ledger.
* **UAT**: User Acceptance Testing
* **IAP**: In-App Purchase refers to the ability for users to buy digital goods, services, or features within the application.
* **SOR**: Seller of Record is the legal entity or party responsible for completing a sales transaction. This entity is accountable for fulfilling the order, including invoicing, collecting payments, and ensuring compliance with local regulations.
* **LA Console**: Launch Acceleration Console
​
## 4. Impact
The launch orchestrator aims to enhance the end-to-end process of launching new digital products, extending from client engagement with DA for business requirements to the availability of eCommerce capabilities of their product in production.
Its implementation is expected to streamline the launch process, reduce calendar time, and empower clients with transparency into the state of their launch. It should also contribute to the broader goal of accelerating subscription launches and marketplace expansion, establishing a foundation for future improvements and prioritization based on ROI.
​
## 5. Requirements
Please refer this Orchestrator Requirements [Quip doc ff3cAjKlZcYa]
​
## 6. Proposed Framework
​
### 6.1 High[💬](#comment-2) Level Design
​
[image: Launch_Orch_HLD.drawio (3).png]#### Task Manager?
* [💬](#comment-3)This would be a lambda that is triggered via a DynamoDB stream monitoring the TaskStatus updates for the TaskExecutionDetails DB.
* The responsibility of this listener is to -
 * Fetch the task statuses for all tasks
 * Generate the task dependency graph
 * Skip the already visited nodes (Task Status is IN_PROGRESS)
 * Evaluate all other nodes to check if they are ready to be executed i.e the Task Statuses of their dependencies is SUCCESS
 * Execute the task node which meets the execution criteria
#### Task workflow
* This is the workflow that represents a given task in the launch workflow.
* It typically consists of the pre-processor, post-processor, the task executor and the choice step that acts on the output of the pre-processor.
#### Task Executor 
* It is responsible for executing a given task in the workflow.
* It can be synchronous or asynchronous depending on the time it would take for the task execution.
 * Compliance approvals is an asynchronous task as the task executor has to create approvals and then wait until approvals are received to move on to the next step i.e the post-processor.
 * SOR Notifications to the Tax team is a synchronous task as it only needs to email the Tax team about the SOR the business team has chosen for future planning.
* It also includes error-handling mechanisms to address failures or unexpected outcomes during task execution. This includes retries, error logging or triggering alternative paths in the workflow depending on the workflow definition.
#### [💬](#comment-4)Pre-processor & Post-processor
* Each task executor should have a corresponding pre-processor and post-processor before and after it.
* The pre-processor and post-processor are responsible for logging the [💬](#comment-5)start and end timestamps for each task execution. This will help us calculate the time taken by the task owner to complete the task.
* Apart from this the pre-processor also uses pre-defined rules (i.e. pre-conditions) or client entered real-time data to decide if the task execution needs to be skipped for a given launch. For eg: Client can choose not to perform UAT via Launch Accelerator Console and can choose to skip it by indicating it on the UI. The pre-processor acts on this data to skip the execution of the UAT task.
* These components also are responsible for updating task statuses (Not Started, In Progress, Skipped, Success, [💬](#comment-6)Failure) in the data store to display them to the clients on the Console.
* They should also be able to handle edge cases like:
 * Should skip corresponding task execution (using the task status data) if the task was already successfully closed. This can happen in case of a workflow retry. It should also not update the timeline metrics for such a scenario.
#### [💬](#comment-7)SLA Tracker
* Each task owner will define an SLA (in days) for every task they register.
* The SLA tracker continuously monitors the execution of the workflows and filters out the in-progress tasks to ensure SLA by using the pre-defined SLA value and the task start time value.
* The SLA tracker is [💬](#comment-8)periodically triggered with scheduled events using AWS EventBridge. The interval for the event can be any static value in hours.
* The tracker is used for detecting SLA violating tasks or even those nearing SLA to notify[💬](#comment-9)owners using emails.
* The SLA and timeline data will also be represented in the form of dashboards on the LA console.
​
### 6.2 Task Invocation Strategy
​
[image: New_Launch_SubWorkflow.drawio (1).png]The idea here is to create a comprehensive launch process represented as a graph, with each node denoting a specific task and the connections indicating dependencies between tasks. The Task Manager will monitor the TaskExecutionDetailsDB stream, enabling it to respond to changes in task statuses. When a task status changes, the Task Manager retrieves all task statuses associated with the launch request. It then traverses the graph, skipping nodes that have already been initiated, and identifies the tasks that are ready for execution (i.e. dependent tasks have been successfully completed). This method eliminates the need for Task/Workflow Registration Databases by storing all task definitions, such as Lambda ARNs and Execution Role ARNs, directly within the node objects.
​
For more details see here - [\[Launch Acceleration\] Launch Task Invocation Strategy][13]
#### Alternatives
A common invocation API was considered initially for workflow invocation which would be called from different UI touchpoints (eg: BRD submission, Pre-Reqs submission). But, we also would need a polling mechanism with this to check when a dependent task in some other in-progress sub-workflow is complete (eg: SOR approval task in Tax Workflow is complete and BRD is ready to be submitted in order to invoke Accounting Workflow). Considering such complexity in the dependencies and added effort to invest in a polling mechanism, leveraging DB triggers for the task status makes much more sense with no added effort.
​
​
### 6.3 Types of Tasks
We first identify the different types of tasks required in a workflow, such as backend tasks (SIM, Approvals, Sub-workflows) and User Interface based tasks. The idea is to support as many generic task types as possible such that any task owner can pick an existing task type to define their task and add their task to a workflow definition to orchestrate it.
​
Let’s first evaluate the _**Non-Blocking**__**Tasks**_that are paused until explicitly resumed using a callback mechanism and do not expect immediate responses.
​
​
**6.3.1 SIM Ticketing Task: **This is to be used for the tasks where we need to cut a SIM to a pre-defined folder and track resolution. Typically all the manual steps require SIM cuts, so this task type will help streamline them.
​
Some example use cases for SIM Ticketing Task are:
* Cutting a SIM to the FRK team to notify that the ARD and JEMs are ready to be consumed,
* Cutting a SIM to the Tax Compliance team to notify them about the SOR that is selected by the Business and their launch date for the tax team to plan ahead to support approvals.
​
[image: SIM_Creation.png]* The Task Executor fetches the task handler details like handler ARN and invokes it.
* The SIM Task Handler retrieves relevant information like the folder, SIM template and cuts a SIM
* The SIM resolution SNS topic is notified when [💬](#comment-11)any SIM in the folder is resolved and it adds a new message to the SQS which triggers the Listener.
* The Listener processes the message and resumes the task and the flow moves to the post-processor.
Note - The task owner can choose to define their instance of the SIM task as synchronous such that the orchestrator need not wait for the SIM to resolve.
​
​
**6.3.2 Approval Task:**This is to be used for the tasks where we need to create Amazon Approvals for pre-defined templates. This task type will be used when manual intervention is required for verification and corresponding approval/rejection.
​
Some example use cases for Approval Task are:
* [💬](#comment-12)Compliance decisions by Tax, Legal, Accounting where client entered inputs need to be approved can leverage this type.
* Approvals from service owners before config deployment to Prod DA/non-DA systems can be captured using this task type.
​
[image: Approvals (1).png]​
​
* The Task Executor fetches the task handler details like handler ARN and invokes it.
* The Approvals Task Handler retrieves relevant information like approval template information, approvers and invokes the Approval Engine (Please refer: Approval Engine LLD [Quip doc tzS6A2FardeZ])
* The Approval Listener should be triggered once all approvals are met and the workflow is resumed. The details on how the listener is notified will be explored in a followup LLD document.
​
Note - The task owner can choose to define their instance of the approval task as synchronous such that the orchestrator need not wait for the approvals to be met.
​
​
​
**6.3.3 Service/Plugin Invocation Task \(Swayam Plugins\): **This task type will help support tasks that interact with external systems via Swayam Plugins. Swayam Plugins are nothing but lambdas that act as thin wrappers that help translate the Plugin request into the downstream service request.
​
[💬](#comment-14)More on Swayam Plugins here - Swayam Plugin Design [Quip doc CbumALEUzzdb]
​
[image: Plugin.drawio (2).png]​
* The Task Executor fetches the task handler details like handler ARN and invokes it.
* The Service Invocation Task Handler retrieves relevant information, like the lambda ARN, IAM role, payload attributes and invokes the plugins.
* If the Plugin is an async one, we will use the same listener mechanism as defined in the earlier task types
​
Next, let’s evaluate the _**Synchronous Tasks \(Blocking\)**_ that simply invoke their handlers requiring no pause and callback and expect immediate responses.
​
​
[💬](#comment-16)**6.3.4 Notification Creation Task: **As the name suggests, this type will be leveraged for tasks where we need to send email notifications to task owners using pre-defined email templates.
For eg: Notifying Tax team about the launch details (timelines, SOR) for a given business at the time of DA intake so that they can plan well ahead to support compliance approvals.
[image: Notification.drawio (1).png]​
​
* The Task Executor fetches the task handler details like handler ARN and invokes it.
* The Notification Task Handler retrieves relevant information like the task owner email, email template (Can support other things like update of dynamic data like SOR etc into static email template) and sends the notification.
​
​
### 6.4 [💬](#comment-17)Data[💬](#comment-18)Schema
#### 6.4.1 TaskType Registry
This maps task types to their corresponding execution methods. It allows the task executor to dynamically determine how to execute a task based on its type.

```
[💬](#comment-19){  
  TaskTypeID: String // (PK), Unique identifier for task type. eg: EmailNotifications  
  Description: String // eg: Task Type to email task owners  
  ExecutionHandlerARN: String // Task execution handler ARN  
  ExecutionHandlerIAMRole: String // Task execution handler IAM Role  
  DefaultInvocationType: InvocationType // sync vs async  
  Version: String // Represents the version.  
}
```
​
#### 6.4.2 TaskDefinition Registry
This registry helps task owners register their tasks that should be a part of the workflow. For each task there should exist a Task Type that it maps to in the Task Type data store.

```
[💬](#comment-20){  
    TaskID: String // (PK), Unique identifier for task eg: Tax SIM  
    TaskTypeID: String // Unique identifier for task eg:SIM  
    TaskDescription: String // eg: Task to cut SIM to Tax team  
    TaskDisplayName: String // Task name that would show up on the LA Console  
    SLAThreshold: Long // SLA in days/hours  
    TaskGroup: TaskGroup // Grouping tasks for better visibility of onboarding progress on the console  
    NotificationIntervals: List // A list of intervals (in percentages of SLA time) at which notifications should be sent (e.g., 80%, 60%, 40%).  
    InvocationType: InvocationType // (Optional) This overrides the default invocation behavior if provided  
    OwnerTeamName: String // This can be used for SLA related notifications  
    OwnerPosix: String // This can be used for SLA related notifications  
    OwnerEmail: String // This can be used for SLA related notifications  
    Version: String // Represents the version.  
    Condition: Optional<List> // A list of validation rule objects to evaluate(by PreProcessor) if this task will be executed or skipped.  
       // Sample Condition Object  
        {  
            Field: String // The name of the field to validate eg: marketplace in case of DMA task  
            Type: ValidationType // Type of Validation (is, isNot)  
            Attribute: String(List) // List of EU Marketplaces in case of DMA  
        }   
     TaskDetails: { // Store specific task details in JSON serializable object  
      //  eg: SIMfolder in case of SIM task or approvalType in case of Approval Task  
       
     }  
}
```
We will store task specific fields as **`TaskDetails`** JSON. Sample TaskDetails JSON in case of **SIM task type** will look like:

```
[💬](#comment-21)TaskDetails: {   
    SIMFolderID: String // Pre-defined SIM folder in which we cut the SIM  
    SIMDescriptionAttributeIDs: List // Inputs(from client inputs) that will be a part of the SIM description template  
    SIMDescriptionTemplate: String // The main content aka description of SIM  
    SIMTitleAttributeIDs: List // Inputs(from client inputs) that will be a part of the SIM title template  
    SIMTitleTemplate: String // SIM Title Template   
  }
```
​
#### 6.4.3 Workflow Registry
This will store the workflow details that the Orchestration Service will use to start the execution of the state machine.

```
WorkflowID: String // (PK), Unique identifier for Workflow. eg: LaunchSubscription  
AcquisitionChannel: AcquisitionChannel // IAPApple, IAPGoogle, webSubscriptions  
WorkflowARN: String // ARN for the state machine  
Description: String // eg: Workflow description  
WorkflowSteps: List<String> // Sequential steps(taskIDs) in the workflow  
Version: String // represents the version.
```
#### 6.4.5 WorkflowExecutionDetails Schema

```
ClientOnboardingID: String // (Partition Key) Identifier of the launch that this workflow execution is part of   
WorkflowExecutionID: String // (Sort key) Uniquely identifies the workflow execution  
IsActiveExecution: boolean // true for active execution id  
Version: String // Global Secondary Index with workflow id as PK and version as SK  
WorkflowID: String // To fetch the acquisition channel  
StartTimestamp: DateTime // workflow start time  
EndTimestamp: DateTime // workflow end time  
WorkflowStatus: StatusCode // NOT-STARTED, IN-PROGRESS, SUCCESS, FAILED
```
​
#### 6.4.6 TaskExecutionDetails Schema
The additionalAttributes field will store other task-specific attributes eg: simID in case of SIM tasks.

```
  
  WorkflowExecutionId: String // (Partition Key) Identifies the corresponding workflow execution  
  TaskExecutionId: String // (Sort Key) uniquely identifies task execution within the workflow  
  ClientOnboardingID: String // Identifier of the launch that this task execution is part of   
  TaskID: String // Identifier for task (PK for the version (GSI))  
  Version: String // GSI   
  StartTimestamp: DateTime // task start time  
  EndTimestamp: DateTime // task end time  
  TaskStatus: StatusCode // (Potential GSI) NOT-STARTED, IN-PROGRESS, SKIPPED, SUCCESS, FAILED  
  TaskToken: String (Optional) // in case of asynchronous task  
  SlaCompliance: SLACompliance // Status of SLA compliance ('Within SLA', 'At Risk', 'Breached')  
  SlaBreachReason: String // Message details  
  [💬](#comment-22)ResolutionETA: DateTime // ETA provided by task owner  
  Message: String // Runtime details about the task   
  AdditionalAttributes: Map <String, Variable> // (Optional) these will be specific to each task  
             
```
​
### 6.5 Task Execution
The execution of a given task in the task workflow involves two main components:
* **Generic Task Executor:** The executor can interpret the task type using the task registry and invoke the appropriate execution handler method using the ARN. This could typically be a standalone Lambda function or one backed by an API-Gateway.
* **Task Execution Handler: **There should exist execution handler methods for each type of task. These handlers should encapsulate the logic for executing the corresponding task type.
​
[image: no caption]​
The above design allows to add common pre-processing and post-processing logic to each primary task, enhancing the orchestrator's flexibility and making it easier to capture individual task metrics and perform actions around each task in a uniform way. It also allows to add new task types easily by extending the system with additional Task Execution Handlers and updating the Task Type Registry. This helps in creating a modular and extensible orchestrator that can adapt to different types of tasks. It also abstracts away the details of task execution, allowing the orchestrator to focus on the workflow logic and co-ordination while delegating the execution specifics to task handlers.
​
​
## 7. Hotly Debated Topics
​
### 7.1 What technology should be used for orchestration?
We evaluated Step Functions and Orca as possible options and chose to use AWS Step Functions. The decision is underpinned by several key advantages that align closely with our current use-case:
* We have all our existing infrastructure on NAWS and it’s easy integration with different NAWS services provides us with the most efficient use of our resources.
* The existing knowledge base for using Step Functions for our team members reduces ramp up time for the overall project as less resources will be spent onboarding and configuring the base infrastructure, unlike the expected effort on the ORCA platform.
* With the ability of step functions to use CDK for workflow definition, we have the ability to easily modularize our code and reuse workflows across different product types.
* We don’t require the orchestrator to be highly scalable, as we will be supporting TK onboarding requests in a year (less than 100?). Our use cases won’t result in high-TPS real-time traffic.
In contrast, while ORCA/Herd presents a low-cost alternative with potential for internal Amazon use cases, several limitations make it less suitable for our case. The requirement for custom wrappers for calling external services, coupled with the initial setup complexity and the learning curve associated with its unique workflow definition languages (XML or PDL), poses challenges for rapid development and integration. Additionally, the lack of a graphical user interface for designing workflows and the ongoing development of a low code application platform suggest that ORCA is currently less equipped to meet our immediate needs for ease of use and quick adaptation
#### Risk
The biggest concern on the usage of Step functions is it’s max execution time limit of 1 year. The current expected timeline for the entire workflow is 4 months. But we do need to consider edge cases or custom workflows that could lead to the overall execution to exceed 1 year in length.
​
#### Solution
AWS documentation recommends using a Step Functions API action to continue a new workflow execution [AWS docs: tutorial-use-sfn-api-cont-exec] in case of long-running executions. Inspired by this concept, we decided to split the launch workflow into multiple sub-workflows.
​
In addition to the benefit of potentially reusing some of these sub-workflows to orchestrate onboarding for multiple acquisition channels (i.e. web subscription, IAP Google, IAP Apple etc), each of these sub-workflows’ execution time would be well within the 1 year limit.
​
For more details see here: Launch Workflow Orchestrator Evaluation [Quip doc 0obcAJrGvbOb]
​
## 8. Managing the launch workflow 
### 8.1 Registering a new Task Type
* Implement a handler method that contains the execution logic for what your task should do.
* Add the Task Type details to the data store Task Type [Quip doc XVUaA1gibdMq]
​
### 8.2 Registering a new Task  
* Register your task by mapping it to an existing Task Type in the data store and adding corresponding metadata in the registry  Task Definition Registry [Quip doc XVUaA1gibdMq]
* Add your taskID to the workflow definition Workflow Definition [Quip doc XVUaA1gibdMq]
* Update the workflow definition in CDK to add your task workflow; accounting for dependencies with existing tasks in the workflow
​
## 9. Next Steps \(Please stop reading here\)
* LLD for task types, pre-processor, post-processor, SLA tracker
 * Data schema and API contracts for handlers for each task type and eventing logic to trigger the listener, Data schema for execution details for a given launch
 * Owner: [Quip doc TPf9EAZE60S]Aditi Shukla [Quip doc TPf9EAZE60S]
* LLD for handing of edits on User Interaction tasks, task failures, workflow re-runs
 * Owner: [Quip doc FII9EAApHAh]Prashant Brahme [Quip doc FII9EAApHAh]
* LLD to evaluate ways to define workflows i.e dependency between tasks. (CDK, AWS Step Functions Visual Studio, JSON etc) and ensure easy addition of new steps
 * Owner: [Quip doc MJR9EA7s8JL]Tahsin Kazi [Quip doc MJR9EA7s8JL]
* Migration strategy for adding new automated systems.
* Explore how Eywa will be integrated - Not create a new UI
* Evaluate how workfront can be used for Tax use cases
* Define tenets on when to use which Task Type
* Followup on open questions:
 * Onboarding as one task (i.e sub-workflow) in the launch workflow vs individual system/plugin as it’s own task
 * When to start the timer for measuring launch timelines (DA intake/Before BRD creation vs after capturing all details to start launch)
 * Handling user interactions that happen outside LA Console. Cut SIMs? (Eg: Paystation console, DPMC console)
​
## 9. Appendix 
### Review Logs:
|**Doc Reviewer**|**Doc Version**|Date|Comments|
|---|---|---|---|
|[Quip doc TPf9EAZE60S]Aditi Shukla [Quip doc TPf9EAZE60S]|3|12/13/2023|​|
|[Quip doc MJR9EA7s8JL]Tahsin Kazi [Quip doc MJR9EA7s8JL]|3|12/13/2023|​|
|[Quip doc TVM9EAR4Myz]Bhubaneswar Bisi [Quip doc TVM9EAR4Myz]|1|12/13/2023|​|
|[Quip doc CQK9EAUbcvk]Bryan Liang [Quip doc CQK9EAUbcvk]|1|12/13/2023|​|
|[Quip doc UMJ9EAht9O1]Felipe Diaz [Quip doc UMJ9EAht9O1]|3|12/14/2023|​|
|[Quip doc PON9EAsxRn6]John Wang [Quip doc PON9EAsxRn6]|3|12/14/2023|​|
|[Quip doc HGH9EAEWd4K]Shrikant Nigam [Quip doc HGH9EAEWd4K]|2|12/15/2023|​|
|[Quip doc XKd9EAaonCI]Kim Stewart [Quip doc XKd9EAaonCI]|3|12/18/2023|​|
|[Quip doc ZCC9EACRyRH]Juan Carlos Castellanos de la Cruz [Quip doc ZCC9EACRyRH]|3|12/18/2023|​|
|[Quip doc PJP9EALLlkx]Gowtham Sundararajan [Quip doc PJP9EALLlkx]|3|12/18/2023|​|
|[Quip doc UYD9EApj90I]Haoji Wang [Quip doc UYD9EApj90I]|3|12/18/2023|​|
|[Quip doc fGZ9EAMFFkX]Hesham Darwish [Quip doc fGZ9EAMFFkX]|3|12/18/2023|​|
|[Quip doc VdN9EAY1iUA]Mitul Patel [Quip doc VdN9EAY1iUA]|3|1/10/2024|​|
|[Quip doc ZWe9EANkGP7]Aditya Lakhotia [Quip doc ZWe9EANkGP7]|3|​|​|
|[Quip doc SBW9EAGAsWg]Shilpa Ammireddy [Quip doc SBW9EAGAsWg]|3|​|​|

### LA Product Launch Flow
Proposed 4 sub-workflows are shown in below graph (rounded rectangle with dot line)
[image: no caption]**DAIntake**, **TaxIntake**, **BRDSubmission**, and **Pre-reqsSubmission** are UI tasks and will be handled by front-end and APIGateway.
​
**SORApproval** is running separately, once TaxIntake succeeded, Listener will execute this approval task, and its Pre/Post-Processor will handle the execution details logging.
​
**TaxWorkflow**: Triggered by Listener when SORApproval and BRDSubmission are succeeded.
​
**AccountingWorkflow**: Triggered by Listener when SORApproval and BRDSubmission are succeeded.
​
**DevoWorkflow**: Triggered by Listener when Pre-reqsSubmission is succeeded.
​
**ProdWorkflow**: Triggered when TaxWorkflow, AccountingWorkflow, and DevoWorkflow are succeeded.
​
​
**User Interaction Task: **This task type is to support tasks that involve dependency on clients by their interactions through the user interface. Unlike all other task types, the [💬](#comment-23)User Interaction tasks are not invoked via the orchestrator. However, we still want to track the task status as well as the time taken by clients to complete them.
​
Some example use cases for User Interaction Task are:
* Clients using the LA Console to select features on the BRD.
* Input collection (current Swayam UI) to configure DA/ non-DA systems.
* Input collection (Payment, use case, customer data) to trigger Commerce, Accounting, Payments UAT.
​
[image: Client_Action (2) (1).png]​
​
​
* Once, the task preceding the User Interaction task is complete, the Pre-processor for the User Interaction task marks it as “InProgress” and logs the start timestamp.
* The Console polls the task status and once it gets an “InProgress” response, the Console allows user to contribute to the UI i.e fill forms, make selections.
* The Task Executor then fetches the task handler details like handler ARN using the taskID and invokes the handler. The executor is configured to wait for callback and thus, stays paused until it receives a callback.
* The User Interaction Task Handler retrieves the task token generated and logs it into the data store.
* The Callback Listener will be triggered once the client completes their action on the UI i.e submitting the form which generates an event. The listener then resumes the task executor using the task token and marks the task status as “Success”.
* The Post-processor logs the end timestamp and the flow moves to the next task.
​
​
**Sub-Workflow Task: **This task type is to be used when we need to invoke child workflows.
​
Some [💬](#comment-24)example use cases for Sub-Workflow Task are:
* The [💬](#comment-25)existing[💬](#comment-26)Onboarding workflows (Devo & Prod) are examples of sub-workflows which could be a part of the parent launch workflow. The plugin based architecture that is used for configuring the onboarding systems would remain as is. This work will simply modify how the existing workflows are invoked.
​
[image: Sub-Workflows.png]​
* The Task Executor fetches the task handler details like handler ARN using the taskID and invokes it.
* The Workflow Task Handler retrieves relevant information like the payload that needs to be sent with the request.
* The Workflow Listener should be triggered once the child workflow execution is complete. The details on how the listener is notified will be explored in a followup LLD document.
​
​
​
---
_--wiki-sync: "__DCCS/LaunchAcceleration/Designs/LA\_Workflow\_OrchestrationFramework_ [wiki: DCCS / LaunchAcceleration / Designs / LA_Workflow_OrchestrationFramework]_"--_
​


## Comments

### Comment Thread 1 {#comment-1}

> Problem Statement

Shilpa Ammireddy: https://quip.com/FII9EAApHAh I suggest we track reviews and signoffs log to ensure we involved all right stakehoders.

Prashant Brahme: Reviews and comments are being logged here - https://quip.com/XVUaA1gibdMq#temp:C:SLX039b3faf79ef457d83fc4a350

### Comment Thread 2 {#comment-2}

> Level Design

Shilpa Ammireddy: https://quip.com/FII9EAApHAh Probably this is outof scope for this doc but curious is there a design on how you redirect LA console to Swayam? Is that through one of the sub workflow task type?

Prashant Brahme: Yeah, it's going to be a SIM cut with a link to the Swayam Console to gather inputs.

To configure the DA systems, we will use the Plugin task type and integrate all existing plugins into the launch orchestrator

### Comment Thread 3 {#comment-3}

> This would be a lambda that is triggered via a DynamoDB stream monitoring theTaskStatus updates for the TaskExecutionDetails DB.

Mitul Patel: Curious to know more about how this would work out in practice as we grow in terms of business usecases and workflow definitions

Prashant Brahme: That's a fair callout. Evaluating this with other options in a separate document and coming with an informed decision. Currently this is a 2 way door decision.

### Comment Thread 4 {#comment-4}

> Pre-processor

Shilpa Ammireddy: https://quip.com/FII9EAApHAh How does a pre processor maps and gets all the req client info. We have to set consistency in naming for all local and global fields across each product

Prashant Brahme: yes all fields will have the same attributeName on the UI for a given field and within all data stores for a given product type

### Comment Thread 5 {#comment-5}

> start and end timestamps

Mitul Patel: Onwership/implementation of pre/post processors? Want to make sure we can avoid duplication if task owners would own implementation

Prashant Brahme: LA team would own/implement pre/post processors. Currently we are only thinking about a generic implementation with basic common responsibilities like logging timestamps, task statuses, evaluating task pre-conditions.
👍 1

### Comment Thread 6 {#comment-6}

> Failure

Felipe Diaz: We should extend how the framework reacts to failed tasks, should retry, cancel the launch or wait for manual actions?

Prashant Brahme: yeah, tracking these cases in the next steps section.

### Comment Thread 7 {#comment-7}

> SLA Tracker

Hesham Darwish: Is this also responsible for aggregating remaining in-progress and future tasks to provide a launch % completion and total remaining days to launch the product

Prashant Brahme: yes, this can do such calculations and update a DB which can then be reflected on the console

### Comment Thread 8 {#comment-8}

> periodically triggered

Kim Stewart: Is this trigger intended to check whether the SLA has expired, to be fired when it expires, or something else?

Prashant Brahme: The SLA Tracker will be triggered periodically i.e every few hours to verify all in-progress tasks. Other option is polling but for our use case event based period trigger made the best sense. 

However, the purpose is independent i.e it can check whether SLA is expired and it can also check if SLA is close to expire and act as a reminder.

Kumar gaurav: Just Curious why can't we use DDB streams as soon as Task gets IN_PROGRESS ,rather than triggering it periodically

Prashant Brahme: A given task will be set to IN_PROGRESS only once (unless it is rerun) so the evaluator lambda will be triggered only once after the DDB record update. What we need for SLA evaluation is triggering the lambda after fixed intervals (once a day or twice a day). Not sure how DDB streams will help here when there is no update to the record

Kumar gaurav: Have you explored Dacia??

DDB Streams of IN_PROGRESS -> Dacia(Kind of Event Bridge) -> Received notification around SLA Timelines -> Check if Task has been completed

Prashant Brahme: Can you please share documentation around it? Couldn't find anything

Kumar gaurav: [wiki: Dacia]

Prashant Brahme: Looks like Dacia is a scheduling service similar to Event Bridge. I'm not sure what's the use of DDB streams here?

### Comment Thread 9 {#comment-9}

> owners using emails

Juan Carlos Castellanos de la Cruz: will it include escalation path? if owner doesn't respond/out of office/etc

Prashant Brahme: This should be a team email to avoid single point of contact.

### Comment Thread 10 {#comment-10}

> 

Kim Stewart: Consider adding the alternate path here if the SIM isn't resolved within the SLA.

Shilpa Ammireddy: +1 . We should include both happy and other alternate paths.

Prashant Brahme: The default requirement for all SLA violations currently is email notifications which is covered in the SLA Tracker section.

https://quip.com/JzDBAlg9j9Ih#temp:C:ReWea0c3b3ab7fd4231bb77f1a2c

Kumar gaurav: Why there is a lambda ?Why can't SIM handler do the job?

I mean what is the advantage Lambda providing here

When does this task will be made "PAUSED"? Or what would be status of the task on succesfully calling SIM task handler

Prashant Brahme: You can ignore this. It's inaccurate. The SIM handler will cut SIMs

The `taskStatus` in the DB would be IN_PROGRESS even after successfully cutting the SIM. The task executor per se would be paused waiting for a callback. 

On SIM resolution, the listener would resume the taskExecutor.

### Comment Thread 11 {#comment-11}

> any

Phyllis Jin: Maybe an alternative way: attached the SNS to the requested SIM so we can track the SIM status for the particular SIMs instead of all SIMs in the folder? [Some benefits: remove some noises like SIM cut by other use cases?]

Prashant Brahme: Yeah, currently we ask for SIM folders from teams that are dedicated for Swayam team. So, we do not face issues with noise. 

But I see the value in programmatically attaching SNS to newly created SIMs on run time to avoid the one time manual step while registering new SIM tasks.

### Comment Thread 12 {#comment-12}

> Compliance decisions

Felipe Diaz: The thing is that we don't want to couple approval engine with compliance definition concepts or external system domains, that's why I was thinking Approvals Task Handler is the right place to have this adapter logic and it will be extensible in case we get new approval types in the future

Prashant Brahme: Discussed offline and explored in detail here - https://quip.com/tzS6A2FardeZ#temp:C:SePafa2bb7b1186479888a9258d4

### Comment Thread 13 {#comment-13}

> 

Shilpa Ammireddy: https://quip.com/FII9EAApHAh Same comment as above. In addition to happy path, we should include what the flow and next steps in rejection.

Prashant Brahme: It wasn't covered here because the user journey wasn't defined by Product and the design depended on it. It's going to be covered in the Approval Engine design but I'll reference it here

### Comment Thread 14 {#comment-14}

> More on Swayam Plugins here - Swayam Plugin Design

Kumar gaurav: Are there one task type for both Service/Plugin Invocation and both get's distinguished by sync and Async?

Prashant Brahme: Yeah, there is just one task type for service invocation. Sync and Async are distinguished during task definition by invocation type field.

### Comment Thread 15 {#comment-15}

> 

Kumar gaurav: In case of Service Invocation ,does Task Execution DDB status is changed synchronously or does it also goes through SNS queue async?

Prashant Brahme: Depends on the type of plugins, currently synchronous plugins the execution details are updated as soon as the response is received. We do not need an eventing mechanism. 

For async plugins, we update the synchronous response and also update the execution details based on the response we get in our queue.

### Comment Thread 16 {#comment-16}

> 6.3.4 Notification Creation Task:As the name suggests, this type will be leveraged for tasks where we need to send email notifications to task owners using pre-defined email templates.

Prashant Brahme: Don't have a use case right now. This can be de-prioritized for execution but is a good to have feature to support push notifications like emails for one way communication.

Kim Stewart: We should have some tenets around when to use this. For example, email should never be a system of record.

Prashant Brahme: Agreed. Emails would never be stored in any data store. They would merely serve the purpose of notifying stakeholders.

### Comment Thread 17 {#comment-17}

> Data

Kim Stewart: General comment - Examine string types to see where they can be made more strongly typed.

Prashant Brahme: Ack.

### Comment Thread 18 {#comment-18}

> Schema

Kim Stewart: Where is the data associated with a particular launch id?

Prashant Brahme: Yeah, good point, this data for all the execution details for a given launch will be stored in a separate datastore. The schema for it is being tracked as part of this LLD - https://quip.com/XVUaA1gibdMq#temp:C:SLX82804dbd7c6142a68025a6094

### Comment Thread 19 {#comment-19}

> {  TaskTypeID: String // (PK), Unique identifier for task type. eg: EmailNotifications  Description: String // eg: Task Type to email task owners  ExecutionHandlerARN: String // Task execution handler ARN  ExecutionHandlerIAMRole: String // Task execution handler IAM Role  DefaultInvocationType: InvocationType // sync vs async  Version: String // Represents the version.}

Kumar gaurav: Where are we defining task type?

TaskTypeID could not be SIM,EMAIL..etc

as there could be many task that points to SIM

Oh , is it taskGroup present in task definition ?

Prashant Brahme: Why can't `TaskTypeID` be SIM, Notifications, Plugins etc?

And yes, many task instances in the `taskDefinition` Registry can point to a single `TaskTypeID`.

### Comment Thread 20 {#comment-20}

> {    TaskID: String // (PK), Unique identifier for task eg: Tax SIM    TaskTypeID: String // Unique identifier for task eg:SIM    TaskDescription: String // eg: Task to cut SIM to Tax team    TaskDisplayName: String // Task name that would show up on the LA Console    SLAThreshold: Long // SLA in days/hours    TaskGroup: TaskGroup // Grouping tasks for better visibility of onboarding progress on the console    NotificationIntervals: List // A list of intervals (in percentages of SLA time) at which notifications should be sent (e.g., 80%, 60%, 40%).    InvocationType: InvocationType // (Optional) This overrides the default invocation behavior if provided    OwnerTeamName: String // This can be used for SLA related notifications    OwnerPosix: String // This can be used for SLA related notifications    OwnerEmail: String // This can be used for SLA related notifications    Version: String // Represents the version.    Condition: Optional<List> // A list of validation rule objects to evaluate(by PreProcessor) if this task will be executed or skipped.       // Sample Condition Object        {            Field: String // The name of the field to validate eg: marketplace in case of DMA task            Type: ValidationType // Type of Validation (is, isNot)            Attribute: String(List) // List of EU Marketplaces in case of DMA        }      TaskDetails: { // Store specific task details in JSON serializable object      //  eg: SIMfolder in case of SIM task or approvalType in case of Approval Task          }}

Kumar gaurav: Do you have any policy for storing retry count?

Question 2: DO you have enum values for TaskGroup? Is it SIM,EMAIL,NOTIFICATION ..etc

Prashant Brahme: Can you be more specific? This is a static store for defining a task instance. What retry count do we want to store?

No, `taskGroup` isn't strongly typed yet. But this field nothing but points out which logical group does this task belong to i.e Accounting, Tax, Onboarding, UAT etc.

The `taskTypeID` will map to SIM, Plugins, Notifications, Approvals

### Comment Thread 21 {#comment-21}

> TaskDetails: {     SIMFolderID: String // Pre-defined SIM folder in which we cut the SIM    SIMDescriptionAttributeIDs: List // Inputs(from client inputs) that will be a part of the SIM description template    SIMDescriptionTemplate: String // The main content aka description of SIM    SIMTitleAttributeIDs: List // Inputs(from client inputs) that will be a part of the SIM title template    SIMTitleTemplate: String // SIM Title Template   }

Kumar gaurav: Does this TaskDetails only have SIM task type information or can this be extended for other task type as well

Prashant Brahme: This is just an example. Each Task Type would have corresponding TaskDetails

Kumar gaurav: Do you have an example in low level how you are making this work?

Prashant Brahme: Can you be more specific? What exactly are you looking for here?

This is the TaskDefinitionRegistry POJO: [package LaunchAccelerationLambdaCommons, file src/main/java/com/amazon/launchacceleration/lambda/commons/pojos/taskexecution/dynamo/TaskDefinitionRegistryRecord.java]

This is the generic POJO for TaskDetails: [package LaunchAccelerationLambdaCommons, file src/main/java/com/amazon/launchacceleration/lambda/commons/pojos/taskexecution/dynamo/TaskDetailsRecord.java]

And this is an instance of a Task Type Details Record particularly for Approvals: [package LaunchAccelerationLambdaCommons, file src/main/java/com/amazon/launchacceleration/lambda/commons/pojos/approvals/ApprovalTaskDefinitionDetails.java]

Kumar gaurav: Much Appreciated.Got it

### Comment Thread 22 {#comment-22}

> ResolutionETA

Kumar gaurav: Where are we storing the SIM details opened for SLA Breach?

Prashant Brahme: What SIM details are you referring to?

Kumar gaurav: SIM that would be opened for root cause in case of task failures or let's say SLA breach .Somewhere these SIMs have to be coupled with Running Task

Prashant Brahme: Escalations for SLA Breaches are only going to be emails right now. Also, we are not auto cutting SIMs for failures.

### Comment Thread 23 {#comment-23}

> User Interaction tasks are not invoked via the orchestrator

Kim Stewart: I think an example of how these tasks are invoked would be helpful. For example, what starts the time clock? What ends it? What is the task handler doing once invoked?

Prashant Brahme: Added here - https://quip.com/XVUaA1gibdMq#temp:C:SLX442517f5107243758fb7963d0

### Comment Thread 24 {#comment-24}

> example

Kim Stewart: I have been visualizing the whole launch as a tree, with multiple sub-workflows (e.g. logical groupings of tasks). Is this the intent of sub-workflows or is it mostly for backward compatibility?

Prashant Brahme: Yeah, that is exactly the intention of sub-workflows.

### Comment Thread 25 {#comment-25}

> existing

Kim Stewart: Will we be able to use the new time logging and SLA functionality on individual pieces of the existing devo and prod workflows?

Prashant Brahme: We should be able to use them with additional effort.

Ideally, I would want to transform existing devo and prod workflows as an implementation of this framework.

### Comment Thread 26 {#comment-26}

> Onboarding workflows

Kim Stewart: Does this mean these are treated as a single item within the overall launch flow?

For example, if we want to add an approval into the prod workflow, do we have to add it via the legacy workflow or can we add it using the new approvals task type?

Prashant Brahme: Based on latest discussions, we would integrate all our devo and prod plugins as individual tasks in the launch workflow and stop using the current devo and prod workflows. So, currently we do not have any use case for the sub-workflow task type

To answer your question: any requirement like "Get Approvals from X team before Y task" should be an approval task before that Y task.


### Other Comments

> Thread 1

Prashant Brahme: Tax onboarding should have a plugin of it's own which would be integrated into the existing System Onboarding workflow.

---

> Thread 2

Prashant Brahme: not really, but it'd be possible to support it, hence the clarification.

---

> Thread 3

Kim Stewart: Can you expand a bit more on "linked out"? What is the broad intention of this linkage? Trying to connect the dots between linking out and SSOT here.

---

> Thread 4

Kim Stewart: Can you specify / expand on the type of data here?

---

> Thread 5

Kim Stewart: I think edit might be a subset things within the launch workflow. Some things are going to be so foundational to the product they can't be edited. Edit will also likely have some different execution steps than create.

John Wang: +1. I commented on edit last week in the early review. Prashant mentioned that there will be a separate LLD focus on edit, and the solution maybe to partial rollback / track the timestamp for pieces that need to be redone.

---

> Thread 6

Felipe Diaz: The launch workflow also will update the source of truth, i.e updating when a compliance decision was approved or rejected

Prashant Brahme: Yes, it can update the source of truth. I'll update to reflect in the diagram.

---

> Thread 7

Kim Stewart: These are all really large blocks of tasks. Could you add some examples of decomposing these things into the docs that helps illustrate the level of parallelism supported? For example, input gathering should be broken up a lot so that distinct input can be acted upon when all the needed input is gathered.
👍 1

---

> Thread 8

Gowtham Sundararajan: Is this the same console which we are adding Tax Onboarding Automation capabilities?

Prashant Brahme: This will be an application within Digital Central which would act as an entry point for businesses to launch any digital product. If you are asking about the UI for the Tax compliance guided experience then yes, it would lie within this console

---

> Thread 9

Gowtham Sundararajan: Source of truth for that launch or subsequent launches to learn from? who owns managing the compliance definition changes based on the learnings?

Prashant Brahme: add categorization of data, define boundaries, not service configurations, only input data

association of inputs

---

> Thread 10

Juan Carlos Castellanos de la Cruz: how the tasks are going to be added/updated and by whom?

Prashant Brahme: LA team is going to own the addition and updation of task details in the registry. This will be in collaboration with the task owners who would provide us with the details we need.

---

> Thread 11

Gowtham Sundararajan: can you add a pre and post workflow?

Prashant Brahme: This workflow will include pre and post launch tasks. Assuming that's why you suggested adding them?

---

> Thread 12

Gowtham Sundararajan: who is They in this case?

Prashant Brahme: Updated. They = These components

---

> Thread 13

Gowtham Sundararajan: What about teams using workfront for their intakes? for ex: Tax Engine Business or Tax Engine Artisans?

Prashant Brahme: Let's discuss

---

> Thread 14

Shilpa Ammireddy: https://quip.com/FII9EAApHAh Is there a Data schema for workflow definition registry. Is that still under defining.

Prashant Brahme: For now, this is the schema for workflow definition. Is there something more you expect us to store in the registry?

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | ff3cAjKlZcYa |
| Quip doc | aFIiA8e29RJa |
| Quip doc | tzS6A2FardeZ |
| Quip doc | CbumALEUzzdb |
| Quip doc | 0obcAJrGvbOb |
| Quip doc | TPf9EAZE60S |
| Quip doc | FII9EAApHAh |
| Quip doc | MJR9EA7s8JL |
| Quip doc | TVM9EAR4Myz |
| Quip doc | CQK9EAUbcvk |
| Quip doc | UMJ9EAht9O1 |
| Quip doc | PON9EAsxRn6 |
| Quip doc | HGH9EAEWd4K |
| Quip doc | XKd9EAaonCI |
| Quip doc | ZCC9EACRyRH |
| Quip doc | PJP9EALLlkx |
| Quip doc | UYD9EApj90I |
| Quip doc | fGZ9EAMFFkX |
| Quip doc | VdN9EAY1iUA |
| Quip doc | ZWe9EANkGP7 |
| Quip doc | SBW9EAGAsWg |
| Package | LaunchAccelerationLambdaCommons |
| Wiki page | DCCS/LaunchAcceleration/Designs/LA_Workflow_OrchestrationFramework |
| Wiki page | Dacia |
