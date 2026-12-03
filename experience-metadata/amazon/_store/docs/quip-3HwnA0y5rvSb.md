# [💬](#comment-1)Launch Orchestrator LLD - Data Schemas

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 3HwnA0y5rvSb |
| Project | RAGAS gate (linked) |
| Words | 5278 |
| Depth | 2 |
| Found from | linked from 1tafAnci9zzV |

**Doc details as stated in the doc:**

- version: String // represents the version.
- Version: String // Local Index

## Outline

- Glossary
- Scope
- Problem Statement
- Launch Orchestrator HLD
- Task Types LLD
- High Level View
  - WorkflowRegistry Schema
  - WorkflowExecutionDetails Schema
- [💬](#comment-8)Launch Workflow
  - [💬](#comment-10)TaskTypeRegistry Schema
  - TaskDefinition Schema
- Task Workflow
- Pre-Processor
- Task Executor
  - TaskExecutionDetails Schema
- Post-processor
- Additional DB required for asynchronous task types for Listener Mechanisms
  - SIM Tasks
  - [💬](#comment-19)Approval Tasks
  - User Interaction Tasks
- [💬](#comment-21)SLA Tracker
  - API Contract
- Appendix
  - All Tasks Definition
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

​
## Glossary
* **DA**: Digital Acceleration
* [💬](#comment-2)[💬](#comment-3)**SLA**: Refers to the predefined and agreed-upon timeframes outlined in a Service Level Agreement (SLA). These timeframes set expectations for the completion of specific tasks, responses to inquiries, or resolution of issues between a service provider and a customer.
* **Task Owners**: The teams that are responsible for completion of the task. They will receive notifications for nearing SLA and SLA violations. Eg: FRK team is the task owner for the Accounting Onboarding task.
* **DMA**: Digital Markets Act, EU's response to concerns that large digital platforms have excessive economic power and engage in unfair conduct to the detriment of both end users and business users who rely on those digital platforms
* **IAP**: In-App Purchase refers to the ability for users to buy digital goods, services, or features within the application.
* **LA Console**: Launch Acceleration Console
​
## Scope
This document outlines the schema for Launch orchestrator workflow execution, task execution and components such as pre-processors, post-processors, all task types and task definition. Data schema for various task types and eventing logic for asynchronous task workflows.
​
## Problem Statement
Currently, tasks related to compliance, non-DA onboarding, prerequisite setup, and UAT for subscription launches are inadequately captured, leading to a lack of insights and an inability to track timelines. This results in significant time and effort invested in addressing client requests, requiring coordination across multiple teams. It also conceals the true launch lifecycle journey, thus making it difficult for us to identify the long pole tasks. The focus is on addressing the gaps in the current approach, including undefined ownership, lack of SLA information, and insufficient tracking mechanisms. The launch orchestrator will support as many generic task types as possible such that any task owner can pick an existing task type to define their task and add their task to a workflow definition to orchestrate it. The orchestrator will also track the total time taken by the workflow as well as the time taken by all individual tasks.
​
​
## Launch Orchestrator HLD
Refer to: Launch Workflow Orchestration Framework [Quip doc XVUaA1gibdMq]
​
## Task Types LLD
For Part 2 of this doc, refer to: Launch Orchestrator LLD - Task Types [Quip doc cY88Akqd5x2p]
​
## High Level View
​
[image: image.png]​
Clients will interact with the **Launch Acceleration console** to launch all types of digital products (i.e Subscriptions, Bundles, ALC) throughout their product launch lifecycle. [💬](#comment-4)The console will support IAPApple, IAPGoogle, and Web launch product types. The **workflow orchestration service** will be responsible for retrieving workflow configuration like workflow ARN, list of steps etc from the `WorkflowRegistry` schema for the execution of the launch workflow state machine.
​
### WorkflowRegistry Schema  
This schema contains the details about the workflows that we will support. These details will be required for the execution of the launch workflow state machine.

```
  
  WorkflowID: String // (PK), Unique identifier for Workflow. eg: LaunchSubscription  
  [💬](#comment-5)acquisitionChannel: AcquisitionChannel // IAPApple, IAPGoogle, webSubscriptions  
  WorkflowARN: String // ARN for the state machine  
  Description: String // eg: Workflow description  
  WorkflowSteps: List<String> // Sequential steps(taskIDs) in the workflow  
  version: String // represents the version.
```
​
The `WorkflowExecutionDetails` will log the execution details for a specific workflow so that we can track details like start time, end time, status, etc for a workflow. The launch workflow has a start and end state, which we will map to pre-processors and post-processors, similar to the task workflows and leverage them to log the start timestamp, end timestamp and status of the workflow in the `WorkflowExecutionDetails` table. For a given launch, we can have multiple workflowExecutions (i.e in case of failures and workflow retries) hence a single clientOnboardingId(PK) can map to multiple workflowExecutionIds(SK).
​
### WorkflowExecutionDetails Schema

```
ClientOnboardingID: String // (Partition Key) Identifier of the launch that this workflow execution is part of   
[💬](#comment-6)WorkflowExecutionID: String // (Sort key) Uniquely identifies the workflow execution  
IsActiveExecution: boolean // true for active execution id  
Version: String // Local Index   
WorkflowID: String // To fetch the acquisition channel  
StartTimestamp: DateTime // workflow start time  
EndTimestamp: DateTime // workflow end time  
[💬](#comment-7)WorkflowStatus: StatusCode // NOT-STARTED, IN-PROGRESS, SUCCESS, FAILED
```
​
## [💬](#comment-8)Launch Workflow
This is the workflow that includes all the individual tasks involved in the launch of a product through it’s lifecycle. This workflow will support definition and execution of tasks that run in parallel, in phases and need not necessarily be sequential.
Some examples of the tasks in the launch workflow are DA Intake, [💬](#comment-9)BRD creation, Compliance Workflow, etc. The supported task types are:
* Sim Task: Streamlines manual operations by organizing SIM cuts to specific folders and tracking their resolution.
* Approval Task: Facilitates creation and management of Amazon Approvals using templates or compliance definitions, requiring manual verification.
* Plugin Task: Supports integration with external systems via Plugins, a plugin is simply a thin wrapper on top of external API to translate orchestrator inputs into the API inputs.
* Client Action Task (UI step): Engages clients through UI interactions for tasks dependent on client input.
* Notification Task: Uses email templates to send notifications to task owners, enhancing communication.
Any task a service/owner wants to register will be of one of the above types.
​
### [💬](#comment-10)TaskTypeRegistry Schema
This schema contains details about the five task types that we will support in a workflow. It maps these task types to their corresponding execution methods. It allows the task executor to dynamically determine how to execute a task based on its type.

```
{  
  TaskTypeID: String // (PK), Unique identifier for task type. eg: EmailNotifications  
  Description: String // eg: Task Type to email task owners  
  ExecutionHandlerARN: String // Task execution handler ARN  
  ExecutionHandlerIAMRole: String // Task execution handler IAM Role  
  DefaultInvocationType: InvocationType // sync vs async  
  Version: String // Represents the version.  
}
```
​
### TaskDefinition Schema 
The task definition schema outlines the attributes, requirements, and behaviors of individual tasks within a workflow . The task definition will be provided by the task owners and will be required at the time of task registration. Each service or task owner chooses which instance of the TaskType they would own. This schema will contain certain generic attributes like task type, SLAThreshold, invocationType, etc along with other task-specific fields eg: SIM folder in case of SIM task or approvalType in case of Approval Task. The task owners need to provide below details so that the LA team can register their tasks as part of a workflow.

```
{  
    TaskID: String // (PK), Unique identifier for task eg: Tax SIM  
    TaskTypeID: String // Unique identifier for task eg:SIM  
    TaskDescription: String // eg: Task to cut SIM to Tax team  
    TaskDisplayName: String // Task name that would show up on the LA Console  
    SLAThreshold: Long // SLA in days/hours  
    [💬](#comment-11)[💬](#comment-12)SLAEmailTemplate: String // Email template   
    N[💬](#comment-13)otificationIntervals: List // A list of intervals (in percentages of SLA time) at which notifications should be sent (e.g., 80%, 60%, 40%).  
    TaskGroup: TaskGroup // Grouping tasks for better visibility of onboarding progress on the console  
    InvocationType: InvocationType // (Optional) This overrides the default invocation behavior if provided  
    OwnerTeamName: String // This can be used for SLA related notifications  
    OwnerPosix: String // This can be used for SLA related notifications  
    OwnerEmail: String // This can be used for SLA related notifications  
    Version: String // Represents the version.(SK)  
    Condition: Optional<List> // A list of validation rule objects to evaluate(by PreProcessor) if this task will be executed or skipped.  
       // Sample Condition Object  
        {  
            Field: String // The name of the field to validate eg: marketplace in case of DMA task  
            Type: ValidationType // Type of Validation (is, isNot)  
            Attribute: String(List) // List of EU Marketplaces in case of DMA  
        }   
     TaskDetails: { // Store specific task details in JSON serializable object  
      //  eg: SIMfolder in case of SIM task or approvalType in case of Approval Task  
       
     }  
}
```
​
We will store task specific fields as **`TaskDetails`** JSON. Sample TaskDetails JSON in case of **SIM task type** will look like:

```
TaskDetails: {   
         
    SIMFolderID: String // Pre-defined SIM folder in which we cut the SIM  
    SIMDescriptionAttributeIDs: List // Inputs(from client inputs) that will be a part of the SIM description template  
    SIMDescriptionTemplateUrl: String // The main content aka description of SIM fetched from S3  
    SIMTitleAttributeIDs: List // Inputs(from client inputs) that will be a part of the SIM title template  
    SIMTitleTemplate: String // SIM Title Template   
  }
```
​
## Task Workflow
This is the workflow that represents a given task in the launch workflow. It consists of the pre-processor, post-processor, the task executor and the choice step that acts on the output of the pre-processor.
​
[image: image.png]​
Source [internal link removed: plantuml.corp]
​
## Pre-Processor
* Each task in the workflow will have a pre-processor, a generic lambda function, responsible for logging `**startTimestamp**` and evaluating pre-conditions through [💬](#comment-14)pre-defined rules or client inputs to decide if the task execution needs to be skipped for a given launch. For eg: Clients can choose to skip the detail page onboarding through Monera.
* The pre-processor sets the "shouldExecute" flag based on these conditions. If true, the task status is updated to 'IN-PROGRESS'; if false, the task is marked as 'SKIPPED', and the workflow proceeds to the post-processor, with all status updates reflected in the `TaskExecutionDetails` table for real-time tracking.
####   
Preprocessor API 
`**shouldExecuteTask\(mandatory\) **`- The preprocessor will fetch the task details from the task definition and decide based on the pre-conditions whether to execute the task or not. If there are no pre-conditions, it will simply execute the task.

```
  
enum StatusCode {  
    NOT-STARTED,      
    IN-PROGRESS,  
    SKIPPED,  
    SUCCESS,  
    FAILED,  
}  
  
PreProcessorRequest:  
 {  
    clientOnboardingID: String // to fetch inputs entered by clients to evaluate pre-conditions  
    taskId: String // used to fetch pre-conditions  
 }  
   
    // Sample Condition Object  
        {  
            Field: String // The name of the field to validate eg: marketplace in case of DMA task  
            Type: ValidationType // Type of Validation (is, isNot)  
            Attribute: String(List) // List of EU Marketplaces in case of DMA  
        }   
  
PreProcessorResponse:  
 {  
    shouldExecute: Boolean // true or false  
    message: String // Error details or message  
    version: String  
}
```
For example, in the above preprocessor request, DMA compliance team will have a record in TaskDefinition of taskType SIM and sample condition object indicates that, do not cut a SIM if launch marketplace is non-EU.
​
## Task Executor 
It is a generic lambda function responsible for executing a given task in the workflow by invoking the task-specific handler. It can be asynchronous depending on whether it has to wait(paused until resumed) until task is complete to move on to the next step i.e the post-processor OR synchronous if it does not have to wait until task is complete to move on to the next step.

```
class TaskHandlerRequest {  
    TaskHandlerRequestContext taskHandlerRequestContext;  
}  
  
class TaskHandlerResponse {  
    StatusCode statusCode;  
    TaskHandlerResponseContext taskHandlerResponseContext;  
}  
  
public interface TaskHandler {  
    TaskHandlerResponse handle(TaskHandlerRequest input);  
}  
  
class [TaskName]TaskHandler implements  TaskHandler {  
  
    @Override  
    public TaskHandlerResponse handle(TaskHandlerRequest input) {  
          
    }  
}
```
Post completion of a task, the respective task-specific handler will send task status to the executor which will then send the `taskStatus` along with any message to the Postprocessor.
​
TaskExecutor will include error-handling mechanisms to address transient failures or unexpected outcomes during task execution. This includes:
* Simple retries for transient failures such as temporary network issues or dependent service unavailability,
* Logging detailed error information to facilitate debugging(optionally, send an alert if this failure is critical or unexpected)
* For asynchronous tasks, especially those processed by message queues or event-driven architectures, configure Dead Letter Queues. DLQs capture failed tasks for later analysis and manual intervention, preventing data loss and help understand the failure patterns
* Triggering alternative paths in the workflow depending on the task and workflow definition.
​
### TaskExecutionDetails Schema
The task execution details schema outlines the specific attributes of tasks running in a workflow, logging their status, timelines, and other critical parameters for effective task tracking. The additionalAttributes field will store other task-specific attributes eg: simID in case of SIM tasks.
​

```
  
  WorkflowExecutionID: String // (Partition Key) Identifies the corresponding workflow execution  
  TaskExecutionID: String // (Sort Key) uniquely identifies task execution within the workflow  
  C[💬](#comment-15)lientOnboardingID: String // Identifier of the launch that this task execution is part of   
  TaskID: String // Identifier for task (PK for the version (GSI))  
  V[💬](#comment-16)ersion: String // GSI   
  StartTimestamp: DateTime // task start time  
  EndTimestamp: DateTime // task end time  
  TaskStatus: StatusCode // (Potential GSI) NOT-STARTED, IN-PROGRESS, SKIPPED, SUCCESS, FAILED  
  TaskToken: String (Optional) // in case of asynchronous task  
  SlaCompliance: SLACompliance // Status of SLA compliance ('Within SLA', 'At Risk', 'Breached')  
  SlaBreachReason: String // Message details  
  ResolutionETA: DateTime // ETA provided by task owner  
  Message: String // Runtime details about the task   
  AdditionalAttributes: Map <String, Variable> // (Optional) these will be specific to each task  
                    
```
​
Sample additionalAttributes in case of SIM task can be:

```
additionalAttributes: {  
   SIMID: String  
}
```
additionalAttributes in case of other task types can be found in Appendix [Quip doc 3HwnA0y5rvSb: Launch Orchestrator LLD Data Schemas]
## Post-processor
Each task will have a post-processor after it, responsible for logging the task status and  **`endTimestamp`** for each task execution. This will also be a generic lambda function, it will help us calculate the time taken by the task owner to complete the task. If needed post processor can be used to [💬](#comment-17)store/process response from certain tasks.
​
## Additional DB required for asynchronous task types for Listener Mechanisms
In the case of asynchronous tasks where we need to wait for callback to resume the paused task workflow at the task executor, we will use a callback listener for each of these tasks. The async tasks could be SIM, Approval, Plugin and UserInteraction tasks
​
### **SIM Tasks**
Let’s take an example of async SIM task, as soon as the task executor invokes the SIM task handler to perform the task, it also logs a `taskToken` in the `TaskExecutionDetails` DB and enters paused state. After the completion of the task (i.e SIM [💬](#comment-18)resolution) the callback listener will fetch the `taskToken` from the `TaskExecutionDetails` DB and resume the paused task executor.
​
**Example async SIM task flow**
​
[image: image.png]​
Source [internal link removed: plantuml.corp]
​
As a given launch will generate multiple SIMs, so we need a separate table that indexes on the SIMID as the PK as opposed to the `TaskExecutionDetails` schema where the SIMID will be stored as metadata(additionalAttributes).
​
We will create a new table with SIM ID as PK and the taskExecutionID. This will help in efficient querying based on SIM ID to check for a resolved SIM and then fetch taskToken based on taskExecutionID.
​
**SIMTasks Schema**
​

```
{  
    SIMID: String  
    taskExecutionId: String  
}
```
​
### [💬](#comment-19)Approval Tasks
Similarly, in the case of approval tasks, we will have to wait until approvals are met to resume the task workflow. In this case approval engine[LLD [Quip doc tzS6A2FardeZ: Approval Engine LLD WIP]] and orchestrator will have a common `Approvals` DB where
* We will enable **DynamoDB Streams**.
* The approval listener reads the data from the stream record and checks if the overallApprovalStatus has changed to 'APPROVED'
​
[image: image.png]​
**Approvals Schema\([💬](#comment-20)Needs alignment with approval engine\)**

```
    TaskExecutionID: String   
    ApprovalType: ApprovalType // STANDALONE or COMPLIANCE  
    OverallApprovalStatus: StatusCode // APPROVED, PENDING, REJECTED_WITH_NO_ACTION or REJECTED_WITH_ACTION  
    <ApprovalId>: Map key // Approval id in amazon approvals for the approval created for the onboarding  
       {  
           <ApproverId>: Map Key // approver id  
              {  
                  displayName: string  
                  status: // APPROVED, PENDING, REJECTED  
              }  
       }   
    
```
​
### User Interaction Tasks
We will have a DynamoDB table, `UserInteraction` to track user interactions. Each record in this table will represent single interaction, with fields such as clientOnboardingID, formSubmission, timestamp.
 * DynamoDB Streams will be enabled on this `UserInteraction` table. This feature will capture all modifications to items in the table in real-time (INSERT and UPDATE)
​
[image: image.png]​
#### UserInteraction Schema

```
 TaskExecutionID: String  
 UserInputs: Map  
 
```
​
## [💬](#comment-21)SLA Tracker
Each task owner will define an SLA (in hours/days) for every task they register.
* The SLA tracker will continuously monitor the execution of the workflows and filter out the in-progress tasks to ensure SLA by using the pre-defined SLA value and the task start time value.
* The SLA tracker will be periodically triggered with scheduled events using AWS EventBridge. The interval for the event can be any static value in hours.
* To send periodic reminders to taskOwners -
 * SLA Tracker updates PercentTimeRemaining(calculated based on time remaining until deadline), it checks against each interval in NotificationIntervals. When the remaining time crosses an interval threshold and the corresponding flag in NotificationsSent is false, a notification is triggered. After sending a notification for an interval, the corresponding** flag in NotificationsSent is set to true **to avoid repeat notifications. This will allow for flexibility in defining the intervals and can be adjusted as per specific requirements.
* The tracker will also be used for detecting SLA violating tasks to notify owners using emails. It will send emails at regular intervals mentioning that SLA is breached and will request a resolution ETA from the task owner.
​
[image: newsla.png]​
​
​
​
### API Contract
**`evaluateSLA api`**``- This will identify SLA violating tasks based on sla Threshold. It will evaluate SLA and we will setup AWS Eventbridge to trigger SLA evaluation lambda on regular intervals. After evaluating, the response SLACompliance will be stored in the `TaskExecutionDetails` DB showing if the task is Within SLA, At Risk or has Breached SLA.

```
          
evaluateSLARequest:  
    {  
        taskExecutionId: String // Unique Identifier for the onboarding  
        TaskId: String  
     }     
          
evaluateSLAResponse:  
     {  
  
        SLACompliance: StatusCode // Status of SLA compliance ('Within SLA', 'At Risk', 'Breached')  
        additionalAttributes: { (Optional) // only in the case of compliance approvals as the approvers are not fixed like the other task types  
        [💬](#comment-22)taskApprovers: [ // approvers whom we need to send SLA notifications  
            {  
                owners: ["team-A", "team-B"]  
                dueDate: "10-02-24",  
            },  
            {  
                owners: ["team-C", "team-D"]  
                dueDate: "10-02-24",  
            }  
        ]  
    }  
     }
```
​
**`sendSLANotification API `\-  **We will send notifications to teams for tasks nearing and past SLA

```
    sendSLANotificationRequest:  
          
        taskId: String  
        clientOnboardingId: String // Unique Identifier for the onboarding  
          
    sendSLANotificationResponse:  
          
        status: StatusCode  
        NotificationsSent: List // A List of booleans indicating whether notifications for each interval have been sent.  
        message: String // Details about SLA notification
```
​
## Appendix
### All Tasks Definition
#### Plugin Task Definition

```
  
   // other generic attributes like taskId, ownerEmail, etc  
     
 TaskDetails: {   
   
   PluginDeploymentStrategy: {   
        stage: String  
   }  
   PluginResources: {  
    stage: {  
        region: String { // eg: beta Aws region  
            LambdaARN: String // Represents the function to invoke in beta  
            RoleARN: String // Execution IAM role for the beta lambda function  
            SNSARN: Optional<String> // For Async callback when the response is ready in beta  
          }  
        }  
   }  
  
   PluginInputAttributes: List<String> of inputs expected by the plugin  
   OutputAttributes: String (List of outputs expected from the plugin) //optional  
   ConfigIdentifierKey: String (Unique identifier to fetch a particular config instance; used for Get API)  
}  

```
​
#### Notification Task Definition

```
  
   TaskID: String (PK) // Unique identifier for task eg: TaxNotification  
    ...  
    // other generic attributes  
      
    TaskDetails: {   
     
    EmailTitleAttributeIDs: List // Inputs that will be a part of the email subject   
    EmailSubject: String // eg: Description of sub workflow task  
    EmailBodyAttributeIDs: List // Inputs that will be a part of the email body   
    EmailBody: String   
 }
```
​
#### Approval Task Definition

```
TaskID: String (PK) // Unique identifier for task eg: TaxApproval  
    ...  
    // other generic attributes  
      
    TaskDetails: {   
      
    approvalType: StatusCode // STANDALONE or COMPLIANCE  
    templateId: String (Optional) // in case of Standalone  
    templateAttributes: List (Optional) // in case of Standalone  
    approversList: List (Optional)   
      
}
```
​
#### User Interaction Task Definition

```
  
   TaskID: String (PK) // Unique identifier for task eg: BRDInputs  
    ...  
    // other generic attributes  
      
    TaskDetails: {   
     
    InteractionType: InteractionType // (CLICK, SUBMIT, CHECKBOX ) Type of user action in the UI (e.g., button click, form submission)  
      
}
```
​
Open Questions
​
* [Quip doc fGZ9EAMFFkX]Hesham Darwish [Quip doc fGZ9EAMFFkX] In cases, where SLA was breached, Task owner should be able to provide an ETA for task completion
 * We will request an ETA from the task owner if the SLA is breached
* Skip existing task, eg: FRK automation will be a plugin in the workflow, they might want to complete this task outside of the workflow and skip the plugin task
* Clients should be able to pause the workflow
* How do we store information for Metrics? Are we measuring time per workflow or per task? How can we provide the metrics on how long Client input took, how long accounting ARD approval took or how long TRD creation took, etc?
 * Will come up with a separate doc for metrics strategy
* How can task owners define how the response is shown in LA console?
 * Wil have UI templates per task types
* Can the preprocessor act on the output of other tasks? or will it need to(do we have a use-case)?
 * yes preprocessor will have access to output of other tasks
​


## Comments

### Comment Thread 1 {#comment-1}

> Launch Orchestrator LLD - Data Schemas

Felipe Diaz: Is it possible to have another task to track manual actions (not linked to SIM tasks)? 

Maybe this discussion goes in another review

### Comment Thread 2 {#comment-2}

> SLA: Refers to the predefined and agreed-upon timeframes outlined in a Service Level Agreement (SLA). These timeframes set expectations for the completion of specific tasks, responses to inquiries, or resolution of issues between a service provider and a customer.

Juan Carlos Castellanos de la Cruz: SLA only measures calendar time duration, what about effort measurement?

Aditi Shukla: As part of the orchestrator, we are only focused on the calendar time duration for measurement, correct me if I am wrong https://quip.com/fGZ9EAMFFkX

### Comment Thread 3 {#comment-3}

> SLA: Refers to the predefined and agreed-upon timeframes outlined in a Service Level Agreement (SLA). These timeframes set expectations for the completion of specific tasks, responses to inquiries, or resolution of issues between a service provider and a customer.

Juan Carlos Castellanos de la Cruz: SLA only measures calendar time duration, what about effort measurement?

Aditi Shukla: As part of the orchestrator, we are only focused on the calendar time duration for measurement, correct me if I am wrong https://quip.com/fGZ9EAMFFkX

### Comment Thread 4 {#comment-4}

> The console will support IAPApple, IAPGoogle, and Web launch product types

Hesham Darwish: Nit: Need to callout that we will support Subscriptions IAP Apple , IAP google, and Web(Amazon) Subscriptions in 2024. There are ALC IAP too so its important to be clear

Aditi Shukla: Sure, let me add it here

### Comment Thread 5 {#comment-5}

> acquisitionChannel

Alex Perez: is this optional?

Aditi Shukla: Umm, I don't think so

### Comment Thread 6 {#comment-6}

> WorkflowExecutionID

Prashant Brahme: Will there be some way to identify the latest execution?

Aditi Shukla: yes, we can have a isLatestExecution boolean Attribute

Phyllis Jin: Should we move the `version` attribute here? And maybe we don't need the `isLatestExecution` boolean?

Haoji Wang: Is isLatestExecution same as isLatestVersion? will these use same function to check for latest?

Aditi Shukla: Added IsActiveExecution as an attribute and version as a local index

### Comment Thread 7 {#comment-7}

> WorkflowStatus

Felipe Diaz: What should be final status of a execution that was retried?
👍 1

Phyllis Jin: It would be helpful if we could list some use cases:

1. Happy case

2. Client edit input, and re-execute

3. Dependency/Plugin issue and stopped/paused

Juan Carlos Castellanos de la Cruz: what's the reason for skipped? under which scenarios this can happen?

Aditi Shukla: my bad, skipped in not a case here, it is only for task execution, removing

Phyllis Jin: We could dive deep into this: What about client cancelled the request, or they updated and generated a new version. How should we identify these status

Aditi Shukla: Let's discuss

>> It would be helpful if we could list some use cases:

1. Happy case

2. Client edit input, and re-execute

3. Dependency/Plugin issue and stopped/paused

---

2. will be covered in the edits LLD

3. These retries will be a part of task execution(step functions)

### Comment Thread 8 {#comment-8}

> Launch Workflow

Hesham Darwish: Highlevel question - how will the launch workflow manage dependencies for tasks?
👍 1

Aditi Shukla: These will be defined in the state machine, we can define tasks to be run in parallel or sequential

Ref: https://quip.com/HSoPALk3THFN

### Comment Thread 9 {#comment-9}

> BRD creation

Phyllis Jin: NIT: Is BRD creation part of the Launch Workflow? Or it is the pre-requisite

Aditi Shukla: It is going to be a UI task(part of the workflow)

### Comment Thread 10 {#comment-10}

> TaskTypeRegistry Schema

Alex Perez: Should this have something like a domain field? Like BRD, Tax, Accounting, UAT. So you can track how much time is spent on this group of tasks.

Aditi Shukla: We will come up with a strategy for metrics once we have the product requirements regarding and will update the schema accordingly

### Comment Thread 11 {#comment-11}

> SLAEmailTemplate: String

Phyllis Jin: NIT: Not sure how large the template could be, but you could store it in a S3 bucket and use its ARN as reference here
👍 2

### Comment Thread 12 {#comment-12}

> SLAEmailTemplate

Felipe Diaz: is the template mandatory? can we have a generic template for all tasks in case task owners wanted to use a generic template offered from the framework?

Aditi Shukla: Yeah, needed to sync on this Hesham. IMO, we can go with a generic template

Hesham Darwish: agree that we should go with a generic template offered by default
👍 1

### Comment Thread 13 {#comment-13}

> otificationIntervals: List

Phyllis Jin: Maybe Out of Scope: What if BST missed the SLA? How do we plan to send notification

Aditi Shukla: We have SLA tracker APIs which will send emails, discussed below
👍 1

### Comment Thread 14 {#comment-14}

> pre-defined rules or client inputs

Alex Perez: can this include the output of other tasks?

Aditi Shukla: The pre-processor will have access to the output of the other tasks
👍 1

### Comment Thread 15 {#comment-15}

> lientOnboardingID

Prashant Brahme: Shouldn't there be a reference in here for the workflow execution id?

Aditi Shukla: yes, I think I missed it

### Comment Thread 16 {#comment-16}

> ersion: String // GSI

Nitish Sekar: NIT: You could elaborate on what the GSI would be. i.e. is version the only attribute, or would it be the sort key with another attribute (like taskID) as the partition key for the index.

Aditi Shukla: Yep, added it

Felipe Diaz: I agree with Nitish, it makes more sense to me having the version as part of the SK instead of a GSI

### Comment Thread 17 {#comment-17}

> store/process response from certain tasks.

Alex Perez: How can task owners define how the response is shown in LA console?

Aditi Shukla: We will have taskType specific UI templates to show the responses on the UI

### Comment Thread 18 {#comment-18}

> resolution

Phyllis Jin: minor: are we only caring the resolution? What if BST said request rejected and resolve the SIM?

Aditi Shukla: The SIM will have actions(with an SLA) which the team will have to complete before they can resolve it.

### Comment Thread 19 {#comment-19}

> Approval Tasks

John Wang: How does edit of onboarding impact this task? Does it reset the task status to pending or create a new task?

Aditi Shukla: Not in scope of this doc, but it might need some checks depending on what was edited

### Comment Thread 20 {#comment-20}

> Needs alignment with approval engine

Felipe Diaz: We need to align here, the schema below is missing some fields. Also approvalsDb will have a map to store approvals by task
👍 1

### Comment Thread 21 {#comment-21}

> SLA Tracker

Hesham Darwish: How do we store information for Metrics? are we measuring time per workflow or per task? Im trying to understand how can we provide the metrics on how long Client input took, how long accounting ARD approval took, how long TRD creation took, etc?

Phyllis Jin: My understanding the SLA tracker is only to notify BST as remainder. For metrics emitting, we should count on records in TaskExectuionDetails and WorkflowExecutionDetails tables

### Comment Thread 22 {#comment-22}

> taskApprovers

Felipe Diaz: Maybe mention that this is an special attribute we need for the case of compliance defintions because the approvers are not fixed like the other task types
👍 1


### Other Comments

> Thread 1

Prashant Brahme: Let's say for a launch we have 10 unique taskIDs and I want to fetch a list of all 10 tasks and their corresponding statuses to display on the Console for wflow visualization. How would we do that using this schema?

Maybe explain what this taskExecutionId would look like? Is it like some combination of taskID+version?

Aditi Shukla: To fetch the 10 tasks, we can use clientOnboardingId as query input and potentially filter by a specific taskExecutionId if needed. We can have a isLatestExecution to fetch the latest run of launch. Also mentioned taskStatus as a Potential GSI, so we can leverage that

Prashant Brahme: How do we get the taskExecutionId? Let's say this is an API that is being called from the FE to visualize the workflow (list of tasks) real-time. How does the FE get the taskExecutionId?

---

> Thread 2

Phyllis Jin: Curious why we need version for WorkflowRegistry?

---

> Thread 3

Felipe Diaz: Is there a reason to name it Swayam plugin task and not a generic task name like Plugin task only?
👍 1

Juan Carlos Castellanos de la Cruz: +1

Phyllis Jin: Maybe a dumb question, are we going to reuse/redirect to Swayam v2 UI in LA?

Bhubaneswar Bisi: Even though we would reutilize the existing service plugins. Lets remove the reference of Swayam from the plugin.

Aditi Shukla: Sure Bisi

---

> Thread 4

Phyllis Jin: same here. Curious why we want to track the version for task definition?

---

> Thread 5

Hesham Darwish: Not sure if that is a good example for skipping - I think using Monera as the detail page is a better example for a task that could be skipped

Aditi Shukla: Yeah, I meant through the console, but it can be misleading.

Sounds good

---

> Thread 6

Felipe Diaz: In Swayam we have an attribute to register what business inputs a plugin will receive during execution, are we planning to have something similar for the tasks? or are we always passing all the business inputs to the task execution?

Aditi Shukla: For the different tasks, at the time of task registration, we will have ask them for required attributes(eg: input attributes which will be a part of the standalone approval template) and then they can access the those inputs.

---

> Thread 7

Deepika Balam: why we want to track the version for the task type Registry? as it will only have details of the execution methods.

Aditi Shukla: yeah, will not sort based on version. version will only be updated

---

> Thread 8

Phyllis Jin: Minor suggestion here: After Task Executor complete the action, no matter what status is it. The TaskExecutor could notify PostProcessor to log the status and timestamp. By doing that, you will found the system diagram may be simplified little bit as only pre/post processor has access to the ExecutionDetailsDB

---

> Thread 9

Felipe Diaz: why is the interaction type so detailed? could we have an interaction type more generic like FORM_SUBMISSION, and wait until the product line submits the form with all the data we need?
👍 1

---

> Thread 10

Phyllis Jin: Is this attribute redundant with taskStatus?
👍 1

---

> Thread 11

Phyllis Jin: It would be more readable if we add a number to each step to represent the sequence

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | XVUaA1gibdMq |
| Quip doc | cY88Akqd5x2p |
| Quip doc | tzS6A2FardeZ |
| Quip doc | fGZ9EAMFFkX |
