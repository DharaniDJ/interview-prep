# `mcp-registry` User Guide

| Field | Value |
|---|---|
| Type | Quip document |
| ID | YCrIAEs3zBsX |
| Project | Federated KB / RAGAS gate (linked) |
| Words | 4145 |
| Depth | 1 |
| Found from | linked from c1GxANM1bn4B |

**Doc details as stated in the doc:**

- * version set: GitFarmService/development [version set GitFarmService/development]

## Outline

  - Support
- Getting Started and Workflow
  - Sample Workflow: Identify loopholes in CloudWatch alarms like missing alarms and redundant alarms for my Coral service
  - Sample Workflow: Create BuilderHub docs for this codebase/package
- Installation
  - Installing the tools
  - Removing the `smithy-mcp` alpha
  - Updating
- CLI Reference
  - list
  - install
  - configure
  - add-aws-bundle
  - start-server
  - create and publish
  - create-registry
  - add-service-to-registry
  - Limitation
  - MCP Registry as an MCP server

## Content

`mcp-registry` is a CLI that makes it easy to search for, install, create, run, vend, and monitor MCP servers for Agentic LLM workflows. This guide will show you how to install the `mcp-registry` CLI, how to search for and install pre-approved MCP Servers (like builder-mcp [internal link removed: console.harmony]), how to create your own MCP Server, and how to run the MCP servers from LLM clients like Q or Cline.
### Support
**DO NOT ASK FOR SUPPORT BY LEAVING COMMENTS IN THIS DOC.** Please use the following resources to get help:
* #smithy-mcp-interest (recommended)
* TT: Bug Report  [ticket create]| Feature Request [ticket create]
* Feedback Survey 🙏🏻: https://pulse.aws/survey/HYARCBUL?p=0
## Getting Started and Workflow
Working with `mcp-registry` begins with first having a scenario in mind that you would like to test through LLM agents. Once you have identified a scenario, the next step is to break it down into a series of tasks. For each task, determine if it already exists as part of existing LLM agent capabilities, pre-existing MCP servers [internal link removed: docs.hub], prompts, or if a new tool, MCP Server, or prompt is required. If a new MCP Server or tool is required, you can use `mcp-registry` to install or create it. Once completed, simply launch your LLM agent and try your scenario!
### Sample Workflow: Identify loopholes in CloudWatch alarms like missing alarms and redundant alarms for my Coral service
In this scenario, we want to audit CloudWatch for missing or redundant metrics and alarms for a given Coral service. “Missing” is defined as according to known best practices.
​
This can be broken down into the following high level tasks:
* Get existing metrics and alarms from CloudWatch
* Get the list of metrics and alarms that should exist from documentation on builderhub and wiki
* Compare these two datapoints
#### Get existing metrics and alarms from CloudWatch
Your LLM agent needs access to an MCP Server capable of communicating with CloudWatch. Fortunately, one already exists inside MCP Registry. Simply run `mcp-registry install aws-smithy-cloudwatch-mcp`.
​
Take note of the AWS account/profile and region where Coral service is deployed.
#### Get the list of metrics and alarms that should exist from documentation on builderhub and wiki
Best practices for Coral availability monitoring are already listed at [internal link removed: docs.hub]
​
Your LLM agent needs access to an MCP Server capable of reading content from internal websites. Fortunately, one already exists inside `builder-mcp`. Simply run `mcp-registry install builder-mcp`.
#### Compare these two datapoints
Ask your LLM. For example: "Using the MyServiceProd AWS profile, do an audit of my Coral cloudwatch metrics and alarms in us-west-2. Compare my metrics and alarms with the best practices as listed on [internal link removed: docs.hub]. Am I missing any alarms? Are there redundant alarms?“
​
### Sample Workflow: Create BuilderHub docs for this codebase/package
In this scenario, we want to create or update BuilderHub docs out of an existing codebase/package and propose a CR with the new changes. This can be broken down into a series of tasks:
* read the code
* read any existing BuilderHub documentation on the code
* create new documentation or suggests edits in the BuilderHub approved formatting
* create a CR to the correct repository
#### Read the code
Amazon Q can already read and summarize code if you check out the package to a local workspace. To read code on GitFarm, the LLM agent needs an MCP Server with GitFarm Access [Quip doc YCrIAEs3zBsX]
#### Read any existing BuilderHub documentation on the code
Again, Amazon Q can read existing BuilderHub documentation if it is checked out to a local workspace. To read BuilderHub documentation on GitFarm, the LLM agent needs an MCP Server with GitFarm Access [Quip doc YCrIAEs3zBsX]
#### Create new documentation or suggests edits in the BuilderHub approved formatting
This is most easily done by clever prompt engineering. Refer to AmazonBuilderGenAIPowerUsersQContext [package AmazonBuilderGenAIPowerUsersQContext] for examples on how to engineer prompts that generate the desired output. There is even a prompt creation prompt [package AmazonBuilderGenAIPowerUsersQContext, file scripts/create-prompt-chain.script.md] to assist in engineering new prompts.
#### Given documentation, create a CR to the correct repository
This requires an MCP server or tool with CR creation abilities. Fortunately, one already exists in the CRRevisionCreatorTool [package ASBXGenAITools, file src/tools/cr-revision-creator-tool.ts] within the `builder-mcp [internal link removed: console.harmony]` MCP server.
#### MCP Server with GitFarm Access
GitFarm access is gated by GitFarmService [package GitFarmService]. Since an MCP Server does not exist for GitFarmService, and GitFarmService is a Coral/Smithy modeled service, you can create an MCP Server dynamically. To do so, you need:
* service name: GitFarmService [package GitFarmService]
* model name: GitFarmServiceModel-1.0 [package GitFarmServiceModel]
* client config: GitFarmClientConfig-1.0 [package GitFarmClientConfig]
* version set: GitFarmService/development [version set GitFarmService/development]
* default client qualifier: Base.Midway.Prod [package GitFarmClientConfig, file coral-config/GitFarmMidwayAuth.config L18]
Having assembled this data, you can dynamically create the MCP server by running:

```
mcp-registry configure add-coral-tool-bundle -n GitFarmService\  
    --version-set GitFarmService/development \  
    --client-config-packages GitFarmClientConfig-1.0 \  
    --default-client-qualifier Base.Midway.Prod \  
    --model-packages GitFarmServiceModel-1.0  
    --allowed-apis findMatchingPaths, findRepositories, getBlame, \  
    getBrazilProxyRevision, getCommit, getConfig, \  
    getBrazilPackageConfigFile, getRepositoryInfo, \  
    batchGetRepositoryMetadata, getRepositoryListFile, \  
    getBlob, getLog
```
​
# User Guide
## Installation
### Installing the tools
Prerequisite: you must have Builder Toolbox [internal link removed: docs.hub] installed.
​
Use `toolbox` to install the `mcp-registry` tool:

```
toolbox install mcp-registry
```
### Removing the `smithy-mcp` alpha
If you used our previous alpha release, remove the two CLIs with `toolbox uninstall`:

```
toolbox uninstall smithy-mcp-server  
toolbox uninstall smithy-model-bundle
```
You may also remove the `~/smithy-bundles` folder. Finally, ensure that references to `smithy-mcp-server` are removed from your MCP client configurations.
### Updating
To update `mcp-registry`, run the following command:

```
toolbox update
```
## CLI Reference
`mcp-registry` supports the following subcommands:
* **list**: lists MCP servers that are available in the MCP Registry
* **install**: installs an MCP server from the registry
* **configure**: creates a new local-only MCP server for a service that is not in the MCP Registry
* **start-server**: launches an MCP server by name
* **create and publish : **Self-service on-boarding of your Coral service to MCP registry service.
* **create-registry : **Create a private registry
* **add-service-to-registry : **On-board a service to private registry.
### list
A list of servers available in the MCP Registry will be printed to the terminal. Each entry may then be installed with the `install` command.

```
Usage: mcp-registry list [-hV] [-r=<registryName>]  
List all the MCP Bundles available in the Registry  
  -h, --help      Show this help message and exit.  
  -r, --registry=<registryName>  
                  Name of the registry to list the bundles from. If not  
                    provided will list tools across all registries.  
  -V, --version   Print version information and exit.
```
#### Example usage

```
> mcp-registry list  
Pipelines  
    Description: MCP server for Pipelines  
amzn-software-builder-mcp  
    Description: Amazon Software Builder MCP server
```
### install
Installs an MCP server from the registry. It can then be launched by name with `start-server`. `install` will automatically update known MCP client configurations when run, so you do not need to manually update any client configuration files after installing a new server.

```
Usage: mcp-registry install [-hV] [--print-only] [-r=<registryName>]  
                            [--clients=<clients>]... <name>  
Downloads and adds a bundle from the MCP registry.  
      <name>                Name of the MCP bundle to install.  
      --clients=<clients>   Names of client configs to update. If not specified  
                              all client configs registered would be updated  
  -h, --help                Show this help message and exit.  
      --print-only          If specified will not edit the client configs and  
                              only print to console.  
  -r, --registry=<registryName>  
                            Name of the registry to list the bundles from. If  
                              not provided it will use the default registry.  
  -V, --version             Print version information and exit.
```
#### Example usage

```
> mcp-registry install Pipelines  
Successfully installed Pipelines
```
### configure
Configures the CLI with additional service bundles that are not from the registry

```
Usage: mcp-registry create [-hV] [COMMAND]  
Create a MCP Bundle.  
  -h, --help      Show this help message and exit.  
  -V, --version   Print version information and exit.  
Commands:  
  generic-mcp        Create a generic MCP server with custom executable  
                       commands.  
  coral-service-mcp  Create an MCP for a Coral service.  
  gateway            Create a Gateway for a MCP hosted remotely.  
  aws-service-mcp    Create an MCP for an AWS service.
```
#### create coral-service-mcp
This command generates and installs an MCP server for an arbitrary Coral service.

```
Usage: mcp-registry create coral-service-mcp [-hV] ([[--overwrite] --id=<id>  
       [--name=<name>] [-d=<description>] <coralServiceName>  
       [-a=<allowedApis>]... [-b=<blockedApis>]... -mps=<serviceModelPackages>  
       [-mps=<serviceModelPackages>]... -cps=<clientConfigPackages>  
       [-cps=<clientConfigPackages>]... -vs=<versionSet> [-vsr=<vsRevision>]  
       [-dcq=<defaultClientQualifier>] [-cqs=<clientConfigQualifiers>...]...  
       [--clients=<clients> [--clients=<clients>]... | --print-client-config]]  
       | (--input=<inputJson> | --input-file=<inputJsonFile>))  
Create an MCP for a Coral service.  
      <coralServiceName>    Name of the Coral service to create the bundle for.  
  -a, --allowed-apis=<allowedApis>  
                            List of APIs to expose in the MCP server  
  -b, --blocked-apis=<blockedApis>  
                            List of APIs to hide in the MCP server  
      --clients=<clients>   Names of client configs to update. If not specified  
                              all client configs registered would be updated  
      -cps, --client-config-packages=<clientConfigPackages>  
                            List of Client Config Brazil Package MVs  
                              (ExampleServiceClientConfig-1.0).  
      -cqs, --include-client-config-qualifiers=<clientConfigQualifiers>...  
                            Coral client config qualifiers to include in the  
                              bundle in a space-separated list. If unspecified,  
                              all config qualifiers are included. Example:  
                              --include-client-config-qualifiers Base.Prod.AAA  
                              Base.Prod.CloudAuth Base.Prod.CloudAuth.us-west-2  
  -d, --description=<description>  
                            Description of this mcp server.  
      -dcq, --default-client-qualifier=<defaultClientQualifier>  
                            Default Client Config Qualifier to use when not  
                              passed in the input  
  -h, --help                Show this help message and exit.  
      --id=<id>             Id to assign to the MCP server. This id needs to  
                              end in mcp. Eg: (aws-dynamodb-mcp)  
      --input=<inputJson>   Provide the input in json format.  
      --input-file=<inputJsonFile>  
                            Provide path to a file which contains input in json  
                              format.  
      -mps, --model-packages=<serviceModelPackages>  
                            List of Brazil Package MVs (ExampleServiceModel-1.  
                              0) which have the Coral/Smithy Model.  
      --name=<name>         Name for this MCP server. Eg: (Pipelines MCP Server)  
      --overwrite           Overwrite existing MCP server.  
      --print-client-config If specified will not edit the client configs and  
                              only print to console.  
  -V, --version             Print version information and exit.  
      -vs, --version-set=<versionSet>  
                            Version Set to use  
      -vsr, --version-set-revision=<vsRevision>  
                            Version Set revision to use. If unspecified, the  
                              latest revision is used.
```
**Support and limitations**
We support the following set of features:
* Auth: Midway, AWS Auth (default profile only)
* Protocols: RPCv2 CBOR, rest-json, aws-json
`mcp-registry` currently has these limitations:
* Inheritance is not supported yet
* CloudAuth and AAA are not supported yet
* Coral RPCv0 and v1 are not supported yet. If your service uses Coral RPCv1, `mcp-registry` will attempt to use RPCv2 CBOR instead. This protocol upgrade will work for most services, but may fail for some services that
**Example command**

```
mcp-registry create coral-service-mcp --id mcm-mcp   
--name 'Modeled Change Management (MCM) Service'   
--description "Modeled Change Management (MCM) is a tool that enables teams across Amazon to define, review, schedule and execute changes to their customer-impacting systems"  
 -mps ModeledCmApiServiceModel-1.0    
 -cps ModeledCmApiServiceClientConfig-1.0   
 --version-set ModeledCmApi/development    
 -dcq Base.Midway.Prod ModeledCmApiServiceGetCm
```
This will install an MCP server for ApolloAPIService. It will generate with the latest model and client config definitions available in the “ApolloAPIService/release” version set and use the “Base.prod.midway” client config qualifier to call the service.
### add-aws-bundle
This command generates and installs an MCP server for any public AWS service. Services are referred to by their public SDK name, like “cloudwatch” or “lambda”.

```
Usage: mcp-registry create aws-service-mcp [-hV] ([[--overwrite] --id=<id>  
       [--name=<name>] [-d=<description>] <awsServiceName>  
       [-a=<allowedApis>]... [-b=<blockedApis>]... [--read-only-apis]  
       [--clients=<clients> [--clients=<clients>]... | --print-client-config]]  
       | (--input=<inputJson> | --input-file=<inputJsonFile>))  
Create an MCP for an AWS service.  
      <awsServiceName>      Name of AWS service to create the bundle for  
  -a, --allowed-apis=<allowedApis>  
                            List of APIs to expose in the MCP server  
  -b, --blocked-apis=<blockedApis>  
                            List of APIs to hide in the MCP server  
      --clients=<clients>   Names of client configs to update. If not specified  
                              all client configs registered would be updated  
  -d, --description=<description>  
                            Description of this mcp server.  
  -h, --help                Show this help message and exit.  
      --id=<id>             Id to assign to the MCP server. This id needs to  
                              end in mcp. Eg: (aws-dynamodb-mcp)  
      --input=<inputJson>   Provide the input in json format.  
      --input-file=<inputJsonFile>  
                            Provide path to a file which contains input in json  
                              format.  
      --name=<name>         Name for this MCP server. Eg: (Pipelines MCP Server)  
      --overwrite           Overwrite existing MCP server.  
      --print-client-config If specified will not edit the client configs and  
                              only print to console.  
      --read-only-apis      Include only read-only APIs in the MCP server  
  -V, --version             Print version information and exit.
```
**Support and limitations**
The following features are not yet supported:
* EC2-Xino and rest-xml protocols
* Event streaming
* Alternative ways of providing credentials
* Unmodeled streaming
The following features are not yet supported:
* EC2-Xino and rest-xml protocols
* Event streaming
* Alternative ways of providing credentials
* Unmodeled streaming
**Example command**

```
mcp-registry create aws-service-mcp --id cloudwatch-mcp cloudwatch
```
### start-server
Launches an MCP server by name, or all installed MCP servers if no server is specified. This command should not be invoked manually. An MCP client such as Cline or Q will call this command on your behalf to interact with your MCP servers. This command does not return until `stdin` is fully drained and closed. If executed on its own in a terminal window, the command will never return.

```
Usage: mcp-registry start-server [-hV] [--registry-server] [TOOL_BUNDLES...]  
Starts an MCP server.  
      [TOOL_BUNDLES...]   Name(s) of the Tool Bundles to expose in this MCP  
                            Server.  
  -h, --help              Show this help message and exit.  
      --registry-server   Serve the registry as an MCP server  
  -V, --version           Print version information and exit.
```
#### Example usage
**Launch a server by name:**

```
mcp-registry start-server amzn-mcp
```
**Launch all installed servers:**

```
mcp-registry start-server
```
**Launch the registry MCP server:**

```
mcp-registry start-server --registry-server
```
### create and publish
create command supports three sub-commands you can use:
* `coral-service-mcp` : Create an MCP for a Coral service.
* `generic-mcp` : Create a generic MCP server with custom executable commands.
* `aws-service-mcp` : Create an MCP for an AWS service.
create and publish commands allow you to self on-board your MCP server to our MCP registry service.
​
create command creates a bundle of your service to upload. If you want to see what all flags are supported in a specific sub-command, just run `mcp-registry create {sub-command} --help` and it will print information about all supported flags and their use. For example, `coral-service-mcp` supports following flags,

```
Usage: mcp-registry create coral-service-mcp [-hV] ([[--overwrite] --id=<id>  
       [--name=<name>] [-d=<description>] <coralServiceName>  
       [-a=<allowedApis>]... [-b=<blockedApis>]... -mps=<serviceModelPackages>  
       [-mps=<serviceModelPackages>]... -cps=<clientConfigPackages>  
       [-cps=<clientConfigPackages>]... -vs=<versionSet> [-vsr=<vsRevision>]  
       [-dcq=<defaultClientQualifier>] [--clients=<clients>  
       [--clients=<clients>]... | --print-client-config]] |  
       (--input=<inputJson> | --input-file=<inputJsonFile>))  
Create an MCP for a Coral service.  
      <coralServiceName>    Name of the Coral service to create the bundle for.  
  -a, --allowed-apis=<allowedApis>  
                            List of APIs to expose in the MCP server  
  -b, --blocked-apis=<blockedApis>  
                            List of APIs to hide in the MCP server  
      --clients=<clients>   Names of client configs to update. If not specified  
                              all client configs registered would be updated  
      -cps, --client-config-packages=<clientConfigPackages>  
                            List of Client Config Brazil Package MVs  
                              (ExampleServiceClientConfig-1.0).  
  -d, --description=<description>  
                            Description of this mcp server.  
      -dcq, --default-client-qualifier=<defaultClientQualifier>  
                            Default Client Config Qualifier to use when not  
                              passed in the input  
  -h, --help                Show this help message and exit.  
      --id=<id>             Id to assign to the MCP server. This id needs to  
                              end in mcp. Eg: (aws-dynamodb-mcp)  
      --input=<inputJson>   Provide the input in json format.  
      --input-file=<inputJsonFile>  
                            Provide path to a file which contains input in json  
                              format.  
      -mps, --model-packages=<serviceModelPackages>  
                            List of Brazil Package MVs (ExampleServiceModel-1.  
                              0) which have the Coral/Smithy Model.  
      --name=<name>         Name for this MCP server. Eg: (Pipelines MCP Server)  
      --overwrite           Overwrite existing MCP server.  
      --print-client-config If specified will not edit the client configs and  
                              only print to console.  
  -V, --version             Print version information and exit.  
      -vs, --version-set=<versionSet>  
                            Version Set to use  
      -vsr, --version-set-revision=<vsRevision>  
                            Version Set revision to use. If unspecified, the  
                              latest revision is used.
```
Example usage for Coral service:

```
mcp-registry create coral-service-mcp   
--id registry-testing-mcp   
--name 'Registry Testing MCP Server'   
--description 'Testing Registry service onboarding'   
-mps RegistryTestingServiceModel-1.0   
--cps 'RegistryTestingServiceClientConfig-1.0'   
-vs RegistryTestingService/development   
-dcq Base.Development RegistryTestingService
```
Example usage for generic server relying on Toolbox:

```
mcp-registry create generic-mcp   
--id registry-generic-mcp   
--install 'toolbox install <toolbox-binary-name>'   
--name RegistryGenericMCPTest   
--run '<toolbox-binary-name>'   
--description 'Generic registry server'
```
Once you successfully run the create command, you need to run the publish command to upload the generated bundle to our registry database.

```
Usage: mcp-registry publish [-hV] [--visible] --bindleId=<bindleId> --id=<id>  
Publish an MCP server to the Registry.  
      --bindleId=<bindleId>  
                  Id of the bindle which would own this MCP server.  
  -h, --help      Show this help message and exit.  
      --id=<id>   Id of the local MCP server created using the `create` command.  
  -V, --version   Print version information and exit.  
      --visible   Whether to make the MCP server visible to everyone in the  
                    registry. Default is true
```
Example usage

```
mcp-registry publish   
--id registry-testing-mcp   
--bindleId amzn1.bindle.resource.cibs2psq3ae3vhsivlcq
```
You can run the list command again to see your on-boarded service.
​
Once you complete the on-boarding process, you can check two things:
* Bindle Resource: When you provide a Bindle in the publish command, we create an MCP registry resource within it. Before creation, we verify that the requestor has `Can Manage` permissions for the Bindle. The owner can grant MCP server modification capabilities to additional users by adding them to the resource and assign `Can Modify` permission. We perform permission checks on this resource to ensure that any update requests to the same MCP server come only from authorized users.
* MCP Registry website :You can view your service information on the MCP registry website under the "Under Assessment" tab. To move your service to the "Supported" section, you'll need to submit a ticket using the this template  [ticket create]and include a link to the completed security review.
### create-registry
`mcp-registry` now supports creation of team-scoped registry. Associating a service to private registry will remove it from Global registry. We recommend teams maintain their team-scoped servers in a private registry.  
  
**What is a private registry?**  
A private registry is an MCP server registry that is not visible to all `mcp-registry` users by default. Private registries are used to share team-specific MCP servers among a small, tightly-controlled audience. This contrasts the Global registry, whose contents are visible to everyone by default.  
  
**Note :**
* If you move to private-registry, you will have to cut us a ticket to move back to Global registry.
* Currently, You can move a service to private registry and run `install` command. We are working on supporting private registry service for other commands like `list`
**  
Quick Start  
**  
On-board your service to registry service in 2 simple steps:
* **Create a Service**: `mcp-registry create coral-service-mcp \[options\] <service-name>`
* **Publish a Service**:``mcp-registry publish —id <mcp-id> —bindleId <bindle-id> —cti <category/type/item> —security-review-link <security-review-link>`
Once you have published your service, you can use following commands to move service to private registry.
* Software Application `Can Manage` permission is required to create registry in a bindle.
* We don’t support deletion of registry as of now.

```
Create a registry.  
  -b, --bindle-id=<bindleId>  
                  Bindle ID for the registry.  
  -h, --help      Show this help message and exit.  
  -n, --registry-name=<registryName>  
                  Name of the registry.  
  -V, --version   Print version information and exit.
```
example usage:

```
mcp-registry create-registry  
--bindle-id amzn1.bindle.resource.yacugxdkegdfnnzpvcga  
--registry-name MyPrivateRegistry
```
### add-service-to-registry
You can use this command to move a service from Global registry to a private registry. Basic requirements are listed below:
* You must have service already created using`create`and`publish`command.
* You must have registry created prior to this operation.
* Caller must have`Can Add`permission in private registry resource.

```
Usage: mcp-registry add-service-to-registry [-hV] -b=<bindleId>  
       -n=<registryName> -s=<serviceId>  
Add a service to a registry.  
  -b, --bindle-id=<bindleId>  
                  Bindle ID for the service.  
  -h, --help      Show this help message and exit.  
  -n, --registry-name=<registryName>  
                  Name of the registry.  
  -s, --service-id=<serviceId>  
                  Service ID to add to the registry.  
  -V, --version   Print version information and exit.
```
​
Example usage:

```
mcp-registry add-service-to-registry  
--registry-name MyPrivateRegistry  
--service-id my-mcp-server  
--bindle-id amzn1.bindle.resource.yacugxdkegdfnnzpvcga
```
​
You can now run `install` command to install service associated with private registry.
### Limitation
* Currently, CLI doesn’t support listing servers from private registry. We will add support for it in near future.
### MCP Registry as an MCP server
`mcp-registry` has a built-in MCP server that exposes tools to dynamically locate and install new MCP servers in the middle of a session. For example, you can launch a fresh session with no installed servers and use natural language to discover the set of servers that will help you accomplish a task:

```
# q chat  
> I need to get the status of a package build. what mcp servers can help me do this?  
Let me check what MCP servers are available that might help you get the status of a package build.  
  
  
🛠️  Using tool: ListServers from mcp server mcp_registry  
 ⋮  
 ● Running ListServers with the param:  
 ⋮  {  
 ⋮    "arguments": {},  
 ⋮    "name": "ListServers"  
 ⋮  }  
Allow this action? Use 't' to trust (always allow) this tool for the session. [y/n/t]:  
  
> t  
  
 ⋮  
 ● Completed in 1.316s  
I found several MCP servers that might help with package build status:  
  
1. PackageBuilderQueueService - This appears to be directly related to package building  
2. amzn-software-builder-mcp - This is described as "Amazon Software Builder MCP server"  
3. BrazilMetaDataService - This might provide metadata about builds if you're using Brazil  
4. Pipelines - This could help if your builds are part of a pipeline  
  
To get more specific information about what each server can do, you could install one of these servers and explore its capabilities. Would you like me to install one of these servers for you to see what tools it  
provides for checking package build status?  
  
> install the first option  
I'll install the PackageBuilderQueueService MCP server for you.  
  
  
🛠️  Using tool: InstallServer from mcp server mcp_registry  
 ⋮  
 ● Running InstallServer with the param:  
 ⋮  {  
 ⋮    "arguments": {  
 ⋮      "serverName": "PackageBuilderQueueService"  
 ⋮    },  
 ⋮    "name": "InstallServer"  
 ⋮  }  
Allow this action? Use 't' to trust (always allow) this tool for the session. [y/n/t]:  
  
> y  
  
 ⋮  
 ● Completed in 0.273s  
The PackageBuilderQueueService MCP server has been successfully installed.  
  
Now you should be able to use this server to check the status of your package builds. The server will provide specific tools that you can use through Amazon Q to interact with the package building service.  
  
To use the tools provided by this server, you can now make requests like "check the status of my package build" or "list my recent package builds", and I'll be able to use the PackageBuilderQueueService tools to  
help you.  
  
Is there a specific package build you'd like to check the status of?  
  
> check the status of build 7353855429  
I'll check the status of build 7353855429 for you using the PackageBuilderQueueService.  
  
  
🛠️  Using tool: getRequestStatus from mcp server mcp_registry  
 ⋮  
 ● Running getRequestStatus with the param:  
 ⋮  {  
 ⋮    "arguments": {  
 ⋮      "requestId": 7353855429  
 ⋮    },  
 ⋮    "name": "getRequestStatus"  
 ⋮  }  
Allow this action? Use 't' to trust (always allow) this tool for the session. [y/n/t]:  
  
> t  
  
 ⋮  
 ● Completed in 0.759s  
The status of build 7353855429 is:  
• Phase: DONE  
• State: DONE  
  
This indicates that the build has completed successfully. Would you like me to get more details about this build, such as the packages included in the request?
```
​


## Links found

| Kind | ID or name |
|---|---|
| Package | AmazonBuilderGenAIPowerUsersQContext |
| Package | ASBXGenAITools |
| Package | GitFarmService |
| Package | GitFarmServiceModel |
| Package | GitFarmClientConfig |
