# Technical Design Doc: Parker Launch Assist

| Field | Value |
|---|---|
| Type | Quip document |
| ID | VSFKAvWJs3FF |
| Project | Federated KB |
| Words | 7289 |
| Depth | 0 |
| Found from | seed: projects.md index |

**Doc details as stated in the doc:**

- **Status:** Draft
- **Author:** gurmeher
- **Date:** 2026-06-26

## Outline

- 1. Overview
- 2. Background
  - How a Launch Flows End-to-End
- 3. Requirements Summary
  - Phase 1 — Basic goal
- 4. Assumptions
- [💬](#comment-6)5. Proposed Solution
  - 5.1 High-Level Architecture Overview
  - 5.2 Component Descriptions
- 6. Monitoring and Alarms
- 7. Alternative Approaches
  - Alternative A: Store KB as a new Bedrock Knowledge Base \(S3-backed\)
  - Alternative B: Polling-based ingestion \(scheduled EventBridge rule\)
  - Alternative C: DDB Stream on ClientLaunchInput
- 8. Task Breakdown
- 9. Phase 2 Notes \(Stretch Goal\)
- 10. Open Questions
- 11. Sign Off
- 12. Appendix
  - A. Worked example — IAP Google ordering configuration \(MX Player, MX expansion\)
  - B. Global vs. regional classification — examples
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
  - Other Comments

## Content

**Status:** Draft
**Author:** gurmeher
**Date:** 2026-06-26
**BRD:**Parker Launch Assist — Guided Input for the Launch Acceleration Workflow [Quip doc 55CXAS2OYExH: BRD Parker Launch Assist Guided Input for the Launch Acceleration Workflow]
---
## 1. Overview
This document describes the technical design for **Parker Launch Assist**, an enhancement to Digital Central's Parker chatbot that actively guides business clients through completing Launch Acceleration (LA) input forms. Rather than answering only what a client thinks to ask, Parker will explain [💬](#comment-1)each input field's purpose and recommend field values grounded in real launch history — correctly distinguishing configuration that is reusable across a business's launches (global) from configuration that must vary per country (regional).
​
The project is organized into two phases. **Phase 1** (basic goal) delivers end-to-end guided assistance on a focused set of [💬](#comment-2)eight high-confusion forms. **Phase 2** (stretch goal) [💬](#comment-3)broadens data sources and surfaces guidance inline on the form. Full functional and non-functional requirements are in the BRD linked above.
---
## 2. Background
Launch Acceleration serves 15+ digital businesses across \~20 completed and \~80 in-flight launches. Two pain points dominate the client experience:
* **Repetitive entry across marketplace expansions.** Much configuration is effectively the same across all of a business's launches (e.g., GLPG, Business Type, Seller of Record), yet LA treats each launch independently. The existing Cloning CX partially addresses this but requires a prior launch on Digital Central and a manually chosen source — it does not surface the most-common recommended [💬](#comment-4)configuration.
* **New businesses lack context for DA-internal forms.** Technical input forms expose system-facing configuration (e.g., Invoicing Type, Soft Decline Retry Times) that a first-time business cannot reason about without heavy manual guidance from DA.
Parker today is passive and generic — it answers FAQ/SOP questions with no awareness of the specific business, form, or launch history. This project adds a deterministic recommendation layer that Parker can invoke via function calling.
### How a Launch Flows End-to-End
Understanding the data flow is prerequisite to understanding the ingestion design. A launch proceeds as follows:
* **Launch created** — a client or DA operator creates a new launch in LA. A `ClientLaunchInput` record is written to DynamoDB with `Source=LA`, `IsActive=true`, and an initial version (`ClientOnboardingVersion = "1.0"`).
* **BRD submitted** — the client completes the Business Requirements Document (feature selection), choosing which capabilities (e.g., Auto Renew, Free Trial, GeoGating) to enable. This determines which downstream DA systems are invoked and which ToDo cards appear.
* **Workflow graph determines tasks** — LA's task graph resolves the set of required client-action tasks based on selected features. These are stored in the `SelectedTasks` column of `ClientLaunchInput`.
* **ToDo cards rendered** — `LaunchAccelerationApplicationWebsite` reads `SelectedTasks` and renders a card for each pending task. Each card corresponds to a form type (e.g., `SPID\_INPUT`, `DA\_ONBOARDING\_INPUT`).
* **Client fills and submits a form** — the client enters values in the form and clicks Submit. The frontend calls the `SubmitLaunchInput` API, which writes the field values into the `ClientOnboardingInput` JSON blob on the `ClientLaunchInput` DDB record and increments `ClientOnboardingVersion`.
* **Stream fires** — SNS published — The SubmitLaunchInput API publishes a task completion notification to the ClientInputUpdateTopic SNS topic.
* **Task marked complete** — once all required fields are submitted, the task node transitions to complete and the card disappears from the client's ToDo list.
Parker Launch Assist intercepts at step 4 (before the client fills the form) via the "Ask Parker" button, and at step 6 (after submission) via the SNS consumer to keep the knowledge base current.
---
## 3. Requirements Summary
### Phase 1 — Basic goal
#### Functional requirements
||ID|User story|
|---|---|---|
|1|F1.1|As a business client, I can receive recommendations grounded in my business's own historical launch data, drawn from my completed and in-flight launches on LA.|
|2|F1.2|As a business client, I can rely on a consistent global/regional classification for each field that is the same across all businesses (e.g., SPID is always regional), so recommendations correctly distinguish reusable values from marketplace-specific ones.|
|3|F1.3|As a first-time business client with no launch history, I can still get a recommended value for each field, computed as the most-common value for that field across all businesses, filtered by my product type (e.g., IAP Google, Web Subs) and country.|
|4|F1.4|As a business client, I can use an **"Ask Parker"** action on the supported high-confusion input forms / ToDo cards. Initial set: `GENERAL\_LEDGER\_INPUT`, `DA\_ONBOARDING\_INPUT`, `DPP\_ONBOARDING\_INPUT`, `SPID\_INPUT`, `YMS\_WIDGET\_INPUT`, `SUBSCRIPTION\_RENEWAL\_CALLBACK\_INPUT`, `SUBSCRIPTION\_TECHNICAL\_INPUT`, `YMS\_WEBSITE\_DISPLAY\_INPUT`.|
|5|F1.5|As a business client, when I invoke "Ask Parker," I can have the conversation box open pre-seeded with an auto-generated, task-scoped prompt, so I don't have to type the question myself.|
|6|F1.6|As a business client, I can read a plain-language explanation of the task and its fields, plus recommended values each with a short rationale.|
|7|F1.7|As a business client, I can see the source of each recommended value — whether it comes from my own prior launches (and whether the field is global or regional) or from the cross-business most-common aggregate.|
|8|F1.8|As a business client, for a regional field I can get a value suggested from the repetitive pattern Parker finds in the historical inputs for the specific country in scope, rather than a blind copy from another country.|
|9|F1.9|As a business client, I can trust that when Parker has no grounded basis for a value, it tells me so rather than inventing one.|

#### Non-functional requirements
||ID|Requirement|
|---|---|---|
|1|N1.1|The knowledge base SHALL subscribe to the existing `ClientInputUpdateTopic` SNS topic and update only when a form submission succeeds (event-driven; no polling cadence).|
|2|N1.2|Parker SHALL respond to an "Ask Parker" invocation within an interactive latency budget consistent with the existing Parker chat experience.|
|3|N1.3|The "Ask Parker" entry point SHALL reuse the existing Parker chat surface and knowledge-base infrastructure rather than introducing a parallel chat system.|
|4|N1.4|Recommendations and explanations SHALL be presented as assistive and clearly distinguishable from values the client has entered; the feature SHALL NOT alter, pre-fill, or submit form fields in Phase 1.|
|5|N1.5|Launch configuration data is not customer-sensitive; per-business historical values may be surfaced to that business and aggregated most-common values may inform other businesses, with no access restriction beyond existing LA controls.|
|6|N1.6|The starting set of supported forms SHALL be extensible — adding a new form to "Ask Parker" coverage SHALL not require redesigning the mechanism.|

See BRD [Quip doc 55CXAS2OYExH: BRD Parker Launch Assist Guided Input for the Launch Acceleration Workflow] for Phase 2 requirements.
---
## 4. Assumptions
* The Ingestion Lambda subscribes to the existing `ClientInputUpdateTopic` SNS topic, which fires on every successful form submission. The topic already exists in both beta and prod — no new infrastructure is needed.
* The SNS message includes `clientOnboardingId`, `clientOnboardingVersion`, `taskId`, `taskStatus`, `marketplaceCode`, and `productType`. The Lambda reads the finalized ClientLaunchInput record using the ID and version from the message.
* Global/regional classification is uniform across all businesses and is derived from the @exceptionScope trait in the Smithy model. It is applied at recommendation time, not ingestion time. The ingestion Lambda stores all fields task-agnostically.
* `LaunchInputKeys` are the source of truth for field identification. The flat JSON map structure requires no schema migration for Phase 1. In Phase 2 (SwayamV2), a key mapping translates SwayamV2 identifiers to `ClientOnboardingInput` keys before ingestion — the downstream schema remains unchanged.
* Only `Source=LA` records are processed in Phase 1. ReGen records are excluded to keep the pipeline focused on the richest data source while validating correctness; they may be added in a future iteration. SwayamV2 history remains a Phase 2 stretch item.
* Parker's existing FAQ/SOP knowledge base and MCP Gateway remain unchanged; this project adds a new MCP tool alongside existing tools.
* Weblab infrastructure is available to gate the "Ask Parker" UI button.
* The `ClientOnboardingInput` JSON blob always [💬](#comment-5)contains `marketplaceCode` and country information (via `countryCodeOptions` or derived from marketplace) — validated against all records in beta data. No null-handling is needed for this field.
---
## [💬](#comment-6)5. Proposed Solution
### 5.1 High-Level Architecture Overview 
[image: Screenshot 2026-07-13 at 11.25.59 AM.png]​
### 5.2 Component Descriptions
#### Component 1 — Ingestion Lambda \(SNS Consumer\)
A Lambda function in the DCCS account (046471611638, us-west-2) subscribes to the existing `ClientInputUpdateTopic` SNS topic. This topic is published to by `LaunchAccelerationDataManagementService` on every successful form submission. Topic ARNs (already exist):
* Beta: `arn:aws:sns:us-west-2:046471611638:ClientInputUpdateTopic`
* Prod: `arn:aws:sns:us-east-1:249159673624:ClientInputUpdateTopic`
**On each SNS message:**
* Filter on taskStatus = SUCCESS. Skip otherwise.
* Skip if clientOnboardingId contains "test" (case-insensitive). This filters out mcpToolIntegTest and all other integration test records.
* GetItem from ClientLaunchInput using the clientOnboardingId + clientOnboardingVersion from the message.
* Skip if Source != LA.
* Parse the ClientOnboardingInput JSON blob into a flat key-value map.
* Extract metadata: ClientBusiness, ProductType, country code.
* For each LaunchInputKey in the blob, write to LaunchConfigurationHistory (overwrite).
 * Keys not present in the classification are skipped — only fields with an explicit GLOBAL or REGIONAL classification are ingested. This ensures the knowledge base only contains fields the Recommendation Engine can act on, and avoids ingesting noise
**Error handling:** Failed records are sent to a dead-letter queue (SQS DLQ) for manual inspection. Processing is idempotent — re-processing the same message overwrites existing values.
**Initial Backfill: **A one-time batch job scans all existing ClientLaunchInput records (IsActive=true, Source=LA, skipping mcpToolIntegTest) and populates LaunchConfigurationHistory with historical data. Runs once at deployment. Uses the same write logic as the ongoing Lambda.
---
#### Component 2 — LaunchConfigurationHistory DynamoDB Table
Stores per-business, per-field, per-country configuration values from finalized form submissions.
All new infrastructure (Lambda + DynamoDB table) lives in the DCCS account (046471611638). The MCP Gateway resides in the Parker account (148761638044) and invokes the DCCS Lambda cross-account using lambda:InvokeFunction permission. This keeps data and compute co-located and simplifies permissions.
**Table Schema:**
||Attribute|Type|Example|Purpose|
|---|---|---|---|---|
|1|PK|String|`Subscription\_AmazonWallet#AU#AlexaBanyan`|`{productType}#{countryCode}#{business}`|
|2|SK|String|`glpl`|`{LaunchInputKey}` (field id)|
|3|value|String|3059|Latest observed value|
|4|classification|String|`GLOBAL`|GLOBAL or REGIONAL|
|5|sourceVersion|String|2|ClientOnboardingVersion that wrote this record|
|6|lastUpdated|String|`2026-06-15T10:30:00Z`|Timestamp of submission|
|7|businessProductType|String|`AlexaBanyan#Subscription\_AmazonWallet`|Derived: `{business}#{productType}`. For GSI2 SK.|

The Ingestion Lambda writes all 7 attributes on every record. `businessProductType` is derived from data already in PK — it exists solely as a GSI key. One extra short-string attribute per record; minimal overhead.
​
**GSI Design:**
Two GSIs serve all cross-business and global-field query patterns. Both resolve entirely via DynamoDB key conditions — no scans, no in-memory filtering.
GSI1 (CrossBusinessIndex) — Serves cross-business queries: "what did other businesses use for this field?"
||A|Maps to|Example|
|---|---|---|---|
|1|GSI1 PK|SK (existing column — the LaunchInputKey)|`glpl`|
|2|GSI1 SK|PK (existing column — `{productType}#{countryCode}#{business}`)|`Subscription\_AmazonWallet#AU#AlexaBanyan`|

GSI1 flips the main table's PK and SK — no derived attributes needed. Because the main table PK is ordered `{productType}#{countryCode}#{business}`, `begins\_with` can narrow results at the DynamoDB engine level:
* Q4 — same productType + same country: `begins\_with\(SK, "Subscription\_AmazonWallet#AU#"\)` → returns all businesses' values for this field in AU. Trailing `#` ensures exact country match (prevents "AU" matching "AUS").
* Q5 — same productType, any country: `begins\_with\(SK, "Subscription\_AmazonWallet#"\)` → returns all businesses' values across all countries. Trailing `#` ensures exact productType match (prevents matching `Subscription\_AmazonWalletV2`).
One GSI serves both patterns. `begins\_with` is a native DDB key condition — evaluated at the storage engine, not in application code.
GSI2 (GlobalFieldFallback) — Serves global field lookups for a returning business launching in a new country.
||A|Maps to|Example|
|---|---|---|---|
|1|GSI2 PK|SK (existing column — the LaunchInputKey)|`glpl`|
|2|GSI2 SK|businessProductType (derived: `{business}#{productType}`)|`AlexaBanyan#Subscription\_AmazonWallet`|

When a returning business launches in a new country, their global fields won't exist under the new country's PK. GSI2 finds that field for this business + productType regardless of country. Since global fields carry the same value regardless of country, any match is valid.
Query: `PK = "glpl"`, `SK = "AlexaBanyan#Subscription\_AmazonWallet"` — exact match, returns all countries where this business submitted this field.
​
**Query Patterns:**
||#|Query|Use case|Access method|Key condition|
|---|---|---|---|---|---|
|1|Q1|Business + productType + country + all fields (or single field)|Returning business clicks "Ask Parker" — own history|Main table|`PK = "Subscription\_AmazonWallet#AU#AlexaBanyan"`, `SK in \[list\]`|
|2|Q3|Business + productType + field (any country)|Global field fallback — business launched in new country|GSI2|`PK = "glpl"`, `SK = "AlexaBanyan#Subscription\_AmazonWallet"`|
|3|Q4|Field + productType + country (all businesses)|Cross-business, same country|GSI1|`PK = "glpl"`, `begins\_with\(SK, "Subscription\_AmazonWallet#AU#"\)`|
|4|Q5|Field + productType (any country, all businesses)|Cross-business broadening when Q4 < 3 results|GSI1|`PK = "glpl"`, `begins\_with\(SK, "Subscription\_AmazonWallet#"\)`|

**Worked Example:**
First-time business (MXPlayer) clicks "Ask Parker" on the SPID form for an AU launch of Subscription_AmazonWallet:
* Q1 — Main table: `PK = "Subscription\_AmazonWallet#AU#MXPlayer"` → no results (first-time business). Fall through to cross-business.
* Q4 — GSI1: `PK = "spid"`, `begins\_with\(SK, "Subscription\_AmazonWallet#AU#"\)` → returns 2 results (AlexaBanyan, AudibleMembership). Below MIN_SAMPLE_THRESHOLD (3).
* Q5 — GSI1: `PK = "spid"`, `begins\_with\(SK, "Subscription\_AmazonWallet#"\)` → returns 8 results across all countries. Compute most-common value → return with source: CROSS_BUSINESS.
Returning business (AlexaBanyan) launching in a new country (DE) with a global field (businessType):
* Q1 — Main table: `PK = "Subscription\_AmazonWallet#DE#AlexaBanyan"`, `SK = "businessType"` → no result (never launched in DE).
* Q3 — GSI2: `PK = "businessType"`, `SK = "AlexaBanyan#Subscription\_AmazonWallet"` → returns record from AU. Return value with source: OWN_HISTORY (global field, value is country-ignorant).
At current scale (~15 businesses), cross-business GSI1 partitions contain ~15 items — negligible latency. When multiple values tie for most-common, the most recently submitted value (by `lastUpdated`) is returned.
---
#### Component 3 — Global/Regional Classification Config
Classification is determined at recommendation time, not ingestion time. The Recommendation Engine reads the `@exceptionScope` trait from the Smithy model (`LaunchAccelerationDataManagementServiceModel/model/launchInputKeys.smithy`) to determine each field's classification:
||Classification|Smithy<i> </i><code>@exceptionScope</code>|Meaning|Recommendation behavior|
|---|---|---|---|---|
|1|GLOBAL|MUST_SHARED|Business-level, country-ignorant. Same value across all countries.|Reuse business's value from any country with high confidence.|
|2|REGIONAL|MUST_COUNTRY_SPECIFIC|Inherently country-specific. Must vary per country.|Only suggest from same-country data. Never copy across countries.|
|3|REGIONAL_WITH_DEFAULTS|OPTIONAL_COUNTRY_SPECIFIC|Configured per country but most businesses use the same default.|Suggest most-common value, note regional overrides are possible.|

The ingestion Lambda does not use classification — it stores all fields task-agnostically. Classification is applied only when the Recommendation Engine queries LaunchConfigurationHistory, determining which query pattern to use (main table vs. GSI2 for global fallback, same-country vs. any-country for cross-business).
This separation ensures: (1) adding new fields to recommendation scope requires no re-ingestion, (2) reclassifying a field requires no data migration, (3) the Smithy model remains the single source of truth for field semantics.
---
#### Component 4 — Recommendation Engine Lambda
A Lambda in the DCCS account (046471611638, us-west-2), co-located with LaunchConfigurationHistory. Invoked cross-account by the MCP Gateway (Parker account 148761638044) via `lambda:InvokeFunction`.
The core logic layer. Given `\(business, productType, countryCode, formType\)`:
* Resolve the list of LaunchInputKeys for the given `formType` (static mapping within the Lambda).
* For each LaunchInputKey:  
a. Look up classification from the @exceptionScope trait in the Smithy model (GLOBAL, REGIONAL, or REGIONAL_WITH_DEFAULTS).  
b. Try own-history:
 * REGIONAL: Query main table — `PK = {business}#{productType}#{countryCode}`, `SK = {LaunchInputKey}`. If found → return with source: `OWN\_HISTORY`.
 * GLOBAL: Same query first. If found → return with source: `OWN\_HISTORY`. If not found (new country for this business) → query GSI2 with `PK = {business}#{productType}`, `SK = {LaunchInputKey}` to find the value from any other country. If found → return with source: `OWN\_HISTORY`.
c. If no own-history → cross-business fallback:
 * Query GSI1 for all businesses' values for this LaunchInputKey, filtered to same `productType` and `countryCode`.
 * If results ≥ MIN_SAMPLE_THRESHOLD (3): compute most-common value → return with source: `CROSS\_BUSINESS`.
 * If results < 3: broaden — query GSI1 for same LaunchInputKey and productType across all countries.
 * If broadened results ≥ 3: compute most-common value → return with source: `CROSS\_BUSINESS`.
 * If still < 3: return with source: `NONE` and rationale "Insufficient data to make a grounded recommendation."
* Return a `FormRecommendationResponse` with all fields.
Tie-breaking: When multiple values tie for most-common, the most recently submitted value (by `lastUpdated`) is returned. Rationale: more recent data is more likely to reflect current best practice.
---
#### Component 5 — Parker MCP Tool \([💬](#comment-7)`get\_launch\_form\_recommendations`\)
Registered as a new tool in the existing MCP Gateway alongside current tools (e.g., launch status). Claude invokes it via function calling when the pre-seeded prompt signals a form guidance request. Claude combines the tool's structured field recommendations with existing FAQ/SOP knowledge base context to produce the plain-language explanation of the task.
​
**How Claude knows to call this tool:** The tool's `description` field includes the phrase "Call this whenever a client invokes Ask Parker on a supported form." Combined with the pre-seeded prompt's explicit form context, Claude will reliably invoke it. Note that the existing FAQ/SOP Bedrock KB may also return chunks on this query (Parker always retrieves from it). The LLM is expected to use the tool's structured output for field-level values and source attribution, and to use FAQ chunks for any surrounding procedural context. The system prompt for the Parker Lambda should be updated to instruct Claude that tool results take precedence over FAQ retrieval for recommendation values.
​
**N1.3 compliance:** N1.3 requires reusing the existing Parker chat surface and knowledge-base infrastructure rather than introducing a parallel chat system. This design satisfies N1.3 by reusing the Parker WebSocket surface, the MCP Gateway (existing tool invocation infrastructure), and the `DigitalCentralGenAIAssistant` Lambda for response generation. The recommendation data store (DynamoDB) is new, but it is a backend data source — not a parallel chat or retrieval system. The delivery mechanism is entirely existing Parker infrastructure.
​
**Tool input schema:**

```
{  
  "name": "get_launch_form_recommendations",  
  "description": "Returns recommended values for each field on a given LA input form, grounded in the business's own launch history or cross-business aggregates. Call this whenever a client invokes Ask Parker on a supported form.",  
  "input_schema": {  
    "type": "object",  
    "properties": {  
      "business":    { "type": "string" },  
      "formType":    { "type": "string" },  
      "countryCode": { "type": "string", "description": "Country code, e.g. US, IN, DE, AU" },  
      "productType": { "type": "string" }  
    },  
    "required": ["business", "formType", "countryCode", "productType"]  
  }  
}
```
**Tool response schema \(returned to Claude, which renders it as natural language\):**

```
{  
  "formType": "SPID_INPUT",  
  "fields": [  
    {  
      "fieldKey": "subscriptionProviderName",  
      "fieldLabel": "Service Provider Name",  
      "classification": "REGIONAL",  
      "recommendedValue": "ALEXABANYAN_SUBS",  
      "source": "OWN_HISTORY",  
      "rationale": "Your business used this value in your US and UK launches."  
    },  
    {  
      "fieldKey": "subscriptionProviderId",  
      "fieldLabel": "Service Provider ID",  
      "classification": "REGIONAL",  
      "recommendedValue": "ALEXABANYAN_SUBS__US",  
      "source": "OWN_HISTORY",  
      "rationale": "Your business used this value for the US marketplace."  
    },  
    {  
      "fieldKey": "subscriptionCurrencyCode",  
      "fieldLabel": "Subscription Currency Code",  
      "classification": "REGIONAL",  
      "recommendedValue": null,  
      "source": "NONE",  
      "rationale": "Insufficient data to make a grounded recommendation. Consult your DA contact."  
    }  
  ]  
}  

```
---
#### [💬](#comment-8)Component 6 — "Ask Parker" UI Button
A new "Ask Parker" button on each of the 8 supported input form ToDo cards (GENERAL_LEDGER_INPUT, DA_ONBOARDING_INPUT, DPP_ONBOARDING_INPUT, etc...) in the LaunchAccelerationApplicationWebsite React frontend. The button appears on the input form page — where the client sees and fills in the actual fields (e.g., Invoicing Type, Service Provider ID). When a client doesn't know what value to enter, they click 'Ask Parker' on that same page and receive recommendations in the Parker chat overlay. The button includes a short descriptor (e.g., "Get recommended values based on launch history") so clients understand its purpose before clicking.
* [💬](#comment-9)Weblab: A new weblab (separate from the existing `ASK\_PARKER\_BUTTON`) will be created for this feature. A single weblab gates the entire experience: if treatment = T1, the button renders on the frontend and the tool responds on the backend. If treatment = C, the button is hidden and the tool is not invoked. This ensures a consistent client experience with no coupling to other features.
* Integration mechanism: The `useAskParker` hook from `@amzn/digital-central-app-core-components` provides cross-component communication with Parker via custom DOM events. When `askQuestion\(\)` is called, it dispatches a `CustomEvent` named `ask-parker` on `window`. Parker (injected as an overlay by the Digital Central navbar/trim) listens for this event and opens the chat with the provided message. No direct WebSocket management is needed in the LA frontend — the hook handles everything.
* This pattern is already in use in the LA codebase. `FailureMessageLink.tsx` demonstrates it.
* On click, the button calls `askQuestion` with the following auto-generated, task-scoped prompt:

```
I need help completing the {[💬](#comment-10)formLabel} form for my {countryCode} launch  
of {productType}. My business is {business}. Please explain what this  
form is for and recommend values for each field.  

```
The frontend has access to `business`, `countryCode`, `productType`, and `formLabel` from the launch context already present when the ToDo card renders — the same context used to populate the card's header and to call the `SubmitLaunchInput` API.
* The prompt provides enough structured context for Claude to deterministically invoke `get\_launch\_form\_recommendations`.
* No pre-fill, no submission. Recommendations are read-only and clearly labeled as assistive (N1.4).
**Form-to-Fields Mapping:** The list of relevant LaunchInputKeys for the form is included in the pre-seeded prompt sent to Claude. Claude passes these to the tool as input. No backend form-to-fields static map is needed.
---
## 6. Monitoring and Alarms
The following CloudWatch metrics should be emitted by the Ingestion Lambda and Recommendation Tool Lambda:
||Metric|Description|Alert threshold|
|---|---|---|---|
|1|`IngestionEvents.Processed`|SNS messages successfully processed|— (informational)|
|2|`IngestionEvents.Skipped`|Messages skipped (non-SUCCESS taskStatus, test data, non-LA source)|— (informational)|
|3|`IngestionEvents.Failed`|Events sent to DLQ|> 0 for 5 min → alert|
|4|`DLQ.Depth`|Messages in SQS DLQ|> 0 → alert|
|5|`ToolInvocations.Count`|Total `get\_launch\_form\_recommendations` calls|— (informational)|
|6|`ToolInvocations.Latency`|P50/P99 tool Lambda duration|P99 > 1000 ms → alert|
|7|`ToolInvocations.Errors`|Tool Lambda 5xx errors|> 0 for 5 min → alert|
|8|`Recommendations.NoBasis`|Fields returned with `source: NONE`|Monitor for data coverage gaps|

---
## 7. Alternative Approaches
### Alternative A: Store KB as a new Bedrock Knowledge Base \(S3-backed\)
Launch data could be serialized into documents and indexed into a new Bedrock KB using the same vector search infrastructure Parker already uses.
​
**Pros:** Reuses existing KB infrastructure and operational pattern. No new data store to provision. Natural language queries work without defining a rigid schema.
​
**Cons: **Vector search is non-deterministic — the same query can return different chunks across calls. Field recommendations require exact-match lookups (give me the value for field X for business Y in marketplace Z), not semantic similarity. The cross-business recommendation (F1.3) requires structured aggregation ("most common value across 8 IAP Google launches in IN") which vector search cannot express — the LLM would have to aggregate from retrieved chunks itself, which is unreliable. Source attribution (F1.7) requires a deterministic code path, not LLM interpretation of chunk metadata. The recommendation fallback hierarchy (own-history → cross-business → no-basis) cannot be enforced by the LLM; it must be enforced by code.
​
In discussions with Nitish: Precision is more important than fast response for this use case. A tool with a well-defined input schema is how you get deterministic behavior. No point having another Bedrock KB — not deterministic.
​
**Decision: Rejected.** DynamoDB with structured access patterns is the correct fit for this use case.
### Alternative B: Polling-based ingestion \(scheduled EventBridge rule\)
A scheduled Lambda could scan `ClientLaunchInput` every N minutes for new or updated records.
​
**Cons:** Introduces artificial latency between a launch update and KB availability, wastes compute on unchanged records, and violates N1.1 (event-driven requirement).
​
**Decision: Rejected** in favor of the SNS Subscription on ClientLaunchInput.
​
### Alternative C: DDB Stream on ClientLaunchInput
The Ingestion Lambda subscribes to every INSERT/MODIFY event on ClientLaunchInput. Must handle version ordering (events arrive out of order), IsActive filtering (delete stale records when IsActive='false'), and intermediate noise (partial saves before final submission).
​
**Decision:** Rejected in favor of SNS subscription. The SNS topic fires exactly once per successful form submission, eliminating version ordering, IsActive handling, and intermediate state processing. Simpler Lambda (~40 lines vs. ~100+), no conditional writes, no delete path.
---
## 8. Task Breakdown
||#|Task|Milestone|Notes|Asana|Effort (days)|End Date|Actual Start Date|Actual Completion Date|
|---|---|---|---|---|---|---|---|---|---|
|1|T1|Ship weblab-gated “Ask Parker" button to beta — add button to the 8 supported ToDo cards using useAskParker hook with a dummy prompt, gated by new weblab. Demonstrates understanding of frontend code, weblab, and dev process.|M0|M0 Exit criteria. Button exists in beta, Parker doesn't need to answer correctly yet.|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216549375833210?focus=true|2|7/15/2026|7/10/2026|7/14/2026|
|2|T2|Create LaunchConfigurationHistory DynamoDB table with GSI (CrossBusinessIndex) in DCCS account (046471611638) + GSI|M1|Schema defined in §5.2. Single table with GSI for cross-business queries.|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216609086203675?focus=true|1|7/16/2026|7/15/2026|7/15/2026|
|3|T3|Define global/regional classification for all LaunchInputKeys[Quip doc VSFKAvWJs3FF: LaunchInputKeys]|M1|Mixed fields confirmed with Phyllis. Output: static JSON config|https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216636750047927?focus=true|3|7/21/2026|7/16/2026|7/21/2026|
|4|T4|Create dummy ingestion handler + CDK wiring (SNS → SQS → Lambda). Proves path is connected end-to-end.|M1|Two-package CR: Lambda + CDK. Verified in beta via CloudWatch logs.|https://app.asana.com/1/8442528107068/project/1216672193957579/task/1216738914017732?focus=true|3|7/27/2026|7/17/2026|7/23/2026|
|5|T5|Add real ingestion logic — reads ClientLaunchInput, writes all fields (blocklist approach) to LaunchConfigurationHistory. DLQ alarm, IAM permissions, timeout updates.|M1|Tested in beta via CDK deploy.|https://app.asana.com/1/8442528107068/project/1216672193957579/task/1216841849400535|2|7/28/2026|7/22/2026|7/28/2026|
|6|T6|Run one-time backfill of LaunchConfigurationHistory from existing ClientLaunchInput records (IsActive=true, Source=LA). Verify record counts match expectations.|M1|Create new Lambda (reuse logic). Write a wrapper to call it multiple times to scan DDB.|https://app.asana.com/1/8442528107068/project/1216672193957579/task/1216976001701436|4|8/3/2026|7/27/2026|7/28/2026|
|7|T7|Verify ingestion correctness — for AlexaBanyan (34 country/productType combos), confirm LaunchConfigurationHistory contains correct values per field per country, and GSI returns correct cross-business results|M1|M1 Exit criteria.|https://app.asana.com/1/8442528107068/project/1216672193957579/task/1216976001701436?focus=true|1|8/4/2026|7/28/2026|7/29/2026|
|8|T8|Build Recommendation Engine Lambda — implement recommendation hierarchy (own-history → cross-business via GSI → no-basis), global/regional query logic, MIN_SAMPLE_THRESHOLD check|M2|Depends on T3, T4, T5. LaunchInputKeys provided as input from prompt — no static form-to-fields map.|https://app.asana.com/1/8442528107068/project/1217070016934125/task/1217072254499312?focus=true|5|8/11/2026|7/30/2026|8/10/2026|
|9|T9|Register get_launch_form_recommendations as MCP Gateway Target — CDK change in DigitalCentralGenAIAssistantCDK, add entry to targetDefinitions array with Lambda ARN and tool schema JSON|M2|MCP Gateway invokes DCCS Lambda cross-account|https://app.asana.com/1/8442528107068/project/1217070016934125/task/1217072254499315?focus=true|2|8/13/2026|8/5/2026|8/7/2026|
|10|T10|Add "Ask Parker" button + weblab gate to all 8 supported cards with full pre-seeded prompt (including LaunchInputKey)|M3|Replace from M0 with real prompt containing business, countryCode, productType, formLabel, and LaunchInputKeys|https://app.asana.com/1/8442528107068/project/1217070016934125/task/1217341282191263?focus=true|3|8/18/2026|8/10/2026|8/14/2026|
|11|T11|Verify recommendation correctness — for a returning business (AlexaBanyan) and a first-time business, confirm tool returns correct values with correct sources for each of the 8 forms|M2|M2 Exit criteria.|​|2|8/20/2026|8/15/2026|8/16/2026|
|12|T12|End-to-end beta test — verify returning business (AlexaBanyan) and first-time business both receive correct recommendations on all 8 forms via Parker chat|M3|Phase 1 Exit criteria.|​|2|8/24/2026|8/17/2026|8/18/2026|
|13|T13|Define SwayamV2 → LA LaunchInputKey mapping|M4 (stretch)|Per BRD N2.1, mapping coverage expected complete.|​|4|​|​|​|
|14|T14|SwayamV2 backfill ingestion Lambda|M4 (stretch)|Reuses LaunchConfigurationHistory write path from T5. One-time batch job.|​|3|​|​|​|
|15|T15|Inline recommendation frontend component|M5 (stretch)|Calls get_launch_form_recommendations on card render. Reuses MCP tool from T8.|​|4|​|​|​|

---
## 9. Phase 2 Notes \(Stretch Goal\)
**SwayamV2 incorporation \(M4\):** SwayamV2 uses different LaunchInputKey identifiers than LA. A LaunchInputKey mapping must be defined (guaranteed complete per BRD N2.1). Once mapped, a one-time backfill Lambda reads SwayamV2 records and writes them through the same LaunchConfigurationHistory write path built in M1 — no new storage primitives required.
​
**Inline recommendation component \(M5\):** Rather than requiring the client to click "Ask Parker," recommendations surface automatically when the form loads. The frontend calls `get\_launch\_form\_recommendations` on card render and displays values in a read-only overlay alongside each field. A button opens the Parker chat for rationale on demand. This is purely additive — the MCP tool and recommendation engine from Phase 1 are reused unchanged; only the frontend component is new.
​
**Future extension \(beyond project scope\):** Nitish noted that other Amazon systems (downstream DA teams, music/video fulfillment configs) may hold business-specific configuration not yet in LA. A future iteration could federate recommendation sources across these systems. Not in scope for this project.
---
## 10. Open Questions
N/A
​
## 11. Sign Off
||Reviewer|Status|Date|
|---|---|---|---|
|1|Phyllis Jin (Mentor)|Approved|7/14/2026|
|2|Nitish Sekar|Approved|7/15/2026|

## 12. Appendix
From BRD [Quip doc 55CXAS2OYExH: BRD Parker Launch Assist Guided Input for the Launch Acceleration Workflow].
### A. Worked example — IAP Google ordering configuration \(MX Player, MX expansion\)
[image: Screenshot 2026-06-23 at 10.44.46 AM.png]​
Consider the technical-input ToDo card **"Prime – IAP Google – MX: DA system onboarding inputs"** (Externally Managed Payments configuration). A first-time business such as MX Player faces fields like:
* **Invoicing Type — Preview / Upfront / Final.** Tax-calculation basis (offer price vs. estimated EPIC amounts vs. authoritative EPIC amounts). A new business has no internal context for which to choose.
* **Government Invoicing** (toggle) — compliance with government-required invoice generation for EMP orders in specific regions.
* **External Refund** (toggle) — auto-cancel external subscriptions and refund on sync issues.
* **EMP Reconciliation / Purchase Acknowledgement** — enabled by default for IAP Google launches.
**[💬](#comment-11)Phase 1 experience.** The client clicks **Ask Parker** on this card. Parker opens pre-seeded with a task-scoped prompt and responds with:
​
_What this task does:_ This form configures how Externally Managed Payments (EMP) handles invoicing, refunds, and reconciliation for your IAP Google launch in MX.
​
_Invoicing Type_ — controls the basis for tax calculation. **Recommended: Preview.**_Source: most-common value across IAP Google launches by other businesses \(you have no prior launch with this field\)._
​
_EMP Reconciliation_ and _Purchase Acknowledgement_ are enabled by default for IAP Google launches — leave them on.
​
_Government Invoicing_ — this is a **regional** field. Based on the repetitive pattern in historical inputs for the MX marketplace, businesses typically set it to [pattern-derived value]. _Source: historical inputs for MX._
​
**Phase 2 experience.** The same recommendations appear **inline on the form when it loads**, with a button to open Parker for the explanation above if the client wants the rationale.
### B. Global vs. regional classification — examples
Global/regional is a field-level classification, the same for every business. Examples:
||Field|Classification|Implication for guidance|
|---|---|---|---|
|1|GLPG / GLPL|Global (business-level, country-ignorant)|Recommend reuse of the business's existing value across launches.|
|2|Business Type (B2C/B2B)|Global|Recommend reuse.|
|3|SPID (Service Provider ID)|Regional|Country-specific; suggest from the per-country historical pattern (F1.8), never copy across countries.|
|4|Invoicing Type (EMP)|Regional|Suggest from per-country pattern; do not copy forward.|
|5|Government Invoicing|Regional|Suggest from per-country pattern; flag country-specific.|

Final Classification:
Classification by form:
||Form|LaunchInputKey|Classification|
|---|---|---|---|
|1|GENERAL_LEDGER_INPUT|glpg|GLOBAL|
|2|​|glCode|GLOBAL|
|3|​|glpl|GLOBAL|
|4|DPP_ONBOARDING_INPUT|namespace|GLOBAL|
|5|​|clientTeamBindle|GLOBAL|
|6|​|clientCTICategory|GLOBAL|
|7|​|clientCTIType|GLOBAL|
|8|​|clientCTIItem|GLOBAL|
|9|​|subscription#productType|GLOBAL|
|10|​|g2s2Tables|GLOBAL|
|11|DA_ONBOARDING_INPUT (Web Subs)|legalEntityId|REGIONAL|
|12|​|fixupCheckbox|REGIONAL_WITH_DEFAULTS|
|13|​|devoRetryInterval|REGIONAL_WITH_DEFAULTS|
|14|​|devoBackoffFactor|REGIONAL_WITH_DEFAULTS|
|15|​|devoMaxWaitTime|REGIONAL_WITH_DEFAULTS|
|16|​|buc#chargeRedriveCheckbox|REGIONAL_WITH_DEFAULTS|
|17|​|firstRedriveAttempt|REGIONAL_WITH_DEFAULTS|
|18|​|secondRedriveAttempt|REGIONAL_WITH_DEFAULTS|
|19|​|maximumAmountForOptimisticOrder|REGIONAL_WITH_DEFAULTS|
|20|​|alwaysUseOptimisticFulfillmentCheckbox|REGIONAL_WITH_DEFAULTS|
|21|​|fulfillBeforeManualFraudCheckbox|REGIONAL_WITH_DEFAULTS|
|22|​|pcesilEnabled|REGIONAL_WITH_DEFAULTS|
|23|​|pcesilTimeout|REGIONAL_WITH_DEFAULTS|
|24|DA_ONBOARDING_INPUT (IAP)|invokeExternalRefund|REGIONAL_WITH_DEFAULTS|
|25|​|clientActionRequestWeblabEnabled|REGIONAL_WITH_DEFAULTS|
|26|​|clientActionRequestWeblabId|REGIONAL_WITH_DEFAULTS|
|27|​|empInvoice|REGIONAL|
|28|​|empInvoiceWeblabEnabled|REGIONAL_WITH_DEFAULTS|
|29|​|empInvoicingWeblabId|REGIONAL|
|30|​|empPurchaseAcknowledgementWeblabEnabled|REGIONAL_WITH_DEFAULTS|
|31|​|empPurchaseAcknowledgementWeblabId|REGIONAL_WITH_DEFAULTS|
|32|​|empReconciliationWeblabEnabled|REGIONAL_WITH_DEFAULTS|
|33|​|empReconciliationWeblabId|REGIONAL_WITH_DEFAULTS|
|34|​|governmentRequiredInvoiceEnabled|REGIONAL|
|35|SPID_INPUT|subscriptionProviderName|GLOBAL|
|36|​|subscriptionProviderId|REGIONAL|
|37|​|subscriptionsGroupId|GLOBAL|
|38|​|subscriptionProviderIdDescription|GLOBAL|
|39|​|subscriptionCurrencyCode|REGIONAL|
|40|YMS_WIDGET_INPUT|buc#ymsDetails|REGIONAL_WITH_DEFAULTS|
|41|​|widgetProvider|REGIONAL_WITH_DEFAULTS|
|42|​|websiteDisplayGroup|REGIONAL_WITH_DEFAULTS|
|43|​|widgetClass|REGIONAL_WITH_DEFAULTS|
|44|SUBSCRIPTION_RENEWAL_CALLBACK|renewalCallbackType|REGIONAL_WITH_DEFAULTS|
|45|​|renewalContract|REGIONAL_WITH_DEFAULTS|
|46|​|renewalCallbackDialupMode|REGIONAL_WITH_DEFAULTS|
|47|​|renewalCallbackFailure|REGIONAL_WITH_DEFAULTS|
|48|SUBSCRIPTION_TECHNICAL_INPUT|subscribeAWSAccountCheckbox|REGIONAL_WITH_DEFAULTS|
|49|​|awsAccountId|REGIONAL_WITH_DEFAULTS|
|50|​|awsAccountIdProd|REGIONAL_WITH_DEFAULTS|
|51|​|differentProdAWSAccountCheckbox|REGIONAL_WITH_DEFAULTS|
|52|​|clientUsesRpsCheckbox|REGIONAL_WITH_DEFAULTS|
|53|​|customerPaymentPortalReadyCheckbox|REGIONAL_WITH_DEFAULTS|
|54|​|billingStatus|REGIONAL_WITH_DEFAULTS|
|55|​|defaultStartState|REGIONAL_WITH_DEFAULTS|
|56|​|sendLifecycleMessagesCheckbox|REGIONAL_WITH_DEFAULTS|
|57|​|sendSubscriptionUpdateMessagesCheckbox|REGIONAL_WITH_DEFAULTS|
|58|​|subscriptionLineOfBusiness|REGIONAL_WITH_DEFAULTS|
|59|​|buc#determinePopularityCheckbox|REGIONAL_WITH_DEFAULTS|
|60|​|callerId|REGIONAL_WITH_DEFAULTS|
|61|​|exclusionPlan|REGIONAL_WITH_DEFAULTS|
|62|YMS_WEBSITE_DISPLAY|widgetProvider|REGIONAL_WITH_DEFAULTS|
|63|​|websiteDisplayGroup|REGIONAL_WITH_DEFAULTS|


## Comments

### Comment Thread 1 {#comment-1}

> each input field's purpose

Rainy Jain: you mean each input fields purpose?

Gurmeher Kaur: ✅ Yes -- made this change

### Comment Thread 2 {#comment-2}

> eight high-confusion forms.

Aaron Lin: How did we identify these forms? Which forms are they?

Gurmeher Kaur: These forms were identified by Phyllis in the Project Plan. They are:`GENERAL_LEDGER_INPUT`, `DA_ONBOARDING_INPUT`, `DPP_ONBOARDING_INPUT`, `SPID_INPUT`, `YMS_WIDGET_INPUT`, `SUBSCRIPTION_RENEWAL_CALLBACK_INPUT`, `SUBSCRIPTION_TECHNICAL_INPUT`, `YMS_WEBSITE_DISPLAY_INPUT`.

Tahsin Kazi: Just FYI, those are the Dynamic input forms.

Aaron Lin: Oh got it

### Comment Thread 3 {#comment-3}

> broadens data sources

Vaibhav Tyagi: which data sources ?

Gurmeher Kaur: SwayamV2 -- the former version of Launch Acceleration that some businesses used before DC. Those businesses have historical launch records in SwayamV2 but not in LA, so Phase 2 maps their field keys to LA's schema and ingests them into the same knowledge base.

### Comment Thread 4 {#comment-4}

> configuration

Rainy Jain: On what variables these configurations can differ, do we have anecdotes from existing launch inputs

not all configs would be similar across businesses

Gurmeher Kaur: Yes - that's where global/regional classification comes in. Some fields are same across all marketplaces for a business, but fields like SPID and currency code are regional. We never recommend reusing a regional value across marketplaces

### Comment Thread 5 {#comment-5}

> contains marketplaceCode

Tahsin Kazi: What is the reasoning behind this assumption? How is marketplace code specifically relevant?

Gurmeher Kaur: I just included it because marketplace is part of my table's partition key. I need it to store and query recommendations, so validated that it is included

### Comment Thread 6 {#comment-6}

> 5. Proposed Solution

Vaibhav Tyagi: lets have a back fill script for existing data

Gurmeher Kaur: ✅

### Comment Thread 7 {#comment-7}

> get_launch_form_recommendations

Phyllis Jin: minor: tool ID should be unique so we need a more specific name like "get_launch_form_recommendations"

Gurmeher Kaur: ✅

### Comment Thread 8 {#comment-8}

> Component 6 — "Ask Parker" UI Button

Sarath Patlolla: If Parker recommends a value and the client uses it but it turns out wrong, how does the system learn? There's no negative signal mechanism

Gurmeher Kaur: This is out of scope because the system is a lookup engine (not a learning model), and edits naturally correct the data over time. A requirement is also that it states clearly it does not have enough information rather than giving made-up values. If the team ever wants explicit thumbs-up/thumbs-down feedback, could be a future iteration/extension!

### Comment Thread 9 {#comment-9}

> Weblab: A new weblab

Phyllis Jin: Do we need a weblab in MCP Tool as well?

Gurmeher Kaur: ✅ Nope, resolved

### Comment Thread 10 {#comment-10}

> formLabel

Phyllis Jin: how do we map the formLabel to list of input fields?

Gurmeher Kaur: The mapping already exists in the frontend code — `LaunchAccelerationApplicationWebsite/src/components/dynamic-inputs/form-constants/` has a file per form (e.g., `spidInput.tsx`) that exports a `launchInputs` array. I derive a static map in the backend from these definitions. DA_ONBOARDING_INPUT is parameterized by productType.

### Comment Thread 11 {#comment-11}

> Phase 1 experience

Nitish Sekar: I'd recommend getting input from Hesham and/or Rodrigo during product OH on different options for the CX.


### Other Comments

> Thread 1

Phyllis Jin: This is the solution not a requirement?

Gurmeher Kaur: Yes, will change to "Event-driven ingestion that updates only on new data (N1.1)"

---

> Thread 2

Phyllis Jin: is it existing already?

Gurmeher Kaur: Yes, I confirmed Kinesis Data Stream is already enabled in beta. DDB is not enabled, so I was thinking I'll just subscribe as an additional consumer to the Kinesis one.

---

> Thread 3

Phyllis Jin: This is duplicated with #2

Gurmeher Kaur: ✅

---

> Thread 4

Phyllis Jin: Given we have phase 2 to consume Swayam data, we only do schema migrate with other data source? means ClientOnboardingInput keys are source of truth?

---

> Thread 5

Phyllis Jin: Instead of boxes, better to use AWS service icon for clear visibility

---

> Thread 6

Phyllis Jin: Is this DDB duplicated? We can scan the ParkerFieldHistoryDDB and analyze?

Gurmeher Kaur: It's not duplicate data--ParkerFieldHistory is the source of truth, and ParkerCrossBusinessStats only stores the pre-computed aggregate. We could derive it by scanning ParkerFieldHistory, but pre-computing keeps tool latency at O(1) instead of scanning each time. The difference is small at the current scale though...

---

> Thread 7

Phyllis Jin: IsActive might become false when clients edit the input and bump up launch version, how do we handle this?

---

> Thread 8

Phyllis Jin: The Parker tool federation can integrate with Lambda in external AWS account, so we don't need to put everything in the Parker account, we could put the Lambda in DCCS account (the same account as ClientLaunchInput DDB), and DDB stream is good enough (Kinesis is not necessary)

---

> Thread 9

Phyllis Jin: You can create a new Weblab

Gurmeher Kaur: One update on this question:

Kyle showed me the existing pattern, the `useAskParker` hook from `@amzn/digital-central-app-core-components` and the `FailureMessageLink.tsx` example which uses `WEBLAB_ID.ASK_PARKER_BUTTON`. He said I just need to configure the button using that hook.

---

> Thread 10

Nitish Sekar: The MCP gateway resides in the Parker account, but the tool resides in the LADMS account.

Gurmeher Kaur: ✅

---

> Thread 11

Nitish Sekar: I wouldn't scope this to input forms explicitly. It might affect the response if I directly ask Parker via chat about a specific input.

This kinda ties into our offline discussion around the get_business_config tool, and how this new tool might be overlap (or eventually replace) the current static tool: [package LaunchAccelerationMCPToolLambda, file src/launch_acceleration_mcp_tool_lambda/tools/get_business_config.py]

---

> Thread 12

Nitish Sekar: We could simplify it and use a single weblab. If the tool is tied to the new button, doesn't hurt to have a single weblab. Because the treatment would never be inconsistent between the frontend and backend.

Gurmeher Kaur: ✅

---

> Thread 13

Nitish Sekar: I'm curious about this. Are you referring to the 8 components in code, or 8 tasks that have to-do cards tied to inputs?

Gurmeher Kaur: ✅ Clarified

---

> Thread 14

Nitish Sekar: NIT: I'd call this `LaunchConfigurationHistory`

Gurmeher Kaur: ✅ Will change

---

> Thread 15

Phyllis Jin: Maybe we should not put this in the assumption, because if we do want to get a finalized client inputs, we should subscribe to the WorkflowExecutionDetails when a workflow status has been marked as COMPLETED, then we don't need to worry about any editing happened during the launch and filter on the IsActive boolean

---

> Thread 16

Vaibhav Tyagi: dint understand what do you mean by intercepts here?

---

> Thread 17

Nitish Sekar: NIT: ClientOnboardingID might be more relevant.

---

> Thread 18

Rainy Jain: If users have to Ask Parker why are we limiting to step 4. It would make sense if this is proactive to have steps

Gurmeher Kaur: Yes good point! In Phase 1, the button is available whenever the client is on the form, not strictly tied to a step. They can click anytime they need help. The step reference was just to show where it fits in the overall flow. In Phase 2 (stretch), guidance surfaces proactively inline on form load

---

> Thread 19

Tahsin Kazi: NIT: LaunchInputKeys

---

> Thread 20

Sarath Patlolla: Is it only 1 lambda for all regions

Gurmeher Kaur: For Phase 1, yes -- one Lambda in us-west-2 processing the beta table

---

> Thread 21

Phyllis Jin: Or we can simplify to handle isActive = true only and you only need to override the existing record with new values (no delete needed)

---

> Thread 22

Nitish Sekar: During implementation, we'd need to account for ROW marketplaces. For such use cases, we'd probably need the corresponding country code instead of marketplace code.

---

> Thread 23

Phyllis Jin: Is this a column in the DDB, or we just list it for reference?

---

> Thread 24

Nitish Sekar: This would depend on the input imo. For business use cases/features on the BRD, you could provide most-common values specific to a product type and country combo. But for technical inputs, you'd want business-specific recommendations.

Sarath Patlolla: When two values are equally common across businesses, what does the most-common return

Gurmeher Kaur: 1) BRD recs are out of scope. For technical inputs on new businesses, it can be the most common among businesses with the same product type in the same marketplace.

2) Good edge case - When multiple values tie for most-common, the most recently submitted value (by lastUpdated) is returned.

---

> Thread 25

Aaron Lin: Are we going to do a backfill? Or are we only going to keep track of new launch input keys that come in. How are we accounting for this?

Gurmeher Kaur: ✅ Added one-time backfill into task breakdown and Component 1

---

> Thread 26

Phyllis Jin: The column name could be more describable like InputId

---

> Thread 27

Nitish Sekar: What's the purpose of having this config? What are the drawbacks of simply relying on the schema?

---

> Thread 28

Phyllis Jin: You don't need GSI1PK and GSI1SK columns in the table, based on the query cases you listed below. GSI1 PK = InputId (SK column) and GSI1 SK = PK

---

> Thread 29

Rushikesh Nalla: Do we really need this? Not a fan of having this manual mapping.

Tahsin Kazi: Will this contain all launch input keys?

Gurmeher Kaur: Yes, the goal is to have every LaunchInputKey that appears in the 8 supported forms classified. This was outlined in project plan by Phyllis and is needed as a core differentiator in how recommendations work

---

> Thread 30

Tahsin Kazi: Where will this Lambda reside?

Gurmeher Kaur: All new infrastructure (Lambda + DynamoDB table) lives in the DCCS account (046471611638, us-west-2)

---

> Thread 31

Phyllis Jin: what is the answer then?

---

> Thread 32

Phyllis Jin: Is this a new column? What about reuse the GSI? so you can do startWith on the GSI SK

---

> Thread 33

Phyllis Jin: Can we use wildcard in GSI SK?

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | 55CXAS2OYExH |
| Package | LaunchAccelerationMCPToolLambda |
