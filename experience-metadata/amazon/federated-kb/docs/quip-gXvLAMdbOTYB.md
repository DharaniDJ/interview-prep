# DC Metrics Instrumentation Design

| Field | Value |
|---|---|
| Type | Quip document |
| ID | gXvLAMdbOTYB |
| Project | Federated KB (linked) |
| Words | 8072 |
| Depth | 2 |
| Found from | linked from KIlFAO45C6QP |

**Doc details as stated in the doc:**

- Date / Purpose / Attendee(s)

## Outline

- 1.1 Problem Statement
- 1.2 Glossary
- 1.3 System Functional Requirements
- 1.4 System Non-Functional Requirements
- 1.5 Out of Scope
- 1.6 In Scope Platform Level Metrics
- [💬](#comment-3)1.7 In Scope Feature Level Metrics
- 2.1 Key Design Decisions
- 2.2 High Level Flow
- 2.3 Detailed Architecture
  - 2.3.1 Infrastructure Dependencies
  - 2.3.2 Architecture Diagram
  - 2.4.1 Mons Metrics
  - 2.4.2 Katal Metrics
  - 2.4.3 Mons Clickstream Feed Configuration
- 2.5 Technical Feasibility Analysis
  - 2.5.1 Data Publishing
  - [💬](#comment-9)2.5.2 Data Storage
  - 2.5.3 Clickstream vs Katal Metrics Use Cases
- 4.1 Timelines
- 4.2 Platform Level Tasks
- 4.3 Feature Level Tasks
  - 4.3.1 DC Intake
  - 4.3.2 DC Nav
  - 4.3.3 DC Documentation
  - 4.3.4 DC Search
  - 4.3.5 Parker \(Chatbot\)
- 5.1 Reference Links
- 5.2 Katal Metrics Data
  - 5.2.1 Sample Katal Metrics Publish Event
- 5.3 Click Stream Data
  - 5.3.1 Sample Click Interaction Event
- 5.4 Digital Central Metrics Data Provider
- 5.5 CSAT/NPS Formula
  - CSAT
  - NPS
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
  - Other Comments

## Content

The scope of this document details the technical architecture and implementation approach for capturing and instrumenting metrics across applications on the Digital Central platform.
---
#### Document Review
|Date|Purpose|Attendee(s)|
|---|---|---|
|08/25/2025|ClientX Senior Devs OO|[Quip doc QMT9EAnM36N]Daniel Saw [Quip doc QMT9EAnM36N]|
|TBD|MIDAS POC Review|[Quip doc QMT9EAnM36N]Daniel Saw [Quip doc QMT9EAnM36N], [Quip doc MTC9EAb0Kdt]Soujanya Subbaiah [Quip doc MTC9EAb0Kdt]|

#### Stakeholder Sign-Offs
|Name|Role|Team|
|---|---|---|
|[Quip doc QMT9EAnM36N]Daniel Saw [Quip doc QMT9EAnM36N]|Dev|ClientX|
|[Quip doc TVM9EAR4Myz]Bhubaneswar Bisi [Quip doc TVM9EAR4Myz]|Manager|ClientX|
|[Quip doc MTC9EAb0Kdt]Soujanya Subbaiah [Quip doc MTC9EAb0Kdt]|Dev|MIDAS|

---
# 1. Overview
## 1.1 Problem Statement
Currently, each new metric requires building custom data pipelines and QuickSight dashboards for analytics, creating significant development overhead.
​
**Digital Central Metrics Instrumentation Design** solves this by automatically capturing application performance and engagement data to drive informed decision-making. The platform standardizes metric collection and prevents data duplication through configuration-based deployment, eliminating the need for custom pipelines when adding new metric fields. As part of this design, a new API will be created to vend out engagement metrics to implement data driven UI state management.
​
## 1.2 Glossary
* **Andes** - Amazon internal centralized data lake for sharing and discovering data.
* **CDS** - Click Stream Data Service, storage engine for clickstream data.
* **Clickstream** - User behavior on a website captured through click actions.
* **Clickstream Feed** - A logical grouping of clickstream data from a site owned by CDS team.
* **CSM** - Client Side Metrics, a lightweight JavaScript library for producing client side metrics.
* **ETL** - Extract Transform Load, a process to combine data from different sources.
* **FieldSense** - Amazon internal survey platform.
* **PMET** - Amazon internal real time monitoring tool.
* **Sushi** - Amazon internal service for brokering events.
​
## 1.3 System Functional Requirements
**As a DC app developer, I want to: **
* **P0** - Instrument standard metric fields such as page views, user interactions, API calls, and errors with minimal code changes.
* **P0** - Automatically capture common platform metrics (_response times, error rates, throughput_) with minimal development overhead.
* **P0** - Define custom metrics specific to my application through a standard library.
* **P0** - Publish metrics data to a data lake for ETL jobs to consume.
* **P0** - Vend out captured metrics through an API for UI applications to consume.
​
## 1.4 System Non-Functional Requirements
* Publishing metrics must be at a rate of 50 TPS or less. _\(Anything higher requires IMR contribution or owning the cost\)._
* Engagement metrics API must support high frequency and low latency queries ( _< 500ms_ )
​
## 1.5 Out of Scope
* **[💬](#comment-1)DC Notifications metrics** are out of scope, implementation of this feature has been deprioritized.
* [💬](#comment-2)**Metrics data ETL**is out of scope, this will be implemented by MIDAS team.
* **QuickSight dashboard creation** is out of scope, this will be implemented by MIDAS team.
* **RED \(Critical & Restricted\) Data** metrics are out of scope, the proposed infrastructure will not be used to handle metrics in this classification as this requires data encryption in transit.
​
## 1.6 In Scope Platform Level Metrics
_Referenced from BRD_ - DC Metrics [Quip doc kZcMAM748m39]
_Last updated_ - 09/15/2025
|Category|Anchor #|Metric|Priority|Type|Data Publisher|Data Source for ETL|Andes Dataset (Prod)|Andes Dataset (Beta)|Method Name|Metric Key|
|---|---|---|---|---|---|---|---|---|---|---|
|Adoption and Engagement|P1|Total number of unique users in a point of time|P0|Metric|Mons Spectrometer|Spectrometer Andes Table|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|​|​|
|​|P2|Number of first time visitors|P0|Metric|Mons Spectrometer|Spectrometer Andes Table|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|​|​|
|​|P3|Number of unique Mons sessions in a point of time|P0|Metric|Mons Spectrometer|Spectrometer Andes Table|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|​|​|
|​|P4|Filter by user's job role|P0|Filter|employee-limited-tos [internal link removed: datacentral]|employee-limited-tos [internal link removed: datacentral]|employee-limited-tos [internal link removed: datacentral]|employee-limited-tos [internal link removed: datacentral]|N/A|​|
|​|P5|Total page views|P0|Metric|Mons Spectrometer|Spectrometer Andes Table|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|​|​|
|​|P6|Time on page (average)|P0|Metric|Mons Spectrometer|Spectrometer Andes Table|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|​|​|
|​|P7|Total page views per session|P0|Metric|Mons Spectrometer|Spectrometer Andes Table|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|​|​|
|​|P8|Bounce rate where users left DC within 10 secs|P0|Metric|Mons Spectrometer|Spectrometer Andes Table|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|​|​|
|​|P9|Exit rate per DC page|P0|Metric|Mons Spectrometer|Spectrometer Andes Table|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|SPECTROMETER\_WEB\_METRICS [internal link removed: datacentral]|​|​|
|​|P10|Click through rate to external navigation from DC|P0|Metric|Katal Metrics Library|Katal Andes Table|​|​|​|​|
|​|P11|Number of Business Profiles on DC|P0|Metric|Registered Businesses|DC Metrics API|N/A|N/A|N/A|​|
|​|P12|Number of Users per Business Profile|P0|Metric|Business Bindles|DC Metrics API|N/A|N/A|N/A|​|
|Conversion|P13|Landed on DC home and started a Launch|P0|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|UserSessionActivity|userAction.launchStarted, userAction.launchNotStarted|
|​|P14|Landed on DC home and navigated to a console|P0|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|UserSessionActivity|navigatedToPage|
|​|P15|Landed on DC home and navigated to a documentation|P0|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|UserSessionActivity|navigatedToPage|
|​|P16|Landed on DC home and engaged with Parker|P1|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|UserSessionActivity|userAction.chatbotWindowClick|
|System Performance|P17|Site uptime|P0|Metric|Katal Metrics Library|Katal Andes Table|​|​|​|​|
|​|P18|Site error rate|P0|Metric|Katal Metrics Library|Katal Andes Table|​|​|​|​|
|​|P19|Page load time|P0|Metric|Katal Metrics Library|Katal Andes Table|katal\_metrics\_sellercentral\_timers [internal link removed: datacentral]|katal\_metrics\_sellercentral\_preprod\_timers [internal link removed: datacentral]|Initialization|Latency|
|​|P20|App error rate (Client Side)|P0|Metric|Katal Metrics Library|Katal Andes Table|​|​|​|​|
|User Feedback|P21|Number of DC feedback submissions|P1|Metric|Katal HMD|Katal Andes Table|​|​|​|​|
|​|P22|Type of feedback (positivie, negativie, suggestions)|P1|Filter|N/A|N/A|N/A|N/A|N/A|​|
|User Satisfication|P23|Customer Satisfication Score (CSAT)|P1|Survey|Feedback API|Feedback Andes External Table|N/A|N/A|N/A|​|
|​|P24|Net Promoter Score (NPS)|P1|Survey|Feedback API|Feedback Andes External Table|N/A|N/A|N/A|​|

​
## [💬](#comment-3)1.7 In Scope Feature Level Metrics
_Referenced from BRD_ - DC Metrics [Quip doc kZcMAM748m39]
_Last updated_ - 09/12/2025
|Application Name|Dev POC|App Dev Phase|Anchor #|Metric|Priority|Type|Data Publisher|Data Source for ETL|Andes Dataset (Prod)|Andes Dataset (Beta)|Method Name|Metric Key(s)|String Value|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|DC Intake|[Quip doc CaI9EASMqYR]Deepika Balam [Quip doc CaI9EASMqYR]|Prod Launched|F1|Number of intakes|P0|Metric|DynamoDB|Andes External Table|dc\_intake\_request\_prod [internal link removed: datacentral]|N/A|N/A|N/A|N/A|
|​|​|​|F2|Number of open intakes|P0|Metric|DynamoDB|Andes External Table|dc\_intake\_request\_prod [internal link removed: datacentral]|N/A|N/A|SimStatus.Open|N/A|
|​|​|​|F3|Average resolution time|P0|Metric|DynamoDB|Andes External Table|dc\_intake\_request\_prod [internal link removed: datacentral]|N/A|AuditInfo|SimStatus.Resolved|N/A|
|​|​|​|New 1|Number of Intakes created|P0|Metric|DynamoDB|Andes External Table|dc\_intake\_request\_prod [internal link removed: datacentral]|N/A|​|​|​|
|​|​|​|F4|Number of users landed on DC but did not create intake|P0|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|UserSessionActivity|​|​|
|​|​|​|F5|Time spent to create intake|P0|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], TIMERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], TIMERS [internal link removed: datacentral]|Activity|activeTimeInMs|DAIntakeForm_Active|
|​|​|​|F6|Intake deflection rate|P1|Metric|Katal Metrics Library|Katal Andes Table|TBD|TBD|​|​|​|
|​|​|​|F7|Filter by time period, request type, and business|P0|Filter|N/A|N/A|N/A|N/A|N/A|N/A|N/A|
|DC Nav|[Quip doc MWe9EAuVE7W]Kyle Short [Quip doc MWe9EAuVE7W]|Dev Complete|F8|Click rate for headers and capabilities|P0|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|ButtonClick|buttonId, buttonType|dc-nav-header, dc-nav-capability|
|​|​|​|F9|Average time spent in navigation menu|P0|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], TIMERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], TIMERS [internal link removed: datacentral]|Activity|activeTimeInMs|DcRegistryMenu_Active|
|​|​|​|F10|Abandoned navigation attempt|P0|Metric|Katal Metrics Library|Katal Andes Table|​|​|​|​|​|
|​|​|​|F11|Number of clicks to destination|P0|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|UserSessionActivity|navigatedToPage|​|
|​|​|​|F12|Click through stream from menu structure|P0|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|UserSessionActivity|navigatedToPage|​|
|DC Documentation|[Quip doc MWe9EAuVE7W]Kyle Short [Quip doc MWe9EAuVE7W]|Implementation|F13|Page View for each console|P0|Metric|Spectrometer|Spectrometer|​|​|​|​|​|
|​|​|​|F14|Unique visitors for each console|P0|Metric|Spectrometer|Spectrometer|​|​|​|​|​|
|​|​|​|F15|Average time spent on each console documentation page|P0|Metric|Spectrometer|Spectrometer|​|​|​|​|​|
|​|​|​|F16|Clickstream to documentation page|P0|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|UserSessionActivity|navigatedToPage|​|
|​|​|​|F17|Time since documentation was last updated|P0|Metric|DynamoDB|Andes External Table|dc\_asset\_ingestion\_details\_prod [internal link removed: datacentral]|N/A|AssetType.SERVICE_DOCUMENTATION|DocumentMetadata.metadataAttributes.lastModified|N/A|
|​|​|​|F18|Percent of helpful votes per service|P1|Metric|DynamoDB|Andes External Table|dc\_feedback [internal link removed: datacentral]|N/A|​|​|​|
|​|​|​|F19|Percent of unhelpful votes per service|P1|Metric|DynamoDB|Andes External Table|dc\_feedback [internal link removed: datacentral]|N/A|​|​|​|
|​|​|​|F20|Number of text feedback per service|P1|Metric|DynamoDB|Andes External Table|dc\_feedback [internal link removed: datacentral]|N/A|​|​|​|
|​|​|​|F21|Documentation section views|P1|Metric|DynamoDB|Andes External Table|dc\_feedback [internal link removed: datacentral]|N/A|​|​|​|
|​|​|​|F22|Filter by most viewed documentation sections|P1|Filter|N/A|N/A|N/A|N/A|N/A|N/A|N/A|
|DC Search|[Quip doc FVT9EAVsIzn]Sachin Kariyattin [Quip doc FVT9EAVsIzn]|Implementation|F23|Number of users who used search in a mons session|P1|Metric|Katal Metrics Library|Katal Andes Table|​|​|​|​|​|
|​|​|​|F24|Search result to click through rate|P1|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|​|Search|URL\_Click CR-231479574 rev 1|item.url|
|​|​|​|F25|Search failure rate|P1|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|​|SubmitSearchFeedback|API Metrics|N/A|
|​|​|​|F26|Most frequent search terms|P1|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|​|Search CR-227980648|Term|currentQuery|
|​|​|​|F27|Failed results with search terms|P1|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|​|Search CR-227980648|Term_No_Results|currentQuery|
|​|​|​|F28|Search rate with no returned results|P1|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|​|Search CR-227980648|No_Results|N/A|
|​|​|​|F29|Number of searches with filters|P1|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|​|Search CR-227980648|Filters|filtersString|
|​|​|​|F30|Deep dive (button) click rate from Parker response|P1|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|DiveDeeperClick|AssistantResponseCard|N/A|
|​|​|​|F31|Filterable by timeframe and user's job role|P1|Filter|N/A|N/A|N/A|N/A|N/A|N/A|N/A|
|Parker (Chatbot)|[Quip doc KMd9EAYFiL0]Nitish Sekar [Quip doc KMd9EAYFiL0]|Dev Complete|F32|Number of interactions (sessions)|P0|Metric|DynamoDB|Andes External Table|dc\_conversations\_prod [internal link removed: datacentral]|N/A|ConversationId|N/A|N/A|
|​|​|​|F33|Number of unique users|P0|Metric|DynamoDB|Andes External Table|dc\_conversations\_prod [internal link removed: datacentral]|N/A|UserAlias|N/A|N/A|
|​|​|​|F34|Number of unique users that used Parker per timeframe|P0|Filter|N/A|N/A|N/A|N/A|N/A|N/A|N/A|
|​|​|​|F35|Average response time|P0|Metric|DynamoDB|Andes External Table|dc\_conversations\_prod [internal link removed: datacentral]|N/A|Role.assistant|Performance.TotalLatency|N/A|
|​|​|​|F36|Number of client messages per session|P0|Metric|DynamoDB|Andes External Table|dc\_conversations\_prod [internal link removed: datacentral]|N/A|SortKey.METADATA|messageCount|N/A|
|​|​|​|F37|Number of message likes per chat session|P0|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|ButtonClick|buttonId, buttonType|positive-feedback, dc-parker-message-feedback|
|​|​|​|F38|Number of message dislikes per chat session|P0|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|ButtonClick|buttonId, buttonType|negative-feedk, dc-parker-message-feedback|
|​|​|​|F39|Number of prompts per category|P0|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|ParkerSession|category|N/A|
|​|​|​|F40|Number of prompts parker could not answer but points to fallback (Parker response relevency score is below threashold)|P0|Metric|DynamoDB|Andes External Table|dc\_conversations\_prod [internal link removed: datacentral]|N/A|​|​|N/A|
|​|​|​|F41|Avg session rating|P0|Metric|Katal Metrics Library|Katal Andes Table|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|STRINGS [internal link removed: datacentral], COUNTERS [internal link removed: datacentral]|ParkerSession|session-rating|N/A|

---
# 2. System Design Proposal
## 2.1 Key Design Decisions
This design was built upon **3** key design decisions...
* **Leverage existing technology **to minimize development overhead.
* **Implement a flexible schema** that supports current requirements while enabling extensibility for future metrics.
* **Simplify complex metrics** to counter, timer and string models to standardize querying and processing downstream.
​
## 2.2 High Level Flow
Metrics instrumentation **captures** data from DC platform and all tenant applications, **publishes** to an Amazon internal Data lake (Andes), and **aggregate** data to create QuickSight dashboards for analytics purposes.
[image: no caption]​
## 2.3 Detailed Architecture
The proposed architecture leverages existing libraries and services for instrumenting data.
### 2.3.1 Infrastructure Dependencies
* **Mons **- Digital Central is hosted on Mons to leverage mons site configurations.
* **Katal **- Digital Central applications leverage the Katal framework which provides @amzn/katal-metrics-mons [package KatalMetricsMons] library with auto configuration for apps hosted in mons to publish metrics.
* **Clickstream **- Mons auto configures clickstream publishing to a specified feed through site configurations.
* **Sushi **- Metrics are published via an API to an unagi endpoint and sent to nexus.
* **Nexus **- Accepts raw metrics and does batch processing to append records to an Andes tables.
* **Andes **- Metrics are persisted into Andes tables for ETL jobs to consume.
### 2.3.2 Architecture Diagram
2.5 Technical Feasibility Analysis [Quip doc gXvLAMdbOTYB] covers the justification of each tech choice displayed in this diagram.
[image: no caption]## 2.4 Framework Provided Metrics Capabilities
The **Digital Central website** was built using******Mons** [wiki: Mons] and the **Katal Build and Deploy [internal link removed: katal]** system. Both Mons and Katal brings out of the box metrics with different use cases.
### 2.4.1 Mons Metrics
**Mons metrics [wiki: Mons / Onboarding / User_Guide / Metrics]** are fully out of the box metrics provided by the mons site framework. These metrics are **not** configurable.
However, Mons provides CSM through site configurations. As part of CSM, Clickstream data is automatically instrumented to CDS. 4.3 Click Stream Data [Quip doc gXvLAMdbOTYB]
### 2.4.2 Katal Metrics
**Katal Metrics** [internal link removed: katal] is a JavaScript library provided by the Katal framework to publish metrics. The Katal metrics schema supports three categories; **string**, **counter**, and **timer** which aligns with the design decision to **simplify complex metrics**. 4.2 Katal Metrics Data [Quip doc gXvLAMdbOTYB]
### 2.4.3 Mons Clickstream Feed Configuration
Client side metrics is available in the form of a clickstream feed through site configurations in mons. Clickstream feeds are not a default selection but can be configured to point to a specific feed such as **scna** (_Seller Central NA_). Although the clickstream event configurations is out of the box, Digital Central will need to create a feed for itself and will require onboarding onto the Clickstream platform.
​
## 2.5 Technical Feasibility Analysis
The following tables explores the use cases of each tech choice while highlighting the design decision of **leveraging existing technology**. Note that Data ETL and dashboard creation is not in scope.
### 2.5.1 Data Publishing
|Tech Name|Type|Metrics Use Case|Framework Provided|Maintainer|Cost Ownership|
|---|---|---|---|---|---|
|CSM|Library|JS library for capturing analytics data. This library gives the most flexibility to capture complex metrics with the caveat that it has the most development overhead. This is not needed if metric requirements can be simplified into string, counter, timer models.|Yes|CSM Team|N/A|
|Katal Metrics Mons|Library|JS library to capture and publish metrics structured as a string, counter, or timer. This library is auto configured to support Mons based applications by providing context (site, service name, API endpoints) out of the box.|Yes|Katal Team|N/A|
|DC CSM Wrapper|Library|JS library to implement common methods to capture and publish DC specific business metrics across apps in Digital Central. This library extends CSM library and could be explored as an add on in the future to standardize metrics instrumentation across Digital Central native applications.|No|ClientX Team|N/A|
|Mons Clickstream Feed|Service|Mons auto configured metrics for CSM. These metrics are published to clickstream team owned datasets [wiki: Clickstream / Data / ClickstreamCoreDatasets]. Captured clickstream metrics can be accessed in Andes through an EDX feed that CDS creates.|Yes|ClientX Team|Clickstream Team|
|Katal Monitoring CloudWatch|Construct|Katal provided construct that acts as a data sink for metrics. This can be used for joining application logs with related metrics (i.e. mons-session-id).|Yes|Katal Team|ClientX Team|
|Katal Monitoring API Gateway|Construct|Katal provided construct to publish metrics via API request. This replaces Sushi's unagi endpoints which are used to publish metrics via and API request.|Yes|Katal Team|ClientX Team|
|Katal Monitoring Lambda|Construct|Katal provided construct to publish metrics to data sinks such as Andes. Although CloudWatch is an option, it provides no benefit for metrics instrumention outside of debugging.|Yes|Katal Team|ClientX Team|

The preferred solution is to use **Katal Metrics Mons library** and **Mons Clickstream Feed**.
​
**Justification**
Katal Metrics allows for capturing page interactions through code via an action publisher. An action is any interaction that happens in a page. Katal Metrics also has the concept of related metrics which can join together server side metrics. For Digital Central’s use case, the mons session can be utilized as a related metric to join together page interactions with service executions (i.e. User lands on DC and starts a launch in Launch Acceleration). This works because mons session ID is sent as headers in every API request.
​
Although Katal Metrics can be used to capture user behavior with related metrics, clickstream feed handles this out of the box at a very detailed level such as component X Y page coordinates, component chain (i.e. **html** → **body** → **div** → **button**), and capturing mons session per event. 4.3.1 Sample Click Interaction Event [Quip doc gXvLAMdbOTYB]
​
For Digital Central’s use case, clickstream metrics highlight the amount of interactions taken to get from home to a specific page which gives insights on how to best model routes across applications in Digital Central.
​
Therefore a combination of Katal Metrics and Clickstream is suffice to meet all the requirements while following the 3 key design decisions.
​
**Is this Scalable?**
Katal metrics using Sushi driver for event brokering will have a limitation of **50 TPS**. Digital Central [💬](#comment-5)currently peaks **35 active sessions** a day (as of 08/22/2025) in prod.
​
[💬](#comment-6)Each metrics to publish is an API call to unagi (_Sushi Event broker endpoint_). Assuming that a normal activity, such as a combination of site navigation, button click counters and page timers, is about 50 API calls per session at the high end, the current estimated TPS is...
* 35 sessions per day * 50 API requests per session = 1750 total traffic per session
* 1750 total traffic / 86400 seconds per day = **0.0203 TPS**
* [💬](#comment-7)Current estimations suggests** 87,500** daily sessions would be needed to breech the 50 TPS threshold
[💬](#comment-8)Upon encountering 50+ TPS after onboarding high traffic native applications, Katal metrics constructs can be introduced to publish traffic through Digital Central owned infra using Katal Monitoring which sends the metrics to the same Andes table as the Sushi driver anyways. But at this point, metrics publishing will start incurring cost onto Digital Central’s IMR.
​
In conclusion,** yes **the preferred solution is currently scalable to support collecting metrics across all applications in DC. High traffic (50+ TPS) applications onboarding to Digital Central will use Katal Monitoring with Andes as the data sink.
​
### [💬](#comment-9)2.5.2 Data Storage
|Tech Name|Type|Metrics Use Case|Maintainer|Framework Provided|Cost Ownership|
|---|---|---|---|---|---|
|Clickstream Andes Table|Data Lake|All clickstream related data is persisted into this Andes table. This table can be used for querying user behavior on DC platform on a daily basis. The table is updated through an EDX feed [internal link removed: datacentral] that is created from CDS.|MIDAS Team|Yes|ClientX Team|
|Katal Andes Table|Data Lake|Provided by the Katal Metrics framework. All published metrics persist to this table in both prod and non-prod environments. Jobs can access to this table to perform data ETL and create QuickSight dashboards.|Katal Team|Yes|Katal Team|
|DynamoDB|Key Based Store|DC's resources such as intake, conversation, document metadata are all stored in DDB. Kinesis streams to a Datacraft job is required to normalize and dedup data before publishing to an Andes table. This could introduce development overhead when introducing a new business metric.|ClientX Team|No|ClientX Team|
|Andes External Tables|Data Lake|External tables allows for exporting DynamoDB data directly into Andes **without maintaining a data ingestion pipeline** (i.e. Kinesis & Datacraft). This reduces operational and development overhead and allows for using DDB records for business metrics such as number of intakes and conversation likes/dislikes.|ClientX Team|Yes|ClientX Team|
|S3|File Store|Cost effective storage solution for persisting captured metrics and could be used as a data source for Athena for anlaysis and querying. However, for engagement metrics API use case, this approach could introduce too high of a latency to create data driven components. This would be more feasible for analytics use case in which Andes would be superior as Andes is a Amazon wide integrated data lake.|ClientX Team|No|ClientX Team|

The preferred storage solution are **Clickstream** and **Katal****Andes tables** for client side metrics alongside **Andes****External tables** for business metrics.
​
**Justification**
Clickstream and Katal Andes tables are not maintained by ClientX team, therefore reducing operational overhead. Andes External tables can be used to directly export records which can be used for feature specific business metrics and will be configured and maintained by ClientX team. This will reduce development overhead by eliminating the need for a data ingestion pipeline (Kinesis and DataCraft). Although Andes External tables are read only, which means appended rows in this table are essentially new **and** modified records from DynamoDB, which is fine because ETL jobs should only require read only permissions anyways.
​
**Is this Scalable?**
Clickstream and Katal data sets are maintained by the MIDAS and Katal team respectively thus offloading data storage management for client side metrics.
​
However, to support feature and business specific metrics, Digital Central as a platform hosts multiple DynamoDB tables that persist platform metadata such as; number of consoles, console metadata, intake metadata, conversation metadata. Metrics in these categories cannot be captured client side and will need to be exported to an Andes External table for ETL jobs to consume. Since exporting DDB records to an Andes table via external tables is a zero ETL and configuration based solution, this eliminates the need to maintain a data ingestion pipeline.
​
In conclusion, **yes** this is a scalable approach. New feature specific metrics can be exported to external tables while leveraging clickstream and Katal for client side metrics.
### 2.5.3 Clickstream vs Katal Metrics Use Cases
Both Clickstream and Katal captures client side metrics but offers different advantages based on schema.
**Clickstream [Quip doc gXvLAMdbOTYB: DC Metrics Instrumentation Design WIP]**
* User navigation path from one console to another console.
* Page to page navigation.
* Generic user activity on a console metrics.
* Conversion metrics.
**Katal [Quip doc gXvLAMdbOTYB: DC Metrics Instrumentation Design WIP]**
* Feature specific metrics.
* Platform performance metrics.
* Timer based metrics.
​
​
---
# 3. Engagement Metrics API
_Deprioritized as part of DC Metrics instrumentation. Will be covered when/if implementing DC native dashboards._
---
# 4. Work Breakdown Structure
## 4.1 Timelines
* Cross Team \(ClientX and MIDAS\) Project Timeline [Quip doc l3EgAgHx3DWM: DC Metrics Project Plan]
## 4.2 Platform Level Tasks
|Description|Type|External Team Dependent|Priority|Status|Reference(s)|SIM Link|
|---|---|---|---|---|---|---|
|Refactor metrics util to emit Katal metrics in pre prod and service name agnostic|Implementation|No|P0|Deprioritized|metrics.ts [package DigitalCentralAppCoreComponents, file src/metrics.ts]|CLIENTX-414 [SIM CLIENTX-414]|
|Create Cradle account for Digital Central to query for metrics|Configuration|No|P0|Done|​|CLIENTX-384 [SIM CLIENTX-384]|
|Configure KatalMetricsDriverConsoleLogJson driver for testing via side loading|Implementation|No|P0|Done|metrics.ts [package DigitalCentralAppCoreComponents, file src/metrics.ts], [internal link removed: katal]Katal [internal link removed: katal]|CLIENTX-414 [SIM CLIENTX-414]|
|Create a new Clickstream Feed for Digital Central|Configuration|Yes|P0|Deprioritized|​|​|
|Configure digitalCentral Site to use new Clickstream Feed|Configuration|No|P0|Deprioritized|digitalCentral Site Configs [internal link removed: monster.mons]|​|
|Create stack for Katal Monitoring API Gateway Construct|Configuration|No|P2|Deprioritized|Katal Migration [internal link removed: katal]|​|
|Create stack for Katal Monitoring Lambda Construct|Configuration|No|P2|Deprioritized|Katal Migration [internal link removed: katal]|​|
|Create metrics core component for Katal AWS driver|Configuration|No|P2|Deprioritized|Katal Migration [internal link removed: katal]|​|
|Engagement Metrics API LLD|Implementation|No|P1|To Do|​|​|
|Egagement Metrics API Implementation|Implementation|No|P1|To Do|​|​|
|Refactor DC Core Components to move Metrics Components to Core Facades|Implementation|No|P0|To Do|​|​|
|Update all packages to use Core Facade|Implementation|No|P0|To Do|​|​|
|Publish converesion metrics using chained action publisher|Implementation|No|P0|Done|​|CLIENTX-431 [SIM CLIENTX-431]|
|Replace DC feedback button with Katal HMD|Implementation|No|P0|To Do|Katal HMD [internal link removed: katal]|CLIENTX-446 [SIM CLIENTX-446]|

---
## 4.3 Feature Level Tasks
### 4.3.1 DC Intake
|Description|Type|External Team Dependent|Priority|Status|Reference(s)|SIM Link|
|---|---|---|---|---|---|---|
|Implement dwell time publish method to capture time on intake form page - F5 [Quip doc gXvLAMdbOTYB]|Implementation|No|P0|Done|Katal [internal link removed: katal]|CLIENTX-414 [SIM CLIENTX-414]|
|Configure DA Intake DynamoDB to export to Andes as an external table - BETA|Configuration|No|P0|Done|DDB External Tables [wiki: BDT / Products / ExternalTables / DynamoDB]|CLIENTX-384 [SIM CLIENTX-384]|
|Configure DA Intake DynamoDB to export to Andes as an external table - PROD|Configuration|No|P0|Done|DDB External Tables [wiki: BDT / Products / ExternalTables / DynamoDB]|CLIENTX-414 [SIM CLIENTX-414]|
|Create replica in BETA from us-west-2 to us-east-1 to support External Tables|Configuration|No|P0|Done|Global Tables [wiki: BDT / Products / ExternalTables / DynamoDB / GlobalTables]|CLIENTX-384 [SIM CLIENTX-384]|

---
### 4.3.2 DC Nav
|Description|Type|External Team Dependent|Priority|Status|Reference(s)|SIM Link|
|---|---|---|---|---|---|---|
|Implement Katal action publisher to capture click rate for headers and capabilities|Implementation|No|P0|Done|Katal [internal link removed: katal]|CLIENTX-416 [SIM CLIENTX-416]|
|Implement metric publisher for dwell time in a Nav header section|Implementation|No|P0|Done|Katal [internal link removed: katal]|CLIENTX-416 [SIM CLIENTX-416]|

---
### 4.3.3 DC Documentation
|Description|Type|External Team Dependent|Priority|Status|Reference(s)|SIM Link|
|---|---|---|---|---|---|---|
|Implement dwell time publish method to capture time on each documentation page - F15 [Quip doc gXvLAMdbOTYB]|Implementation|No|P0|Done|Katal [internal link removed: katal]|CLIENTX-415 [SIM CLIENTX-415]|
|Extend DDB schema to capture last update time to create time since last update metric|Implementation|No|P0|Done|​|N/A|
|Configure Asset Ingestion DynamoDB to export to Andes as an external table|Configuration|No|P0|Done|DDB External Tables [wiki: BDT / Products / ExternalTables / DynamoDB]|CLIENTX-384 [SIM CLIENTX-384]|
|Create replica in BETA from us-west-2 to us-east-1 to support External Tables|Configuration|No|P0|Done|Global Tables [wiki: BDT / Products / ExternalTables / DynamoDB / GlobalTables]|CLIENTX-384 [SIM CLIENTX-384]|

---
### 4.3.4 DC Search
|Description|Type|External Team Dependent|Priority|Status|Reference(s)|SIM Link|
|---|---|---|---|---|---|---|
|TBD|Implementation|No|P0|To Do|Katal [internal link removed: katal]|CLIENTX-418 [SIM CLIENTX-418]|

---
### 4.3.5 Parker \(Chatbot\)
|Description|Type|External Team Dependent|Priority|Status|Reference(s)|SIM Link|
|---|---|---|---|---|---|---|
|Implement message counter per mons session - F36 [Quip doc gXvLAMdbOTYB]|Implementation|No|P0|Done|Katal [internal link removed: katal]|CLIENTX-417 [SIM CLIENTX-417]|
|Implement likes counter per mons session - F37 [Quip doc gXvLAMdbOTYB]|Implementation|No|P0|Done|Katal [internal link removed: katal]|CLIENTX-417 [SIM CLIENTX-417]|
|Implement dislikes counter per mons session - F38 [Quip doc gXvLAMdbOTYB]|Implementation|No|P0|Done|Katal [internal link removed: katal]|CLIENTX-417 [SIM CLIENTX-417]|
|Extend message stream metadata to capture prompt to category mapping counter|Implementation|No|P0|Done|Katal [internal link removed: katal]|CLIENTX-417 [SIM CLIENTX-417]|
|Publish Parker interations via CSM|Implementation|No|P0|Done|Katal [internal link removed: katal]|​|
|Add flag to response metadata for capture if chunks are relevant|Implementation|No|P0|To Do|​|CLIENTX-417 [SIM CLIENTX-417]|
|Configure Conversations DynamoDB to export to Andes as an external table|Configuration|No|P0|Done|External Tables [wiki: BDT / Products / ExternalTables / Overview]|CLIENTX-384 [SIM CLIENTX-384]|
|Create replica in BETA from us-west-2 to us-east-1 to support External Tables|Configuration|No|P0|Done|Global Tables [wiki: BDT / Products / ExternalTables / DynamoDB / GlobalTables]|CLIENTX-384 [SIM CLIENTX-384]|

---
# 5. Appendix
## 5.1 Reference Links
* Katal Metrics Schema Dcoumentation [internal link removed: katal]
* Mons Metrics Wiki [wiki: Mons / Onboarding / User_Guide / Metrics]
* Digital Central Spectrometer Dashboards [internal link removed: spectrometer.corp]
* Digital Central Metrics BRD [Quip doc kZcMAM748m39: DC Metrics]
* CSM Library User Docs [wiki: ClientSideMetrics / UserDocs]
* FieldSense home page [internal link removed: central.fieldsense.whs]
* Clickstream Core Datasets [wiki: Clickstream / Data / ClickstreamCoreDatasets]
* Creating an Andes External Table for DynamoDB [wiki: BDT / Products / ExternalTables / DynamoDB / Creation]
​
## 5.2 Katal Metrics Data
### 5.2.1 Sample Katal Metrics Publish Event
_This sample below was taken from the console logs of Digital Central’s beta website via side loading POC code._

```
{  
    "site": "digitalCentral-beta", // <-- Defined in application code  
    "serviceName": "LaunchAcceleration", // <-- Defined in application code  
    "actionId": "a205c570-4f73-4681-9068-7288afc8477b", // <-- Auto generated  
    "methodName": "GetLaunchDocuments",  
    "type": "Timer", // <-- Can be String, Timer, or Counter  
    "metricKey": "Latency",  
    "value": 140,  
    "isMonitor": true // <-- True sends metric to PMET (only in prod), should be false for feature specific metrics  
}
```
​
## 5.3 Click Stream Data
### 5.3.1 Sample Click Interaction Event
_This sample below was taken from the console logs of Digital Central’s beta website after enabling CDS Feed._
* **attribution **- This field can be used to identify the specific component an interaction occurred on.
* **entities.session** - This is mapped from a mons session which will be the same as the header,****_debug_amz-mons-session.

```
{  
    "events": [  
        {  
            "data": {  
                "schemaId": "csa.ContentInteraction.2",  
                "interaction": "click",  
                "interactionData": {  
                    "interactionX": "124",  
                    "interactionY": "1241",  
                    "parentChain": "HTML/BODY/DIV/DIV/DIV/DIV/MAIN/DIV/DIV/BUTTON/DIV"  
                },  
                "messageId": "3huy7q-r14vwo-lv81fq-557vy2",  
                "attribution": "//*[@id='create-project-button']/DIV",  
                "timestamp": "2025-08-13T22:50:36.798Z",  
                "application": "Other:[Digital Central beta page /]",  
                "obfuscatedMarketplaceId": "ATVPDKIKX0DER",  
                "lob": "-2",  
                "producerId": "csa",  
                "entities": {  
                    "page": {  
                        "id": "a7e9r6-26nrgs-nc7rir-a41d76",  
                        "requestId": "8D6AC7F7BA694ECB8C12",  
                        "pageType": "LaunchAcceleration",  
                        "subPageType": "LaunchAccelerationFrontendConfig"  
                    },  
                    "session": {  
                        "id": "131-5058835-8042505"  
                    }  
                }  
            }  
        }  
    ]  
}
```
​
## 5.4 Digital Central Metrics Data Provider
**Name** - DigitalCentralMetrics [internal link removed: datacentral]
**ProviderID** - `da494cdf-1ec2-4a2b-a8cc-0d1d7ac6e7d6`
​
## 5.5 CSAT/NPS Formula
### **CSAT**
[image: Screenshot 2025-10-27 at 4.06.55 PM.png]**CSAT Formula = \(Number of 4 & 5 responses/Total number of responses\) X 100**
​
​
### **NPS**
[image: Screenshot 2025-10-27 at 4.07.07 PM.png]Promoters: Number of 9 & 10 responses
Detractors: Number of 0 to 6 responses
​
**NPS Formula = % of Promoters - % of Detractors**


## Comments

### Comment Thread 1 {#comment-1}

> DC Notifications metrics

Prashant Brahme: Why would this be any different? Shouldn't your solution ensure we do not need any DC notification metrics component?

Daniel Saw: DC Notification metrics can be captured with the current solution but just mentioning this here so that we know the actual metrics won't be part of the deliverables mentioned here.

### Comment Thread 2 {#comment-2}

> Metrics data ETL

Prashant Brahme: nit: Maybe reference the diag below

Daniel Saw: will update

### Comment Thread 3 {#comment-3}

> 1.7 In Scope Feature Level Metrics

Rainy Jain: Thanks for putting the detailed list. I would like to see the classification for features in how terms of technical requirements. If I am a tenant and I want to emit metrics what is the granularity DC can support, how easy it is to enable metrics for feature. All the metrics can be classified either into clickstream, csat, time based metrics etc, We should really build a capability to define and create a metric and customizable dashboards to view. The mental model here should be to enable categories of metrics for ANY DC feature/console and NOT solving specific use cases provided by product. For the starters, we can take this route but I would like to see this evolve as a self serviceable capability and we should not be doing metrics as a project for each component we develop on DC going forward.

Daniel Saw: No problem! I can put together a 1 pager for clients with examples. 

Clickstream is captured through enabling a configuration. But clickstream does not capture metrics in a string/counter/timer model which Katal metrics can be used for. 

Essentially clickstream is out of the box vs Katal is implementation based. 

I can see wrappers built on top of Katal metrics library to standardize capturing metrics with the benefit of reusing the same underlying infra (Andes for example). 

Or extending DC App Layout component to provide listeners out of the box that utilizes Katal metrics methods. (Page view timers for example).

Customizable dashboards will have a hard dependency on the metrics API (not covered yet in this doc but in scope and will have a LLD). Requirement for now is to have QuickSight dashboards.

### Comment Thread 4 {#comment-4}

> 

Sachin Kariyattin: Could you explain this flow? Is this all the DC apps metadata?

I see the use case here https://quip.com/gXvLAMdbOTYB#temp:s:temp:C:TAKa56fd9a8d26e447db5d64b254;temp:C:TAK09213582fb9e48f7a09c7f1ee

So this will be a manual import?

Daniel Saw: Yes this requires first time manual setup. 

This flow is for data that is captured server side or a data point that is not reliable to be captured client side.

An example would be DA intake. Although we can capture the submit button click, if the intake requests actually exists or not is most reliable at the DDB layer. 

Metrics that fall in this category will go through this flow.

Prashant Brahme: What do you mean by Data Team here?

Daniel Saw: Meant to say that infra here is not owned by us, rather we use it / onboard to it through either mons site config or using Katal library

### Comment Thread 5 {#comment-5}

> currently peaks 35 active sessions a day

Rainy Jain: This will drastically change as we onboard more apps on DC or migrate core apps like DPMC on DC.

You can use DC onboarding Console data to identify max TPS of DA consoles. Ideally we should be ready to support the max TPS console if they migrate on DC

Daniel Saw: Sure will take a look

Rainy Jain: Can ignore as this is already calculated below and max monthly active users for DA apps are 10k

### Comment Thread 6 {#comment-6}

> Each metrics to publish is an API call to unagi

Sachin Kariyattin: FMI: Are these metrics flushed periodically or per API call?

Daniel Saw: Periodically at a config not set by us I believe. Although it is possible to create our own driver (JS client) side to simulate the same with custom logic on how to handle bursts

### Comment Thread 7 {#comment-7}

> Current estimations suggests87,500 daily sessions would be needed to breech the 50 TPS threshold

Rainy Jain: We should be good based on these numbers.
👍 1

### Comment Thread 8 {#comment-8}

> Upon encountering 50+ TPS

Sachin Kariyattin: Is there a way to track this? How do we know that the metrics are getting flushed successfully? How do we know the need for scaling?

Daniel Saw: This is a good callout. Will need to create alarms and aggregate traffic into a TPS formula. All this data is available already, so it will just be configuring it into a formula for monitoring

Prashant Brahme: So the switch would be based on an alarm getting triggered?

Daniel Saw: Yes, most likely an "approaching theshold" alarm. Would not be a direct switch but as a start, newly onboarded apps that bring higher TPS will use AWS driver than Sushi driver

We could start with AWS driver, but I am leaning towards Sushi driver for now since expected TPS will not be higher than 50 for quite a while

### Comment Thread 9 {#comment-9}

> 2.5.2 Data Storage

Rainy Jain: Categorization of metrics can help here, not all types of metrics will have same visualizations, storage and processing mechanisms. Neither we need to solve for all but as a platform owners we should have a guidance of WHAT and HOW we support.


### Other Comments

> Thread 1

Rainy Jain: Is this available at Mons app level or is it only scoped to DC

Daniel Saw: This is available at the mons app level so we can capture across all native applications

Soujanya Subbaiah: https://quip.com/QMT9EAnM36N Do you have the methodname/metrickey for this?

---

> Thread 2

Rainy Jain: Mons site/Mons app?

Daniel Saw: Will be for Mons site

At the digitalCentral mons site level

---

> Thread 3

Rainy Jain: We have feedback at multiple components in DC like Parker, Search, Documentation website. What is the scope here

Daniel Saw: At platform level, this metric is for the SIM button you see at the nav bar

Rainy Jain: I would like to centralize all of DC core component feedback but we can discuss it in any broader DC discussion.

---

> Thread 4

Rainy Jain: Lets also add a column of available by default (already part of data store) or require additional effort to compute and persist.

Daniel Saw: Sure will add

---

> Thread 5

Rainy Jain: For feature level metrics can we have a design or guidance in place, this metric would be something coming out of the box as DC offering for all features DC tenants opt to. Lets make sure the mental model is articulated and communicated to tenants.

Soujanya Subbaiah: https://quip.com/QMT9EAnM36N is Katal still reliable for this metric? we're using dc_intake_request_prod for Number of Intakes created.

Daniel Saw: Yea we should still use the katal metric for this as this is captured client side. 

Time spent to create intake is captured from how long the user stays on the form in the browser

In the dashboard, this probably means average time to complete form

---

> Thread 6

Rainy Jain: Can you give an example please.

Daniel Saw: Ill check with product

---

> Thread 7

Rainy Jain: Also interested in how much time it will take to enable such metrics for any feature and the feasibility.

Soujanya Subbaiah: https://quip.com/fGZ9EAMFFkX Could you help define this metric? Spent less than x secs on page? Also what should we consider for this metric- navigation category, capability or both? Eg: Category- Finance Automation, Capability- DPMC. I believe we should consider Users who abandon after they arrive at the Console page, through Navigation ,ie, just the Nav capability.

Update from sync with Hesham: 

This metric will track users that opened the Navigation bar but did not click on the menu items. Dan to instrument "open Nav Bar" action. 

Add a Comment

Daniel Saw: metricKey is userAction

value will be `DcMenuNavigationAbandoned`
👍 1

---

> Thread 8

Rainy Jain: Documents are not split sections other than headings. Please clarify this requirement with product looks like P1

Daniel Saw: Sure will check during product office hours

---

> Thread 9

Sachin Kariyattin: We also have a requirement to track the exact url for CTR

"Search result click-through rates (CTR) should be tracked - track how many times a URL was clicked on Search Results"

I think these should be treated as P1. I will discuss with product.

Daniel Saw: noted

---

> Thread 10

Daniel Saw: updated

---

> Thread 11

Prashant Brahme: Why Maxis?

Is this user feedback going to be SIM based?

Daniel Saw: Yes

Will push back if this is really required

---

> Thread 12

Sachin Kariyattin: Can you explain the rationale for including DynamoDB in this comparison when it seems to be a source system rather than a metrics querying solution?
👍 1

Daniel Saw: Previously for application specific metrics, they are persisted in DynamoDB. The idea here was that the DynamoDB is a data source for a DataCraft + EDX pipeline to some ETL job for creating metrics. 

However, External Tables was released recently to solve this thus reducing development overhead in creating/maintaining pipelines.

---

> Thread 13

Rainy Jain: Have we analyzed the cost of infrastructure. I believe this can be federated as well?

Daniel Saw: I havn't explored too much into Cloudwatch as a data sink since analytics ETL jobs will be owned by MIDAS team with Andes as the data sink. But I can take a look.

---

> Thread 14

Rainy Jain: A bit tricky to understand but how is this different from Katal monitoring lambda

Daniel Saw: I'll update the description. The lambda determines where to persist the metrics. CloudWatch is just a data sink

---

> Thread 15

Rainy Jain: What is our decision here are we using all or is there a short/long term staretgy

---

> Thread 16

Rainy Jain: What are the chosen tech decisions for current scope and immediate future scope

---

> Thread 17

Sachin Kariyattin: Failed search rate vs Search failure rate? Duplicates?

Daniel Saw: One is for no search results (technically not a failure, so will update description) and the other is a client side failure

---

> Thread 18

Daniel Saw: Amplify fallback (tool use) P1? will check with product

---

> Thread 19

Daniel Saw: Check with product the reason why we need this

---

> Thread 20

Daniel Saw: Count of all records

---

> Thread 21

Soujanya Subbaiah: https://quip.com/QMT9EAnM36N Do we need clickstream datasets P14-16? Seems like we can get them from DC datasets- Katal or the external Andes datasets that you're creating.

Daniel Saw: No clickstream needed for P14-16, will update the document. Will create a session activity tracker which acts as an enhanced clickstream specific for business logic instead of raw clickstream data.

Soujanya Subbaiah: Thanks Dan. Same for F4, F10-12, F16 in table below.

Logic: 

route= **/applications/**

and

If any of the prior sequence numbers have route=/

---

> Thread 22

Soujanya Subbaiah: https://quip.com/QMT9EAnM36N do you have the methodname/metrickey for P13-18 ?

Daniel Saw: I am currently using 'UserSession', but as its in impl phase right now, it hasn't actually been published yet
👍 1

Soujanya Subbaiah: Could you also add previous_route as a column?

Logic: route=/features/launch/subscriptions/create/onboarding-starter-guide 

and 

userAction value is launchStarted 

and

If any of the prior sequence numbers have route=/

---

> Thread 23

Soujanya Subbaiah: Console is Every capability under [Digital Central prod page /onboard]

path= **application/** is a console

---

> Thread 24

Soujanya Subbaiah: sawdan will publish useralias in all Katal datasets

---

> Thread 25

Soujanya Subbaiah: DynamoDB external tables might be a better source instead of Katal since there are duplicates. Dan will confirm when data is instrumented. 

For Number of Intakes Created and F5.

https://quip.com/QMT9EAnM36N could you confirm if this has been instrumented in DDB external tables? I was able to derive it from Katal, so let me know if there's a preferred dataset for this metric. I'm unable to check for duplicates since userAlias isn't instrumented yet.

Daniel Saw: Yea, lets use the DDB external table for this - [internal link removed: datacentral]
👍 1

---

> Thread 26

Soujanya Subbaiah: Most likely P1 since it's in active development.

---

> Thread 27

Daniel Saw: Routes starting with /applications, i.e.

applications/Subs-Hub
👍 1

---

> Thread 28

Soujanya Subbaiah: https://quip.com/QMT9EAnM36N This should be from DDB external tables, correct?

Daniel Saw: This will be from User session activity clickstream.
👍 1

I'll update this
👍 1

---

> Thread 29

Soujanya Subbaiah: is this in Prod? i'm currently only seeing userAction navigatedToPage

Daniel Saw: I'll see if I can create a test launch in prod. Currently there is no one actively creating a launch so there is expected to be no data

Soujanya Subbaiah: got it, thanks. Yes, that would be great if you could create a test launch.

---

> Thread 30

Daniel Saw: Routes starting with /docs

---

> Thread 31

Soujanya Subbaiah: Logic: 

route= **/docs/**

and

If any of the prior sequence numbers have route=/

---

> Thread 32

Soujanya Subbaiah: Making this P1 since Parker internal code needs to be changed and we're launching Parker on 9/30

---

> Thread 33

Soujanya Subbaiah: https://quip.com/fGZ9EAMFFkXNeed clarification on "destination". Are there any particular set of Useractions or route we want to track?

Destination is any route/path that user has spent at least 50 seconds on. Dan will add dwellTime data to Katal datasets.

Daniel Saw: Added pageDwellTimeInMs in TIMER dataset to determine if route is a destination

---

> Thread 34

Soujanya Subbaiah: https://quip.com/fGZ9EAMFFkXNeed clarification on "destination". Are there any particular set of Useractions or route we want to track?

Destination is any route/path that user has spent at least 50 seconds on. Dan will add dwellTime data to Katal datasets.

Daniel Saw: Added pageDwellTimeInMs in TIMER dataset to determine if route is a destination

---

> Thread 35

Daniel Saw: Will be handled as part of Q4 CSAT item

## Links found

| Kind | ID or name |
|---|---|
| CR | CR-231479574 |
| CR | CR-227980648 |
| Quip doc | QMT9EAnM36N |
| Quip doc | MTC9EAb0Kdt |
| Quip doc | TVM9EAR4Myz |
| Quip doc | kZcMAM748m39 |
| Quip doc | CaI9EASMqYR |
| Quip doc | MWe9EAuVE7W |
| Quip doc | FVT9EAVsIzn |
| Quip doc | KMd9EAYFiL0 |
| Quip doc | l3EgAgHx3DWM |
| Package | KatalMetricsMons |
| Package | DigitalCentralAppCoreComponents |
| Wiki page | Mons/ |
| Wiki page | Mons/Onboarding/User_Guide/Metrics/ |
| Wiki page | Clickstream/Data/ClickstreamCoreDatasets/ |
| Wiki page | BDT/Products/ExternalTables/DynamoDB/ |
| Wiki page | BDT/Products/ExternalTables/DynamoDB/GlobalTables |
| Wiki page | BDT/Products/ExternalTables/Overview/ |
| Wiki page | ClientSideMetrics/UserDocs |
| Wiki page | BDT/Products/ExternalTables/DynamoDB/Creation/ |
| SIM | CLIENTX-414 |
| SIM | CLIENTX-384 |
| SIM | CLIENTX-431 |
| SIM | CLIENTX-446 |
| SIM | CLIENTX-416 |
| SIM | CLIENTX-415 |
| SIM | CLIENTX-418 |
| SIM | CLIENTX-417 |
