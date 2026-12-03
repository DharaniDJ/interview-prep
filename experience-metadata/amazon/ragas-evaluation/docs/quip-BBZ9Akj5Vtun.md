# Possible Approaches to Integrate RAGAS Evaluation in Approval Workflow

| Field | Value |
|---|---|
| Type | Quip document |
| ID | BBZ9Akj5Vtun |
| Project | RAGAS gate |
| Words | 1142 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Summary
- [💬](#comment-1)Current Documentation Flow
- [💬](#comment-3)Proposed Approaches Analysis
  - [💬](#comment-4)1. Separate Service Documentation package from Ingestion Pipeline
  - 2. [💬](#comment-8)Manual Approval Workflow in Ingestion Pipeline
  - [💬](#comment-9)3. Post-Ingestion Evaluation in Step Function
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

## Content

## Summary
This document outlines approaches to integrate **\*\*RAGAS Evaluation\*\*** (a framework for evaluating Retrieval-Augmented Generation systems) into the DigitalCentralDataIngestionJavaLambda pipeline to ensure documentation quality before it impacts the Parker AI assistant responses.
​
## [💬](#comment-1)Current Documentation Flow
1. **Documentation Source**: The **DigitalAccelerationDocumentation** package contains service documentation (markdown files, metadata)  
2. **Deployment Mechanism**: CDK's **BucketDeployment** construct (currently [💬](#comment-2)commented out) automatically syncs documentation files from the package to S3  
3. **Storage**: Documentation files are deployed to the **rawAssetDataStore** S3 bucket  
4. **Processing Trigger**: When new objects are created in S3, the **IngestionManagerLambda** receives S3 events and starts the ingestion workflow  
5. **End Result**: Processed documentation becomes available to Parker AI assistant for answering user queries
​
## [💬](#comment-3)Proposed Approaches Analysis
### [💬](#comment-4)1. Separate Service Documentation package from Ingestion Pipeline
* Create a new documentation pipeline that runs ragas evaluation as an approval step
* When developers merge documentation changes, the pipeline runs ragas evaluation to check quality
* If the evaluation passes, the documentation pipeline triggers the ingestion pipeline to [💬](#comment-5)deploy using codepipeline
* During deployment, CDK BucketDeployment checks for file changes and uploads only the different files to RawAssetDataStoreBucket
* Then IngestionManagerLambda sees the new S3 objects and starts the ingestion workflow
**Pros**
* Won't block[💬](#comment-6) ingestion pipeline whenever the evaluation fails.
**Cons**
* More pipelines to manage and [💬](#comment-7)both pipelines need to deploy whenever service documentation changes happen.
### 2. [💬](#comment-8)**Manual Approval Workflow**** in Ingestion Pipeline**
* Keep approval workflow in ingestion pipeline with manual intervention when needed
* On-call checks the documentation and evaluation results and can revert commits from service documentation package when needed.
**Pros**
* Uses existing pipeline
**Cons**
* Breaks automation with manual bottlenecks
* Delays from manual review process
* Doesn't scale with service documentation update frequency
### **[💬](#comment-9)3. Post-Ingestion Evaluation in Step Function**
* Have this evaluation lambda in the ingestion workflow stack as one of the step function
* If the evaluation fails, desync the documentations.
**Pros**
* Wont be blocking the pipeline
**[💬](#comment-10)Cons**
* There would be a delta between what the service documentation website and search showing vs Parker responses
* Inconsistent information across systems
Reference:
* [AWS docs: aws-cdk-lib.aws_events_targets-readme]
* [AWS docs: aws-cdk-lib.aws_s3_deployment-readme]
* [AWS docs: aws-cdk-lib.aws_s3_deployment.BucketDeployment]
* [package DigitalCentralDataIngestionJavaLambdaCDK, file lib/stacks/s3/rawAssetDataStoreStack.ts]
* [pipeline DigitalCentralDataIngestionJavaLambda]


## Comments

### Comment Thread 1 {#comment-1}

> Current Documentation Flow

Daniel Saw: High level comment - If we plan on having RAGAS for WIKIs and other sources in the future, would it make sense to go with RAGAS evaluation in the step function? 

Is the reason why we're doing it as a pipeline step because of service documentation?
👍 1

### Comment Thread 2 {#comment-2}

> commented out

Phyllis Jin: what does this mean?

Vaibhav Tyagi: right now we are not ingesting service documents. As we had blocked the pipeline. But going to unblock it now: CR-227755254

Dharani Chinta: right now, all service documents are not ingested in beta. we want to run this evaluation before promoting this changes to the prod.

[package DigitalCentralDataIngestionJavaLambdaCDK, file lib/stacks/s3/rawAssetDataStoreStack.ts L74]

### Comment Thread 3 {#comment-3}

> Proposed Approaches Analysis

Rainy Jain: What is the problem we are trying to solve here?

Daniel Saw: Service Doc package coupled in this pipeline - [pipeline DigitalCentralDataIngestionJavaLambda] could block code changes for the actual ingestion java lambdas/CDK when external teams commit bad changes which fails RAGAS eval in the pipeline step

Dharani Chinta: we want to Integrate ragas evaluation as workflow step to validate documentation quality and prevent poor-quality content from reaching Parker AI responses.

### Comment Thread 4 {#comment-4}

> 1.  Separate Service Documentation package from Ingestion Pipeline

Phyllis Jin: What is the expected step to coordinate deployment between 2 pipelines?

Even with separate pipeline, there are multi-teams contributing to the DCDocumentations, do we care if one team failed the evaluation and blocked other teams?

Vaibhav Tyagi: i think we can just rollback the commit which failed the evaluation and let other commit go through the pipeline rather than blocking the pipeline

### Comment Thread 5 {#comment-5}

> deploy using codepipeline

Vaibhav Tyagi: how? can you elaborate?

Dharani Chinta: included in the reference.

[AWS docs: aws-cdk-lib.aws_events_targets-readme]

### Comment Thread 6 {#comment-6}

> ingestion pipeline

Phyllis Jin: Does ingestion pipeline need RAGAS evaluation too?

is it blocking ingestion pipeline or ingestion workflow?

### Comment Thread 7 {#comment-7}

> both pipelines need to deploy

Phyllis Jin: Why ingestion pipeline needs deployment if service documentation pipeline deployed?
👍 1

Is ingestion pipeline the physical pipeline or the data pipeline we build on AWS?

Dharani Chinta: so the ingestion pipeline needs deployment because the BucketDeployment construct only runs during CDK deployment. and during BucketDeployment it checks the changes in the documentation packages and uploads the objects to rawasset bucket

Phyllis Jin: I thought we created a new pipeline, and the BucketDeployment construct will be migrated to that CDK as well

### Comment Thread 8 {#comment-8}

> Manual Approval Workflow

Phyllis Jin: FullCD is the goal :)
👍 1

Rainy Jain: +1 lets not depend on manual approvals.

### Comment Thread 9 {#comment-9}

> 3. Post-Ingestion Evaluation in Step Function

Daniel Saw: If we go with this approach, i have some suggestions. 

1. (Already mentioned) Upon RAGAS failure, we will desync 

2. (New) Send email notifications to appropriate team to notify that recent commits have failed eval and will not be used for Parker RAG

Rainy Jain: The reason for Ragas failure may or may not depend on changes by new teams, example if their document is accurate as a standalone doc but reduces the recall for our ground truth data set the action will be on us to modify relevancy thresholds and not on the team to update the document.

### Comment Thread 10 {#comment-10}

> Cons

Daniel Saw: Should the commit also be rolled back?

Dharani Chinta: If we have evaluation as a stepfunction, and if the evaluation step fails, we can raise a ticket and have those commits be rolled back

## Links found

| Kind | ID or name |
|---|---|
| CR | CR-227755254 |
| Package | DigitalCentralDataIngestionJavaLambdaCDK |
| Pipeline | DigitalCentralDataIngestionJavaLambda |
