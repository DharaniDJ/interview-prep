# BRD: Parker Launch Assist — Guided Input for the Launch Acceleration Workflow

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 55CXAS2OYExH |
| Project | RAGAS gate |
| Words | 2209 |
| Depth | 0 |
| Found from | seed: projects.md index |

**Doc details as stated in the doc:**

- **Status:** Draft
- **Author:** jinzhaof
- **Date:** 2026-06-22

## Outline

- 1. Problem Statement
- 2. Tenets
- 3. Scope & Non-Goals
  - In scope
  - Non-goals
- 4. Requirements
  - Phase 1 — Basic goal
  - Phase 2 — Stretch goal \(target within 12 weeks\)
- 5. Appendix
  - A. Worked example — IAP Google ordering configuration \(MX Player, MX expansion\)
  - B. Global vs. regional classification — examples

## Content

**Status:** Draft
**Author:** jinzhaof
**Date:** 2026-06-22
**Type:** Intern project (~12 weeks)
---
## 1. Problem Statement
Launch Acceleration (LA) is the Digital Central workflow that guides Amazon digital businesses through launching their products into marketplaces. Today LA serves 15+ digital businesses, with ~20 completed launches and ~80 in-flight launches. Throughout a launch, clients complete a series of client-action ToDo cards, each modeled as a task node that requires the client to provide inputs and submit. There are two kinds of input forms:
* **BRD collection** — the first step of a launch, capturing the features the business wants to enable for the product (e.g., Auto Renew, Free Trial, GeoGating, Promo Code). The features selected here determine which downstream systems are invoked.
* **Technical inputs** — later forms that configure the downstream DA systems backing the selected features (e.g., Ordering/EMP, Subscription/Service Provider, YMS, Payment).
From client feedback and recurring questions, two pain points dominate the launch experience:
​
**Pain point 1 — Repetitive data entry across marketplace/country expansion.** LA treats every launch as an independent unit. Much of the configuration a business provides is effectively _global_ (the same across all of that business's launches — e.g., GLPG, Business Type, Seller of Record), yet because each launch is isolated, clients re-enter the same values for every marketplace expansion. We shipped a **Cloning CX** (copy configuration from a chosen source launch into a new launch) to reduce this. Cloning does not copy indiscriminately — we manually evaluated and annotated which input keys are clonable, and only those values are copied. But Cloning CX still has limitations:
* **It requires the client to manually select a single source launch.** That one source launch cannot represent the most-common / recommended configuration for a marketplace expansion — it is just whatever launch the client happened to pick.
* **It requires prior history on Digital Central.** If a business has no historical launch on DC, there is nothing to clone from.
**Pain point 2 — New businesses lack context for DA-internal configuration.** Many technical-input forms expose DA-internal, system-facing configuration that a business new to Amazon has no way to reason about. For example, Amazon recently acquired MX Player in India; if MX Player expands to new marketplaces, they face forms such as "Invoicing Type: Preview / Upfront / Final" or "Soft Decline Retry Times" with no internal context for what the right answer is. These forms were designed for the consuming systems (Ordering, Payment, Subscription), not for a first-time client, and today clients rely on heavy manual guidance from DA to complete them.
​
Digital Central already ships **Parker**, a chatbot that answers frequently asked questions about the launch process from an SOP knowledge base. Parker is well positioned to address both pain points, but today it is passive and generic: it answers questions a client thinks to ask, with no awareness of the specific business, the specific task in front of the client, or that business's own launch history. **This project enhances Parker to actively guide clients through completing LA forms** — telling them which values are global vs. regional, and recommending values (with explanations) for the task they are currently on.
---
## 2. Tenets
* **The client stays in control.** Parker explains and recommends; it does not silently decide. The client always reviews and submits. Recommendations are clearly labeled as recommendations, with the reasoning shown.
* **Recommendations are grounded, not invented.** Every recommended value traces to a real source — the business's own prior launches, or an aggregate across businesses — and Parker states which. Parker never fabricates a value when it has no basis for one.
* **Meet the client where the work is.** Guidance appears in the context of the task the client is completing, pre-scoped to that form, rather than requiring the client to know what to ask.
* **Distinguish global from regional.** Reducing repetitive entry depends on correctly separating configuration that carries across launches from configuration that must change per marketplace. We never recommend reusing a value that is regional by nature.
* **Reuse what LA already owns.** Build on existing launch data and the existing Parker/knowledge-base infrastructure before introducing new data sources.
* **Earn trust incrementally.** Ship explanation and recommendation as an assistive, opt-in experience first; expand to more automated, always-on guidance only after the recommendations prove accurate.
---
## 3. Scope & Non-Goals
### In scope
* A **per-business launch knowledge base** derived from existing LA launch data, supporting a field-level **global** vs. **regional** classification (uniform across all businesses) used to drive recommendations.
* A **cross-business recommendation capability** for first-time businesses with no launch history, based on the most-common value for each field across all businesses, filtered by product type and marketplace.
* A **task-scoped Parker entry point** on LA ToDo cards / input forms that produces, for the task at hand: (a) a plain-language explanation of the task and its fields, and (b) recommended values with rationale and source.
* Incorporation of **historical SwayamV2 launch records** into the knowledge base (stretch goal — see Phase 2).
* Coverage of **launch input forms \(technical inputs\) and their ToDo cards**, beginning with a focused set of high-confusion forms.
### Non-goals
* **Parker does not submit forms on the client's behalf.** Auto-fill / auto-submit is explicitly out of scope (even in Phase 2, the client reviews and submits).
* **BRD collection is out of scope.** This project focuses on guiding launch input forms and ToDo cards; it does not guide the BRD feature-selection step.
* **No change to the launch workflow graph, task model, or the set of inputs collected.** This project changes how clients are _guided_ to fill inputs, not what inputs exist or how the workflow executes.
* **No replacement of Cloning CX.** This project complements cloning by adding global/regional awareness and cross-launch recommendations; deprecating cloning is out of scope.
* **No new downstream-system integrations.** Parker reads launch configuration and explains it; it does not call Ordering, Payment, Subscription, etc.
* **No validation/enforcement of input correctness.** Parker recommends; it does not block submission or guarantee a value is valid for a given system.
* **Not a general-purpose chatbot expansion.** Scope is limited to guiding LA input completion, not broadening Parker's domain.
---
## 4. Requirements
Requirements are organized by phase. **Phase 1 is the basic goal.****Phase 2 is the stretch goal** we hope the intern can complete within the 12 weeks.
### Phase 1 — Basic goal
#### Functional requirements
||ID|User story|
|---|---|---|
|1|F1.1|As a business client, I can receive recommendations grounded in my business's own historical launch data, drawn from my completed and in-flight launches on LA.|
|2|F1.2|As a business client, I can rely on a consistent global/regional classification for each field that is the same across all businesses (e.g., SPID is always regional), so recommendations correctly distinguish reusable values from marketplace-specific ones.|
|3|F1.3|As a first-time business client with no launch history, I can still get a recommended value for each field, computed as the most-common value for that field across all businesses, filtered by my product type (e.g., IAP Google, Web Subs) and marketplace.|
|4|F1.4|As a business client, I can use an **"Ask Parker"** action on the supported high-confusion input forms / ToDo cards. Initial set: `GENERAL\_LEDGER\_INPUT`, `DA\_ONBOARDING\_INPUT`, `DPP\_ONBOARDING\_INPUT`, `SPID\_INPUT`, `YMS\_WIDGET\_INPUT`, `SUBSCRIPTION\_RENEWAL\_CALLBACK\_INPUT`, `SUBSCRIPTION\_TECHNICAL\_INPUT`, `YMS\_WEBSITE\_DISPLAY\_INPUT`.|
|5|F1.5|As a business client, when I invoke "Ask Parker," I can have the conversation box open pre-seeded with an auto-generated, task-scoped prompt, so I don't have to type the question myself.|
|6|F1.6|As a business client, I can read a plain-language explanation of the task and its fields, plus recommended values each with a short rationale.|
|7|F1.7|As a business client, I can see the source of each recommended value — whether it comes from my own prior launches (and whether the field is global or regional) or from the cross-business most-common aggregate.|
|8|F1.8|As a business client, for a regional field I can get a value suggested from the repetitive pattern Parker finds in the historical inputs for the specific marketplace/country in scope, rather than a blind copy from another marketplace.|
|9|F1.9|As a business client, I can trust that when Parker has no grounded basis for a value, it tells me so rather than inventing one.|

#### Non-functional requirements
||ID|Requirement|
|---|---|---|
|1|N1.1|The knowledge base SHALL subscribe to `ClientLaunchInput` DynamoDB stream events and update only when new launch data is injected (event-driven; no polling cadence).|
|2|N1.2|Parker SHALL respond to an "Ask Parker" invocation within an interactive latency budget consistent with the existing Parker chat experience.|
|3|N1.3|The "Ask Parker" entry point SHALL reuse the existing Parker chat surface and knowledge-base infrastructure rather than introducing a parallel chat system.|
|4|N1.4|Recommendations and explanations SHALL be presented as assistive and clearly distinguishable from values the client has entered; the feature SHALL NOT alter, pre-fill, or submit form fields in Phase 1.|
|5|N1.5|Launch configuration data is not customer-sensitive; per-business historical values may be surfaced to that business and aggregated most-common values may inform other businesses, with no access restriction beyond existing LA controls.|
|6|N1.6|The starting set of supported forms SHALL be extensible — adding a new form to "Ask Parker" coverage SHALL not require redesigning the mechanism.|

### Phase 2 — Stretch goal \(target within 12 weeks\)
#### Functional requirements
||ID|User story|
|---|---|---|
|1|F2.1|As a business client who launched on SwayamV2 (the deprecated former version of LA, focused on DA service onboarding) but not yet on DC, I can still get recommendations grounded in my SwayamV2 historical records once they are incorporated into the knowledge base.|
|2|F2.2|As a business client, I can see recommended values inline within the card / input form, displayed automatically on load, without having to click "Ask Parker."|
|3|F2.3|As a business client, I can open the Parker conversation box from the inline component when I want the explanation / rationale behind a recommendation.|
|4|F2.4|As a business client, I can get inline guidance on all ToDo cards and input forms in the workflow, not just the initial focused set.|

#### Non-functional requirements
||ID|Requirement|
|---|---|---|
|1|N2.1|SwayamV2 uses different key identifiers per field; these SHALL be mapped to the corresponding LA input keys. Every SwayamV2 input is guaranteed to have a corresponding LA field, so mapping coverage is expected to be complete.|
|2|N2.2|The inline component SHALL meet the latency expectations of a form rendering — recommendations visible on load SHALL not noticeably delay the form.|
|3|N2.3|Always-on inline recommendations SHALL remain clearly labeled as recommendations and SHALL NOT auto-submit; the client SHALL always review before submitting.|

---
## 5. Appendix
### A. Worked example — IAP Google ordering configuration \(MX Player, MX expansion\)
[image: Screenshot 2026-06-23 at 10.44.46 AM.png]​
Consider the technical-input ToDo card **"Prime – IAP Google – MX: DA system onboarding inputs"** (Externally Managed Payments configuration). A first-time business such as MX Player faces fields like:
* **Invoicing Type — Preview / Upfront / Final.** Tax-calculation basis (offer price vs. estimated EPIC amounts vs. authoritative EPIC amounts). A new business has no internal context for which to choose.
* **Government Invoicing** (toggle) — compliance with government-required invoice generation for EMP orders in specific regions.
* **External Refund** (toggle) — auto-cancel external subscriptions and refund on sync issues.
* **EMP Reconciliation / Purchase Acknowledgement** — enabled by default for IAP Google launches.
**Phase 1 experience.** The client clicks **Ask Parker** on this card. Parker opens pre-seeded with a task-scoped prompt and responds with:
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
|1|GLPG / GLPL|Global (business-level, marketplace-ignorant)|Recommend reuse of the business's existing value across launches.|
|2|Business Type (B2C/B2B)|Global|Recommend reuse.|
|3|SPID (Service Provider ID)|Regional|Marketplace-specific; suggest from the per-marketplace historical pattern (F1.8), never copy across marketplaces.|
|4|Invoicing Type (EMP)|Regional|Suggest from per-marketplace pattern; do not copy forward.|
|5|Government Invoicing|Regional|Suggest from per-marketplace pattern; flag marketplace-specific.|


## Links found

_No links found._
