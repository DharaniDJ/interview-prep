# Launch Orchestrator LLD - Task Types

| Field | Value |
|---|---|
| Type | Quip document |
| ID | cY88Akqd5x2p |
| Project | RAGAS gate (linked) |
| Words | 7047 |
| Depth | 2 |
| Found from | linked from 1tafAnci9zzV |

## Outline

  - Glossary
  - Overview
  - References
  - High Level View
- 1. [💬](#comment-1)SIM Ticketing Task
  - Service Owned SIM tasks
  - SIM Task Handler
  - [💬](#comment-11)Client Owned SIM tasks
  - Programmatic threat model [wiki: IssueManagement / SIMTicketing / ProgrammaticThreatModel]
- 2. Approval task
  - Approval Rejection Scenarios
- 3. User Interaction Task
- [💬](#comment-26)4. Service Invocation Task (Plugin)
- 5. Notification Task
  - Notification Task Handler
  - Task Handler Implementation
- APPENDIX
  - 1. Plugin Task
  - Plugin API Contract
  - `configureFeatures API \(mandatory\)`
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
  - Comment Thread 27 {#comment-27}
  - Comment Thread 28 {#comment-28}
  - Comment Thread 29 {#comment-29}
  - Comment Thread 30 {#comment-30}
  - Comment Thread 31 {#comment-31}
  - Comment Thread 32 {#comment-32}
  - Other Comments

## Content

​
### Glossary
* **BRD/TRD/ARD:** Business/Tax/Accounting requirement documents.
* **SLA**: Refers to the predefined and agreed-upon timeframes outlined in a Service Level Agreement (SLA). These timeframes set expectations for the completion of specific tasks, responses to inquiries, or resolution of issues between a service provider and a customer.
* **Task Owners**: The teams that are responsible for completion of the task. They will receive notifications for nearing SLA and SLA violations. Eg: FRK team is the task owner for the Accounting Onboarding task.
* **IAP**: In-App Purchase refers to the ability for users to buy digital goods, services, or features within the application.
* **SOR**: Seller of Record is the legal entity or party responsible for completing a sales transaction. This entity is accountable for fulfilling the order, including invoicing, collecting payments, and ensuring compliance with local regulations.
* **STANDALONE**: Approvals created from pre-defined templates
* **COMPLIANCE**: Approvals created from compliance definitions
​
### Overview
Currently, tasks related to compliance, non-DA onboarding, prerequisite setup, and UAT for subscription launches are inadequately captured, leading to a lack of insights and an inability to track timelines. This results in significant time and effort invested in addressing client requests, requiring coordination across multiple teams. The launch orchestrator aims to orchestrate different types of tasks, define individual tasks, their ownership, and capture timeline metrics to execute them.
​
ScopeThis document outlines the workflow and capturing timeline metrics for various task types and eventing logic for asynchronous task workflows. The task types covered are:
* Sim Task: Streamlines manual operations by organizing SIM cuts to specific folders and tracking their resolution.
* Approval Task: Facilitates creation and management of Amazon Approvals using templates or compliance definitions, requiring manual verification.
* Plugin Task: Supports integration with external systems via Plugins, a plugin is simply a thin wrapper on top of external API to translate orchestrator inputs into the API inputs.
* Client Action Task (UI step): Engages clients through UI interactions for tasks dependent on client input.
* Notification Task: Uses email templates to send notifications to task owners, enhancing communication.
​
### References
* Launch Orchestrator HLD: Launch Workflow Orchestration Framework [Quip doc XVUaA1gibdMq]
* Please refer to the Data Schemas LLD for the Launch Workflow, Task Workflow and Task (registration and execution) schemas: Launch Orchestrator LLD - Data Schemas [Quip doc 3HwnA0y5rvSb]
​
### High Level View
​
[image: image.png]## ​
## **1. [💬](#comment-1)SIM Ticketing Task**
​
This is to be used for the tasks where we need to cut a SIM to a pre-defined folder and track resolution. Typically all the manual steps require SIM cuts, so this task type will help streamline them.
SIM tasks can be owned by service owners(**Service Owned SIM tasks**) eg:
* Cutting a SIM to the DMA team to notify about the onboarding request(`**synchronous** aka non-blocking`)
* Cutting a SIM to the Tax Compliance team to notify them about the SOR that is selected by the Business and their launch date for the tax team to plan ahead to support approvals(`**asynchronous** aka blocking\)`
SIM tasks can be owned by clients too (**Client Owned SIM tasks**) eg:
* **[💬](#comment-2)MerchantID** creation, here clients will need to create merchant and to track this task if we decide to cut a SIM to the client, dynamic data will be required as each client will have their own SIM folder, and permissions cannot be granted to LA team at run-time
We will explore each of these tasks below.
​
### Service Owned SIM tasks
These SIM tasks simply have static data like folder details and permissions which are required just once(at the time of SIM task registration) to cut SIM by LA team. We have two types of tasks here:
* Asynchronous - We wait for the SIM to resolve before moving on to the next task
* Synchronous - We do not wait for the SIM to resolve before moving on to the next task
There are two different implementation approaches to consider here.
​
**Approach 1 \(Recommended\)**
​
We can define both the tasks flows as asynchronous and handle the Synchronous tasks when we define dependencies in state machines.
​
**Flow for [💬](#comment-3)asynchronous SIMs**
​
[image: image.png]Source [internal link removed: plantuml.corp]
​
​
The [💬](#comment-4)SIM Task Handler retrieves relevant information like the folder, [💬](#comment-5)SIM template(from S3 bucket) and cuts a SIM and stores the [💬](#comment-6)taskToken for the task in the `TaskExecutionDetails` DB. In the **async** flow we pause the workflow and wait for SIM resolution to resume and update endTimestamp. The taskToken will be used to resume the workflow.
​
The `SIMResolution` SNS topic is notified when any SIM in the folder is resolved. The SIM callback listener subscribes to this SNS topic. Whenever a message is published to this topic, it adds it to the SQS which triggers the listener. Upon receiving a message, the listener extracts the relevant data from it. The listener fetches the taskToken and resumes the paused workflow based on the message content. The listener will include error handling mechanisms to act on any issues that arise during processing.
​
[💬](#comment-7)**Approach 2**
​
We define different flows for async and sync tasks. More details in appendix [Quip doc cY88Akqd5x2p: Launch Orchestrator LLD Task Types]
​
​
**Permissions needed to cut a SIM:**
* The [💬](#comment-8)task owner needs to add our SNS Topic as a watcher in their SIM folder.
* The task owner needs to add permissions(both beta & prod) for us as resolvers(so that we can resolve the SIM in future if needed) and customers(so that we can cut the SIM) in their parent folder
* [💬](#comment-9)Failures are not considered in SIM cut manual steps as they should be thoroughly completed. We expect any back and forth to occur in the SIM and that when the SIM is resolved that it implies that there is no action.
​
### SIM Task Handler 
**`SIMCut `**- This would be a function that simply pulls in SIM cut details from the [💬](#comment-10)data stores. It will generate the SIM based on the details from the taskDefinition schema and then cut the SIM to the specific task owner.
​

```
RequestBody:  
{  
    taskExecutionID: String // Use taskExecutionID to fetch the taskId  
          // then Use taskId to fetch details from task definition table to cut sim  
 }  
  
Reponse:  
{  
   status: statusCode // SUCCESS or FAILED   
   taskToken: <Optional>String // to be used in the response for async calls   
   Version: String    
}
```
​
Expected SNS Message:

```
{  
  statusCode: String   
  simResponseContext: {  
     message: String   
    isResolved: boolean   
    taskToken: String   
  }  
  additionalResponseAttributes: Map<String, Variable> // Optional
```
​
### [💬](#comment-11)Client Owned SIM tasks
It is not [💬](#comment-12)feasible to track these tasks by cutting the SIMs to clients as dynamic data will be required in this case as each client will have their own SIM folder, and permissions cannot be granted to LA team at run-time. To enhance the tracking and management of client owned SIM tasks, the following solution is proposed:
* Creation of [💬](#comment-13)Proxy SIMs:
 * We create a proxy async SIM in our [💬](#comment-14)internal LA folder for each Client-owned SIM task. This proxy SIM serves as a placeholder to track the task's progress.
 * Each SIM will have information, such as task description, expected completion timeline, etc After cutting the SIM, we will stay in paused state until the task is completed and then resolve the SIM.
* [💬](#comment-15)[💬](#comment-16)Client Notification
 * Upon creation of a proxy SIM, an email will be sent to the client. This email will inform them that they can initiate the task. It will have information, such as task description, expected completion timeline, etc
We will be able to track the start and end time of this task through the SIM but if we want to record the actual start time, in the email we can mention in the email about [💬](#comment-17)acknowledging the start of the task through a button click on the console.
 * The console will have a dedicated button for each Client-owned SIM task.
 * When the client starts the MerchantID creation process, they are required to click this button on the console.
 * [💬](#comment-18)The button-click action will capture and log timestamp, marking the actual start of the task.
### Programmatic threat model [wiki: IssueManagement / SIMTicketing / ProgrammaticThreatModel]
**THREAT: Exposure of sensitive ticketing data in logs**
We are not logging any plain text
**THREAT: Exposure of sensitive ticketing data in cache or persistent data store or LLM**
We have SIM description templates stored in S3, please let us know if there is an issue with this and suggest potential alternatives
**THREAT: Exposure of ticket data via a non-ticketing website**
Only SIM Id, we will not be pulling any data in our website
**THREAT: Data Exceeding Highly Confidential Classification Entered in Tickets**
There will be no critical or restricted data
## 2. Approval task
This is to be used for the tasks where we need to create Amazon Approvals for pre-defined templates or through compliance definitions. This task type will be used when manual intervention is required for verification and corresponding approval/rejection. The Orchestrator will invoke the approval engine to create [💬](#comment-19)STANDALONE or COMPLIANCE approval requests.
​
* The `ApprovalsTaskHandler` retrieves relevant information like approval template information(in case of STANDALONE), list of approvers and invokes the Approval Engine (Please refer: Approval Engine LLD \(WIP\) [Quip doc tzS6A2FardeZ])
* **Approval Engine **will create approvals and send them for approvals. It will pass the overall Approval Status to the orchestrator. This is where the approval listener will come into action. The Approval Listener will be triggered once all approvals are met.
​
[image: image.png]​
Source [internal link removed: plantuml.corp]
​
#### Approval CallBack Listener Mechanism
Process Flow for Handling 'Approval Approved' Change with DynamoDB Trigger:
* We will have a DynamoDB table **`Approvals`** that stores approval requests and their statuses. Each record in the table represents an approval request with fields like clientOnboardingId, approvalID, approvalType, and overallApprovalStatus
* We will enable **DynamoDB Streams** on this table. We will capture item-level changes in this table when there is an UPDATE operation, and push the changes to a DynamoDB stream. We will then access the change information through the DynamoDB Streams API.
* Whenever there is a change in the overallApprovalStatus field in Approvals table. A new stream record is written to reflect that an item has been updated in `Approvals` table. The new stream record triggers the approval listener.
* The approval listener reads the data from the stream record and checks if the status has changed to 'APPROVED'
* Once the Listener identifies an 'APPROVED' change, it will resume the task execution.
* The [💬](#comment-20)PostProcessor will then log the task status and endTimestamp.
**Reference [AWS docs: Streams.Lambda.Tutorial]**
​
### Approval Rejection Scenarios
* The case where we receive REJECTED_WITH_ACTION as the overallApprovalStatus will be explored in the LLD for edits as there might be some edits required in the client inputs, this might require re-run of workflow or taking alternate paths.
* In the case of REJECTED_WITH_NO_ACTION, we can jump to a SIM task step and wait until someone from the client support teams resolves the SIM manually.
​
**[💬](#comment-21)Approvals DB**

```
  
 taskExecutionId: String   
    approvalType: ApprovalType // STANDALONE or COMPLIANCE  
    overallApprovalStatus: StatusCode // APPROVED, PENDING, REJECTED_WITH_NO_ACTION or REJECTED_WITH_ACTION  
    <ApprovalId>: Map key // Approval id in amazon approvals for the approval created for the onboarding  
      {  
           <ApproverId>: Map Key // approver id  
              {  
                  displayName: string  
                  status: // APPROVED, PENDING, REJECTED  
              }  
      dependencies: [string] // in case of compliance approvals, empty for STANDALONE          
      }          
```
​
#### Data Schema \(TaskDefinition table\) - Approval Task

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
The ApprovalTaskHandler will call the approval engine which will create approvals and send them for approval. All APIs are explored in Approval Engine LLD \(WIP\) [Quip doc tzS6A2FardeZ]
​
## **3. User Interaction Task**
This task type is to support tasks that involve dependency on clients by their interactions through the LA Console. Some example use cases for [💬](#comment-22)User Interaction Task[💬](#comment-23)are:
* Clients using the LA Console to select features on the BRD.
* Input collection (current Swayam UI) to configure DA/ non-DA systems.
​
​
[image: image.png]​
Source [internal link removed: plantuml.corp]
​
​
* The Task Executor fetches the `UITaskHandler` details like handler ARN, IAM role and invokes it. The handler stores the taskToken in the `TaskExecutionDetails` table for the task. Currently, the handler’s responsibility is to just store the task token but there might be future use-cases which can be taken care of by the handler. The Task Executor at this point enters pause state.
* As soon as it enters pause state, the task status becomes `IN-PROGRESS`. The Console polls the task status and once it gets an “InProgress” response, the inputs sections on the [💬](#comment-25)console will be enabled and client will be able to enter inputs and submit them.
The UI will capture the user's submit action, typically through a form submission or a button click. When this action occurs, the frontend will send a notification or a message to the backend system.
​
**Event Triggers Listener**
​
This listener is required to check for UI task completion.
* Once the predefined event (like form submission or button click) occurs in the UI, the listener detects this action eg: a user submits the BRDInputs for a particular launch on the UI
* The listener fetches the taskToken from the ExecutionDetails table and resumes the workflow
​
## **[💬](#comment-26)4. Service Invocation Task (Plugin)**
This task type will help support tasks that interact with external systems(APIs) through Plugins. A plugin is simply a thin wrapper on top of your API to translate orchestrator inputs into your API inputs. To integrate and work well with several amazon systems and services (For eg: Commerce, Regen, Tax, Payments). We are using the plugin design as well as the existing plugins for certain tasks. (Refer to: Swayam Plugin Design [Quip doc CbumALEUzzdb])
​
Launch Orchestrator expects systems to host their custom logic using plugins and the framework will facilitate invoking them in a federated way.
* The Task Executor fetches the task handler details like handler ARN and invokes it.
* The Service Invocation Task Handler retrieves relevant information, like the lambda ARN, IAM role, payload attributes and invokes the plugins.
* We will use the same listener mechanism as defined earlier in SIM task types(More details in appendix [Quip doc cY88Akqd5x2p: Launch Orchestrator LLD Task Types])
​
## 5. Notification Task
**Notification task **is a synchronous task. As the name suggests, this type will be leveraged for tasks where we need to send [💬](#comment-27)email notifications to task owners using pre-defined email templates.
​
For eg: [💬](#comment-28)Notifying Tax team about the launch details (timelines, SOR) for a given business at the time of DA intake so that they can plan well ahead to support compliance approvals. Here the Task Executor will operate in a manner where the task is expected to be completed in a single, continuous process without waiting for any callbacks.
* The Task Executor receives information about the task, including its invocationType (eg: it's a synchronous notification task) and relevant details (like recipient email, email template, etc.).
* It begins processing the task, using the provided task details to construct the notification (e.g., an email or an SMS).
* It then sends out the notification using the appropriate channel(mostly emails or push notification).
* Since the task is synchronous, the Task Executor will expect an immediate response from the notification handler after it sends the notification.
* Upon successful completion of the notification, the post processor updates the task's status to 'SUCCESS ' and records task end time.
#### [💬](#comment-29)Data Schema \(Task Definition\)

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
### Notification Task Handler
​
**`SendNotification`**: This will be a function that sends the email to the owner based on the generated email. This will be invoked through the step function. Users will be notified whenever there is any action needed from them and with any major progress to their launch.
​
Request Body:

```
{  
   taskExecutionID: String // Unique Identifier for the onboarding  
    
}
```
Response:
​

```
{  
   status: StatusCode // SUCCESS or FAILED  
   
   message: String // Other details/error   
}
```
​
**`generateNotification`** helper function generates an email based on the attributes and template provided from data store.
​
### Task Handler Implementation
Task Executor: Lambda
Task-specific handler: Lambda
​
* Executor Lambda: This Lambda function receives input from the Step Functions state machine, including a handler ARN for the specific Task Handler Lambda and necessary payload as input it needs to invoke.
* Task Handler Lambdas: These will be individual Lambda functions designed to perform specific tasks.
​
Requirement:
​
Task Handler ARN
Task Handler IAM role
​
The Executor Lambda needs permission to invoke the Task Handler Lambdas. Attach a policy to the Executor Lambda's execution role that allows it to invoke other Lambda functions.
​
## APPENDIX
​
### 1. Plugin Task
Plugin Task Definition:

```
  
   // other generic attributes like taskId, ownerEmail, etc  
     
 TaskDetails: {   
   
   PluginDeploymentStrategy: {   
        stage: String  
   }  
   PluginResources: {  
    stage: {  
        region: { // eg: beta Aws region  
            LambdaARN: String // Represents the function to invoke in beta  
            RoleARN: String // Execution IAM role for the beta lambda function  
            SNSARN: Optional<String> // For Async callback when the response is ready in beta  
          }  
        }  
   }  
  
   PluginInputAttributes: List<String> of inputs expected by the plugin  
   OutputAttributes: String (List of outputs expected from the plugin) //optional  
   ConfigIdentifierKey: String (Unique identifier to fetch a particular config instance; used for Get API)  
}  

```
Currently, in Swayam we have Devo and Prod Onboarding workflows, where we invoke the plugins in a sequence with the help of different state machines(devo and prod). With this task, we will be decoupling that mechanism and invoke the plugins individually.
### Plugin API Contract
### **`configureFeatures API \(mandatory\)`**
The configureFeatures API can be used in two modes:
* `deployToAll` - This can be used to create and deploy configs on the system end.
* `deployToOneBox` - This can be used to deploy configs on a temporary one box environment to reduce blast radius. Systems can then run tests on their end on this one-box environment before deciding whether they want these configs to go live.
#### Request Object

```
"PluginRequest": {  
    "pluginInvocationContext": { // Most of the information in the context can be used for logging and debugging purposes.  
        "launchInstanceID": String, // a unique hash value generated when client begins their onboarding to identify the onboarding instance.  
        "businessAccount": String, // name of the business account created on the Swayam UI (eg: Music, DSB, Prime)  
        "onboardingCreationDate": String, // date when onboarding is started  
        "onboardingCreator": String, // alias of the requester  
        "taskToken": String, // to be used in the response for async calls  
        "pluginID": String, // uniqueID that a plugin defines during onboarding  
        "onboardingVersion": String // this version is updated after client modifies inputs on the UI  
        "invocationType": String // sync or async or hybrid; to be defined in plugin contract  
        "checksum": String // optional parameter which would be sent if client has updated existing inputs  
    },  
    "clientInput": { // this is a well-defined mapping between a plugin and inputs that it expects  
        "attribute1": "attributeValue",  
        "attribute2": "attributeValue",  
        "attribute3": "attributeValue",  
        ...  
        ...  
        ...  
     },  
    "mode": String // deployToOneBox or deployToAll  
    "stage": String // beta, prod  
}
```
​
#### Response Object

```
"PluginResponse" : {  
    "statusCode": String   
    "responseContext": {  
        isSuccessful: boolean   
        launchInstanceID: String // a unique hash value generated when client begins their onboarding to identify the onboarding instance.  
        message: String // Exception Details on Failure  
        taskToken: String // Will be used by SNS listener to update Step Function for Async calls  
        checksum: //optional  
    }  
    "responseAttributes": {  
    // These are just examples of optional output params we can expect from   
    // the downstream plugins and this is defined during plugin onboarding  
       ARDFileLink: String // Shareable ARD file link  
       JEMFileLink: String // Shareable JEM file link  
    },  
    "configAttributes": {  
        //the config that is present in the system data store  
        "attribute1": "attributeValue",  
        "attribute2": "attributeValue",  
        "attribute3": "attributeValue",  
        ...  
        ...  
        ...  
    }  
}
```
We will store the responseAttributes in the clientInputs so that they can be fetched to be showed on the UI as needed. For example, ARD and JEM file links can be fetched from the plugin response and stored in the clientInputs.
​
**DynamoDB Triggers**
 * We will have a DynamoDB table, `UserInteraction` to track user interactions. Each record in this table will represent single interaction, with fields such as clientOnboardingID, InteractionType, Details, Timestamp, etc.
 * DynamoDB Streams will be enabled on this `UserInteraction` table. This feature will capture all modifications to items in the table in real-time (INSERT and UPDATE)
 * The listener will be configured to be triggered whenever there is a new record in the stream, which corresponds to **insert or update** operations on the table.
 * When triggered, the Listener examines the stream record to identify the user interaction and can resume the workflow.
Generate Notification
​
Request Body:

```
{  
   taskExecutionID: String // Unique Identifier for the onboarding  
    
}
```
Response:
​

```
{  
   status: StatusCode // SUCCESS or FAILED  
   messsage: String  
   emailData: {  
        senderEmail: String   
        recepientEmail: String  
        emailBody: String  
        emailSubject: String  
   }  
}
```
**[💬](#comment-30)Flow for synchronous SIMs**
​
​
The key difference between the two flows is- In the **async** flow we pause the workflow and wait for SIM resolution to resume and update timestamp whereas in the **sync** flow we cut a SIM and move on to the next step but use SIM resolution as a means to track endTimestamp.
​
We have the following two approaches to record the time taken in case of synchronous SIMs.
​
#### Approach 1
​
[image: image.png]​
Source [internal link removed: plantuml.corp]
​
​
Task Executor invokes the SIM Task Handler, we cut a SIM, executor marks the task as SUCCESS and the flow moves on to the next step. We simply use the synchronous listener (lambda) to log the time stamp when the SIM is resolved.
​
#### Approach 2
​
[image: image.png]​
Source [internal link removed: plantuml.corp]
​
Here after the SIM is cut, the flow moves to the post processor to log the task status and task end time. The flow moves to the next task in the workflow. When this SIM is resolved, the listener triggers this specific task again using the taskId and taskExecutionId. This time the preprocessor will not execute the task and the flow will move to post processor which will log the actual SIM resolution time.
​
#### [💬](#comment-31)Data Schema (TaskDefinition table) - SIM Task

```
{  
    TaskID: String (PK) // Unique identifier for task eg: Tax SIM  
    ...  
    // other generic attributes  
      
    TaskDetails: {   
         
    SIMFolderID: String // Pre-defined SIM folder in which we cut the SIM  
    SIMDescriptionAttributeIDs: List // Inputs that will be a part of the SIM description template  
    SIMDescriptionTemplate: String // The main content aka description of SIM  
    SIMTitleAttributeIDs: List // Inputs that will be a part of the SIM title template  
    SIMTitleTemplate: String // SIM Title Template   
    }  
}
```
​
​
#### Notes Manual Task analysis
* We identified the need of having manual tasks for use cases like merchant creation or TAX intake creation
* We see the possibility of having two types of manual tasks
 * Automatic start manual task with end button (Manual Task - started automatically)
  * Only show end button on the UI
  * Log start time right away when the launch orchestrator executes the task
  * Send an email to the PL once the task is started
​
 * Notification task with an start and end button (Manual Task - click to start)
  * Send an email to the PL once the task is started
  * Show Start and End buttons on the UI
  * Log start time when the PL clicks the start button
   * Use cases:
    * Merchant creation
    * Tax Sharepoint intake
    * Tax Workfront intake
    * Payment preference name and type creation
    * ASIN and product create
#### UI Task Definition

```
[💬](#comment-32){  
    TaskID: String // (PK), Unique identifier for task eg: Tax SIM  
    taskTypeID: String // Manual  
    taskDescription: String // eg: Task to cut SIM to Tax team  
    taskDisplayName: String // Task name that would show up on the LA Console  
    SLAThreshold: Long // SLA in days/hours  
    SLAEmailTemplate: String // Email template   
    notificationIntervals: List // A list of intervals (in percentages of SLA time) at which notifications should be sent (e.g., 80%, 60%, 40%).  
    invocationType: InvocationType // (Optional) This overrides the default invocation behavior if provided  
    OwnerTeamName: String // This can be used for SLA related notifications  
    OwnerPosix: String // This can be used for SLA related notifications  
    OwnerEmail: String // This can be used for SLA related notifications  
    isOwnedByClient: Boolean // Indicates if the SLA reminders should go the Client email  
    version: String // Represents the version.  
    Condition: Optional<List> // A list of validation rule objects to evaluate(by PreProcessor) if this task will be executed or skipped.  
       // Sample Condition Object  
        {  
            Field: String // The name of the field to validate eg: marketplace in case of DMA task  
            Type: ValidationType // Type of Validation (is, isNot)  
            Attribute: String(List) // List of EU Marketplaces in case of DMA  
        }   
     TaskDetails: { // Store specific task details in JSON serializable object  
       content: String // Instructions for the client (HTML format or plain text)  
       isManual: Boolean // Manual task  
     }  
}
```
​
* List of actions supported - 6w
 * Start Task
  * Backend - 0w
   * Do we need a new lambda handler?
   * Can we reuse the UI task handler?
    * Pass a subtype task type (MANUAL) and don’t run custom logic.
  * UI - Backend communication - 4w
   * API
    * POST /task/manual/start and POST /task/manual/complete
     * API+G lambda 2w
     * Reuse existing package from Swayam (Approvals Operation sample [package DCCSOnboardingLambda, file src/com/amazon/dccsonboarding/activities/ApprovalActivities.java L42])
    * Update TaskExecutionDetails table
     * Update start and complete timestamp 2w
     * Update complete timestamp 0w
  * UI 2w
   * Page to show the manual task instructions to complete the task - 1w
   * Task executor will copy TaskDetails map when creating the tax execution details record - 1w
 * Adhoc actions (Skip)
​
Sample of manual task implementation from Embark tool
[image: no caption]Sample of manual task implementation from MCM
​
[image: no caption]


## Comments

### Comment Thread 1 {#comment-1}

> SIM

Kim Stewart: Does SIM cover both sim.amazon and tt.amazon in this context?

Bhubaneswar Bisi: +1 , I believe its SIM based Manual Task.

Do we intend to create a TT here ?

### Comment Thread 2 {#comment-2}

> MerchantID

Phyllis Jin: Will this example be more appropriated for UI Task?

Aditi Shukla: Merchant creation is a SIM task, and not a UI task

Bhubaneswar Bisi: Ideally in future it would be via UI , when we have the Merchant Id creation automated via LA. But as of now its created manually by clients

### Comment Thread 3 {#comment-3}

> asynchronous

Bhubaneswar Bisi: I see both has callback and ending the timer with SNS/SQS

Rather than Sync / async .. Do we want to call Blocking /non-blocking SIM task type ?

### Comment Thread 4 {#comment-4}

> SIM Task Handler

Phyllis Jin: Correct me if I am wrong: there's only one generic task handler right? the input is the task type ID, and they will fetch the task details from DB and invoke task executor(pre-processor)?

Reason of asking this: I saw many types of handler in the doc, so I am wondering how many handlers do we need.

Nitish Sekar: >there's only one generic task handler right? the input is the task type ID, and they will fetch the task details from DB and invoke task executor(pre-processor)?

AFAIK, this is incorrect. The order of execution would be pre-processor -> task executor -> task handler.

But the actual details on how the handler would be implemented is missing in this doc.

### Comment Thread 5 {#comment-5}

> SIM template(from S3 bucket)

Kim Stewart: This comment is probably outside the scope of this document - But, how is the team thinking of organizing the contents of the multiple SIM templates that may exist (so that we have a registry of the content the team owns directly or indirectly) and providing access to non-technical owners to update the contents (e.g. instructions) in the template.

Nitish Sekar: I think this was brought up in a discussion previously. Notification/SIM templates can be stored in S3, making it easy to organize and update various templates that we might own.
👍 1

Aditi Shukla: Also, we have a task definition schema(a registry of all tasks in the workflow) which will have details about all tasks including SIM templates and other details in case of SIM tasks. But +1 on Nitish
👍 1

### Comment Thread 6 {#comment-6}

> taskToken

Shrikant Nigam: why use task token and not sim id?

### Comment Thread 7 {#comment-7}

> Approach 2

Shrikant Nigam: what approach are we recommending?

### Comment Thread 8 {#comment-8}

> task owner

Kim Stewart: Are the task owner and the owner of the SIM folder always the same? It stuck out to me that we don't say "SIM owner" here so was curious what the distinction was.

### Comment Thread 9 {#comment-9}

> Failures are not considered

Kim Stewart: How does this relate to permissions? (May just need to be moved).

Consider rewording this to be more prescriptive, what does "thoroughly completed" mean and who is responsible for the completion? Does the system need to do anything here (I think no, but be explicit)
👍 1

Aditi Shukla: Moving it out of permissions and yes let me reword

### Comment Thread 10 {#comment-10}

> data stores

Kim Stewart: templates?

### Comment Thread 11 {#comment-11}

> Client Owned SIM tasks

Hesham Darwish: I remember a super cool hackathon project that was done previously around surfacing sim comments and having a chat like function - it would be an opportunity to delight our clients if we can utilize this in some fashion. P1 tho :)

Phyllis Jin: Curious: in what scenario, it is necessary to cut client a SIM to complete some actions? I feel its little bit over-engineering. If we need them to take some actions, can we make a check list or input box on the UI? So it's a UI task?
👍 1

Shrikant Nigam: what is a good example usecase for this ?

### Comment Thread 12 {#comment-12}

> feasible to track these tasks by cutting the SIMs to clients

Kim Stewart: I had to read this a few times to understand. Consider simplifying to "It is not feasible to use client owned SIM folders...."

### Comment Thread 13 {#comment-13}

> Proxy SIMs:

Kumar gaurav: Can't we add our SNS topic as watchers while cutting a SIM to the desired folder?

### Comment Thread 14 {#comment-14}

> internal LA folder

Kim Stewart: Consider how we might structure this to make it easy for a client to filter / search the folder for the SIM's assigned to 

1. Their client

2. Their launch

### Comment Thread 15 {#comment-15}

> Client Notification

Bhubaneswar Bisi: What are the other option for a better client experience . Her we suggest createSIM in LA folder and send email to client (i hope auto-generated email) 

Can use the SIM subscribe feature which will auto send email on the SIM update to the owners ?

Aditi Shukla: yes we can use the subscribe feature

### Comment Thread 16 {#comment-16}

> Client Notification

Bhubaneswar Bisi: What are the other option for a better client experience . Her we suggest createSIM in LA folder and send email to client (i hope auto-generated email) 

Can use the SIM subscribe feature which will auto send email on the SIM update to the owners ?

Aditi Shukla: yes we can use the subscribe feature

### Comment Thread 17 {#comment-17}

> acknowledging the start of the task through a button click on the console

Kim Stewart: Would this simply change the state of the task to "In Progress" in SIM? 

If so, that provides users two ways to "start" the task (and SIM is probably already familiar to them)

### Comment Thread 18 {#comment-18}

> The button-click action will capture and log timestamp, marking the actual start of the task.

Hesham Darwish: How about notifications for client owned sims past SLA? is this handled in another LLD

Can we ask for the start time of the task if client started on it already?

Nitish Sekar: >How about notifications for client owned sims past SLA? is this handled in another LLD

This would be handled by an SLA Tracker. A previous iteration of this doc had information on it. https://quip.com/JzDBAlg9j9Ih#temp:C:ReWea0c3b3ab7fd4231bb77f1a2c

### Comment Thread 19 {#comment-19}

> STANDALONE or COMPLIANCE

Prashant Brahme: You need to define what are these. Please add a glossary for such keywords

Kim Stewart: I see the definitions are added but what is the functional difference in these two types of approval?

Aditi Shukla: So standdalone is a single approval, but compliance is a chain of approvals required

Kim Stewart: I'd suggest renaming then to indicate that difference. Perhaps STANDALONE vs CHAIN or COMPOUND (or something of that nature)

### Comment Thread 20 {#comment-20}

> PostProcessor

Felipe Diaz: How are the rejected and approved outcomes from the approval tasks going to be handled? is possible to have one path to follow in the workflow if the outcome is APPROVED and another for REJECTED? not sure if this will be covered in another LLd but I am curious how to handle that scenario

By the way there are three possible outcomes of compliance approvals. APROVED, REJECTED_WITH_ACTION and REJECTED_WITH_NO_ACTION

Aditi Shukla: In th case of REJECTED_WITH_ACTION, there might be some edits required in the client inputs. We will be handling this scenario in a separate LLD (for edit workflow). However, in the case of REJECTED_WITH_NO_ACTION, do we know the path forward for client?

Felipe Diaz: Yeah for REJECTED_WITH_NO_ACTION we were thinking in jumping to a SIM task step and wait until someone from the business support teams resolves the SIM manually

### Comment Thread 21 {#comment-21}

> Approvals DB

Felipe Diaz: This schema will change, it will be updated in approval engine LLD

Aditi Shukla: So the approval engine is using this Approvals DB?

Felipe Diaz: No sorry, I got confused I thought this was the existing approvals table in Swayam. But I get it, this is a new table for tracking orquestrator approvals 👍

Approval Engine will have its onw table to track approval graphs internally and it will update this table when an approval task is resolved (approved or rejected)

### Comment Thread 22 {#comment-22}

> User Interaction Task

Alex Perez: can it be used to track manual steps that are outside of the LA console?

or do you recommend a SIM task for that?

Aditi Shukla: We would use SIM tasks for that, the UI task is only for client interactions with the console
👍 1

### Comment Thread 23 {#comment-23}

> are

Felipe Diaz: Compliance inputs in Digital Central could be another one I guess
👍 1

### Comment Thread 24 {#comment-24}

> 

Phyllis Jin: Is this a new DB other than ClientOnboardingInput DB?

### Comment Thread 25 {#comment-25}

> console will be enabled

Felipe Diaz: Can you add more details how the console will know when enable or disable the fields? do you plan to expose an API to let the console know the details of what to enable or disabled?

Prashant Brahme: Yes, we should have an API that fetches taskDetails and for this taskID if the status is IN-PROGRESS, the UI will be enabled for edits

### Comment Thread 26 {#comment-26}

> 4. Service Invocation Task (Plugin)

Prashant Brahme: This can be asynchronous too. Eg: ReGen and DPP. Let's discuss

### Comment Thread 27 {#comment-27}

> email notifications

Kim Stewart: Is it always an email? Consider whether we may want to support other notifications in the future and creating the schema to be extensible.

Other types we may add in the future may include, Slack messages, alerts on Digital Central, etc.

### Comment Thread 28 {#comment-28}

> Notifying Tax team about the launch detail

Shrikant Nigam: this is probably not the best example. Tax teams want to have workfront request created and not just notified via email .

### Comment Thread 29 {#comment-29}

> Data Schema

Nitish Sekar: Which table will this be a part of?

Aditi Shukla: This will be a part of the task definition table, the task owner who registers their task as a notification task will need to provide these details

Nitish Sekar: Okay. Can we have the complete data schema for TaskDefinitions documented? I see the SIM and notification specific fields documented separately, and not as part of the schema defined initially: https://quip.com/JzDBAlg9j9Ih#temp:C:ReWe22ef2b9a6e94dd4985725628

Aditi Shukla: At the top I have defined the generic task def schema which has attributes common to all tasks. Then in specific task sections, I have mentioned task-specific attributes which are in addition to the generic attributes

Nitish Sekar: Right. 

NIT: If you're documenting fragments, do specify which schema this excerpt belongs to, to reduce confusion. For example, this example doesn't state it's for TaskDefinitions. The excerpt just has TaskID and TaskDetails fields. Based on what they've read above, readers could think this belongs to TaskDefinitions or UserInteraction.

Aditi Shukla: Okay, let me make some amendments to make it more clear

### Comment Thread 30 {#comment-30}

> Flow for synchronous SIMs

Prashant Brahme: So effectively the only difference is in one flow we pause the workflow and wait for SIM resolution to resume and update timestamp 

VS

cutting a SIM and moving on to the next step but using SIM resolution as a means to track end timestamp?

Aditi Shukla: Yes, I can also mention it under the flow

### Comment Thread 31 {#comment-31}

> Data Schema (TaskDefinition table) - SIM Task

Prashant Brahme: I think you should move the generic data schema at the top to set context and then explain these specific types for readers to evaluate diffs

### Comment Thread 32 {#comment-32}

> {    TaskID: String // (PK), Unique identifier for task eg: Tax SIM    taskTypeID: String // Manual    taskDescription: String // eg: Task to cut SIM to Tax team    taskDisplayName: String // Task name that would show up on the LA Console    SLAThreshold: Long // SLA in days/hours    SLAEmailTemplate: String // Email template     notificationIntervals: List // A list of intervals (in percentages of SLA time) at which notifications should be sent (e.g., 80%, 60%, 40%).    invocationType: InvocationType // (Optional) This overrides the default invocation behavior if provided    OwnerTeamName: String // This can be used for SLA related notifications    OwnerPosix: String // This can be used for SLA related notifications    OwnerEmail: String // This can be used for SLA related notifications    isOwnedByClient: Boolean // Indicates if the SLA reminders should go the Client email    version: String // Represents the version.    Condition: Optional<List> // A list of validation rule objects to evaluate(by PreProcessor) if this task will be executed or skipped.       // Sample Condition Object        {            Field: String // The name of the field to validate eg: marketplace in case of DMA task            Type: ValidationType // Type of Validation (is, isNot)            Attribute: String(List) // List of EU Marketplaces in case of DMA        }      TaskDetails: { // Store specific task details in JSON serializable object       content: String // Instructions for the client (HTML format or plain text)       isManual: Boolean // Manual task     }}

Kumar gaurav: Could not see taskToken here, how do you guys generates it?


### Other Comments

> Thread 1

Tahsin Kazi: Maybe we can add why the synchronous workflow is not considering Status:FAILED as an option in the workflow.

Aditi Shukla: Will retry task or take alternate path in case of FAILED, we will have error handling in place

---

> Thread 2

Felipe Diaz: Can you add a sequence diagram to understand where is the listener located? is this going to be a frontend module that will send updates to the userInteraction table or is the listener a module on the backend that will be executed as a side effect when an user submits the inputs?
👍 1

---

> Thread 3

Prashant Brahme: You need to make it clear where these APIs are supposed to be implemented. Let's discuss
👍 1

---

> Thread 4

Nitish Sekar: I'm curious, can these two tables be merged? If the manual tasks table just stores the task token, maybe that can be added as a field in ExecDetails?

Prashant Brahme: Good point, let's explore merging these two tables. 

Currently, they are separate because the a given launch will generate multiple SIMs, so the manual tasks table indexes on the SIMID as the PK which doesn't fit well with the ExecDetails schema

---

> Thread 5

Nitish Sekar: Any reason for not having a single mechanism of logging the taskToken? My initial assumption was that we would store this in a single DB (an SSOT) which the listener would then check.

Prashant Brahme: +1. We should have a single mechanism of logging and fetching the task token

---

> Thread 6

Nitish Sekar: I'm confused by this. Could you elaborate? Isn't every task executed by the task workflow "invoked by the orchestrator"?

---

> Thread 7

Nitish Sekar: I think this sequence diagram needs for information, at least to a layman like myself. 

1. The task handler looks to be simply logging the token in ExecDetails. Is that all it does? Do we need a separate handler just for that?

2. What is this UserInteraction DDB table, and how is it configured to work in this flow?

---

> Thread 8

Bhubaneswar Bisi: We should discuss this behavior with Hesham

---

> Thread 9

Alex Perez: what does this String mean here?

Aditi Shukla: typo

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | XVUaA1gibdMq |
| Quip doc | 3HwnA0y5rvSb |
| Quip doc | tzS6A2FardeZ |
| Quip doc | CbumALEUzzdb |
| Package | DCCSOnboardingLambda |
| Wiki page | IssueManagement/SIMTicketing/ProgrammaticThreatModel/ |
