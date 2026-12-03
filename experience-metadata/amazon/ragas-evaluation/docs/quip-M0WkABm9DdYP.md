# [💬](#comment-1)Launch Acceleration - Automated Accounting Launch System HLD \(ReGen Integration\)

| Field | Value |
|---|---|
| Type | Quip document |
| ID | M0WkABm9DdYP |
| Project | RAGAS gate (linked) |
| Words | 5145 |
| Depth | 2 |
| Found from | linked from 1tafAnci9zzV |

## Outline

- 1. Problem Statement
- 2. Glossary
- 3. Assumptions & Requirements
  - [💬](#comment-7)3.1 Assumptions
  - 3.2 [💬](#comment-12)Functional Requirements
  - 3.3 Non-Functional Requirements
- [💬](#comment-15)4. Solution
  - 4.1 System Architecture
- 5. Alternatives
- 6. Failure Considerations
  - 6.1 Client-Side Failures
  - 6.2 Server-Side Failures
- 6. Open questions:
- 7. Milestones
- Appendix:
- A. Metrics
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

## 1. Problem Statement
Currently, the Swayam console is handling Digital Acceleration (**DA**) services onboarding for all new Subscriptions, however, some tasks such as Business Required Document (**BRD**) generation or Tax & Accounting onboarding/approval are not covered. Currently, Digital clients [💬](#comment-2)need to create a BRD quip following the [💬](#comment-3)template [Quip doc rER3Al6GTYpS: Digital Standalone Subscription Paved Road BRD Template V31], then send to Tax team and Accounting team to get the approved Tax Required Document (**TRD**), Accounting Required Document (**ARD**) and Journal Entry Mapping (**JEM**).
​
ReGen is a tool owned by Accounting team to generate ARD and JEM. The required input for ReGen is Accounting Use Case (**AUC**) IDs, however, current process is completely manual, Accounting team needs to assign resources to review the BRD and map [💬](#comment-4)Business Use Case (**BUC**) to AUC ID, which is tedious and may cause delay or errors. Once ARD and JEM files have generated, they need to send an [💬](#comment-5)Amazon Approval request to Finance and Business Integration (**FBI**) to review these docs, and may be updated on multiple iterations to guarantee launch compliance, which may take 1~2 months to finalize.
​
Now, DA is working on the initiative to create Launch Acceleration (**LA**) application on Digital Centre to build a task-based workflow to model end-to-end onboarding steps. This doc is going to design an automated system to create ARD and JEM files by integrating with ReGen, as well as triggering the approval request to FBI. The solution to [💬](#comment-6)automate Tax Compliance/Approvals is out of scope and will be covered in Approval Task for Launch Orchestrator LLD [Quip doc tzS6A2FardeZ].
​
## 2. Glossary
* **Launch Acceleration \(LA\)** - A new initiative from DA to accelerate all launch required task executions including Tax, Accounting, Payment etc. across all digital businesses.
* **Business Requirements Documents \(BRD\) **- A document provided by product owner that defines product requirements and customer experience for a new product launch. It captures commerce actions, payment methods, refund support, fulfillment requirements, vendor payment mechanisms, and supported marketplaces.
* **Accounting Requirements Documents \(ARD\)** - A document lists the accounting requirements that will be needed and implemented at time of product launch. It includes accounting use cases, assumptions and categorizes requirements into revenue, costing, payment, reconciliation accounting and accounting reporting needs.
* **Journal Entry Mapping \(JEM\)** - An Excel file that contains accounting use case information, each use case’s journal entires and their 7-segment mapping.
* **Business Use Case \(BUC\)** - Generic term used to specify business details such as enabling Auto Renew or enabling Free Trial for 7 days.
* **Accounting Requirements Generator \(ReGen\)** - A new initiative from DA to accelerate launches across all digital business by automating the creation of ARD and JEM.
* **Product Type** - It is logically equivalent to Acquisition channel, pointing to IAP Apple Subs, IAP Google Subs, or Web Subs.
* **LA Plugin** - Business support team owned Lambda which do the heavy lifting of a specific launch task.
## 3. Assumptions & Requirements
​
_**Mocks are Not Finalized yet**_
[image: no caption]**ScreenShot 1.** DA Intake Form
[image: no caption]**ScreenShot 2.** BRD Form
### [💬](#comment-7)3.1 Assumptions
* We will use Launch Acceleration Orchestration Framework to define all tasks
* ReGen team will build and own a Lambda plugin to operate file creation actions, and register with LA following the Plugin Registration Guidance [Quip doc uzgXA1R2HQbS: Swayam Plugin Registration].
* ReGen Plugin required inputs are: List<AUC.ID>, List<CustomFeature>, [💬](#comment-8)product type, and pre-signed urls.
* ReGen Plugin will send notification to a SNS, and LA SQS can subscribe hence get notified once files have been uploaded.
* LA will provide an [💬](#comment-9)API for FBI to upload revised ARD/JEM through LA Portal
* LA team will create unique ID/short name for each [💬](#comment-10)BUC following pattern amzn.buc.<UUID>, and [💬](#comment-11)reviewed with FBI
* FBI will own the mapping of BUC to AUCs.
* **\[Open\]** DST will work on the document store and API to upload and store ARD and JEM files
### 3.2 [💬](#comment-12)Functional Requirements
We are going to use ‘The System’ to represent the automated Accounting Launch system.
* **\[P0\]** As a digital client, I am able to launch my IAP products through LA portal.
* **\[P0\]** As a digital client, I am able to generate BRD, TRD, ARD, and JEM with LA after I provided all required product information.
* **\[P0\]** As a digital client, I am able to review my BRD, TRD, ARD, and JEM on LA portal.
* **\[P0\]** As a FBI approver, I am able to upload revised/approved ARD and JEM files on LA portal.
* **\[P0\]** As a FBI approver, I am able to get full list of supported BUCs and current version of mappings from LA.
* **\[P0\]** As a LA PM, I am able to see the time that client spent on overall launch request and each task to measure the success.
* **\[P1\]** As a digital client, I am able to launch my Web Subscription products through LA portal.
* **\[P1\]** As a digital client, I am able to download approved TRD, ARD, and JEM from LA portal.
* **\[P1\]** As a LA PM, I am able to use LA [💬](#comment-13)Admin Portal to register new BUCs.
* **\[P1\]** As a FBI approver, I am able to LA Admin Portal to create/edit BUC to AUC mappings.
### 3.3 Non-Functional Requirements
* The System should avoid [💬](#comment-14)across-account access to databases
* The System should have scalability to support accounting onboarding for other digital products
* The BUC → AUC mapping datastore should have scalability to expand with other mappings such as BUC → AUC → Accounting Test Cases
## [💬](#comment-15)4. Solution
In this section, we will illustrate the details of Automated Accounting Launch System with its components and orchestrations.
### 4.1 System Architecture
LaunchAcceleration (**LA**) system has three domains - UI, DataManagement, and Workflow. UI manages all front-end components. DataManagement includes all resources that directly interact with client side actions, for examples, APIs to update and submit launch required inputs, and storage for storing client inputs and launch required data/artifacts. Workflow orchestrates all components and resources to execute launch tasks. We have three separate pipelines with different AWS accounts to manage these three domains for keeping clear boundaries between them.
​
Below is the system diagram, but it is the subset of the entire LA system, and Accounting Workflow is one of the sub-workflow in LA. We will only demonstrate the component which contributes to Accounting launch.
[image: no caption]​
​
**Fig 1**. Automated Accounting Launch System Diagram
#### [💬](#comment-17)UI
We are proposing to use[💬](#comment-18) Katal + Mons to host the front-end endpoint and archive application federation, and we decided to choose Meridian for UI framework to render front-end components. Meanwhile, we propose to launch dynamic BRD intake form in two phases:
* **Phase 0:****Static BRD intake form stored in the front-end code base.** The targeting launch date to support standard IAP subscriptions is Sep 30th, and till today, the BRD mock and IAP BUCs are not finalized yet, we are proposing to have static BRD form for P0, and archive dynamic form in P1.
* **[💬](#comment-19)Phase 1: Static BRD template with dynamic BUCs based on different product type. **We are targeting to launch all IAP Apple, IAP Google, and Web Subscription on Oct 31st. With more support product types, storing multiple static form in front-end code base is not optimal, and it limits the scalability while Product team add new BUCs in the future. Thus, we will create a database to store all BUCs with their metadata, and we need another API used by the front-end to get list of BUCs with given product type. [💬](#comment-20)BUC metadata should be sufficient enough to tell front-end the type of questions: multi-choice with all options, text input, etc, and rank (if necessary).
#### Data Management
We will group components in DataManagement domain by their functionality.
_**Note:** We will cover component details such as table schema or API contract in LLD._
* **[💬](#comment-21)Create/Update/Finalize/Fetch client inputs**
 * **ClientLaunchInput Table \(DynamoDB Table\) **- We will store client inputs as key-value pair in a flat map
 * **CreateLaunchRequest \(API\) **- Create a new record in ClientLaunchInput Table when 1) client started a new launch request; or [💬](#comment-22)2) client requests a new version for existing launch request.
 * **[💬](#comment-23)UpdateLaunchInput \(API\)** - Every time when client click “Save & Close” button, invoke this API to update/append current form to ClientLaunchInput table
  * When client click “Save & Close” on the current page (form), the front-end code will generate a flat map will current key-value pair and send to API.
  * The API will check if the key exist, hence decide to update the existing value, or append new key-value pairs
  * UpdateLaunchInput API won’t submit any form or make them uneditable
 * **GetLaunchInput \(API\)** - Used by both UI to load the page and Workflow domain to execute task.
 * **SubmitLaunchInput \(API\)** - Once client completed all required fields with current form, they need to submit the form and make them uneditable. Every submission event will publish a notification to LaunchInputUpdateTopic so the Workflow domain is able to get notified.
 * **LaunchInputUpdatesTopic \(SNS\)** - [💬](#comment-24)Every form submission event will publish a message to this topic, hence it can push notifications to all subscribers. Now the only subscriber is the SQS in Workflow domain.
* **Translate BUCs to AUCs**
 * **BusinessRelatedMappings \(DynamoDB Table\) **- We will store all BUC ID to AUC IDs (one to many) mappings in this table, and based on different product type, the mapping may change accordingly.
 * **GetAucIdsbyBucIds \(API\)** - Used by Plugin Handler while executing ReGen plugin task. The Handler will first get client input with list of selected BUC IDs, then invoke this API to translate them into AUC IDs, hence invoke ReGen plugin.
* **Generate Dynamic BUC list with give acquisition channels**
 * **LaunchAccelerationBusinessUseCases Table \(DynamoDB Table\)** - We will store all LA supported BUCs and their metadata in the table.
 * **GetBusinessUseCasesByProductType \(API\)** - Used by front-end to get a list of BUCs with given product type, then display them on the UI.
* **ARD/JEM Uploading**
 * **[💬](#comment-25)UploadLaunchRequiredDoc \(API\)** - Used by Tax/FBI to upload revised documents via LA portal
 * **LaunchRequiredDocStore \(S3Bucket\)** - Storage for all launch required documents such as TRD, ARD, JEM.
#### Workflow
The pre-requisites to kick off Accounting launch workflow are: 1) BRD has to be finalized; 2) If it’s not IAP, then SOR has to be approved. Once the workflow kicked off, there are four tasks need to be executed. Therefore, let’s divide the Workflow execution in two steps, and we could better understand the functionality of each component:
​
**Step 0:****Pre-Condition Validation**
* **TaskExecutionDetails \(DynamoDB Table\)** - The table for auditing task details with status, start time, end time, etc. In addition, its DB stream will invoke TaskStatusListener hence decide which workflow is ready to be executed.
* **LaunchInputUpdateQueue \(SQS\)** - Subscribe to LaunchInputUpdatesTopic hence trigger LaunchInputUpdatesListener to update the task status in TaskExecutionDetails table.
* **LaunchInputUpdatesListener \(Lambda\)** - Invoked when LaunchInputUpdateQueue received a message from LaunchInputUpdatesTopic, then log the status and end time for the UITask (_e.g DAIntakeSubmission, TaxIntakeSubmission, BRDSubmission_)
* **TaskStatusListener \(Lambda\)** - Invoked by TaskExecutionDetails DB stream. Once all pre-requisite tasks for a workflow are SUCCESS, then start that workflow execution.
**Step 1: Accounting Workflow Execution**
* **AccountingWorkflow \(StepFunctions\)** - A state machine to manage four Accounting tasks execution. Each task has a Pre-Processor to validate if this task can be executed, then insert a new record in TaskExecutionDetails table with the start time, a Task Executor to invoke particular task handler with specified task type, and a Post-Processor to update the task status and end-time.
 * _**Open question to ReGen: when does the ARD/JEM file uploading happen? a.Once ReGen plugin returned then it must be done or b. it may happen asynchronously? If it’s a then we may not need a listener for file uploading events.**_
[image: no caption]**Fig 2**. Accounting Workflow Execution - Sequence Flow
## 5. Alternatives
#### Use Case 1: Update Task Status with form submission event
The proposed solution is when SubmitForm API got triggered, and after it done with the DB updates, it will publish a message to SNS topic, and the subscriber SQS in Workflow domain will get notified. An alternative approach is removing SNS, and ask API to publish message to SQS directly. With this approach, the API will send message to SQS every time after they finished DB updates, and the Lambda listener in Workflow domain will get triggered.
**Pros:**
* Less resources to manage, we don’t need to create the SNS and build connections between SNS and SQS.
**Cons:**
* Limited scalability. To follow the best practice, a single SQS should only trigger one Lambda. If we want to have more listeners in the future, having the SNS is optimal as it can publish message to multiple subscribers.
#### Use Case 2: Store BUC ID to AUC IDs mapping
The recommended solution is to create a DynamoDB table to store these mappings. Another AWS service we explored is AppConfig, which is very common used to store mappings. AppConfig would work if we don’t have additional metadata attached to each mapping, or we won’t extend the relation from BUC → AUC.
**Pros:**
* The config file with all mappings can be visible in code repository, and it’s very easy to review.
**Cons:**
* If we introduce more variables, for example, the same BUC can be the same across multiple acquisition channels, but if the mapping is different, it may complicate the config file.
* In P1, if we want to create a AdminPortal so FBI can easily manage these mappings, update the delta will result a whole config file update.
* AppConfig has limited scalability if we want to extend the mapping to Accounting Test Cases or other Test Cases derived from BUC in the future.
## 6. Failure Considerations
### 6.1 Client-Side Failures
Client side failures may happen when the Internet is not stable. The common failure modes are:
* Client attempted to save the form but failed
* Client attempted to load the launch request but failed
For all client side failures, the front-end should pop-up proper error message to notify the error and ask client retry on their end.
### 6.2 Server-Side Failures
||Scenarios|Error Handling|Alarms|
|---|---|---|---|
|1|Client submitted the form, but DDB failed on write transaction|Pop-up proper error message to client and ask retry|Create CloudWatch error rate alarm to monitor every DDB client transactions|
|2|Client submitted the form, but SNS/SQS failed to publish message|LA Oncall get notified and manually fix it|Create CloudWatch error rate alarm to monitor SNS/SQS|
|3|SNS/SQS published the message, but Lambda listener failed to execute|Config Lambda retry for 3 times, also config the Dead-Letter queue in SQS. LA oncall should get notified and manully fix it|Create CloudWatch alarm on DLQ|
|4|ReGen plugin threw exceptions|Config Plugin handler retry for 3 times, if still see the exception, mark the task status as FAILED and notify LA oncall|Create CloudWatch alarm on Failed task|

## 6. Open questions:
**Data schema:**
* For the same BUC, will AUCs change if the acquisition channel is different?
* To generate dynamic BRD, do we care of BUC arrangement? Do we need to categorize BUCs?
* [FBI] Can we align on the naming pattern for ARD/JEM, for example, <ClientLaunchRequestId>_<LaunchRequestVersion>_<FileType>_<FileVersion>, so the ARD/JEM file name can be “abcd_V0_JEM_V0.xls”
* Does AUC have versioning? Will the BUC → AUC mapping change in the future?
* How we module the AUC IDs.
**CX:**
* Is TRD required before sending ARD/JEM for approval? Or it is not blocking FBI to review the ARD/JEM, but it blocks them to final approve the ARD/JEM?
* Do we need to store all versions of *RDs, or just keep the latest/approved versions?
* Do we need to create new approvals and discard old ones if new version of files uploaded?
## 7. Milestones
* Mock Finalized - April 12th
* **Design Signed Off** - April 19th
* Infrastructure Set up - May 3rd
* Business Logic Implementation - May 31st
* Ready to integrate with Workflow Orchestrator - June 3rd
* Test & Bug Fixing Completed - June 28th
## Appendix:
## A. Metrics
The required metrics list are not finalized yet, but one of the critical metrics we’ve known is the time client spent on each task. In this section, we are going to demonstrated how the Automated Accounting Launch System handle the task auditing.
||Client step|Backend Actions|
|---|---|---|
|1|Read through launch instructions and click "Start" button|1. Invoke CreateLaunchRequest API to create a new row in ClientLaunchInput table  
2. Publish a message to SNS topic indicating the launch workflow started  
3. SQS get notified and trigger LaunchInputUpdatesListener  
4. Lambda listener create a new row in WorkflowExecution details   
5. Lambda listener create the first task "DAIntake" in TaskExecutionDetails DB with StartTime|
|2|Client submitted DAIntake form|1. Invoke SubmitForm API to update client inputs  
2. Publish a message to SNS topic indicating the DAIntake form has submitted  
3. SQS get notified and trigger LaunchInputUpdatesListener  
4. Lambda listener update "DAIntake" task status in TaskExecutionDetails DB with EndTime  
5. Lambda listener create 2 new tasks - "TaxIntake" "BRDIntake" in TaskExecutionDetails DB with StartTime|
|3|Client submitted TaxIntake form|1. Invoke SubmitForm API to update client inputs  
2. Publish a message to SNS topic indicating the TaxIntake form has submitted  
3. SQS get notified and trigger LaunchInputUpdatesListener  
4. Lambda listener update "TaxIntake" task status in TaskExecutionDetails DB with EndTime  
5. TaskStatusListener get notified, and start TaxCompliance task|
|4|Client submitted BRD form|1. Invoke SubmitForm API to update client inputs  
2. Publish a message to SNS topic indicating the BRD form has submitted  
3. SQS get notified and trigger LaunchInputUpdatesListener  
4. Lambda listener update "BRDIntake" task status in TaskExecutionDetails DB with EndTime  
5. TaskStatusListener get notified, and start Accounting only if SOR also get approved|


## Comments

### Comment Thread 1 {#comment-1}

> Launch Acceleration - Automated Accounting Launch System HLD (ReGen Integration)

Phyllis Jin: Risk:

1. We don't have BUC data yet, so how to translate custom feature into BUC ID, and got interceprate by ReGen is a risk for implementation

Missing pieces:

1. version of BUC -> AUC mapping versions

Suggestions:

1. In LLD, make the system more generic for Tax & Accounting, instead keep both isolated

Prashant Brahme: What's the duration of the plugin execution?

### Comment Thread 2 {#comment-2}

> need to create

Shrikant Nigam: clarify that this is what happens currently but not something we are proposing.
👍 1

### Comment Thread 3 {#comment-3}

> template

Prashant Brahme: It would be nice to reference the quip template here for folks who haven't seen it
👍 1

### Comment Thread 4 {#comment-4}

> Business Use Case (BUC) to AUC ID,

Shrikant Nigam: do we have some sample data for how BUC and AUC would look like? the design is missing the data model for each BUC/AUC which i consider a very important aspect for any design

Phyllis Jin: Unfortunately, I check with Hesham earlier, and the draft is not ready :(

### Comment Thread 5 {#comment-5}

> Amazon Approval request

Bhubaneswar Bisi: Do Accounting/FBI team uses Amazon Approvals to approve the ARD / JEM currently in manual flow ?

Phyllis Jin: That was my assumption, but I can confirm with FBI

### Comment Thread 6 {#comment-6}

> automate Tax Compliance/Approvals is out of scope

Bhubaneswar Bisi: you mean Accounting approval ??

Phyllis Jin: Nope, it's the Tax Approvals

### Comment Thread 7 {#comment-7}

> 3.1 Assumptions

Bhubaneswar Bisi: -FBI will own the mapping of BUC to AUC
👍 1

### Comment Thread 8 {#comment-8}

> product type, and pre-signed urls.

Nitish Sekar: Does this mean IAP vs Web subscription?

Phyllis Jin: Yes. Product type == Acquisition channel

Prashant Brahme: Good candidate for glossary

Bhubaneswar Bisi: There are few more inputs as well. including the custom (non-PR) features BUCs as well. Not sure if we can cover all here .. But we can add in Appendix to talk about all the inputs required.
👍 2

Mitul Patel: Can we include signed links for file upload as part of input to Regen as well?

Prashant Brahme: Yes, we should add pre-signed urls here. Per our initial brainstorming with Regen, we agreed to send them these urls

### Comment Thread 9 {#comment-9}

> API for FBI to upload revised ARD/JEM through LA Portal

George Lucchese: Lets get this agreed upon by product. THe current plan was to use JEMDeveloper as the authoritative store for JEMs. Not sure about ARDs
👍 1

Prashant Brahme: So Regen will progammatically create a new project on JEMDeveloper and update usecases and JEM values for all requests?

Alexander Whiting: Yes, I believe that is the idea. More details on this strategy can be found here: https://quip.com/p7OvAZ6gqnZk
👍 1

Phyllis Jin: Maybe I missed some context here, but I think product was aligned on to have LA owns the Artifact Store for both ARD and JEM per launch request: https://quip.com/6iUJA8Lydqaa#temp:C:XfO2c86e89177104173bd7f7c5dc

action item: ReGen team check with George on the alignement

### Comment Thread 10 {#comment-10}

> BUC following pattern amzn.buc.<UUID>

William Zheng: How often are new BUCs added/how much can their definition change?

Phyllis Jin: I'll forward this question to our PM. From what I understood, BUC won't change once they registered, but I'll check how often we need to add new BUCs

### Comment Thread 11 {#comment-11}

> reviewed

Shrikant Nigam: what do aim to achieve by reviewing this with FBI? or do we just need to let them know the list of use-cases

Phyllis Jin: LA will have the BUC list ready, and present the IDs for FBI to create mappings. Once they done, a file should be ready to import into LA system

### Comment Thread 12 {#comment-12}

> Functional Requirements

Prashant Brahme: One that I see missing is - Allow FBI to override and upload files to LA Console, handle approval rejections
👍 1

### Comment Thread 13 {#comment-13}

> Admin Portal

William Zheng: Who has access to Admin portal? Do we care if projects are highly confidential and need NDAs/do we need additional permission checks in that case?

Phyllis Jin: We haven't got any requirements about P1 yet

### Comment Thread 14 {#comment-14}

> across-account access to databases

Shashank Agarwal: Sorry not sure what kind of accounts are we referring to here?

Phyllis Jin: Yes, following paragraphs will have more details. We have three domains and three AWS account. The Data Management domain provides data that Workflow domain needed to execute tasks. So we should avoid cross-account access from Workflow to database in Data Management

### Comment Thread 15 {#comment-15}

> 4. Solution

Tasvinder Singh: Can we specifically lay out how this solution is extensible?

Both in terms of UX and backend

### Comment Thread 16 {#comment-16}

> 

Nitish Sekar: Unrelated to the scope of this doc, but will this table be used to generate the BRD form at the front end?

Phyllis Jin: Yes, that will be one of the use case. Another use case is FBI need a full list of all supported BUCs to create/manage mappings

Prashant Brahme: Why would create API notify this topic? What's the use case?

Phyllis Jin: The goal is once front-end invoked API and completed the BRD/Tax or other forms, we want to complete the corresponding tasks in TaskExecutionDetails table so the TaskStatusListener can determine when to trigger sub-workflow execution. The brute-force solution is ask the API to directly modify the DDB, but we introduce a SNS here to avoid cross-account acccess.

William Zheng: What is this AXON Sim task? Approval from AXON side?

Phyllis Jin: AXON need to update/create client config on their end, and make deployment to Gamma stage

Prashant Brahme: +1. Axon & Flare onboarding

William Zheng: Okay so all Axon changes are still going to be manual? We are just creating a SIM to tell them to do it?

Prashant Brahme: The Axon changes are automated on their end. The SIM acts as a notifier until we integrate with their automation.

### Comment Thread 17 {#comment-17}

> UI

Tasvinder Singh: Just curious, is this UX dynamically rendered as per use cases applicable across businesses? If yes, do you have a doc on how you are thinking about it?

Phyllis Jin: For P0, it's static, and we only support IAP subscriptions

### Comment Thread 18 {#comment-18}

> Katal + Mons

Shrikant Nigam: is this the decision for LA console UI or just for accounting specific UI?

Phyllis Jin: For LA application

### Comment Thread 19 {#comment-19}

> Phase 1:

Nitish Sekar: What date are we targeting for the completion of Phase 1?

Phyllis Jin: We can't commit on any dates for now because the complexity of the dynamic BRD is unclear. Will provide more details in LLD

### Comment Thread 20 {#comment-20}

> BUC metadata should be sufficient enough to tell front-end the type of questions: multi-choice with all options, text input, etc, and rank (if necessary).

Prashant Brahme: let's not forget about complexity around UI validations, complex UI form elements, conditional elements.

Phyllis Jin: Sure, I'll add more details once I got the BUC list from Hesham :)

### Comment Thread 21 {#comment-21}

> Create/Update/Finalize/Fetch client inputs

Prashant Brahme: Let's also add Clone to the list. This is an important use case widely used for marketplace expansions.
👍 1

### Comment Thread 22 {#comment-22}

> 2) client requests

Shashank Agarwal: Curious as to what is the use-case for this? [Sorry for asking all the newbie qs :) ]

Phyllis Jin: No problem. LA will enable editing function in P1. Means client can modified some input after the submit all required data.

### Comment Thread 23 {#comment-23}

> UpdateLaunchInput

Shashank Agarwal: This seems like a superset of create API above. Is there some functionality supported by create which this API does not support?

Phyllis Jin: Create API is meant to create a new row with empty values in DDB. Update API is meant to override/append values in existing row.

### Comment Thread 24 {#comment-24}

> Every form submission

Shashank Agarwal: I am hoping that even though for a given key/form we are trying to make it uneditable after submit, and hopefully we will only ever publish once - our downstream systems are not making assumption .

Phyllis Jin: Yes, for each section, we will have a corresponding task registered, and once they submitted, the task will be marked as SUCCESS, hence they will become uneidtable

### Comment Thread 25 {#comment-25}

> UploadLaunchRequiredDoc

Prashant Brahme: Download as well for clients to share across?
👍 1

This can be P1

### Comment Thread 26 {#comment-26}

> 

Shrikant Nigam: the diagram makes it seem like accounting workflow is a separate state machine but in fact it is a combination of ReGen Plugin, Approval and Axon. so maybe you can draw all three inside a box and call that acocunting workflow. unless thats not the case
👍 1

Prashant Brahme: Maybe clarify here that this SIM is for AXON onboarding


### Other Comments

> Thread 1

Prashant Brahme: Can we add one that Regen team will build and own a plugin even before getting into registration
👍 1

---

> Thread 2

Shashank Agarwal: Sorry what does LA represent in this context?

Phyllis Jin: Launch Acceleration system

Bhubaneswar Bisi: I think the system is within LA. 

Do you mean to update the status of LA step ?

Phyllis Jin: Right, notify LA system that Accounting workflow is done, so they can process with next sub-workflow

---

> Thread 3

Shrikant Nigam: shall we clarify that its the ReGen LA plugin that will generate ARD and JEM?

Prashant Brahme: The first one is the ReGen plugin programatically uploading the files generated and the second one is LA Console providing a front end solution for file upload. Is that right?

Phyllis Jin: Correct. This contract hasn't been finalized, so we need to confirm with ReGen of how the file uploading happen. But Prashant is right, FBI also needs to upload revised file through LA portal

Shrikant Nigam: so the plugin will create a version of ard/jem file for lets every major update in the BRD or list of BUCs. post which accounting team can override them which seems like a different usecase/requiement. lets split them for clarity

Bhubaneswar Bisi: Lets split into 2 items ... one for file generation and the other for storage.

Phyllis Jin: For sure

---

> Thread 4

Prashant Brahme: Do we really need this topic and queue? Can we not simply listen to the taskStatus for BRD form submission and trigger the listener?

---

> Thread 5

Nitish Sekar: What's the difference between the ReGen plugin task and the ARD/JEM Creation task? Would invoking ReGen result in the creation of those files?
👍 1

Phyllis Jin: good question. I'll cover more details in the discussion

---

> Thread 6

Mitul Patel: Will regen send documents to Approvals or LA?

Phyllis Jin: ReGen plugin will only upload files. Once the file uploaded, LA will send out for approvals

---

> Thread 7

Shrikant Nigam: we have other similar use-cases where we need to maintain mapping from BUC to test cases for example. lets discuss if there is scope to use generalize the solution so same tables/APIs can be used for multiple use-cases.

Phyllis Jin: Yes, I just had s short conversation with Prashant earlier, we want to expand the scope of this table to store all BUC derived mappings

Mitul Patel: Do we need a dynamo table for this vs static config store? We can't update this configurations dynamically anyways for all cases.

Phyllis Jin: I added one use case in Alternatives section, we could discuss it later in the discussion

---

> Thread 8

Bhubaneswar Bisi: how about D+P & ALC .. if they are not in scope for ReGen then call it out of scope for now .

---

> Thread 9

George Lucchese: Why are these uploaded to S3? We should instead provide links the whichever authoritative systems will maintain those artifacts

Especially given we expect them to be edited manually at a later point

Phyllis Jin: Yes, I've updated the above assumption. LA will send the pre-signed urls to ReGen, so they are able to upload files. ReGen doesn't need to worry about which storage they are connecting with

---

> Thread 10

George Lucchese: Which system?

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | rER3Al6GTYpS |
| Quip doc | tzS6A2FardeZ |
| Quip doc | uzgXA1R2HQbS |
