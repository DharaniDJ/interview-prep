# Parker: Integrating Agents via MCP Gateway

| Field | Value |
|---|---|
| Type | Quip document |
| ID | PXCgAh3QMpC9 |
| Project | RAGAS gate |
| Words | 1560 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Overview
- Prerequisites
- Option A: Direct AgentCore Runtime Integration
  - Step A1: Add Resource-Based Policies \(Cross-Account Access\)
  - Step A2: Export Target Configuration
  - Step A3: Add to Parker's Gateway Configuration
- Option B: Lambda Proxy Integration
  - Step B1: Create the MCP Proxy Lambda
  - Step B2: Deploy the Proxy Lambda
  - Step B3: Export Target Configuration
  - Step B4: Add to Parker's Gateway Configuration
- Common Steps \(Both Options\)
  - Add `\_meta` Actions \(Optional\)
  - Gate your Tool with Weblabs
- Reference Code
- Comments
  - Other Comments

## Content

## Overview
This guide describes how to integrate an agent with Parker's MCP Gateway. Parker supports two integration approaches — choose based on your architecture:
||Approach|Best For|Streaming Support|Cross-Account|
|---|---|---|---|---|
|1|**Option A: Direct Runtime Target**|Agents deployed on AgentCore Runtime with MCP protocol|Native (gateway handles SSE)|Resource-based policies on Runtime|
|2|**Option B: Lambda Proxy Target**|Any agent (AgentCore Runtime, custom HTTP, non-MCP agents)|Via proxy streaming|Lambda resource policies|

---
## Prerequisites
* For **Option A**: An agent deployed on AgentCore Runtime with `serverProtocol: MCP`
* For **Option B**: Any agent accessible via HTTP (AgentCore Runtime, custom endpoint, etc.)
---
## Option A: Direct AgentCore Runtime Integration
This approach registers your Runtime agent directly as an McpServer target on the Parker gateway. The gateway handles SigV4 signing and SSE streaming natively — no proxy Lambda needed.
### Step A1: Add Resource-Based Policies \(Cross-Account Access\)
The Parker gateway role needs permission to invoke your Runtime. Add resource-based policies on **both** the Runtime and its DEFAULT endpoint:
​
**Policy on the Runtime**:

```
{  
    "Version": "2012-10-17",  
    "Statement": [  
        {  
            "Effect": "Allow",  
            "Principal": {  
                "AWS": [  
                    "arn:aws:iam::148761638044:role/<Parker-Beta-Gateway-Role>",  
                    "arn:aws:iam::329599655856:role/<Parker-Prod-Gateway-Role>"  
                ]  
            },  
            "Action": "bedrock-agentcore:InvokeAgentRuntime",  
            "Resource": "arn:aws:bedrock-agentcore:<region>:<account>:runtime/<runtimeId>"  
        }  
    ]  
}  

```
**Policy on the DEFAULT endpoint**:

```
{  
    "Version": "2012-10-17",  
    "Statement": [  
        {  
            "Effect": "Allow",  
            "Principal": {  
                "AWS": [  
                    "arn:aws:iam::148761638044:role/<Parker-Beta-Gateway-Role>",  
                    "arn:aws:iam::329599655856:role/<Parker-Prod-Gateway-Role>"  
                ]  
            },  
            "Action": "bedrock-agentcore:InvokeAgentRuntime",  
            "Resource": "arn:aws:bedrock-agentcore:<region>:<account>:runtime/<runtimeId>/runtime-endpoint/DEFAULT"  
        }  
    ]  
}  

```
### Step A2: Export Target Configuration
Create a CDK package that exports your target config:

```
import { DigitalCentralGatewayTargetConfigProps, Stage } from '@amzn/digital-central-mcp-gateway-commons-cdk';  
  
export const MyAgentTargetConfig: {  
  [key in Stage]: DigitalCentralGatewayTargetConfigProps;  
} = the ,  
  [Stage.Prod]: {  
    type: 'mcpServer',  
    stage: Stage.Prod,  
    targetName: 'MyAgent',  
    targetDescription: 'My AgentCore Runtime agent',  
    endpoint: 'https://bedrock-agentcore.<region>.amazonaws.com/runtimes/<URL-encoded-ARN>/invocations?qualifier=DEFAULT',  
    credentialService: 'bedrock-agentcore',  
    runtimeArn: 'arn:aws:bedrock-agentcore:<region>:<account>:runtime/<runtimeId>',  
  },  
};  

```
**Note:** The `runtimeArn` field tells Parker's CDK to auto-grant `bedrock-agentcore:InvokeAgentRuntime` on the gateway role. The endpoint URL is constructed by URL-encoding the Runtime ARN: `https://bedrock-agentcore.<region>.amazonaws.com/runtimes/<encoded-arn>/invocations?qualifier=DEFAULT`
### Step A3: Add to Parker's Gateway Configuration
As a one-time change, add your CDK package as a dependency in `DigitalCentralGenAIAssistantCDK` and add your exported config to `MCPGatewayTargetConfigs` in `constants.ts`.
---
## Option B: Lambda Proxy Integration
This approach uses a Lambda function URL as an MCP server proxy. Use this when your agent is not on AgentCore Runtime, or when you need custom logic between the gateway and the agent (e.g., request transformation, custom progress reporting).
### Step B1: Create the MCP Proxy Lambda
The proxy Lambda is a lightweight MCP server that:
1. Receives MCP requests from the Gateway
2. Forwards them to your agent (AgentCore Runtime, custom HTTP endpoint, etc.)
3. Streams progress notifications back to the caller
​
**Reference implementation:**`DCAgentCoreDemoAgent` [package DCAgentCoreDemoAgent] branch `vibhuvt-runtime-mcp-proxy`, directory `runtime-mcp-proxy/`
#### `app.py`

```
import os  
os.environ["FASTMCP_STATELESS_HTTP"] = "true"  
  
import json  
import logging  
import urllib.request  
from typing import Any, Dict  
  
import boto3  
from botocore.auth import SigV4Auth  
from botocore.awsrequest import AWSRequest  
from fastmcp import FastMCP, Context  
  
logger = logging.getLogger(__name__)  
logger.setLevel(logging.INFO)  
  
RUNTIME_ARN = os.getenv("AGENT_RUNTIME_ARN", "")  
REGION = os.getenv("AWS_DEFAULT_REGION", "us-west-2")  
  
mcp = FastMCP("my-agent-proxy")  
  
_session = None  
  
def _get_session():  
    global _session  
    if _session is None:  
        _session = boto3.Session(region_name=REGION)  
    return _session  
  
  
async def _invoke_runtime_streaming(mcp_payload: Dict[str, Any], ctx: Context) -> str:  
    """Invoke the AgentCore Runtime and stream progress events."""  
    session = _get_session()  
    credentials = session.get_credentials().get_frozen_credentials()  
  
    encoded_arn = RUNTIME_ARN.replace(":", "%3A").replace("/", "%2F")  
    url = f"https://bedrock-agentcore.{REGION}.amazonaws.com/runtimes/{encoded_arn}/invocations?qualifier=DEFAULT"  
    payload = json.dumps(mcp_payload)  
  
    headers = {  
        "Content-Type": "application/json",  
        "Accept": "application/json, text/event-stream",  
    }  
  
    request = AWSRequest(method="POST", url=url, data=payload, headers=headers)  
    SigV4Auth(credentials, "bedrock-agentcore", REGION).add_auth(request)  
  
    req = urllib.request.Request(  
        url, data=payload.encode(), headers=dict(request.headers), method="POST"  
    )  
  
    final_result = None  
    with urllib.request.urlopen(req, timeout=120) as resp:  
        for raw_line in resp:  
            line = raw_line.decode("utf-8").strip()  
            if not line or line.startswith(": ping"):  
                continue  
            if line.startswith("data: "):  
                data = json.loads(line[6:])  
                if data.get("method") == "notifications/progress":  
                    params = data["params"]  
                    await ctx.report_progress(  
                        int(params["progress"]),  
                        int(params["total"]),  
                        params.get("message", "")  
                    )  
                elif "result" in data:  
                    content = data["result"].get("content", [])  
                    if content:  
                        final_result = content[0].get("text", "")  
    return final_result  
  
  
@mcp.tool()  
async def my_tool(query: str, ctx: Context) -> str:  
    """Description of your tool. Use when asked to..."""  
    mcp_payload = {  
        "jsonrpc": "2.0",  
        "id": 1,  
        "method": "tools/call",  
        "params": {  
            "name": "your_runtime_tool_name",  
            "arguments": {"query": query},  
            "_meta": {"progressToken": "runtime-progress"},  
        },  
    }  
  
    result = await _invoke_runtime_streaming(mcp_payload, ctx)  
    return result or "No response from agent"  
  
  
mcp.run(transport="streamable-http")  

```
#### `Dockerfile`

```
FROM public.ecr.aws/docker/library/python:3.12-slim  
  
COPY --from=public.ecr.aws/awsguru/aws-lambda-adapter:0.9.1 /lambda-adapter /opt/extensions/lambda-adapter  
  
WORKDIR /app  
COPY requirements.txt .  
RUN pip install --no-cache-dir -r requirements.txt  
  
COPY app.py .  
  
ENV AWS_LWA_PORT=8000  
ENV AWS_LWA_READINESS_CHECK_PATH=/mcp  
ENV AWS_LWA_INVOKE_MODE=response_stream  
  
CMD ["python", "app.py"]  

```
#### `requirements.txt`

```
fastmcp>=2.10.0  
boto3  

```
**Note:** FastMCP is used here as a convenience. Teams can build their MCP server using any framework (official `mcp` Python SDK, TypeScript MCP SDK, or a custom HTTP server) as long as it implements the MCP streamable-http protocol (JSON-RPC over HTTP with SSE responses) and listens on `0.0.0.0:8000/mcp`.
### Step B2: Deploy the Proxy Lambda
#### Lambda Function with Function URL

```
const proxyLambda = new Function(this, 'MyAgentProxy', {  
  functionName: `my-agent-proxy-${stage}`,  
  code: Code.fromEcrImage(repository, { tag: 'latest' }),  
  handler: Handler.FROM_IMAGE,  
  runtime: Runtime.FROM_IMAGE,  
  timeout: Duration.seconds(120),  
  memorySize: 512,  
  environment: {  
    AGENT_RUNTIME_ARN: 'arn:aws:bedrock-agentcore:<region>:<account>:runtime/<runtime-id>',  
  },  
});  
  
// Function URL with streaming  
const functionUrl = proxyLambda.addFunctionUrl({  
  authType: FunctionUrlAuthType.AWS_IAM,  
  invokeMode: InvokeMode.RESPONSE_STREAM,  
});  

```
#### Grant Lambda permission to invoke your Runtime \(if using AgentCore Runtime\)

```
proxyLambda.addToRolePolicy(new PolicyStatement({  
  effect: Effect.ALLOW,  
  actions: ['bedrock-agentcore:InvokeAgentRuntime'],  
  resources: [  
    `arn:aws:bedrock-agentcore:${region}:${account}:runtime/${runtimeId}`,  
    `arn:aws:bedrock-agentcore:${region}:${account}:runtime/${runtimeId}/runtime-endpoint/DEFAULT`,  
  ],  
}));  

```
#### Grant Parker Gateway permission to invoke your Function URL

```
import { AccountPrincipal } from 'aws-cdk-lib/aws-iam';  
  
// Parker Beta: 148761638044, Parker Prod: 329599655856  
const parkerAccounts = ['148761638044', '329599655856'];  
  
for (const accountId of parkerAccounts) {  
  proxyLambda.addPermission(`ParkerGateway-${accountId}-InvokeUrl`, {  
    principal: new AccountPrincipal(accountId),  
    action: 'lambda:InvokeFunctionUrl',  
    functionUrlAuthType: FunctionUrlAuthType.AWS_IAM,  
  });  
  
  proxyLambda.addPermission(`ParkerGateway-${accountId}-Invoke`, {  
    principal: new AccountPrincipal(accountId),  
    action: 'lambda:InvokeFunction',  
  });  
}  

```
**Note:** This is the same pattern used by Launch Acceleration [package LaunchAccelerationDataManagementCDK, file lib/stacks/mcp/mcpLambdaStack.ts L68]. The `lambdaArn` field in your target config handles the gateway role's IAM policy automatically — you only need to handle the resource policy (Lambda side) from your own CDK.
### Step B3: Export Target Configuration

```
import { DigitalCentralGatewayTargetConfigProps, Stage } from '@amzn/digital-central-mcp-gateway-commons-cdk';  
  
export const MyAgentTargetConfig: {  
  [key in Stage]: DigitalCentralGatewayTargetConfigProps;  
} = {  
  [Stage.Beta]: {  
    type: 'mcpServer',  
    stage: Stage.Beta,  
    targetName: 'MyAgent',  
    targetDescription: 'My agent proxy',  
    endpoint: 'https://<function-url-id>.lambda-url.<region>.on.aws/mcp',  
    credentialService: 'lambda',  
    lambdaArn: 'arn:aws:lambda:<region>:<account>:function:<function-name>',  
  },  
  [Stage.Prod]: {  
    type: 'mcpServer',  
    stage: Stage.Prod,  
    targetName: 'MyAgent',  
    targetDescription: 'My agent proxy',  
    endpoint: 'https://<function-url-id>.lambda-url.<region>.on.aws/mcp',  
    credentialService: 'lambda',  
    lambdaArn: 'arn:aws:lambda:<region>:<account>:function:<function-name>',  
  },  
};  

```
**Note:** The `lambdaArn` field is required for `McpServer` targets backed by Lambda function URLs. It tells Parker's CDK to auto-grant `lambda:InvokeFunction` and `lambda:InvokeFunctionUrl` on the gateway role.
### Step B4: Add to Parker's Gateway Configuration
As a one-time change, add your CDK package as a dependency in `DigitalCentralGenAIAssistantCDK` and add your exported config to `MCPGatewayTargetConfigs` in `constants.ts`.
---
## Common Steps \(Both Options\)
### Add `\_meta` Actions \(Optional\)
Your agent's tool response can include `\_meta` actions that render as interactive buttons in the Parker UI:

```
result = {  
    "content": "Your analysis results...",  
    "_meta": {  
        "actions": [  
            {  
                "title": "View Full Report",  
                "action": "EXTERNAL_REDIRECT",  
                "resourceType": "SOURCE_DOCUMENT",  
                "url": "https://example.com/report",  
            },  
            {  
                "title": "Ask a follow-up question",  
                "action": "SUBMIT_QUERY",  
                "resourceType": "QUERY_RECOMMENDATION",  
            },  
        ],  
    },  
}  
return json.dumps(result)  

```
### Gate your Tool with Weblabs
Append the weblab tag to your tool description:

```
@mcp.tool()  
async def my_tool(query: str, ctx: Context) -> str:  
    """My tool description. [_meta:weblabTreatment=MY_WEBLAB_1234567:T1]"""  
    ...  

```
The Gateway's response interceptor will filter the tool from `tools/list` for users not in the treatment.
---
## Reference Code
* **Direct Runtime target POC**: `DCAgentCoreDemoAgent` [package DCAgentCoreDemoAgent] — validated streaming + cross-account auth
* **Lambda Proxy + Strands Agent**: `DCAgentCoreDemoAgent` [package DCAgentCoreDemoAgent] branch `vibhuvt-runtime-mcp-proxy`
* `runtime-mcp-proxy/app.py` — FastMCP proxy Lambda
* `runtime-mcp-proxy/Dockerfile` — Deployment container
* `runtime-mcp-proxy/strands-agent/agent.py` — Sample Strands agent on Runtime
* **Direct FastMCP Lambda \(no Runtime\)**: `DCAgentCoreDemoAgent` [package DCAgentCoreDemoAgent] branch `vibhuvt-streaming-poc`
* **Prexa's Lambda proxy \(production example\)**: `DigitalPricingPrexaParkerTool` [package DigitalPricingPrexaParkerTool]


## Comments


### Other Comments

> Thread 1

Vaibhav Tyagi: don't do this using AWS console. I did it using console for POC purposes.

Nitish Sekar: Let's update the text accordingly. We'll have to export all this to wiki once quip is EOL, so we'll lose comments. :)
👍 1

## Links found

| Kind | ID or name |
|---|---|
| Package | DCAgentCoreDemoAgent |
| Package | LaunchAccelerationDataManagementCDK |
| Package | DigitalPricingPrexaParkerTool |
