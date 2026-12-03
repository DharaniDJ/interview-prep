# Launch Orchestrator Components Design

| Field | Value |
|---|---|
| Type | Quip document |
| ID | JzDBAlg9j9Ih |
| Project | RAGAS gate (linked) |
| Words | 7083 |
| Depth | 2 |
| Found from | linked from 1tafAnci9zzV |

## Outline

- Glossary
- Background
- [💬](#comment-3)Overview
- Launch Orchestrator HLD
- [💬](#comment-6)Scope
- High Level View
  - Workflow Orchestrator Options
- [💬](#comment-15)Launch Workflow
  - [💬](#comment-18)Task Registration
- [💬](#comment-20)Task Workflow
  - Example SIM Task Workflow
  - [💬](#comment-25)Tracking SLAs
- Appendix
- [💬](#comment-27)Data Schemas
  - ClientLaunchInput
  - WorkflowRegistry Schema _\(Deprecated\)_
  - WorkflowExecutionDetails Schema
  - [💬](#comment-30)TaskExecutionDetails Schema
  - TaskTypeRegistry Schema
  - RegionalTaskDefinition Schema
  - TaskDefinition Schema _(Deprecated)_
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
  - Comment Thread 33 {#comment-33}
  - Comment Thread 34 {#comment-34}
  - Other Comments

## Content

​
## Glossary
* **DA**: Digital Acceleration
* **BRD/TRD/ARD:** Business/Tax/Accounting requirement documents.
* [💬](#comment-1)**SLA**: Refers to the predefined and agreed-upon timeframes outlined in a Service Level Agreement (SLA). These timeframes set expectations for the completion of specific tasks, responses to inquiries, or resolution of issues between a service provider and a customer.
* **Task Owners**: The teams that are responsible for completion of the task. They will receive notifications for nearing SLA and SLA violations. Eg: FRK team is the task owner for the Accounting Onboarding task.
* **JEM**: Journal Entry Mappings involve the systematic assignment or correlation of financial transactions to their respective entries in the general ledger.
* **SOR**: Seller of Record is the legal entity or party responsible for completing a sales transaction. This entity is accountable for fulfilling the order, including invoicing, collecting payments, and ensuring compliance with local regulations.
* **IAP**: In-App Purchase refers to the ability for users to buy digital goods, services, or features within the application.
* **LA Console**: Launch Acceleration Console
​
## Background
Currently, tasks related to compliance, non-DA onboarding, prerequisite setup, and UAT for subscription launches are inadequately captured, leading to a lack of insights and an inability to track timelines. This results in significant time and effort invested in addressing client requests, requiring coordination across multiple teams. It also conceals the true launch lifecycle journey, thus making it difficult for [💬](#comment-2)us to identify the long pole tasks. The focus is on addressing the gaps in the current approach, including undefined ownership, lack of SLA information, and insufficient tracking mechanisms. The launch orchestrator will support as many generic task types as possible such that any task owner can pick an existing task type to define their task and add their task to a workflow definition to orchestrate it. The orchestrator will also track the total time taken by the workflow as well as the time taken by all individual tasks.
​
## [💬](#comment-3)Overview
The launch orchestrator aims to [💬](#comment-4)enhance the end-to-end process of launching new digital products, extending from client engagement with DA for business requirements to the availability of eCommerce capabilities of their product in production.
Its implementation is expected to streamline the launch process, reduce calendar time, and empower clients with transparency into the state of their launch. It should also contribute to the broader goal of [💬](#comment-5)accelerating subscription launches and marketplace expansion, establishing a foundation for future improvements and prioritization based on ROI.
​
## Launch Orchestrator HLD
Refer to: Launch Workflow Orchestration Framework [Quip doc XVUaA1gibdMq]
​
## [💬](#comment-6)Scope
This document outlines the launch workflow and task workflow(each task within the launch) execution and capturing timeline metrics for various task types.
​
## High Level View
​
[image: image.png]​
​
​
Clients will interact with the **Launch Acceleration console** to launch all types of digital products (i.e Subscriptions, Bundles, ALC) throughout their product launch lifecycle. The console will support IAPApple, IAPGoogle, and Web launch product types(Subscriptions IAP Apple , IAP google, and Web(Amazon) Subscriptions in 2024 to be specific). We will define all workflow configurations in the `WorkflowRegistry` schema and the **workflow orchestration service** will be responsible for retrieving them(like workflow ARN, acquisitionChannel etc) from the `WorkflowRegistry` schema for the execution of the launch workflow state machine.
​
### Workflow Orchestrator Options
[💬](#comment-8)When considering the needs of our current use-case, AWS Step Functions suits well as the preferred choice for our Workflow Orchestrator. The decision is underpinned by several key advantages that align closely with our current use-case:
* Ease of Use and Integration: AWS Step Functions offer a user-friendly Workflow Studio, through a graphical interface. Since our team is familiar with step functions, it reduces ramp up and setup time. The ability to define infra and deploy it using CDK further enhances flexibility and ensures that our workflow definitions are easily trackable and modifiable.
* Workflow Definition: The workflow definition in AWS Step Functions is based on a mature and well-documented JSON design for state machines, making it straightforward to create and understand workflow logic. The structure provided by Amazon States Language facilitates a robust framework for defining complex workflows.
* Scalability: Despite having lower scaling limits, AWS Step Functions' scalability is adequate for our current needs.
In contrast, while ORCA/Herd presents a low-cost alternative with potential for internal Amazon use cases, several limitations make it less suitable for our case. The [💬](#comment-9)requirement for custom wrappers for calling external services, coupled with the initial setup complexity and the learning curve associated with its unique workflow definition languages (XML or PDL), poses challenges for rapid development and integration. Additionally, the lack of a graphical user interface for designing workflows and the ongoing development of a low code application platform suggest that ORCA is currently less [💬](#comment-10)equipped to meet our immediate needs for ease of use and quick adaptation
#### Risks:
We have some concerns on the usage of Step functions over ORCA regarding the [💬](#comment-11)Max execution time limit. The current expected timeline for the entire workflow is 4 months. But we do need to consider edge cases or custom workflows that could lead to the overall execution to exceed [💬](#comment-12)1 year in length. We have 2 possible routes we can take:
* [💬](#comment-13)[💬](#comment-14)Use step functions for the entire workflow
* Use Orca as the high level orchestrator but all the individual discrete components are step functions
If possible we could chain Step Functions, however we are still working on the comparison here: Launch Workflow Orchestrator Options [Quip doc U7gaAbAWgAQq](WIP)
​
​
## [💬](#comment-15)Launch Workflow
The launch workflow has a start and end state, which we will map to pre-processors and post-processors, similar to the task workflows and leverage them to log the start timestamp, end timestamp and status of the workflow in the `WorkflowExecutionDetails` DB.
​
Launch workflow includes all the individual tasks involved in the launch of a product through it’s lifecycle. This workflow will support definition and execution of tasks that run in parallel, in phases and need not necessarily be sequential. Some examples of the tasks in the launch workflow are BRD creation(UI task), generate approvals for business support teams(Approval task), ARD and JEM generation(Plugin Task), etc. The supported task types are:
​
**[💬](#comment-16)Sim Task: **Streamlines manual operations by organizing SIM cuts to specific folders and tracking their resolution. Typically all the manual steps require SIM cuts, so this task type will help streamline them. Some example use cases for SIM Ticketing Task are:
* Cutting a SIM to the FRK team to notify that the ARD and JEMs are ready to be consumed,
* Cutting a SIM to the Tax Compliance team to notify them about the SOR that is selected by the Business and their launch date for the tax team to plan ahead to support approvals.
​
**Approval Task**: Facilitates creation and management of Amazon Approvals using pre-defined templates or compliance definitions, requiring manual verification. Some example use cases for Approval Task are:
* Compliance decisions by Tax, Legal, Accounting where client entered inputs need to be approved can leverage this type.
* Approvals from service owners before config deployment to Prod DA/non-DA systems can be captured using this task type.
​
**Plugin Task:** LA needs to integrate and work well with several amazon systems and services (For eg: Commerce [wiki: Digital_Commerce_Big_Picture], Cadet [wiki: DCCS / PT / Metadata], Accounting [wiki: RAPID / Axon], Tax [wiki: FLASH_Team / Tax], Payments). To integrate with these systems, we will use [💬](#comment-17)Plugin based Framework as a solution. a plugin is simply a thin wrapper on top of external API to translate orchestrator inputs into the API inputs. LA expects systems to host their custom logic using plugins and the framework will facilitate invoking them in a federated way. More on Plugins here - Swayam Plugin Design [Quip doc CbumALEUzzdb] Some example use-cases for plugin tasks are:
* ARD and JEM generation using Regen Plugin
* Complete Commerce Validations
​
**Client Action Task \(UI task\)**: This task type is to support tasks that involve dependency on clients by their interactions through the user interface. Some example use cases for User Interaction Task are:
* Clients using the LA Console to select features on the BRD.
* Input collection (current Swayam UI) to configure DA/ non-DA systems.
* Input collection (Payment, use case, customer data) to trigger Commerce, Accounting, Payments UAT.
​
**Notification Task:** As the name suggests, this type will be leveraged for tasks where we need to send email notifications to task owners using pre-defined email templates.
For eg: Notifying Tax team about the launch details (timelines, SOR) for a given business at the time of DA intake so that they can plan well ahead to support compliance approvals.
​
### [💬](#comment-18)Task Registration
We will maintain `TaskTypeRegistry` schema which will contain details(eg: execution ARNs) about the five task types that we will support in a workflow. Each service or task owner chooses which instance of the TaskType they would own. The task owner will provide the task details required for task registration based on the task type they choose which we will store in the `TaskDefinition` schema. This will include the attributes, requirements, and behaviors of individual tasks within a workflow. This schema will contain certain generic attributes like task type, SLAThreshold, etc along with other task-specific fields eg: SIM folder in case of SIM task or approvalType in case of Approval Task.
​
[To learn about the schema details for `TaskTypeRegistry, TaskDefinition, WorkflowRegistry, WorkflowExecutionDetails and TaskExecutionDetails` please cli[💬](#comment-19)ck [Quip doc BmdqAXSLGYkA: Untitled].] Each of the execution details DB will have versioning to keep track of multiple executions of workflows and individual tasks.  
Data Schemas [Quip doc JzDBAlg9j9Ih: Launch Orchestrator Components Design]
​
​
## [💬](#comment-20)Task Workflow
Task workflow represents a given task in the launch workflow. It consists of the pre-processor, post-processor, the task executor(invokes task specific handler lambda) and the choice step that acts on the output of the pre-processor.
​
[image: image.png]​
Source [internal link removed: plantuml.corp]
​
**Legend**
Orange: Lambda
Grey: DB
​
​
Each task in the workflow will be a step function and will have a pre-processor, Task Executor and Post-processor (all generic lambdas).
​
**Pre-processor:** Pre-processor will be responsible for logging `startTimestamp` for the task and evaluating pre-conditions through pre-defined rules or [💬](#comment-22)client inputs to decide if the task execution needs to be skipped for a given launch. For eg: Clients can choose to skip the detail page onboarding through Monera [wiki: ADG / Team / ADG_Content_Experience / Projects / Monera] OR during re-run of workflows(in case clients wants to change any inputs), [💬](#comment-23)preprocessor will be able to skip tasks which were successfully completed and need not be executed again.
​
The pre-processor sets the ‘shouldExecute’ flag based on these conditions. If true, the task status is updated to 'IN-PROGRESS'; and the flow comes to the Task Executor.
​
**Task Executor:** It will invoke the task-specific handler lambda and then the executor will be in paused state until resumed by the callback listener. Executor will Wait for a Callback with the Task Token [AWS docs: connect-to-resource].
​
**Task-specific handler: **This will perform the required task for eg: cut a SIM in case of a SIM task or send notifications in case of a notification task. The [💬](#comment-24)handler will be able to do simple retries for transient failures such as temporary network issues or dependent service unavailability.
​
**Callback Listener: **We will have callback listener which will be either triggered by SNS-SQS mechanism or through Dynamo DB triggers depending on the task type. It will call `SendTaskSuccess` [AWS docs: API_SendTaskSuccess] or `SendTaskFailure` [AWS docs: API_SendTaskFailure]with that same task token. When the task token is received by the executor, the workflow continues.
​
**Post-processor: **This will help us record the task status and end time in the execution details DB.
​
We will handle the task dependencies when we design the workflow state machine.
​
### Example SIM Task Workflow
Let’s take an example of a SIM task to understand the task flow better.
​
[image: image.png]Source [internal link removed: plantuml.corp]
​
​
For a SIM task in the workflow, the executor will invoke the SIM task handler lambda and then the executor will enter pause state until resumed by a callback listener.
​
The handler will cut the SIM and when the SIM is resolved, our SNS topic will be notified which will publish a message to the SQS. The SQS will trigger the listener lambda to process message. Listener will send task status with the task token and resume the paused workflow.
​
Similarly, we will have other tasks which will have similar listener logic to return to main orchestrator. Please refer to Launch Orchestrator LLD - Task Types [Quip doc cY88Akqd5x2p] to learn about each task type execution in detail.
​
### [💬](#comment-25)Tracking SLAs
Each task owner will define an SLA (in hours/days) for every task they register. The SLA tracker will continuously monitor the execution of the workflows and filter out the in-progress tasks to ensure SLA by using the pre-defined SLA value and the task start time value.
​
The SLA tracker will be periodically triggered with scheduled events using AWS EventBridge to send periodic reminders to taskOwners. The tracker will also be used for detecting SLA violating tasks to notify owners using emails. It will send an email mentioning that SLA is breached and will request a resolution ETA from the task owner.
​
​
[image: newsla.png]​
## Appendix
For more details about implementation please refer:
Launch Orchestrator LLD - Data Schemas [Quip doc 3HwnA0y5rvSb]
Launch Orchestrator LLD - Task Types [Quip doc cY88Akqd5x2p]
​
## [💬](#comment-27)Data Schemas 
### ClientLaunchInput

```
ClientOnboardingID: String // PK  
ClientOnboardingVersion: String // SK  
ClientBusiness: String  
Source: String  
ClientOnboardingInput: String // Flat JSON  
isLatestVersion: boolean  
ProductType: DigitalProductType  
TaskExecutionOutputs: String // Flat JSON  
ClientOnboardingDocuments: String // Flat JSON  
ClientUatInput: String // Flat JSON
```
Sample Input:
​

```
ClientOnboardingID: 89a5d686-c2b2-4256-9c51-b69358b5bc2e  
ClientOnboardingVersion: 1  
ClientBusiness: Audible  
ClientOnboardingInput: {  
  "businessName": "audible",  
  "projectName": "testing",  
  "documentLink": "audible_doc",  
  "isDevicesOnboarding": false,  
  "clientTeamBindle": "testing",  
  "developmentTeamContact": "testing@r.c",  
  "clientEscalationContact": "testing@r.c",  
  "currentStep": "Form Inputs",  
  "onboardingStatus": "ONBOARDING_COMPLETED",  
  "createdAt": 1693241016112,  
  "lastUpdatedAt": 1693241083203,  
  "createdBy": "myself",  
  "subscriptionProviderId": "TESTING_____________",  
  "businessModel": "Subscription",  
  "productType": "INTERNET_SERVICE_PROVIDER_SUBSCRIPTION",  
  "glOnboardedCheckbox": false,  
  "glCode": 999,  
  "glpg": "testing",  
  "glpl": 1234,  
  "membershipAndSubscriptionRule": "testing",  
  "sellerOfRecordIdDevo": "testing",  
  "differentProdSellerOfRecordIdCheckbox": false,  
  "devoMerchantId": "testing",  
  "differentProdMerchantIdCheckbox": false,  
  "marketplaceName": "USAmazon",  
  "countryCodeOptions": [  
    "EG"  
  ],  
  "legalEntityId": 142,  
  "devoMarketplaceId": "1",  
  "prodMarketplaceId": "1",  
  "devoObfuscatedMarketplaceId": "ATVPDKIKX0DER",  
  "prodObfuscatedMarketplaceId": "ATVPDKIKX0DER",  
  "realm": "USAmazon",  
  "businessProfile": "testing",  
  "geocheckCheckbox": false,  
  "subscriptionRenewalCallbackCheckbox": false,  
  "subscribeAWSAccountCheckbox": false,  
  "determinePopularityCheckbox": false,  
  "allowMultipleSubscriptionsPerPlanCheckbox": false,  
  "allowMultipleSubscriptionsPerProviderCheckbox": false,  
  "clientUsesRpsCheckbox": false,  
  "customerPaymentPortalReadyCheckbox": true,  
  "subscriptionProviderName": "testing",  
  "subscriptionsGroupId": "testing",  
  "subscriptionProviderIdDescription": "testing",  
  "subscriptionCurrencyCode": "BGN",  
  "ardDocumentLink": "testing",  
  "jemDocumentLink": "testing",  
  "preferenceName": "ABPInvoicePayment",  
  "preferenceType": "ABP_INVOICE_PAYMENT",  
  "paymentService": "Voltron",  
  "voltronClientId": "clouddrive",  
  "widgetProvider": "BasicSubscription",  
  "websiteDisplayGroup": "swa_display_on_website",  
  "widgetClass": "swa.subsmgr.widget.provider.BasicSubscription",  
  "sendLifecycleMessagesCheckbox": true,  
  "fixupCheckbox": true,  
  "devoRetryInterval": 900,  
  "devoBackoffFactor": 2,  
  "devoMaxWaitTime": 3600,  
  "chargebackCheckbox": true,  
  "configureSoftDeclineRulesCheckbox": false,  
  "chargeRedriveCheckbox": false,  
  "optimisticFulfillmentCheckbox": true,  
  "maximumAmountForOptimisticOrder": "UNLIMITED",  
  "alwaysUseOptimisticFulfillmentCheckbox": true,  
  "fulfillBeforeManualFraudCheckbox": false,  
  "pcesilEnabled": true,  
  "pcesilTimeout": 3600,  
  "defaultStartState": "Active",  
  "billingStatus": "NoRestrictions",  
  "g2s2Tables": "get_subscriptions_default_service_providers, email_service_providers, swa_personalized_actions_wdgs, cscentral_service_providers, cscentral_gls",  
  "differentProdAWSAccountCheckbox": false,  
  "sellerOfRecordIdProd": "testing",  
  "prodMerchantId": "testing",  
  "namespace": "",  
  "devoParentAsin": "TEST_LIANBRYA_2_1",  
  "subscriptionDetailPageTemplateCheckbox": true  
}  
isLatestVersion: true  
ProductType: Web  
TaskExecutionOutput: {}
```
### WorkflowRegistry Schema _\(Deprecated\)_

```
[💬](#comment-28)  
  WorkflowID: String // (PK), Unique identifier for Workflow. eg: LaunchSubscription  
  AcquisitionChannel: AcquisitionChannel (SK) // IAPApple, IAPGoogle, webSubscriptions  
  WorkflowARN: String // ARN for the state machine  
  Description: String // eg: Workflow description  
  WorkflowSteps: List<String> // Sequential steps(taskIDs) in the workflow  
  Version: String // represents the version.
```
### WorkflowExecutionDetails Schema

```
[💬](#comment-29)ClientOnboardingID: String // (Partition Key) Identifier of the launch that this workflow execution is part of   
WorkflowExecutionID: String // (Sort key) Uniquely identifies the workflow execution  
IsActiveExecution: boolean // true for active execution id  
Version: String // Global Secondary Index with workflow id as PK and version as SK  
WorkflowID: String // To fetch the acquisition channel  
StartTimestamp: DateTime // workflow start time  
EndTimestamp: DateTime // workflow end time  
WorkflowStatus: StatusCode // NOT-STARTED, IN-PROGRESS, SUCCESS, FAILED
```
### [💬](#comment-30)TaskExecutionDetails Schema
The additionalAttributes field will store other task-specific attributes eg: simID in case of SIM tasks.

```
  
  W[💬](#comment-31)orkflowExecutionID: String // (Partition Key) Identifies the corresponding workflow execution  
  TaskExecutionID: String // (Sort Key) uniquely identifies task execution within the workflow  
  ClientOnboardingID: String // Identifier of the launch that this task execution is part of   
  ClientOnboardingVersion: String // NEW  
  TaskID: String // GSI Identifier for task (PK for the version (GSI))  
  Stage: String // (Optional)  
  StartTimestamp: DateTime // task start time  
  EndTimestamp: DateTime // task end time  
  TaskStatus: StatusCode // (Potential GSI) NOT-STARTED, IN-PROGRESS, SKIPPED, SUCCESS, FAILED  
  TaskToken: String (Optional) // in case of asynchronous task  
  SLACompliance: SLACompliance // Status of SLA compliance ('Within SLA', 'At Risk', 'Breached')  
  SLABreachReason: String // Message details  
  ResolutionETA: DateTime // ETA provided by task owner  
  Message: String // Runtime details about the task   
  A[💬](#comment-32)dditionalAttributes: Map <String, Variable> // (Optional) these will be specific to each task  
                    
```
### TaskTypeRegistry Schema

```
{  
  TaskTypeID: String // (PK), Unique identifier for task type. eg: EmailNotifications  
  Stage: String // (SK) // pipeline stage   
  Description: String // eg: Task Type to email task owners  
  ExecutionHandlerARN: String // Task execution handler ARN  
  ExecutionHandlerIAMRole: String // Task execution handler IAM Role  
  DefaultInvocationType: InvocationType // sync vs async  
  Version: String // Represents the version.  
}
```
### RegionalTaskDefinition Schema 

```
{  
    Partition: String // (PK), Unique identifier for the partition following the pattern:  
                      // Source#$Marketplace#DigitalProductType  
                      // Example: LA#DEFAULT#Subscription_AmazonWallet  
    TaskID: String // Unique identifier for task eg: Tax SIM  
    TaskTypeID: String // Unique identifier for task eg:SIM  
    TaskDescription: String // eg: Task to cut SIM to Tax team  
    TaskDisplayName: String // Task name that would show up on the LA Console  
    SLAInDays: Long // SLA in days  
    TaskGroup: TaskGroup // Grouping tasks for better visibility of onboarding progress on the console  
    NotificationIntervals: List // A list of intervals (in percentages of SLA time) at which notifications should be sent (e.g., 80%, 60%, 40%).  
    InvocationType: InvocationType // (Optional) This overrides the default invocation behavior if provided  
    OwnerTeamName: String // This can be used for SLA related notifications  
    OwnerPosix: String // This can be used for SLA related notifications  
    OwnerEmail: String // This can be used for SLA related notifications  
    Version: String // Represents the version.  
    ArtifactDetails: Map<String, ArtifactOperation>  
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
### TaskDefinition Schema _(Deprecated)_
This table has been deprecated in favor of `RegionalTaskDefinition`, to support marketplace expansion. But the examples for `TaskDetails` and `PluginResources` are still valid.

```
{  
    TaskID: String // (PK), Unique identifier for task eg: Tax SIM  
    T[💬](#comment-33)askTypeID: String // Unique identifier for task eg:SIM  
    TaskDescription: String // eg: Task to cut SIM to Tax team  
    TaskDisplayName: String // Task name that would show up on the LA Console  
    SLAInDays: Long // SLA in days  
    TaskGroup: TaskGroup // Grouping tasks for better visibility of onboarding progress on the console  
    NotificationIntervals: List // A list of intervals (in percentages of SLA time) at which notifications should be sent (e.g., 80%, 60%, 40%).  
    InvocationType: InvocationType // (Optional) This overrides the default invocation behavior if provided  
    OwnerTeamName: String // This can be used for SLA related notifications  
    OwnerPosix: String // This can be used for SLA related notifications  
    OwnerEmail: String // This can be used for SLA related notifications  
    Version: String // Represents the version.  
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
We will store task specific fields as **`TaskDetails`** JSON. Sample TaskDetails JSON in case of **SIM task type** will look like:

```
TaskDetails: {   
         
    SIMFolderID: String // Pre-defined SIM folder in which we cut the SIM  
    SIMDescriptionAttributeIDs: List // Inputs(from client inputs) that will be a part of the SIM description template  
    SIMDescriptionTemplate: String // The main content aka description of SIM  
    SIMTitleAttributeIDs: List // Inputs(from client inputs) that will be a part of the SIM title template  
    SIMTitleTemplate: String // SIM Title Template   
  }
```
#### Plugin Task Definition

```
  
   // other generic attributes like taskId, ownerEmail, etc  
     
 TaskDetails: {   
   
   PluginInvocationType: String  //SYNC or ASYNC  
   PluginDeploymentStrategy: {   
        stage: String  
   }  
   PluginResources: {  
    [💬](#comment-34)stage: {  
        region: String { // eg: beta Aws region  
            LambdaARN: String // Represents the function to invoke in beta  
            RoleARN: String // Execution IAM role for the beta lambda function  
            SNSARN: Optional<String> // For Async callback when the response is ready in beta  
          }  
        }  
   }  
  
   PluginInputAttributes: List<String> of inputs expected by the plugin  
}  

```
#### Notification Task Definition

```
  
   TaskID: String (PK) // Unique identifier for task eg: TaxNotification  
    ...  
    // other generic attributes  
      
    TaskDetails: {   
     
    NotificationTitleAttributeIDs: List // Inputs that will be a part of the email subject   
    NotificationSubject: String // eg: Description of sub workflow task  
    NotificationBodyAttributeIDs: List // Inputs that will be a part of the email body   
    NotificationBody: String   
 }
```
#### Approval Task Definition

```
TaskID: String (PK) // Unique identifier for task eg: TaxApproval  
    ...  
    // other generic attributes  
      
    TaskDetails: {   
      
    ApprovalType: StatusCode // STANDALONE or COMPLIANCE  
    TemplateId: String (Optional) // in case of Standalone  
    TemplateAttributes: List (Optional) // in case of Standalone  
    ApproversList: List (Optional)   
      
}
```
​
​
​
​
​
​
​
​
​


## Comments

### Comment Thread 1 {#comment-1}

> SLA:

Wes McDaniel: How does the system handle changing SLAs during the project? What happens in the case of SLA breaches exactly? We just log the info?

Prashant Brahme: The system picks the most recently defined SLA for a given task in case of updates to task definition. 

SLA breaches would be periodic emails to the task owners.

### Comment Thread 2 {#comment-2}

> us

Swapnil Shah: who is us here? Clients or DA?

Aditi Shukla: us refers to DA

### Comment Thread 3 {#comment-3}

> Overview

HIMANSHU SHEKHAR: How is this different from Swayam or is it something which will be launched withing Swayam ?

Aditi Shukla: In swayam we are taking client inputs, and doing devo and prod onboarding. LA will be responsible for tracking for all tasks starting from BRD till the launch. it will be one stop for launching digital products

HIMANSHU SHEKHAR: So are you suggesting that Swayam will just be a subset workflow of LA ?

Aditi Shukla: No, down the line there will be no swayam. Everything will be done by LA

HIMANSHU SHEKHAR: okay. I would suggest to check with Swayam on this. Swayam 1.0 has workflow called as "DCCS Intake". This workflow tries to do something similar ie taking high level client requirements, BRDs and then as per need divide them into smaller workflows (subs, ALC, giflting, loaning, voltron etc.). Now Swayam team may be working on it to enhance it further. This may become conflicting.

Aditi Shukla: yes I am from Swayam team and now the intake will be taken from LA console. Initially we will redirect clients to swayam v1 for the intake. All the tasks will be captured in LA

HIMANSHU SHEKHAR: okay got it. Thanks for letting me know.

It will be better if we mention a 1 liner that its a future of Swayam and not a competing product.
👍 1

Aditi Shukla: Sure I will mention it in the doc

### Comment Thread 4 {#comment-4}

> enhance the end-to-end process of launching

Aarthi Ramprasad: Will this be integrated with Swayam?

Aditi Shukla: Essentially, everything done through swayam will be done through the orchestrator. we will be reusing some of swayam functionalities, like cutting SIMs, plugins.

### Comment Thread 5 {#comment-5}

> accelerating subscription launches and marketplace expansion

Aarthi Ramprasad: Clarification: Is this going to simplify launching new businesses or products?

If this is for launching new products, DPMC already exists for that use-case. How is this different?

Hesham Darwish: A product here means a subscription business - e.g. Grocery+ subscription, blink plus and Not a product ASIN. LA will start from BRD creation to Business Processes (TRD/ARD/JEM) to DA system onboarding. In MLP, a task for clients will be to go to DPMC to create the ASINs for example

### Comment Thread 6 {#comment-6}

> Scope

Grigorii Kudinov: should we have requirements section also?

Aditi Shukla: Sure, I will add it above

### Comment Thread 7 {#comment-7}

> 

Swapnil Shah: Does this not come out of box as a feature of the orchestrator?

Aarthi Ramprasad: Can you give an example of what would be stored here?

Aditi Shukla: This will store current swayam inputs like merchant id, BPAS, payment preference data, alongwith BRD inputs. BRD will no longer be a quip. The standard BRD inputs will be captured through the console and stored in DB.

HIMANSHU SHEKHAR: Can a task be re-opened for correction if some changes needed ?

Prashant Brahme: Yes, edits are allowed on the UI i.e the LA Console which would re-run the tasks

They do provide some basic execution details but we require custom timestamp metrics around task re-runs, task conditional skips etc

### Comment Thread 8 {#comment-8}

> When considering the needs of our current use-case

Vishwaram Sankaran: how many approval workflows would be created per week ? (~1)

Prashant Brahme: Depends on the number of launch workflows invoked that week. A given launch workflow (throughout it's lifecycle) should create around ~4-5 approval workflows in total (for ARD, TRD, Prod System Onboarding, UAT approvals)

### Comment Thread 9 {#comment-9}

> requirement for custom wrappers

Grigorii Kudinov: how are step functions solving that?

Prashant Brahme: Not necessarily step functions, but plugins (i.e lambdas) would act as wrappers to call external services. We already use this framework using plugins for DA systems onboarding in Swayam.
👍 1

### Comment Thread 10 {#comment-10}

> equipped to meet our immediate needs for ease of use and quick adaptation

Vishwaram Sankaran: do we want to have UI something like this [internal link removed: everest]

Prashant Brahme: This solves our problem - [AWS docs: workflow-studio-use]

### Comment Thread 11 {#comment-11}

> Max execution time limit

Grigorii Kudinov: what's the limit from AWS?

Prashant Brahme: It's 1 year. Ref - [AWS docs: limits-overview]

### Comment Thread 12 {#comment-12}

> 1 year in length

Swapnil Shah: Can we reopen workflows that didn't close out in 4 months?

### Comment Thread 13 {#comment-13}

> Use step functions for the entire workflow

Shrikant Nigam: if it comes to this, we can always restart the workflow and it should pick up where it left off. it would mean manual intervention though but its still doable assuming there are very few such instances.
👍 1

Mitul Patel: Can we put a limit of x months (x < 12) where client teams would have to reopen the onboarding workflow with a new version? Having different step function workflow instances for each new version of onboarding might help us in lot other ways as well in terms of SLAs etc.

Prashant Brahme: I think the challenge here is to redrive the workflow after the timeout (1 year in this case) and make it start from where it was abandoned. The current redrive functionality doesn't support this. 

We will have to create a new execution instance and make the pre-processor skip the already completed steps. 

Some evaluation has already been done by https://quip.com/KMd9EAYFiL0 and the current recommendation is to break the parent workflow into individual sub-workflows with their own triggers. Please see here for more details - https://quip.com/0obcAJrGvbOb#temp:C:BEf02792b3d26fb4957b6ca5fcf0

### Comment Thread 14 {#comment-14}

> Use step functions for the entire workflow

Shrikant Nigam: if it comes to this, we can always restart the workflow and it should pick up where it left off. it would mean manual intervention though but its still doable assuming there are very few such instances.
👍 1

Mitul Patel: Can we put a limit of x months (x < 12) where client teams would have to reopen the onboarding workflow with a new version? Having different step function workflow instances for each new version of onboarding might help us in lot other ways as well in terms of SLAs etc.

Prashant Brahme: I think the challenge here is to redrive the workflow after the timeout (1 year in this case) and make it start from where it was abandoned. The current redrive functionality doesn't support this. 

We will have to create a new execution instance and make the pre-processor skip the already completed steps. 

Some evaluation has already been done by https://quip.com/KMd9EAYFiL0 and the current recommendation is to break the parent workflow into individual sub-workflows with their own triggers. Please see here for more details - https://quip.com/0obcAJrGvbOb#temp:C:BEf02792b3d26fb4957b6ca5fcf0

### Comment Thread 15 {#comment-15}

> Launch Workflow

HIMANSHU SHEKHAR: And any workflow feature to have access for all parties including Swayam team itself only after signing NDA for critical launches ? Also, will there be any feature of opening SIM as private ?

Aditi Shukla: In the case of confidentiality, the orchestrator will not have implications, such cases can be addressed by access control (eg: for such launches we can give access to certain engineers from DA). We can look into opening SIM as private

### Comment Thread 16 {#comment-16}

> Sim Task

Vishwaram Sankaran: what happens when the Launch task is not acted upon ?

Prashant Brahme: The task owner can configure SLA as well as reminders in terms of percentage i.e remind when 50% away from SLA, 75% away from SLA. These reminders as well as SLA violation notifications will be emails to the task owner (team email)

### Comment Thread 17 {#comment-17}

> Plugin based Framework

Grigorii Kudinov: does it exist already?

Aditi Shukla: yes https://quip.com/CbumALEUzzdb

### Comment Thread 18 {#comment-18}

> Task Registration

Abilash R S: what happens if the onboarding request in LA is updated ? there is a mention of versioning, but not clear on whether we expect each of the plugins to perform modifications based on what was configured first vs the updates

Prashant Brahme: Yes, the plugins should perform modifications based on the update (can have business logic to verify if the update impacts it's system at all)

### Comment Thread 19 {#comment-19}

> ck here.]

Grigorii Kudinov: no access to the link

Aditi Shukla: https://quip.com/JzDBAlg9j9Ih#temp:C:ReWc3ee3bebf03148f6aedba840c

### Comment Thread 20 {#comment-20}

> Task Workflow

Vishwaram Sankaran: Task workflow users are TPMs/SDMs within DA ?

Prashant Brahme: The task owners (TPMs/SDMs) will register their given tasks for a given workflow. This will be nothing but a DB entry to the task definition store. 

This information is then translated to a workflow by adding a corresponding task to the workflow definition which will use the metadata defined in the step mentioned above.

### Comment Thread 21 {#comment-21}

> 

Aarthi Ramprasad: Who decides if task execution is needed or not? What is this based on?

Should the taskTypeRegistry be used just to define 'templates' which would be used to validate/hydrate task definitions?

Not sure why the executor needs to read from the taskTypeRegistry.

Nit: There is an interaction missing here to update the TaskExecutionDetails DB after task completion

Grigorii Kudinov: what kind of DB is this? Do we have a schema for DB?

Aarthi Ramprasad: Also, where does the SLA check kick in?

Aditi Shukla: We will have predefined set of rules for each task, client inputs, then the preprocessor will act on it to decide if execution is needed or not

Executor will decide which task specific handler to call based on ARN(corresponding to tasktypeid) which it will fetch from the DB

https://quip.com/JzDBAlg9j9Ih#temp:C:ReWc3ee3bebf03148f6aedba840c

Grigorii Kudinov: looks like DynamoDB? how did we choose it?

Prashant Brahme: The SLA tracker lambda will be periodically triggered (can customize intervals) using Cloudwatch EventBridge and it will query data for all open workflows and corresponding open tasks.

Aditi Shukla: DDB serves the purpose of effectively storing and fetching all the records mapped to a particular launch, that clients can track using the LA console. We are yet to finalize our metrics strategy and the right service to leverage (i.e. DDB, RDS, Athena, etc) for querying.

The post processor will log the task completion status in the TaskExecutionDetails post completion. (Callback Listener will send the task status alongwith task token to the executor after which post processor logs it)

Shrikant Nigam: do you have some example use-cases which can be fulfilled by rules? I assume there may be more complex use-case which could not be handled by static rules

### Comment Thread 22 {#comment-22}

> client inputs

Aarthi Ramprasad: Is this config at a business level? Can you link to schema for this, if already defined.

Prashant Brahme: To begin with this would be at a `GL + marketplace + Business` level like we store the current Swayam Inputs. 

There is an ongoing strategy on definition of this config (Business-Product hierarchy) post which we will adapt to it.

### Comment Thread 23 {#comment-23}

> preprocessor will be able to skip tasks which were successfully completed

Shrikant Nigam: how would preprocessor know this step is not needed for edit or rerun scenario?

### Comment Thread 24 {#comment-24}

> handler will be able to do simple retries

Aarthi Ramprasad: Is this simply best practice, or would this be enforced through any constructs?

Aditi Shukla: We will ensure to abstract and centralize the retry logic as much as possible, and implement custom logic for specific error for tasks with unique requirement

### Comment Thread 25 {#comment-25}

> Tracking SLAs

Wes McDaniel: Do we only track open and closed or the actual workflow steps at all? How do we handle cases where the SIM is reopened?

### Comment Thread 26 {#comment-26}

> 

Grigorii Kudinov: what is the query to get this?

Prashant Brahme: This fetches the start time of the tasks to compare it with their predefined SLA

Kumar gaurav: I would recommend using EventBridge Scheduler here

### Comment Thread 27 {#comment-27}

> Data Schemas

Shrikant Nigam: do we plan to create new tables for these schemas or reuse Swayam tables ?

Aditi Shukla: These are new tables that we plan to creae for LA

### Comment Thread 28 {#comment-28}

> WorkflowID: String // (PK), Unique identifier for Workflow. eg: LaunchSubscription  AcquisitionChannel: AcquisitionChannel (SK) // IAPApple, IAPGoogle, webSubscriptions  WorkflowARN: String // ARN for the state machine  Description: String // eg: Workflow description  WorkflowSteps: List<String> // Sequential steps(taskIDs) in the workflow  Version: String // represents the version.

Abilash R S: workflow steps are mentioned to be sequential, but what happens to steps in the real world workflow which are not necessarily sequential, and can be parallelized ? Eg: once the BRD is created, TRD & ARD creation can kick off and need not wait till other work (implementation in commerce systems) items are completed.

Prashant Brahme: You're right, the purpose of this list isn't to define order of execution of tasks or dependencies. The workflow definition (either using CDK or Visual Studio) would be used to define flow of execution which would be optimized (and parallelized) like you mentioned. 

This list will mainly be used to query and display real time execution details for all tasks for a given launch workflow on the LA Console dashboard (i.e UI)

Shrikant Nigam: is acquisitionChannel meant to be a sort key here? given the number of rows in this table is limited, it might be simpler to have named workflowId similar to what we have today rather than using indexes. so workflowIds like subscription-iapgoogle, subs-iapapple, bundles-web etc.

Aditi Shukla: acquisitionChannel is not a sort key, but it could be a GSI in future

### Comment Thread 29 {#comment-29}

> ClientOnboardingID: String // (Partition Key) Identifier of the launch that this workflow execution is part of WorkflowExecutionID: String // (Sort key) Uniquely identifies the workflow executionIsActiveExecution: boolean // true for active execution idVersion: String // Global Secondary Index with workflow id as PK and version as SKWorkflowID: String // To fetch the acquisition channelStartTimestamp: DateTime // workflow start timeEndTimestamp: DateTime // workflow end timeWorkflowStatus: StatusCode // NOT-STARTED, IN-PROGRESS, SUCCESS, FAILED

Shrikant Nigam: do we need to store workflow version info as well? in case the workflow reruns, we can differentiate what versions were used

in general it would help during debugging as well

what is the version field included in data schema referring to?

and why do we need local index?

Aditi Shukla: Updated: We will have subworkflows within a workflow and we will also have multiple executions for a single onboarding. workflowVersion field will be a Global Secondary Index with workflow id as PK and version as SK

### Comment Thread 30 {#comment-30}

> TaskExecutionDetails

Kumar gaurav: Where are we mapping SIM details with Task ExecutionDetails in case of SLA breach or if task is of SIM Type?

### Comment Thread 31 {#comment-31}

> orkflowExecutionID

Swapnil Shah: how long is the retention time for step function. What is the use of this identifier if the underlying workflow is not retained post a certain time.

Aditi Shukla: It is currently one year. we are still looking into options like ORCA, we have not finalized yet

Swapnil Shah: This is from the documentation : the maximum execution time for a state machine is one year, and execution history is retained for only *90 days*

So it seems once a workflow is complete, after 90 days we wouldn't have a meaning of this identifier (apart from a unique key). Same would go for taskExecutionId. Is there an intention of storing these ids to refer back to the workflows post execution?

Prashant Brahme: The primary reason to store this information is to be able to modify a given instance of the workflow execution to support cancelations/ suspensions of launches as well as to support edits on the LA Console where we might create a new execution in the backend and abort this current execution. 

For these use cases we do not need any metadata around the executionID but the step functions SDK APIs would require the executionIDs

### Comment Thread 32 {#comment-32}

> dditionalAttributes

Shrikant Nigam: i would recommend renaming it to taskExecutionInput

### Comment Thread 33 {#comment-33}

> askTypeID

Shrikant Nigam: you would also need taskType version info too in case there are version updates. check other such instances where a versioned entity is referenced from another table.

### Comment Thread 34 {#comment-34}

> stage

Kumar gaurav: Any idea why we are storing stage and regions with Plugin details.Ideally DDB table for different stage and region would itself be different right?


### Other Comments

> Thread 1

Aditi Shukla: At the top I have defined the generic task def schema which has attributes common to all tasks. Then in specific task sections, I have mentioned task-specific attributes which are in addition to the generic attributes

Nitish Sekar: Right. 

NIT: If you're documenting fragments, do specify which schema this excerpt belongs to, to reduce confusion. For example, this example doesn't state it's for TaskDefinitions. The excerpt just has TaskID and TaskDetails fields. Based on what they've read above, readers could think this belongs to TaskDefinitions or UserInteraction.

Aditi Shukla: Okay, let me make some amendments to make it more clear

---

> Thread 2

Nitish Sekar: For the SIM task, what information would the listener obtain when a SIM is resolved? In assume just the SIM ID. 

I'm wondering if we should create a separate table to store SIM details mapped to the task execution ID. This table would be partitioned based on the SIM ID and mapped to the task exec ID. Then we query the task execution details table with the task exec ID and fetch the task token. 

Thoughts? I feel simply querying the execution details table to fetch all tasks and then check the metadata for the SIM ID might be tedious.

Aditi Shukla: Yeah, just SIM ID, this was idea of having the DCCSOnboardingManualTasks table as it would be tedious to fetch the SIM id from the metadata. So we would have SIMid as PK in this table and have the task token also stored in this table. We either need to store the taskExecutionID or the tasktoken iin the SIM table to enable this

Nitish Sekar: I see. This context helps, thanks. My two cents: Let's not work based off of the existing schema. 

1. The current name is misleading if we were to leverage it for SIM task types alone.

2. We should ideally store the taskToken in one place. 

We can create a new table with SIM ID as PK and the taskExecutionID, and store the token in TaskExecutionDetails mapped to the taskExecutionID. This reduces redundant data.
👍 1

---

> Thread 3

George Lucchese: High level comment, I would highly suggest considering Orca for the workflow, for workflows which may remain open for a long time and may need some level of configurability. Also visibility for Orca is generally better than stepfunctions.

Also for complex workflows, Orca is unit-testable

Aditi Shukla: For our use case, AWS step functions seem to work, but we are considering ORCA and evaluating both options here https://quip.com/U7gaAbAWgAQq

Nitish Sekar: We've evaluated Step Functions against ORCA in this doc, documenting workarounds for any potential drawbacks of using Step Functions: https://quip.com/0obcAJrGvbOb

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | XVUaA1gibdMq |
| Quip doc | U7gaAbAWgAQq |
| Quip doc | CbumALEUzzdb |
| Quip doc | BmdqAXSLGYkA |
| Quip doc | cY88Akqd5x2p |
| Quip doc | 3HwnA0y5rvSb |
| Wiki page | Digital_Commerce_Big_Picture/ |
| Wiki page | DCCS/PT/Metadata |
| Wiki page | RAPID/Axon |
| Wiki page | FLASH_Team/Tax/ |
| Wiki page | ADG/Team/ADG_Content_Experience/Projects/Monera/ |
