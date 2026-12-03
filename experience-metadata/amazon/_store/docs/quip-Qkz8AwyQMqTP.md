# DC - Data Ingestion Pipeline Task Breakdown

| Field | Value |
|---|---|
| Type | Quip document |
| ID | Qkz8AwyQMqTP |
| Project | Federated KB (linked) |
| Words | 749 |
| Depth | 1 |
| Found from | lUZ4AWbZuZ1P / MvvxAf7PooY4 |

## Outline

- List of New Infrastructure to Build
- Code Pipeline and Package
- Task Breakdown Details

## Content

There are two work-streams for implementing this pipeline; **Data Preparation** and **Data Processing**.
The common denominator between these two is the **Raw Asset Data S3** bucket and **Asset Ingestion Store **DynamoDB.
Data Preparation and Data Processing work-streams can be picked up in parallel.
​
**LLD Reference** - Digital Central - Data Ingestion Pipeline LLD [Quip doc MvvxAf7PooY4]
## List of New Infrastructure to Build
|#|**Infra Name**|**Type**|Data Preparation Workstream|Data Processing Workstream|Document Section|
|---|---|---|---|---|---|
|1|Data Connector|Lambda|Yes|No|2.3|
|2|Data Refresh|Lambda|Yes|No|2.3.5|
|3|Ingestion Manager|Lambda|No|Yes|**2.4.4**|
|4|Post Ingestion Handler|Lambda|No|Yes|2.4.2|
|5|Data Processor|Lambda|No|Yes|2.4.2|
|6|Processed Asset Data Store|S3|**No**|**Yes**|2.4.2|
|7|Raw Asset Data Store|S3|Yes|Yes|2.3.7|
|8|Asset Ingestion Store|DynamoDB|Yes|Yes|2.2.3|
|9|Data Ingestion Workflow|Step Functions|**No**|**Yes**|2.4.2|
|10|Failed Fetch DLQ|DLQ|**Yes**|No|2.3.1|

---
## Code Pipeline and Package
**Pipeline **-********[pipeline DigitalCentralDataIngestionJavaLambda] [pipeline DigitalCentralDataIngestionJavaLambda]
**Data Ingestion Package** - [package DigitalCentralDataIngestionJavaLambda]
**Data Ingestion CDK** -  [package DigitalCentralDataIngestionJavaLambdaCDK]
**Digital Central Java Commons Package** - [package DigitalCentralJavaCommons]
---
## Task Breakdown Details
**Parent SIM** - [SIM P199624112]
**Overall Tracking** - DC MLP Task Breakdown: ClientX High Level Work Back Plan [Quip doc eHHRADcVqGrb]
|Estimated Total Days for 1 Developer|46|
|---|---|
|Buffer Days|10|
|Total Days with Buffer|56|

|Task Name|Data Preparation Workstream|Data Processing Workstream|**Estimate in Days**|**Status**|Owner|SIM|**Comments**|
|---|---|---|---|---|---|---|---|
|Create Data Connector Skeletal Lambda|Yes|No|0.5|Completed|[Quip doc QMT9EAnM36N]Daniel Saw [Quip doc QMT9EAnM36N]|[SIM P200757898]|​|
|Create Data Refresh Skeletal Lambda|Yes|No|0.5|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM P203673975]|​|
|Create Ingestion Manager Skeletal Lambda|No|Yes|0.5|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM P206156873]|​|
|Create Post Ingestion Handler Skeletal Lambda|No|Yes|0.5|Completed|​|​|Dan - This may not be needed as notifications is deprioritized. Will look into this.|
|Setup Asset Ingestion Store DynamoDB|Yes|**Yes**|2|Completed|[Quip doc QMT9EAnM36N]Daniel Saw [Quip doc QMT9EAnM36N]|[SIM V1678557109]|​|
|Setup Raw Asset Data S3 Bucket|Yes|Yes|0.5|Completed|[Quip doc QMT9EAnM36N]Daniel Saw [Quip doc QMT9EAnM36N]|[SIM P203675405]|​|
|**\(Spike\)** Investigate Data Processing Solutions|No|Yes|4|Completed|[Quip doc QMT9EAnM36N]Daniel Saw [Quip doc QMT9EAnM36N]|[SIM V1678556210]|​|
|Implement Data Connector - Data Onboarding Strategy|Yes|No|3|Completed|[Quip doc QMT9EAnM36N]Daniel Saw [Quip doc QMT9EAnM36N]|[SIM P206140884]|​|
|Implement Data Connector - Fetch Wiki Strategy|**Yes**|No|3|Completed|[Quip doc QMT9EAnM36N]Daniel Saw [Quip doc QMT9EAnM36N]|[SIM P211212082]|​|
|Implement Data Connector - Fetch Quip Strategy|Yes|No|3|Not Needed|​|​|Dan - Deprioritized|
|Implement Data Refresh Lambda|Yes|No|3|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM V1678480505]|​|
|Create Scheduled Invocations for Refresh|Yes|No|0.5|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM V1678481939]|​|
|Setup Failed Fetches DLQ|Yes|No|0.5|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM P211211309]|​|
|Create CloudWatch Alarms for Failed Fetches|Yes|No|0.5|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM P211211309]|​|
|Implement Ingestion Manager Lambda|No|Yes|3|Completed|[Quip doc QMT9EAnM36N]Daniel Saw [Quip doc QMT9EAnM36N]|[SIM P206141108]|​|
|Implement Data Processor|No|Yes|5|Completed|[Quip doc QMT9EAnM36N]Daniel Saw [Quip doc QMT9EAnM36N]|[SIM P206140618]|​|
|Setup Data Processing Step Function|No|Yes|1|Completed|[Quip doc QMT9EAnM36N]Daniel Saw [Quip doc QMT9EAnM36N]|[SIM P211211737]|​|
|Implement Post Ingestion Handler|No|Yes|2|Completed|​|​|Dan - This may not be needed as notifications is deprioritized. Will look into this.|
|Setup Processed Asset Data S3 Bucket|No|Yes|0.5|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM P205025871]|​|
|Create CloudWatch Dashboard for Data Ingestion|Yes|Yes|1|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM P211211309]|​|
|Create CloudWatch Alerts|Yes|Yes|1|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM P211211309]|​|
|Configure SES for sending emails to DA Admins|No|Yes|0.5|Not Needed|​|​|​|
|E2E Testing and Bugfixes|Yes|Yes|10|Completed|[Quip doc QMT9EAnM36N]Daniel Saw [Quip doc QMT9EAnM36N] / [Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|[SIM P212595892]|​|
|​|​|​|​|​|​|​|​|

​


## Links found

| Kind | ID or name |
|---|---|
| Quip doc | MvvxAf7PooY4 |
| Quip doc | eHHRADcVqGrb |
| Quip doc | QMT9EAnM36N |
| Quip doc | DdL9EAlqYct |
| Package | DigitalCentralDataIngestionJavaLambda |
| Package | DigitalCentralDataIngestionJavaLambdaCDK |
| Package | DigitalCentralJavaCommons |
| Pipeline | DigitalCentralDataIngestionJavaLambda |
| SIM | P199624112 |
| SIM | P200757898 |
| SIM | P203673975 |
| SIM | P206156873 |
| SIM | V1678557109 |
| SIM | P203675405 |
| SIM | V1678556210 |
| SIM | P206140884 |
| SIM | P211212082 |
| SIM | V1678480505 |
| SIM | V1678481939 |
| SIM | P211211309 |
| SIM | P206141108 |
| SIM | P206140618 |
| SIM | P211211737 |
| SIM | P205025871 |
| SIM | P212595892 |
