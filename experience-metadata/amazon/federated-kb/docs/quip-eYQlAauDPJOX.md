# State of Play: Agentic AWS AuthN/Z

| Field | Value |
|---|---|
| Type | Quip document |
| ID | eYQlAauDPJOX |
| Project | Federated KB / RAGAS gate (linked) |
| Words | 3300 |
| Depth | 1 |
| Found from | linked from c1GxANM1bn4B |

## Outline

- [💬](#comment-1)What are customers doing?
- What problems are customers facing?
- What exists currently?
- Considerations
- [💬](#comment-12)Option 1: Extending the MCP Clients
  - Pros
  - Cons
- Option 2: Smithy MCP
  - Pros
  - Cons
- [💬](#comment-18)Option 3: MCP Gateway
  - Pros
  - Cons
- Resources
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
  - Comment Thread 11 {#comment-11}
  - Comment Thread 12 {#comment-12}
  - Comment Thread 13 {#comment-13}
  - Comment Thread 14 {#comment-14}
  - Comment Thread 15 {#comment-15}
  - Comment Thread 16 {#comment-16}
  - Comment Thread 17 {#comment-17}
  - Comment Thread 18 {#comment-18}
  - Comment Thread 19 {#comment-19}

## Content

## [💬](#comment-1)What are customers doing?
[💬](#comment-2)Customers want to be able to create their own agentic workflows using custom sets of tools using frameworks like Phoenix [internal link removed: beta.console.harmony]. Building their own custom workflows allows them to tailor the experience for their own customers, both improving the accuracy of the flow but also improving the response speed by eliminating unneeded tools. Some of those [💬](#comment-3)agentic workflows will involve invoking tools on remote MCP servers that are either protected with [💬](#comment-4)SigV4 or Midway. Some of these agentic workflows might need to use the environment identity, normally a role in a service account handling a request, or a customer’s identity passed through FAS.
## What problems are customers facing?
Presently, through any vehicle of choice (CLI, Jupyter Notebook, Container, Lambda, etc), there is no consolidated way to indicate what credentials to use when connecting to an MCP server, let alone connecting an agent to an MCP server. What this means is that if you want to vend an MCP server you need to either: (a) vend your own custom MCP client or (b) create **two** MCP servers: a local [💬](#comment-5)MCP server that fetches credentials from the environment and forwards them to your (2) actual MCP server hosted in your NAWS account(s). This also means that it’s very difficult for what ever is invoking the agent to change/specify who to run the credentials as on an call by call basis. What if one of the MCP servers itself wants to make calls [💬](#comment-6)(via FAS token) using the credentials of the agent/customer who invoked it?
​
This is leading to duplication work for MCP server engineers and making the whole MCP ecosystem, in AWS anyway, much less plug and play than it should be.
## What exists currently?
There is the AmazonInternalMCPServer [package AmazonInternalMCPServer] mono-repo which contains a bunch of tools authored by different folks to connect to various internal services. There is no native SigV4 support that I can find in this package.
​
There is the Phoenix Agents SDK [internal link removed: beta.console.harmony] which is built on top of the Python MCP SDK. It allows for seamless integration of multiple MCP clients and tools into an agentic system along with utilities like guardrails, metrics and logging.
​
There is Smithy MCP [Quip doc YCrIAEs3zBsX: Smithy MCP Tools guide alpha] which allows for service teams to generate a definition which the Smithy MCP Server understands, allowing customers to connect to their Coral/Smithy powered API.
## Considerations
* There exist different API Authorization Schemes, ideally what is chosen won’t clash with other authorization mechanisms
* Ideally [💬](#comment-7)this should require zero local MCP servers to accomplish, only an MCP client and many remote MCP servers
* [💬](#comment-8)Credential routing might need to be considered, but probably can be deferred
 * ex: invoke these MCP servers with environment credentials but invoke these other agents with incoming credentials
* Probably will require having custom MCP server registration for agents and/or a custom transport for MCP clients
* For the purpose of SigV4 authorization, [💬](#comment-9)restricting access to specific tools, resources, prompts, and completions via IAM policy [💬](#comment-10)would be beneficial
 * ex: via some ARN pattern
 * [💬](#comment-11)arn:aws:kgs:us-west-2:000000000000:mcp/tool/*  
OR
 * arn:aws:mcp:us-west-2:000000000000:tool/*
* We’ll need to decide as to whether to consolidate all this under a single serviceId (ex: aws-mcp) or, for example, use the existing serviceIds of services implementing the MCP server(s)
## [💬](#comment-12)Option 1: Extending the MCP Clients
This would involve creating a custom implementation of the [Client](https://github.com/modelcontextprotocol/typescript-sdk/blob/main/src/client/index.ts) that would accept things in the constructor like we’d find in the standard AWS SDK [AWS docs: migrate-client-constructors] like credentials, endpoint, region, and serviceId. This would need to be done in every desired/supported languages (ex: Java, TypeScript, Python). Since it would extend the standard MCP client it could be used anywhere the normal client could, like in the Phoenix framework, though Phoenix would need to be updated to allow registering MCP clients via object reference.
### Pros
* Allows for maximum flexibility as it’s the lowest level we can get
 * Can also explore writing a similar client for Midway enabled endpoints
* Teams could build off of this to automate various aspects (ex Smithy MCP)
* Can share a lot of the same providers and utilities (ex credential providers) as the SDKs as well
### Cons
* Doesn’t solve for toggling between server and customer credentials
* Would require continual effort to keep the various MCP-SDKs up to date with their AWS-SDK counter parts and MCP base SDK
## Option 2: Smithy MCP
Specific details on Smithy MCP can be found here [Quip doc YCrIAEs3zBsX: Smithy MCP Tools guide alpha]. It appears to be a framework for converting any Coral/Smithy Model into what appears to be MCP tools for each of available API operations. You can then register the Smithy MCP server with any given MCP client to then interact with the services you’ve generated models for.
### Pros
* [💬](#comment-13)Supports SigV4
* Easy to get started for any AWS service that publishes a Coral or Smithy Model
* Seems to support toggling AWS profiles via NL
 * [💬](#comment-14)[💬](#comment-15)I’m curios if there are guardrails to prevent confused deputy situations or purposeful jail breaks
### Cons
* Doesn’t solve for toggling between server and customer credentials
* [💬](#comment-16)It does not appear it’s possible for service teams to publish the required bundled as part of their standard build yet
 * It’s also unclear how it customers would be expected to use this in a more productionized way, for example: would someone package N bundles with Smithy MCP server? Does it need to be a server? Should there be a single server per bundle?
* It’s unclear how you might go about invoking this in a programmatic way (ex:[💬](#comment-17) in a Lambda)
* It’s limited to what is in your model, which may not be suitable for your use case
* No mention of supporting resources, prompts or completions
* No mention of supporting dynamic tools/resources/prompts
## [💬](#comment-18)Option 3: MCP Gateway
Specific details on MCP Gateway can be found here. [Quip doc 6V5MAEYXa5Nt: MCP Gateway API Gateway for LLMs and Agents] This appears to be a fully managed MCP server service with a bunch of extra features including a MCP server registry, client/agent generation, auto generation of AWS services as MCP Servers and integrations with Pipelines.
### Pros
* Has all the benefits of Smithy MCP
* Has fully managed MCP Server hosting
* Has MCP Server/Agent gateway/proxy to abstract the many available services
 * [💬](#comment-19)I could not find details as to how this would avoid confused deputy scenarios
* Will have all AWS services available
### Cons
* The current ETA for this is anywhere between 42 to 97 weeks, assuming it goes smoothly
* Has the same detriments as Smithy MCP
* Appears to have even less customization as it’s 100% hands off
## Resources
* Agentic AWS AuthN/Z - 20250501 [Quip doc v0RhA9p7eCa7]
* AWS Commerce platform and MCP server data perimeter challenges [Quip doc NAZKAWScSNK5]
* Smithy MCP Tools guide \(alpha\) [Quip doc YCrIAEs3zBsX]
* MCP Gateway: API Gateway for LLMs and Agents [Quip doc 6V5MAEYXa5Nt]
* Untitled [Quip doc eYQlAauDPJOX: State of Play Agentic AWS AuthNZ]
* [Phoenix Slack Thread](https://amzn-aws.slack.com/archives/C07FQ6RK37G/p1746032226573459)
* [MCP Slack Thread](https://amzn-aws.slack.com/archives/C08BHHZN5NW/p1746051662577839)
* [#phoenix-maestro-interest](https://amazon.enterprise.slack.com/archives/C07FQ6RK37G)
* Phoenix Docs [internal link removed: beta.console.harmony]
* Knowledge Graph Service [wiki: AWS / PLANK / KnowledgeGraphService]


## Comments

### Comment Thread 1 {#comment-1}

> What are customers doing?

Mohan Gandhi: Do we want to consider external customers as well? For example, Q-cli provides options for attaching to a local MCP. As it aims to support remote tools across different enterprise boundaries, then it may require IDC/SAML for identity and authentication provider. I know I am jumping ship, but we should not limiting to just internal / SigV4 APIs right?
👍 1

Wes Hanney: It's a valid consideration but we'll probably need to address them as customer demand calls for it

Mohan Gandhi: We (from SageMaker) have customers like Vanguard asking for it.

Brandon Adame: My team (AWS Supply Chain) is also exploring this for some external customers

### Comment Thread 2 {#comment-2}

> Customers

Brandon Adame: Should we define which customers we're targeting in this doc? That may effect which solutions we propose. 

For example some servers provide functionality for Amazon employees and would need Midway auth. Other servers may serve external AWS customers and would need sigv4 auth.

### Comment Thread 3 {#comment-3}

> agentic workflows

Mackenzie Zastrow: Are you primarily discussing hosted (cloud) agents or local agents?

Wes Hanney: Unless there's a specific reason why we couldn't solve for both I'd say both.

### Comment Thread 4 {#comment-4}

> SigV4

Vinay Kushwaha: Sigv4 is used by public AWS services and also internal AWS services for service to service authorization. I think we need to differentiate these two use-cases as AuthZ pattern is quite different in both cases.

### Comment Thread 5 {#comment-5}

> MCP serve

Vinay Kushwaha: Local MCP server are adapter from MCP contract to service specific contract. Do we need a remote MCP server if there is already a local server?

Wes Hanney: I'd say yes, as you'd have to write that server in any language someone wants to use it in. As opposed to just having a centralized SigV4 enabled client that is written once for all languages

### Comment Thread 6 {#comment-6}

> (via FAS token)

Vinay Kushwaha: This is common for AWS services who are trying to access resources owned by the caller but if this is for service to service AuthZ for internal services, using the service identity for AuthZ is a common pattern.
👍 1

### Comment Thread 7 {#comment-7}

> this should require zero local MCP servers

Mike Larsen (Coral): The reason that local has generally happened first is that the MCP spec is pretty weak on handling any sort of AuthN at all (I think maybe OAuth).

Local is also more preferable because otherwise you need the remote server to provide some sort of credential delegation/management, which is actually much bigger of a problem security-wise than you'd expect. (I say this from the experience of owning Coral Diver, which performs this function for non-MCP cases across a bunch of non-AWS orgs).
👍 1

Zongren Liu: Additionally, local servers provides native access to local resources, e.g. file systems resources, which is hard to remote MCP servers to reach to.

These two types are more complementary to each other, though being local often times there's no need to solve security problems, that's perhaps a reason why we see majority of MCP servers currently in Amazon are local ones.

Wes Hanney: I mean we'll need to almost definitely move away from local files in an agent to agent world

Or specifically have the ability to transmit data between agents/mcp servers to perform the actions they need

### Comment Thread 8 {#comment-8}

> Credential routing might need to be considered, but probably can be deferred

Cagatay Cali: I do observe MCP servers have environment variables pass through for credentials, if the MCP server uses local credentials to access AWS resources which is happening at the moment is just works.

But in case of FAS credentials to access customer resources in MCP is another part, we use FAS creds in production to access customer resources but getting a FAS credential is not easy as it's supposed to be, teams needs approvals and all sorts of quality bar we set apply to the server who uses FAS creds to act behalf of user.

Service teams who builds MCP servers for accessing user's resources should be an AWS service and the given server should accept the sigv4 creds from environment i expect, let me know if i'm wrong ^^

Dean Schmigelski: In the case of Maestro "credential routing" is handled as a field in the request. For example an MCP Client (Maestro) will make a call to an MCP Server(Extension team). The auth between the two is handled as the Extension team has allowlisted Maestro as a called. 

For the credentials, this is solved in the current state through encryption. Maestro will send encrypted FAS creds that only the MCP Server it is calling can decrypt.

Wes Hanney: Maestro?

Brandon Adame: https://quip.com/WUP9EA2SA9K I'm curious to hear more about your use case and implementation, do you have a doc you can share?
👍 1

Dean Schmigelski: Has not been implemented but this is a doc from a bit ago https://quip.com/m873AaN1YXH8#temp:C:COSea0cf67e3e40410f8e4b2a1e8 unsure if there are deviations with recent work https://quip.com/SdO9EACy249

### Comment Thread 9 {#comment-9}

> restricting access to specific tools, resources,

Vinay Kushwaha: Is this controlled by the service owning the tool/resources?

### Comment Thread 10 {#comment-10}

> would be beneficial

Mike Larsen (Coral): I doubt any system would pass a security review without significant effort put into least-privilege policies.

Wes Hanney: Can you elaborate? I personally don't see this as any more complex than current auth around SDK clients

### Comment Thread 11 {#comment-11}

> arn:aws:kgs:us-west-2:000000000000:mcp/tool/*

Brandon Adame: I assume this would be the IAM Action? What would the Resource be?

Wes Hanney: I'm not sure! I suppose if we also make a custom MCP server it could be anything. At the very minimum it would be something like APIGW with `execute-api` and then the resources would be the paths

### Comment Thread 12 {#comment-12}

> Option 1: Extending the MCP Clients

Dean Schmigelski: Have we looked at the recently merged auth pr https://github.com/modelcontextprotocol/python-sdk/pull/255

Additionally, is it possible that instead of a new client we have an Amazon compliant Transport implementation https://modelcontextprotocol.io/docs/concepts/transports#custom-transports

Wes Hanney: Yea writing Transports would be potentially a way to go about it

### Comment Thread 13 {#comment-13}

> Supports SigV4

Brandon Adame: I don't think it supports it in a way that solves the problem statement in this doc. Currently it can pull AWS credentials from the server's local environment, but there is no way for a client to pass their own credentials. It assumes the client and server are owned by the same entity and running in the same environment

Mike Larsen (Coral): Delegating permissions is a pretty tricky problem, and we (Coral) have already been burned by our experience with Diver. If you're going to accept Midway and then call with other credentials, your centralized tool has to have permissions that can do at least everything that every one of your users is able to do. This is an incredible concentration of permissions that makes the delegator potentially as impactful as the AuthN/AuthZ runtime itself.

### Comment Thread 14 {#comment-14}

> I’m curios if there are guardrails to prevent confused deputy situations or purposeful jail breaks

Mike Larsen (Coral): Can we articulate what the attack is here? I'd have to check, but I don't think Smithy MCP lets the caller control where the credentials come from over MCP itself -- the only control is in config/how Smithy MCP is exec'ed

Wes Hanney: See here: https://quip.com/YCrIAEs3zBsX#temp:C:MPWb8a1600e337d411284c951926

It seems to imply you can tell the agent (or something) to use a separate profile for a separate set of commands

This -might- mean the LLM could hallucinate the wrong (but present) profile OR some malicious tool injects a prompt to do something

Mike Larsen (Coral): I'll have to re-check the interface, but I think it's very possible to add guardrails here (configure an allowlist for region/profile/etc).

### Comment Thread 15 {#comment-15}

> I’m curios if there are guardrails to prevent confused deputy situations or purposeful jail breaks

Mike Larsen (Coral): Can we articulate what the attack is here? I'd have to check, but I don't think Smithy MCP lets the caller control where the credentials come from over MCP itself -- the only control is in config/how Smithy MCP is exec'ed

Wes Hanney: See here: https://quip.com/YCrIAEs3zBsX#temp:C:MPWb8a1600e337d411284c951926

It seems to imply you can tell the agent (or something) to use a separate profile for a separate set of commands

This -might- mean the LLM could hallucinate the wrong (but present) profile OR some malicious tool injects a prompt to do something

Mike Larsen (Coral): I'll have to re-check the interface, but I think it's very possible to add guardrails here (configure an allowlist for region/profile/etc).

### Comment Thread 16 {#comment-16}

> It does not appear it’s possible for service teams to publish the required bundled as part of their standard build yet

Mike Larsen (Coral): We are building a registry service that teams will be able to publish to in their pipeline, and then Smithy MCP users internally would be able to pull definitions from that registry.

Brandon Adame: Is that the "MCP Gateway" I've seen mentioned? And is it only supporting internal use (within Amazon) or would it support external AWS customers too?

Mike Larsen (Coral): We're working on internal

(internal right now, external later)
👍 1

### Comment Thread 17 {#comment-17}

> in a Lambda

Zongren Liu: What does "Smithy MCP server" mean here in practice?

For remote MCP servers, at least with SSE it requires maintain a long-lived connection between server and client, to enable client to server communication.

We've (cc https://quip.com/JFB9EAWqaJR) implemented and deployed ECS Fargate based version, not sure if anyway tried out Lambda based with APIGateway web-socketing?

Wes Hanney: Based on the docs it seems to be a CLI based STDIO local server

Zongren Liu: Thanks, got it, would be interesting to know if anyone else implemented remote MCP servers in AWS.

### Comment Thread 18 {#comment-18}

> Option 3: MCP Gateway

Dean Schmigelski: More or less our own gateway, Maestro as considering a Coral Proxy layer which would play well with CoralRPC calls in https://quip.com/m873AaN1YXH8#temp:C:COS2d5fbbacce00456b9de6b7fce


Wes Hanney: Ooo, the fact you went straight for containers has me already liking it. XD

Dean Schmigelski: 🙃 ...lambda... 🙃

### Comment Thread 19 {#comment-19}

> I could not find details as to how this would avoid confused deputy scenarios

Mike Larsen (Coral): This is actually a fair amount of the security design work -- at a high level, the gateway would have to take the calling user identity and do a combination of AuthZ checking and passing context about the caller to services that support it.

Depending on the Auth system used by the downstream service, this could involve stuff similar to FAS or CloudAuth's upcoming DelegatedAuth. The service may have to do some form of support to cooperate to make this safe.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | YCrIAEs3zBsX |
| Quip doc | 6V5MAEYXa5Nt |
| Quip doc | v0RhA9p7eCa7 |
| Quip doc | NAZKAWScSNK5 |
| Package | AmazonInternalMCPServer |
| Wiki page | AWS/PLANK/KnowledgeGraphService/ |
