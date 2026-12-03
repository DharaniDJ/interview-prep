# Federated KB / self-service portal: index

Built 2026-12-02. 19 CRs, 72 docs, 23 packages (copied from `../_store`).

## Start here

| File | What it holds |
|---|---|
| `00-overview.md` | What it is, architecture, data model, APIs, numbers, decisions, who did what |
| `01-flows.md` | Every end-to-end flow, step by step, with packages, files and functions |
| `02-session-facts.md` | What you confirmed or corrected in chats, and open questions |

## CRs

| CR | Title | Author | Status | Depth | What it does | File |
|---|---|---|---|---|---|---|
| CR-132160286 | [SSSAPInterface + 1 more] Add weblab lever for search sanitization | vaddipar | SHIPPED (merged) | 1 | Adds a weblab lever to the SSS API (SSSAPInterface) so search-query PII sanitization runs only when weblab AS… | `crs/CR-132160286.md` |
| CR-156242245 | [DigitalCentralAppCoreComponents] Add WeblabFeatureGate HOC to gate new feature… | nitsekar | SHIPPED (merged) | 1 | Adds a WeblabFeatureGate higher-order component (HOC) to DigitalCentralAppCoreComponents to gate new features… | `crs/CR-156242245.md` |
| CR-156384179 | [LaunchAccelerationApplicationWebsite] Add Weblab trigger for WebSubs option in… | jinzhaof | SHIPPED (merged) | 1 | Uses WeblabFeatureGate in the Launch Acceleration website: the Web Subscriptions options in SubscriptionCreat… | `crs/CR-156384179.md` |
| CR-203616003 | [DigitalCentralService] Connected GetBusinessGroups to G2s2 | aronlin | SHIPPED (merged) | 1 | Connects the DigitalCentralService GetBusinessGroups API (the navbar business list) to the G2S2 business prof… | `crs/CR-203616003.md` |
| CR-234915446 | [LaunchAccelerationApplicationCDK] Adding pipeline monitoring | skariyat | SHIPPED (merged) | 1 | Adds pipeline health monitoring to LaunchAccelerationApplicationCDK: a new PipelineMonitoring stack with Carn… | `crs/CR-234915446.md` |
| CR-253633205 | [DigitalCentralRegistryTests] Added integration tests for capabilities APIs | nvchinta | SHIPPED (merged) | 0 | Adds an integration test framework for the Digital Central Registry Capabilities APIs in package DigitalCentr… | `crs/CR-253633205.md` |
| CR-253674620 | [DigitalCentralGenAIAssistantCDK + 1 more] update LA tool invocation test messa… | nvchinta | SHIPPED (merged) | 0 | Upgrades the critic LLM model ID in the evaluation Lambda config and changes the LA tool invocation test mess… | `crs/CR-253674620.md` |
| CR-253899062 | [DigitalCentralRegistryServiceCDK] make DCR full cicd | nvchinta | SHIPPED (merged) | 0 | Makes the Digital Central Registry (DCR) pipeline full CI/CD with automated health gating between stages. | `crs/CR-253899062.md` |
| CR-291807043 | [DigitalCentralGenAIAssistant + 3 more] Bundle missing library in lambda-transf… | nitsekar | SHIPPED (merged) | 1 | Adds libffi.so to data_files_regex_include in the lambda-transform.yml of four Python Lambda packages so the … | `crs/CR-291807043.md` |
| CR-294857363 | [DigitalCentralDataIngestionJavaLambda + 1 more] Fan out federated KB S3 sync t… | vibhuvt | SHIPPED (merged) | 0 | Turns the federated KB S3 sync Lambda from a serial loop over all registered buckets into a dispatcher/worker… | `crs/CR-294857363.md` |
| CR-296919939 | [DigitalCentralDataIngestionJavaLambdaCDK] Grant Quick Suite read access to pro… | jainrain | SHIPPED (merged) | 0 | Grants the central Quick Suite (QuickSight) service role cross-account read access to the Federated KB proces… | `crs/CR-296919939.md` |
| CR-309363745 | [DigitalCentralGenAIAssistant] Fix eval Lambda prompt bug and align Q7/Q9 groun… | nvchinta | SHIPPED (merged) | 0 | Fixes a prompt-formatting bug in the evaluation Lambda's response generation, makes eval retrieval use the Be… | `crs/CR-309363745.md` |
| CR-309431578 | [DigitalCentralGenAIEvaluationLambda] Upgrade Lambda Dockerfile from Python 3.1… | nvchinta | SHIPPED (merged) | 0 | Upgrades the EvaluationLambda Dockerfile from Python 3.10 to 3.12 and bumps numpy and pandas so the Packaging… | `crs/CR-309431578.md` |
| CR-309660807 | [DigitalCentralDataIngestionJavaLambda] Stop ingesting customer metadata sideca… | jianyume | SHIPPED (merged) | 0 | Stops the federated KB ingestion Lambda from treating a customer-supplied <document>.metadata.json as a docum… | `crs/CR-309660807.md` |
| CR-309931708 | [DigitalCentralRegistryServiceCDK] Fix monitoring: real metric names, P90 300ms… | nvchinta | SHIPPED (merged) | 0 | Fixes per-operation alarms for the Digital Central Registry service; the old alarms watched metric names that… | `crs/CR-309931708.md` |
| CR-310646237 | [DigitalCentralGenAIAssistant + 1 more] Migrate Parker to Claude Sonnet 4.6 | sindhugi | SHIPPED (merged) | 0 | Migrates Parker's response model from Claude Sonnet 4 to Claude Sonnet 4.6 (author sindhugi), ahead of Sonnet… | `crs/CR-310646237.md` |
| CR-313242936 | [DigitalCentralDataIngestionJavaLambda + 1 more] Fix weekly DataRefresh failure… | sindhugi | SHIPPED (merged) | 0 | Fixes the weekly federated KB refresh (DataRefresh to DataConnector) that failed in prod and beta, and stops … | `crs/CR-313242936.md` |
| CR-313830825 | [DigitalCentralDataIngestionJavaLambda + 1 more] Fix DataIngestion alarms, DLQ … | sindhugi | SHIPPED (merged) | 0 | Fixes DataIngestion observability and a false failure on every doc deploy (author sindhugi, linked from the F… | `crs/CR-313830825.md` |
| CR-314994308 | [DigitalCentralDataIngestionJavaLambda] fix(metadata): Skip empty STRING_LIST a… | sindhugi | SHIPPED (merged) | 0 | Skips STRING_LIST metadata attributes that have a null or empty list when DocumentMetadataConverter.transform… | `crs/CR-314994308.md` |

## Docs

| ID | Title | Words | Depth | File |
|---|---|---|---|---|
| k2rT1i6F8S7B | Federated KB sync failure: 21,689 documents missing from Parker | 4134 | 1 | `docs/chorus-k2rT1i6F8S7B.md` |
| kVxsIIksCELR | Digital Central: Backend Authorization for Tenant APIs | about 2900 | 1 | `docs/chorus-kVxsIIksCELR.md` |
| 00UGAPIaaEmw | Digital Central and DAIS: Framework Analysis | 5662 | 1 | `docs/quip-00UGAPIaaEmw.md` |
| 0CCtAtq2DZY3 | Amplify v0 / High Level Design Document | 7370 | 1 | `docs/quip-0CCtAtq2DZY3.md` |
| 0Vl8AW78xbnN | Federated KB’s Self Service Portal Bug Bash | 3195 | 0 | `docs/quip-0Vl8AW78xbnN.md` |
| 1gs9AaWxrwam | \[LLD\] YMS Federated Pause Widget in Cancellation Flow | 14731 | 1 | `docs/quip-1gs9AaWxrwam.md` |
| 29K7AHvriHAX | Digital Central Strategy \[WIP\] | 2025 | 0 | `docs/quip-29K7AHvriHAX.md` |
| 3mFkAlPWCer0 | DAIS - Component Lifecycle | 620 | 2 | `docs/quip-3mFkAlPWCer0.md` |
| 45lpAWuKQaz7 | [💬](#comment-1)Subscription Hub Revamp Design | 7308 | 1 | `docs/quip-45lpAWuKQaz7.md` |
| 5QnhAJ6NOVET | Digital Central: Model and Knowledge Base and Evaluation | 6117 | 0 | `docs/quip-5QnhAJ6NOVET.md` |
| 6V5MAEYXa5Nt | MCP Gateway: API Gateway for LLMs and Agents | 2990 | 1 | `docs/quip-6V5MAEYXa5Nt.md` |
| 7XpuAj8gJo4l | DPMC/DC Collaboration and Strategy \[WIP\] | 3000 | 2 | `docs/quip-7XpuAj8gJo4l.md` |
| 7ydZAM9P6wAk | Digital Central: Multi-turn Chatbot Conversations | 6382 | 0 | `docs/quip-7ydZAM9P6wAk.md` |
| 8OPuA5vmQjkR | Digital Central MLP Tech Strategy | 10240 | 2 | `docs/quip-8OPuA5vmQjkR.md` |
| 8inRAaI20WiA | Digital Central Federated Documentation Website Tech Strategy | 6844 | 2 | `docs/quip-8inRAaI20WiA.md` |
| 9JlfA6RKZ6VI | DAIS - Package Development and Deployment | 2035 | 2 | `docs/quip-9JlfA6RKZ6VI.md` |
| A9jmA0XTFQty | Digital Central: Tenant Onboarding Guide | 3740 | 0 | `docs/quip-A9jmA0XTFQty.md` |
| BPe4Ay4coRg1 | DC Access Control - Server Side Authorization LLD | 5745 | 0 | `docs/quip-BPe4Ay4coRg1.md` |
| BfQDAcmIPrDz | Amplify AI Integration with Digital Central | 4943 | 1 | `docs/quip-BfQDAcmIPrDz.md` |
| CxkzApg98aGw | Parker Conversation Analysis and Improvements | 4895 | 0 | `docs/quip-CxkzApg98aGw.md` |
| CyuuAFTNzB0z | \[PE Review OH\] Business Profile Config Store with Business Identifier | 4764 | 1 | `docs/quip-CyuuAFTNzB0z.md` |
| EjtHANU0nwXE | DAIS - Migrating Existing Tools to Digital Central | 499 | 2 | `docs/quip-EjtHANU0nwXE.md` |
| F0FbA9arDiEh | Threat Model for QDeveloperMaestro | 8331 | 1 | `docs/quip-F0FbA9arDiEh.md` |
| FfVuA6HWoBW1 | DAIS - Package Hosting Service | 1046 | 2 | `docs/quip-FfVuA6HWoBW1.md` |
| GIubAhF3W95F | DC Managed Authorizer Lambda Runbook | 2178 | 1 | `docs/quip-GIubAhF3W95F.md` |
| GUzbAzfruj42 | Feature Gating in Digital Central | 1295 | 0 | `docs/quip-GUzbAzfruj42.md` |
| Guq1AZilNeP1 | Digital Central Portal’s Functional Capabilities V2 | 3987 | 2 | `docs/quip-Guq1AZilNeP1.md` |
| ICnFAvwASHEZ | Digital Central: How is it Built? | 4658 | 0 | `docs/quip-ICnFAvwASHEZ.md` |
| INejAhUyinMT | Digital Acceleration Capabilities Research | 1814 | 0 | `docs/quip-INejAhUyinMT.md` |
| ITqRAJGCApcb | Digital Central Service Options | 795 | 2 | `docs/quip-ITqRAJGCApcb.md` |
| J39vAAm05l5d | DA [💬](#comment-1)Application Migration on Digital Central | 8471 | 1 | `docs/quip-J39vAAm05l5d.md` |
| JXN6ARMbfKbF | Federated KB’s POC | 584 | 0 | `docs/quip-JXN6ARMbfKbF.md` |
| KIlFAO45C6QP | [💬](#comment-1)Digital Central Documentation Search | 6640 | 1 | `docs/quip-KIlFAO45C6QP.md` |
| MvvxAf7PooY4 | Digital Central - Data Ingestion Pipeline LLD | 8540 | 0 | `docs/quip-MvvxAf7PooY4.md` |
| PpkHAkaPD04C | Federation One \(F1\) | 7354 | 2 | `docs/quip-PpkHAkaPD04C.md` |
| Qkz8AwyQMqTP | DC - Data Ingestion Pipeline Task Breakdown | 749 | 1 | `docs/quip-Qkz8AwyQMqTP.md` |
| RB9FA6Rw5gax | DAIS vs Alternate Solutions | 3316 | 2 | `docs/quip-RB9FA6Rw5gax.md` |
| RDlDA1iYghVk | Digital Central - Feature Registry POC | 2867 | 2 | `docs/quip-RDlDA1iYghVk.md` |
| SlPFA2w1oKNj | Digital Central: Parker Onboarding Guide | 4247 | 0 | `docs/quip-SlPFA2w1oKNj.md` |
| U271ABIEVclF | Digital Central UI Architecture | 7925 | 1 | `docs/quip-U271ABIEVclF.md` |
| Ub69AXYIF9hK | Digital Central: Service Registry Backend | 9750 | 1 | `docs/quip-Ub69AXYIF9hK.md` |
| UrYGAayykC2F | Digital Central: Expanding Tools Available to Parker | 6414 | 0 | `docs/quip-UrYGAayykC2F.md` |
| VSFKAvWJs3FF | Technical Design Doc: Parker Launch Assist | 7289 | 0 | `docs/quip-VSFKAvWJs3FF.md` |
| Vt7oAkaHoDll | **DAIS - Overview | 4322 | 1 | `docs/quip-Vt7oAkaHoDll.md` |
| Wo0nAmQaaz5P | [💬](#comment-1) DAIS and The Problems of Micro Architecture | 2833 | 2 | `docs/quip-Wo0nAmQaaz5P.md` |
| YCrIAEs3zBsX | `mcp-registry` User Guide | 4145 | 1 | `docs/quip-YCrIAEs3zBsX.md` |
| Zh8VAK1b7QoP | Amplify AI - Product Review 11/6 | 5564 | 1 | `docs/quip-Zh8VAK1b7QoP.md` |
| ZtYZAuNqTicc | [💬](#comment-1)Digital Central Business Identifier | 5817 | 1 | `docs/quip-ZtYZAuNqTicc.md` |
| a5JDAal1TCFG | DAIS -Roadmap | 6779 | 2 | `docs/quip-a5JDAal1TCFG.md` |
| bMbAAaU5iE40 | 2026 Goals : Resources and Guidance | 3591 | 2 | `docs/quip-bMbAAaU5iE40.md` |
| c1GxANM1bn4B | Digital Central Chatbot Implementation Strategy | 11052 | 0 | `docs/quip-c1GxANM1bn4B.md` |
| c9XWAcuSIP6h | Parker AI Chatbot - Test Strategy | 4649 | 0 | `docs/quip-c9XWAcuSIP6h.md` |
| cCauAbWjmcGl | Why Meridian is being adopted across DA | 460 | 1 | `docs/quip-cCauAbWjmcGl.md` |
| d4EnAuhNVhaM | Parker Conversation History - Low Level Design | 4306 | 0 | `docs/quip-d4EnAuhNVhaM.md` |
| dKJAAiNd2CKe | DCI & Pricing consoles - DC integration | 272 | 2 | `docs/quip-dKJAAiNd2CKe.md` |
| eHHRADcVqGrb | ClientX High Level Work Back Plan | 24426 | 2 | `docs/quip-eHHRADcVqGrb.md` |
| eYQlAauDPJOX | State of Play: Agentic AWS AuthN/Z | 3300 | 1 | `docs/quip-eYQlAauDPJOX.md` |
| fhrNAUV6PIPH | Parker: Knowledge Base’s Federation and Evaluation Strategy | 3786 | 0 | `docs/quip-fhrNAUV6PIPH.md` |
| fot4Ayb4Q9IU | Digital Central Search BRD | 2914 | 1 | `docs/quip-fot4Ayb4Q9IU.md` |
| gXvLAMdbOTYB | DC Metrics Instrumentation Design | 8072 | 2 | `docs/quip-gXvLAMdbOTYB.md` |
| isIkAotX8iBQ | Digital Central: UI Architecture and Federation | 9963 | 0 | `docs/quip-isIkAotX8iBQ.md` |
| kaWEAeuN7l4P | Digital Central Portal Technical Strategy | 13483 | 2 | `docs/quip-kaWEAeuN7l4P.md` |
| lUZ4AWbZuZ1P | Federated Knowledge Bases - Low Level Design | 5231 | 0 | `docs/quip-lUZ4AWbZuZ1P.md` |
| mcCpAzgnHmXf | Digital Central Admin Requirements | 2336 | 2 | `docs/quip-mcCpAzgnHmXf.md` |
| owTbAbasaI5C | Digital Central Chatbot: Open Items and Questions | 651 | 1 | `docs/quip-owTbAbasaI5C.md` |
| u46wA2vgiBEl | \[2024-04-29\] Samurai Review Comments: Architecture for Digital Central using Katal + Mo… | 946 | 1 | `docs/quip-u46wA2vgiBEl.md` |
| uDKtAj6HWqJq | DAIS - Terminology | 462 | 2 | `docs/quip-uDKtAj6HWqJq.md` |
| ucebAONFNXVU | Digital Central Service Data Collection Strategy | 5333 | 1 | `docs/quip-ucebAONFNXVU.md` |
| vZ6mAQNmFzm6 | Digital Central’s GenAI Ecosystem - Mental Model | 13583 | 0 | `docs/quip-vZ6mAQNmFzm6.md` |
| x5HsAbw1b8zX | 2026 Proposed ClientX STeam and VP Goals | 2591 | 2 | `docs/quip-x5HsAbw1b8zX.md` |
| x6JOAjhY5NOy | Federated Data Sources - UI Flow & Access Control | 1820 | 0 | `docs/quip-x6JOAjhY5NOy.md` |
| zUq6A37Plsyc | Digital Central’s GenAI Ecosystem Moving Forward | 8841 | 0 | `docs/quip-zUq6A37Plsyc.md` |

## Packages

| Package | What it is | Depth | File |
|---|---|---|---|
| DigitalAccelerationDocumentation | Next.js documentation site for Digital Acceleration services; its content folders feed the DADocGen knowledge… | 0 | `packages/DigitalAccelerationDocumentation.md` |
| DigitalCentralAppCoreComponents | Reusable Meridian-based React components, hooks and providers for tenant apps on the Digital Central website | 0 | `packages/DigitalCentralAppCoreComponents.md` |
| DigitalCentralConsoleRegistryWebsite | Admin Console website (DigitalCentralConsoleRegistry) for registering capabilities and knowledge bases | 0 | `packages/DigitalCentralConsoleRegistryWebsite.md` |
| DigitalCentralDNSCDK | CDK package and pipeline that manage the Digital Central public DNS hosted zone and the cross-account DNS del… | 0 | `packages/DigitalCentralDNSCDK.md` |
| DigitalCentralDataIngestionJavaLambda | Java Lambda handlers for the Digital Central data ingestion pipeline (Federated KB, Parker documents) | 0 | `packages/DigitalCentralDataIngestionJavaLambda.md` |
| DigitalCentralDataIngestionJavaLambdaCDK | CDK infrastructure and pipeline definition for the data ingestion Lambdas | 0 | `packages/DigitalCentralDataIngestionJavaLambdaCDK.md` |
| DigitalCentralDataIngestionJavaLambdaTests | Hydra/JUnit5 integration tests for the data ingestion Lambdas | 0 | `packages/DigitalCentralDataIngestionJavaLambdaTests.md` |
| DigitalCentralGenAIAssistant | Python Lambda backend for Parker, the Digital Central chatbot (websocket chat, feedback, evaluation handlers) | 0 | `packages/DigitalCentralGenAIAssistant.md` |
| DigitalCentralGenAIAssistantCDK | TypeScript CDK package that defines the Digital Central GenAI Assistant (Parker) infrastructure and its deplo… | 0 | `packages/DigitalCentralGenAIAssistantCDK.md` |
| DigitalCentralJavaCommons | Shared Java library for Digital Central services (JWT auth, business permission decoding, DynamoDB proxy) | 0 | `packages/DigitalCentralJavaCommons.md` |
| DigitalCentralMCPGatewayCommonsCDK | Lightweight CDK library with the types, constants and a schema-validation script used to federate MCP Gateway… | 0 | `packages/DigitalCentralMCPGatewayCommonsCDK.md` |
| DigitalCentralMCPGatewayInterceptorLambda | Python Lambda holding the request and response interceptors for Digital Central's MCP Gateway (JWT verificati… | 0 | `packages/DigitalCentralMCPGatewayInterceptorLambda.md` |
| DigitalCentralMCPGatewayInterceptorLambdaTests | Hydra integration test package for the MCP Gateway request and response interceptor lambdas | 0 | `packages/DigitalCentralMCPGatewayInterceptorLambdaTests.md` |
| DigitalCentralNavbarCDK | CDK infrastructure and pipeline for the Digital Central Navbar, a Next.js SSR app on ECS Fargate with CloudFr… | 0 | `packages/DigitalCentralNavbarCDK.md` |
| DigitalCentralRegistryClientConfig | Coral client configuration package (endpoints per stage) for the Digital Central Registry client | 0 | `packages/DigitalCentralRegistryClientConfig.md` |
| DigitalCentralRegistryJavaClient | Generated Coral Java client for the Digital Central Registry service | 0 | `packages/DigitalCentralRegistryJavaClient.md` |
| DigitalCentralRegistryModel | Smithy 2.0 model package defining the API of the Digital Central Registry service (capabilities and Federated… | 0 | `packages/DigitalCentralRegistryModel.md` |
| DigitalCentralRegistryService | Java 21 Coral service on AWS Lambda (API Gateway proxy) for the Digital Central Registry: a capability regist… | 0 | `packages/DigitalCentralRegistryService.md` |
| DigitalCentralRegistryServiceCDK | CDK infrastructure and self-mutating pipeline definition for the Digital Central Registry service (Coral Lamb… | 0 | `packages/DigitalCentralRegistryServiceCDK.md` |
| DigitalCentralRegistryTests | Java JUnit 5 integration test package for the Digital Central Registry service, run through Hydra | 0 | `packages/DigitalCentralRegistryTests.md` |
| DigitalCentralSearchService | Coral-based Java service providing search, search suggestions and search feedback for Digital Central, backed… | 0 | `packages/DigitalCentralSearchService.md` |
| DigitalCentralSearchServiceCDK | CDK infrastructure and self-mutating pipeline for the Digital Central Search Service: ECS Fargate service, AP… | 0 | `packages/DigitalCentralSearchServiceCDK.md` |
| DigitalCentralService | Coral Java service (DigitalCentralConsoleService) for Digital Central authorization and business management A… | 0 | `packages/DigitalCentralService.md` |
