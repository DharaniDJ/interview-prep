# SPIKE: Deploying RAGAS Evaluation as an Approval Workflow

| Field | Value |
|---|---|
| Type | Quip document |
| ID | SbgKAtVAPVgw |
| Project | RAGAS gate |
| Words | 1881 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Overview
- Approach 1: AWS Lambda \(❌ Not Suitable\)
  - Lambda Implementation \(zip + layers\) Challenges
- Approach 2: Lambda + Test-Based Evaluation \(⚠️ Reconsidered\)
  - Proposed Architecture
  - Limitations
- Approach 3: Use Container Images \(✅ [💬](#comment-3)Recommended\)
  - CDK Implementation
  - Advantages
  - Disadvantages
- Approach 4: ECS \(Fargate\) Service
  - Example Flow
  - Example Hydra Flow
  - Conclusion
- [💬](#comment-8)Final Recommendation
- References
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}
  - Comment Thread 5 {#comment-5}
  - Comment Thread 6 {#comment-6}
  - Comment Thread 7 {#comment-7}
  - Comment Thread 8 {#comment-8}
  - Other Comments

## Content

## Overview
This document explores different approaches to deploy RAGAS evaluation to use in approval workflows.
​
## Approach 1: AWS Lambda \(❌ Not Suitable\)
Initially attempted to deploy using AWS Lambda due to its serverless nature and easy API Gateway integration.
### Lambda Implementation \(zip + layers\) Challenges
* **Size Limitations**
* Lambda has a 250MB unzipped deployment limit
* Current bundle size is ~**345MB unzipped**, which **exceeds the limit**.
* **If we attempt to deploy the complete RAGAS evaluation within the Lambda, including dependencies such as `ragas`, `pandas`, `numpy`, and `datasets`, the deployment will always hit this size issue.** Even when moving some libraries into layers, the combined unzipped size still breaches the limit.
* **This means that Lambda cannot reliably host the full evaluation logic and dependencies together — packaging will consistently fail.**
# Failed attempts with lambda-transform.yml
archive_system_regex_exclude:
 * .*pandas.*
 * .*numpy.*
 * .*pyarrow.*
* **Native/binary deps & metadata:** wheel `.dist-info` and hidden files (e.g., `tqdm/\_tqdm\_pandas.py`) are easy to accidentally exclude with archive regex rules; results in init-time crashes (e.g., `datasets` reading `pandas` version).
* **Cold start weight:** heavy imports at init worsen latency, even when it deploys.
**Conclusion:** 🚫 **Not suitable** for this use case.
If we try to deploy the entire RAGAS evaluation in Lambda, the package size will consistently exceed the allowed 250MB limit. The combination of size restrictions, fragile packaging rules, and poor cold start performance makes this approach unworkable.
## Approach 2: Lambda + Test-Based Evaluation \(⚠️ Reconsidered\)
In this approach, the **Evaluation Data Lambda** is responsible only for [💬](#comment-1)**data collection**, while the actual evaluation is shifted to **test execution \(Hydra tests on Fargate\)**.
### Proposed Architecture

```
 Hydra Test (Evaluation on Fargate) -> Evaluation Data Lambda → S3 (Store Q/A, GroundTruth, Context Chunks)
```
**I****mplementation Details**
* [💬](#comment-2)Lambda saves:
 * Questions
 * Answers
 * Ground truth
 * Context chunks  
 …into S3.
* Hydra tests (running on **Fargate as compute engine**) fetch this data and perform evaluation.
* Dependencies like `pandas`, `datasets`, `ragas` are not bundled with Lambda → avoiding size limit issues.
* **Evaluation logic stays at the test level, consistent with integration testing best practices.**
**Hydra Run Defination**

```
runDefinition: {  
    SchemaVersion: '1.0',  
    SchemaType: 'HydraCustom',  
    HydraParameters: {  
    Runtime: 'python3.9',  
    Handler: 'handlers.handler',  
    EntryPoint: 'fargate/entry_point_python_39.sh',  
    ComputeEngine: 'Fargate',  
    MemorySize: 2048,  
    CpuUnits: 256,  
    Timeout: 3600,  
    },  
    HandlerParameters: {  
    PythonTestPackage: testPackage,  
    },  
    EnvironmentVariables: {  
    Stage: computeEnvironment.stage,  
    REGION: computeEnvironment.region,  
    ACCOUNT_ID: computeEnvironment.accountId,  
    },  
},
```
**Advantages**
* Small, lightweight Lambda
* Offloads heavy dependencies to test environment
* Aligns with best practices: integration tests perform evaluation logic
* Works seamlessly with Hydra/Fargate setup
### Limitations
* **Not future-proof** for ingestion pipelines. When console registry document ingestion triggers Step Functions, Hydra tests will not fit the workflow.
* Tight coupling of evaluation to test runs limits flexibility.
**Conclusion**:
Initially recommended, but deprioritized. Not a good fit for long-term ingestion workflows.
## Approach 3: Use Container Images \(✅ [💬](#comment-3)Recommended\)
Container-based Lambdas allow bundling all RAGAS dependencies (pandas, numpy, datasets, etc.) into an image up to **10GB**, removing packaging issues. Evaluation logic runs fully within the Lambda.
​
**Why Container Image Approach?**
* **Solves Size Limitation Issues**

```
// Supports large dependencies without complex layer management  
const ragasEvaluation = new DockerImageFunction(this, 'RagasEvaluation', {  
  code: LambdaImageAsset.fromBrazil({  
    brazilPackage: BrazilPackage.fromString('RagasEvaluation-1.0'),  
    componentName: 'EvaluationLambda',  
  }),  
  memorySize: 4096,  
  timeout: Duration.minutes(15),  
});
```
 * Container-based Lambdas support up to **10GB images**, compared to the **250MB unzipped limit** of zip/layer Lambdas.
 * This means we can package **RAGAS, pandas, numpy, datasets, and all other heavy dependencies** without worrying about deployment failures.
 * **Unlike Approach 1, we could host the complete RAGAS evaluation logic directly inside the Lambda.**
* **Maintains Serverless Benefits**
 * Keeps serverless scaling
 * Pay-per-use pricing model
 * Simpler than full container services
### CDK Implementation

```
export class RagasEvaluationStack extends Stack {  
  constructor(scope: Construct, id: string, props?: StackProps) {  
    super(scope, id, props);  
  
    // Create Lambda function from container image  
    const evaluationLambda = new DockerImageFunction(this, 'RagasEvaluation', {  
      code: LambdaImageAsset.fromBrazil({  
        brazilPackage: BrazilPackage.fromString('RagasEvaluation-1.0'),  
        componentName: 'EvaluationLambda',  
      }),  
      memorySize: 4096,  
      timeout: Duration.minutes(15),  
      environment: {  
        LOG_LEVEL: 'INFO',  
      }  
    });  
}
```
### Advantages
* Solves size limitation issues.
* Supports bundling the full evaluation stack directly.
* Maintains **serverless benefits** (scaling, pay-per-use).
* Decouples evaluation from Hydra tests, enabling Step Functions and ingestion workflows.
* Future-proof: suitable for both testing and ingestion contexts.
### Disadvantages
* [💬](#comment-4)[💬](#comment-5)Higher cold start times with large container images
* [💬](#comment-6)[💬](#comment-7)Larger container images may increase storage and deployment costs
**Conclusion**:  
 ✅ Container-based Lambdas provide the right balance of scalability, packaging flexibility, and operational simplicity for long-term workflows
## Approach 4: ECS \(Fargate\) Service
Another option is to host RAGAS evaluation using **Amazon ECS \(with Fargate as the compute engine\)** instead of a Lambda function.
​
👉 **Note:** A POC was **not implemented** for this approach.
​
**Architecture**
* ECS Task Definition runs a containerized RAGAS evaluation service.
* Hydra tests invoke ECS tasks directly using the AWS SDK (`boto3.run\_task`) or orchestration tools like Step Functions or SQS.
* Results are stored in S3 for Hydra to validate against expected metrics.
### Example Flow
* Hydra test triggers an ECS task using `ecs.run\_task`.
* The ECS task runs the RAGAS evaluation container.
* Evaluation results are written to S3.
* Hydra test reads from S3 and performs assertions.
**Advantages**
* **No Size Limitations** – ECS containers can bundle all dependencies.
* **Stable Long-Running Service** – suitable for frequent/large evaluation jobs.
* **Performance Control** – fine-grained CPU/memory resource allocation.
* **Consistent Runtime** – avoids cold starts entirely.
**Disadvantages**
* **Operational Overhead \(moderate\)** – requires managing task definitions, IAM roles, VPC configuration, and container builds, but much less overhead than running an always-on service.
* **Cost** – always-on compute may be more expensive than Lambda’s pay-per-use model.
* **Complexity** – requires ECS setup, networking, security, and scaling policies.
### Example Hydra Flow
* Hydra test calls ECS with `boto3.run\_task` → ECS spins up a Fargate task with the RAGAS evaluation container → Task runs evaluation → Results are stored in S3 for Hydra test to validate.
### Conclusion
⚖️ ECS is well-suited for long-running, dependency-heavy evaluations. It avoids Lambda’s size and timeout issues and provides resource flexibility, but comes with higher operational complexity and cost compared to Lambda-based approaches.
## [💬](#comment-8)Final Recommendation
* **Approach 3 \(Lambda container image\)** → **Preferred**. Supports ingestion + testing, flexible, serverless**.**
* **Approach 4 \(ECS service\)** → **Consider when evaluations are frequent, require more compute, or need flexibility beyond Lambda.**
* **Approach 2 \(Lambda + test-driven evaluation on Fargate Hydra\)** → ❌ No longer recommended for ingestion pipelines.
* **Approach 1 \(Lambda with layers\)** → ❌ **Not suitable** due to size and stability issues.
## References
* Digital Central: Model Evaluation Results [Quip doc VYrkAOBc8Lg3: Digital Central Model Evaluation Results]
* Lambda size limit troubleshooting [wiki: FPDS / UBX / PrivacyTech / Products / FPDS / Registration / lambda_size_troubleshooting]
* Creating Python Lambdas at Amazon \(including using Pandas and NumPy\) [wiki: BrazilPython3 / PythonLambdaLibsCourse]
* Deploy Lambda function using container image  [internal link removed: docs.hub]
* Lambda Code Size Limit [internal link removed: docs.hub]
* Reduce\_Lambda\_BATS\_artifact\_size [wiki: Infosec / Amazon_Information_Security / DefSec / DevEng / OrchestrationAndAutomation / Runbooks / Development / Reduce_Lambda_BATS_artifact_size]
​
**Meeting Minutes – Sept 26th Alignment**
* **Decision**: Move forward with **two Lambdas**:
 * **Evaluation Data Lambda** – Collects and stores questions, answers, ground truth, and context chunks in S3.
  * This Lambda will live under the **DigitalCentralGenAIAssistant** package.
 * **RAGAS Evaluation Lambda** – Invokes the Evaluation Data Lambda, runs RAGAS evaluation, computes metrics, and asserts against recommended thresholds.
  * This will be in **DigitalCentralGenAIEvaluationLambda**, as future evaluations may evolve and we want flexibility in managing new evaluation approaches.
* **Hydra tests no longer the main executor**:
 * Hydra tests are not suitable for ingestion workflows (e.g., console registry document ingestion, which invokes Step Functions).
 * RAGAS evaluation must live in a Lambda for broader applicability beyond testing.
* **API Gateway removed from scope**:
 * Invocation is handled by Step Functions or Hydra directly.
 * API Gateway’s 29-second timeout is no longer relevant.
* **Future-proofing**:
 * Architecture aligns with ingestion pipelines.
 * Step Functions → triggers Lambdas → handles evaluation seamlessly.
 * Package separation ensures we can swap in or extend evaluation logic as the domain evolves.


## Comments

### Comment Thread 1 {#comment-1}

> data collection

Rainy Jain: Can you specify which data needs to be collected

Dharani Chinta: In this approach, the evalation data lambda save Question, answer, ground_truth and context to s3. we call this lambda from the integration test and read the s3 content and call evaluation() method

### Comment Thread 2 {#comment-2}

> Lambda saves:

Rainy Jain: i believe they are already stored in S3/DDB data store. Not sure how lambda compute is helping here. If fargate is doing the evaluations can it also directly retrieve data from the stores?

Dharani Chinta: we have an s3, which stores the ragas evaluation metrics for all the 15 queries.

Rainy Jain: Why can't fargate directly query S3?

### Comment Thread 3 {#comment-3}

> Recommended

Rainy Jain: Both approach 2 and 3 are marked as recommended

Phyllis Jin: Based on the effort, I think we should implement Option3 instead of option2?

Bring up a Fargate service would take more time

Rainy Jain: +1

### Comment Thread 4 {#comment-4}

> Higher cold start times with large container images

Phyllis Jin: Do we have requirement on latency?

### Comment Thread 5 {#comment-5}

> Higher cold start times with large container images

Phyllis Jin: Do we have requirement on latency?

### Comment Thread 6 {#comment-6}

> Larger container images may increase storage and deployment costs

Phyllis Jin: comparing with maintaining a Fargate service?

Rainy Jain: Have we estimated the cost? Large is ambiguous

Dharani Chinta: haven't estimated the cost, will be adding that post review

Phyllis Jin: FYI: Fargate service has to manage to container image as well

### Comment Thread 7 {#comment-7}

> Larger container images may increase storage and deployment costs

Phyllis Jin: comparing with maintaining a Fargate service?

Rainy Jain: Have we estimated the cost? Large is ambiguous

Dharani Chinta: haven't estimated the cost, will be adding that post review

Phyllis Jin: FYI: Fargate service has to manage to container image as well

### Comment Thread 8 {#comment-8}

> Final Recommendation

Rainy Jain: The solutions discussed above revolve around use of Lambda which is unclear from the requirements. It can be a potential solution but please specify how we landed on using a lambda.

Nitish Sekar: We had this discussion at some point before, but highlight that any solution we implement now should be in a state such that the data ingestion pipeline (from the console registry) could leverage it in the future. This should impact your recommendation (which make approach 3 more suitable than 2)

Rainy Jain: Which is clear from overview : This document explores different approaches to deploy RAGAS evaluation to use in approval workflows. My question is more on the solution and stickiness on Lambda as compute choice for most solutions.


### Other Comments

> Thread 1

Phyllis Jin: Can you elaborate little bit more on how to run the CLI?

---

> Thread 2

Rainy Jain: Connecting one compute with other is not clear. Is this decision only for responsibility segregation?

---

> Thread 3

Phyllis Jin: Is calling through API gateway a requirement?

Dharani Chinta: No its not a requirement. I initially wanted to have an API to use it from the Hydra test. Since we can directly invoke the lambda, we dont need an API gateway

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | VYrkAOBc8Lg3 |
| Wiki page | FPDS/UBX/PrivacyTech/Products/FPDS/Registration/lambda_size_troubleshooting |
| Wiki page | BrazilPython3/PythonLambdaLibsCourse |
| Wiki page | Infosec/Amazon_Information_Security/DefSec/DevEng/OrchestrationAndAutomation/Runbooks/Development/Reduce_Lambda_BATS_artifact_size |
