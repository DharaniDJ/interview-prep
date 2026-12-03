# Launch Acceleration - Reporting DW Model

| Field | Value |
|---|---|
| Type | Quip document |
| ID | lIrTAY0zEUM6 |
| Project | RAGAS gate (linked) |
| Words | 1595 |
| Depth | 2 |
| Found from | linked from 1tafAnci9zzV |

## Outline

- 1. Purpose
- 2. Application overview
- 3. Problem Statement:
- 4. Glossary
- 5. Tenets
- 6 Requirements:
- 7. Architecture
- 8. Implementation
  - 8.1 Data Modeling
- Appendices
  - Doc data/Change log
  - FAQ
  - References/Other resources

## Content

​
## 1. Purpose 
The purpose of this document is to give an overview of LA (Launch Acceleration) Product Datamart design. This Datamart designed using AWS, BDT [wiki: BDT / Products] services.
## 2. Application overview
Launch Acceleration is a new initiative to build new Product that enables digital clients to onboard ALC, Subscriptions and bundles services. Though Swayam is self onboarding tool for Digital client, LA will address the delays/manual effort in the services onboarding process.
In 2023, Swayam Product team demonstrated the impact of goal to reduce launch time from 6 to 4 months for 1 new subscription client (Grocery) and 1 marketplace expansion (Blink BE) via manual retrospection of each task in the launch. There are ~30 (based on 2024 OP1 intake) planned new 2024 subscription launches that can benefit from the work delivered in 2023.
This Project objective is to establish an analytics foundation for the Launch Acceleration to
* Enable **MBR/WBR/Adhoc****reporting** and **analytics** on LA business metrics
* Enable **self-service** analytics.
* Enable a **single source **of truth for LA Data.
## 3. Problem Statement:
Currently Swayam [wiki: Swayam DCP SelfService Onboarding] team generates the Onboarding Product metrics manually and which take more efforts. so setting up new infra for analytics is significants for reducing manual efforts and will useful for build metrics, retrospect the task execution's.
​
## 4. Glossary
* LA (Launch Acceleration) - A new initiative to build a product that enables digital clients to onboard ALC, Subscriptions and bundles services.
* BDT - Amazon's Big Data Technologies services used in the datamart design.
* Swayam - Self-onboarding tool for Digital clients that LA aims to enhance by addressing delays/manual effort in services onboarding.
* BRD - Business Requirements Document, referenced in metrics for standard vs. non-standard features.
* SLA - Service Level Agreement, used to measure task compliance and breaches.
* LOB - Line of Business, used for categorizing and measuring launches.
* Cradle - Daily batch compute engine that runs in Spark to perform reading EDX, transformations, and loading into Andes Tables.
* Andes Tables - Stage and denormalized tables that are user consumable for analytical use cases.
* DDB - DynamoDB, LA Application tables owned by the Product team.
* Standard Launch - Launches that follow predefined templates and processes (needs definition in context).
* Non-standard Launch - Launches that require customization beyond standard templates (needs definition in context).
* Task Group - Categorization of tasks within the launch process.
* GL Code - General Ledger code used for financial tracking of launches.
* Acquisition Channel - Method through which subscriptions are acquired (IAP Google, IAP Apple, Web subscriptions).
## ****5. Tenets****
****Self Service**** – We design to unblock our customers and remove their direct dependency on Data engineering team.
**Data Quality **– We consider data quality as obligatory design concern.
****Powered by Amazon technology stack**** – We use Amazon technology wherever possible for building our solution.
**Expansion - **We build dataplatform that support future expansion of new services with minimal impact the datamodel.
​
## 6 Requirements:
User Requirements Launch Acceleration: Metrics and Reporting Requirements [Quip doc 1hkWAU5hNNrh]
​
||Requirements|Priority|
|---|---|---|
|1|Number of subscriptions that used Launch Acceleration vs that didn’t|P0|
|2|Number and % of launches per Line of Business (LOB)|P0|
|3|Number and % of launches per GL|P0|
|4|Number and % of launches per marketplace|P0|
|5|Number and % of features requested (in BRD) that are standard|P0|
|6|Number and % of features requested (in BRD) that are non-standard|P0|
|7|Number and % of features requested (in BRD) that are net new features|P0|
|8|Number and % of standard launches|P0|
|9|Breakdown of launches per subscription type: IAP Google, IAP Apple, Web subscriptions|P0|
|10|Avg. launch duration (calendar time) per subscription type: IAP Google, IAP Apple, Web subscriptions|P0|
|11|Avg. launch duration (calendar time) for standard launches|P0|
|12|Avg. launch duration (calendar time) for non-standard launches|P0|
|13|Avg. % of automated tasks per launch, per subscription type: IAP Google, IAP Apple, Web subscriptions|P0|
|14|Avg. % of automated tasks per task group|P0|
|15|Avg. % of client tasks, per subscription type: IAP Google, IAP Apple, Web subscriptions|P0|
|16|Avg. % of client tasks per task group|P0|
|17|Overall % of tasks breaching SLA|P0|
|18|% of tasks breaching SLA, per subscription type: IAP Google, IAP Apple, Web subscriptions|P0|
|19|% of tasks breaching SLA, per task group|P0|
|20|% of tasks breaching SLA, per task owner (Client/DA/Accounting/etc)|P0|
|21|Tasks that frequently breach SLA|P0|

## 7. Architecture
[image: image.png]### 7.1 Components:
**DDB: **LA Application tables owned by Product team.
​
**EDX: **Flattened entities/datasets for DW consumption.
​
**Cradle: **Daily****Batch compute engine runs in spark to perform reading EDX, Performs Transformation and Load into Andes Tables.
​
**Andes Tables: **Andes Stage and denormalized Tables are user consumable table for Analytical use case.
​
**Redshift: **Copy****Andes Tables subscribed to Redshift datashare for Powering Quicksight, Adhoc Querying and reports.
​
**Dashboard: **Product Metrics Dashboard for user self serves.
​
​
## 8. Implementation
### **8.1 Data Modeling**
#### **option 1: Star schema **
[image: image.png]​
Pros
​
* Countable metrics are stored in fact tables and joined to dimension tables for querying data
* Facts are normalized to dimensions, but dimension tables are not normalized making the data easier to query
* More effort in loading and querying (joins required) but easier to maintain as data scales
Cons:
​
* STAR schema separates dimensions into logical groups, avoiding data redundancy, but also adding complexity in querying the data.
* Customers must understand how the data fits together in order to build their queries.
​
#### **option 2: Denormalized Table \[Recommended\]**
Data stores in single denormalized table, will be easier for BIE/Users to query and build the metrics and dashboard.
Aggregated/Fact tables can be build on top of denormalized tables to power the dashboards/reports.
[image: image.png]​
​
**8.2 Metrics To schema Mapping:**
refer the doc for mapping Launch Acceleration Metrics and Schema Mapping: [Quip doc 7wsfAfhbqkZ3]
||Requirements|Mapping|Comments|
|---|---|---|---|
|1|Number of subscriptions that used Launch Acceleration vs that didn’t|​|Non LA Launches Can not measured as the data not available in the tables. we need to check how this is reported currently.|
|2|Number and % of launches per Line of Business (LOB)|ClientLaunchInput - ClientBusiness|​|
|3|Number and % of launches per GL|ClientLaunchInput - glCode|​|
|4|Number and % of launches per marketplace|ClientLaunchInput - glCode|​|
|5|Number and % of features requested (in BRD) that are standard|?|How to identify Standard BRD?|
|6|Number and % of features requested (in BRD) that are non-standard|?|How to identify non Standard BRD?|
|7|Number and % of features requested (in BRD) that are net new features|?|How to identify new set of features BRD?|
|8|Number and % of standard launches|?|How to identify Standard BRD?|
|9|Breakdown of launches per subscription type: IAP Google, IAP Apple, Web subscriptions|?|WorkflowRegistry Schema is deprecated, So how to identify the Subscription Type / Acquisition channel?|
|10|Avg. launch duration (calendar time) per subscription type: IAP Google, IAP Apple, Web subscriptions|?|WorkflowRegistry Schema is deprecated, So how to identify the Subscription Type / Acquisition channel?|
|11|Avg. launch duration (calendar time) for standard launches|?|How to identify Standard BRD?|
|12|Avg. launch duration (calendar time) for non-standard launches|?|How to identify non Standard BRD?|
|13|Avg. % of automated tasks per launch, per subscription type: IAP Google, IAP Apple, Web subscriptions|?|WorkflowRegistry Schema is deprecated, So how to identify the Subscription Type / Acquisition channel?|
|14|Avg. % of automated tasks per task group|RegionalTaskDefinition - TaskGroup|How to identify a task is Manual or Automated?  
SIM Type tasks are manual ? and non SIM type are automate? from TaskExecutionDetails schema?|
|15|Avg. % of client tasks, per subscription type: IAP Google, IAP Apple, Web subscriptions|?|WorkflowRegistry Schema is deprecated, So how to identify the Subscription Type / Acquisition channel?|
|16|Avg. % of client tasks per task group|RegionalTaskDefinition - TaskGroup|​|
|17|Overall % of tasks breaching SLA|TaskExecutionDetails -  
SLACompliance|​|
|18|% of tasks breaching SLA, per subscription type: IAP Google, IAP Apple, Web subscriptions|TaskExecutionDetails -  
SLACompliance|WorkflowRegistry Schema is deprecated, So how to identify the Subscription Type / Acquisition channel?|
|19|% of tasks breaching SLA, per task group|TaskExecutionDetails -  
SLACompliance  
RegionalTaskDefinition - TaskGroup|​|
|20|% of tasks breaching SLA, per task owner (Client/DA/Accounting/etc)|TaskExecutionDetails -  
SLACompliance  
  
RegionalTaskDefinition -  
OwnerTeamName|​|
|21|Tasks that frequently breach SLA|TaskExecutionDetails -  
SLACompliance|​|

****8.3 Table Design and Data Pipeline****
Launch Acceleration DW Pipeline: [Quip doc RJBJAISCHRPo]
​
​
**8.4 Dashboard Details:**
Analysis: [internal link removed: us-east-1.quicksight.aws]
Dashboard: [internal link removed: us-east-1.quicksight.aws]
## **Appendices **
### Doc data/Change log 
A simple table of version information conveys the status of your doc at a glance.
|Version|Author|Status|Comments|
|---|---|---|---|
|1. 0|@paarasan|Complete|​|
|​|​|​|​|

### FAQ
### References/Other resources
Launch Acceleration: Metrics and Reporting Requirements [Quip doc 1hkWAU5hNNrh]
Launch Orchestrator LLD - Data Schemas [Quip doc 3HwnA0y5rvSb]
Launch Workflow Orchestration Framework HLD [Quip doc XVUaA1gibdMq]
Orchestrator Requirements [Quip doc ff3cAjKlZcYa]
Launch Orchestrator LLD - Task Types [Quip doc cY88Akqd5x2p]
[wiki: Swayam_DCP_SelfService_Onboarding]
Launch Orchestrator Components Design [Quip doc JzDBAlg9j9Ih]
​
---
_--wiki-sync: "__Users/paarasan/Quip/LaunchAcceleration-ReportingDWModel_ [wiki: Users / paarasan / Quip / LaunchAcceleration-ReportingDWModel]_"--_
​


## Links found

| Kind | ID or name |
|---|---|
| Quip doc | 1hkWAU5hNNrh |
| Quip doc | 7wsfAfhbqkZ3 |
| Quip doc | RJBJAISCHRPo |
| Quip doc | 3HwnA0y5rvSb |
| Quip doc | XVUaA1gibdMq |
| Quip doc | ff3cAjKlZcYa |
| Quip doc | cY88Akqd5x2p |
| Quip doc | JzDBAlg9j9Ih |
| Wiki page | Swayam\_DCP\_SelfService\_Onboarding |
| Wiki page | BDT/Products |
| Wiki page | Swayam DCP SelfService Onboarding |
| Wiki page | Swayam_DCP_SelfService_Onboarding |
| Wiki page | Users/paarasan/Quip/LaunchAcceleration-ReportingDWModel |
