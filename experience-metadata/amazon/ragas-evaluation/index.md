# RAGAS evaluation gate: index

Built 2026-12-02. 25 CRs, 56 docs, 8 packages (copied from `../_store`).

## Start here

| File | What it holds |
|---|---|
| `00-overview.md` | What it is, architecture, data model, APIs, numbers, decisions, who did what |
| `01-flows.md` | Every end-to-end flow, step by step, with packages, files and functions |
| `02-session-facts.md` | What you confirmed or corrected in chats, and open questions |

## CRs

| CR | Title | Author | Status | Depth | What it does | File |
|---|---|---|---|---|---|---|
| CR-217790660 | [DigitalCentralGenAIAssistant] Refactored ModelService + add RAGAS evaluation w… | nvchinta | SHIPPED (merged) | 0 | Adds ModelService.converse_stream_events, a thin generator over Bedrock converse_stream that yields raw strea… | `crs/CR-217790660.md` |
| CR-224720447 | [DigitalCentralGenAIAssistant + 1 more] add Lambda to prepare evaluation input … | nvchinta | SHIPPED (merged) | 0 | Adds the Evaluation Data Lambda (new evaluation_handler in DigitalCentralGenAIAssistant) and its CDK stack (E… | `crs/CR-224720447.md` |
| CR-226178119 | [DigitalCentralGenAIAssistantCDK + 1 more] Add infra for ragas evaluation Lambda | nvchinta | SHIPPED (merged) | 0 | Adds the RAGAS evaluation Lambda (new package DigitalCentralGenAIEvaluationLambda) and its CDK infra in Digit… | `crs/CR-226178119.md` |
| CR-227696166 | [DigitalCentralDataIngestionJavaLambda] Support MDX files in DocumentationFileP… | jainrain | SHIPPED (merged) | 2 | Lets the DigitalCentralDataIngestionJavaLambda DocumentationFileProcessingStrategy accept .mdx files as well … | `crs/CR-227696166.md` |
| CR-227748688 | [DigitalCentralGenAIAssistantCDK + 1 more] update Evaluation Lambda to ARM64 ar… | nvchinta | SHIPPED (merged) | 0 | Moves the RAGAS Evaluation Lambda to ARM64 (AL2_AARCH64) in the CDK stack and the Dockerfile. | `crs/CR-227748688.md` |
| CR-227755254 | [DigitalCentralDataIngestionJavaLambdaCDK] Updated documentation directories, e… | jainrain | SHIPPED (merged) | 1 | Re-enables the documentation deployment in the raw asset data store stack so markdown content is ingested int… | `crs/CR-227755254.md` |
| CR-227787904 | [DigitalAccelerationDocumentation] Update build.js to support content folder an… | jainrain | SHIPPED (merged) | 2 | Changes build.js in DigitalAccelerationDocumentation to read source files from a dedicated content folder and… | `crs/CR-227787904.md` |
| CR-228235015 | [DigitalCentralGenAIAssistant + 2 more] Stabilize RAGAS evaluation with updated… | nvchinta | SHIPPED (merged) | 0 | Stabilizes the RAGAS evaluation: critic model switched from Nova Micro to Claude 3.7 Sonnet, critic max token… | `crs/CR-228235015.md` |
| CR-229657460 | [DigitalCentralGenAIEvaluationLambda] add selective query evaluation and failed… | nvchinta | SHIPPED (merged) | 0 | Adds selective query evaluation to the RAGAS evaluation Lambda and reports which queries failed. | `crs/CR-229657460.md` |
| CR-229963391 | [DigitalCentralDataIngestionJavaLambdaCDK + 1 more] add Hydra test integration … | nvchinta | SHIPPED (merged) | 0 | Adds a Hydra JUnit test step ('Digital Central Evaluation Test') to the DigitalCentralDataIngestionJavaLambda… | `crs/CR-229963391.md` |
| CR-230983954 | [DigitalCentralEvaluationLambdaTests] add evaluation integration tests with ret… | nvchinta | SHIPPED (merged) | 0 | Adds the DigitalCentralEvaluationLambdaTests integration test that invokes the Evaluation Lambda and retries … | `crs/CR-230983954.md` |
| CR-231404216 | [DigitalCentralGenAIAssistant] Update prompt to avoid markdown | sindhugi | SHIPPED (merged) | 0 | Updates Parker's response-generation prompt to avoid markdown output and moves the KB context into a prompt p… | `crs/CR-231404216.md` |
| CR-240352209 | [DigitalCentralGenAIEvaluationLambda] upgrade to Python 3.10 and increase bedro… | nvchinta | SHIPPED (merged) | 0 | Evaluation Lambda: Python 3.9 to 3.10, Bedrock read timeout 50 to 90 s, Lambda timeout 900 s documented, para… | `crs/CR-240352209.md` |
| CR-250842632 | [DigitalCentralGenAIEvaluationLambda] Lowered correctness score minimum to .75 | aronlin | SHIPPED (merged) | 0 | Lowers the default minimum answer_correctness in the RAGAS evaluation gate from 0.8 to 0.75; the answer_relev… | `crs/CR-250842632.md` |
| CR-253674620 | [DigitalCentralGenAIAssistantCDK + 1 more] update LA tool invocation test messa… | nvchinta | SHIPPED (merged) | 0 | Upgrades the critic LLM model ID in the evaluation Lambda config and changes the LA tool invocation test mess… | `crs/CR-253674620.md` |
| CR-256030606 | [DigitalCentralGenAIAssistant] Updating the ground truth to unblock pipeline | nitsekar | SHIPPED (merged) | 0 | Updates one ground-truth answer in datasets/evaluation_dataset.csv (ARK vs Axon for a digital subscription) t… | `crs/CR-256030606.md` |
| CR-261179085 | [DigitalCentralGenAIAssistant] Add multi-launch summary support to LA tool & Re… | vibhuvt | SHIPPED (merged) | 0 | Two features in one CR for the Parker assistant (DigitalCentralGenAIAssistant): (1) the get_launch_status_inf… | `crs/CR-261179085.md` |
| CR-267617455 | [DigitalCentralGenAIAssistant] Adding weblab check to invoke reranker | sindhugi | SHIPPED (merged) | 0 | Moves the Parker (DigitalCentralGenAIAssistant) reranker from a static ENABLE_RERANKER environment flag to a … | `crs/CR-267617455.md` |
| CR-274060314 | [DigitalCentralGenAIAssistant] Adding date in the base prompt | sindhugi | SHIPPED (merged) | 0 | Injects today's date into the Parker response-generation system prompt. | `crs/CR-274060314.md` |
| CR-291807043 | [DigitalCentralGenAIAssistant + 3 more] Bundle missing library in lambda-transf… | nitsekar | SHIPPED (merged) | 1 | Adds libffi.so to data_files_regex_include in the lambda-transform.yml of four Python Lambda packages so the … | `crs/CR-291807043.md` |
| CR-309363745 | [DigitalCentralGenAIAssistant] Fix eval Lambda prompt bug and align Q7/Q9 groun… | nvchinta | SHIPPED (merged) | 0 | Fixes a prompt-formatting bug in the evaluation Lambda's response generation, makes eval retrieval use the Be… | `crs/CR-309363745.md` |
| CR-309431578 | [DigitalCentralGenAIEvaluationLambda] Upgrade Lambda Dockerfile from Python 3.1… | nvchinta | SHIPPED (merged) | 0 | Upgrades the EvaluationLambda Dockerfile from Python 3.10 to 3.12 and bumps numpy and pandas so the Packaging… | `crs/CR-309431578.md` |
| CR-310646237 | [DigitalCentralGenAIAssistant + 1 more] Migrate Parker to Claude Sonnet 4.6 | sindhugi | SHIPPED (merged) | 0 | Migrates Parker's response model from Claude Sonnet 4 to Claude Sonnet 4.6 (author sindhugi), ahead of Sonnet… | `crs/CR-310646237.md` |
| CR-314912629 | [DigitalCentralGenAIAssistant + 1 more] Use Opus 4.6 as RAGAS judge and fix gro… | sindhugi | SHIPPED (merged) | 0 | Switches Parker's RAGAS judge (CRITIC_LLM_MODEL_ID) from Claude Sonnet 4.5 to Claude Opus 4.6 and fixes three… | `crs/CR-314912629.md` |
| CR-315553243 | [DigitalCentralGenAIAssistant] chore(kb): Remove reranker weblab | sindhugi | SHIPPED (merged) | 0 | Removes the weblab DIGITAL_CENTRAL_PARKER_RERANKER_1396467 so Bedrock KB reranking always runs when no retrie… | `crs/CR-315553243.md` |

## Docs

| ID | Title | Words | Depth | File |
|---|---|---|---|---|
| d6lazKqA7yuO | Parker model update | 18258 | 0 | `docs/chorus-d6lazKqA7yuO.md` |
| 1tafAnci9zzV | Launch Acceleration Tech Architecture | 6149 | 1 | `docs/quip-1tafAnci9zzV.md` |
| 3HwnA0y5rvSb | [💬](#comment-1)Launch Orchestrator LLD - Data Schemas | 5278 | 2 | `docs/quip-3HwnA0y5rvSb.md` |
| 45lpAWuKQaz7 | [💬](#comment-1)Subscription Hub Revamp Design | 7308 | 1 | `docs/quip-45lpAWuKQaz7.md` |
| 4T79AHLJUJt2 | Service documentation template | 975 | 1 | `docs/quip-4T79AHLJUJt2.md` |
| 4YEPAbRF4tJS | Access Management For Digital Central Tenants | 6584 | 1 | `docs/quip-4YEPAbRF4tJS.md` |
| 55CXAS2OYExH | BRD: Parker Launch Assist — Guided Input for the Launch Acceleration Workflow | 2209 | 0 | `docs/quip-55CXAS2OYExH.md` |
| 5QnhAJ6NOVET | Digital Central: Model and Knowledge Base and Evaluation | 6117 | 0 | `docs/quip-5QnhAJ6NOVET.md` |
| 6V5MAEYXa5Nt | MCP Gateway: API Gateway for LLMs and Agents | 2990 | 1 | `docs/quip-6V5MAEYXa5Nt.md` |
| 6bfAAzBHrnDj | Parker Tool Specification for LA Queries | 2737 | 0 | `docs/quip-6bfAAzBHrnDj.md` |
| 9PD9AYj1UFem | Digital Central: Model Update Evaluation Results - Sonnet 4 + Sonnet 3.7 \(Critic\) | 8853 | 1 | `docs/quip-9PD9AYj1UFem.md` |
| 9amrAr1bwyjp | {Privileged and Confidential} Digital Subscription Paved Road BRD V3.0, Blink ANZ | 14198 | 2 | `docs/quip-9amrAr1bwyjp.md` |
| Ae6fA4Qrb2v8 | Parker Usage and Use Case Guidelines | 723 | 0 | `docs/quip-Ae6fA4Qrb2v8.md` |
| BBZ9Akj5Vtun | Possible Approaches to Integrate RAGAS Evaluation in Approval Workflow | 1142 | 0 | `docs/quip-BBZ9Akj5Vtun.md` |
| EkKGAIhVeTYR | Knowledge Base Consolidation: Digital Central Requirements | 8141 | 0 | `docs/quip-EkKGAIhVeTYR.md` |
| F0FbA9arDiEh | Threat Model for QDeveloperMaestro | 8331 | 1 | `docs/quip-F0FbA9arDiEh.md` |
| FXnSALyZD6X0 | Digital Central: Knowledge Base and Ingestion | 3841 | 0 | `docs/quip-FXnSALyZD6X0.md` |
| H2A2AS00PUKZ | Digital Central: Parker Evaluation Strategy | 4648 | 0 | `docs/quip-H2A2AS00PUKZ.md` |
| Hlz8ASdqQZJF | Digital Central Chatbot Design Decisions | 6137 | 0 | `docs/quip-Hlz8ASdqQZJF.md` |
| IDQfAEF9zQsL | Parker - DC’s Virtual Assistant | 2521 | 0 | `docs/quip-IDQfAEF9zQsL.md` |
| JzDBAlg9j9Ih | Launch Orchestrator Components Design | 7083 | 2 | `docs/quip-JzDBAlg9j9Ih.md` |
| KfeOAewvG8Rt | Digital Central: Service Documentation Ingestion LLD | 4737 | 1 | `docs/quip-KfeOAewvG8Rt.md` |
| M0WkABm9DdYP | [💬](#comment-1)Launch Acceleration - Automated Accounting Launch System HLD \(ReGen Integ… | 5145 | 2 | `docs/quip-M0WkABm9DdYP.md` |
| PXCgAh3QMpC9 | Parker: Integrating Agents via MCP Gateway | 1560 | 0 | `docs/quip-PXCgAh3QMpC9.md` |
| QXn2ACtBPS3a | Launch Acceleration Eywa Integration | 6292 | 2 | `docs/quip-QXn2ACtBPS3a.md` |
| QqaaAJ0b8DTl | Digital Central - RAGAS Evaluation Findings & Threshold Recommendations | 4310 | 0 | `docs/quip-QqaaAJ0b8DTl.md` |
| RBVGA3cb79rZ | Supported feature template | 659 | 1 | `docs/quip-RBVGA3cb79rZ.md` |
| SbgKAtVAPVgw | SPIKE: Deploying RAGAS Evaluation as an Approval Workflow | 1881 | 0 | `docs/quip-SbgKAtVAPVgw.md` |
| UGQ6AHM0yzON | DC Search - Tech Approach Evaluation | 5738 | 1 | `docs/quip-UGQ6AHM0yzON.md` |
| VYrkAOBc8Lg3 | Digital Central: Model Evaluation Results | 8113 | 0 | `docs/quip-VYrkAOBc8Lg3.md` |
| WQbsAAduJlRr | Parker-Amplify Integration | 1788 | 0 | `docs/quip-WQbsAAduJlRr.md` |
| XBRYAJlKKqZX | Framework for achieving business compliance at launch | 7527 | 2 | `docs/quip-XBRYAJlKKqZX.md` |
| XVUaA1gibdMq | Launch Workflow Orchestration Framework HLD | 7679 | 2 | `docs/quip-XVUaA1gibdMq.md` |
| XbgCAWRfanC2 | [💬](#comment-1)Digital Subscription Launch Guide | 8041 | 0 | `docs/quip-XbgCAWRfanC2.md` |
| YCrIAEs3zBsX | `mcp-registry` User Guide | 4145 | 1 | `docs/quip-YCrIAEs3zBsX.md` |
| aFIiA8e29RJa | \[Launch Acceleration\] Launch Task Invocation Strategy | 6119 | 2 | `docs/quip-aFIiA8e29RJa.md` |
| adaMAdHDYRKQ | [💬](#comment-1)Launch Accelerator - System Architecture & Sequence Flow | 2853 | 2 | `docs/quip-adaMAdHDYRKQ.md` |
| bmYlAMmHdauR | [💬](#comment-1)Document Hub HLD Design | 6732 | 2 | `docs/quip-bmYlAMmHdauR.md` |
| bpnYAzzZDTDS | LA Response Quality : RAGAS Integration Strategy - 1 Pager | 1771 | 0 | `docs/quip-bpnYAzzZDTDS.md` |
| c1GxANM1bn4B | Digital Central Chatbot Implementation Strategy | 11052 | 0 | `docs/quip-c1GxANM1bn4B.md` |
| cY88Akqd5x2p | Launch Orchestrator LLD - Task Types | 7047 | 2 | `docs/quip-cY88Akqd5x2p.md` |
| dKasAS89dRYB | \[Pippin\] Digital Subscription Launch Guide | 9861 | 1 | `docs/quip-dKasAS89dRYB.md` |
| dkKlAnvwm2Cz | Authorization Requirements For Contracts | 979 | 2 | `docs/quip-dkKlAnvwm2Cz.md` |
| dnTHAKgwVg9P | Launch Acceleration Tech Strategy | 6221 | 1 | `docs/quip-dnTHAKgwVg9P.md` |
| eDvyAjI9C8Bj | Digital Central Chatbot Tech Strategy | 5944 | 0 | `docs/quip-eDvyAjI9C8Bj.md` |
| eYQlAauDPJOX | State of Play: Agentic AWS AuthN/Z | 3300 | 1 | `docs/quip-eYQlAauDPJOX.md` |
| fhrNAUV6PIPH | Parker: Knowledge Base’s Federation and Evaluation Strategy | 3786 | 0 | `docs/quip-fhrNAUV6PIPH.md` |
| hHlsAGkMb8Nf | Getting started / Onboarding | 653 | 1 | `docs/quip-hHlsAGkMb8Nf.md` |
| i93lAZALDDXD | Principles for Federated System Development \(unless you know better ones\) | 6309 | 2 | `docs/quip-i93lAZALDDXD.md` |
| lIrTAY0zEUM6 | Launch Acceleration - Reporting DW Model | 1595 | 2 | `docs/quip-lIrTAY0zEUM6.md` |
| oIyLAuZFIN0t | Supported use case template | 1301 | 1 | `docs/quip-oIyLAuZFIN0t.md` |
| owTbAbasaI5C | Digital Central Chatbot: Open Items and Questions | 651 | 1 | `docs/quip-owTbAbasaI5C.md` |
| sdtmAtBQXCZx | RAGAS Evaluation Metrics Overview After Service Document Sync | 14171 | 0 | `docs/quip-sdtmAtBQXCZx.md` |
| tzS6A2FardeZ | Approvals Engine for Launch Orchestrator LLD | 7895 | 2 | `docs/quip-tzS6A2FardeZ.md` |
| vZ6mAQNmFzm6 | Digital Central’s GenAI Ecosystem - Mental Model | 13583 | 0 | `docs/quip-vZ6mAQNmFzm6.md` |
| xsClAQoLZfuw | Digital Central: Tenets for Federated Development | 4244 | 1 | `docs/quip-xsClAQoLZfuw.md` |

## Packages

| Package | What it is | Depth | File |
|---|---|---|---|
| DigitalAccelerationDocumentation | Next.js documentation site for Digital Acceleration services; its content folders feed the DADocGen knowledge… | 0 | `packages/DigitalAccelerationDocumentation.md` |
| DigitalCentralChatbotApplication | Early Python Lambda package for the Digital Central chatbot: proof-of-concept WebSocket Lambda plus RAGAS, mu… | 0 | `packages/DigitalCentralChatbotApplication.md` |
| DigitalCentralDataIngestionJavaLambdaCDK | CDK infrastructure and pipeline definition for the data ingestion Lambdas | 0 | `packages/DigitalCentralDataIngestionJavaLambdaCDK.md` |
| DigitalCentralEvaluationLambdaTests | Java Hydra integration test that invokes the evaluation Lambda and asserts the RAGAS gate passes, retrying on… | 0 | `packages/DigitalCentralEvaluationLambdaTests.md` |
| DigitalCentralGenAIAssistant | Python Lambda backend for Parker, the Digital Central chatbot (websocket chat, feedback, evaluation handlers) | 0 | `packages/DigitalCentralGenAIAssistant.md` |
| DigitalCentralGenAIAssistantCDK | TypeScript CDK package that defines the Digital Central GenAI Assistant (Parker) infrastructure and its deplo… | 0 | `packages/DigitalCentralGenAIAssistantCDK.md` |
| DigitalCentralGenAIAssistantTests | Python integration test package (Hydra/pytest) for the Parker GenAI Assistant: websocket chat, FAST guardrail… | 0 | `packages/DigitalCentralGenAIAssistantTests.md` |
| DigitalCentralGenAIEvaluationLambda | Python Lambda (ARM64 container) that runs the RAGAS evaluation of Parker answers and applies the pass/fail ga… | 0 | `packages/DigitalCentralGenAIEvaluationLambda.md` |
