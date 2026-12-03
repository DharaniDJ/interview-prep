# DigitalCentralMCPGatewayCommonsCDK

| Field | Value |
|---|---|
| What it is | Lightweight CDK library with the types, constants and a schema-validation script used to federate MCP Gateway target definitions for Digital Central's MCP Gateway (Parker) |
| Project | Federated KB |
| Language / build | TypeScript CDK library (Brazil NpmPrettyMuch 1.10, CDKBuild 4.x, TypeScript ~5.0.3) |
| Created | 2026-03-03 |
| Last commit | 2026-07-23 (2f4458a4) |
| Branches | mainline |
| Owners | Bindle DigitalCentralGenAIAssistant; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary DigitalCentralGenAIAssistant/development (1.0.4244.0). Consumed by DcpAl2, LaunchAccelerationDataManagement, LaunchAccelerationOrchestrationService, LaunchAccelerationWorkflow, SubsHubParkerTools |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
The package defines the `DigitalCentralGatewayTargetConfigProps` type that teams export from their own CDK packages to describe a gateway target (a Lambda target or an MCP server target) for each stage (beta, prod). Digital Central's MCP Gateway CDK construct consumes these definitions. It also ships `validate-tool-schema.sh`, which checks tool spec schemas against the MCP specification. The package has no Brazil dependencies.

## Layout
```
.crux_template.md, .eslintignore, .eslintrc.cjs, .gitignore, .prettierignore,
.prettierrc, Config, README.md, cdk.json, package-lock.json, package.json, tsconfig.json
lib/
  index.ts
  commons/
    constants.ts, index.ts, scripts.ts, types.ts
    scripts/   (validate-tool-schema script)
```

## Key files
| Path | What it does |
|---|---|
| lib/commons/types.ts | Types for gateway targets: base props (stage, targetName, targetDescription), `lambda` target (lambdaArn, toolSchemaDefinitions) and `mcpServer` target (endpoint, credentialService, optional lambdaArn, optional runtimeArn) |
| lib/commons/constants.ts | `Stage` enum with Beta = 'beta' and Prod = 'prod' |
| lib/commons/scripts.ts | Exposes the path of the schema validation script (VALIDATE_TOOL_SCHEMA_SCRIPT_PATH per README) |
| lib/commons/scripts/ | Holds the validate-tool-schema shell script |
| lib/index.ts, lib/commons/index.ts | Re-exports |
| package.json | npm package @amzn/digital-central-mcp-gateway-commons-cdk 1.0.0; build runs tsc then copies scripts |
| Config | Brazil config: npm-pretty-much, CDKBuild 4.x, NpmPrettyMuch 1.10, no package dependencies |
| .crux_template.md | CRUX template (updated for Parker packages in the last commit) |

## Dependencies
- aws-cdk-lib ^2.151.0, constructs ^10.0.79, aws-cdk ^2.165.0
- Dev: typescript ~5.0.3, eslint ^8.23.0, prettier ^2.7.1, jest ^29.3.1, ts-jest ^29.0.3, esbuild ^0.20.0, @aws-sdk/credential-providers ^3.549.0
- Brazil build tools: CDKBuild 4.x, NodeJS default, NpmPrettyMuch 1.10

## README
## DigitalCentralMCPGatewayCommonsCDK

This is a lightweight common library containing interfaces and utils that can be used to federate the definition of MCP Gateway targets within Digital Central's MCP Gateway for Parker.

This package should be added as a dependency to CDK packages that will export the MCP Gateway Target configurations for federated tools.

This package contains the following.

### Types

In their common CDK package, teams should leverage the `DigitalCentralGatewayTargetConfigProps` type to export their tools' MCG Gateway Target configuration, which would then be used by Digital Central's MCP Gateway CDK Construct. The exported target configuration props should look as follows:

```typescript
import { DigitalCentralGatewayTargetConfigProps, Stage } from '@amzn/digital-central-mcp-gateway-commons-cdk';

// Exported via the federated CDK package that will be a dependency in our CDK package
export const SomeFederatedAppTargetConfig: {

} = {

        ...
    },

        ...
    }
}
```

### Scripts

- `validate-tool-schema.sh`: A shell script validating whether tool spec schemas adhere to MCP specification or not. With the `DigitalCentralMCPGatewayCommonsCDK` package added as a dependency, teams can use the script by adding it to their `package.json` as follows:

```json
// package.json
{
  ...
  "scripts": {
    "build": "tsc && npm run validate-schemas",
    "validate-schemas": "bash $(node -e \"console.log(require('@amzn/digital-central-mcp-gateway-commons-cdk').VALIDATE_TOOL_SCHEMA_SCRIPT_PATH)\") ./your/schema/dir"
  },
  ...
}
```

### Usage

1. When setting up your Lambda that will act as the MCP Gateway Target, grant the Digital Central GenAI Assistant AWS accounts permissions to invoke your lambda, as `AccountPrincipals`. (Example in LaunchAccelerationDataManagementCDK, lib/stacks/mcp/mcpLambdaStack.ts)
2. Export the target definition as described above.
3. As a one-time change, add your CDK library as a dependency within `DigitalCentralGenAIAssistantCDK`, and add your exported target definition to `MCPGatewayTargetConfigs` in its lib/constants.ts.

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-07-23 | nitsekar | 2f4458a4 | Updating the CRUX template for Parker packages, as reviewed with the team |
| 2026-06-17 | vibhuvt | 16a91f01 | Add runtimeArn to the GatewayMcpServerTargetConfigProps |
| 2026-06-15 | vibhuvt | b8bab001 | Add optional lambdaArn field to McpServer target type for gateway role permission granting |
| 2026-06-11 | vibhuvt | 3fc1f2e9 | Add McpServer target type to gateway target config for MCP server federation support |
| 2026-05-22 | khshort | 6575c235 | Upgrade NpmPrettyMuch from 1.1 to 1.10 |
| 2026-03-23 | nitsekar | 3a707c53 | Add README describing how MCP Gateway target definitions should be configured |
| 2026-03-12 | nitsekar | edbdb946 | Adding types field in package.json, and updating the schema validation script to skip validation if needed |
| 2026-03-11 | nitsekar | 4bff381b | Update the build script to copy scripts in addition to building the .ts files |
| 2026-03-10 | nitsekar | 7b566997 | Updating the gateway target props and adding a script to validate tool schemas |
| 2026-03-04 | nitsekar | 012161fb | initial commit: setting up the commons CDK package, and adding the types and constants |
| 2026-03-03 | hub-team | 02f401ee | BuilderHub Create populated this content. |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralGenAIAssistantCDK |
| Package | LaunchAccelerationDataManagementCDK |
