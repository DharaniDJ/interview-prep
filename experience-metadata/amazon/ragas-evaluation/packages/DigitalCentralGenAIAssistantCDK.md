# DigitalCentralGenAIAssistantCDK

| Field | Value |
|---|---|
| What it is | TypeScript CDK package that defines the Digital Central GenAI Assistant (Parker) infrastructure and its deployment pipeline |
| Project | Federated KB / RAGAS gate |
| Language / build | TypeScript CDK (NpmPrettyMuch, package @amzn/digital-central-gen-ai-assistant-cdk) |
| Created | 2025-03-25 |
| Last commit | 2026-10-22 (974315ef) |
| Branches | demo\_test, mainline, parker, simQuery-integ |
| Owners | owner bisib, team DA-Launch-Acceleration, bindle DigitalCentralGenAIAssistant |
| Version sets | DigitalCentralGenAIAssistant/development |
| Pipelines | DigitalCentralGenAIAssistant (named in the README) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Holds the CDK code for the Parker backend: Lambda service stack, feedback and history service stacks, DynamoDB conversation and feedback tables, Bedrock stacks (guardrails, model invocation logging), OpenSearch, VPC, evaluation stacks, monitoring dashboards and the Bedrock AgentCore MCP gateway with gateway interceptor. It also defines the deployment pipeline (CDK DeploymentPipeline with code review verification and Gordian Knot scanner approvals, self-mutating) and personal stacks watching the Beta stage in us-west-2. The Lambda code itself is in DigitalCentralGenAIAssistant.

## Layout
```
/ : .crux_template.md, .eslintrc.cjs, .gitignore, .prettierignore, .prettierrc, AUTOSDE.yaml, Config, README.md, cdk.json, package-lock.json, package.json, tsconfig.json
lib/ : VpcStack.ts, app.ts, bedrockGuardrailsStack.ts, bedrockModelInvocationLogging.ts, bedrockStack.ts, constants.ts, env.ts, feedbackServiceStack.ts, historyServiceStack.ts, monitoringStack.ts, openSearchStack.ts, personalStacks.ts, runtime.ts, serviceStack.ts
lib/custom-resource/ : index-custom-resource-handler.ts
lib/database/ : conversationStack.ts, ddbTable.ts, feedbackStack.ts
lib/evaluation/ : evaluationDataStack.ts, evaluationStack.ts
lib/mcp/ : agentCoreGatewayStack.ts, gatewayInterceptorStack.ts
lib/mcp/agentcore/
lib/pipeline/ : pipeline.ts, pipelineStages.ts
```

## Key files
| Path | What it does |
|---|---|
| lib/app.ts | CDK app: creates the pipeline and PersonalStacks watching the Beta stage |
| lib/pipeline/pipeline.ts | DigitalCentralGenAIAssistantPipeline (DeploymentPipeline, version set, approvals, autobuild and autopublish packages) |
| lib/pipeline/pipelineStages.ts | Pipeline stages |
| lib/constants.ts | Pipeline configuration and stage names |
| lib/serviceStack.ts | Lambda service stack |
| lib/feedbackServiceStack.ts | Feedback service stack |
| lib/historyServiceStack.ts | History service stack |
| lib/database/conversationStack.ts, feedbackStack.ts, ddbTable.ts | DynamoDB tables |
| lib/bedrockStack.ts | Bedrock resources |
| lib/bedrockGuardrailsStack.ts | Bedrock guardrails |
| lib/bedrockModelInvocationLogging.ts | Bedrock model invocation logging |
| lib/openSearchStack.ts, lib/custom-resource/index-custom-resource-handler.ts | OpenSearch and index custom resource |
| lib/VpcStack.ts | VPC |
| lib/monitoringStack.ts | Monitoring and dashboards |
| lib/evaluation/evaluationStack.ts, evaluationDataStack.ts | Evaluation stacks |
| lib/mcp/agentCoreGatewayStack.ts | AgentCore MCP gateway stack |
| lib/mcp/gatewayInterceptorStack.ts | MCP gateway interceptor stack |
| lib/personalStacks.ts | Personal stacks setup |

## Dependencies
```
{
  "name": "@amzn/digital-central-gen-ai-assistant-cdk",
  "version": "1.0.0",
  "private": true,
  "license": "UNLICENSED",
  "main": "dist/lib/app.js",
  "types": "dist/types/app.d.ts",
  "scripts": {
    "clean": "rm -rf build dist cdk.out node_modules",
    "lint": "eslint --cache lib && prettier --list-different --cache .",
    "format": "eslint --fix --cache lib && prettier --write --cache .",
    "prebuild": "npm run format  && (eval \"$(npm-pretty-much-registry)\" && npm config set registry $NPM_CONFIG_REGISTRY)",
    "build": "tsc",
    "watch": "tsc -w",
    "prepare": "npm run-script build",
    "test": "exit 0",
    "posttest": "generate-coverage-data --language typescript"
  },
  "dependencies": {
    "@amzn/brazil": "^2.0.4",
    "@amzn/digital-central-mcp-gateway-commons-cdk": "^1.0.0",
    "@amzn/green-light-commons-cdk": "^1.0.0",
    "@amzn/digital-pricing-prexa-commons-cdk": "^1.0.0",
    "@amzn/hydra": "^4.0.26",
    "@amzn/katal-infrastructure": "*",
    "@amzn/launch-acceleration-commons-cdk": "^1.0.0",
    "@amzn/promos-ai-commons-cdk": "^1.0.0",
    "@amzn/subs-hub-parker-tools-commons-cdk": "^1.0.0",
    "@amzn/monitoring": "^10.3.0",
    "@amzn/personal-stacks": "^4.0.12",
    "@amzn/pipelines": "^4.0.139",
    "@amzn/sim-ticket-cdk-constructs": "^3.0.1",
    "@aws-cdk/aws-bedrock-agentcore-alpha": "^2.232.2-alpha.0",
    "@opensearch-project/opensearch": "^2.8.0",
    "aws-cdk": "^2.1109.0",
    "aws-cdk-lib": "^2.241.0",
    "constructs": "^10.0.79",
    "ts-retry": "^4.2.5"
  },
  "devDependencies": {
    "@aws-sdk/credential-providers": "^3.549.0",
    "@types/aws-lambda": "^8.10.137",
    "@types/jest": "^28.1.1",
    "@types/node": "^18.15.11",
    "@typescript-eslint/eslint-plugin": "^5.30.0",
    "@typescript-eslint/parser": "^5.30.0",
    "esbuild": "^0.20.0",
    "eslint": "^8.23.0",
    "eslint-config-prettier": "^8.5.0",
    "jest": "^29.3.1",
    "prettier": "^2.7.1",
    "ts-jest": "^29.0.3",
    "typescript": "~5.0.3"
  }
}
```

## README
## Welcome!

This package will help you manage Pipelines and your AWS Infrastructure with the power of CDK!

You can view this package's pipeline, DigitalCentralGenAIAssistant [pipeline DigitalCentralGenAIAssistant]

## Development

```bash
brazil ws create --name DigitalCentralGenAIAssistant
cd DigitalCentralGenAIAssistant
brazil ws use \
  --versionset DigitalCentralGenAIAssistant/development \
  --package DigitalCentralGenAIAssistantCDK
cd src/DigitalCentralGenAIAssistantCDK
brazil-build
```

## Useful links:

- [internal link removed: docs.hub]
- [package PipelinesConstructs, file README.md]
- [package CDKBuild, file README.md]
- [AWS docs: versions]

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-10-22 | sreenits | 974315ef | feat: Add the GreenLight target to the Prod MCP gateway |
| 2026-10-22 | sindhugi | 77fed9c5 | Revert "Register CaspianContractSearch MCP gateway target (beta)" |
| 2026-10-22 | ydvravi | 73532e09 | Register CaspianContractSearch MCP gateway target (beta) |
| 2026-10-21 | sindhugi | ec7ac180 | fix(monitoring): Use katal_sellercentral client for Ask Parker metrics |
| 2026-10-21 | sindhugi | c240382a | Adding askParker metrics on concise dashboard |
| 2026-10-20 | sindhugi | 6ae21848 | chore(eval): Use Claude Opus 4.6 as RAGAS judge |
| 2026-10-06 | sindhugi | 235f2cf4 | feat(env): Migrate Parker model to Claude Sonnet 4.6 |
| 2026-09-22 | sindhugi | a7171caf | Adding askParker metrics to dashboard |
| 2026-09-17 | sindhugi | e69466bf | Adding reranker permissions |
| 2026-09-17 | sindhugi | ef9b9348 | Removing unused metrics |
| 2026-08-26 | kevkchen | 7ae918c1 | Reapply "integrating GreenLightCommonsCDK with DigitalCentralGenAIAssistantCDK" |
| 2026-08-21 | regosiv | f50605b8 | Revert "integrating GreenLightCommonsCDK with DigitalCentralGenAIAssistantCDK" |
| 2026-08-17 | kevkchen | bfb46edc | integrating GreenLightCommonsCDK with DigitalCentralGenAIAssistantCDK |
| 2026-08-14 | pradymna | c36a6247 | Add DigitalPricingPrexaMcpGatewayTargetConfig to Prod stage |
| 2026-08-06 | vibhuvt | a31427fd | Fix guardrail v5 description to avoid replacing an in-use export |
| 2026-08-04 | vibhuvt | b04b5348 | remove AWS_SECRET_KEY PII filter to stop truncating valid responses |
| 2026-08-04 | mrlingen | f0194d0d | feat(gateway): register SubsHub Parker Tools prod target in MCP Gateway |
| 2026-07-30 | pradymna | 563c4fd3 | add beta prexa MCP GW with beta parker |
| 2026-07-27 | mrlingen | d739033b | fix(deps): consume SubsHubParkerToolsCommonsCDK instead of the app package |
| 2026-07-27 | nitsekar | ae9b3c32 | Updating Python runtime to 3.12, ensuring that Hydra runs on the up-to-date Python version |

## Links found
| Kind | ID or name |
|---|---|
| Pipeline | DigitalCentralGenAIAssistant |
| Package | DigitalCentralGenAIAssistant |
| Package | GreenLightCommonsCDK (npm @amzn/green-light-commons-cdk) |
| Package | LaunchAccelerationCommonsCDK (npm @amzn/launch-acceleration-commons-cdk) |
