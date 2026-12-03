# Launch Acceleration Eywa Integration

| Field | Value |
|---|---|
| Type | Quip document |
| ID | QXn2ACtBPS3a |
| Project | RAGAS gate (linked) |
| Words | 6292 |
| Depth | 2 |
| Found from | linked from 1tafAnci9zzV |

## Outline

- Glossary
- Objective
- Background
- Vision
- Tenets for Eywa-LA Integration
- High level approach:
  - Eywa HLD:
  - [💬](#comment-7)Proposed LA-Eywa integration plan:
- Existing Manual Touch Points in UAT that has to be automated:
- Requirements from Eywa to LA
  - 1. LA Console needs to ensure the following pre-requisite steps are completed before client can enter the page to start UAT:
  - 2. The LA Console needs to have role-based access control for all operations
- Open Questions
- [💬](#comment-39)FAQ
- Eywa Owned Tasks
- Sensitivity Analysis
- Reference
- Appendix
  - 1. Current Eywa User Experience
  - 2. User Test Input
  - 2.1 D+D bundle
  - 2.2 D+P bundle
  - [💬](#comment-44)2.3 Standalone Subscription (Amazon Managed Payments )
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
  - Comment Thread 35 {#comment-35}
  - Comment Thread 36 {#comment-36}
  - Comment Thread 37 {#comment-37}
  - Comment Thread 38 {#comment-38}
  - Comment Thread 39 {#comment-39}
  - Comment Thread 40 {#comment-40}
  - Comment Thread 41 {#comment-41}
  - Comment Thread 42 {#comment-42}
  - Comment Thread 43 {#comment-43}
  - Comment Thread 44 {#comment-44}
  - Comment Thread 45 {#comment-45}
  - Other Comments

## Content

## Glossary
* **LA Console**: Launch Acceleration Console. It is the one-stop solution for Digital businesses to launch all types of digital products (i.e Subscriptions, Bundles, ALC, IAP). Clients interact with this console throughout the product launch lifecycle. All interactions with other UI tools (merchant creation, ASIN creation, payments) will be linked out from this console. The console aggregates and persists data from all the disparate systems into a single location i.e. Launch Acceleration Data Store. The tasks in the Launch Workflow make use of the client/business data in this store to execute their tasks.
* **UAT: **User Acceptance Testing. A phase of product launch in which the services are tested in the "real world" by the intended audience.
* **Eywa**: Eywa is the UAT automation solution provided by DA (Digital Acceleration) for Digital Businesses.
* **JEM**: Journal Entry Mappings involve the systematic assignment or correlation of financial transactions to their respective entries in the general ledger.
* **Regen**: The tool which will automatically generate JEMs for standard use cases.
* **IAP**: In-App Purchase refers to the ability for users to buy digital goods, services, or features within the application.
## Objective
The objective of this document is to share 1) Eywa vision for self-service client on-boarding, (2) high level approach for Launch Acceleration integration and (3) current tech debts and requirements to achieve [💬](#comment-1)touch-less UAT.
## Background
[💬](#comment-2)DA has a goal ([Kingpin goal 763037]) to include the UAT on LA Console and make the launch process 100% automated for standard use cases. With the current process, UAT execution takes 4 weeks for clients (1 week for execution + 3 weeks for manual touch-points), however manual steps like initial learning curve, querying the test status, generating the report, investigating failed validations, and re-running failing test cases result in additional time (2-3 weeks). Please see Appendix 1 [Quip doc QXn2ACtBPS3a: Launch Acceleration Eywa Integration] for details on the current UAT process on Eywa.
## Vision
[💬](#comment-3)Eywa’s vision is to simplify UAT across all Amazon businesses and accelerate client’s time to market.
​
As a part of this uber vision, we will enable zero-touch UAT experience for digital clients on-boarding through DA’s Launch Acceleration initiative.
## **Tenets** for Eywa-LA Integration
* **Zero-touch validations:** No manual intervention for [💬](#comment-4)test execution, validation, and reporting.
* **Extensibility: **Support extension for new product types and marketplaces with minimal to no effort.
* **Stable and Robust**: UAT execution should be reliable with no false failures.
* **Enriched User Experience:** Simple UI that can support tech and non-tech stakeholders to manage test life cycle.
* **Security & Access Control:** role-based access control for all operations.
## High level approach:
At present, Eywa depends on FBI provided (1) test plan, (2) JEM files and (3) client specific inputs such as ASIN, [💬](#comment-5)customerId and offer details to perform automated UAT. Based on the current LA on-boarding steps ([Quip doc adaMAdHDYRKQ: Launch Accelerator System Architecture Sequence Flow]), JEM files will be provided by LA/ReGen. [💬](#comment-6)Clients will have to provide test plan and user inputs through LA Console for starting the UAT execution. Eywa’s architecture was designed with easy integration with DA’s self-service initiatives in mind. In 2023, we reviewed the Eywa System integration plan [Quip doc AaDrA1cWpUtc: UAT System Integration] with SWAYAM, DA and AFFS leadership and obtained alignment.
​
Refer below for high level Eywa architecture:
### Eywa HLD:
[image: Picture1.jpg]****Eywa-owned Services      ****
||A|B|
|---|---|---|
|1|****Service****|****Description****|
|2|Eywa Console|Eywa UX to perform automated UAT|
|3|DigitalTestAutomationService (DTAS)|Backend for Eywa Console managing UAT automation generation and execution.|
|4|Test Data Generator Service (TDGS)|Data Generation Service for creating test customers and transactions.|
|5|Use Case Service|Eywa Service that generates UAT automation.|
|6|Commerce Validation Service|Eywa Validation Services that performs Digital Ordering and Subscription related validations|
|7|Accounting Validation Service|Eywa Validation Services that performs Digital Accounting (DART) and Financial Accounting validations|
|8|Result Processor|Eywa Service that analyzes UAT execution and generates tests results|
|9|Report Generator|Eywa Service that generates UAT execution report for accounting sign off.|
|10|Notification Engine|Eywa Notification Generator for generating UAT execution updates.|

Client on-boarding solutions such as LA can be integrated with Eywa through back-end API calls. The following APIs are exposed in DigitalTestAutomationService for clients to integrate with Eywa:
* GenerateAutomation(testPlan, JEMs, user input): Generate the test input and persist it in S3, create test cases and test suite, then return test suite id
* ExecuteAutomation(test suite id): Execute test suite, i.e. trigger state machine execution for each test case.
* QueryResult(executionId): Check the status of test execution
* GenerateReport(executionId): Generate the test report for a given execution
Based on LA architecture, it uses a Plugin based Framework to integrate with several amazon systems and services (see examples [Quip doc Vy8bAWddGs7U]). LA allows clients to host their custom logic using plugins and the framework will facilitate invoking them in a federated way. (See more in Plugin Invocation Workflow: Swayam Plugin Design [Quip doc CbumALEUzzdb])
### [💬](#comment-7)Proposed LA-Eywa integration plan:
We propose below approach for LA-Eywa integration:
​
[💬](#comment-8)LA Console will have a dedicated intake pages for clients to perform User Acceptance Testing (UAT). [💬](#comment-9)Clients will be asked to provide the minimal test input (see user input example in Appendix 2). The rest data (e.g. Test plan, JEMs, MarketplaceId, GL, Service provider id, etc) will be provided by LA. LA will invoke [💬](#comment-10)Eywa API’s to start the UAT execution. Once the test is triggered, Eywa will [💬](#comment-11)publish notifications to LA Console when test status changes for clients to track test execution status and view test reports on LA Console.
​
[image: LA_Eywa (3).jpg]​
​
​
Link: [internal link removed: design-inspector]
* based on the persisted test plan signed off by FBI. .[💬](#comment-13)LA Console UI will list out the UAT test cases with Eywa standard test case IDs based on the persisted test plan signed off by FBI. [💬](#comment-14)There will be an empty form for each test case for DA clients to fill in.[💬](#comment-15) Clients can uncheck the test cases they don’t want to run.
* [💬](#comment-16)DA clients provide the test data for each test case on LA Console UI.
* Once clients submit the form, it will invoke the LA UAT state machine with Eywa standard test case IDs, user input, and [💬](#comment-17)JEMs .
* [💬](#comment-18)[💬](#comment-19)LA UAT state machine invokes the Eywa plugin with Eywa standard test case IDs, user input, and JEMs to generate test automation.
* Eywa  plugins [Quip doc CbumALEUzzdb: Swayam Plugin Design] calls GenerateAutomation API in DTAS. DTAS returns the created test suite and test input file S3 location back to LA UAT state machine.
* LA UAT state machine invokes the Eywa plugin with test suite id to execute test automation. It will execute all the test cases inside the test suite.
* [💬](#comment-20)Eywa plugins [Quip doc CbumALEUzzdb: Swayam Plugin Design] calls ExecuteAutomation API in DTAS. It will trigger Eywa state machines to run.
* When test status changes, EywaNotificationEngine will send a notification.
* Plugin Callback listener listens to the Eywa notification with test status changes.
* Plugin Callback listener resumes LA UAT state machine to notify clients test status has changed.
* LA UAT state machine notify clients via email that test status has changed. There will be a link to test report on the email if test is completed.
* Clients click the link to view test report on LA Console.
* LA Console retrieves test execution details by calling API provided by Eywa.
​
**[💬](#comment-21)Sequence Diagram:**
​
[image: ZLJHRk8m47ptL-mFt0_auTGKQ8LKLKZqnBDnDc3Xs96zXklVtzeE8O7sxfw8sTdPsV4aJu6afzWPGPeCmbiDqZQm-hn8M5l2WvUadHL2Ad8U5aQZfI1wRj9Azz8IlCberR5M2WqMzCBPu9XC1kOJZIIvbm6_02wV2sRv_0_6N_N7plbJQzobTEnUPXr9xyR4WxOXrTFneRv5VzOACs3vKMyV0E-ETAjL7hYop8LNhktxDZkW.png]​
​
PlantUML Link [internal link removed: plantuml.corp]
## Existing Manual Touch Points in UAT that has to be automated:
We need to solve below manual touch points in prod for zero-touch LA-Eywa integration. [Only for Prod UAT]
* Safelist / blocklist Prod accounts for fraud check. - Customers are safelisted by Fraud team, and valid payment methods have been added to these accounts. DA-QA has taken a goal to automate Fraud check by-passing which can be leveraged. [Requires scoping]
* Request Applause card as payment methods for Prod UAT - Clients rely on Applause for getting payment instrumentation across different marketplace which MFA restrictions. A payment mocking solution in prod should be enabled for FBI UAT sign-off. [Requires scoping]
* When retest is needed (usually happens after fixing a bug in production service), update the test input using the existing order, and execute automation again. This user experience needs to be defined.
* Clean up test data post UAT: returning devices to Amazon, cancelling subscriptions with full refund, etc. This step will be automated.
## Requirements from Eywa to LA
### 1. LA Console needs to ensure the following pre-requisite steps are completed before client can enter the page to start UAT:
* JEMs file is signed off by FBI team. JEMs file will be auto-generated by Regen.
* Test plan is signed off by FBI team. LA will generate and persist the test plan which is currently created by FBI team. The test plan contains the Eywa Test Case Ids (see example). FBI can review and update the test plan created by LA. Test plan creation can also be automated by maintaining a mapping of standard test cases to standard Accounting use cases
* The required system on-boarding changes (e.g., Axon configs, Flare configs) are deployed and ready.
* Required test data are ready, e.g., ASINs, subscription plans, bundles, offers, promotions, vendors, etc.
### 2. The LA Console needs to have role-based access control for all operations
* [💬](#comment-23)Only the owning team can create the UAT automation
* Only the owning team and FBI can view the test report
* [💬](#comment-24)Only FBI team can provide sign-off from LA Console.
## Open Questions
* Is there a kingpin goal to include UAT in LA Console? Please share the link.
* [💬](#comment-25)What will be the user experience for DA clients to use LA Console to execute UAT? Any mockups?
* I see [💬](#comment-26)LA has intake for Tax, and BRD. Should there be a separate Intake for UAT?
 * The reason for creating a separate intake is the test data (Prod accounts need to be created and safelisted, bundle ASIN/offers need to be set up, Promotion needs to created, etc) required by UAT is not generated by any existing intakes.
* Where should the UAT pages lie? LA Console vs Eywa Console
 * UAT pages should be on LA Console to provide one-stop solution for clients.
 * See FAQ for more clarification on Eywa Console.
* [💬](#comment-27)[💬](#comment-28)Why LA needs to build a state machine for UAT?
* [💬](#comment-29)[💬](#comment-30)Can LA Console UI directly call Eywa service through API Gateway?
* Do we need two separate plugins for test automation generation & automation execution?
 * Yes. It’s more flexible for clients.
 * Clients may not want to execute all tests all at once because the production services can be not ready for some test cases. E.g., production services can support Sale use case, but Renew use case is not supported yet. Test automation will be created, but only the tests which are
 * [💬](#comment-31)We want clients to review the test automation before execution to ensure the correctness.
* [💬](#comment-32)Should the call to generate test automation be sync or async? GenerateAutomation API in DTAS takes in user input, test cases, and JEMs, then return the created test suite. Test input file will be created and persisted in S3.
* [💬](#comment-33)Will the JEMs created via ReGen be available on JEMs Developer?
 * If yes, which artifact should be treated as the source of truth? JEMs Developer or the version persisted in LA?
 * [💬](#comment-34)If no, Eywa should make use of JEM generated via ReGen for USL matching which requires code change.
* [💬](#comment-35)How LA plan to notify clients about test status changes?
* [💬](#comment-36)How LA plan to notify FBI team to review the test results?
 * Currently, Eywa only notify FBI via Email or Slack manually.
* Eywa automation requires [💬](#comment-37)user input, such as customer id, ASIN, subs plan, etc for each test. Clients need to provide that information for Eywa to generate test automation. What if there are extra user input data required? This will require UI changes on LA Console if extra data is required from clients. For example, in IAP, we will require Apple or Google account information from client for each test case. The UI will become more complex while LA Console supports more product types.
* How LA Console will support re-running only the failed tests without creating a new order? Eywa by default runs all the test cases in a test suite. When some of test cases fail, after bug fix, usually the [💬](#comment-38)same order can be reused for testing. Eywa has BYOD feature which allows clients to pass the order information as input, so that Eywa won’t create a new order. How to allow clients to pass the existing order as input from LA Console?
* We understand the current way of LA calling other services is done by Swayam plugins. Can LA Console directly call Eywa’s services through API Gateway? See diagram [Quip doc xqH5AF7wMOpb: HLD Eywa Console]
* What if JEMs are updated after test automation is generated and UAT has started? JEMs are generate again. How to generate test automation again?
* What is LA’s strategy to regenerate onboarding artifacts, such as, JEMs, ARD, test automation, etc ?
* Do you have only one LA UAT state machine or can it be more atomic? we should decouple test plan generation from test automation generation and test execution.
## [💬](#comment-39)FAQ
* [💬](#comment-40)[💬](#comment-41)Q: Why do we still need to build Eywa Console?
 * Timeline: Eywa supports more product types (D+P, D+D, standard subscription) than [💬](#comment-42)LA plans to support (Google IAP) in 2024.
 * Non-standard cases: Eywa is designed to support non-standard use cases which isn’t supported by LA Console.
 * No duplicate code: Eywa Console design has followed the development guide for LA Console: Eywa Console and LA Console use the same technologies (React + Meridian). LA Console can take dependency on the UI package for Eywa console, and add a small routing configs (< 1 day effort) to make Eywa Console functionality available on LA Console.
## Eywa Owned Tasks
||
||
||
||
||
|Task Name|Effort in weeks|ETA|Notes|
|Create Swayam Plugin to call DTAS CreateAutomation API|4|​|​|
|Create Swayam Plugin to call DTAS ExecuteAutomation API|4|​|​|
|Set up Eywa SNS topic which will be subsribed by LA Plugin callback listener|2|​|​|
|Add support to state machines to send SNS notification when test status changes|2|​|​|
|Build UAT Test Reporting page|​|3/14/2025|See task breakdown in 2024 Eywa Roadmap [Quip doc ep1iAaicNash: Eywa Roadmap] (32 weeks)|
|Build UAT Test Execution progress page (including retry)|​|​|See task breakdown in 2024 Eywa Roadmap [Quip doc ep1iAaicNash: Eywa Roadmap] (6 weeks)|
|Build UAT Test Automation Execution support from Console (Entry point for test execution)|22|​|approximate estimate|
|Add routing configs in LA Console to make Eywa Console functionality available on LA Console|2|​|​|
|E2E Testing|4|​|Using a recently launched product to ensure UAT functionalities work as expected on LA Console.|
|Total|~40|​|​|

## Sensitivity Analysis
We have come up with the following options for integrating with LA Console in 2024.
​
**Option 1: Eywa report with no LA integration \(SIM\)**
|Functionality|Devo|Prod|Time save per launch in weeks|Effort required in weeks|HC required|**Comments**|
|---|---|---|---|---|---|---|
|Build SIM in LA Console to cut SIM to Eywa team for UAT|Yes|Yes|0|2|​|Eywa team does not own UAT execution. Clients are exepcted to trigger and monitor the executions manually|
|Total|​|​|1|6|0|​|

**Option 2: Eywa report with LA integration  
**
|Functionality|Devo|Prod|Time save per launch in weeks|Effort required in weeks|HC required|**Comments**|
|---|---|---|---|---|---|---|
|Build UAT Test Reporting page|Yes|Yes|1|4|​|Eywa has invested 0.5 HC in 2024 for building UAT reporting page. The effort mentioned here for integration.|
|Build Swayam plugins to call Eywa from LA|Yes|Yes|0|4 to 6 weeks|​|Programatically return the UAT report back to LA console.|
|Total|​|​|1|10|0.25|​|

**[💬](#comment-43)Option 3 [Recommended]: Complete integration with LA  
**
|Functionality|Devo|Prod|Time save per launch|Effort required in weeks|HC required|**Comments**|
|---|---|---|---|---|---|---|
|Build UAT Test Reporting page|Yes|Yes|1|4|​|Eywa has invested 0.5 HC in 2024 for building UAT reporting page. The effort mentioned here for integration.|
|Build UAT Test Execution page (including retry)|Yes|Yes|1|22|​|Not prioritzed for Eywa Console in 2024|
|Build Swayam plugins to call Eywa from LA|Yes|Yes|0|4 to 6 weeks|​|Programatically return the UAT report back to LA console.|
|Notification on test case status|Yes|Yes|0|8 weeks|​|​|
|Total|​|​|2|40|1|​|

## Reference
* LA Orchestrator HLD: Launch Workflow Orchestration Framework [Quip doc XVUaA1gibdMq]
* Launch Orchestrator Components Design [Quip doc JzDBAlg9j9Ih]
* Launch Accelerator - System Architecture & Sequence Flow [Quip doc adaMAdHDYRKQ]
* Existing Swayam Plugins: Plugin Artifacts [Quip doc Vy8bAWddGs7U]
* SOP to Integrate new steps with orchestrator \(Plugin\) [Quip doc aSmEAKQ2NXRw]
* Eywa Console UI - Technology Choices [Quip doc kk30AUzdaThn]
## Appendix
### 1. Current Eywa User Experience
[image: image]​
​
PlantUML [internal link removed: plantuml.corp]
​
Clients onboard to Eywa to execute accounting UAT (both Devo and Prod testing) before product launch which is a separate process with their onboarding to other DA and Flash services, such as, DOX, Subs, Axon, Caspian, Flare, CARVE, etc. The current onboarding experience involves several manual steps:
* Clients open an intake SIM to Eywa team (See example).
* Eywa team evaluate the clients’ use cases and see if Eywa has supported their use cases. If not, either Eywa team or clients need to build the support first (See example).
* Clients prepare the test data
 * [Only for Prod] Create customers, payment methods, and safelist customers.
 * Set up test product details, e.g., ASINs, subscription plans, bundles, offers, vendors, etc.
 * Get JEMs file and test plan from FBI team.
* Clients start onboarding to Eywa following the SOP
 * Call GenerateAutomation API in DigitalTestAutomationService (DTAS) from Coral Explorer
 * Call ExecuteAutomation API in DigitalTestAutomationService (DTAS) from Coral Explorer to execute the tests when they are ready for UAT.
 * Call QueryResults API in DigitalTestAutomationService (DTAS) from Coral Explorer to check the status of tests.
 * Call GenerateReport API  in DigitalTestAutomationService (DTAS) from Coral Explorer to generate test report.
  * If tests fail, clients have to cut tickets the owning team to investigate the root cause. After bug fix, they need to rerun the tests.
  * If tests pass, they can share the report with FBI team for sign-off.
* If clients encounter any failures in the execution, they will need Eywa team to help investigate it.
* [Only for Prod] Once FBI sign-off the UAT, clients need to clean up the test orders: cancel subscriptions with full refund, return devices, etc.
### 2. User Test Input
### 2.1 D+D bundle
* Customer Id per test case
* Bundle ASIN
* Expected revenue adjustment amount and tax adjustment amount (if applicable)
* [Only required for renew] number of month for bundle intro period
* service provider id for each item in the bundle
* subs plan id for each item in the bundle
* subs plan group id for each item in the bundle
### 2.2 D+P bundle
* Customer Id per test case
* Shipping address
* Bundle ASIN
* Expected revenue adjustment amount and tax adjustment amount (if applicable)
​
### [💬](#comment-44)2.3 Standalone Subscription (Amazon Managed Payments )
* [💬](#comment-45)Safelisted Customer Id per test case
* listingDetails:
 * ASIN
 * merchant id
 * SKU
 * offer listing id
* paymentPreference
 * externalReferenceId
 * paymentPreferenceType
 * payStationClientId
* planAttributes
 * planId
 * planGroupId
 * contractDuration: interval (day/month/year) and unit
 * renewalNotification: interval (day/month/year) and unit
 * price: amount/ taxPriceType (exclusive or inclusive)
​


## Comments

### Comment Thread 1 {#comment-1}

> touch-less UAT.

Avanish Joshi: no FBI is required

### Comment Thread 2 {#comment-2}

> DA has a goal (link) to include the UAT on LA Console and make the launch process 100% automated for standard use cases. With the current process, UAT execution takes 4 weeks for clients (1 week for execution + 3 weeks for manual touch-points), however manual steps like initial learning curve, querying the test status, generating the report, investigating failed validations, and re-running failing test cases result in additional time (2-3 weeks). Please see Appendix 1 for details on the current UAT process on Eywa.

Jingyi Chen: could you please share me the kingpin goal link?

Avanish Joshi: can you please list the manual touch points

Jingyi Chen: I listed some in line 22 and 23

Hesham Darwish: [Kingpin goal 763037]

### Comment Thread 3 {#comment-3}

> Eywa’s vision is to simplify UAT across all Amazon businesses and accelerate client’s time to market.

Avanish Joshi: I think Eywa's vision is to simplify UAT across all Amazon business(digital + physical/retail)

### Comment Thread 4 {#comment-4}

> test execution

Prashant Brahme: this includes test generation right? Asking because we have used test plan generation, test case generation and test execution separately in the past

Jingyi Chen: yes, test automation generation should be zero-touch as well for standard test cases

### Comment Thread 5 {#comment-5}

> customerId

Shashank Agarwal: Curious if this is needed as input - because the clients need to determine the customer attributes which need to be set for these tests?

Prashant Brahme: This is required currently from clients and not FBI, right?

Jingyi Chen: this is only needed by Prod UAT because Prod has fraud check. We have to get customer ids safelisted by TRMS team. This is a manual step currently.

### Comment Thread 6 {#comment-6}

> Clients will have to provide test plan and user inputs through LA Console

Bhubaneswar Bisi: I think we also need to think on automating this . Can we derive the Test plan from the BUC mapping ?

Are we expecting any user inputs other than the BRD / features inputs ?

Hesham Darwish: +1 - why would clients provide the test plan?

Praveen Kotteswaran: Test plan is not automated today. This is the current process without test plan automation. Kindly refer to below section for LA-Eywa integ proposal

Jingyi Chen: Currently, test plan is provided by FBI team. They may come up with some test cases which are not one to one mapping to BUC.

### Comment Thread 7 {#comment-7}

> Proposed LA-Eywa  integration plan:

Praveen Kotteswaran: What are the requirements from Eywa for LA? We should have a section for it

### Comment Thread 8 {#comment-8}

> LA Console will have a dedicated int

Avanish Joshi: You may want to call it Test Configuration/Generation stage/page(s)

### Comment Thread 9 {#comment-9}

> Clients will be asked to provide the minimal test input (see user input example in Appendix 2)

Mitul Patel: Our goal should be to reduce any additional inputs.

Praveen Kotteswaran: Agreed. Some of these inputs are provided by clients as a part of DA on boarding. We prefer to fetch these inputs in a common intake step. Across the teams, we need to look at the attributes that clients have to provide while on-boarding.

### Comment Thread 10 {#comment-10}

> Eywa API’s to start the UAT execution

Prashant Brahme: Can we be more specific? Is it just a one time invocation as the diagram shows multiple invocations, one for test case generation and then execution

Bhubaneswar Bisi: I would rephrase it to LA invoke Eywa Plugin by passing required inputs. <Internally Eywa plugin would call required Eywa API and do the data translation (if required) >
👍 1

### Comment Thread 11 {#comment-11}

> publish notifications to LA Console when test status changes for clients to track test execution status

Prashant Brahme: are these periodic?
👍 1

Phyllis Jin: Or it would be better to have the real-time data. Like after each test case is done, it should publish a message with the test case status, either SUCCESS or FAILED

Also, a side topic, if we want to show all test cases in the LA console, we may need Eywa API to return the full list of test cases

Praveen Kotteswaran: These are real time notifications. Eywa can publish status for individual tests and entire suite.

Jingyi Chen: when test status changes, it will publist notification. Such as, test is in progress, test is failed, passed

Bhupendra Singh: Also there are already APIs available to fetch the test cases, querying the result and generating the report.

### Comment Thread 12 {#comment-12}

> 

Shashank Agarwal: Not sure on the conventions here, but from what I remember we might have 2 mapping [ACID , List<FBI_TestIDs>] and [FBI_Test_ID, EywaTestId]; I am guessing this store refers to the first mapping.
👍 1

Prashant Brahme: Can the SNS not simply send the execution details instead of a separate call?

Shilpa Ammireddy: Let's list out all the inputs required as pre- requisites

How is test automation different than test execution plugin?

Jingyi Chen: the input for different product types are different. I have listed some example in Appendix 2

Shashank Agarwal: Curious on the mental model for different layers(UATworkflow vs plugin vs RPC API ) and responsibilities here: Seems like this layer is acutely aware of the internal of Eywa (i.e. test generation, test execution).

Bhubaneswar Bisi: https://quip.com/FII9EAApHAh https://quip.com/FbA9EAkbXGp Are we having a separate workflow for UAT ? I believe we should have just Eywa plugin and let plugin have all logic ..

### Comment Thread 13 {#comment-13}

> LA Console UI will list out the UAT test cases with Eywa standard test case IDs

Hesham Darwish: why do we need to get that granular view to clients? and why do clients need to tell us which test cases to run? I think we should have a default per product type (such as IAP google)

Need to validate if we need an option to skip validation in case of the presence of custom requirements ?

### Comment Thread 14 {#comment-14}

> There will be an empty form for each test case for DA clients to fill in

Phyllis Jin: Could you elaborate more on this?

Jingyi Chen: Clients will fill out a form on LA Console UI to provide user input, such as customer id, ASIN, etc.

Phyllis Jin: Got it, for each test case, the customerID and ASIN should be different. They can be shared across different test cases

### Comment Thread 15 {#comment-15}

> Clients can uncheck the test cases they don’t want to run.

Prashant Brahme: Any reason we want to allow overrides? Because this needs FBI signoff

Praveen Kotteswaran: Targeted regression/testing needs

### Comment Thread 16 {#comment-16}

> DA clients provide the test data for each test case on LA Console UI.

Hesham Darwish: what is an example of test data?
👍 1

And can we use defaults?

Shilpa Ammireddy: Why do we ask test data at test case level? can we auto generate?

Is your TestDataGeneratorAPI not going to auto generate the data

### Comment Thread 17 {#comment-17}

> JEMs

Prashant Brahme: This is the standard JEM file right?

Jingyi Chen: yes, it needs to be standardized

### Comment Thread 18 {#comment-18}

> LA UAT state machine invokes the Eywa plugin with Eywa standard test case IDs, user input, and JEMs to generate test automation.

Jingyi Chen: no, they are different steps based on LA design.

action item: check with LA, include in LA requirements

### Comment Thread 19 {#comment-19}

> LA UAT state machine invokes the Eywa plugin with Eywa standard test case IDs, user input, and JEMs to generate test automation.

Jingyi Chen: no, they are different steps based on LA design.

action item: check with LA, include in LA requirements

### Comment Thread 20 {#comment-20}

> Eywa plugins calls ExecuteAutomation API in DTAS. It will trigger Eywa state machines to run.

Prashant Brahme: Is there a reason we are separating out generation and execution?

Praveen Kotteswaran: We need to be pro-active to ensure that the JEM and user inputs are compliant and present to gerneate the test suite. Fail fast so that we dont see issues during the final stage of UAT execution.

### Comment Thread 21 {#comment-21}

> Sequence Diagram:

Kenley Cheung: How do we handle transient system issues? Can we retry/update the state of a workflow after the fact?

### Comment Thread 22 {#comment-22}

> 

Phyllis Jin: curious why there are 2 steps to 1) generate the test suite; then 2) execute the test suite? Can we merge them into 1 step?

### Comment Thread 23 {#comment-23}

> Only the owning team can create the UAT automation

Prashant Brahme: This is a little vague. Can you explain

### Comment Thread 24 {#comment-24}

> Only FBI team can provide sign-off from LA Console.

Hesham Darwish: can you specify what sign-off we are targeting here? JEM and test plans?

### Comment Thread 25 {#comment-25}

> What will be the user experience for DA clients to use LA Console to execute UAT? Any mockups?

Hesham Darwish: shared mocks 

https://www.figma.com/file/r3hWYNite1MAXnCzsl0GAZ/Launch-Acceleration-UX?type=design&node-id=2388%3A6573&mode=design&t=NyAnhcjKqGuzqYGt-1

### Comment Thread 26 {#comment-26}

> LA has intake for Tax, and BRD. Should there be a separate Intake for UAT?

Hesham Darwish: what do you mean here by intake?

Phyllis Jin: Yes, if there's additional data need by UAT, we could create page or input box to gather UAT data

### Comment Thread 27 {#comment-27}

> Why LA needs to build a state machine for UAT?

Phyllis Jin: I believe we won't build a state machine for UAT, we will fully rely on Eywa to maintain the UAT workflow. For LA, we execute each task using the state machine which has three Lambdas - PreProcessor, TaskExecutor, and PostProcessor. Pre/PostProcessor are for auditing, validation, and only TaskExecutor will invoke Eywa plugin

Prashant Brahme: +1. There is no state machine for UAT. Only a plugin task

### Comment Thread 28 {#comment-28}

> Why LA needs to build a state machine for UAT?

Phyllis Jin: I believe we won't build a state machine for UAT, we will fully rely on Eywa to maintain the UAT workflow. For LA, we execute each task using the state machine which has three Lambdas - PreProcessor, TaskExecutor, and PostProcessor. Pre/PostProcessor are for auditing, validation, and only TaskExecutor will invoke Eywa plugin

Prashant Brahme: +1. There is no state machine for UAT. Only a plugin task

### Comment Thread 29 {#comment-29}

> Can LA Console UI directly call Eywa service through API Gateway?

Phyllis Jin: Is Eywa a Coral Service? Usually we recommend downstream team to create a Lambda plugin and register with LA. https://quip.com/uzgXA1R2HQbS
👍 1

Shilpa Ammireddy: This will also decouple and enable each teams to independently manage.

### Comment Thread 30 {#comment-30}

> Can LA Console UI directly call Eywa service through API Gateway?

Phyllis Jin: Is Eywa a Coral Service? Usually we recommend downstream team to create a Lambda plugin and register with LA. https://quip.com/uzgXA1R2HQbS
👍 1

Shilpa Ammireddy: This will also decouple and enable each teams to independently manage.

### Comment Thread 31 {#comment-31}

> We want clients to review the test automation before execution to ensure the correctness.

Prashant Brahme: How can they do this? What user experience are we defining after test automation?

Shilpa Ammireddy: What is the expectation or checks we do need form clients

### Comment Thread 32 {#comment-32}

> Should the call to generate test automation be sync or async? GenerateAutomation API in DTAS takes in user input, test cases, and JEMs, then return the created test suite. Test input file will be created and persisted in S3.

Prashant Brahme: What's the duration of executing all these steps?

### Comment Thread 33 {#comment-33}

> Will the JEMs created via ReGen be available on JEMs Developer?

Hesham Darwish: no as far as I know but https://quip.com/UXc9EAeBSvN can confirm

Phyllis Jin: At least in 2024, ReGen will create ARD and JEM and upload to LA S3 bucket.

Kelvin Lau: not directly. we don't have access to their write APIs to push directly to Fulcrum

### Comment Thread 34 {#comment-34}

> If no, Eywa should make use of JEM generated via ReGen for USL matching which requires code change.

Prashant Brahme: This one.

### Comment Thread 35 {#comment-35}

> How LA plan to notify clients about test status changes?

Prashant Brahme: Interim changes for test case statuses should be reflected on the UI, post final report generation it can be an email notification. https://quip.com/fGZ9EAMFFkX can chip in

### Comment Thread 36 {#comment-36}

> How LA plan to notify FBI team to review the test results?

Hesham Darwish: If a signoff is required then approval requests through amazon approvals. if no signoff is required this could be done through email/sim notifications

### Comment Thread 37 {#comment-37}

> user input, such as customer id, ASIN, subs plan, et

Praveen Kotteswaran: Kindly define the user inputs in Appendix

The UI will become more complex while LA Console supports more product types. -> Define what you refer by complex

Jingyi Chen: add user input for IAP, and bundle in appendix

this may not be LA problem. we anyway need to support this on Eywa console for non-standard use cases

unique inputs for UAT. other input can from other intakes

### Comment Thread 38 {#comment-38}

> same order

Phyllis Jin: The order created while executing Eywa test? Or client need to create some text order before triggering Eywa?

### Comment Thread 39 {#comment-39}

> FAQ

Praveen Kotteswaran: Can you add a Sensitivity Analysis section similar to this? https://quip.com/yunqAGWelbhu#temp:C:MLVd497e064b37f4dcfa0497d161

Jingyi Chen: added

### Comment Thread 40 {#comment-40}

> Q: Why do we still need to build Eywa Console?

Mitul Patel: Can we do a separate deeper dive here? I would want to avoid having different flows for client teams in the long run.

Let's review an LLD if we have one for EYWA console

Praveen Kotteswaran: Will discuss about it during the session.

### Comment Thread 41 {#comment-41}

> Q: Why do we still need to build Eywa Console?

Mitul Patel: Can we do a separate deeper dive here? I would want to avoid having different flows for client teams in the long run.

Let's review an LLD if we have one for EYWA console

Praveen Kotteswaran: Will discuss about it during the session.

### Comment Thread 42 {#comment-42}

> LA plans to support (Google IAP) in 2024.

Hesham Darwish: LA plans to support all subscriptions in 2024 and not only google IAP

standalone + IAP (Apple and Google)

### Comment Thread 43 {#comment-43}

> Option 3 [Recommended]: Complete integration with LA

Prashant Brahme: From client's POV what's the difference between option 2 vs option 3. It's not clear

### Comment Thread 44 {#comment-44}

> 2.3 Standalone Subscription (Amazon Managed Payments )

Prashant Brahme: Is this same across all channels? IAP & web?

Jingyi Chen: no, this is Amazon managed payments only.

### Comment Thread 45 {#comment-45}

> Safelisted Customer Id per test case

Prashant Brahme: maybe mention allowlisted


### Other Comments

> Thread 1

Jingyi Chen: I check with Prashant that there will be dedicated UAT pages

---

> Thread 2

Praveen Kotteswaran: Not the right thing to call out here

We do not know if Avanish is working on it or its stalled. This should be added as a task for Eywa

---

> Thread 3

Praveen Kotteswaran: Also how LA can support regression or ad-hoc testing

Jingyi Chen: can you clarify what regression testing you mean here? Once FBI signoff, clients don't need to run those tests again unless there is a new launch or accounting use cases change.

---

> Thread 4

Avanish Joshi: we should decouple test plan generation from test generation and test execution

---

> Thread 5

Avanish Joshi: Eywa Notification Engine exists and that should be the meaningful abstraction for notifications

---

> Thread 6

Mitul Patel: Shouldn't this be coming from EYWA/LA instead of clients?

Jingyi Chen: yes, it should come from LA.

---

> Thread 7

Bhubaneswar Bisi: Do we expected any configuration / inputs from client here other than LA console .. And Can we build this on LA/DC in a federated way to restrict in creating a separate console ?

---

> Thread 8

Prashant Brahme: Can we get a high level breakdown of this?

---

> Thread 9

Prashant Brahme: How are we saving 1 week here?

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | adaMAdHDYRKQ |
| Quip doc | AaDrA1cWpUtc |
| Quip doc | Vy8bAWddGs7U |
| Quip doc | CbumALEUzzdb |
| Quip doc | xqH5AF7wMOpb |
| Quip doc | ep1iAaicNash |
| Quip doc | XVUaA1gibdMq |
| Quip doc | JzDBAlg9j9Ih |
| Quip doc | aSmEAKQ2NXRw |
| Quip doc | kk30AUzdaThn |
| Kingpin goal | 763037 |
| Figma file | r3hWYNite1MAXnCzsl0GAZ |
