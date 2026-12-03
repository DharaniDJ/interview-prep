# MCP Gateway: API Gateway for LLMs and Agents

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 6V5MAEYXa5Nt |
| Project | Federated KB / RAGAS gate (linked) |
| Words | 2990 |
| Depth | 1 |
| Found from | linked from c1GxANM1bn4B |

## Outline

- User story
- Features
  - Service Registry and Discovery
  - Managed MCP server hosting
  - Custom glue logic and request transformers
  - Protocol flexibility
  - AWS Remote MCP server
- MCP Gateway
  - Registry
  - Proxy
  - Gateway
  - Golden Path
- Timeline
- Appendix: Smithy-Java MCP server generation proof of concept
- Root Cause Issues using Smithy Generated MCPs
  - Generate an MCP Server for any Smithy/Coral Service
  - Enable MCP support for an existing Coral/Smithy Service

## Content

**Notice: MCP Gateway is now available! Join #smithy-mcp-interest for updates.**
​
We (ASBX Coral) have taken a goal [1047826 [Kingpin goal 1047826]] to launch an Amazon Internal MCP Gateway to help Amazon builders connect to AWS services and internal Amazon services securely with minimal effort. We will deliver features that allow MCP builders to automatically convert existing Coral/Smithy services into production-scale MCP servers and host them remotely behind the MCP gateway, handling cross-cutting concerns such as MCP tool search, tool selection, tool guardrails, logging, auth, and metrics.
---
Model Context Protocol (MCP) is an open standard for interoperability between LLMs and services that can provide them context. It is a scaffold that lets LLMs attach to data sources and understand more about the capabilities they provide, the resources they offer, and the ways their data can be used. MCP servers are currently built on a one-off basis for each service they describe. Developers must manually describe APIs, hand-annotate fields, and write glue code to convert LLM-generated requests into backend service calls. This process can take one to two weeks per service.
​
Smithy gives us a unique opportunity to automatically enable MCP integration for any modeled service with zero end-user effort. We can generate and run an MCP server for any service that is modeled in Smithy because a service’s Smithy model exactly and precisely describes its available resources and APIs. We can also synthesize Smithy models for any service that has a schema (be it OpenAPI or code-first like JAXB or TypeScript definitions) using tools like OpenAPI2Smithy or an LLM. Such an MCP service can be created and run without the user writing any code outside of their original model definition.
​
MCP Gateway is an AWS service that makes running a remote MCP server and keeping it up-to-date as easy as generating an MCP server from a Smithy model. It offers a service registry and discovery mechanism, managed hosting of MCP servers, and hooks to run additional glue and integration logic on each interaction. As a managed platform, it also provides monitoring, logging, metrics, scaling, and auth by default. By using MCP Gateway, an organization can easily introduce high-quality context-aware AI tooling into their service graph, and these tools will be kept continually up-to-date as service definitions evolve.
## User story
Sarah is an SDE at Disney. She owns a service responsible for managing the visibility of different Disney+ titles in different marketplaces. She would like to give internal Disney+ operators the ability to use the Disney chatbot to take actions on titles for operational incidents instead of having to navigate to her service’s standalone console.
​
Since Disney is a Smithy adopter, she already has a Smithy model for her service. She navigates to the AWS console for MCP Gateway, and clicks the “Import a Smithy model” link. MCP Gateway ingests the Smithy model and presents her with a human-readable view of her API as MCP understands it. She inspects the `updateTitleVisibility` API, and notices that MCP Gateway has used her `documentation` and `examples` traits to accurately describe the function of the API and its inputs and outputs. She clicks “Create” to register this service in her service registry, and is taken back to the main Console screen.  
  
Next, she selects the service from the registry overview and clicks the “Launch MCP server” button. After providing the endpoint of her pre-production service and authentication information, she clicks `Launch` and is redirected back to the main console to watch the progress of her MCP Gateway.  
  
Once the MCP Gateway enters the `Running` state, she grabs the custom endpoint for the server from her console, `https://ahtoehai15113135.mcp.us-east-1-amazonaws.com` and adds it to her locally running copy of the Disney chatbot. She creates a new chatbot session and prompts: `Remove the title The Sorcerer's Apprentice from the US marketplace.` To her delight, the chatbot is able to formulate this request to her MCP server, and she confirms `The Sorcerer's Apprentice` is no longer available to US customers in Disney+’s pre-production environment. She is confident after she demos this at the next sprint review, she will be able to quickly add this functionality to the support chatbot to empower all of Disney’s operators, and is excited to learn how to compose even more complex multi-step prompts using AWS MCP Gateway.
## Features
### Service Registry and Discovery
MCP Gateway will contain a registry of known services and their Smithy models. If the service does not have a Smithy model, MCP Gateway will generate one for it from its existing API definition. This can be done losslessly for all Coral models. Smithy will be the preferred ingestion format, but anything from OpenAPI to code-first definitions will be accepted by the registry.
​
The registry will also contain a service discovery mechanism. Some registries like AWS’s or SDO’s may contain hundreds of services with thousands of similarly-named resources (think “Address” or “Arn”). MCP Gateway’s service registry will also be offered via MCP and can be searched by an LLM based on user prompts. Because resource discovery happens during LLM initialization, this also improves time-to-interaction and response quality for users with very large service registries.
​
MCP Gateway will also offer a public service registry, allowing SaaS vendors to offer LLM integrations directly to customers through our platform.
### Managed MCP server hosting
When a new definition is published to the service registry, it will be pushed to the MCP-Gateway-managed MCP server. On updates, all clients connected will be served the latest definition as a notification in accordance with the MCP specification. The managed MCP server will handle traditional concerns like scaling, quality-of-service, monitoring, auth, and billing.
### Custom glue logic and request transformers
The base MCP Gateway integration for a service does not require the user to write code. To integrate a service with MCP Gateway, a user must only publish an artifact that describes their service and MCP Gateway will serve its API definitions and descriptions as-is. Requests and responses to and from the service will be sent verbatim. For more advanced use cases where the input and output needs to be modified, users will be able to integrate custom glue logic with a templating engine for simple cases or Lambda functions for advanced ones. The custom logic will be invoked on each request and response. Examples of custom processing logic are redacting sensitive information from a response for compliance purposes or setting a special value in an outgoing request to indicate the originator is an LLM.
​
Users may want to design specific integration patterns that build on top of their APIs. With MCP Gateway, they can register Lambda function integrations that will be served alongside their normal APIs. An LLM will be able to find and use these higher-level integrations to perform sensitive actions that must be correct. This protects service owners from lower-quality models inadvertently performing incorrect or even dangerous actions with their service APIs.
### Protocol flexibility
MCP is the most actively used context-sharing protocol today, but other standards like [Agent Network Protocol](https://agent-network-protocol.com/) exist and there’s no telling how the MCP protocol will continue to evolve or what protocols will be used in the future. MCP Gateway lets us abstract the context-sharing protocol behind an AWS resource and generated code, so MCP Gateway customers won’t be responsible for keeping up with industry standards as they change. MCP Gateway will handle these details on their behalf.
### AWS Remote MCP server
On launch, our public registry will contain service definitions for all public AWS services. Trebuchet, the service that manages AWS SDK releases, will manage the lifecycle for publishing service model updates to the central registry. Any AWS customer will be able to connect to our public MCP Gateway and use their LLM of choice to interact with AWS services. AWS will publish custom integrations for common tasks, like listing resources or retrieving billing information, so users will receive accurate and high-quality answers for questions like “what public S3 buckets do I have” or “why was I charged more than normal last month” regardless of their model’s performance.
## MCP Gateway
The AWS MCP server will be a powerful demonstration of MCP Gateway’s capabilities for building LLM-enabled workflows. AWS customers that offer their own services will be able to see how AWS uses MCP Gateway to provide high-quality LLM tooling integration and how MCP Gateway can provide the same capabilities to their own products.
​
[image: mcp.drawio.png]​
​
The overall product consists of three components:
* MCP Registry
* MCP Proxy
* MCP Gateway
### Registry
The MCP Registry tracks the MCP servers that are available for a user. It exposes APIs for searching, listing, and downloading servers, and an API for checking the versions of servers that are already installed. The Registry supports registering any kind of MCP server. It vends server definitions in a self-describing format that instructs the Proxy on how to install and run the requested server. At launch, we will support two types of servers: a Smithy-modeled server generated from a Smithy, Coral, or OpenAPI* model, and a generic binary server. Smithy-modeled servers will be driven by the [smithy-java MCP server](https://github.com/smithy-lang/smithy-java/). Generic binary servers will be vended as an opaque binary artifact and associated instructions that the Gateway Proxy will use to install it (essentially, an automated version of what’s available on the Harmony console today).
### Proxy
The MCP Proxy is a local daemon that acts as the interface between MCP Gateway and the local LLM client. It presents a unified view of the servers that are available from the MCP Gateway Registry, and is a nexus for installing and configuring tools on a global or workspace-specific granularity. The Gateway Proxy daemon will also periodically verify that the installed servers are up-to-date and automatically retrieve the latest versions. Because it tracks which tools are installed on which machines, it also serves the important security purpose of knowing where software is distributed. This is critical for generic binary servers which, while vetted on import, may be running any number of third-party dependencies.
​
The Proxy can run arbitrary tools, so it is also a convenient mechanism for testing MCP servers locally. A user writing a new MCP tool can easily launch it and register it with the proxy, making it instantly visible to their local clients without any additional client-specific configuration. Because the Proxy is running the Smithy-Java service framework, we can also hot-load tools that are implemented in either the smithy-java or Coral frameworks.
### Gateway
The MCP Gateway provides a managed remote MCP platform. It uses the same technology as the Proxy to pull servers from the Registry and run them on a managed fleet. For MCP servers that are suitable for remote hosting, Gateway offers several advantages over local servers.
​
First, they have a lower barrier to entry by way of increased accessibility. A remote MCP server is just an HTTP server, so it can be called by anything that can reach it. This can be a new user or an agent working on behalf of a user on some remote machine. No local tools will need to be installed to access the full set of remote MCP services, and only a single server – the MCP Gateway – will need to be added to a user’s local MCP configuration if any configuration is necessary.
​
Second, they offer a place to put security barriers. Organizations can use MCP Gateway as a centralized proxy for managing outbound MCP traffic, allowing installation of policy-based filters on inputs and outputs that can help prevent sending internal data to third-party services over MCP. The hosted server also acts as a security bastion and can serve as an interface that allows authenticated users to access services that are otherwise network-isolated in private VPCs.
​
Third, a hosted service makes it easier for service owners to offer and manage fine-tuned workflows as tools. A service may not want to offer some or any of its APIs as tools, but instead offer tools that combine multiple APIs into well-tested workflows. For example, S3 may wish to offer a “list public buckets” tool that combines multiple API calls (ListBuckets, GetBucketPolicy) into a single action so users aren’t dependent on their models generating the right interactions between the base APIs. Deploying these workflow-like tools into managed capacity instead of as local servers installed on users’ machines allows service owners to avoid the headache of also being library vendors.
### Golden Path
MCP Gateway will be the Golden Path for creating agentic integrations for services at Amazon. The simplest integration – making a whole service available over MCP – will be as simple as adding a Pipeline approval workflow step to the service’s existing pipeline. The step will publish the service’s model and client config into the MCP Gateway registry, allowing users to access its full set of APIs.
​
More in-depth workflows will appear to users like Coral services. A pipeline that deploys tools to MCP Gateway will consist of a Lambda function and a Smithy model that describes its tools and their inputs and outputs. The Lambda can be written in any language. The model will be published to the MCP Gateway Registry with the pipeline approval step.
## Timeline
|Task|Target|Weeks to preview|Weeks to GA|Depends on|Description|
|---|---|---|---|---|---|
|Service Registry|Preview|8|6|​|​|
|Public API design|Preview|3|​|​|Design the APIs for adding, updating, and removing registry information|
|Update notifications|Preview|3|​|​|Build notification mechanism for MCP server to use to listen for updates|
|Support ingestion of non-Smithy models|Preview|2|​|​|Handle ingestion of Smithy, Coral, and OpenAPI models|
|Support ingestion of code-first modeling|GA|​|6|​|Ingest service definitions that are only defined in code. Use an LLM or other AI to synthesize a Smithy model.|
|​|​|​|​|​|​|
|Hosted MCP server|Preview|24|4|​|​|
|Public API design|Preview|3|​|​|Design APIs for managing MCP endpoints and runtime lifecycle (if necessary)|
|MCP server|Preview|6|​|​|Productionize smithy-java MCP server proof-of-concept code|
|Deployment architecture|Preview|6|​|MCP server|Design deployment infrastructure to run and scale isolated smithy-java instances for customers|
|Service registry lifecycle integration|Preview|3|​|Service registry update notifications|Active MCP servers subscribe to updates to the service registry and serve updated definitions to connected clients|
|Auth model for calls on behalf of users|Preview|4|​|Deployment architecture|Hosted MCP needs to call downstream services either as a user (with FAS credentials) or with a user-provided IAM role|
|Observability|Preview|2|​|MCP server|Emitting logs and metrics to customer accounts, potentially OpenTelemetry integration|
|User-defined billing|GA|​|4|​|Allow users to define billing models and charge callers of their hosted MCP servers|
|​|​|​|​|​|​|
|Glue logic/transformers|​|9|4|​|​|
|Public API design|Preview|3|​|​|Design APIs for adding, updating, and removing request and response transformers|
|Templating engine|GA|​|4|​|Choose a template processing engine (like Velocity) for transforming requests/responses|
|Integration modeling|Preview|2|​|​|Model the input and output types for Lambda integration with Smithy|
|Lambda integration|Preview|4|​|Integration modeling|Invoke Lambda as part of the request/response processing lifecycle|
|​|​|​|​|​|​|
|AWS integrations|​|10|4|​|​|
|Q Integration|Preview|4|​|Deployment architecture|Connect Q to MCP Gateway|
|VPC support|Preview|6|​|Deployment architecture|Support connecting to customer VPCs/VPC endpoints|
|API Gateway auto-integration|GA|​|4|Service registry, Hosted MCP server|Automatically provide MCP Gateway support for API Gateway services|
|​|​|​|​|​|​|
|Launch|​|22|10|​|​|
|ORR|​|​|6|​|​|
|Security review|​|4|​|​|Pentest and security review, ongoing throughout last part of development|
|CloudTrail integration|​|1|​|​|​|
|AWS Auth integration|​|2|​|​|​|
|Tagris integration|​|2|​|​|​|
|Metering|​|2|​|​|Charging users for bandwidth usage, API calls, recurring costs, etc.|
|Console|​|8|​|​|​|
|Documentation|​|​|4|​|Public documentation. Copy written by AWS doc writers with our assistance|
|AWS billing|​|3|​|​|Charge customers for API usage, data transfer, etc.|
|​|​|​|​|​|​|
|​|​|Preview|GA|Total|​|
|Weeks (1 dev)|​|73|24|97|Weeks for a single developer to complete all workstreams|
|Weeks (8 devs)|​|26|16|42|Weeks to completion if all tasks are fully parallelized across 8 developers|

## Appendix: Smithy-Java MCP server generation proof of concept
## Root Cause Issues using Smithy Generated MCPs
In this demo we use Q CLI and Smithy MCP to troubleshoot an event. The LLM was able to select 5+ APIs across DDB, Lambda and Cloudwatch and roll-forward a faulty change. You can watch the demo in 2X here
[internal video]
### Generate an MCP Server for any Smithy/Coral Service
We did a POC where we were able to make Claude interact to DDB without writing any glue code for the APIs. This can be extended for any service with a Coral/Smithy model. As seen in the POC all you need to do is provide the model definition and some things like auth/endpoint etc, and we create an MCP server which lets an LLM invoke APIs defined in the model.
​
This would auto-generate proxy MCP servers for any Coral service, including public AWS services.
​
[image: no caption]Video: Devcon\_DDB\_DEMO1\_5.mov [image or file in Quip]​
### Enable MCP support for an existing Coral/Smithy Service
In this demo we show how an existing Coral/smithy-java service can also be made to communicate with an LLM using MCP without any code changes.
[image: no caption]Video: Devcon\_phonetool\_demo1\_5.mov [image or file in Quip]


## Links found

| Kind | ID or name |
|---|---|
| Kingpin goal | 1047826 |
