# LaunchAccelerationDataManagementService

| Field | Value |
|---|---|
| What it is | Launch Acceleration Data Management service (LADMS): a Java Coral Lambda service behind API Gateway |
| Project | Dynamic BRD |
| Language / build | Java 17 (Brazil Gradle, CoralLambdaEndpoint, Dagger) |
| Created | 2024-04-29 |
| Last commit | 2026-12-01 (aaeff28c, on branch bespokeExecutor); mainline: 2026-12-01 (9f33a7dd) |
| Branches | mainline, agenticWorkflow, bespokeExecutor, deloke, t2, test (deprecated: back, bespokeExecutor) |
| Owners | Bindle LaunchAccelerationApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | LaunchAccelerationDataManagement/development (primary, 1.0.4597.0 from mainline 9f33a7dd) |
| Pipelines | LaunchAccelerationDataManagement (named in README) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
The package holds the Launch Acceleration Data Management service. It runs on Lambda through CoralLambdaEndpoint and is fronted by API Gateway. The API Gateway definition is built from the Smithy model in LaunchAccelerationDataManagementServiceModel. Activities hold the business logic. LambdaMain builds a LambdaEndpoint that converts API Gateway proxy requests into Coral requests. Activities cover launch inputs (create, get, update, submit, clone, delete), launch summaries, wave launches, workflow status, page components, feature detail, launch recommendations and BRD extraction triggering.

## Layout
```
.
  .crux_dry_run_build  .crux_template.md  .gitignore  AGENTS.md  AUTOSDE.yaml
  Config  README.md  build.gradle.kts  checkstyle.xml  lombok.config  settings.gradle.kts
configuration/aws_lambda
configuration/brazil-config
src/main/java/com/amazon/launchaccelerationdatamanagementservice/
  LambdaMain.java
  activity/ brdextraction/ bulkupdateworkflowstatus/ clonelaunchinput/ config/ constants/
  createuploadurl/ dagger/ dataproviders/ (featureadoption, paymentmethods)
  deletelaunchinput/ deletewavelaunch/ executetask/ externallink/ getlaunchdocuments/
  getlaunchinput/ getlaunchsummary/ getpagecomponents/ getwavelaunchsummary/
  launchinputcreator/ listener/ replicator/ (clientinput, wavelaunch)
  submitlaunchinput/ updatelaunchinput/ updateworkflowstatus/ util/ validation/
  workflowstatushandlers/
src/test
```

## Key files
| Path | What it does |
|---|---|
| src/main/java/com/amazon/launchaccelerationdatamanagementservice/LambdaMain.java | Lambda entry point; builds the Coral LambdaEndpoint |
| .../activity/CreateLaunchInputActivity.java | Coral activity for create-launch-input (also a Console variant) |
| .../activity/GetLaunchInputActivity.java | Coral activity for get-launch-input |
| .../activity/SubmitLaunchInputActivity.java | Coral activity for submit-launch-input |
| .../activity/UpdateLaunchInputActivity.java | Coral activity for update-launch-input |
| .../activity/GetFeatureDetailActivity.java | Feature detail activity (commits mention ACS featureInsight and onboardingBlocked) |
| .../activity/GetFeaturesActivity.java | Features list activity |
| .../activity/GetPageComponentsActivity.java | Page components activity |
| .../activity/GetLaunchRecommendationsActivity.java | Launch recommendations activity |
| .../activity/ExecuteTaskActivity.java | Execute a task on a launch |
| .../activity/UpdateWorkflowExecutionActivity.java | Workflow execution update |
| .../brdextraction/BrdExtractionTrigger.java | BRD extraction trigger |
| .../dagger/AcsFeatureBrdConfigModule.java | Dagger module for ACS FeatureBrdConfig |
| .../dagger/BrdExtractionModule.java | Dagger module for BRD extraction |
| .../dagger/LambdaComponent.java | Main Dagger component |
| .../dagger/S3EventListenerComponent.java | Component for the S3 event listener |
| .../dataproviders/DataProviderFactory.java | Data provider factory |
| .../dataproviders/FeatureAdoptionConfigDataProvider.java | Feature adoption config data provider |
| .../dataproviders/FeatureRegistryDataProvider.java | Feature registry data provider |
| .../launchinputcreator/NewLaunchInputCreator.java | Creates a new launch input |
| .../launchinputcreator/CloningLaunchInputCreator.java | Creates a launch input by cloning |
| .../launchinputcreator/RecommendationLaunchInputProvider.java | Recommendation-based launch input |
| .../listener/S3EventListener.java | Listener for S3 events from an SQS queue |
| .../replicator/clientinput, replicator/wavelaunch | Replicators for client input and wave launch |
| .../workflowstatushandlers/ | Block, pause, resume and unblock handlers |
| .../validation/ClientOnboardingInputValidator.java | Validates client onboarding input |
| src/test/resources/planning/bespoke/beta-r3-plan.pdl | Fixture added on branch bespokeExecutor |

## Dependencies
Build system brazil-gradle, JDK17, BrazilGradle 7.x, Lombok 1.18.x, Dagger 2.48.x, CoralGenerator 1.2.
Runtime: CoralLambdaEndpoint 1.1, CoralModel 1.1, CoralAnnotation 1.1, log4j 2.x, Jackson-databind 2.x.
Same-project packages: LaunchAccelerationDataManagementServiceModel 1.0, LaunchAccelerationLambdaCommons 1.0, ACSFeatureBrdConfigOfflineClientWrapper 1.0, ACSFeatureRegistryConfigOfflineClientWrapper 1.0, ACSPaymentMethodsConfigOfflineClientWrapper 1.0, LaunchAccelerationClientInputValidation 1.0.
Other: DigitalProductComplianceDefinitionDaoLib 1.0, PaymentsRecommendationLibrary 1.0, AmazonConfigStoreS3DynamicRefresher 3.0, AwsJavaSdk-Sqs 2.0 (BRD extraction trigger reports events to a queue in the workflow account), CloudCoverJavaAgent 1.2.
Test: JUnit5 5.x, Mockito 5.x, hamcrest 2.x.

## README
# What?

This package contains the Launch Acceleration Data Management service running on Lambda backed by CoralLambdaEndpoint [wiki: Dev.CDO / ServiceFrameworks / CLE] and fronted by API Gateway. 

It's API Gateway definition is built from an associated Smithy model [package LaunchAccelerationDataManagementServiceModel, file model]. Smithy models can be converted into Open API 3.0 definition using the SmithyApiGatewayInternal build tool. You can read more about smithy on the builderhub builderhub page for smithy [internal link removed: builderhub.corp].

The activities are where you put your business logic and API implementation. These activities are classic Coral activities [wiki: Coral / Manual / Activities].

The package includes a `LambdaMain` which constructs a `LambdaEndpoint`. It converts the API Gateway proxy requests to Coral requests and emulates a classic Coral endpoint which has a Coral handler chain and handles the Coral requests. 

This lambda uses `Maven-com-amazonaws_aws-lambda-java-log4j2` for logs. It uses Lambda appender in `log4j2.xml`. Lambda Appender has multi line support for stack trace.
https://github.com/aws/aws-lambda-java-libs/blob/master/aws-lambda-java-log4j2/README.md

# Testing
## Using SAM to run and test APIs locally

The [AWS SAM CLI](https://github.com/aws/aws-sam-cli) is an open-source CLI tool
that helps you test and debug Lambda functions locally. If you don’t already have it,
go here to install it [AWS docs: install-sam-cli]. To use the SAM CLI with this Lambda package, first make sure
the CDK package that defines it is also in your workspace.

Go to the root of your CDK package:

```bash
cd ~/workplace/LaunchAccelerationDataManagementService/src/LaunchAccelerationDataManagementCDK/
```

Install the `@amzn/sam-local` package with the following command:

```bash
brazil-build app install @amzn/sam-local --save-dev
```

Import and use the `enableSamLocalSupport` method in the `lib/app.ts`:

```typescript
import { App } from 'aws-cdk-lib';
import { enableSamLocalSupport } from '@amzn/sam-local'; // Add this line

const app = new App();

enableSamLocalSupport(app); // Add this line
```

Build your CDK package:

```bash
brazil-build build
```

Then, go to the root of the package where your Lambda function is defined:

```bash
cd ~/workplace/LaunchAccelerationDataManagementService/src/LaunchAccelerationDataManagementService/
```

Build the runtime with SAM:

```bash
sam build -t ../LaunchAccelerationDataManagementCDK/build/cdk.out/LaunchAccelerationDataManagement-CoralCLEStack-046471611638-us-west-2-beta.template.json
```

The command above uses the template corresponding to LaunchAccelerationDataManagement's [pipeline LaunchAccelerationDataManagement] Beta account. The output of that command should look like the below:

```bash
Building codeuri: /local/home/{Username}/workplace/LaunchAccelerationDataManagementService/src/LaunchAccelerationDataManagementCDK/build/cdk.out runtime: java17 metadata: {'aws:cdk:path': 'LaunchAccelerationDataManagementService-Service-alpha/CoralLambdaEndpoint/LambdaFunction/Resource', 'aws:asset:path': '.', 'BuildMethod': 'makefile', 'aws:asset:property': 'Code'} architecture: arm64 functions: LambdaFunction
Running CustomMakeBuilder:CopySource
Running CustomMakeBuilder:MakeBuild
Current Artifacts Directory : /local/home/{Username}/workplace/LaunchAccelerationDataManagementService/src/LaunchAccelerationDataManagementService/.aws-sam/build/CoralLambdaEndpointLambdaFunctionB7C43840

...

Build Succeeded

Built Artifacts  : .aws-sam/build
Built Template   : .aws-sam/build/template.yaml

Commands you can use next
=========================
[*] Validate SAM template: sam validate
[*] Invoke Function: sam local invoke
[*] Test Function in the Cloud: sam sync --stack-name {stack-name} --watch
[*] Deploy: sam deploy --guided
```

Next, start running the APIs:

```bash
sam local start-api              
```

The output of that command would look like:

```bash
Linking authorizer skipped for route '/features/launch/create-launch-input', authorizer 'None' is unsupported or not found                                                             
Linking authorizer skipped for route '/features/launch/echo', authorizer 'None' is unsupported or not found                                                                            
Linking authorizer skipped for route '/features/launch/get-business-launches', authorizer 'None' is unsupported or not found                                                           
Linking authorizer skipped for route '/features/launch/get-business-usecases', authorizer 'None' is unsupported or not found                                                         
Linking authorizer skipped for route '/features/launch/get-compliance-definition', authorizer 'None' is unsupported or not found                                                       
Linking authorizer skipped for route '/features/launch/get-launch-input', authorizer 'None' is unsupported or not found                                                                
Linking authorizer skipped for route '/features/launch/submit-launch-input', authorizer 'None' is unsupported or not found                                                             
Linking authorizer skipped for route '/features/launch/update-launch-input', authorizer 'None' is unsupported or not found                                                             
Mounting LambdaFunction7804BD21 at http://127.0.0.1:3000/features/launch/get-business-usecases [GET]                                                                                   
Mounting LambdaFunction7804BD21 at http://127.0.0.1:3000/features/launch/submit-launch-input [POST]                                                                                    
Mounting LambdaFunction7804BD21 at http://127.0.0.1:3000/features/launch/update-launch-input [PATCH]                                                                                   
Mounting LambdaFunction7804BD21 at http://127.0.0.1:3000/features/launch/get-launch-input [GET]                                                                                        
Mounting LambdaFunction7804BD21 at http://127.0.0.1:3000/features/launch/echo [POST]                                                                                                   
Mounting LambdaFunction7804BD21 at http://127.0.0.1:3000/features/launch/get-compliance-definition [GET]                                                                               
Mounting LambdaFunction7804BD21 at http://127.0.0.1:3000/features/launch/get-business-launches [GET]                                                                                   
Mounting LambdaFunction7804BD21 at http://127.0.0.1:3000/features/launch/create-launch-input [PUT]                                                                             
You can now browse to the above endpoints to invoke your functions. You do not need to restart/reload SAM CLI while working on your functions, changes will be reflected               
instantly/automatically. If you used sam build before running local commands, you will need to re-run sam build for the changes to be picked up. You only need to restart SAM CLI if   
you update your AWS SAM template                                                              
```

Now that the API is running, you can test your local changes by hitting the endpoint using `curl` or Postman [wiki: AWS_IT_Security / AWS_External_Party_Security / Runbooks / Use_Cases / Runbook_for_secure_use_of_Postman]. For convenience, here's a sample `curl` request:
```bash
curl 'http://127.0.0.1:3000/features/launch/create-launch-input' \
  -sS --negotiate --location-trusted -u: -c ~/.midway/cookie -b ~/.midway/cookie \
  --include --request PUT \
  --header 'Amz-Mons-User: whoami' \
  --data '{"clientBusiness":"testBusiness","productType":"WebSubs","source":"LA","clientOnboardingInput":{"marketplaceName": "USAmazon", "projectName": "boatymcboatface"}}'
```
Make sure to use the correct HTTP method for each API.

**Note:** Always refresh your credentials before running the API:
```bash
ada credentials update --account={accountId} --provider=conduit --role=IibsAdminAccess-DO-NOT-DELETE --profile default --once   
```

# Additional Tips:

On MacOS, you probably need to run the following command first (see this sage post answer [internal link removed: sage]):

```bash
brazil-package-cache enable_edge_cache
```

Build `LaunchAccelerationDataManagementServiceJavaClient` into your workspace if you see this error while `brazil-build build` LaunchAccelerationDataManagementService:
```bash
> Task :cacheCoralModelIndex FAILED

FAILURE: Build failed with an exception.

* What went wrong:
Execution failed for task ':cacheCoralModelIndex'.
> Java returned: 1

```

Set up your `~/.aws/config` with default region before running `sam local start-api`
```bash
[default]
region=us-west-2
```

Or add region param in command pointing to the target region
```bash
sam local start-api --region us-east-1
```

Otherwise, you may see `ResourceNotFoundException` e.g.
```bash
ResourceNotFoundException: Requested resource not found (Service: DynamoDB; Status Code: 400; Error Code: ResourceNotFoundException)

```


## Using personal stack to test s3 event listener locally

`S3EventListener` is consuming messages from a SQS queue which gets updated on any file change in S3 bucket. Testing this locally 
requires creating resources in stacks `ClientDocumentStoreStack` and `ClientInputStack`. 

Step 1: Update the `lib/app.ts` file in `LaunchAccelerationDataManagementCDK` with following code:
```typescript
const pipeline = new LaunchAccelerationDataManagementPipeline(app, 'Pipeline');
const personalAwsAccount = 'personal-aws-accountId';
const personalBootstrapStack = BootstrapStack.personalBootstrap(app, {
account: personalAwsAccount,
region: 'us-west-2',
disambiguator: 'userName',
});

const clientDocumentStoreStack = new ClientDocumentStoreStack(app, 'ClientDocumentStoreStack-userName', {
        env: personalBootstrapStack.deploymentEnvironment,
        stage: Stage.Beta,
        });

const clientInputStack = new ClientInputStack(app, 'ClientInputStack-userName', {
env: personalBootstrapStack.deploymentEnvironment,
});
```

Step 2: Fetch aws credentials for your personal aws account locally 
```bash
ada credentials update --account={personal-aws-accountId} --provider=conduit --role=IibsAdminAccess-DO-NOT-DELETE --profile default --once
```
 
Step 3: Create the cloudformation stacks 
```bash
brazil-build bootstrap
brazil-build cdk deploy ClientDocumentStoreStack-userName
brazil-build cdk deploy ClientInputStack-userName
```

Step 4: Upload a new file in S3 bucket under correct folder (/LA(Regen)/businessName/marketplaceName/taskId/) with correct file name (fileName_fileType_versionNumber) and validate your changes.

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-12-01 | deloke | 9f33a7dd | feat(create-launch): copy businessId from the console request to the create-launch request |
| 2026-11-27 | deloke | cd419072 | feat(recommendations): Ask Parker reads a bundle's digital product's history too |
| 2026-11-24 | deloke | 77a38f02 | feat(prefill): prefill every new launch from the business's exact history |
| 2026-11-23 | deloke | ef49b435 | feat(recommendations): pass the per-launch predicate to the recommendation engine |
| 2026-11-20 | saichinu | 413917a5 | Return 400 instead of 500 when page components input is invalid |
| 2026-11-19 | jianyume | 149a020f | Write wave shared submits to every child, advance only in-progress ones |
| 2026-11-18 | nvchinta | 5ca017d0 | feat(feature-detail): return onboardingBlocked from ACS in GetFeatureDetail |
| 2026-11-10 | nvchinta | ade96665 | feat(feature-hub): block duplicate FeatureHub launches of the same feature |
| 2026-11-10 | nvchinta | 18a24701 | feat(feature-hub): Support FEATURE_HUB source for Feature Hub launches |
| 2026-11-03 | saichinu | 07c33bd8 | feat(feature-detail): Return featureInsight from ACS in GetFeatureDetail |
| 2026-11-03 | nvchinta | 298d9216 | feat(acs): drop country from feature-adoption workflow name lookup |
| 2026-11-02 | jianyume | 4d94edba | feat(asana): dashboard link for ASANA tasks |
| 2026-11-02 | nvchinta | 689f0826 | feat(acs): send ANY country code for FeatureRegistryConfig and FeatureBrdConfig lookups |
| 2026-10-27 | sindhugi | 140352dd | feat(payment-methods): Add ACS payment methods data provider |
| 2026-10-19 | siyizhan | bac3647a | Map ACS FeatureBrdConfig props into GetPageComponents UIComponent props |
| 2026-10-08 | deloke | 13b157c1 | Prefill new launches from the business's existing launches |
| 2026-10-07 | hankaizy | 0209d004 | Add a metadata-only workflow execution write, and the execution id to BRD extraction events |
| 2026-10-06 | hankaizy | ca50f5bb | BRD Extraction Agent integration with LADMS |
| 2026-10-01 | patlsara | a407a179 | updating the getLauchSummary to add lastUpdatedTime |
| 2026-09-30 | hankaizy | 5057af4a | Report BRD extraction as in progress when the agent is triggered |

## Links found
| Kind | ID or name |
|---|---|
| Package | LaunchAccelerationDataManagementServiceModel |
| Package | LaunchAccelerationDataManagementCDK |
| Package | LaunchAccelerationLambdaCommons |
| Package | ACSFeatureBrdConfigOfflineClientWrapper |
| Package | ACSFeatureRegistryConfigOfflineClientWrapper |
| Package | ACSPaymentMethodsConfigOfflineClientWrapper |
| Package | LaunchAccelerationClientInputValidation |
| Pipeline | LaunchAccelerationDataManagement |
