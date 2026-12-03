# \[Launch Acceleration\] Launch Task Invocation Strategy

| Field | Value |
|---|---|
| Type | Quip document |
| ID | aFIiA8e29RJa |
| Project | RAGAS gate (linked) |
| Words | 6119 |
| Depth | 2 |
| Found from | linked from 1tafAnci9zzV |

## Outline

- 1. Problem Statement
- 2. Glossary
- 3. Requirements/Assumptions
  - [💬](#comment-4)3.1 Functional Requirements
  - 3.2 Non-Functional Requirements
  - 3.3 Assumptions
- [💬](#comment-10)4. Solutions
  - 4.1 System Diagram
- 5. Alternative Solutions
- Appendix A: Launch Acceleration Task Dependency
- Appendix B: Node Interface & Implementations \(Magnum Framework\)
- Appendix C: Meeting Notes
  - 4/15 Meeting Notes
  - 4/29 Follow Up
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
  - Other Comments

## Content

## 1. Problem Statement
In Launch Workflow Orchestration Framework HLD [Quip doc XVUaA1gibdMq], we inherit the design from SwayamV2 to use State Machine to manage all tasks for new product launch hence ensure the execution order, and all task definitions will be saved in DynamoDB. The State Machine can handle linear execution perfectly as well as the Dynamic Parallelism, but at that time, functional requirements for the entire launch process were not finalized, and Tax/Accounting launch steps were not fully considered in the decision making.
​
With more inputs from Product team, we first understand that some of the non-standard launch request might take more than 1 year to complete, and the State Machine (AWS Step Functions) has hard time-out after 1-year. Then, we proposed the concept of Sub-Workflow, to group some tasks which are in the same domain. For example, we could have State Machine A to group all Tax related task together, and State Machine B to have all Accounting related tasks. However, after we finalized the dependency graph (AppendixA: Launch Acceleration Task Dependency [Quip doc aFIiA8e29RJa]), we found out that there are some “edge cases” that [💬](#comment-1)regular State Machines cannot handle very well:
* Interdependent relations between Sub-Workflows - ReGen plugin is a step in Accounting Sub-Workflow, but it depends on SOR Approval (Tax Compliance) from Tax Sub-Workflow.
* Some tasks in the Sub-Workflow should also listen to a client input event - After the Tax Compliance step in Tax Sub-Workflow, the TRD Creation task needs to hold until client submitted the BRD form.
* There are some tasks are not executed by any Lambdas, and only need client input from UI - DA Intake, Tax Intake, BRD Intake, etc. but they are the pre-reqs for some tasks in Sub-Workflows.
With above cases, we are seeing difficulties to invoke some launch tasks and Sub-Workflows, and the purpose of this doc is to present a Task Invocation Strategy to solve these problem in longer team with scalability.
​
## 2. Glossary
* **[💬](#comment-2)Swayam Console** - An Application Owned by Digital Acceleration (DA) to help all digital clients to launch new Web Subscription and set up configuration with DA services such as Payment, Ordering, etc.
* **Launch Acceleration \(LA\)** - The upgrade version of SwayamV2, expanding the scope to cover all launch required task executions including Tax, Accounting, and support more product types such as IAP Apple and IAP Google.
* **State Machine** - Implemented with AWS Step Functions. It chains multiple Lambdas together and maintain the execution order.
* **Sub-Workflow** - Logical group of tasks that focus on a particular domain, also implemented with AWS Step Functions.
* **Task/Workflow Registration Table** - DynamoDB table that contains the definition for each task/Sub-Workflow.
* **Task Dependency** - “Task A depends on Task B” means Task A only can be executed when Task B completed successfully.
* **Task Node** - Represents the vertex (node) in the graph, and will be [💬](#comment-3)implemented as Java class with the declaration of all dependencies.
* **LA Data Management** - The LA domain manages all APIs that interact with LA portal, and data/doc stores which storing launch required data/docs.
* **LA Workflow** - The LA domain manages and executes all launch required tasks, as well as the data store for execution details.
## 3. Requirements/Assumptions
### [💬](#comment-4)3.1 Functional Requirements
* As a digital client, I am able to see all launch tasks with their status on Launch Acceleration portal.
* As a digital client, I have the flexibility to start the workflow from a given point.
* As a digital client, I am able to edit the input and re-start the task.
* As a Launch Acceleration PM, I am able to expand the scope of Launch Acceleration with other business support teams (PayStation, Legal, etc.)
* [💬](#comment-5)[💬](#comment-6)As a Task Owner, I am able to register my tasks with Launch Acceleration with correct execution order.
* [💬](#comment-7)[💬](#comment-8)As a Task Owner, my task will be invoked only when all pre-reqs are met.
* As a Launch Acceleration oncall, I can see the current version of dependency graph and reach out to Task Owner easily for debugging purpose.
### 3.2 Non-Functional Requirements
* The dependency graph is easy to maintain and scale.
* Task Owner can [💬](#comment-9)modify the task dependencies easily within code.
* Task will be executed immediately after all pre-reqs are met.
### 3.3 Assumptions
* Task Owner should provide the task definition and own task execution logic
* Every Task definition change needs to be reviewed and approved by Launch Acceleration team
## [💬](#comment-10)4. Solutions
To meet the requirements mentioned above, we are going to propose three options:
* [💬](#comment-11)[💬](#comment-12)**Launch Task Graph - Magnum Framework:**
 * Build the entire launch process as a DAG using Magnum, hence each node represents a task, and the adjacency is mapping to the dependency.
 * We will have the Task Status Listener (Task Manager) to listen to TaskExecutionDetailsDB stream, thus every task status change will invoke the Task Manager.
 * The Task Manager will first get all task status for this launch request, then traverse the graph, skip all visited vertices (started task), and find the list of vertices that can be executed.
 * Low level task definition will still keep in DDB
* **ORCA DAG \(ref [internal link removed: console.harmony]\)**
 * Build the entire launch process as a DAG using ORCA PDL.
 * Define all event [internal link removed: console.harmony] signals from UI to process the task that needs client’s input. e.g. each form submission and file uploading.
 * Maintain the local `executionData`container [internal link removed: console.harmony] that can be shared across graph instances.
* [💬](#comment-13)[💬](#comment-14)**Sub-Workflow with Dependency info stored in DDB** - We will continue the previous design, to group tasks by the business domain, and add a column in each Registration DDB for all dependent tasks. Once the Task Manager invoked, it will query Registration DDB to get the dependency column, hence decide which task/sub-workflow to execute.
We recommend the Option 1 - Launch Task Graph, and we will provide more details in the following paragraphs. Option 2 & 3 analysis will be presented in 5. Alternative Solutions [Quip doc aFIiA8e29RJa].
### 4.1 System Diagram
[image: no caption]_**Note: **This is the simplified system diagram, it only lists critical components that used for task invocations._
​
#### Start the launch workflow
No matter what type of digital product the client wants to launch, the very first task is always DA Intake which client needs to provide basic information for this launch, e.g country, marketplace, project description, etc. Therefore, once they selected the business - Subscription, Bundle, or ALC, a unique LaunchId will be generated, the CreateLaunchInput API will be invoked, and a message will be published to the[💬](#comment-16) SNS indicating the task of DA Intake has started, hence the [💬](#comment-17)Lambda listener will log the task start time in TaskExecutionDetails table.
#### [💬](#comment-18)Invoke the next executable tasks
Once client completed the DA Intake task, the SubmitForm API will be invoked to update the data in DDB, also a message will be published to SNS indicating the DA Intake task has been completed. The Lambda listener will be invoked to log the SUCCESS for DA Intake task in TaskExecutionDetails table. Next, the TaskManager will be invoked (due to the TaskExecutionDetails DDB stream) and it will run the graph to get next executable tasks such as Tax Intake or BRD Intake. TaskManager contains the graph definition and node definition. The DDB stream event has the LaunchId and Version number, so the TaskManager can query TaskExecutionDetails table to get all started tasks, hence run the graph to get the list of executable tasks.
#### [💬](#comment-19)Complete tasks that only require user interactions
As we mentioned in the Problem Statement, there are some tasks are not executed by any Lambdas, and it only requires user interactions from LA portal. Thus, we will also create graph node objects for these tasks, and clarify the dependency. Meanwhile, once client [💬](#comment-20)completed a form submission or uploaded a file on LA portal, the API in Data Management domain will be invoked to store the data in the DynamoDB table. In addition, it will publish a message to a SNS topic, so the subscriber in Workflow domain will get notified, hence log the completion in TaskExecutionDetails table.
​
#### [💬](#comment-21)Graph Execution
**Step 1:** DAIntake completion invoked TaskManager, the StartedTaskList is [DAIntake: SUCCESS]. Now, the TaxIntake and BRDIntake are executable
[image: no caption]​
[image: no caption]**Step 2:** BRD completion invoked TaskManager, the Started Task List is [DAIntake: SUCCESS, TaxIntake: IN_PROGRESS, BRDIntake: SUCCESS]. Then, only Pre-reqs is executable.
[image: no caption][image: no caption]​
**Step 3**: TaxIntake completion invoke TaskManager, Started Task List: [DAIntake: SUCCESS, TaxIntake: SUCCESS, BRDIntake: SUCCESS, Pre-reqs: IN_PROGRESS]. Then, TaxCompliance is executable. ReGenPlugin is not executable because TaxCompliance (SOR Approval) has not completed yet.
[image: no caption][image: no caption]**Step 4**: TaxCompliance completion invoke TaskManager, Started Task List: [DAIntake: SUCCESS, TaxIntake: SUCCESS, BRDIntake: SUCCESS, Pre-reqs: IN_PROGRESS, TaxCompliance: SUCCESS]. Now, ReGenPlugin and TRDCreation are executable.
[image: no caption][image: no caption]With a generic node interface, the execution logic could be various. Each node should have a `@RunMethod`, and it will be called when the node is executable. Within the RunMethod, it can start a State Machine, invoke a single Lambda, or insert records in DDB.
​
**Pros:**
* More scalable. We could insert new nodes easily into the graph as long as we defined the correct dependent nodes. Additionally, away-team could implement and maintain their own nodes in a separate package, and register with our TaskManager.
* Fully customizable. LA team will own the full control of the task executions. We could annotate the task node to handle multiple use cases such as editing and failure retrying.
**Cons:**
* Less visible. Unlike ORCA and Step Functions that they have UI to display the graph/state machine, and it’s easy to find the node in Failed state. Using Magnum, we need to manually print the graph, and rely on TaskExecutionDetails table to find the failed task.
* More efforts to implement monitoring system. Step Functions and ORCA do provide alarm, metrics, and monitoring out of the box, but with Magnum, we need to set up everything by our own.
​
Magnum Framework [wiki: KevinLiao / 2018 / MagnumFramework] is designed to manage multiple downstream calls with complicated dependency relation. It provides the out-of-box feature to build the graph, create graph diagram [wiki: Search_Infra_CX / Internal / HowToBuildMagnumGraphDiagram], and verify graph is acyclic [package ConsumablesMagnumFramework, file src/com/amazon/sdk/aggregator/GraphDefinition.java L97]. However, the usage for our Task Node Graph is different. Magnum Framework will run each node, and collect their output, and pass to the child nodes till all nodes have executed. For Launch Task Graph, some nodes might take weeks to complete, hence we cannot wait for the execution, so Launch Task Graph will only execute the nodes which all dependent nodes have completed, and wait the next invocation to pick next executable nodes.
​
Ref: Appendix B: Node Interface & Implementations \(Magnum Framework\) [Quip doc aFIiA8e29RJa]
## 5. Alternative Solutions
|Category|Magnum Library|ORCA DAG|Step Functions|Comment|
|---|---|---|---|---|
|Development Language|Java|Process Definition Language [wiki: PDL]|JSON based Amazon States Language [AWS docs: concepts-amazon-states-language]  
Also can be defined via CDK [AWS docs: aws-stepfunctions-readme]|Ramp-up required to develop using PDL, resulting in more dev effort.|
|Architecture|Java Library|Amazon internal tool|NAWS|Better community support and resources available for development using Step Functions.|
|Interdependency  
(DAG)|Supported|Supported|Not Supported|Step Functions do not support interdependencies|
|Modeling User Interaction Task|Less Effort. Only Create UI nodes in lib, and rely on UI listener to complete the task|More effort. Need to identify signal for each UI task, declare the signal in task node, then use ORCA Java client to report success for each completion event.|Not Supported|ORCA - working with event [internal link removed: console.harmony]|
|Handling Failed Workflows (Retries/Redrives)|Customizable|Supported|Supported|Step Functions support state retries as a part of error handling [AWS docs: concepts-error-handling], and support execution redrives [AWS docs: redrive-executions] as well. More information: Execution Retries and Re-drives: Launch Workflow Orchestrator Evaluation [Quip doc 0obcAJrGvbOb]  
  
ORCA supports retries, but not fallback states. And it supports redriving executions via the Herd UI.|
|Handling Rejected Approval and ask for New Revision Uploading|Customizable|Need to create a state machine for the creation node and approval node, and register the state machine as a single node in DAG.|Not Supported|Although ORCA can handle the scenario, creating a state machine to group the creation and approval tasks would limits the scalabilty if new depedent approval introduced in the future.|
|Handle Editing Request, and Skip Redundant Tasks|Customizable|Need to maintain another data container to store executionData, so it can be shared across graph instances.|Not Supported|ORCA ExecutionData is a data container that we can use to store any workflow state. For editing flow, we need to take the previous workflow ExecutionData, mark the task as edited, and start a new graph execution. However, the thing which is unclear is how to mark the tasks following the edited task as NotStarted.|
|Max. Execution Time|No constraints|20 years|1 year|Unlike Step Functions or ORCA, Magnum library is using event-dirven invoacation, and it only start the tas execution State Machine and return, and it does not need to wait for the task to be completed.|
|Pause/Resume workflows|Customizable|Supported|Not Supported|Unclear if this would be a functional requirement.|
|Version Control|Supported via code repository|Supported|Unsupported via Console.  
  
Supported via CFN/CDK.|Version Control: Launch Workflow Orchestrator Evaluation [Quip doc 0obcAJrGvbOb]|
|Visualization|Light-weighted work around needed|Supported|Supported|We have to manually make the graph digram using internal tools.  
  
**This is not a product requirement, but it's a inconvenience to developers.**|

ORCA OH: [SIM OrcaEngine-4752]
​
From feature parity side, ORCA and Magnum are similar as they both need coding effort on our side to implement LA use cases. We don’t see a red flag on both option which is blocking us from delivering the requirements. Therefore, we prefer to use ORCA DAG in long term because Magnum is not design to handle state management, and we cannot get any support from other team.
​
However, ORCA DAG just released in Q1 24’, and it currently doesn’t have any client using it in Prod yet, so we have some concerns regarding time to learn PDL. We consulted with ORCA for the effort estimation using ORCA DAG, the suggested timeline is ~3months including implementation and ORR. Regarding the targeted launch date for LA is Sep 30th, we are proposing to use Magnum in P0 as we already proved it in POC, meanwhile, we will cut feature request to ORCA team for the editing workflow. When ORCA DAG becomes more mature, we could migrate to ORCA in the future.
​
ORCA Feature Request: [SIM HERD-16561]
​
Below is the throw-away effort analysis:
​
**Implement Graph using Magnum**
||Priority|Task|Description|Efforts (wk)|Throw-away Effort (wk)|Notes|
|---|---|---|---|---|---|---|
|1|P0|Infra Set up|* Library initialization  
* Create SNS & SQS  
* Create ClientInputUpdateListener  
* Create TaskManager Lambda  
* Establish the DDB stream connection|1.5|1|Library and TaskManager are not needed using ORCA|
|2|P0|Node class Implementation|* Create node for each task|0.5|0.5|We could keep the dependency declaration in ORCA DAG|
|3|P0|ClientInputUpdateListener implementation|​|0.5|0|This listener is needed in ORCA DAG to send event signal|
|4|P0|Task Manager Implementation|* Trigerred by DDB stream  
* Invoke graph, and execute tasks|1|1|​|
|5|P0|Retry workflow implementation|​|0.5|0.5|​|
|6|P1|Edit workflow implementation|​|2|1|​|
|7|​|​|​|6|4|​|

**Later migrate to ORCA**
||Task|Description|Efforts (wk)|Notes|
|---|---|---|---|---|
|1|Infra Set up|* ORCA DAG Onboarding  
* PDL package initialization  
* Even signal registration|1.5|​|
|2|DAG graph Implementation|* Create graph and node in PDL|2|​|
|3|Signal Handling|* Integration with event bridge  
* Implement signal handling logic in PDL|2|​|
|4|Retry workflow implementation|​|2|​|
|5|Edit workflow implementation|​|2|This can be saved if ORCA accpeted our feature request|
|6|​|​|9.5|​|

​
**Implement Graph using ORCA**
||Priority|Task|Description|Efforts (wk)|Notes|
|---|---|---|---|---|---|
|1|P0|Infra Set up|* ORCA DAG Onboarding  
* PDL package initialization  
* Even signal registration  
* Create SNS & SQS  
* Create ClientInputUpdateListener|2|​|
|2|P0|DAG graph Implementation|* Create graph and node in PDL|2|​|
|3|P0|ClientInputUpdateListener implementation|* DDB interscation  
* Send signal to vis ORCA client|1|​|
|4|P0|Signal Handling|* Integration with event bridge  
* Implement signal handling logic in PDL|2|​|
|5|P0|Retry workflow implementation|​|2|​|
|6|P1|Edit workflow implementation|​|3|​|
|7|​|​|​|12|​|

​
## Appendix A: Launch Acceleration Task Dependency
[image: no caption]​
## Appendix B: Node Interface & Implementations \(Magnum Framework\)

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
    
  @Dependency([💬](#comment-22)dependencyClass = DaIntakeNode.class)  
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
    
[💬](#comment-23)  @Dependency(dependencyClass = SorApproval.class)  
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
## Appendix C: Meeting Notes
### 4/15 Meeting Notes
* We prefer to have the TaskManager with Graph approach invoke the launch tasks. However, we do have some concerns:
 * Flexibility. How to invoke a particular graph node without executing other nodes. For example, Run EywaUAT independently.
 * Versioning. If the node dependency/definition changed, how will it impact the on-going launch request?
 * How to handle the editing request?
* For P0, TaskManager will have a fixed graph with all edges defined. TaskManager is responsible for invoking nodes when the dependency nodes have succeeded. Task its own Pre-Processor should determine whether this task need to be executed or not.
* Without TaskDefinitionRegistration DDB, how to pass task definition to Task Executor is not clear yet.
### 4/29 Follow Up
#### 1. The flexibility of graph dependency
**Use Case 1: Restart Failed Task \(e.g Eywa UAT\) task without re-executing other tasks**
When client attempted to re-run failed Eywa UAT task, then the task status will be marked as RETRIED, and we will annotate the Eywa UAT task as `@Retryable`, if all dependency tasks are succeeded, and the task status is RETRIED, then it will re-run the `@RunMethod`. Ref [commit [package LaunchAccelerationTaskExecutionGraphLibrary, commit ccfb4a27]]
​
**Use Case 2: Different dependency relations based on different product type**
**Option 1: Let Task Pre-processor decide how to execute the task \[Recommend\]**
Task manager will keep the fixed dependency relation, as long as all dependency tasks are completed, then the TaskExecution state machine will be invoked. However, the Task Pre-Processor will decided if they should invoke the Task Executor or mark the task as skipped. Additionally, we could annotate the skippable dependency with conditions, hence the dependent tasks can be executed even the dependency is skipped. Ref [code [package LaunchAccelerationTaskExecutionGraphLibrary, file src/main/java/com/amazon/launchacceleration/tegl/nodes/tasks/plugin/ReGenPluginNode.java L30-L36]]
​
**Option 2: Create different graph for different product type**
For IAP and Web, the only difference is the Tax task, so we recommend option 1 to use a single graph, but let pre-processor make the decision. The reason is having different graph for IAP and Web may cause redundancies.
​
Ref [code [package LaunchAccelerationTaskExecutionGraphLibrary, file src/main/java/com/amazon/launchacceleration/tegl/nodes/tasks/plugin]] We need two ReGenPlugin nodes - ReGenIAP and ReGenWebSubs. ReGenIAP has only one dependency - BRDIntake, but ReGenWebSubs has 2 dependencies - BRDIntake and TaxCompliance. Additionally, for all tasks after ReGenPlugins need 2 different nodes as well. e.g ARD/JEMApprovalIAP, ARD/JEMApprovalWebSubs and AxonSimIAP, AxonSimWebSubs.
​
_**Note: We may want to revisit this when we introduce Bundle products, because they may have totally different tasks.**_
#### 2. Graph Versioning
For P0, we are not going to introduce extra efforts for graph versioning, as the frequency of dependency change is very low. (SwayamV2 state machine definition never change after the launch) Also, the frequency of new launch request is ~1 or 2 requests per week.
​
If there is a necessity to enable the graph versioning, we could consider to create another DDB table to store the TaskManager Lambda version for each launch request. The TaskManager Lambda version is mapping to the graph version, so even there’s a graph definition change, we still can invoke the lambda with expected version. [ref [AWS docs: API_Invoke]]
#### 3. Handle Edited Tasks
**Use case 1: Client edited inputs**
If client edited inputs, e.g, updated BRD after submission, then we will create a new version of this launch request, and restart the entire process. However, the task pre-processor can determine if they should re-execute the task in the new version.
**Use case 2: Tax/FBI uploaded new version of documents on LA portal**
When Tax/FBI team uploaded a new version of document, the task status will be marked as EDITED, and the dependent task pre-processor can decide whether they want to re-execute the task. For example, FBI uploaded a new ARD, and the ARDCreation will be marked as edited, the TaskManager will re-trigger the ARDApproval task, but ARDApproval’s pre-processor can decide if they want to cancel the previous Approval request or do nothing.
#### 4. Where to Store Task Definition
We’ve considered to remove TaskDefinitionRegistration table, and store all task definition details in node classes. However, it will come with several disadvantages:
* We need to pass the task definition from Lambda to Lambda within the TaskExecution state machine
* SLA Evaluator is running independently, and it needs the SLA for each task. If we store the task definition in node class, then the SLA evaluator is unable to get the value from node classes.
Therefore, we are proposing to keep task definition in the DDB, and we will declare all dependencies in node classes.
---
_--wiki-sync: "__DCCS/LaunchAcceleration/Designs/LA\_Task\_Invocation\_Strategy_ [wiki: DCCS / LaunchAcceleration / Designs / LA_Task_Invocation_Strategy]_"--_
​


## Comments

### Comment Thread 1 {#comment-1}

> regular State Machines cannot handle very well:

Shashank Agarwal: nit: I believe this is under the assumption that AWS step functions is the implementation for State Machine here (Not sure, but there might be other implementations eg SWF - which might handle this scenario.)

### Comment Thread 2 {#comment-2}

> Swayam Console

Prashant Brahme: A reference to the console here would help readers. This description holds true for SwayamV1 as well as LA.
👍 1

Bhubaneswar Bisi: Rather than V2 .. I think we can simplify it as "SwayamV1" vs "Swayam Console" vs "LA App/Console"

See if Swayam Console make sense to be replaced everywhere .
👍 1

### Comment Thread 3 {#comment-3}

> implemented as Java class with the declaration of all dependencies

Prashant Brahme: Is this mandatory? Maybe clarify exceptions for eg: User interactions like form submissions and doc uploads

Phyllis Jin: We are planning to create node for all of these tasks. More details can be found in following paragraphs, but I'm open to discuss :)

### Comment Thread 4 {#comment-4}

> 3.1 Functional Requirements

Mitul Patel: How do we account for common tasks that are provided as part of framework such as Sim task/approval tasks? Would these be some sort of task template/base class that would need implementation?

Phyllis Jin: Good call out. I have some sample code in Appendix B, but it only has some plugin task or UI task. We can discuss details in the meeting

Nitish Sekar: For all task types except UI tasks, we should have the nodes trigger the task execution workflow. This lets us leverage the orchestration framework, and update the TaskExecutionDetails as designed.

But since we're getting rid of TaskDefinitionsRegistry, we should think of how to share the task definition with the executor and task type handlers.
👍 1

### Comment Thread 5 {#comment-5}

> As a Task Owner, I am able to register my tasks with Launch Acceleration with correct execution order.

Shrikant Nigam: is this the requirement which covers the ability to support any type of interdependency between tasks required for a launch? essentially, trying to find the requirement that this design is addressing.

Phyllis Jin: Yes, exactly

### Comment Thread 6 {#comment-6}

> As a Task Owner, I am able to register my tasks with Launch Acceleration with correct execution order.

Shrikant Nigam: is this the requirement which covers the ability to support any type of interdependency between tasks required for a launch? essentially, trying to find the requirement that this design is addressing.

Phyllis Jin: Yes, exactly

### Comment Thread 7 {#comment-7}

> As a Task Owner, my task will be invoked only when all pre-reqs are met.

Bhubaneswar Bisi: Should be also add like Task owners should be able to update the pre-req list ?

### Comment Thread 8 {#comment-8}

> As a Task Owner, my task will be invoked only when all pre-reqs are met.

Bhubaneswar Bisi: Should be also add like Task owners should be able to update the pre-req list ?

### Comment Thread 9 {#comment-9}

> modify the task dependencies easily within code.

Prashant Brahme: Rather than execution logic this would simply be modifying the task definition within code right?
👍 2

### Comment Thread 10 {#comment-10}

> 4. Solutions

Shashank Agarwal: Tangential discussion: This problem (if I understand it correctly - graph execution) reminds me of the AmazonSearch/SCS graph problem and their solution. Not sure if we can leverage any learnings from them :)

Phyllis Jin: You will find our old friend in the next paragraphs :P

### Comment Thread 11 {#comment-11}

> Launch Task Graph - Magnum Framework:

Shrikant Nigam: nitpick: this whole paragraph is just 2 sentences. its not too difficult to read but you can break it down slightly.
👍 1

Phyllis Jin: To Mitul: I think its not the DAG graph, as the current node need to know both parent and child (bidirectional?)

Prashant Brahme: Let's evaluate if there are any concerns with storing low level task definition details in code? As this would not just be limited to execution details

Kumar gaurav: How are we ensuring task are not wait ing indefinitely in case of DeadLock?

Is this case possible when a task depends on 2 parent task to be completed and both gets completed at same time ,creating a scenario when stream dropped as other task was not completed

### Comment Thread 12 {#comment-12}

> Launch Task Graph - Magnum Framework:

Shrikant Nigam: nitpick: this whole paragraph is just 2 sentences. its not too difficult to read but you can break it down slightly.
👍 1

Phyllis Jin: To Mitul: I think its not the DAG graph, as the current node need to know both parent and child (bidirectional?)

Prashant Brahme: Let's evaluate if there are any concerns with storing low level task definition details in code? As this would not just be limited to execution details

Kumar gaurav: How are we ensuring task are not wait ing indefinitely in case of DeadLock?

Is this case possible when a task depends on 2 parent task to be completed and both gets completed at same time ,creating a scenario when stream dropped as other task was not completed

### Comment Thread 13 {#comment-13}

> Sub-Workflow with Dependency info stored in DDB - We will continue the previous design, to group tasks by the business domain, and add a column in each Registration DDB for all dependent tasks. Once the Task Manager invoked, it will query Registration DDB to get the dependency column, hence decide which task/sub-workflow to execute.

Mitul Patel: Would it be worthwhile to club inter-related tasks in a task group which can be shared across launch workflows?

for example, if we change dependency of task A in accounting flow, would we need to update all launch workflows using task A?

Nitish Sekar: Yes, this is something we discussed offline. If all that the @RunMethod for a given node does is invoke a step function, it can either be the generic task execution workflow, or a sub-workflow created by us to form a grouping of inter-related tasks. 

This could also let us implement this graph approach in increments:

P0: Have nodes for subworkflows resulting in a smaller graph

P1: Break down the subworkflows into individual Tasks represented as nodes, which is the end state we're aiming for.

Bhubaneswar Bisi: +1 to Mitul, I feel the update to the dependency might get very complicated over the period of time when the list will increase ... 

In addition to Mitul's query .. How are we preventing circular dependency here ?

### Comment Thread 14 {#comment-14}

> Sub-Workflow with Dependency info stored in DDB - We will continue the previous design, to group tasks by the business domain, and add a column in each Registration DDB for all dependent tasks. Once the Task Manager invoked, it will query Registration DDB to get the dependency column, hence decide which task/sub-workflow to execute.

Mitul Patel: Would it be worthwhile to club inter-related tasks in a task group which can be shared across launch workflows?

for example, if we change dependency of task A in accounting flow, would we need to update all launch workflows using task A?

Nitish Sekar: Yes, this is something we discussed offline. If all that the @RunMethod for a given node does is invoke a step function, it can either be the generic task execution workflow, or a sub-workflow created by us to form a grouping of inter-related tasks. 

This could also let us implement this graph approach in increments:

P0: Have nodes for subworkflows resulting in a smaller graph

P1: Break down the subworkflows into individual Tasks represented as nodes, which is the end state we're aiming for.

Bhubaneswar Bisi: +1 to Mitul, I feel the update to the dependency might get very complicated over the period of time when the list will increase ... 

In addition to Mitul's query .. How are we preventing circular dependency here ?

### Comment Thread 15 {#comment-15}

> 

Prashant Brahme: What is this Task Group?

Phyllis Jin: 😅 Like Task pool

Sorry about the confusion

### Comment Thread 16 {#comment-16}

> SNS

Shrikant Nigam: clarify what is the purpose of this sns topic?

Phyllis Jin: This SNS is in DataManagement domain to publish message to multiple subscribers. Although as this moment we only have one subscriber in Workflow domain

### Comment Thread 17 {#comment-17}

> Lambda listener

Prashant Brahme: I'm guessing this will also update the taskStatus and in turn trigger the task manager?

Phyllis Jin: Yes

Nitish Sekar: Hmm, task manager should be triggered when the TaskExecutionDetails table is updated, and the status is SUCCESS right?

Prashant Brahme: Yes, my assumption is along with the start time this listener will also update the status as SUCCESS

Phyllis Jin: If we set up the DB stream, any Db updates will trigger this listener, but we could have filtering in the Lambda

Nitish Sekar: Let's discuss this. I think we should filter to have the task managers act on updates that are SUCCESSes

### Comment Thread 18 {#comment-18}

> Invoke the next executable tasks

Felipe Diaz: How can we handle scenarios where a task logic depends on the output from a dependent task?, for example let's say Task A depends on Task B, and task A behavior will need to know the output task B so do one action or another.

Phyllis Jin: It would be helpful if we can have some use cases

### Comment Thread 19 {#comment-19}

> Complete tasks that only require user interactions

Felipe Diaz: I like this approach, can we also mention the use case of Document uploads, in that case the task will be completed when the file is uploaded

Phyllis Jin: Sure, I'll re-phase it to Complete tasks that only require user interactions (including input and file uploads)

### Comment Thread 20 {#comment-20}

> completed a form submission or uploaded a file on LA portal

Prashant Brahme: I know this is the popular example but let's add another one for upload where a change by a business support team i.e FBI would have an impact on the flow.
👍 1

### Comment Thread 21 {#comment-21}

> Graph Execution

Shrikant Nigam: it would be good to include data model for the node as it is the crux of your solution.
👍 1

how would updates to dependencies for nodes be handled such that currently executing workflows are not affected?

Phyllis Jin: We had an offline discussion about the dependency change last week. Sorry I forgot to include that in the doc. We could save a snapshot of the graph once it's been created at the first time. So for the following invocation, we should always refer to the snapshot unless client created a new version.

However, we are still evaluating if it's worthwhile to have the snapshot, as the update frequency is also low.

### Comment Thread 22 {#comment-22}

> dependencyClass

Prashant Brahme: I think we might also want to know the dependency the other way round. For edits. Let's discuss.

### Comment Thread 23 {#comment-23}

> @Dependency(dependencyClass = SorApproval.class)  public void setSorApprovalStatus(final String sorApprovalStatus) {      this.sorApprovalStatus = sorApprovalStatus;  }

Prashant Brahme: Open question: How will something like this be handled for another graph where a given dependency defined in a task node is not required?


### Other Comments

> Thread 1

Phyllis Jin: Magnum has fixed dependency edges, and we want to explore an option to have dynamic graphs.

---

> Thread 2

Felipe Diaz: TaskManager will invoke the @RunMethod of the registered class for each node, is that correct? Is correct to say we need a mapping or something like NodeName -> NodeClass ?

Phyllis Jin: Yes

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | XVUaA1gibdMq |
| Quip doc | 0obcAJrGvbOb |
| Package | ConsumablesMagnumFramework |
| Package | LaunchAccelerationTaskExecutionGraphLibrary |
| Wiki page | KevinLiao/2018/MagnumFramework/ |
| Wiki page | Search_Infra_CX/Internal/HowToBuildMagnumGraphDiagram/ |
| Wiki page | PDL/ |
| Wiki page | DCCS/LaunchAcceleration/Designs/LA_Task_Invocation_Strategy |
| SIM | HERD-16561 |
