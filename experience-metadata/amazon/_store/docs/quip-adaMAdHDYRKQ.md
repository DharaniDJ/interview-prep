# [💬](#comment-1)Launch Accelerator - System Architecture & Sequence Flow

| Field | Value |
|---|---|
| Type | Quip document |
| ID | adaMAdHDYRKQ |
| Project | RAGAS gate (linked) |
| Words | 2853 |
| Depth | 2 |
| Found from | linked from 1tafAnci9zzV |

## Outline

- Alignment on 3/14
  - Action items:
- 1. Overview
- 2. System Architecture & Resources
  - Resources Management
- 3. Onboarding Steps Overview
- [💬](#comment-11)4. Workflow Invocations
- [💬](#comment-12)5. API Invocations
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
  - Other Comments

## Content

## Alignment on 3/14
* Create new AWS accounts for LA Workflow, and re-establish connections with plugins
### Action items:
* Conduct a meeting with everyone (including ReGen) to align on the dependency relation. Seems like we have different understandings on it. – Phyllis
* Confirm with Felipe that if BRD is the pre-req for TRD creation – Phyllis
* Schedule a brain-storming session with team to discuss workflow invocation methods - Phyllis
* Update the doc to reflect the alignment – Phyllis
## 1. Overview
This doc is going to illustrate the system architecture and sequential flow for Launch Accelerator (**LA**) app of how its UI interacts with back-end APIs and workflow orchestrator. We are going to launch LA to support InAppPurchase (**IAP**) Subscriptions in Sep 30th, and then support Web Subscriptions in Oct 31st, however, the [💬](#comment-2)onboarding steps for standard IAP hasn’t been finalized yet, so we will use Web Subscription as example in this doc.
## 2. System Architecture & Resources
We are going to divide the entire system into 3 segments: UI, Data Management (**DM**) and Workflow Orchestration (**WO**). [💬](#comment-3)Each segment will be managed by its own CDK pipeline.
[image: no caption]​
#### UI
We are using DAIS (React) to build pages. All front-end components are living in LaunchAccelerationConsole [package LaunchAccelerationConsole], and deployed via LaunchAccelerationConsoleCDK [pipeline LaunchAccelerationConsoleCDK] pipeline.
#### Data Management
[💬](#comment-5)The responsibility of Data Management is to
* Expose APIs to support front-end page interactions - Create/Update/Submit events, and cooperate with Step Functions in Workflow Orchestration domain.
* Manage DynamoDB table for client input
* Manage DynamoDB tables for business set up - accounting, tax, legals, etc.
* Manage artifacts generated for accounting, tax, etc.
* Expose API for admin/external usages - business use cases [💬](#comment-6)CRUD, accounting mapping CRUD, etc.
#### Workflow Orchestration
In this domain, it has all resources to support product launch. In addition, it will have an API to get client onboarding status and display on UI.
### Resources Management
UI has set its own pipeline and AWS account, but currently, Data Management and Workflow Orchestration components are living in the same AWS account. We were considering to reuse DCCS onboarding (SwayamV2) accounts which has set up the connections with downstreams (plugins). However, to increase the system scalability and draw clear boundaries between services, we are proposing to create separate AWS accounts to follow the best practice. This may introduce more efforts than planned, so we will give a rough estimation on each options and provide analysis.
#### Baseline: Put all components in the DCCS Onboarding AWS Account
If we put all components in the same AWS account, Step Functions in [💬](#comment-7)WO domain can have direct access to ClientLaunchInput table without any data represent layer implementation. Based on 1.6. Engineering Milestones: Launch Acceleration Orchestrator Dev Commit [Quip doc 7fo4AJ24SEbv], the SDE effort (exclude launch readiness tasks and web subscription) is **~80** weeks.
#### Option 1: Create new AWS accounts for Workflow Orchestration
Most of Workflow Orchestration components are new, except the connections already established with downstream plugins. We have created a new CDK package to manage all deployment stacks, and it’s till in the early stage, and easy to replace the accounts in CDK.
​
**[💬](#comment-8)Extra Efforts \(Delta\)**
||Task|Description|Efforts (wk)|Note|
|---|---|---|---|---|
|1|AWS Account Set up|1. Create new AWS accounts  
2. Replace the DCCS Onboarding accounts in CDK [package LaunchAccelerationWorkflowCDK, file lib/constants.ts L25]  
3. Deploy|0.5|This task doesn't include any new components creation work|
|2|Establish connection with plugins|Grant Lambda role permission to invoke plugins|0.5|The SDE effort to connect with plugins is minimal, as we only need to let plugin owner to update the policy and trust relationship. [\[ref\]][13] However, the calendar time may take longer because we have to wait till plugin owners to take actions|
|3|Grant SIM folder access|Contact SIM folder owner to grant role in new AWS account the access to cut SIMs|0.5|​|
|4|Re-create SNS, SQS in new AWS accounts and connect with SIM folders|​|1|​|
|5|Create GetOnboardingStatus API|​|0.5|GetOnboarding in SwayamV2 is quering StepStatus table, and the logic for LA is totally different. Given that we need effort to create new API with baseline approach anyway, the delta here is 0.5wk.|
|6|Create GetClientInput API|​|1|To minimize the effort, we could grant WO Lambda direct access to the ClientLaunchInput in DM, and migrate to the API in the future.|
|7|​|​|​|​|
|8|Total|​|4|​|

**Pros**:
* [💬](#comment-9)Can reuse some SwayamV2 REST APIs - CreateNewOnboarding, EditOnboarding.
* Be compatible with SwayamV2 (LA and SwayamV2 can share the same ClientLaunchInput table)
**Cons:**
* More SDE efforts needed. Have to re-connect with all workflow plugins and downstream’s SIM folder.
#### Option 2: Create new AWS accounts for Data Management
Have WO to reuse DCCSOnboarding account would save efforts to connect with all plugins, however, it introduced effort to create all REST APIs with API Gateway. Also, even though the effort looks similar with option 1, more throw-ways efforts introduced because team is working on versioning for SwayamV2, it planned [Quip doc repaAPbTLVYM: LLD for versioning Edit workflow] 8 wks for REST API change, and another 2 wks for DB migration/back filling, and we need to re-do this again in new AWS accounts.
||Task|Description|Efforts (wk)|Note|
|---|---|---|---|---|
|1|Pipeline & AWS Account Set up|1. Create new AWS accounts  
2. Create new pipeline[package LaunchAccelerationWorkflowCDK, file lib/constants.ts L25]  
3. Deploy|0.5|This task doesn't include any new components creation work|
|2|Create REST APIs|1. CreateOnboarding  
2. UpdateOnboarding  
3. EditOnboarding  
4. StartOnboarding|2.5|​|
|3|Create GetClientInput API|​|1|To minimize the effort, we could grant WO Lambda direct access to the ClientLaunchInput in DM, and migrate to the API in the future.|
|4|​|​|​|​|
|5|​|​|​|​|
|6|Total|​|4|​|

**Pros**:
* Can reuse all configuration and business logic for plugin integration
**Cons**:
* Efforts to enable SwayamV2 versioning will be throw-away
* Need more effort to be compatible with SwayamV2 after LA launch
## 3. Onboarding Steps Overview
[image: no caption]**Note:** Tax Onboarding is skippable in US for IAP.
||Step|Pre-requisite|Description|Metrics|
|---|---|---|---|---|
|1|Start|N/A|After client read the onboarding guide, and start, the timer for tracking the entire onboardind process started|Insert a row in **WorkflowExecutionDetails** table with pre-defined workflowExecutionId and startTime for **OnboardingStartTime**|
|2|BRD Intake|N/A|Client started to fill the BRD form (it will be divided into multiple sections)|Insert a row in **TaskExecutionDetails** table once SubmitBusinessIntake API invoked.|
|3|Pre-requisite|BRD submitted|Client still need to provide some info e.g MerchantId, payment profiles to kick off DA system onboarding|TBD|
|4|Tax Workflow|Tax info submitted|​|Record insertions will be handled by pre-post processors|
|5|Accounting Workflow|BRD Approved|Get Accounting Use Cases and pass to ReGen to generate ARD & JEM, then send for approvals|​|
|6|Devo Stage|Pre-requisite completed|DA services start Devo deployment (DICE, DOX, etc)|​|
|7|Devo UAT|Devo deployment completed|​|​|
|8|Prod Approval|Tax & Accounting workflow completed && Devo UAT completed|​|​|
|9|Prod Onboarding|ARD/JEM approved && Devo UAT completed|DA services start Prod deployment|​|
|10|Prod UAT|Prod deployment completed|​|​|
|11|Complete|Prod UAT completed|Onboarding request completed|Updated the row which has dummy workflowExecutionId in **WorkflowExecutionDetails **with endTime|

We are going to define **4****Step Functions** to complete the client onboarding (Note: SOR is TBD because it might be completed in one step ) - SOR, Tax/Accounting, DA system onboarding, and UAT. In addition, DA system onboarding and UAT workflows are configurable for different stages because they will be used twice for both Devo and Prod stages.
## [💬](#comment-11)4. Workflow Invocations
||Workflow|Invoked by|Type|
|---|---|---|---|
|1|Tax|Tax info submit event|API call|
|2|Accouting|BRD submit event|API call|
|3|DA System Onboarding|Pre-requisite info submit event|API call|
|4|UAT|DA System Onboarding completion|Task State [AWS docs: concepts-nested-workflows]|

## [💬](#comment-12)5. API Invocations
We may reuse 2 Swayam APIs - **CreateNewOnboarding [package DCCSOnboardingLambda, file src/com/amazon/dccsonboarding/activities/CreateOrUpdateActivities.java L146]** and **EditOnboarding **(WIP), and reuse **ClientLaunchInput** DDB to store all client inputs in a flat map. We are not creating new tables or sectional data map because some business support teams are proposing new data models. We want them to finalize the plan before making any change to avoid throw-away work.
[image: no caption]​
||API|Status|Action|
|---|---|---|---|
|1|CreateNewOnboarding|Present|Create a new row in ClientLaunchInput DDB with new onboardingID|
|2|EditOnboarding|In Progress|Create a new row in ClientLaunchInput DDB with existing onboardingID and current input, but bump up the version|
|3|UpdateOnboardingData|Planned|Update the values stored in DDB|
|4|SubmitForm|Planned|A Generic API to submit input data for different sections. Workflow kicking off is TBD|

​


## Comments

### Comment Thread 1 {#comment-1}

> Launch Accelerator - System Architecture & Sequence Flow

Phyllis Jin: Open questions:

1. Audit small tasks (pre-requiste)

2. Parent workflow - Nitish

### Comment Thread 2 {#comment-2}

> onboarding steps

Prashant Brahme: what do you mean by the process here? List of onboarding steps?

Phyllis Jin: Yes

### Comment Thread 3 {#comment-3}

> Each segment will be managed by its own CDK pipeline.

Prashant Brahme: This makes sense. And I want to callout that this is consistent with the boundaries we had in Swayam V2 as well.

### Comment Thread 4 {#comment-4}

> 

Prashant Brahme: Is this the exhaustive list of web APIs? I think we are missing out on at-least a few related to DocHub. Upload, download of documents.

Some APIs to pull data sources? Like dropdown of list of marketplaces, WDGs etc etc to render on the UI

Do we need a separate API for BRD summary?

Is this the one that we use to visualize the steps and their details real time?

A one liner for each of these APIs would help. Maybe in the appendix?
👍 1

Where will this be used on the UI? Only the LA PM should have access to something like this right?

Do we need a separate API for business intake? What would that API do exactly? 

I see it triggers the SOR Approval in the diagram but SOR Approval should simply be a task in the parent Launch Workflow, no?

General comment: Can we represent a single Launch workflow (step function) and then if needed individual tasks within it? I feel we're losing the sense of launch workflow in this representation.

Glossary would help for terms like ARM etc
👍 1

Is DynamoDB the right solution here? Did we consider other options like AWS AppConfig?

PluginRegistration* maybe for more context

Phyllis Jin: This is not the exhaustive list, and good call out, I missed the doc store in the diagram

For BRD summary, we can use GetClientInput
👍 1

The reason I am proposing to have this new API because after client submitted the BRD, the Devo Onboarding actually hasn't started. We only kick off the business set up. SOR approval is just the first step in business set up.

Yes, this is P1 when we create admin portal

Good call out, the design hasn't completed yet, so I should use generic datastore icon here
👍 1

The reason we are proposing to have multiple (sub)workflow because the Step Function has a hard time out in 1 year.
👍 1

Yes, to display onboarding progress on UI dashboard

### Comment Thread 5 {#comment-5}

> The responsibility of Data Management is to

Prashant Brahme: 1) Execution details (status, SLA, timestamps, owner) for tasks in the workflow

2) Manage artifacts generated for accounting, tax etc
👍 1

### Comment Thread 6 {#comment-6}

> CRUD

Prashant Brahme: typo: CRUD?

Phyllis Jin: Right, let me fix it

### Comment Thread 7 {#comment-7}

> WO

Prashant Brahme: What is this? Workflow Orchestration?
👍 1

### Comment Thread 8 {#comment-8}

> Extra Efforts

Prashant Brahme: Some impact on SIM folders too which need to update the permissions. Negligible but good to mention?
👍 1

Also, SNS and SQS need to be moved for async plugins and corresponding permissions for that

There would be some behind the scenes work to migrate DBs to the new account too right? DBs only used for WO

Phyllis Jin: Aditi is creating new tables for WO in CDK, all of these tables can be covered through CDK deployment
👍 1

### Comment Thread 9 {#comment-9}

> Can reuse some SwayamV2 REST APIs - CreateNewOnboarding, EditOnboarding.

Prashant Brahme: Did we evaluate how many and which?

### Comment Thread 10 {#comment-10}

> 

Phyllis Jin: Kick off Accounting approval after TRD approved

what if task is depended on approval task from different workflow? How to resume this task?

Prashant Brahme: What's the dependency between these two?

### Comment Thread 11 {#comment-11}

> 4. Workflow Invocations

Prashant Brahme: This seems new. Let's discuss?

### Comment Thread 12 {#comment-12}

> 5. API Invocations

Bhubaneswar Bisi: Lets add some message / action details for the interaction in all the steps in the below diagram .. to explain the flow

### Comment Thread 13 {#comment-13}

> 

Phyllis Jin: Can client review the BRD summary page after they submitted the form?

Confirmed with Hesham, client can review BRD summary after the submission

Prashant Brahme: It's not clear to me yet how all of these independent state machines fit as one launch workflow. Let's discuss offline

Phyllis Jin: Check the Client task (SIM cuts)?

suggestion: have a generic API to kick off workflow
👍 1


### Other Comments

> Thread 1

Phyllis Jin: We may need to collect more data in Tax onboarding

let's list all steps in the workflow

---

> Thread 2

Phyllis Jin: How to integrate with UAT service

---

> Thread 3

Bhubaneswar Bisi: Can we split on how ReGen is involved and lets add one more for Accounting Approval step

---

> Thread 4

Bhubaneswar Bisi: Same as Devo .. Eywa integration.. To start with a Sim-cut (manual plugin) which can be converted to automated API based plugin

---

> Thread 5

Phyllis Jin: The update event may be different with Swayam, so we may need to create a new API instead of reusing this one

---

> Thread 6

Phyllis Jin: Edit is allowed in P0?

---

> Thread 7

Prashant Brahme: Not just DA systems. I would paraphrase to something like "support tasks involved in product launch"

The orchestrator would have plenty of steps outside the scope of DA.

Phyllis Jin: Sure, I'll rephrase these sentence

---

> Thread 8

Prashant Brahme: What are these `Present` tags? That the resource already exists?

If so, there are more resources (DBs) that already exist

Phyllis Jin: Yes, however, with Haoji's doc, we are going to create new tables, and I think except ClientLaunchInput, none of them will be re-used by LA
👍 1

---

> Thread 9

Prashant Brahme: This doesn't map correctly with the Notes. or am I missing something here?

---

> Thread 10

Prashant Brahme: This work would simply be copy pasting existing code into new codebase?

---

> Thread 11

Prashant Brahme: Do you mean the ClientLaunchInputs DB will be migrated to a new account and this work is to provide cross account access to existing resources using the DB?

Phyllis Jin: Correct

---

> Thread 12

Prashant Brahme: In an ideal scenario this shouldn't be sequential and ReGen should be triggered immediately after getting BRD details. It shouldn't be dependent on SOR or compliance approvals

---

> Thread 13

Prashant Brahme: What does Business setup mean here

---

> Thread 14

Prashant Brahme: FRK (Accounting) onboarding would happen post ARD/JEM approvals. You can remove the AXON step from Devo Onboarding and add it here
👍 1

---

> Thread 15

Prashant Brahme: ReGen and SOR can run in parallel

---

> Thread 16

Prashant Brahme: What do you mean by pre-defined? Wouldn't this be a UUID?

Phyllis Jin: We need to revisit this for Bundles onboarding

---

> Thread 17

Prashant Brahme: There would be insertions in DDB to capture client's feature selections right?

---

> Thread 18

Prashant Brahme: Maybe a line item under this for TRD uploaded

---

> Thread 19

Prashant Brahme: Prod deployment approvals before prod onboarding

---

> Thread 20

Prashant Brahme: SOR approval should be independent of BRD submission afaik. Both BRD UI flow and SOR guided experience can run in parallel. 

PS: Unless something changed since I am away

---

> Thread 21

Prashant Brahme: Same here. ReGen plugin can run independent of TRD approval or the SOR approval. We only need BRD to generate ARD/JEM

---

> Thread 22

Phyllis Jin: TRD approval is not the pre-requiste for Regen and Accounting approval

---

> Thread 23

Phyllis Jin: Have different workflow of Tax & Onboarding

---

> Thread 24

Phyllis Jin: Check the CX of opening old request with LA UI

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | 7fo4AJ24SEbv |
| Quip doc | uzgXA1R2HQbS |
| Quip doc | repaAPbTLVYM |
| Package | LaunchAccelerationConsole |
| Package | LaunchAccelerationWorkflowCDK |
| Package | DCCSOnboardingLambda |
| Pipeline | LaunchAccelerationConsoleCDK |
