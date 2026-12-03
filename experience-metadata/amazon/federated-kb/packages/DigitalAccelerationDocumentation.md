# DigitalAccelerationDocumentation

| Field | Value |
|---|---|
| What it is | Next.js documentation site for Digital Acceleration services; its content folders feed the DADocGen knowledge base and its generation scripts and prompts |
| Project | Federated KB / RAGAS gate |
| Language / build | TypeScript / Next.js 15 with MDX and Meridian (KatalBuild, NpmPrettyMuch 1.10, NodeJS) |
| Created | 2025-06-10 |
| Last commit | 2026-10-23 (56894138) |
| Branches | mainline, playground, scripts\_test, static\_site\_rebuild, test\_ingestion |
| Owners | owner bisib, team DA-Launch-Acceleration, bindle DigitalCentralApplication |
| Version sets | DigitalCentralApplication/development, DigitalCentralDataIngestionJavaLambda/development |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
package.json describes it as documentation for Digital Acceleration. It builds a Next.js static documentation site (build runs lint, next build, prepare-cdk-files, copy-assets and the Katal manifest). Markdown content is grouped by domain: catalog-and-pricing, commerce, data-and-analytics, finance-automation, marketing, quality-assurance and royalty-and-contracts, one folder per service. src/prompts holds per-service regeneration prompts and src/resources holds documentation generation scripts and templates (getting-started, service document, supported feature, use case), so pages are generated with an LLM. Recent commits mention onboarding services to the DADocGen KB. It depends on DigitalCentralServiceTypescriptModel.

## Layout
```
/ : .browserslistrc, .crux_template.md, .env, .gitignore, .npmrc, AUTOSDE.yaml, Config, build.js, eslint.config.js, jest.config.ts, jest.setup.ts, mdx-components.tsx, next-env.d.ts, next.config.mjs, package-lock.json, package.json, setup_lambda_export.sh, tsconfig.jest.json, tsconfig.json
.husky/ : pre-commit
configuration/ : check-broken-links.js, configUtils.js, copy-assets.js, fix-metadata.js, get-katal-manifest.js, prepare-cdk-files.js
content/catalog-and-pricing/ADG-discovery-service/
content/catalog-and-pricing/DPP-catalog-publisher/
content/catalog-and-pricing/digicat/
content/catalog-and-pricing/digital-eligibility-service/
content/catalog-and-pricing/digital-pricing-listener/
content/catalog-and-pricing/digital-pricing-promotions-service/
content/catalog-and-pricing/merchandize-product-SIL/
content/catalog-and-pricing/ : metadata.json, page.md
content/catalog-and-pricing/price-tag-generator-service/
content/commerce/ADG-entitlement-service/
content/commerce/ADG-order-service/
content/commerce/adg-subscription-event-listener/
content/commerce/client-action-response-service/
content/commerce/combo-external-data-handler-service/
content/commerce/consent-impacted-subscription-fetcher/
content/commerce/consent-requirement-update-processor/
content/commerce/digital-G2S2-configuration/
content/commerce/digital-commerce-query-service/
content/commerce/digital-customer-attribute-service/
content/commerce/digital-fulfiller-service/
content/commerce/digital-payments-gateway/
content/commerce/digital-purchase-plugin-service/
content/commerce/digital-redemption-service/
content/commerce/digital-reputation-score-service/
content/commerce/digital-rex-federation/
content/commerce/digital-temporary-ownership-service/
content/commerce/dowen/
content/commerce/dox/
content/commerce/drone/
content/commerce/emp-sign-service/
content/commerce/external-order-sync-service/
content/commerce/external-subscriptions-sync-service/
content/commerce/ : metadata.json, page.md
content/commerce/monera/
content/commerce/mycd-service/
content/commerce/simple-timer-service/
content/commerce/suben/
content/commerce/subscription-consent-decision-creator/
content/commerce/subscription-dowen-observer/
content/commerce/subscription-emp-observer/
content/commerce/subscription-owen-observer/
content/commerce/subscription-service/
content/commerce/subscriptions-payment-executor/
content/commerce/yms/
content/data-and-analytics/dframe/
content/data-and-analytics/ : metadata.json, page.md
content/data-and-analytics/midas-bumblebee-service/
content/finance-automation/3P-IAP/
content/finance-automation/ARK-transaction-tracker-service/
content/finance-automation/FRK-ReGen/
content/finance-automation/IAP-alternate-billing/
content/finance-automation/IAP-estimator-lib/
content/finance-automation/IAP-psxt-plugins/
content/finance-automation/dxgy/
content/finance-automation/eywa/
content/finance-automation/ : metadata.json, page.md
content/finance-automation/triarc-slec/
content/marketing/LifecyclePromotion/
content/marketing/customer-action-store-ast-service/
content/marketing/everest-action-provider/
content/marketing/everest-condition-provider/
content/marketing/everest-rest-service/
content/marketing/lifecycle-promotion-setup-arest-service/
content/marketing/lifecycle-promotion-status-arest-service/
content/marketing/ : metadata.json, page.md
content/quality-assurance/digital-accounting-shadow-control-plane-ui/
content/quality-assurance/ : metadata.json, page.md
content/quality-assurance/test-data-generation-service-tdgs/
content/royalty-and-contracts/apis/
content/royalty-and-contracts/batch/
content/royalty-and-contracts/features/
content/royalty-and-contracts/ : metadata.json, page.mdx
content/royalty-and-contracts/mission-and-tenets/
content/royalty-and-contracts/onboarding/
content/royalty-and-contracts/recoupable/
content/royalty-and-contracts/transactional/
content/royalty-and-contracts/tutorials/
content/royalty-and-contracts/use-cases/
public/images/ : AutopilotAggregation.svg, AutopilotFinalizer.svg, CAMASIL_Promotions.png, CAMASIL_Promotions_HLD.png, COSIL_Promotions.png, Eywa_Architecture.png, Local_Currency_Support.png, Preview_Calculation.png, RiskCheckHighLevelFlow.png, RiskCheckServiceFlow.png, art_fulfillment.png, batch-architecture-1.svg, batch-architecture-2.svg, batch-workflow.svg, calculation.svg, capcd_high_level_design.png, chargeback.png, chargeback_flow.png, consolidated_operation_flow.png, dcqs_ui_query_variables.png, feature_with_weblab.png, feature_without_weblab.png, g2s2_metadata_editor.png, gpb_invoicing_design.png, in_app_purchase.png, optimistic_fulfillment.png, overview.svg, sample_digital_order.png, sample_payment_contract.png, sample_purchase.png, single_charge_flow.png, system-components.png, transformation.svg, weblab_enabled_sdl.png
public/images/banners/
src/__tests__/ : index.ts, test-container-constructor.tsx
src/api/ : AccessControlFacade.ts, FeedbackFacade.ts, constants.ts, index.ts, types.ts
src/api/__tests__/
src/app/[...slug]/
src/app/__tests__/
src/app/ : constants.ts, emotion.tsx, layout.tsx, page.tsx
src/app/docs/
src/components/block-quote/
src/components/button/
src/components/code-box/
src/components/heading/
src/components/ : index.ts
src/components/layout/
src/components/link/
src/components/table/
src/components/text/
src/components/video/
src/ : constants.ts, index.tsx, types.ts
src/hooks/ : index.ts
src/hooks/use-get-user-alias/
src/logs/commerce/
src/logs/data-&-analytics/
src/logs/finance-automation/
src/logs/marketing/
src/logs/quality-assurance/
src/prompts/docs/
src/resources/scripts/
src/resources/templates/
src/utils/__tests__/
src/utils/ : capitalize-first-letter.ts, generate-link-text.ts, generate-page-data.ts, get-breadcrumb-links.ts, get-content-file-path.ts, get-docs-folders-navigation-links.ts, get-headings-for-toc.ts, get-navigation-links.ts, get-origin.ts, get-page-metadata.ts, index.ts
```

## Key files
| Path | What it does |
|---|---|
| Config | Brazil config: katal-build, NpmPrettyMuch 1.10, NodeJS, dependency DigitalCentralServiceTypescriptModel |
| package.json | Next.js, MDX, Meridian dependencies; build, check-links, test scripts |
| next.config.mjs | Next.js config |
| build.js | Build step run before next build |
| content/ | Markdown documentation per domain and service, each folder with metadata.json and page.md |
| src/app/ | Next.js app (layout, page, docs and slug routes) |
| src/api/AccessControlFacade.ts, FeedbackFacade.ts | API facades for access control and feedback |
| src/components/ | Layout, heading, table, code-box, link, video components |
| src/utils/get-navigation-links.ts, generate-page-data.ts, get-page-metadata.ts | Navigation and page-data helpers |
| src/prompts/docs/ | Per-service regeneration prompts (for example master-regeneration-prompt.md) |
| src/resources/scripts/ | Doc generation scripts (digital_central_doc_generation.script.md, service-documentation-generation.script.md and others) |
| src/resources/templates/ | getting_started_template.md, service_document_template.md, supported_feature_template.md, use_case_template.md |
| src/logs/ | Per-domain generation logs |
| configuration/check-broken-links.js | Broken link check |
| configuration/prepare-cdk-files.js, copy-assets.js, get-katal-manifest.js | Packaging steps run at build |
| setup_lambda_export.sh | Lambda export setup script |
| AUTOSDE.yaml | AutoSDE rule import |

## Dependencies
```
Config: build-system katal-build; KatalBuild 1.0, NpmPrettyMuch 1.10, NodeJS default; dependency DigitalCentralServiceTypescriptModel 1.0
package.json (main): @amzn/digital-central-service-model ^0.0.1, @amzn/meridian ^8.8.0, @mdx-js/loader ^3.1.0, @next/mdx ^15.1.3, next 15.5.10, next-mdx-remote ^5.0.0, react ^18.2.0, remark-gfm ^4.0.0, axios ^1.11.0
dev: jest ^29.7.0, typescript ~5.4.5, eslint ^8.57.0, husky ^9.1.7, @amzn/katal-webpack-plugin ^2.0.4
```

## README
_No README._ (README.md not found on mainline.)

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-10-23 | hsbhatt | 56894138 | Replace DAPR guidance with current CPAT flows |
| 2026-08-12 | ethbonn | cc14b999 | docs(commerce): Onboard SubscriptionOWENObserver to DADocGen KB |
| 2026-08-12 | ethbonn | 43c550df | docs(commerce): onboard SubscriptionDOWENObserver to DADocGen KB |
| 2026-08-12 | ethbonn | 21f81d70 | docs: Add DADocGen configs for 3 Consent pipeline services |
| 2026-08-12 | ethbonn | f1c557c4 | docs(commerce): Add SubscriptionsPaymentExecutor service documentation |
| 2026-08-12 | ethbonn | d714e2d7 | docs(commerce): Add ADGSubscriptionEventListener to DADocGen KB |
| 2026-08-07 | ethbonn | 9b7577e1 | docs(commerce): Add SimpleTimerService (STS) documentation configs |
| 2026-07-29 | harshirs | 1c4d7eb6 | fix: Remove deprecated getProductReviews API from documentation |
| 2026-06-01 | khshort | 832da8b5 | Upgrade NpmPrettyMuch from 1.1 to 1.10 |
| 2026-04-22 | khshort | 5c27749d | Use parent window location for playground URL parsing to support iframe embedding |
| 2026-04-22 | khshort | 171ca2fe | Fix playground share link to use parent window location and adjust editor padding alignment |
| 2026-04-22 | khshort | a4f3bad6 | Add playground editor with live code preview, dark mode toggle, resizable editor sheet, shareable playground links |
| 2026-04-17 | jainrain | 46a2be26 | fix: Mock all Meridian imports in playground test to fix Emotion v10/v11 incompatibility |
| 2026-04-17 | jainrain | df5cfff8 | fix: Fix playground hash decoding and add DC components to scope |
| 2026-04-16 | kaztahsi | 861919f7 | Adding copy/share feature + update styling |
| 2026-04-16 | jainrain | f63a7be3 | fix: Replace invalid HeadingColor "inverted" with "secondary" |
| 2026-04-16 | kaztahsi | deeae356 | Creating a live react playground |
| 2026-01-30 | egbot | 71248d20 | chore: update React/Next.js security dependencies |
| 2026-01-07 | jainrain | c66142cd | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-12-11 | idhrumil | b806236b | Update DPPS contact info |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralServiceTypescriptModel |
