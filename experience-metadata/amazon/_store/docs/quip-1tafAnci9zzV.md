# Launch Acceleration Tech Architecture

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 1tafAnci9zzV |
| Project | RAGAS gate (linked) |
| Words | 6149 |
| Depth | 1 |
| Found from | VYrkAOBc8Lg3 |

## Outline

- 1. Executive Summary
- 2.[💬](#comment-3) Introduction
  - 2.1 Purpose
  - 2.2 Vision
  - [💬](#comment-4)2.3 Goals to deliver in 2024
  - [💬](#comment-5)2.4 Scope
  - 2.5 Problem Statement
  - 2.6 Glossary
  - 2.7 Impact
- 3. Proposal
  - 3.1 Guided Experience and Access Control
  - [💬](#comment-9)3.2 Compliance Assessment & Approval Engine
  - 3.3 Task Orchestration for Seamless Operations
- 4. System Architecture
  - 4.1 Overview
  - 4.2 Component Diagram
  - 4.3 Architecture Diagram
  - [💬](#comment-14)4.4 Launch Accelerator Console (UI)
  - 4.5 Data Management Layer
  - [💬](#comment-20)4.6 Task Orchestration
- Appendix A: References to Related Documentation
  - Launch Acceleration Console:
  - Data Management:
  - Task Orchestration:
- Appendix B: Launch Acceleration Console Tech Stack
- Appendix C: Task Dependency for Standalone Web Subscriptions
- Appendix D: Task Node Interface & Sample Implementation
- Appendix E: Task Invocation Strategy
- Appendix F: LA Console Launch Stages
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
## **1. Executive Summary**
​
The Launch Acceleration (LA) application aims to simplify the complex and time-consuming launch processes for Digital Acceleration (DA) clients. This document outlines the system architecture, focusing on the LA Console (UI), Data Management, and Task Orchestration. Key goals include automating product lifecycle management workflows, measuring SLAs, and [💬](#comment-1)extending launch coverage. The LA application aims to enhance the launch experience, providing a[💬](#comment-2) guided, automated, and transparent process for clients.
​
## **2.[💬](#comment-3) Introduction**
### 2.1 Purpose
This document provides an overview of the system architecture for the LA application within the Digital Central platform, detailing the architectural components and their interactions.
​
### 2.2 Vision
Launch Acceleration team’s north star vision is to deliver a world-class experience that enables digital client product managers to launch digital products (e.g., a la carte (ALC), Subscriptions, Bundles) to any channel (e.g., Amazon website, in-app purchase) and anywhere in the world (e.g., US, EU6), in under one week, without requiring SDE effort from clients nor Digital Acceleration (DA).
​
### [💬](#comment-4)2.3 Goals to deliver in 2024
* Deliver a launch acceleration workflow for In App Purchase (IAP) Subscriptions that automates onboarding from the creation of business and accounting requirements documents to user acceptance testing. Link: [Kingpin goal 763037]
* Demonstrate the 4-month SLA for supported subscription capabilities in supported marketplaces for 75% of launches in 2024 where the BRD is finalized after 9/30/2023. Link: [Kingpin goal 812715]
* Extend Paved Road Subscription Launch Coverage through Console to include BRD Generation, ARD Generation, and Tax Assessment. Link: [Kingpin goal 812756]
​
### [💬](#comment-5)2.4 Scope
The scope of this document encompasses a detailed examination of the LA application's system architecture, with a specific focus on the frontend and backend components that are crucial to achieving the goals set for 2024. It provides an analysis of the architectural decisions made during the development process and explores the interactions between the various components within the system.
​
### 2.5 Problem Statement
#### Product perspective:
Digital Acceleration (DA) clients currently face significant challenges in launching and growing their digital products across the full e-commerce lifecycle. The existing processes are complex, time-consuming, and lack transparency, leading to delays and sub optimal execution. Clients need to engage with multiple teams (20+ teams) across the organization to understand requirements and navigate technical complexities. Critical tasks related to compliance, non-DA onboarding, prerequisite setup, and User Acceptance Testing (UAT) for subscription launches are inadequately captured, resulting in a lack of insights and an inability to track timelines accurately. Consequently, significant time and effort are invested in addressing client requests, requiring coordination across multiple teams. As the true launch lifecycle journey is concealed, it makes it difficult to identify long pole tasks and bottlenecks in the process. This approach suffers from gaps, including undefined task ownership, lack of Service Level Agreement (SLA) information, and insufficient tracking mechanisms, which contribute to the challenges faced by clients and hinder the overall launch experience.
​
#### Tech perspective:
[💬](#comment-6)Our existing backend solution exhibits tight integration between the data management layer and orchestration, with boundaries that are loosely defined. The current data stores lack the capability to track task ownership, SLAs, and execution duration, which are essential parameters for enforcing SLAs and conducting analytics related to launch calendar time measurement.
​
### 2.6 Glossary
* **DA** - Digital Acceleration
* **LA** - Launch Acceleration
* **IAP** - In-App Purchase
* **BRD **- Business Requirements Document
* **ARD** - Accounting Requirements Document
* **UAT** - User Acceptance Testing
* **Task Node** - Represents a task as a vertex in the graph
* **SLA** - Service Level Agreement
* **BUC** - Generic term used to specify business details such as enabling Auto Renew or enabling Free Trial for 7 days.
* **BST:** Business support teams are non-tech teams within Tax, Finance, Legal, Accounting and Payments who provide guidance and support to Amazon businesses during a launch.
​
### 2.7 Impact
The LA application, being developed as part of the Digital Central platform, aims to enhance the launch experience for DA clients by providing a guided workflow and automating key steps such as BRD creation, ARD generation, system onboarding and UAT. The application will in[💬](#comment-7)itially support In-App Purchase (IAP) subscriptions starting 9/30/2024 and later extend to web subscriptions starting 10/30/2024.
​
Key objectives and benefits of the LA application includes:
* Streamlining the onboarding experience by covering compliance, system onboarding, and testing processes, allowing clients to focus on their unique business aspects.
* Automating launch metrics to measure the achievement of the 4-month SLA, enabling continuous improvements and reducing the cost of manual measurements, report generation, and status production.
* Orchestrating and measuring the time taken for each task, evaluating individual task SLAs, and providing real-time visibility into the launch progress for data-driven decision-making and continuous optimization.
* Serving as a centralized platform for clients to start their business onboarding journey, guiding them through standard and non-standard nuances, allowing informed decisions about the cost of feature selections, and providing a single place for managing the entire onboarding process.
​
## 3. Proposal
### 3.1 Guided Experience and Access Control
#### Problem: 
Clients lack guidance and visibility in navigating compliance tasks and understand DA feature offerings. Additionally, access control mechanisms are needed to ensure data security and privacy.
#### [💬](#comment-8)Solution: 
The LA console provides a step-by-step workflow for clients to navigate through the launch process, ensuring a smooth and streamlined experience. LA Console provides a guided experience on the UI for:
* Feature Discovery & BRD Creation: Clients will discover all the features offered by DA (standard and custom) and will select from that feature list what is required for launch and configure these features. This will auto-generate the launch BRD.
* Informed Tax Compliance decisions: LA will guide clients to make informed compliance tax decisions (such as SOR, Product Tax Classification) that are then reviewed and approved by business support teams in Tax.
* ARD Generation: LA will own the data store for the Business Use Case (BUC) to Accounting Use Case (AUC) mapping and will integrate with ReGen to generate the actual ARD/JEM documents to be uploaded onto the LA Doc Store.
* Audit Hub: A hub to keep track of all launch documents and other artifacts with version control. Business support teams can upload documents such as TRD/ARD/JEM and businesses can download the latest versions for their reference.
* Automated UAT: LA will auto-generate the test plan based on the mapping of the business use cases to the test cases. LA will integrate with Eywa to automate the execution of UAT and inform teams/clients with test reports.
* Access control: Role-based access control which ensures data confidentiality and integrity for clients, business support teams, and administrators.
* Client-specific Views: Offer tailored views for clients and business support teams, streamlining collaboration and communication.
More details:
* Launch Acceleration Eywa Integration [Quip doc QXn2ACtBPS3a]
* Document Hub HLD Design [Quip doc bmYlAMmHdauR]
* Launch Acceleration - Automated Accounting Launch System HLD \(ReGen Integration\) [Quip doc M0WkABm9DdYP]
​
### [💬](#comment-9)3.2 Compliance Assessment & Approval Engine
#### Problem: 
The current compliance assessment process is cumbersome and lacks visibility, accountability, and efficiency. Business support teams (Tax/Accounting/Legal) spend significant time on undifferentiated work for each launch, while product lines struggle with understanding and meeting compliance requirements. Also, dependencies on business support teams for approvals introduce bottlenecks and delays in the launch process. Product lines require a flexible and efficient mechanism to manage approval dependencies and streamline decision-making.
#### Solution:
We propose the implementation of a Compliance Assessment Framework and Approval Engine Component within LA to streamline and accelerate compliance assessment for new product launches. This framework consists of these key components:
* Business Compliance Definition Registry: Business support teams can describe compliance requirements as a set of decisions needed to establish compliance. This registry provides visibility into compliance steps for product lines and facilitates standardization across launches.
* Compliance Store: All compliance decisions are stored in a centralized compliance store, ensuring consistency and accessibility for stakeholders. This store serves as a repository for compliance documentation and historical records.
* LA Console Integration: The LA Console provides a unified interface for product lines to navigate compliance requirements, submit compliance inputs, and track compliance workflow status. This integration enhances visibility and collaboration between product lines and business support teams.
* Approval Engine: A wrapper service to create and manage the approvals life cycle in the launch orchestrator. BSTs can define approval requirements and dependencies in the Business Compliance Definition Registry and the engine refers to the registry.
* Launch Orchestrator Integration: The Approval Engine seamlessly integrates with the Launch Orchestrator to orchestrate approval type tasks within the launch process. Task executions are audited and tracked, ensuring transparency and accountability in approval actions.
* Amazon Approvals Integration: Leveraging the Amazon Approvals tool, the Approval Engine enables robust approval management with support for auditing, group-based approvals, and external team engagement. This integration enhances the scalability and flexibility of approval workflows.
More details here:
* Framework for achieving business compliance at launch [Quip doc XBRYAJlKKqZX]
* Standalone Approvals task for Launch Orchestrator LLD [Quip doc tzS6A2FardeZ]
​
### 3.3 Task Orchestration for Seamless Operations
#### Problem: 
Manual execution of launch tasks using the User Guide [wiki: Device_subscriptions_and_bundles / Subs_Onboarding_Guide / overview] and lack of task ownership leads to confusion and inefficiencies in the launch process.
#### Solution: 
LA implements a Task Orchestration component that orchestrates all types of operations, including user interactions, system onboarding requests to DA/non-DA services, approval requests, SIM and email notifications. Key features include:
* Graph-based Task Representation: Tasks are represented as nodes in a directed acyclic graph (DAG), allowing for flexible task dependencies and execution sequences.
* Automated Execution: Execution of tasks based on their dependencies and preconditions, ensuring seamless workflow execution and minimizing manual intervention.
* Task Ownership: Each task is assigned a task owner, enabling clear accountability and ownership. Tasks can be owned by clients (i.e businesses) themselves as well as services. For eg: Creating GLs, merchants are client owned tasks while configuring DiCE system is a service owned task.
* SLA Enforcement: SLA Tracker will track progress on pre-defined SLAs for all actions (clients or automated or manual intakes), and will send notifications/reminders to task owners, ensuring overall launch SLAs are met.
* Measurement and Analytics: Pre-processors and post-processors for each task capture task timestamps and performance metrics, facilitating analysis and optimization of launch timelines.
* Orca DAG integration: Leveraging Orca’s brand new product DAG in PDL [internal link removed: console.harmony] will help us model complex business processes that have a set of tasks to be completed, especially when independent nodes can be executed concurrently.
More details here:
* Launch Workflow Orchestration Framework HLD [Quip doc XVUaA1gibdMq]
* [\[Launch Acceleration\] Launch Task Invocation Strategy][18]
* Launch Orchestrator LLD - Task Types [Quip doc cY88Akqd5x2p], Launch Orchestrator LLD - Data Schemas [Quip doc 3HwnA0y5rvSb]
* Launch Acceleration - Reporting [Quip doc lIrTAY0zEUM6]
​
## 4. System Architecture
### 4.1 Overview
The LA application follows a micro-services based architecture. The application is divided into three main components: LA Console (UI), Data Management Layer, and Task Orchestration Layer.
​
[image: LA_Arch_High_Level.drawio (4).png]​
On a high level, clients will interact with the LA console to configure their business use cases, provide product inputs and track their launch progress. The Data Management Layer exposes a collection of API to the Console that help with persisting this information in the data stores as well as [💬](#comment-10)management of artifacts (BRDs, ARDs, TRDs, JEMs). The Task Orchestration Layer is invoked via change management events and is responsible for managing task dependencies and executing tasks using these dependencies as well as enforcing SLAs.
​
Decoupling data management and orchestration provides several benefits:
* Modularity: It allows each component to focus on its specific responsibilities and evolve independently.
* Scalability: The components can scale horizontally based on their individual requirements.
* [💬](#comment-11)Maintainability: Changes in one component do not directly impact the other, making the system easier to maintain and update.
* Reusability: The decoupled components can be reused across different use cases and product types.
​
### 4.2 Component Diagram
​
[image: LA_Arch_Components.png]​
​
​
The diagram above provides an interpretation of the three components we described and how they interact with each other.
To look a little more deeper into the components to understand the low level architectural details for each please check the next section.
​
### 4.3 Architecture Diagram
​
​
[image: LA_Arch_LowLevel (1).png]​
### [💬](#comment-14)4.4 Launch Accelerator Console (UI)
​
#### **4.4.1 Overview**
The LA Console is the user interface component of the Launch Acceleration application. It provides a guided experience for clients to launch their digital products, simplifies the BRD creation process, and aims to seamlessly integrate with the Digital Central Platform. The console serves as the central hub for clients to navigate through the onboarding journey, access relevant information, and manage their launch progress.
​
#### 4.4.2 Frontend Technologies
The LA Console will be built using the following frontend technologies:
* React: A JavaScript library for building user interfaces.
* Katal: A framework for creating and deploying React applications, initially created for Seller Central applications.
* Mons: An internal UI federation framework that allows the integration of the LA Console with the Digital Central platform.
* Meridian: The UI rendering framework used by the LA Console to render UI components.
​
For more details around why these technologies have been chosen please read through this framework comparison doc - Digital Central and DAIS: Framework Analysis [Quip doc 00UGAPIaaEmw]
​
#### 4.4.3 Integration with Digital Central
The LA Console will be integrated with the Digital Central platform using the Mons framework for UI federation. Mons enables the creation of a multi-tenant application within the Digital Central site, where each tenant application, including the LA Console, is mapped to a different route.
​
The Digital Central site will be configured using Monster, a self-service GUI provided by Mons. The LA Console is set up as a federated application within Digital Central, with its [💬](#comment-15)own domain and routes.
​
​
Please find UX mocks for LA Console [here](https://www.figma.com/file/r3hWYNite1MAXnCzsl0GAZ/Launch-Acceleration-UX?type=design&node-id=1600-23031&mode=design&t=bySabHd2eNSDMvhX-0)
Please find more details for LA Console Tech Stack here - Appendix C: Launch Acceleration Console Tech Stack [Quip doc 1tafAnci9zzV]
​
### 4.5 Data Management Layer
#### 4.5.1 Overview
The Data Management component is responsible for handling data storage, retrieval, and exposure of APIs to support the LA Console and Task Orchestration. It acts as a centralized repository for storing client inputs, business setup data, and [💬](#comment-16)generated artifacts. In addition to that it also stores data around business use cases (BUCs) as well as their mapping with accounting use cases (AUCs)
​
#### 4.5.2 APIs and Endpoints
The Data Management component exposes the following APIs and endpoints for the Console to use:
* Create/Update/Submit Events: APIs to support frontend interactions, allowing clients to create, update, and submit data through the LA Console.
* Retrieve Client Inputs: APIs to retrieve client inputs stored in the DynamoDB tables.
* Upload/ Download/ Retrieve Artifacts: APIs to retrieve generated artifacts, such as ARD and JEM files, from the DynamoDB tables or S3 buckets. Apart from this also facilitate upload and download of artifacts using the LA Console.
* Admin APIs: APIs for administrative tasks, such as managing business use cases, BUC-AUC mappings, and other such configurations. These would largely be [💬](#comment-17)accessible only to business support teams (FBI) and LA product manager.
​
#### 4.5.3 Data Models
The Data Management component utilizes DynamoDB tables to store various data entities. The key [💬](#comment-18)data models include:
* Client Launch Input: Stores the client inputs captured during the launch process, such as product details, requirements, and system onboarding configurations.
* Launch Artifacts: Stores the generated artifacts, such as ARD and JEM files, along with their metadata.
* Business use case to Accounting use case mapping: Stores mapping between unique BUC-IDs with unique AUC-IDs. This is a one to many mapping and helps with generation of accounting requirements artifacts.
* Product type to Business use case mapping: Stores mapping between a given product type and the list of business use cases it supports. This would help determine which business use cases to surface on the Console for a given product/acquisition channel combination.
#### 4.5.4 Data Flow and Interactions
The Data Management component interacts with the LA Console and Task Orchestration components in the following ways:
* Frontend Interactions: When clients interact with the LA Console, such as creating or updating data, the frontend sends requests to the Data Management APIs to store or retrieve the relevant data.
* Task Orchestration: The Task Orchestration component retrieves client inputs, business setup data, compliance data, system onboarding configuration, and artifacts from the Data Management component during the execution of launch tasks.
* Data Updates: As launch tasks progress and generate new data or artifacts, [💬](#comment-19)the Task Orchestration component updates the respective DynamoDB tables through the Data Management APIs.
​
### [💬](#comment-20)4.6 Task Orchestration
#### 4.6.1 Overview
The Task Orchestration component is responsible for managing and executing the launch tasks based on their dependencies and pre-conditions. It utilizes a graph-based approach, treating each task as a node in the graph and orchestrating their execution using the Task Manager. The Task Orchestration component also includes mechanisms for measuring task durations, evaluating SLAs, notifying violations, sending approaching SLA notifications and providing real-time visibility into the launch progress.
​
#### 4.6.2 Task Graph and Dependencies
The launch tasks are represented as nodes. Each node represents a specific task, and the edges between nodes represent the dependencies between tasks.
​
Key aspects of the task graph include:
* Task Definition: Each task is registered, which contains the task metadata, such as task ID, description, SLA, execution logic, and ownership. The task definitions serve as the source of truth for the tasks and are [💬](#comment-21)maintained in the codebase.
* Task Dependencies: The dependencies between tasks are defined using the `@Dependency` annotation in the Task Node classes. It specifies the tasks that need to be completed before the current task can be executed.
* Graph Creation: The task graph is created dynamically based on the Task Node classes and their dependencies. The graph is constructed by analyzing the dependencies defined in the code.
* Graph Traversal: The Task Manager traverses the task graph to determine the order of task execution. It uses algorithms such as topological sorting to ensure that tasks are executed in the correct order based on their dependencies.
Please find a sample dependency graph and the traversal:
[image: no caption]​
​
To understand how a generic Node interface can be defined and implemented by specific Task Nodes, you’ll find an example Node definition here - Appendix E: Task Node Interface & Sample Implementation [Quip doc 1tafAnci9zzV]
​
Note: We would make use of Magnum framework for DAG execution in the short term and migrate to the new ORCA product “Orca DAG [internal link removed: console.harmony]” as a followup.
#### 4.6.3 Task Execution and Handlers
Each task in the graph is associated with a specific task handler, which encapsulates the logic for executing the task. The task handlers are implemented as[💬](#comment-22) Lambda functions or Step Functions and are invoked by the Task Manager.
​
Key aspects of task execution and handlers include:
* Node Executors: Each Node definition class contains a `@RunMethod` annotation that specifies the method to be executed when the task is invoked. This logic can include starting a State Machine, invoking a Lambda function, or inserting records into DynamoDB. These executors would help support operations like SIM cuts, Approval creations, Email Notifications and Plugin invocations (for external service calls)
* Pre-processing and Post-processing: Before and after the execution of each task, pre-processing and post-processing steps are performed. These steps include logging the start and end timestamps, updating task statuses, and handling any additional data transformations or validations. One important functionality within pre-processors is to decide if task needs to be executed by evaluating pre-conditions defined using rules for a given task node.
* Asynchronous Tasks: Some tasks, such as SIM tasks and approval tasks, are asynchronous in nature. For these tasks, the Task Manager initiates the task execution and waits for a callback or event to indicate the completion of the task.
* Plugin Integration: Plugin tasks integrate with external systems or services through predefined plugins. The task handler invokes the corresponding plugin, passing the necessary input parameters and handling the response. This is supported in a sync as well as async manner.
* Task based SLA Evaluation: The start timestamp of each task is logged, and the SLA evaluator calculates the duration, and compares it against the pre-defined SLA for the task. Notifications can be sent to the task owner at pre-defined intervals (50%, 75% before SLA) and after SLA breach.
* Measurement & Analytics: The pre/post-processors include mechanisms to measure task durations. The measurement data is stored in the Task Execution Details store and will be exported to a single denormalized table, to make it easier for BIE/Users to query and build the metrics and analytics dashboard. For more details around how this will be consumed by Datamart is provided here - Launch Acceleration - Reporting [Quip doc lIrTAY0zEUM6]
​
## Appendix A: References to Related Documentation
​
### Launch Acceleration Console:
* Digital Central and DAIS: Framework Analysis [Quip doc 00UGAPIaaEmw]
* Digital Central: UI Architecture and Federation \(WIP\) [Quip doc isIkAotX8iBQ]
* Compliance flow: Framework for achieving business compliance at launch [Quip doc XBRYAJlKKqZX]
* Doc Hub: Document Hub HLD Design [Quip doc bmYlAMmHdauR]
* UI Mocks: https://www.figma.com/file/r3hWYNite1MAXnCzsl0GAZ/Launch-Acceleration-UX?type=design&node-id=2388-6573&mode=design&t=9QA6prHOSolsucpc-0
​
### Data Management:
* Launch Accelerator - System Architecture & Sequence Flow [Quip doc adaMAdHDYRKQ]
* Launch Acceleration - Automated Accounting Launch System HLD \(ReGen Integration\) [Quip doc M0WkABm9DdYP]
​
### Task Orchestration:
* Launch Workflow Orchestration Framework HLD [Quip doc XVUaA1gibdMq]
* [\[Launch Acceleration\] Launch Task Invocation Strategy][18]
* Launch Orchestrator LLD - Task Types [Quip doc cY88Akqd5x2p]
* Launch Orchestrator LLD - Data Schemas [Quip doc 3HwnA0y5rvSb]
* Standalone Approvals task for Launch Orchestrator LLD [Quip doc tzS6A2FardeZ]
* Launch Orchestrator Components Design [Quip doc JzDBAlg9j9Ih]
​
## Appendix B: Launch Acceleration Console Tech Stack
​
[image: KatalMonsStack.png]LA Console stack will contain the following resources.
##### React Website Package
The package containing the React components to be rendered on Launch Acceleration Console.
##### CDK and Pipeline
A CDK package to manage the infrastructure and the pipeline. The infrastructure should bundle the application’s static assets and host them in S3, as well as configuring CloudFront. This will be auto-generated by the Katal BuilderHub template [internal link removed: create.hub].
##### CDN
The Katal BuilderHub template [internal link removed: create.hub] will also create the CDN (CloudFront) that will serve the aforementioned assets hosted in S3.
​
​
## Appendix C: Task Dependency for Standalone Web Subscriptions
​
[image: no caption]​
​
​
​
_Note: This is just a sample representation of task dependencies and the actual graph might vary from this one._
​
​
## Appendix D: Task Node Interface & Sample Implementation
​

```
interface Node {  
  /**  
    @param context Contains LaunchId and all started tasks and their status  
  */  
  void setLaunchWorkflowContext(LaunchWorkflowContext context);  
    
  /**  
    @return Return the workflow context from the node  
  */  
  LaunchWorkflowContext getLaunchWorkflowContext();  
    
    
  /**  
    @return Return if the node is executable  
  */  
  boolean isExecutable();  
}  
  
public abstract class TaskNode implements Node {  
  private LaunchWorkflowContext launchWorkflowContext;   
      
  @Override  
  public final void setLaunchWorkflowContext(final LaunchWorkflowContext context) {  
    this.launchWorkflowContext = context;  
  }  
    
  @Override  
  public final LaunchWorkflowContext getLaunchWorkflowContext() {  
    return this.launchWorkflowContext;  
  }  
    
  @Override  
  public final boolean isExecutable() {  
    return false;  
  }  
}  
  
public class DaIntakeNode extends TaskNode {  
  public static final String NODE_ID = "DAIntake";  
    
  @RunMethod  
  public String run() {  
    return this.launchWorkflowContext.getTaskStatus(NODE_ID);  
  }  
}  
  
public class BrdIntakeNode extends TaskNode {  
  public static final String NODE_ID = "BRDIntake";  
    
  private String daIntakeStatus;  
    
  @Dependency(dependencyClass = DaIntakeNode.class)  
  public void setDaIntakeStatus(final String daIntakeStatus) {  
      this.daIntakeStatus = daIntakeStatus;  
  }  
    
  @Override  
  public boolean isExecutable() {  
    // parent task is SUCCESS, and current task is NOT_STARTED  
    return daIntakeStatus == "SUCCESS" &&   
           this.launchWorkflowContext.getTaskStatus(NODE_ID) == "NOT_STARTED";  
  }  
      
  @RunMethod  
  public String run() {  
    if(isExecutable()) {  
      // Insert records for this task in TaskExecutionDetails table with start time and status  
      // TaskExecutionDetails.insert(LAUNCH_ID, VERSION, NODE_ID, START_TIME, "IN_PROGRESS")  
      // return "IN_PROGRESS";  
    } else {  
      return this.launchWorkflowContext.getTaskStatus(NODE_ID);  
    }  
  }   
}  
  
public class ReGenPluginNode extends TaskNode {  
  public static final String NODE_ID = "ReGenPlugin";  
    
  private static final String reGenPluginTaskArn = "taskArn";  
  private static final String reGenPluginInvocationRoleArn = "iamRoleArn";  
  private static final List<String> reGenRequiredAttributes = [...];  
    
  private String brdStatus;  
  private String sorApprovalStatus;  
    
  @Dependency(dependencyClass = BrdIntake.class)  
  public void setBrdStatus(final String brdStatus) {  
      this.brdStatus = brdStatus;  
  }  
    
  @Dependency(dependencyClass = SorApproval.class)  
  public void setSorApprovalStatus(final String sorApprovalStatus) {  
      this.sorApprovalStatus = sorApprovalStatus;  
  }  
    
  @Override  
  public boolean isExecutable() {  
    // parent task is SUCCESS, and current task is NOT_STARTED  
    return this.brdStatus == "SUCCESS" && this.sorApprovalStatus == "SUCCESS"  
           this.launchWorkflowContext.getTaskStatus(NODE_ID) == "NOT_STARTED";  
  }  
      
  @RunMethod  
  public String run() {  
    if(isExecutable()) {  
      // invoke task  
      // pluginTask.invoke(...)  
      // return "IN_PROGRESS";  
    } else {  
      return this.launchWorkflowContext.getTaskStatus(NODE_ID);  
    }  
  }   
}
```
​
## Appendix E: Task Invocation Strategy
​
[image: New_Launch_SubWorkflow.drawio (1).png]​
The Task Orchestration component uses the Task Manager to trigger the execution of tasks based on their dependencies and the current status of the dependencies.
​
Key aspects of the task invocation strategy include:
* Task Manager: The Task Manager listens to the DynamoDB stream of the TaskExecutionDetails table, which captures the status updates of tasks.
* Event-Driven Execution: Whenever a task's status is updated (e.g., marked as completed, in-progress, failed), the Task Manager is invoked and examines the current state of the graph.
* Graph Traversal: The Task Manager traverses the task graph, skipping tasks that have already been executed and identifying the tasks that can be executed next based on the completion of their dependencies.
* Task Invocation: For each task that is eligible for execution, the Task Manager invokes the corresponding task handler method defined in the Task Node class.
For more details around task invocation and the framework proposed, please see this - [\[Launch Acceleration\] Launch Task Invocation Strategy][18]
​
## Appendix F: LA Console Launch Stages
​
* Business allowlisting: Clients/Businesses who have never used Launch Acceleration will need to get authorization access using bindle locks which would be captured as part of this process. Once allowlisted, anyone who has access to the bindle lock will be authorized to access the launches mapped to that Business.
* Launch Initiation: Clients can initiate a new launch by setting up their business and product data, selecting the product type (e.g., IAP subscriptions) and providing the necessary details for their product (GL, merchants etc.).
* BRD Creation: Clients can create a Business Requirements Document (BRD) using the simplified interface provided by the console. The console guides them through the process, capturing the required information.
* Compliance Assessment: The console guides clients through the necessary compliance requirements (SOR selection and approvals), such as tax and legal considerations, and automates the generation of compliance-related artifacts such as ARDs and JEMs and manual uploads of TRDs.
* System Onboarding: The console streamlines the DA system onboarding process by leveraging existing automation for deployment of configuration onto various DA systems and services required for the client's business.
* Automated UAT: The console facilitates the coordination of UAT by providing a centralized platform for clients to trigger the UAT for their given launch by integrating with the Eywa framework and their automated testing capabilities.
​
​
---
_--wiki-sync: "__DCCS/LaunchAcceleration/Designs/LA\_Tech\_Architecture_ [wiki: DCCS / LaunchAcceleration / Designs / LA_Tech_Architecture]_"--_
​


## Comments

### Comment Thread 1 {#comment-1}

> extending launch coverage

Bhubaneswar Bisi: I think we can add the calendar reduction by automating manual tech/process touch points .

Prashant Brahme: Shouldn't it fall under the automation of workflows bucket? If that's not coming out clearly, I can reword

### Comment Thread 2 {#comment-2}

> guided, automated, and transparent process for clients.

Shashank Agarwal: +1 to succinct benefits listed here

### Comment Thread 3 {#comment-3}

> Introduction

Hesham Darwish: Our vision is to deliver a world-class experience that enables digital client product managers to launch digital products (e.g., a la carte (ALC), Subscriptions, Bundles) to any channel (e.g., Amazon website, in-app purchase) and anywhere in the world (e.g., US, EU6), in under one week, without requiring SDE effort from clients nor Digital Acceleration (DA).

Prashant Brahme: Add Vision for LA north star

### Comment Thread 4 {#comment-4}

> 2.3 Goals to deliver in 2024

Shashank Agarwal: Placeholder comment: Given that we listed all the goals here, assuming this document provides a design for solving all of them.

Bhubaneswar Bisi: I think we might need to be specific here w.r.t timeline and may be rename it to 2024 Goals..

Prashant Brahme: Summary of limitations on orch etc and how current solution helps with it

approvals as limitations

compliance assessment should be added??

reference HLDs/LLDs wherever applicable

### Comment Thread 5 {#comment-5}

> 2.4 Scope

Hesham Darwish: suggest bringing scope to the top after doc purpose

Prashant Brahme: within scope define the problems we want to solve this year

### Comment Thread 6 {#comment-6}

> Our existing backend

Shashank Agarwal: nit: Seems like we jumped from product to tech part of the problem statement. Was just a bit jarring when reading in the flow. We can probably carve out 2 sections here :)

Prashant Brahme: Agreed. This was added as an afterthought. Will separate them out and add more details to tech limitations.

### Comment Thread 7 {#comment-7}

> itially support In-App Purchase (IAP) subscriptions starting 9/30/2024 and later extend to web subscriptions starting 10/30/2024.

Hesham Darwish: lets add dates to be more explicit
👍 1

### Comment Thread 8 {#comment-8}

> Solution:

Shashank Agarwal: I think may be if we can add some UX mocks - it might help the audience visualize how we are thinking about LA console workflow here.

Also might make it easier for them to understand our motivation and execution

### Comment Thread 9 {#comment-9}

> 3.2 Compliance Assessment

Prashant Brahme: Make this generic to interpret client selections

### Comment Thread 10 {#comment-10}

> management of artifacts (BRDs, ARDs, TRDs, JEMs)

Shashank Agarwal: Does this mean CRUD APIs on the given artefacts?

Prashant Brahme: Yes, mainly upload and download.

### Comment Thread 11 {#comment-11}

> Maintainability

Shilpa Ammireddy: Is this possible. Does this mean there will not be any change in either or that will trigger changes in other.

### Comment Thread 12 {#comment-12}

> 

Shashank Agarwal: Is this a datastore represenation?

Mitul Patel: This diagram needs a bit of work.. Let's be more specific about some of the API names and flow use-cases/

Prashant Brahme: Yes, those are data stores. I wanted to provide a high level overview of the components. 

Maybe this diagram in appendix makes things a lot more clear 

https://quip.com/1tafAnci9zzV#temp:C:dce2875f5bb164d447eb3f20fabb

Hesham Darwish: Clients will access LA through Digital Central, we need to make it clear in this diagram

Shilpa Ammireddy: Are these all DBs or is it just sample representation. For ex: Executiondetails, Approval are these tables(using RDB terminology for expressing) in a Launch Inputs

### Comment Thread 13 {#comment-13}

> 

Prashant Brahme: label who owns which task

### Comment Thread 14 {#comment-14}

> 4.4 Launch Accelerator Console (UI)

Prashant Brahme: AI: Provide brief summary and then details around why decision.

### Comment Thread 15 {#comment-15}

> own domain and routes.

Hesham Darwish: is that a limitation, can all the sub applications share the same domain

Shilpa Ammireddy: +1 with different extensions.

Nitish Sekar: Yup, all tenant applications will have the same domain. Just different routes
👍 1

### Comment Thread 16 {#comment-16}

> generated artifacts

Shashank Agarwal: Curious if we have some concept of taskStatus and if need to be stored/exposed to the clients? [Sorry might have missed in the doc]

Prashant Brahme: Yes, we do have a concept of TaskStatus and the Console exposes it to clients.

AI: Add it to the diagram

### Comment Thread 17 {#comment-17}

> accessible only to business support teams (FBI) and LA product manager.

Shashank Agarwal: Are we planning to expose these thorugh some UI?

Prashant Brahme: Yes, UI pages within LA Console.

Bhubaneswar Bisi: I think as of now we dont have it in console mocks/user journey. Tagging https://quip.com/fGZ9EAMFFkX to share the thoughts / user flow for the Admin .

Hesham Darwish: This is not P0 based on our assumption that the BUC-AUC mapping will not be updated regularly. But I agree to call it out since its something in the backlog

### Comment Thread 18 {#comment-18}

> data models include

Shashank Agarwal: Not sure if we need this, but may be we can mention the stores which are at each Launch level (like the first 2) vs across launches(the last 2). I was trying to visualize the rows elements in the table and how it would change :) Or may be its super obvious.

### Comment Thread 19 {#comment-19}

> the Task Orchestration component updates the respective DynamoDB tables through the Data Management APIs.

Shashank Agarwal: aahh this is what I was looking for in the Component diagram. I think this flow is missing there.

### Comment Thread 20 {#comment-20}

> 4.6 Task Orchestration

Shashank Agarwal: should we also include the datastores related to task orchestrations?

### Comment Thread 21 {#comment-21}

> maintained in the codebase

Phyllis Jin: As we discussed earlier today, we might only clarify the dependency in codebase, but other task definition which is unlikely to be changed frequently will remain in the DDB.

Prashant Brahme: Yes, that part needs an update here.

### Comment Thread 22 {#comment-22}

> Lambda functions or Step Functions

Shashank Agarwal: probably might need some details here.


### Other Comments

> Thread 1

Prashant Brahme: AI: Not needed

---

> Thread 2

Prashant Brahme: Not needed

---

> Thread 3

Prashant Brahme: AI: Can be removed

---

> Thread 4

Mitul Patel: Highlight benefits of the tech : widely used/easy to develop etc
👍 1

---

> Thread 5

Mitul Patel: Up for discussion: should we move from onboarding workflows to more generalized term: product lifecycle management workflows?
👍 1

Prashant Brahme: Agreed. Need to move away from the "onboarding" mental model. Will update.

---

> Thread 6

Shashank Agarwal: I am not so sure about this one. I mean ideally we should have it. But, if I had to choose , I would probably put Resiliency as one of the highest dimension for some of the work we are doing? What do you think?

Prashant Brahme: I see your point and agree that Resiliency is more important than latency/throughput for our use case particularly.

Bhubaneswar Bisi: +1 on Resiliency. Though its good to have the lower latency. But as per our scope of the product, Resiliency will weigh higher.

Shilpa Ammireddy: Why performance is even a tenent ? IMO, traffic is very low and app is internal.

---

> Thread 7

Mitul Patel: Tenets should provide tension or help guide the team in making decisions.. These seems like aspirations or non-fuctional requirements in current format.

Hesham Darwish: Looks more like non-functional requirements
👍 1

Nitish Sekar: I've found this helpful while thinking of or writing tenets: [wiki: WritingHub / Document_Repository / Tenets]

Prashant Brahme: Consider moving to appendix

---

> Thread 8

Mitul Patel: I would call it audit hub. There might be non-document artifacts as well such as UAT tests reports etc.

Hesham Darwish: We are calling it launch documents from a client POV. but I see your point, some of these artifacts might be links on the console and not necessarily documents

Prashant Brahme: Launch Artifacts

---

> Thread 9

Bhubaneswar Bisi: Do we want to focus more on confidentiality rather than security ? .. to support secret project launches

---

> Thread 10

Phyllis Jin: Just want to clarify, is this TaskHandler the handler for each node? Or the handler that invoked by the task executor in state machine?

Nitish Sekar: This is a fair point. I assume we don't wanna go too low-level and describe the task executor and handlers for each task type.

Based on the description here, maybe we can rename this to "Node execution" or something ?

---

> Thread 11

Prashant Brahme: label who owns which task

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | QXn2ACtBPS3a |
| Quip doc | bmYlAMmHdauR |
| Quip doc | M0WkABm9DdYP |
| Quip doc | XBRYAJlKKqZX |
| Quip doc | tzS6A2FardeZ |
| Quip doc | XVUaA1gibdMq |
| Quip doc | aFIiA8e29RJa |
| Quip doc | cY88Akqd5x2p |
| Quip doc | 3HwnA0y5rvSb |
| Quip doc | lIrTAY0zEUM6 |
| Quip doc | 00UGAPIaaEmw |
| Quip doc | isIkAotX8iBQ |
| Quip doc | adaMAdHDYRKQ |
| Quip doc | JzDBAlg9j9Ih |
| Wiki page | Device_subscriptions_and_bundles/Subs_Onboarding_Guide/overview |
| Wiki page | DCCS/LaunchAcceleration/Designs/LA_Tech_Architecture |
| Wiki page | WritingHub/Document_Repository/Tenets/ |
| Kingpin goal | 763037 |
| Kingpin goal | 812715 |
| Kingpin goal | 812756 |
| Figma file | r3hWYNite1MAXnCzsl0GAZ |
