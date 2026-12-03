# Dynamic BRD (LA BRD rendering + Feature Hub dynamic feature configuration): index

Built 2026-12-02. 39 CRs, 39 docs, 22 packages (copied from `../_store`).

## Start here

| File | What it holds |
|---|---|
| `00-overview.md` | What it is, architecture, data model, APIs, numbers, decisions, who did what |
| `01-flows.md` | Every end-to-end flow, step by step, with packages, files and functions |
| `02-session-facts.md` | What you confirmed or corrected in chats, and open questions |

## CRs

| CR | Title | Author | Status | Depth | What it does | File |
|---|---|---|---|---|---|---|
| CR-118275131 | [DigitalSubscriptionDataProvider] Eywa-1521: add Banyan GL productType mapping | jingcui | SHIPPED (merged) | 1 | Adds one line to the product-type map in DigitalSubscriptionDataProvider (a test data generator) so Banyan GL… | `crs/CR-118275131.md` |
| CR-132160286 | [SSSAPInterface + 1 more] Add weblab lever for search sanitization | vaddipar | SHIPPED (merged) | 1 | Adds a weblab lever to the SSS API (SSSAPInterface) so search-query PII sanitization runs only when weblab AS… | `crs/CR-132160286.md` |
| CR-156242245 | [DigitalCentralAppCoreComponents] Add WeblabFeatureGate HOC to gate new feature… | nitsekar | SHIPPED (merged) | 1 | Adds a WeblabFeatureGate higher-order component (HOC) to DigitalCentralAppCoreComponents to gate new features… | `crs/CR-156242245.md` |
| CR-156384179 | [LaunchAccelerationApplicationWebsite] Add Weblab trigger for WebSubs option in… | jinzhaof | SHIPPED (merged) | 1 | Uses WeblabFeatureGate in the Launch Acceleration website: the Web Subscriptions options in SubscriptionCreat… | `crs/CR-156384179.md` |
| CR-175383056 | [DigitalSubscriptionDataProvider] Add Wondery(GL 801) to PRODUCT_LOOK_UP map | himasagt | SHIPPED (merged) | 1 | Adds one line to the same product-type map: GL 801 (Wondery / Wondery+ subscription) maps to ProductType.SWA. | `crs/CR-175383056.md` |
| CR-203616003 | [DigitalCentralService] Connected GetBusinessGroups to G2s2 | aronlin | SHIPPED (merged) | 1 | Connects the DigitalCentralService GetBusinessGroups API (the navbar business list) to the G2S2 business prof… | `crs/CR-203616003.md` |
| CR-279632574 | [DigitalCentralFeatureHubWebsite] Add and integrate GetPageComponents facade | dbalam | SHIPPED (merged) | 0 | Adds a GetPageComponents facade and hook to Feature Hub and makes ComponentConfigProvider load page configs f… | `crs/CR-279632574.md` |
| CR-282482648 | [LaunchAccelerationLambdaCommons] Pin ORCA workflow executions to definition ve… | nvchinta | SHIPPED (merged) | 0 | ORCA workflow executions are now pinned to a workflow definition version through a unique ORCA context, so an… | `crs/CR-282482648.md` |
| CR-286560484 | [LaunchAccelerationLambdaCommons] Switch addDefinitionContext to legacy OrcaCon… | vibhuvt | SHIPPED (merged) | 0 | Switches addDefinitionContext in LaunchAccelerationLambdaCommons from the OCP Gateway Coral client to the leg… | `crs/CR-286560484.md` |
| CR-291558800 | [LaunchAccelerationDataManagementService] Add FeatureAdoptionConfigDataProvider… | nvchinta | SHIPPED (merged) | 0 | Adds FeatureAdoptionConfigDataProvider to LADMS (LaunchAccelerationDataManagementService), a GetPageComponent… | `crs/CR-291558800.md` |
| CR-292765628 | Add query sets: FeatureBrdConfig | ACSControlPlaneProxyService | SHIPPED (merged) | 0 | Adds an ACS query set definition for the FeatureBrdConfig feature in the devo ACS configuration review packag… | `crs/CR-292765628.md` |
| CR-293542477 | [LaunchAccelerationLambdaCommons] Snapshot BRD version in workflow execution me… | nvchinta | SHIPPED (merged) | 0 | Snapshots the ACS FeatureRegistryConfig BRD version at workflow start and stores it in WorkflowExecutionDetai… | `crs/CR-293542477.md` |
| CR-297177899 | [LaunchAccelerationOrchestrationLambdas] Attach a version context at deploy time | hankaizy | SHIPPED (merged) | 1 | Makes each deployed ORCA workflow version individually addressable by attaching a version-number context at d… | `crs/CR-297177899.md` |
| CR-298110525 | [LaunchAccelerationLambdaCommons] Add ORCA approved version registry | saichinu | SHIPPED (merged) | 1 | Adds the ORCA approved-version registry (ApprovedVersionConfig) to LaunchAccelerationLambdaCommons: the ORCA … | `crs/CR-298110525.md` |
| CR-298444231 | [LaunchAccelerationLambdaCommons] Refactor getWorkflowId method to handle featu… | jinzhaof | SHIPPED (merged) | 1 | Refactors getWorkflowId so that any workflow name not in a fixed legacy list is started on ORCA by default; t… | `crs/CR-298444231.md` |
| CR-298718599 | [LaunchAccelerationLambdaCommons + 1 more] Start ORCA launches on the approved … | saichinu | SHIPPED (merged) | 0 | Starts ORCA launches on the approved workflow version instead of a per-launch uuid context. Two Asana sub-tas… | `crs/CR-298718599.md` |
| CR-302302351 | [LaunchAccelerationDataManagementService + 1 more] Route feature adoption launc… | nvchinta | SHIPPED (merged) | 0 | Routes FEATURE_ADOPTION launches to feature-specific ORCA workflows by reading the workflow name from ACS Fea… | `crs/CR-302302351.md` |
| CR-304082981 | [DigitalCentralFeatureHubWebsite + 1 more] Render the feature configuration BRD… | nvchinta | SHIPPED (merged) | 0 | Adds the Feature Configuration wizard step to Feature Hub (DigitalCentralFeatureHubWebsite) so the dynamic BR… | `crs/CR-304082981.md` |
| CR-304343920 | [LaunchAccelerationDataManagementService + 1 more] Populate featureBrdVersion i… | nvchinta | SHIPPED (merged) | 0 | Exposes featureBrdVersion on the GetFeatureDetail API response, read from ACS. | `crs/CR-304343920.md` |
| CR-304967694 | [DigitalCentralFeatureHubWebsite] Fetch page components at the feature's BRD ve… | nvchinta | SHIPPED (merged) | 0 | Feature Hub now fetches page components at the feature's own authored BRD version, not a hardcoded default. | `crs/CR-304967694.md` |
| CR-305048975 | [DigitalCentralFeatureHubWebsite] Lock submitted BRD requirements with a contro… | nvchinta | SHIPPED (merged) | 0 | Locks the Feature Configuration review in the Feature Hub once the BRD is submitted, with a Discard-and-edit … | `crs/CR-305048975.md` |
| CR-305630029 | [LaunchAccelerationDataManagementService] Remove onboarding-completion precondi… | nvchinta | SHIPPED (merged) | 0 | Removes the onboarding-completion precondition from the FEATURE_ADOPTION_EDIT clone so any existing record ca… | `crs/CR-305630029.md` |
| CR-305681813 | [DigitalCentralFeatureHubWebsite] Add useEditFeatureConfiguration hook and wire… | nvchinta | SHIPPED (merged) | 0 | Adds the useEditFeatureConfiguration and useReviewDraft hooks to Feature Hub and wires them into the Feature … | `crs/CR-305681813.md` |
| CR-305908109 | [DigitalCentralFeatureHubWebsite] Add standalone confirmation review flow for f… | nvchinta | SHIPPED (merged) | 0 | Adds a standalone Feature Hub confirmation review page at route launch/feature-hub/review, following LA's das… | `crs/CR-305908109.md` |
| CR-306169716 | [DigitalCentralFeatureHubWebsite] Gate BRD editing and confirmation on LA's tas… | nvchinta | SHIPPED (merged) | 0 | Gates BRD editing and the Confirm requirements action in Feature Hub on the same task criteria LA uses. | `crs/CR-306169716.md` |
| CR-306877926 | [LaunchAccelerationDataManagementService] Fix feature-adoption workflow lookup … | nvchinta | SHIPPED (merged) | 0 | Fixes the FEATURE_ADOPTION workflow lookup in resolveFeatureAdoptionWorkflowId to use the launch country, not… | `crs/CR-306877926.md` |
| CR-307110413 | [LaunchAccelerationDataManagementService] Fix feature-adoption page components … | nvchinta | SHIPPED (merged) | 0 | Fixes FeatureAdoptionConfigDataProvider.getPageComponents so the ACS FeatureBrdConfig businessCountryCode com… | `crs/CR-307110413.md` |
| CR-307160550 | [DigitalCentralFeatureHubWebsite] Reduce outbound URL params to coId, version, … | nvchinta | SHIPPED (merged) | 0 | Reduces Feature Hub's outbound page URLs to coId, version and id; productType and brdVersion are no longer pu… | `crs/CR-307160550.md` |
| CR-307177054 | [LaunchAccelerationDataManagementService + 1 more] Project featureId onto GetBu… | nvchinta | SHIPPED (merged) | 0 | Adds an optional featureId field to LaunchDetails in the GetBusinessLaunches response so the frontend can rou… | `crs/CR-307177054.md` |
| CR-307475770 | [LaunchAccelerationDataManagementService + 1 more] Gate feature launches in Get… | nvchinta | SHIPPED (merged) | 0 | Gates feature launches in GetBusinessLaunches behind the DIGITAL_CENTRAL_FEATURE_HUB_1473266 weblab. | `crs/CR-307475770.md` |
| CR-311552258 | [DigitalCentralFeatureHubWebsite] Add the Select Systems onboarding step to the… | nvchinta | SHIPPED (merged) | 0 | Adds a generic Select Systems (Selective System Onboarding, SSO) step to the Feature Hub launch dashboard. | `crs/CR-311552258.md` |
| CR-313108477 | Feature: FeatureBrdConfig - ALC Pre Order BRD Config | ACSControlPlaneProxyService | SHIPPED (merged) | 1 | Adds the first FeatureBrdConfig upsert record in the ACS devo config review package: the dynamic BRD form def… | `crs/CR-313108477.md` |
| CR-313155363 | [LaunchAccelerationApplicationCoreComponents + 1 more] feat(dynamic-form): Hono… | nvchinta | SHIPPED (merged) | 0 | Two packages in one CR. ApplicationCoreComponents: the dynamic form now honors a config-declared defaultValue… | `crs/CR-313155363.md` |
| CR-317419728 | Add requiredGroup checkbox rule and checkbox error display | nvchinta | SHIPPED (merged) | 0 | Adds a requiredGroup validation rule so a group of BRD checkboxes can require at least one to be ticked, and … | `crs/CR-317419728.md` |
| CR-317425401 | Enforce requiredGroup checkbox rule in dynamic forms | nvchinta | SHIPPED (merged) | 0 | Enforces a requiredGroup checkbox rule in BRD dynamic forms, so a group of checkboxes can require at least on… | `crs/CR-317425401.md` |
| CR-318864182 | [LaunchAccelerationDataManagementService] feat(acs): send ANY country code for … | nvchinta | SHIPPED (merged) | 0 | All three ACS lookups for FeatureRegistryConfig and FeatureBrdConfig now send acs_business_country_code = 'AN… | `crs/CR-318864182.md` |
| CR-318867696 | Add query sets: FeatureBrdConfig | ACSControlPlaneProxyService | SHIPPED (merged) | 0 | Changes the FeatureBrdConfig query set in the ACS devo config review package so acs_business_country_code lis… | `crs/CR-318867696.md` |
| CR-318867776 | Add query sets: FeatureRegistryConfig | ACSControlPlaneProxyService | SHIPPED (merged) | 0 | Adds query sets for the FeatureRegistryConfig feature in the ACS devo configuration (package ACSConfiguration… | `crs/CR-318867776.md` |
| CR-319209174 | [LaunchAccelerationLambdaCommons] feat(acs): send ANY country code in FeatureRe… | nvchinta | SHIPPED (merged) | 0 | Makes FeatureRegistryConfigReader always query ACS with acs_business_country_code = ANY (constant ANY_BUSINES… | `crs/CR-319209174.md` |

## Docs

| ID | Title | Words | Depth | File |
|---|---|---|---|---|
| 00UGAPIaaEmw | Digital Central and DAIS: Framework Analysis | 5662 | 1 | `docs/quip-00UGAPIaaEmw.md` |
| 0mlYAt0V89yM | Task BreakDown | 646 | 0 | `docs/quip-0mlYAt0V89yM.md` |
| 1gs9AaWxrwam | \[LLD\] YMS Federated Pause Widget in Cancellation Flow | 14731 | 1 | `docs/quip-1gs9AaWxrwam.md` |
| 29K7AHvriHAX | Digital Central Strategy \[WIP\] | 2025 | 0 | `docs/quip-29K7AHvriHAX.md` |
| 3mFkAlPWCer0 | DAIS - Component Lifecycle | 620 | 2 | `docs/quip-3mFkAlPWCer0.md` |
| 76YTA2EUSSe4 | Launch Acceleration: Progress and Path Forward | 6441 | 0 | `docs/quip-76YTA2EUSSe4.md` |
| 8humA5d0MEW8 | [💬](#comment-1)Onboarding Guide for IAP [💬](#comment-2)Bishop flow | 1203 | 1 | `docs/quip-8humA5d0MEW8.md` |
| 9JlfA6RKZ6VI | DAIS - Package Development and Deployment | 2035 | 2 | `docs/quip-9JlfA6RKZ6VI.md` |
| EjtHANU0nwXE | DAIS - Migrating Existing Tools to Digital Central | 499 | 2 | `docs/quip-EjtHANU0nwXE.md` |
| FfVuA6HWoBW1 | DAIS - Package Hosting Service | 1046 | 2 | `docs/quip-FfVuA6HWoBW1.md` |
| GUzbAzfruj42 | Feature Gating in Digital Central | 1295 | 0 | `docs/quip-GUzbAzfruj42.md` |
| Guq1AZilNeP1 | Digital Central Portal’s Functional Capabilities V2 | 3987 | 2 | `docs/quip-Guq1AZilNeP1.md` |
| I76UAUWoPaqG | Digital Central Feature Adoption Journeys | 2587 | 0 | `docs/quip-I76UAUWoPaqG.md` |
| ICnFAvwASHEZ | Digital Central: How is it Built? | 4658 | 0 | `docs/quip-ICnFAvwASHEZ.md` |
| INejAhUyinMT | Digital Acceleration Capabilities Research | 1814 | 0 | `docs/quip-INejAhUyinMT.md` |
| KDnpAcuYtsCp | FRK Business Synthesis - Onboarding processes - 2025 | 1461 | 1 | `docs/quip-KDnpAcuYtsCp.md` |
| OdLaA0Cgzvdd | LA - Dynamic BRD Requirements | 967 | 0 | `docs/quip-OdLaA0Cgzvdd.md` |
| PZgUAK3yi2oE | Feature Hub - Dynamic Feature Configuration: LLD | 6849 | 0 | `docs/quip-PZgUAK3yi2oE.md` |
| PpkHAkaPD04C | Federation One \(F1\) | 7354 | 2 | `docs/quip-PpkHAkaPD04C.md` |
| RB9FA6Rw5gax | DAIS vs Alternate Solutions | 3316 | 2 | `docs/quip-RB9FA6Rw5gax.md` |
| RDlDA1iYghVk | Digital Central - Feature Registry POC | 2867 | 2 | `docs/quip-RDlDA1iYghVk.md` |
| U271ABIEVclF | Digital Central UI Architecture | 7925 | 1 | `docs/quip-U271ABIEVclF.md` |
| Vt7oAkaHoDll | **DAIS - Overview | 4322 | 1 | `docs/quip-Vt7oAkaHoDll.md` |
| Wo0nAmQaaz5P | [💬](#comment-1) DAIS and The Problems of Micro Architecture | 2833 | 2 | `docs/quip-Wo0nAmQaaz5P.md` |
| ZtYZAuNqTicc | [💬](#comment-1)Digital Central Business Identifier | 5817 | 1 | `docs/quip-ZtYZAuNqTicc.md` |
| a5JDAal1TCFG | DAIS -Roadmap | 6779 | 2 | `docs/quip-a5JDAal1TCFG.md` |
| bNzlAlECfIa9 | Digital Acceleration Feature Registry: Mental Model | 7004 | 0 | `docs/quip-bNzlAlECfIa9.md` |
| cLTmAzPuAMaO | Launch Acceleration Website: Coding Standards and Guidelines (Work in Progress) | 486 | 1 | `docs/quip-cLTmAzPuAMaO.md` |
| ecESArVTzskD | Integrating ACS FeatureRegistryConfig with Digital Central Data Ingestion Pipeline | 737 | 0 | `docs/quip-ecESArVTzskD.md` |
| gjLrAGBjPcQN | LA - BRD Dynamic Rendering and Versioning LLD | 9357 | 0 | `docs/quip-gjLrAGBjPcQN.md` |
| ioTvAPbu7W80 | Post-Launch Feature Adoption Design | 5680 | 0 | `docs/quip-ioTvAPbu7W80.md` |
| isIkAotX8iBQ | Digital Central: UI Architecture and Federation | 9963 | 0 | `docs/quip-isIkAotX8iBQ.md` |
| kaWEAeuN7l4P | Digital Central Portal Technical Strategy | 13483 | 2 | `docs/quip-kaWEAeuN7l4P.md` |
| mmRiAaqsba5F | DA Product Launch Tracking | 1128 | 1 | `docs/quip-mmRiAaqsba5F.md` |
| rScVAgYDk8aQ | CR Template | 612 | 1 | `docs/quip-rScVAgYDk8aQ.md` |
| u46wA2vgiBEl | \[2024-04-29\] Samurai Review Comments: Architecture for Digital Central using Katal + Mo… | 946 | 1 | `docs/quip-u46wA2vgiBEl.md` |
| uDKtAj6HWqJq | DAIS - Terminology | 462 | 2 | `docs/quip-uDKtAj6HWqJq.md` |
| vHqMAjBfQlEO | Investigation on Line Of Business Mapping Update for DMA | 2006 | 1 | `docs/quip-vHqMAjBfQlEO.md` |
| yqrUAz4L3B6N | Handoff - Feature Hub | 435 | 0 | `docs/quip-yqrUAz4L3B6N.md` |

## Packages

| Package | What it is | Depth | File |
|---|---|---|---|
| ACSFeatureBrdConfigJavaClientBeta | Generated AmazonConfigStore (ACS) type-safe Java client for FeatureBrdConfig (beta) | 1 | `packages/ACSFeatureBrdConfigJavaClientBeta.md` |
| ACSFeatureBrdConfigOfflineClient | AmazonConfigStore (ACS) offline client data for the FeatureBrdConfig feature (BRD config per feature and prod… | 0 | `packages/ACSFeatureBrdConfigOfflineClient.md` |
| ACSFeatureBrdConfigOfflineClientWrapper | Java wrapper around the AmazonConfigStore (ACS) offline client for FeatureBrdConfig | 0 | `packages/ACSFeatureBrdConfigOfflineClientWrapper.md` |
| ACSFeatureRegistryConfigOfflineClient | AmazonConfigStore (ACS) offline client holding the FeatureRegistryConfig configuration | 0 | `packages/ACSFeatureRegistryConfigOfflineClient.md` |
| ACSFeatureRegistryConfigOfflineClientWrapper | AmazonConfigStore (ACS) offline wrapper client for FeatureRegistryConfig (Java library) | 0 | `packages/ACSFeatureRegistryConfigOfflineClientWrapper.md` |
| DigitalCentralAppCoreCommons | Common constants and types shared between Digital Central core components and facades packages (npm @amzn/dig… | 1 | `packages/DigitalCentralAppCoreCommons.md` |
| DigitalCentralAppCoreFacades | Shared API facades and hooks usable by Digital Central tenants (npm @amzn/digital-central-app-core-facades) | 1 | `packages/DigitalCentralAppCoreFacades.md` |
| DigitalCentralFeatureHubWebsite | Feature Hub single-page web app (Katal framework) for Digital Central / Launch Acceleration features, npm pac… | 0 | `packages/DigitalCentralFeatureHubWebsite.md` |
| LaunchAccelerationApplicationCoreCommons | Shared constants, types, registries and utilities used by the LA Core Components and Website packages (npm @a… | 0 | `packages/LaunchAccelerationApplicationCoreCommons.md` |
| LaunchAccelerationApplicationCoreComponents | Core generic React components for the LaunchAcceleration website (npm @amzn/launch-acceleration-application-c… | 0 | `packages/LaunchAccelerationApplicationCoreComponents.md` |
| LaunchAccelerationApplicationCoreFacades | API facades and data hooks used in the Launch Acceleration application (npm @amzn/launch-acceleration-applica… | 0 | `packages/LaunchAccelerationApplicationCoreFacades.md` |
| LaunchAccelerationApplicationWebsite | Launch Acceleration web application (Katal framework, Webpack), npm @amzn/launch-acceleration-application-web… | 0 | `packages/LaunchAccelerationApplicationWebsite.md` |
| LaunchAccelerationCommonsCDK | Shared CDK library for Launch Acceleration: DynamoDB seeders, SIM template publisher, federated task definiti… | 0 | `packages/LaunchAccelerationCommonsCDK.md` |
| LaunchAccelerationDataManagementCDK | TypeScript CDK package that defines the Launch Acceleration Data Management pipeline and AWS infrastructure | 0 | `packages/LaunchAccelerationDataManagementCDK.md` |
| LaunchAccelerationDataManagementService | Launch Acceleration Data Management service (LADMS): a Java Coral Lambda service behind API Gateway | 0 | `packages/LaunchAccelerationDataManagementService.md` |
| LaunchAccelerationDataManagementServiceJavaClient | Generated Java Coral client for the Launch Acceleration Data Management service | 1 | `packages/LaunchAccelerationDataManagementServiceJavaClient.md` |
| LaunchAccelerationDataManagementServiceModel | Smithy model (API and data types) for the Launch Acceleration Data Management service | 0 | `packages/LaunchAccelerationDataManagementServiceModel.md` |
| LaunchAccelerationDataManagementServiceTypescriptModel | Generated TypeScript client model (npm @amzn/launch-acceleration-data-management-service-model) for LADMS | 0 | `packages/LaunchAccelerationDataManagementServiceTypescriptModel.md` |
| LaunchAccelerationFeatureWorkflowDefinitions | ORCA workflow definitions (PDL DAGs) for Launch Acceleration feature workflows, with unit tests | 0 | `packages/LaunchAccelerationFeatureWorkflowDefinitions.md` |
| LaunchAccelerationLambdaCommons | Shared Java library for the Launch Acceleration lambdas (DAOs, POJOs, proxies, Dagger modules, handler base c… | 0 | `packages/LaunchAccelerationLambdaCommons.md` |
| LaunchAccelerationTaskDefinitions | Data-only TypeScript library holding the RegionalTaskDefinitionRegistry records (task definitions) for the ce… | 0 | `packages/LaunchAccelerationTaskDefinitions.md` |
| LaunchAccelerationWorkflowDefinitionCommons | Shared ORCA PDL node library for the LaunchAcceleration workflows | 1 | `packages/LaunchAccelerationWorkflowDefinitionCommons.md` |
