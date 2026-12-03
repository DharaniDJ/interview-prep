# Digital Central: Parker Onboarding Guide

| Field | Value |
|---|---|
| Type | Quip document |
| ID | SlPFA2w1oKNj |
| Project | Federated KB |
| Words | 4247 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Overview
- Pre-requisites
- Onboarding Steps
  - Integrating an Agent with Parker
- How to Gate your Tool/Agent
  - Gating using Weblabs
  - Authorization based on Business-level Permissions
  - Authorization based on Application-level Permissions
- Guidance on Implementing your Tool\(s\)
  - Handling the Tools using your Lambda
  - Rendering Buttons along with Parker’s response
- Ingesting Content to Parker’s Knowledge Base
- Appendix
  - Appendix 1: References
  - Appendix 2: Tool Definition Best Practices
  - Appendix 3: Testing and Debugging Instructions
  - Appendix 4: Monitoring Parker

## Content

## Overview
**_What is Parker?_**
As a part of the ClientX S-team goal to launch a unified discovery experience for 100% of DA offerings on Digital Central in 2025, one of the critical components we delivered is the Digital Central virtual assistant - _Parker_. The vision for _Parker_ was to accelerate digital commerce at Amazon by providing intelligent, contextual guidance that eliminates the need for digital business clients to understand DA’s organizational complexity or navigate tribal knowledge.
​
_Parker _currently supports multi-turn conversations powered by a knowledge base containing curated information pertaining to the Digital Acceleration org, as well as a couple of tools that provide information related to digital product launches. But moving forward, we want to enable DA teams to build additional GenAI-based capabilities via _Parker_ with minimal intervention from the ClientX team. _For more information on our mental model and long-term vision, refer to this document [Quip doc vZ6mAQNmFzm6]._
​
_**What is the purpose of this document?**_
As documented in our mental model document [Quip doc vZ6mAQNmFzm6: Digital Centrals GenAI Ecosystem Mental Model], we’ve built _Parker_ such that it can enforce the principles of federated development, where tenant teams would own federated tools and agents surfaced to DC users. Tenant teams could also manage their domain knowledge available to _Parker_. This document details the process that external/tenant teams should follow while integrating their tools and agents with _Parker, _or ingesting their domain knowledge into _Parker’s _knowledge base.
## Pre-requisites
* _Read Digital Central: Tenets for Federated Development [Quip doc xsClAQoLZfuw]. Though not directly related to GenAI-based capabilities, these tenets should be kept in mind while building any feature on Digital Central._
* _Read Digital Central: Expanding Tools Available to Parker [Quip doc UrYGAayykC2F], which outlines how we use **Bedrock AgentCore MCP Gateway.**_
* _Cut us a SIM [SIM create] to start the onboarding process._
## Onboarding Steps
While building experiences on _Parker, _teams have the option of either building/integrating new tools or entire agents with _Parker._ The sections below highlight the steps to be followed in each case.
​
> Currently, Digital Central’s MCP Gateway supports Lambda and MCP server targets. If you plan on hosting your tools/agents using alternate approaches that Bedrock AgentCore supports - such as Smithy APIs - reach out to us and we will help unblock you.### Integrating a new Tool with Parker
* Create the tool definition for the tool(s) you want to integrate with _Parker_, if you haven’t done so already, following best practices [Quip doc SlPFA2w1oKNj: Digital Central Parker Onboarding Guide Work in Progress].
* Create your backend infrastructure, i.e. create your lambda stack that will host your tool(s).
* Create a basic CDK brazil package, that will export the MCP Gateway Target configurations for your federated tools. This package should use `DigitalCentralMCPGatewayCommonsCDK [package DigitalCentralMCPGatewayCommonsCDK]` as a dependency. This is a lightweight common library containing interfaces and utils that can be used to federate the definition of MCP Gateway targets within Digital Central's MCP Gateway for _Parker_.
 * Your CDK package should leverage the `DigitalCentralGatewayTargetConfigProps` type to export your tools' MCP Gateway Target configuration, which would then be used by Digital Central's MCP Gateway CDK Construct. The exported target configuration props should look as shown below. (Example [package LaunchAccelerationCommonsCDK, file lib/mcp/gateway-config.ts L4-L22])

```
import { DigitalCentralGatewayTargetConfigProps, Stage } from '@amzn/digital-central-mcp-gateway-commons-cdk';  
  
// Exported via the federated CDK package that will be a dependency in our CDK package  
export const SomeFederatedAppTargetConfig: {  
    [key in Stage]: DigitalCentralGatewayTargetConfigProps  
} = {  
    [Stage.Beta]: {  
        ...  
    },  
    [Stage.Prod]: {  
        ...  
    }  
}
```
 * (Optional, but recommended) You can use `validate-tool-schema.sh` - a shell script validating whether tool spec schemas adhere to MCP specification or not. You can use the script by adding it to their `package.json` as shown below. (Example [package LaunchAccelerationCommonsCDK, file package.json L22])

```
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
* Grant the Digital Central GenAI Assistant AWS accounts permissions to invoke your lambda, as`AccountPrincipals`. (Example [package LaunchAccelerationDataManagementCDK, file lib/stacks/mcp/mcpLambdaStack.ts L68])
* As a one-time change, add your CDK library as a dependency within`DigitalCentralGenAIAssistantCDK` [package DigitalCentralGenAIAssistantCDK, file README.md], and add your exported target definition to`MCPGatewayTargetConfigs`[package DigitalCentralGenAIAssistantCDK, file lib/constants.ts L81-L88].
* Grant the Digital Central GenAI Assistant pipeline permission to build your CDK library, and add it to the auto-build packages list [package DigitalCentralGenAIAssistantCDK, file lib/constants.ts L140-L149].
[image: Screenshot 2026-05-11 at 10.06.52 AM.png]_**Fig 1:** Permissions for the pipeline to build your CDK library._
* **And you’re done! **At this point, your tool should be vended to _Parker_ via the Gateway.
### Integrating an Agent with Parker
For detailed instructions on integrating Agents with streaming support, see Parker: Integrating Agents via MCP Gateway [Quip doc PXCgAh3QMpC9].
​
Integrating an agent should be slightly more straightforward than integrating a tool. To do so, we’re assuming that your agent is set up using Bedrock AgentCore Runtime, and is surfaced as an MCP Server. To integrate a new MCP Server target with the Gateway, you need to:
* Create your backend infrastructure using Bedrock AgentCore Runtime, and set up he MCP Server.
 * Continue following best practices [Quip doc SlPFA2w1oKNj: Digital Central Parker Onboarding Guide Work in Progress] when defining your tool definitions.
* Same as above, create a basic CDK brazil package, that will export the MCP Gateway Target configuration for your MCP Server, using `DigitalCentralMCPGatewayCommonsCDK` [package DigitalCentralMCPGatewayCommonsCDK] as a dependency.
 * Your CDK package should leverage the `DigitalCentralGatewayTargetConfigProps` type to export your tools' MCP Gateway Target configuration, but with type `mcpServer` instead of type `lambda`. The props you export would primarily contain the MCP Server `endpoint` and the `credentialService`. Your exported target configuration props would still look the same.

```
import { DigitalCentralGatewayTargetConfigProps, Stage } from '@amzn/digital-central-mcp-gateway-commons-cdk';  
  
// Exported via the federated CDK package that will be a dependency in our CDK package  
export const SomeFederatedAgentTargetConfig: {  
    [key in Stage]: DigitalCentralGatewayTargetConfigProps  
} = {  
    [Stage.Beta]: {  
        ...  
    },  
    [Stage.Prod]: {  
        ...  
    }  
}
```
* Grant the Digital Central GenAI Assistant AWS accounts permissions to invoke your hosting service - either lambda or agentcore runtime - as`AccountPrincipals`. (Example [package LaunchAccelerationDataManagementCDK, file lib/stacks/mcp/mcpLambdaStack.ts L68])
* As a one-time change, add your CDK library as a dependency within`DigitalCentralGenAIAssistantCDK` [package DigitalCentralGenAIAssistantCDK, file README.md], and add your exported target definition to`MCPGatewayTargetConfigs`[package DigitalCentralGenAIAssistantCDK, file lib/constants.ts L81-L88].
* Grant the Digital Central GenAI Assistant pipeline permission to build your CDK library, and add it to the auto-build packages list [package DigitalCentralGenAIAssistantCDK, file lib/constants.ts L140-L149].
* **And you’re done! **At this point, your MCP Server and all its tools (agents) will be vended to _Parker_. Streaming would be supported out-of-the-box, so long as your agent emits progress notifications.
If your agent is not vended via an MCP Server, you could also integrate it with Parker as a tool, following the instructions above [Quip doc SlPFA2w1oKNj: Digital Central Parker Onboarding Guide Work in Progress]. But this would not be an ideal solution, as streaming intermediate responses would not be supported, potentially resulting in high user-perceived latency.
## How to Gate your Tool/Agent
### Gating using Weblabs
As we add more tools to Parker, we need to ensure that there’s a way to gate these new features and gradually launch them in production. To do so, each new tool should be gated behind a weblab. Tenant teams can configure the weblab treatment required to enable a tool in the tool definition.
​
Ideally, such metadata should be configured in `\_meta` fields, as modeled in the `mcp` SDK’s tool definition. But, Bedrock AgentCore's tool definition [AWS docs: aws-properties-bedrockagentcore-gatewaytarget-tooldefinition]currently only supports `name`, `description`, `inputSchema` and an optional `outputSchema` within the tool definitions.
​
To work around this, and support the federation of tools and their gating, tool definitions can include the expected weblab treatment within at the end of their `description` in this format: `\[\_meta:weblabTreatment=WEBLAB\_NAME:T1\]`. At the Gateway level, we will extract this metadata out of the `description`. The Gateway would have a user’s weblab treatments - persisted from the frontend as Mons provides the treatments - and filter tools from the `tools/list` response accordingly. The Gateway also ensures that this metadata is not sent to the foundation model, as it would just be noise.
​
**Example:** Refer to this tool definition  [package LaunchAccelerationCommonsCDK, file lib/mcp/schemas/getBusinessConfig.schema.json]handled by Launch Acceleration’s gateway target.
### Authorization based on Business-level Permissions
Some tools might need to be restricted to users belonging to specific business lines on Digital Central. For example, a user should only be able to get the launch summary for a PrimeVideoChannels subscription if they belong to said business line. To enforce this, tools can add a `business` param in their input payload (case sensitive). At the MCP Gateway’s request interceptor, we check if the input payload has a `business` param. If so, we validate if the user belongs to that business by checking if they have at least `Can View` permissions to that business line, by parsing the `dc-bops-token` JWT that is persisted from Digital Central’s frontend.
* If the user has the required business permissions, the tool invocation proceeds as usual.
* If the user doesn’t have the required permissions, the MCP Gateway’s response interceptor transforms the tool result with a soft-landing message telling the user that they don’t have the required permissions.
_More information on how the interceptors work can be found [Quip doc UrYGAayykC2F: Digital Central Expanding Tools Available to Parker]._
​
While this solution works for information retrieval, it’s not ideal for tools/agents that perform actions. This is because the request interceptor can’t prevent the request from reaching the tool. This is a limitation of how Bedrock AgentCore’s Gateways work currently.
​
In some cases, it might make sense for the agent to handle its own authorization. If your use case falls under this bracket, reach out to us to discuss your specific requirements.
### Authorization based on Application-level Permissions
#### Option 1: Filter tools from the `tools/list` response based on the source application
Some tools only make sense on specific Digital Central surfaces — for example, a Launch Acceleration tool that belongs in the LA console but shouldn't appear in the broader chatbot catalog.
​
Source-based gating lets tenant teams declare a per-tool allow-list of source applications. The Gateway reads the caller's source from the request and filters tools out of the tools/list response accordingly.
* Append a `\[\_meta:source=NAME,NAME...\]` marker to the end of the tool's description in your schema JSON. That's the only change required on the tool-owner side.
 * Comma-separated list of source names. Exact match, case-sensitive
 * No marker → tool is visible to all sources (default)
* If you also need a weblab gate, place both brackets at the end with a space between — order doesn't matter:
 * "description": "Sample Description ... [_meta:weblabTreatment=PARKER_BUSINESS_INSIGHTS_TOOL_1389170:T1] [_meta:source=DigitalCentralHome,LaunchAcceleration]"
* **Example** config:

```
  {  
    "name": "getResourceStatus",  
    "description": "Sample description for your tool. [_meta:source=DigitalCentralHome,LaunchAcceleration]",  
    "inputSchema": {  
      "type": "object",  
      "properties": {  
        "resourceId": {  
          "type": "string",  
          "description": "The unique identifier of the resource. Examples: 'res-12345', 'launch-abc-001'."  
        },  
        "includeHistory": {  
          "type": "boolean",  
          "description": "Optional. If true, includes recent state-change history in the response. Defaults to false."  
        }  
      },  
      "required": ["resourceId"]  
    }  
  }
```
#### Option 2: Filter tools from the `tools/list` response based on the user’s tenant application permissions
Some tools might need to be restricted to users having access to specific applications on Digital Central. This is different from Option 1 above:
* Option 1 is intended for use cases where the ingress to Parker is embedded on the native application.
* Option 2 is for use cases where teams want their tools/agents to be tied to their native application’s permissions, but they also want the tool/agent to be accessible via Parker from anywhere in Digital Central.
This option will work in a manner similar to Authorization based on Business-level Permissions [Quip doc SlPFA2w1oKNj]. We have another JWT named `dc-uops-token` which contains a user’s tenant level permissions. The token’s payload will something like this:

```
{  
  "iss": "[Digital Central prod page /]",  
  "sub": "keysersoze", # User Alias  
  "aud": "[Digital Central prod page /api]",  
  "userPermissions": [  
    # Tenant-level permissions a user has on Digital Central.  
    # Format: DC_APPLICATION_NAME:OPERATION  
    "Launch Acceleration:Can Administer",  
    "Dochub:Can View"  
  ],  
  "exp": 0000000000,  
  "iat": 0000000000  
}
```
You can add the required permissions at the end of your tool spec `description` in this format: `\[\_meta:requiredTenantPermission=YOUR\_APP\_NAME:REQUIRED\_OPERATION\]`. We will extract this and compare it against the `dc-uops-token` JWT. If a user doesn’t have the required permissions, we will filter the tool spec out of the `tools/list` response.
​
**Note:** The application name and operation you use must have been configured verbatim when you set up tenant-level permissions for your application on Digital Central [Quip doc A9jmA0XTFQty: Digital Central Tenant Onboarding Guide].
## Guidance on Implementing your Tool\(s\)
### Handling the Tools using your Lambda
As documented [Quip doc UrYGAayykC2F: Digital Central Expanding Tools Available to Parker], a single target can have a single endpoint configured, i.e. one target will have one lambda handler. If a target has multiple tools, a single lambda would need to handle tool invocations for all the tools. If you have multiple lambdas, with each handling different tools, you’d need to configure them as separate targets. A Gateway can have up to 100 targets, so this shouldn’t be a problem. But we should try to avoid target proliferation.
​
Another point to keep in mind is that MCP Gateway follows the naming convention `{target\_name}\_\_{tool\_name}` for the tool invocations, available as a part of the lambda context. You handler should process the request accordingly.
### Rendering Buttons along with Parker’s response
Depending on your feature, you might want to render some buttons on the frontend along with Parker’s response, as a call to action for the user. For example, consider the example to right. When a user asks for the status of ongoing launches for a particular business, Parker invokes the launch summary tool. Once the response is streamed, we provide a call to action for the user to “View All Launches”, which would redirect them to the Launch Acceleration console within Digital Central.
​
To render such buttons, you can add metadata within the `\_meta` in the tool result. We will then process it and send it to the frontend to be rendered. The metadata would be extracted from the result so that the foundation model doesn’t receive that information as noise.
​
We currently support the following types of actions:
* `INTERNAL\_REDIRECT`: Navigating the user to a native application on Digital Central. For such actions, you’d provide `url` - just the route within Digital Central, not the entire URL - `resourceType`, and the `title` to be rendered on the button.
* `EXTERNAL\_REDIRECT`: Navigating the user to an external application. For such actions, you’d provide `url` - the entire URL - `resourceType`, and the `title` to be rendered on the button.
* `DOWNLOAD`: Letting the user download an artifact generated by your tool. For such an action, you’d provide the downloadable URL for your artifact, such as a pre-signed S3 URL.
* `SUBMIT\_QUERY`: Giving users recommendations for follow-up queries. Return the queries as the `title`.
[image: Screenshot 2026-04-09 at 8.34.19 PM.png]_**Fig 2:** Existing launch summary tool response in production_
Each action would have the following fields.

```
"action":       INTERNAL_REDIRECT, EXTERNAL_REDIRECT, DOWNLOAD or SUBMIT_QUERY  
"resourceType": APPLICATION (for redirects), QUERY_RECOMMENDATION or ARTIFACT  
"url":          The URL to navigate to, in case of redirects.  
                A downloadable URL in case of DOWNLOAD actions.  
                Not required for query recommendations.  
"title":        The text to be rendered on the button.  
                We use this to send the query for recommendations as well.
```
Below is an test tool response, and the corresponding rendered CX:

```
{  
    "message": "Launch summary can't be provided currently. This tool is a work in progress.",  
    "_meta": {  
        # Proposed new structure for calls-to-action  
        "actions": [  
            {  
                "action": "INTERNAL_REDIRECT",  
                "resourceType": "APPLICATION",  
                "url": "/launch/new-digital-business/subscriptions",  
                "title": "View All Launches",  
            }, {  
                "action": "SUBMIT_QUERY",  
                "resourceType": "QUERY_RECOMMENDATION",  
                "title": "how has Music configured fulfillment for subscriptions in UK?",  
            }, {  
                "action": "DOWNLOAD",  
                "resourceType": "ARTIFACT",  
                "url": "[internal link removed: drive-render.corp]",  
                "title": "Download Test Artifact",  
            }  
        ]  
    },  
}
```
[image: Screenshot 2026-04-17 at 11.29.30 AM.png]_**Fig 3:** Test tool response with newly supported actions via the Gateway, corresponding to the tool result on the left._
​
## Ingesting Content to Parker’s Knowledge Base
If, instead of onboarding tools or agents to _Parker_, you simply want to improve _Parker’s _knowledge base to encompass your domain knowledge, you can do so via the Admin Console [Digital Central prod page /admin/home] in the following ways:
[image: Screenshot 2026-06-08 at 4.30.50 PM.png]_**Fig 4:** Digital Central’s Admin Console._
* **Through the Console Registry:** If you own a native application on Digital Central, and you want to ingest documentation specific to that application or its domain, you can add wiki links to the app’s registration. The wikis would then be ingested into Parker’s knowledge base. _Refer to Fig 5 below._
* **By creating your own “knowledge base”.** Now this won’t actually create a knowledge base in the strictest sense within Bedrock. Rather, you would be managing your data as a “knowledge base” within Digital Central, and manually uploading documents to a data store by tagging it to your team/application. You can then delete or upload new versions of the documents. _Refer to Fig 6 below._
* **By ingesting data from federated S3 buckets** Users will be able to integrate S3 buckets with _Parker_ via the aforementioned registered “knowledge bases”. This will be especially useful for teams that have generated documentation already ingested with other Bedrock knowledge bases.
[image: Screenshot 2026-06-08 at 4.36.55 PM.png]_**Fig 5:** Ingesting documents via the UI Console Registry._
[image: Screenshot 2026-06-08 at 4.39.34 PM.png]_**Fig 6:** Ingesting documents by registering new “knowledge bases”._
​
**Note:** You need access to use the Admin Console to register new knowledge bases. Without permissions, you’d see the screen below. Reach out to us to get access via [slack channel](https://amazon.enterprise.slack.com/archives/C078FUST04F), if required.
[image: Screenshot 2026-06-08 at 4.42.19 PM.png]_**Fig 7:** Soft-landing CX, if you don’t have access to the Admin Console._
## Appendix
### Appendix 1: References
* DigitalCentralMCPGatewayCommonsCDK [package DigitalCentralMCPGatewayCommonsCDK]: a lightweight common library containing interfaces and utils that can be used to federate the definition of MCP Gateway targets within Digital Central's MCP Gateway for Parker.
* LaunchAccelerationCommonsCDK [package LaunchAccelerationCommonsCDK]: An example commons CDK package that shows how Launch Acceleration’s tools were integrated with Parker.
* DigitalCentralGenAIAssistant [pipeline DigitalCentralGenAIAssistant]: The Parker code base and corresponding infrastructure.
* Documents:
 * Digital Central: Tenets for Federated Development [Quip doc xsClAQoLZfuw]
 * Digital Central: Expanding Tools Available to Parker [Quip doc UrYGAayykC2F]
### Appendix 2: Tool Definition Best Practices
* Keep tool names action-oriented. Names should use a verb-noun pattern to make the tool's purpose immediately clear to the model.
* Front-load critical information in the description. Models usually index more on information present in the beginning or end of a large text chunk.
* Be explicit about when and why your tool should be invoked, especially if your description contains generic terms that might conflict with other tools available to Parker.
* Provide happy-path examples of queries that should invoke your tool.
* Be descriptive with your input parameters. Provide examples if your parameters are expected to be enums, or identifiers adhering to a specific pattern.
* Keep input parameters as simple as possible. Complex JSON structures are not ideal for MCP tools.
* **[MCP tools are not APIs](https://leehanchung.github.io/blogs/2025/05/17/mcp-is-not-rest-api/).** An API would’ve been built keeping service-to-service communication in mind. But an MCP tool spec should be defined keeping the relationship between a Human-like foundation model and a service in mind. Converting an API model would result in the model receiving too much unnecessary context, and as a result the model would require too much information from the user before it can invoke the tool.
### Appendix 3: Testing and Debugging Instructions
* Request via the onboarding SIM to be added to **clientx-away-team** [internal link removed: permissions], which would grant you read access to the Parker AWS accounts. This will let you view CloudWatch logs and Parker’s conversation history in DDB.
* To testing and debugging Parker conversations, make a note of the conversation ID. On the Network tab, check the payload sent to the `/api/parker` websocket endpoint. _Refer to Fig 4._
* To review the conversation history, query the records in the `ConversationDatabase` DDB table. The records are partitioned per conversation, with partition keys of the format `CONVERSATION#{conversation\_id}`. There are three types of records:
 * The `METADATA` record, containing the conversation metadata.
 * The `JWT` record containing the tokens sent from the frontend for authorization. The `JWT` records have a TTL, to ensure that stale tokens are cleaned up.
 * The message records, with sort key `MSG#{message\_id}`. The message records have a role associated with them - `user` or `assistant`, in accordance with Bedrock’s Converse APIs. Each record also contains metrics and metadata, such as normalized query, normalization metrics, performance metrics etc. The records are sorted based on timestamp.
* To check logs pertaining to Parker conversations, refer to the following:
 * ParkerBedrock**Model**InvocationLogging-LogGroup-us-west-2-beta [AWS console page]: An audit trail of every invocation request made to the foundation model (FM).
 * The websocket handler log group [AWS console page]
 * /aws/lambda/**Mcp**GatewayRequestInterceptor [AWS console page]
 * /aws/lambda/**Mcp**GatewayResponseInterceptor [AWS console page]
 * agentcore-gateway-trail-us-west-2-beta [AWS console page]: MCP Gateway cloud trail.
[image: Screenshot 2026-05-15 at 2.55.48 PM.png]_**Fig 4:** The payload sent to the websocket endpoint while establishing the connection. This includes the user alias, weblab treatments, and the conversation ID._
​
[image: Screenshot 2026-05-15 at 3.21.05 PM.png]_**Fig 5:** Sample Parker conversation in `ConversationDatabase`_
​
### Appendix 4: Monitoring Parker
We have a section in Digital Central’s ops dashboard to monitor Parker-specific metrics [wiki: DCCS / LaunchAcceleration / Dashboard / HLD / DigitalCentral]. From a federation POV, we record metrics for tool failures and latency by name.
[image: Screenshot 2026-06-08 at 4.52.13 PM.png]Other metrics include: user-perceived latency, response generation latency and failure, authorization failures etc.
---
**NOTE:** This document has been exported to wiki. Please do not edit this file any longer. Make edits to the wiki directly, as Quip might just go away entirely at some point.
​
_--wiki-sync: "__DigitalAcceleration/ClientX/DigitalCentral/ParkerOnboarding_ [wiki: DigitalAcceleration / ClientX / DigitalCentral / ParkerOnboarding]_"--_
​


## Links found

| Kind | ID or name |
|---|---|
| Quip doc | vZ6mAQNmFzm6 |
| Quip doc | xsClAQoLZfuw |
| Quip doc | UrYGAayykC2F |
| Quip doc | PXCgAh3QMpC9 |
| Quip doc | A9jmA0XTFQty |
| Package | DigitalCentralMCPGatewayCommonsCDK |
| Package | LaunchAccelerationCommonsCDK |
| Package | LaunchAccelerationDataManagementCDK |
| Package | DigitalCentralGenAIAssistantCDK |
| Pipeline | DigitalCentralGenAIAssistant |
| Wiki page | DCCS/LaunchAcceleration/Dashboard/HLD/DigitalCentral/ |
| Wiki page | DigitalAcceleration/ClientX/DigitalCentral/ParkerOnboarding |
| SIM | create |
