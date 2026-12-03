# Digital Central Service Options

| Field | Value |
|---|---|
| Type | Quip document |
| ID | ITqRAJGCApcb |
| Project | Federated KB (linked) |
| Words | 795 |
| Depth | 2 |
| Found from | linked from Ub69AXYIF9hK |

## Outline

- 1. AWS Lambda with Amazon API Gateway
  - Pros
  - [💬](#comment-1)Cons
  - Node.js Performance in Lambda:
  - Estimations\(Lambda\(Java\) with Provisioned Concurrency\):
- 2. Amazon ECS with AWS Fargate
  - Pros
  - Cons
  - Java Performance in EC2
  - Recommendation\(Amazon ECS with AWS Fargate\)
- 3. Amazon EC2
  - Pros
  - Cons
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}

## Content

This document outlines the evaluation of different AWS services for building the backend service for Digital Central.
Current Requirement: Authentication service Ref: Access Control DC + LA [Quip doc g7nAAad97c7E]
​
## 1. AWS Lambda with Amazon API Gateway
### Pros
**Cost-Effective**: Pay only for the compute time you use; no charges when your code is not running.  
**Scalability**: Automatically scales with your application's demand.  
**Ease of Use**: Simplified management with no server maintenance required.  
**Integration**: Seamlessly integrates with other AWS services.
​
### [💬](#comment-1)Cons
**Cold Start**: Initial requests may experience latency due to cold starts.  
**Execution Duration Limits**: Limited to 15 minutes per execution.  
**Limited Environment Customization**: Limited control over the runtime environment.
​
### Node.js Performance in Lambda:
**Lower Cold Start Latency:** Node.js functions experience significantly lower cold start times compared to Java functions, making it more suitable for services with intermittent traffic.
**Better Performance:** Node.js runtime is more optimized for the serverless environment of Lambda, resulting in better performance and faster execution times for our service.
​
### Estimations\(Lambda\(Java\) with Provisioned Concurrency\): 
Assumptions(Similar to what we did for ECS/Fargate):
**Region**: us-west-2   
**Duration**: 730 hours per month  
**Provisioned concurrency**: 10   
**vCPU equivalent for Lambda**: 4 vCPUs  
**Memory allocation**: 8 GB  
**Execution duration per invocation**: 500ms (0.5 seconds)  
**Number of invocations per month**: 1,000,000  
**Number of regions**: 3  
**Number of stages**: 3
​
**AWS Lambda Cost Components:**
**1. Compute Cost:**
**Invocation cost**: $0.20 per 1 million requests  
**Compute cost**: $0.00001667 per GB-second
​
**2. Provisioned Concurrency Cost:**
**Provisioned concurrency cost**: $0.0000002228 per GB-second
​
**Estimated Costs:**
​
**Invocation Cost:**
For 3 regions and 3 stages:  
Invocation Cost = 1,000,000 * 3 * 3 *0.20/1,000,000 = $1.80
**Compute Cost:**
For 3 regions and 3 stages:  
Compute Cost = (0.5seconds/1000 * 8192MB) * 1,000,000 *3 * 3 * 0.00001667 = 4096 * 1,000,000 * 9 * 0.00001667 = $614.07
​
**Provisioned Concurrency Cost:**
For 3 regions and 3 stages:  
Provisioned Concurrency Cost = 10 * 8192MB * 730hours * 3600seconds * 0.0000002228 * 3 * 3   
Provisioned Concurrency Cost = 10 * 8.192GB * 730 * 3600 * 0.0000002228 * 9   
Provisioned Concurrency Cost = 10 * 8.192 * 730 * 3600 * 0.0000002228 * 9 = 145,152,000 * 0.0000002228 * 9 = $291.56
​
Total Monthly Cost for Lambda:
Total Monthly Cost = 1.80 + 614.07 + 291.56 = $907.43
​
Total Annual Cost for Lambda:
Total Annual Cost = 907.43 * 12 = $10,889.16
​
**Comparison :**
​
[💬](#comment-2)ECS Fargate:
**Annual Cost**: $6471.23(Estimates doc [Quip doc 7AckAm63QAqm: Digital Central 2025 IMR Estimates])
​
Lambda with Provisioned Concurrency:
**Annual Cost**: $10,889.16
​
## 2. **Amazon ECS with **AWS Fargate
### Pros
**Serverless Containers**: No need to manage the underlying infrastructure, eliminating the need for managing EC2 instances  
**Scalability**: Automatically scales with the application's demand.
**Isolation**: Provides isolation of different applications and services  
**Ease of Use**: Simplified container deployment and management.
​
### Cons
**Cost**: Higher cost compared to ECS with EC2 if not optimized.  
**Environment Constraints**: Limited control over the underlying infrastructure.  
**Learning Curve**: Requires some knowledge of containers and Fargate-specific concepts.
​
### Java Performance in EC2
**Robust Performance:** Java provides strong performance for applications that are always running, leveraging the JVM's optimizations and the ability to handle heavy workloads efficiently.
**Enterprise-Level Support:** Java's extensive libraries and frameworks are well-suited for building robust, scalable authentication services in an EC2 environment.
​
​
### Recommendation\(**Amazon ECS with AWS Fargate**\)
While AWS Lambda’s cold start issue can affect the performance of our authentication service, the impact can be mitigated through strategies like provisioned concurrency and warm-up techniques. For services with minimal traffic, the occasional cold start may not significantly degrade overall performance, making Lambda a viable option due to its cost-effectiveness and ease of use. However, if **consistent low-latency response **is critical, considering **Amazon ECS with AWS Fargate** or Amazon EC2 may be more appropriate despite the higher management overhead and cost.
​
## 3. Amazon EC2
### Pros
**Full Control**: Complete control over the operating system, configuration, and installed software.  
**Customizability**: Highly customizable to meet specific application needs.  
**Persistent Storage**: Can use Amazon EBS for persistent storage.
​
### Cons
**Management Overhead**: Requires management of instances, including updates and security patches.  
**Cost**: Potentially higher costs due to continuous running instances, even with minimal traffic.  
**Scalability**: Manual scaling required unless combined with Auto Scaling groups.
​
​
​
​


## Comments

### Comment Thread 1 {#comment-1}

> Cons

Sriram Thirunagari Parthasarathi: there's also maximum concurrency limit i.e 1000 I guess per region.

But I think this wouldn't apply for our usecase, but just calling it out.

Aditi Shukla: Yes, sure SriRam

### Comment Thread 2 {#comment-2}

> ECS Fargate:

Prashant Brahme: How many tasks have we assumed here?

Aditi Shukla: We assumed 10 tasks

https://quip.com/7AckAm63QAqm

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | g7nAAad97c7E |
| Quip doc | 7AckAm63QAqm |
