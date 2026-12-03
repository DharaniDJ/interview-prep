# DigitalCentralRegistryServiceCDK

| Field | Value |
|---|---|
| What it is | CDK infrastructure and self-mutating pipeline definition for the Digital Central Registry service (Coral Lambda endpoint, API Gateway, DynamoDB, S3, monitoring) |
| Project | Federated KB |
| Language / build | TypeScript CDK (cdk-build with NpmPrettyMuch, Jest) |
| Created | 2025-02-04 |
| Last commit | 2026-10-19 (5a8d660e) |
| Branches | mainline (the only branch shown in the commit log) |
| Owners | Bindle DigitalCentralRegistry; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary DigitalCentralRegistryService/development (1.0.632.0); consumed by DigitalCentralRegistryService/development |
| Pipelines | DigitalCentralRegistry (named in the README and AGENTS.md) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
This package defines the AWS infrastructure and the deployment pipeline of the Digital Central Registry service. The pipeline `DigitalCentralRegistry` has a Beta stage (us-west-2) and a Prod stage (us-east-1). Each stage deploys four stacks: DynamoDBStack, S3Stack, ServiceStack and MonitoringStack. The Lambda code comes from the DigitalCentralRegistryService package, and the API model comes from DigitalCentralRegistryModel.

## Layout
```
.crux_template.md, .gitignore, .prettierignore, .prettierrc, AGENTS.md, AUTOSDE.yaml,
Config, README.md, cdk.json, eslint.config.js, jest.config.js,
package-lock.json, package.json, tsconfig.json
lib/
  app.ts, approvalWorkflow.ts, constants.ts, devEnvironment.ts,
  monitoringStack.ts, serviceStack.ts
  database/  ddbStack.ts, ddbTable.ts
  pipeline/  pipeline.ts, pipelineStages.ts
  storage/   s3Stack.ts
test/
  Stack.test.ts
```

## Key files
| Path | What it does |
|---|---|
| lib/app.ts | CDK app entry point; creates the pipeline |
| lib/constants.ts | AWS accounts, stages, pipeline config, environment variables, cross-account ARNs |
| lib/serviceStack.ts | Coral Lambda endpoint (`RestApiCoralLambdaEndpoint`), API Gateway, IAM, auto-scaling, gradual deployment, Hydra test resources |
| lib/monitoringStack.ts | Two CloudWatch dashboards, per-operation and system alarms, and a composite alarm for pipeline gating |
| lib/approvalWorkflow.ts | Bake-time CloudWatch approval workflow step on the aggregate health alarm |
| lib/database/ddbStack.ts | DynamoDB stack with CapabilityRegistryDatabase and FederatedKbDatabase |
| lib/database/ddbTable.ts | Reusable DynamoDB table construct (TableV2 wrapper) |
| lib/storage/s3Stack.ts | S3 stack with the featured-config bucket |
| lib/pipeline/pipeline.ts | `DigitalCentralServiceRegistryPipeline` definition |
| lib/pipeline/pipelineStages.ts | Beta and Prod stage wiring: stacks, approval workflows, Hydra tests |
| lib/devEnvironment.ts | Personal dev environment setup (AGENTS.md says app.ts does not call it) |
| test/Stack.test.ts | Resource-existence tests for the DynamoDB, Service and Monitoring stacks |
| package.json | Dependencies and npm scripts |
| AGENTS.md | Architecture notes, cross-account access, caveats |

Facts from AGENTS.md: the pipeline name is DigitalCentralRegistry and the version set is DigitalCentralRegistryService/development. The service uses the Smithy RPCv2 CBOR protocol. Beta approval is a Hydra integration test, a 5-minute bake and the aggregate health alarm. Prod approval is a 5-minute bake and the aggregate health alarm, with a canary of 10% for 5 minutes. DC Auth, SSR Navbar and Mons accounts reach the API through cross-account roles.

## Dependencies
From package.json: @amzn/brazil ^2.0.4, @amzn/coral-constructs ^6.0.0, @amzn/hydra ^4.0.26, @amzn/katal-infrastructure *, @amzn/motecdk ^24.0.1, @amzn/pipelines ~4.0.151, @amzn/superstar-provisioner-cdk *, @amzn/superstar-provisioner-cdk-bootstrap *, @amzn/sim-ticket-cdk-constructs *, aws-cdk-lib ^2.57.0, constructs ^10.0.79. Dev: @amzn/sam-local ^1.0.10, jest ^29.3.1, ts-jest ^29.0.3, typescript ^5.6.3, eslint ^8.23.0, prettier ^2.7.1. AGENTS.md says the Config file lists DigitalCentralRegistryService as a build-tool dependency; the Config file itself was not read.

## README
~~~~markdown
## Welcome!

This package will help you manage Pipelines and your AWS Infrastructure with the power of CDK!

You can view this package's pipeline, DigitalCentralRegistry [pipeline DigitalCentralRegistry]

## Development

### Check out the package to your workspace

Run the following commands on your CloudDevDesktop:

```bash
brazil ws create --name DigitalCentralRegistry
cd DigitalCentralRegistry
brazil ws use \
  --versionset DigitalCentralRegistryService/development \
  --package DigitalCentralRegistryServiceCDK
cd src/DigitalCentralRegistryServiceCDK
brazil-build
```

### Testing in your personal AWS account

**Bootstrapping and deploying the development stacks**

This package follows the guide
Test With Your Personal AWS Account [internal link removed: builderhub.corp] to bootstrap and deploy this application to a personal
AWS account. The personal stacks are only synthesized when the environment variables `AWS_DEV_ACCOUNT`
and `AWS_DEV_REGION` are set, for example:

```
$ AWS_DEV_ACCOUNT=123456789012 AWS_DEV_REGION=us-west-2 brazil-build
$ AWS_DEV_ACCOUNT=123456789012 AWS_DEV_REGION=us-west-2 brazil-build cdk list
$ AWS_DEV_ACCOUNT=123456789012 AWS_DEV_REGION=us-west-2 brazil-build bootstrap <dev-bootstrap-stack>
$ AWS_DEV_ACCOUNT=123456789012 AWS_DEV_REGION=us-west-2 brazil-build cdk deploy <dev-service-stack>
```

Consider using [dotenv](https://www.npmjs.com/package/dotenv) to manage those environment variables
instead of setting them manually in your console sessions.

**Hotswap deployment**

In order for hotswap to work, you need to disable the gradual deployment feature when creating the service stack. For example:

```
const personalServiceStack = new ServiceStack(
   app,
   'Service-personal',
   {
      // this prop is false by default, only toggle it for dev environments.
      disableGradualDeployment: true,
      env: personalBootstrapStack.deploymentEnvironment,
      softwareType: SoftwareType.INFRASTRUCTURE
   }
);
```

**Caveats**

- Because CDK runs the app and synthesizes fresh templates before most operations (such as when
  deploying or comparing stacks), the environment variables `AWS_DEV_*` need to be present not just when
  synthesizing, but also when listing, deploying, or comparing the development stacks. On the other hand,
  operations on other stacks (i.e. non-development stacks) in the app don't require those environment variables.

- It's not possible to deploy two instances of `ServiceStack` in the same environment (i.e., a
  combination of account and region) because this stack exports a hard-coded CloudFormation output that
  is necessary for Hydra integration tests and load tests to work.

### Testing with SAM CLI

The AWS Serverless Application Model (SAM) CLI is an open-source CLI tool that helps you test and
debug Lambda functions locally. Check out [
our guide]([internal link removed: builderhub.corp])
on Builder Hub for the steps to integrate SAM CLI with CDK applications.

### Be aware of the service protocol

This application uses [Smithy RPCv2 CBOR protocol](https://smithy.io/2.0/additional-specs/protocols/smithy-rpc-v2.html). This
is the preferred RPC format for internal Coral services. It comes with a few gotchas, such as:

- Limited testing ability from AWS console, follow the instructions in
  Testing CLE using RPCV2 protocol [internal link removed: builderhub.corp]
  if you want to test the service manually.
- Deviation between Coral implementation and the Smithy specifications. The generated Coral client uses
  a non-recommended option of using the absolute path. This client is still compatible with the service
  thanks Coral CDK constructs always generate two API paths for each operation, following
  [Smithy's recommenations](https://smithy.io/2.0/additional-specs/protocols/smithy-rpc-v2.html#protocol-behaviors).
  Coral deliberately makes this choice to support the rare case of two services using the same service name
  under the same endpoint.

**Notes**

- This app includes managed Lambda layers such as Lambda Insights and ADOT layers. Make sure you have
  valid AWS credentials cached in your system when invoking the Lambda function with SAM CLI (you can use
  ADA [wiki: DevAccount / Docs] for this purpose). Alternatively, you can disable
  those layer usages by setting the props `enableInstrumentation` and `enableLambdaInsights` to `false`
  in your Lambda function's service stack. This is usually the `personalServiceStack` that's created in
  the previous section.

- When invoking a Lambda function with managed layers, you need to pass the `--region` flag with the
  region of the layers. For example, if the layer being used is
  `arn:aws:lambda:us-west-2:580247275435:layer:LambdaInsightsExtension`, your command should look like
  below:

  ```
  sam local invoke LambdaFunction -e echo.json --region us-west-2
  ```

## Useful links:

- [internal link removed: builderhub.corp]
- [package PipelinesConstructs, file README.md]
- [package CDKBuild, file README.md]
- [AWS docs: versions]
~~~~

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-10-19 | jinzhaof | 5a8d660e | Suppress beta alarm ticket actions; cut tickets only in prod |
| 2026-10-08 | jainrain | a9f6f2a9 | Use beta-specific GetCapabilities latency alarm threshold |
| 2026-10-05 | nvchinta | 9baf626c | Address review: P90 latency at 300 ms, 5-min datapoints, 0.2% fault rate |
| 2026-10-02 | nvchinta | 8e0b976b | Fix monitoring: real metric names, SEV3 SIM-T, lower latency threshold |
| 2026-07-28 | vibhuvt | dc4faedb | Grant registry service Lambda permission to invoke FederatedKbS3Sync for on-demand sync |
| 2026-05-12 | egbot | 7b670cd5 | chore: Generate_AGENTS_MD |
| 2026-04-23 | vibhuvt | c6d6e718 | Updating existing Dashboard for Admin Console |
| 2026-03-23 | khshort | 8b0662e8 | Updating navbar SSR assume role permissions after AWS account migration to DC service accounts. |
| 2026-03-20 | khshort | 931a3030 | Added DC navbar prod task role to assume role permissions. |
| 2026-03-12 | vibhuvt | b37da432 | Add FederatedKb DDB/S3 permissions and env vars to existing CLE Lambda |
| 2026-02-23 | khshort | f875b503 | Updated DC navbar assume role ARN after stack had to be re-created. |
| 2026-02-19 | nvchinta | f3caf181 | Grant DynamoDB DeleteItem permission to Hydra invocation role |
| 2026-02-17 | khshort | 1cc5e91f | Added standalone role for DC navbar to call APIG endpoint. |
| 2026-02-16 | nvchinta | fd7604c8 | make DCR full cicd |
| 2026-01-07 | jainrain | 086563fb | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-11-15 | egbot | 278f3b08 | chore: add files created by build |
| 2025-11-15 | egbot | 63364689 | chore: AdaptiveNpmPackageFixTypescriptErrors |
| 2025-11-15 | egbot | dc803205 | chore: PipelineUpdateTargetStaticNotes |
| 2025-11-03 | jainrain | 184caef9 | feat: add AUTOSDE.yaml file and import DA Code Review AutoSDE rules |
| 2025-08-22 | kaztahsi | f4735050 | Updating prod approval workflow |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralRegistryService |
| Package | DigitalCentralRegistryModel |
| Package | PipelinesConstructs |
| Package | CDKBuild |
| Pipeline | DigitalCentralRegistry |
