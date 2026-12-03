# Interview Prep: Dynamic BRD (LA BRD dynamic rendering + Feature Hub Dynamic Feature Configuration)

Speaker: Dharani Chinta (nvchinta), SDE, Digital Central team (ClientX, Digital Acceleration org).
Version 4, 2026-11-04 (adds 4.5, the rendering walkthrough, and your section 8 answers). Built from the Quip design docs and their comments, code on `origin/mainline` (Core Components on `origin/2.0`), git blame and history, pipelines, ACS offline snapshots, CloudWatch metrics and Logs Insights (read-only). Reviewed by a fact-checker, a bar raiser and a metrics auditor (round 1), a combined fact-check and bar-raiser pass (round 2), and a verifier (round 3).

Items marked **[CONFIRM]** need your answer before the interview. They are all in section 8.

---

## Cheat card (read this the morning of the interview)

**One line:** "I designed and built the config-driven BRD page in Feature Hub. One page renders any feature's requirements form from Amazon Config Store, through a shared API, and the form version is recorded with the workflow."

**Five numbers (all true, all sourced in section 7):**

| Number | What |
|---|---|
| 16 features, 21 configs | Feature BRD forms in beta ACS, one page, no per-feature UI code |
| ~7,500 form loads, 13 features | Feature Hub BRD reads in beta, last 90 days |
| 7 ms p50, 35 ms p90 | Server time for those feature form loads (in-memory ACS read) |
| ~540 test launches, 15 features | Feature-adoption CreateLaunchInput calls in beta, 90 days |
| ~251x | ACS query-space cut my ANY change allows (it was over the 100K limit) |

**Three decisions:** reuse GetPageComponents (one format, one renderer) · two ACS tables with a version pointer instead of a hash plus a DynamoDB snapshot table · show a clear error instead of a static fallback form.

**Three honest gaps:** Feature Hub is beta only · only version "1.0" exists and the page still asks for "1.0" · no browser-side load numbers.

**Two stories you own:** the ANY migration (Dive Deep, Bias for Action) · versioning simplified to two ACS tables after review (Invent and Simplify). For "a mistake": the marketplace-id bug (Q29).

---

## 0. Read this first: what is yours, what is not, and what is live

"Dynamic BRD" is two projects on one shared engine. Be clear about which part you built.

| Piece | What it is | Who built it | When | Live in prod? |
|---|---|---|---|---|
| GetPageComponents API | One LADMS API that returns a list of UI components (`UIComponent[]`) for a page id | Felipe Diaz (first version, for payment inputs) | May–Jun 2025 | Yes |
| LA Dynamic BRD | The LA BRD form is drawn from GetPageComponents (`pageId = brd-inputs`) instead of hard-coded React. Backend config is JSON in the LADMS JAR, plus compliance fields from another API. | Daniel Saw (sawdan): LLD and LA website side. Hankai Xing: backend provider. | LLD reviewed Nov 14 and Nov 24, 2025. First prod calls Dec 2–3, 2025. | Yes. GetPageComponents (all pages) served about 499K prod calls since Dec 2025. LA 2.1 still fetches `brd-inputs` from LADMS (confirmed). |
| Shared form engine | Core Components 2.0 `dynamic-form`: turns `UIComponent[]` into a react-hook-form form; adds `visibleWhen`, `nonStandard`, `collection` | Kyle Short (khshort) | Aug 28 – Sep 23, 2026 | Used by LA |
| **Feature Hub Dynamic Feature Configuration** | The Feature Hub "Feature Configuration" (BRD) page, drawn from GetPageComponents with `pageId = featureId`. Form config in ACS `FeatureBrdConfig`; version pointer in ACS `FeatureRegistryConfig`. | **You:** the LLD, the ACS-backed provider, the ACS version lookup at workflow start, feature workflow routing, the Feature Hub configuration page with its lock, edit and confirm flow, and the ACS BRD records themselves (details from feature owners). **Shared pieces by others:** clone replicator (Deepika), confirm hook and review step (Rainy), form seeding and review rendering (Siyi), version slot in the workflow record and the approved-version registry (Sai), form engine (Kyle). | LLD reviewed Jul 9, 2026. Code Jun 16 – Nov 3, 2026. | **No.** Beta only. The Feature Hub pipeline has no prod stage. Prod logs show 0 feature form loads and 0 feature launches in 90 days. Prod ACS has 1 BRD config (free_trial). |
| Bundle onboarding | D+P Bundle onboarded to the page-components registry; Bundle approved workflow versions | Vaibhav Tyagi (vibhuvt) | Sep–Oct 2026 | Yes (LA) |

**Your CRs, in order (from git and code.amazon.com):**

| Date | CR / commit | What you did |
|---|---|---|
| 2026-06-16 | CR-282482648 (Commons 3922701) | Pin ORCA executions to a definition version with ORCA "contexts": start created a context, edit reused it. It called a new control-plane gateway that was not in IAD yet, so prod launches failed until Vaibhav switched it to the legacy client on Jul 3 (CR-286560484). In Aug, Sai replaced the start side with the approved-version registry (CR-298718599). The edit-side reuse is still yours. |
| 2026-07-23 | CR-291558800 (LADMS c5311d1) | `FeatureAdoptionConfigDataProvider` + `AcsFeatureBrdConfigSource`: GetPageComponents reads ACS `FeatureBrdConfig`. Page ids = feature ids found in ACS. |
| 2026-07-28 | Model 3a75228 | Optional `brd-version` query param on GetPageComponents |
| 2026-09-01..02 | CR-293542477 (Commons a35071c, aa4537c; LADMS 2aa02e2) | At workflow start, a feature launch reads ACS `feature_brd_version` and records it in the workflow execution record (the slot Sai added in Aug). ACS reader bound as optional so other consumers fall back to the static config. |
| 2026-09-03 | CR-302302351 (LADMS c906cc1, Commons cb8c7b6) | Route feature launches to their own ORCA workflow using ACS `feature_workflow_name` |
| 2026-09-10 | CR-304082981 (FH a9677c3) | Render the Feature Configuration BRD in Feature Hub and add Save |
| 2026-09-11 | CR-304343920 (LADMS 02d02eb, Model 843f4b1) | Return `featureBrdVersion` in GetFeatureDetail |
| 2026-09-14 | CR-304967694 (FH fffa486) | Pass the feature's BRD version to GetPageComponents (through the URL) |
| 2026-09-15 | CR-305048975 (FH 2545705) | Lock a submitted BRD behind a controlled Edit action; edit-request path on confirm |
| 2026-09-16 | CR-305630029 (LADMS 0ef51a0) | Allow FEATURE_ADOPTION_EDIT clone before onboarding completes |
| 2026-09-17 | CR-305681813 (FH dcd4622), CR-305908109 (FH b56704a) | Edit = clone to a draft version; standalone confirmation review page |
| 2026-09-18 | CR-306169716 (FH 7e8fc58) | Gate BRD edit and confirm on LA's task rules |
| 2026-09-02, 09-21..22 | CR-293542477 (Commons aa4537c), CR-306877926 (LADMS ff075bf), CR-307110413 (LADMS de1ba09) | Fix a bug from my July code: we sent the marketplace id (ATVPDKIKX0DER) where ACS wanted a country |
| 2026-09-22 | CR-307160550 (FH b4d1263) | Cut outbound URL params to coId, version, id, to match LA. This also removed the brdVersion threading, so the page now uses the default "1.0". |
| 2026-09-22..23 | LADMS c48e724 (CR-307177054), fe67b6b (CR-307475770) | `featureId` on GetBusinessLaunches; feature launches only show there when weblab `DIGITAL_CENTRAL_FEATURE_HUB` is T1 |
| 2026-10-08 | CR-311552258 (FH 6345278) | Select Systems step (second GetPageComponents page) |
| 2026-10-14 | CR-313155363 (Core fd6e67c) | Shared engine honors config `defaultValue` |
| 2026-10-28 | Core 02508e9 (CR-317425401), Commons 809ee8f (CR-317419728) | `requiredGroup` rule: at least one checkbox in a group must be ticked |
| 2026-11-02..03 | CR-318864182 (LADMS 689f082), CR-318867696 + CR-318867776 (devo query-space pins), CR-319209174 (Commons 8d75df4 + LADMS 298d921, Nov 3) | Send country `ANY` to ACS, then pin the devo query spaces to ANY; ticket D571469421 resolved. The space was over the 100K limit and can be ~251x smaller. Prod pin comes when we sync devo to prod. |

You also built LA BRD pages before this: the À la carte multi-step dashboard (Dec 19, 2025), "complete review steps with BRD confirmation" (Dec 25, 2025), and routing feature launches from LA to Feature Hub (Sep–Oct 2026).

**Three honest points you must be ready for:**

1. **Feature Hub is not in prod yet.** Its pipeline has a Beta stage only. Prod logs show no feature form loads and no feature launches in 90 days. Say "built and used in beta, going to prod behind a weblab", not "launched".
2. **Only one BRD version exists ("1.0").** The workflow record stores the version per launch. But the Feature Hub page asks for the default "1.0". You first passed the version through the URL (CR-304967694), then your URL clean-up (CR-307160550) removed it. A test says `featureBrdVersion` is ignored "until a per-feature resolution is added". So the write path is done. The read path is not.
3. **Prod traffic numbers belong to the LA BRD**, not your page. Your own numbers come from beta logs.

**Suggested resume bullets (pick one):**

1. *Designed and built config-driven BRD forms for Digital Central Feature Hub: one React page renders any feature's requirements form from Amazon Config Store (ACS) through a shared GetPageComponents API; 16 features (21 configs) onboarded in beta with no per-feature UI code, serving ~7.5K form loads at 7 ms p50 server time.*
2. *Wired BRD versioning and edits for feature launches: the workflow records each feature's ACS form version at start, and edits clone to a draft and re-run the workflow; also traced an ACS query space that had passed the 100K limit and changed lookups so it can shrink ~251x.*

---

## 1. Words you will use (simple glossary)

| Word | Meaning in one line |
|---|---|
| BRD | Business Requirements Document. The first form a client fills: which features, prices, trials and so on. |
| LA | Launch Acceleration. The Digital Central app that runs a new digital business launch as a workflow of tasks. |
| Feature Hub | The Digital Central app for adding one feature (like Free Trial or Pause & Resume) to a business that is already live. |
| Feature Configuration page | The Feature Hub BRD page. The client answers that feature's questions here. |
| LADMS | LaunchAccelerationDataManagementService. A Java Coral service on Lambda behind API Gateway. It owns launch inputs and GetPageComponents. |
| GetPageComponents | `GET /launch/console/get-page-components?client-onboarding-id&client-onboarding-version&page-id&brd-version`. Returns `components: UIComponent[]` and `metadata`. |
| UIComponent | One form element on the wire: `componentId` (radio, checkbox, toggle, text, select, group, collection...), `launchInput` (the answer key), `label`, `inputOptions`, `validationRules`, `children`, `dependentOn` / `visibleWhen`, `props`. |
| pageId | Which form to build. `brd-inputs` for the LA BRD, the feature id (like `free_trial`) for Feature Hub. |
| ACS | Amazon Config Store. A managed config service with a web editor, optional CR approval, devo/prod stages, and a generated Java "offline client" that reads a snapshot in memory. |
| FeatureRegistryConfig | ACS feature that describes each feature: name, group, active flag, workflow name, available configurations, and `feature_brd_version` (the version pointer). |
| FeatureBrdConfig | ACS feature that holds the BRD form for each (feature, product type, country, BRD version). Attribute `brd_config` = list of `FeatureConfig`. |
| ORCA | LA's workflow engine, on Step Functions. Each feature has a DAG written in PDL. The first node is `BrdIntake`. |
| BrdIntake | The ORCA task that waits for the BRD. BLOCKING, an EVENT_WATCHER, 14-day SLA. All other tasks depend on it. |
| clientOnboardingId / Version | The launch record id and its version in the `ClientLaunchInput` DynamoDB table. Edits create a new version. |
| brdVersion | The version of the form config. Different from clientOnboardingVersion. |

---

## 2. The 60-second version (about 150 words)

"I work on Digital Central, the self-service portal Amazon's digital businesses use to launch. In 2026 we built Feature Hub, so a live business can add one feature, like Free Trial, without a full new launch.

Each feature needs its own requirements form. About 28 were planned. A React page for each would not scale, and every small change would need a deploy.

I designed and built the config-driven version. The form is written as records in Amazon Config Store. Our data service reads them through one API and returns a list of UI components. One Feature Hub page draws any feature from that list.

The hard part was versioning. A client who already submitted must keep the form they answered, and it must match their workflow. So the workflow records the form version at start, and edits copy the launch to a draft and re-run the workflow.

Today 16 features are set up in beta, with no per-feature UI code. Thirteen of them have been used, and their forms load in about 7 milliseconds on the server."

---

## 3. Main STAR speech (about 600 words, about 4 minutes)

Times are a guide. If they cut you off, the 60-second version above is enough.

### Situation (about 40 seconds)

"I'm an SDE on Digital Central. It's a self-service portal that helps Amazon's digital businesses, like subscriptions, launch new products. The core app is Launch Acceleration, or LA. LA runs a launch as a workflow of tasks in our workflow engine, ORCA. The first task is the BRD, the business requirements form.

In late 2025, my teammates Daniel and Hankai made the LA BRD dynamic. A backend API called GetPageComponents returns a list of UI components, and the page draws them.

In 2026 our big goal was post-launch feature adoption. A live business should add one feature, like Free Trial, from a new app called Feature Hub. Rushikesh designed the overall flow. Each feature is listed in Amazon Config Store, or ACS, and has its own workflow. But Feature Hub had no page where a client could answer a feature's questions. About 28 features were planned."

### Task (about 25 seconds)

"I owned that page, the Feature Configuration page. I wrote the design, got it reviewed in July 2026, and built the backend and the frontend.

The goals: a new feature should need only config, not new UI code. A client who already submitted must keep the form they answered. And the form version must match the workflow version."

### Action (about 2 minutes)

"I did three main things.

**First, the config source.** I reused GetPageComponents, the API the LA form already used. So LA and Feature Hub share one format and one renderer. I added a new data provider for feature forms. It reads the form from a new ACS table, FeatureBrdConfig. Each ACS record has the same shape as our UI component, so the mapping code is small. The page id is the feature id. The provider lists every feature id it finds in ACS, so routing a new feature needs no code change. ACS also gives us a copy of the config inside our service, refreshed every minute. So a read never leaves memory.

**Second, versioning.** I first proposed a content hash plus a new DynamoDB table to keep old forms. In review, Phyllis, a senior engineer, asked what the trade-off was between two ACS tables and ACS plus DynamoDB. I compared them and moved to two ACS tables. One says which version is current. The other keeps every version as its own record. To change a form, you add a new version, then move the pointer. Old versions stay. My teammate Sai had just added a slot for the form version in the workflow record. I connected it to ACS, so a feature launch records its form version when the workflow starts. Edits copy the launch to a draft and re-run the workflow.

**Third, the page.** Kyle was building a shared form engine at the same time, and I built on it. My page loads the form, draws it, and saves answers. After the client confirms, the form is locked. Edit copies it to a draft. I also added rules the engine was missing, like config default values and 'tick at least one box'."

### Result (about 40 seconds)

"Sixteen features, in 21 configs, are set up in beta ACS. One page draws all of them, with no per-feature UI code. In the last 90 days, beta served about 7,500 feature form loads across 13 features. The server time is about 7 milliseconds at the median and 35 at p90, because the config read is in memory. Testers created about 540 feature launches across 15 features.

Feature Hub is not in prod yet. It goes behind a weblab. And we have one form version so far, so reading old versions is still on my list."

### Lessons learned (about 40 seconds)

1. "**A version is a contract with the workflow.** Lock the form version and the workflow version together, and design the read path and write path at the same time. I stored the version, but a later clean-up of mine removed it from the page's request. A test with two live versions would have caught that."
2. "**Config-driven still needs code for new building blocks.** When a feature needed 'tick at least one box', I had to add a rule to the shared engine. Plan for that."
3. "**Know your config store's limits.** Every lookup key multiplies what ACS pre-builds. We sent a real country, and ACS pre-built each record about 251 times. Send only the keys you really use."
4. "**Show a clear error, not an old copy.** We dropped the static fallback form. A stale copy could hide bad config and break the link between a BRD and its workflow."
5. "**Check every new dependency in every region before prod.** My ORCA pinning CR called a gateway that wasn't in IAD yet, and prod launch starts failed."


---

## 4. How it works, end to end (your "walk me through it" answer)

### 4.1 The picture

```
Feature owner gives the form details -> I write the records
   | in the ACS web editor (approved CR required; devo -> prod)
   v
ACS FeatureRegistryConfig  (feature_id, product_type, country=ANY)
   feature_brd_version: "1.0"            <- version pointer
   feature_workflow_name: "FreeTrialWebSubscription"
ACS FeatureBrdConfig       (feature_id, product_type, country=ANY, brd_version)
   brd_config: [FeatureConfig ...]       <- the form
   |
   | ACS offline client: snapshot bundled in the JAR (PROD or DEVO) + S3 Dynamic Refresher every 60 s
   v
LADMS Lambda (Java 17, Coral, API Gateway, Digital Central console authorizer)
   GetPageComponentsConsoleActivity -> GetPageComponentsHandler
     1. load launch record (ClientLaunchInput, DynamoDB) -> productType
     2. DataProviderFactory.getPageProvider(pageId)   (map built at startup from Dagger @IntoSet providers)
        - brd-inputs            -> FeatureRegistryDataProvider (JSON in JAR + compliance fields; LA BRD)
        - free_trial, ...       -> FeatureAdoptionConfigDataProvider (ACS; Feature Hub)   <- yours
        - selective-system-page -> SelectiveSystemDataProvider
        - payment pages         -> Payments / PaymentMethods providers
     3. AcsFeatureBrdConfigSource.getComponents(featureId, productType, "ANY", brdVersion)
        -> ACS getBrdConfig -> FeatureConfig list -> toUIComponent (1:1, recursive) -> List<UIComponent>   <- yours
   returns { components: UIComponent[], metadata: { featureVersion: "default", pageId } }
   |
   v
Feature Hub website (DigitalCentralFeatureHubWebsite, React + Meridian)
   ComponentConfigProvider (Core Facades) -> useGetPageComponents
       React Query, key [brdVersion, coId, coVersion, pageId], 10-min stale time, sessionStorage
   form provider -> react-hook-form, seeded: blank -> config defaults -> saved answers (GetLaunchInput)
   FeatureConfigurationStep -> buildDynamicForm(config)        (Core Components 2.0, Kyle)
       fromUIComponent: rules, visibility, nonStandard, defaults
       -> BrdStepForm -> DynamicForm -> switch on input type
       -> Meridian controls (radio, checkbox, toggle, select, text, group, collection)
   Save    -> buildStepClientInputs -> UpdateLaunchInput (hidden fields saved as "marked for delete")
   Review  -> WizardReview (read-only table)
   Edit    -> CloneLaunchInput(operationType=FEATURE_ADOPTION_EDIT) -> draft version
   Confirm -> SubmitLaunchInput(taskId=BrdIntake, SUCCESS [, editRequest])
   |
   v
SNS ClientInputUpdate -> ORCA: BrdIntake SUCCESS -> downstream tasks (SIM tickets, approvals, plugins)
WorkflowExecutionDetails.workflowExecutionMetadata = { orcaWorkflowContext, brdVersion }   (written at start)
```

### 4.2 What an ACS record looks like (prod `free_trial`, Web Subscription, shortened)

```
[{ component_type: "group", section: "freeTrial", header: "Free Trial", children: [
   { component_type: "radio", launch_input: "freeTrial", option_layout: "horizontal",
     input_options: [ {value: "yes", label: "Yes"}, {value: "no", label: "No"} ] },
   { component_type: "radio", launch_input: "buc#freeTrialDays",
     dependent_on: [ {key: "freeTrial", value: "yes"} ],
     input_options: [ 7, 14, "30 days (Most Common)", "other" ],
     children: [ { component_type: "text", launch_input: "buc#freeTrialDaysOther",
                   dependent_on: [ {key: "buc#freeTrialDays", value: "other"} ] } ] } ] }]
```

How to say it: "It's a tree. A group holds a yes/no radio. If the answer is yes, a second radio appears with 7, 14 or 30 days. If they pick 'other', a text box appears. `launch_input` is the key the answer is saved under. The whole response is about 1.2 KB."

### 4.3 One request, step by step

1. The client opens Feature Details. The page calls GetFeatureDetail. It returns the feature's text, its configurations and `featureBrdVersion` from ACS.
2. The client clicks Continue. The page calls CreateLaunchInput with `operationType = FEATURE_ADOPTION` and the `featureId`. LADMS reads `feature_workflow_name` from ACS and starts that ORCA workflow. ORCA waits at BrdIntake. At start, the workflow record gets the form version from ACS.
3. The dashboard opens. The config provider calls GetPageComponents with `pageId = featureId`. If the same key is fresh in sessionStorage (10 minutes), there is no network call.
4. LADMS loads the launch record to get the product type, picks the provider by page id, reads ACS in memory, maps each `FeatureConfig` to a `UIComponent`, and returns the list.
5. The page builds the form. It fills blanks, then config defaults, then the client's saved answers. It shows only visible fields and validates them.
6. Save calls UpdateLaunchInput. Answers are saved under their `launchInput` keys. Fields that are now hidden are saved as "marked for delete", so old answers don't stay.
7. Confirm calls SubmitLaunchInput for BrdIntake with SUCCESS. LADMS validates, saves, and publishes to the ClientInputUpdate SNS topic. ORCA marks BrdIntake done and starts the next tasks.
8. Later, the client clicks Edit. The page clones the launch to a draft version. They change answers and confirm with `editRequest = true`. That starts a new workflow run on the pinned graph. The old run stays readable.

### 4.4 Two BRD flavours, one renderer

| | LA BRD (new business launch) | Feature Hub BRD (one feature) |
|---|---|---|
| pageId | `brd-inputs` | the feature id, like `free_trial` |
| Backend config | JSON in the LADMS JAR (`brd-inputs-config.json` + per-product `-overrides.json`) plus compliance fields from GetComplianceDefinition | ACS `FeatureBrdConfig` |
| Change a field | Code change + deploy | ACS record change, no deploy |
| Layout | One wizard step per section | One step, all sections |
| Server time in beta (30 days) | 1,334 ms p50 / 2,640 ms p90 | 7 ms p50 / 35 ms p90 |
| Built by | Daniel Saw, Hankai Xing, Kyle Short | You (plus shared pieces, section 0) |

### 4.5 From the JSON to the screen, part by part

Use this when they ask "walk me through the rendering". Say the short version first. Go part by part only if they want more. For the shared engine, say "we built it and reviewed it with the team". Say "I" only for the parts marked **(you)**.

**The short version (about 45 seconds)**

"GetPageComponents returns JSON: a list of UI components. Each one says which control to draw, which answer key it saves to, its options, its rules, and when to show it. In the browser, we fetch that list once and cache it for ten minutes. A shared form engine, which we built and reviewed as a team, turns each component into a form field. Then a switch picks the right control, like a radio or a toggle, and draws it with Meridian, our UI library. React Hook Form holds the answers. As the client answers, the show and hide rules run again, so follow-up questions appear. On Save, we walk the same JSON tree to build what we save. Hidden fields are saved as 'delete', so old answers don't stay. So one JSON list decides what the client sees, what we check, and what we save."

**The picture**

```
GetPageComponents JSON   { components: UIComponent[], metadata }
 |
 | 1. Fetch + cache   useGetPageComponents (React Query, sessionStorage, 10 min)
 | 2. Share           ComponentConfigProvider -> useComponentConfig()
 | 3. Translate       buildDynamicForm -> fromUIComponent (once per component, recursive)
 |                      componentId     -> control type
 |                      validationRules -> form rules
 |                      dependentOn     -> show/hide rule
 |                      props           -> default, hidden, tag
 |                      section         -> sections
 | 4. Fill values     blank -> config defaults -> saved answers (react-hook-form reset)
 | 5. Draw            FeatureConfigurationStep -> BrdStepForm -> DynamicForm
 |                      -> TransformGroupFormInputsToComponents (switch on type)
 |                      -> GroupInput / RadioInput / ToggleInput / checkbox / select / text / table
 |                      -> Meridian controls
 | 6. React           watch() -> shouldRender again -> follow-up fields show or hide
 | 7. Check           form.trigger(): required, length, pattern, validators, requiredGroup
 | 8. Save            buildStepClientInputs (walks the same tree) -> UpdateLaunchInput
 | 9. Review          WizardReview: a read-only table from the same components
 v
Screen
```

**What the browser gets** (`free_trial`, shortened)

```
{
  "components": [
    {
      "componentId": "group",
      "section": "freeTrial",
      "header": "Free Trial",
      "children": [
        {
          "componentId": "radio",
          "launchInput": "freeTrial",
          "optionLayout": "horizontal",
          "inputOptions": [
            { "name": "freeTrial", "value": "yes", "label": "Yes" },
            { "name": "freeTrial", "value": "no",  "label": "No" }
          ]
        },
        {
          "componentId": "radio",
          "launchInput": "buc#freeTrialDays",
          "dependentOn": { "freeTrial": "yes" },
          "inputOptions": [ ...7, 14, "30 days (Most Common)", "other"... ],
          "children": [
            {
              "componentId": "text",
              "launchInput": "buc#freeTrialDaysOther",
              "dependentOn": { "buc#freeTrialDays": "other" }
            }
          ]
        }
      ]
    }
  ],
  "metadata": { "featureVersion": "default", "pageId": "free_trial" }
}
```

On screen this is one box titled "Free Trial" with a Yes/No radio. Pick Yes, and the days question appears. Pick "other", and a text box appears.

#### Part 0. Before the JSON: how the backend builds it (you)

What happens: ACS stores each field in snake_case, like `component_type` and `launch_input`. `dependent_on` and `props` are lists of key/value pairs. My mapping, `AcsFeatureBrdConfigSource.toUIComponent`, copies each field one to one into the Smithy `UIComponent`. `component_type` becomes `componentId`. Children are mapped the same way, so the tree stays a tree. The key/value lists become maps. Every `props` value stays a string, so a toggle's default arrives as `"true"`, not `true`. The browser fixes that in part 4.

Say: "On the backend, my provider reads the ACS record and maps each field one to one into our API model. Children are mapped recursively, so the tree stays a tree. That goes out as JSON."

#### Part 1. Fetch and cache

What happens: the facade function `getPageComponents` (Core Facades) calls `GET get-page-components` with `client-onboarding-id`, `client-onboarding-version`, `page-id` and `brd-version`. The hook `useGetPageComponents` wraps it in React Query. The cache key is `["la.getPageComponents", brdVersion, coId, coVersion, pageId]`. The data stays fresh for 10 minutes and is kept in sessionStorage, so a reload in the same tab makes no new call. In Feature Hub, `pageId` is the feature id, like `free_trial`, and `brdVersion` defaults to "1.0".

Say: "We fetch the list once with React Query and keep it in sessionStorage for ten minutes. The cache key has the form version, the launch id and version, and the page id. So two features or two versions never share a cache entry."

#### Part 2. Share it with every step

What happens: `ComponentConfigProvider` puts the result in React context. Any step calls `useComponentConfig()` and gets `config` (the list), `loading`, `error`, `defaultValues`, `componentMap` and `configVersion` (from `metadata.featureVersion`). The form step, the review step and the confirm page all read the same copy, from one network call.

Say: "A provider puts the list in React context, so every step of the page reads the same copy."

#### Part 3. Translate: JSON to form fields

What happens: `buildDynamicForm(components)` in Core Components 2.0 (`react-hook-form/dynamic-form`) does three things:

1. `fromUIComponents` calls `fromUIComponent` on each component, then groups the results by `section`.
2. `attachRequiredGroups` adds the "tick at least one box" rule **(you)**.
3. `seedDefaults` builds a starting value for every field. A toggle or checkbox starts as `false`, a table as `[]`, and anything else as `""`, unless the config gives a `defaultValue` **(you)**.

What `fromUIComponent` does with each JSON field:

| JSON field | Becomes |
|---|---|
| `componentId` | The control type, from `COMPONENT_ID_TO_INPUT_TYPE` (16 ids, like `radio`, `toggle`, `select`, `group`, `collection`). An unknown id returns nothing, and the field is dropped. |
| `launchInput` | The field's name in the form, and the key its answer is saved under |
| `header`, `label`, `description` | The text on screen. `description` can hold markdown. |
| `inputOptions` | The choices. An option marked `nonStandard` gets a "Non-standard" tag. |
| `optionLayout` | Radios side by side, or stacked |
| `validationRules` | React Hook Form rules, through `buildFieldRules`: required, min and max length, min and max, a pattern, and named validators |
| `dependentOn` / `visibleWhen` | One show/hide rule, through `resolveVisibility` |
| `children` | Nested fields, translated the same way and drawn inside the parent's box |
| `props.defaultValue` | The starting value **(you)** |
| `props.hideFromForm` | Kept in the form and saved, but never drawn |
| `props.tag`, `rows`, `constraintText`, `disclaimer` | Small extras: a tag, textarea height, hint text, a note |
| `isDisabled` | A read-only control |
| `collection` | A table of rows the client can add to |

Two details worth knowing:

- A group with no `launchInput` gets a made-up key, `group::<header>`, so React keys don't clash between groups.
- A radio's "other" text box comes from its child. The engine turns the child's `dependentOn` into "show this box only while 'other' is picked", and draws it next to the options.

Say: "The engine turns each JSON component into a form field. The component id picks the control. The rules become React Hook Form rules. The show/hide condition becomes one visibility rule. Children are translated the same way. We built this engine as a shared piece and reviewed it with the team. I added config defaults and the 'tick at least one box' rule to it."

#### Part 4. Fill in the values

What happens: React Hook Form holds the answers. We fill it in three layers, each on top of the last:

1. Blank: empty row lists for tables (`buildFormSeed`).
2. Config defaults: `props.defaultValue` (`hydrateFormValues`).
3. The client's saved answers from `GetLaunchInput`. These win.

Saved answers come back as strings. `hydrateFormValues` turns `"true"` and `"false"` into real booleans for toggles and checkboxes, and parses table rows. Then `methods.reset(...)` loads it all. This runs again only when the saved data really changes, because it's keyed on `JSON.stringify(data)`.

Say: "We fill the form in three layers: blank, then config defaults, then the client's saved answers. Saved answers win. Values come back as strings, so we turn 'true' into a real boolean for toggles."

#### Part 5. Draw

What happens:

- `FeatureConfigurationStep` **(you)** reads the list and calls `buildDynamicForm` inside `useMemo`, so it builds once per config. It shows a loader, an error, or the form, plus a "Save and continue" button.
- It draws one `BrdStepForm` per section. `BrdStepForm` wraps `DynamicForm`.
- `DynamicForm` reads the form from context (`useFormContext`) and loops over the fields.
- `TransformGroupFormInputsToComponents` is the switch. First it skips a field if `isHidden` is set or `shouldRender` says no. Then it picks the control by type: `GroupInput`, `RadioInput`, `ToggleInput`, `GroupCheckboxInput`, `GroupSelectInput`, `GroupTextInput`, `TextareaInput`, `CollectionInput`, plus a few special ones like payment methods.
- Each control wraps a Meridian component (`BasicFormComponent`, `CheckboxWithFormHook`, `SearchableSelectWithFormHook`, `InputWithFormHook`) and connects it to React Hook Form by its `launchInput` name.
- A group draws a box with its header, then sends each child back through the same switch. That's how nesting works at any depth.

Say: "My step builds the form once with useMemo and draws one block per section. Inside, a switch looks at each field's type and picks a control. A group draws a box and sends its children back through the same switch, so any depth works."

#### Part 6. React to answers

What happens: `shouldRender` reads the fields a rule depends on with `watch()`. When those values change, the field shows or hides.

- `dependentOn`: every key must equal its value. An unanswered field counts as `false`.
- `visibleWhen`: AND/OR conditions, with operators like equals, not equals and in. (Feature Hub configs use `dependentOn` today; see Q76.)
- Toggle: its children show only while it's on. When it's turned off, it sets the children's values aside and clears them, so a hidden answer isn't saved. When it's turned back on, it puts them back.

Say: "Show and hide are live. Each field watches the fields its rule uses. Pick Yes, and the days question appears. Turn a toggle off, and its child answers are cleared, but kept aside in case the client turns it back on."

#### Part 7. Check

What happens: "Save and continue" calls `form.trigger()`. That runs every rule: required, lengths, pattern, named validators and `requiredGroup`. Hidden fields aren't drawn, so they aren't checked. Errors show under each field. A `requiredGroup` error shows once, under the last box in the group.

Say: "Before saving, we run all the rules at once. Only the fields the client can see are checked."

#### Part 8. Save

What happens: `buildStepClientInputs(config, values)` walks the same JSON tree again, with the current answers.

- A visible field is saved under its `launchInput` key. Toggles and checkboxes become `"true"` or `"false"`. Other fields become strings.
- A field hidden by its own rule, or by a parent, is saved as `MARKED_FOR_DELETE`, so an old answer doesn't stay.

Then `UpdateLaunchInput` saves it. The page also updates its cached `GetLaunchInput` copy, so a reload shows the new answers. Then it moves on to Select Systems.

Say: "Save walks the same tree. Visible answers are saved under their keys. Hidden ones are marked for delete. The JSON that drew the page also decides what we save, so the two can't drift apart."

#### Part 9. Review, lock and confirm

What happens: the review step draws the same components as a read-only table (`WizardReview`). After the client confirms, the form is locked **(you)**. Edit copies the launch to a draft version **(you, frontend)**. Confirm calls `SubmitLaunchInput` for `BrdIntake`.

Say: "Review uses the same list, read-only. After confirm, the form is locked, and Edit makes a draft copy."

#### When something goes wrong

| Case | What the client sees |
|---|---|
| Still loading | A spinner (Meridian `Loader`) |
| API error | "We couldn't load this configuration. Please refresh and try again." |
| Empty list | "Unable to load the feature configuration..." and a console warning |
| Unknown `componentId` | The field is skipped, with no error. This is a known gap (6.3). |
| Save fails | A warning toast. The answers stay on the page. |

#### Follow-up questions on rendering

**R1. Why React Hook Form?**
"We already used it in LA and in our shared controls, so the engine plugs into the same controls. It has rules like required and pattern built in. And `watch` gives us live show and hide."

**R2. Why translate the JSON first, instead of drawing it directly?**
"The JSON is the API's shape. The form field is the shape our controls need. One translation step keeps the controls simple. It also lets a static list and the API list share the same controls."

**R3. How do you add a new control type?**
"Three places in the engine: map the id in `COMPONENT_ID_TO_INPUT_TYPE`, add a case and a control to the switch, and make sure save converts its value. If the control comes from ACS, the ACS schema and my backend mapping need it too."

**R4. Why check visibility twice, when drawing and when saving?**
"Drawing decides what the client sees. Saving decides what to delete. Both read the same rule from the JSON, so they agree."

**R5. How do you keep it fast?**
"We build the form once per config with `useMemo`. The list is cached for ten minutes. The response is about 1.2 KB, and the server takes about 7 ms at the median in beta."

**R6. How is it tested?**
"Each part has unit tests in the engine: `from-ui-component.test.ts`, `build-dynamic-form.test.ts`, `build-field-rules.test.ts`, `hydrate-form-values.test.ts` and `dynamic-form.test.tsx`. My Feature Configuration step has its own tests, 296 lines in the first CR."

---

## 5. Question bank with spoken answers

Answers are short on purpose. Say the first two sentences, then stop and let them dig.

### 5.1 Architecture and design

**Q1. Why server-driven UI? Why not a React page per feature?**
"About 28 features were planned, and more later. A page per feature means 28 pages to build, test and deploy. Most use the same few controls: radio, checkbox, toggle, text. So the backend sends a list of components, and one page draws any of them. A form change becomes a config change, not a deploy."

**Q2. Why reuse GetPageComponents instead of a new API?**
"The LA BRD already used it, and the frontend already had a renderer for its shape. Reusing it gave one wire format and one form engine for LA and Feature Hub. I added a new provider behind it and an optional version parameter. It's optional, so old callers didn't change."

**Q3. How does the API know which provider to use?**
"Each provider registers itself into a set. At startup, a factory builds a map from page id to provider. Duplicate page ids fail at startup, so a clash can't reach users. My provider registers every feature id it finds in the ACS snapshot. One caveat: that list is built once per Lambda container. So a brand-new feature routes once new containers start, after a deploy or cold start. Form content changes show up within a minute."

**Q4. Why ACS and not DynamoDB?**
"Rushikesh chose ACS for the feature registry, and I used it for the form too. The data is small and changes rarely. ACS gives us a web editor, devo-to-prod promotion, and CR approval, which is on for our configs. Its offline client reads a snapshot in memory, so reads take milliseconds and don't depend on the network. Rainy pushed back: ACS has no indexes, and listing is a scan. At tens of records, that's fine."

**Q5. Walk me through the data model of one form field.**
"Each field is a `FeatureConfig` in ACS. It has a component type, label, description, a `launch_input` key, options, validation rules, `dependent_on` conditions, props like a default value, and children. I made it the same shape as our `UIComponent` on purpose, so the mapping is a one-to-one copy with recursion for children. Siyi later added the props mapping, which is how defaults reach the page."

**Q6. Why one page id per feature instead of one big BRD page?**
"Three reasons in my design. You fetch only the form you need. Each feature can have its own owner. And one big config would grow too large. In review, Rushikesh added that each feature, product type and country could need a different form. So the lookup key is all of those, not just the feature."

**Q7. Where does the logic live, frontend or backend?**
"The backend decides what fields exist and which workflow runs. The frontend decides how to draw them and checks validation. The backend checks required inputs again on submit."

**Q8. How does the BRD connect to the workflow?**
"Every feature workflow starts with a BrdIntake node. It's a blocking task with a 14-day SLA, and every other task depends on it. When the client confirms, LADMS publishes an event to an SNS topic. ORCA marks BrdIntake done, and the next tasks start."

**Q9. What design patterns did you use?**
"Server-driven UI. An adapter step that turns wire data into typed form inputs. A switch that picks the control for each input type. And recursive composition, so a group can hold groups. There's also a component factory with collision checks for extensions, but the BRD path uses the switch."

**Q10. Draw the system.**
Draw 4.1: ACS (two tables) → snapshot inside the LADMS Lambda → GetPageComponents → provider by page id → Feature Hub page (config provider, form, renderer) → Save / Submit → DynamoDB + SNS → ORCA BrdIntake.

### 5.2 Frontend rendering

**Q11. How does a `UIComponent` become a React component?**
"Kyle's shared engine does it. For each item it maps the wire type, like 'radio', to an input type, builds validation rules, and works out visibility. Then the form walks the list, and a switch picks the Meridian control for each type. One gap: an unknown type is dropped with no error. If someone mistypes a type in ACS, that field just disappears. The backend still checks required inputs on submit, but I'd add a check that rejects unknown types."

**Q12. How do conditional fields work?**
"Two ways. The old way is `dependentOn`: show this field when another field equals a value. The newer way is `visibleWhen`, a small AND/OR tree with operators like equals or greater than. Kyle added it in August. Feature Hub forms from ACS use `dependentOn` today, because my ACS mapping doesn't copy `visibleWhen` yet."

**Q13. What happens to answers in a field that gets hidden?**
"On save, they're sent as a 'marked for delete' value. So if a client picks 14 trial days, then switches free trial off, '14 days' doesn't stay in the record."

**Q14. How do you pre-fill a form the client already started?**
"It fills in three layers: blank values, then config defaults, then saved answers from GetLaunchInput. Siyi built that seeding in the page. I made the shared engine honor config defaults, and I fixed re-seeding so a first visit keeps what the user already typed. The design said the backend would overlay saved answers. That's still a TODO in the backend, so the client does it."

**Q15. How does validation work?**
"Rules come from the config: required, min and max length, min and max value, and a regex. There are also named custom validators. Save is blocked if anything is invalid, and the first error gets focus. In October I added `requiredGroup`: at least one box in a group must be ticked. The backend checks required inputs again on submit."

**Q16. Which UI stack?**
"Meridian, Amazon's design system. react-hook-form for form state. React Query for data."

**Q17. How do you cache the page config?**
"React Query with sessionStorage. The key is form version, launch id, launch version and page id. It stays fresh for 10 minutes, so moving between steps doesn't refetch. The version is in the key, so two versions never share a cache entry."

**Q18. Errors and loading?**
"A loader while fetching. If the call fails, an alert says we couldn't load the configuration. An empty config shows a clear message and logs a warning. There's no static fallback form. That was a review decision."

**Q19. How is the read-only review built?**
"It uses the same components. The review step passes them to a shared review table. Labels come from the config, answers from the saved launch. So review can't drift from the form. Rainy built the review step; Siyi wired the rendering."

**Q20. How did you test the frontend?**
"Jest and React Testing Library. My tests cover rendering from config, Save, the lock after submit, the draft edit, and the confirm and edit gates. The edit and confirm gate alone has a 289-line test. The versioned-fetch CR ran 380 tests in 41 suites."

### 5.3 Backend, ACS and GetPageComponents

**Q21. Walk me through GetPageComponents in the backend.**
"The handler loads the launch record from DynamoDB to get the product type. It asks the factory for the provider by page id. My provider builds an ACS key: feature id, product type, country 'ANY', and form version. It reads the form from the in-memory ACS client, maps it to UI components, and returns them."

**Q22. How do ACS reads stay fast and fresh?**
"The ACS offline client ships a JSON snapshot inside our JAR, so reads are in memory. A refresher checks S3 for a new snapshot every 60 seconds and falls back to the bundled one if it can't. In beta, my feature form loads take about 7 ms p50 and 35 ms p90 on the server. In beta, the LA BRD on the same API takes about 1.3 seconds, because it also calls a compliance API."

**Q23. What are the ACS lookup keys?**
"For FeatureBrdConfig: feature id, product type, country and form version. For FeatureRegistryConfig: feature id, product type and country. All our records are stored under country 'ANY'."

**Q24. Tell me about the 'ANY' country change.** (canonical version; elsewhere keep it to one line)
"The ACS team flagged that our FeatureBrdConfig query space was over their 100,000 limit. The offline client only answers lookups that are pre-built. The query space came from my own July design: country-level lookups that fall back to ANY. So ACS pre-built every record for about 251 countries, even though every record was stored under 'ANY'. On November 2, I changed LADMS to always send ANY. The same afternoon I pinned both devo query spaces to ANY and resolved the ticket. I missed one caller: the shared Commons reader still sent a real country, so after the pin those lookups would miss. I fixed it the next day. Prod comes next, when we sync devo to prod. With ANY, the space is about 251 times smaller, with the same results."

**Q25. Why code first, then the query space?**
"If we pinned the query space first, lookups with a real country would miss and pages would fail. Code first is safe because ANY was already a valid key. I shipped the LADMS change and the devo pins the same afternoon. I missed the Commons reader and fixed it the next day. Lesson: search every caller of a lookup before you change its keys, and wait for the deploy before the pin."

**Q26. What happens on an error?**
"Any exception becomes a DependencyFailureException with the page id in it. An empty ACS result throws too, so a missing config fails loud instead of drawing an empty form. One weakness: an unknown page id is also a dependency failure. It should be an invalid-input error, so it doesn't look like our outage."

**Q27. Which metrics and alarms exist?**
"Coral emits time, fault and error metrics per operation. In prod, the console GetPageComponents route alarms on p50 latency, 1.5 seconds warning and 2 seconds critical, and on fault, failure and error rates. Those alarms haven't fired since August. GetFeatures and GetFeatureDetail have no alarms yet. And the metrics can't be split by page id, so before prod I'd add a per-page metric."

**Q28. How does a feature launch pick its workflow?**
"CreateLaunchInput needs a feature id. LADMS reads `feature_workflow_name` from ACS, for example `FreeTrialWebSubscription`. If it's missing, it's an invalid-input error. So workflow routing is data-driven too."

**Q29. Tell me about a bug you shipped.**
"In July my provider read the marketplace id, like `ATVPDKIKX0DER`, as the country code. ACS lookups missed. I fixed it in September in both the page lookup and the workflow lookup, by using the launch's country. Later we moved to ANY anyway. Lesson: test with real launch data, not only hand-made inputs."

**Q30. How big are the configs?**
"Small. The biggest in devo is about 13,000 characters with 15 inputs, for À la carte Borrow. Free Trial is about 1,400 characters with 3 inputs."

### 5.4 Versioning and edits

**Q31. Why version at all?**
"A client answers a form, and the workflow tasks are built from those answers. If an owner later changes the form, a client who already submitted must still see what they answered, and their workflow must match. Without a version, one config change could break every in-flight launch."

**Q32. How does versioning work?**
"Two ACS tables. The registry holds a pointer, `feature_brd_version`. The config table keeps every version as its own record. To change a form, you add a new version record, then move the pointer. At workflow start, LADMS reads the pointer and records the version in the workflow record. I wired that ACS read. The slot in the record, and carrying it forward on edit, came from Sai's approved-version work."

**Q33. Why not a hash, like the LA design?**
"A hash is cheap and changes on its own. But you can't read it, and it doesn't say what changed. Aaron asked for something human-readable. With an explicit version, the owner decides when a change is a new version. The pointer lets us add a version without moving anyone until we're ready."

**Q34. You first proposed a DynamoDB snapshot table. Why drop it?**
"The idea was to store each submitted form by its hash so old launches could read it. Phyllis asked about the trade-off of two ACS tables versus ACS plus DynamoDB. Keeping every version in ACS gave one source of truth, no extra read, and no new table. The cost: old versions must never be edited or deleted in ACS."

**Q35. When is the version locked?**
"At workflow start, when the client clicks Continue on Feature Details and CreateLaunchInput starts the ORCA run. That's when the workflow graph is fixed too, so they're locked together. My early design said 'at submit'. I changed it in the final design."

**Q36. How do edits work?**
"Before submit, Edit just goes back to the form. After submit, the form is locked. Edit clones the launch record to a draft with operation type FEATURE_ADOPTION_EDIT. The client changes answers and confirms with an edit flag. That activates the draft and starts a new ORCA run. The old run stays readable. I built the frontend edit flow, the lock and the gates. Deepika built the backend clone."

**Q37. Why re-run the whole workflow on edit?**
"It's the pattern LA already used, so it was known and tested. The cost is that every task re-runs, even for one changed answer. Tahsin asked us to tell feature owners that. Partial re-runs need a dynamic orchestrator, which is future work."

**Q38. What is ORCA context pinning?**
"ORCA can run many versions of a workflow definition. In June I pinned each run with a context: start created one, and edit reused it. So an edit replays the same graph, even if a new graph was deployed since. In August Sai replaced the start side with an approved-version registry, where the version number is the context. The edit side still reuses the old run's context and falls back to 'live'."

**Q39. Is old-version rendering working today?**
"Not end to end. The workflow record stores the version, and the API accepts it. I first passed the version through the URL. Then, eight days later, I cut the URL params to match LA, and that removed it. So the page asks for the default '1.0'. It's harmless with one version. The right fix is to read the version stored on the launch, not the URL, and add a test with two live versions."

**Q40. How do you detect a breaking config change?**
"We don't, automatically. Both designs left deep diffing out of scope. The rule is process: a change that would break a submitted form must be a new version. Next I'd add a check in the ACS change flow that compares old and new trees."

### 5.5 Reliability, performance, scale

**Q41. What was the latency target and did you meet it?**
"The target was under 1.5 seconds on a cache miss. On the server, yes. My feature form loads in beta are about 7 ms p50 and 35 ms p90 over the last 30 days. The same API serving the LA BRD in prod is about 640 ms p50 and 840 to 920 ms p90, and most of that is a compliance call the LA BRD adds. I don't have browser-side numbers. There's no real-user monitoring on these pages, so I can't claim the full page time."

**Q42. How do you know the compliance call is the slow part?**
"Two ways. First, the dates. Until December 26, 2025, GetPageComponents had a p50 of about 9 ms. From December 27 it was 400 to 800 ms. On the same days the compliance activity went from 2 to 69 calls a day to about 500, about one per page load four days in a row, with p50 near 580 ms. Second, in beta, feature pages that skip that call are 7 ms, and the LA BRD is 1.3 seconds." **(Say "I checked the metrics" only if you can re-run them; see section 7.)**

**Q43. Someone wanted server-side rendering. What happened?**
"Kyle suggested Next.js SSR in the LA design review, to avoid the extra API call. Nitish said the cost wasn't worth it if client rendering stayed around 1 to 1.5 seconds. The thread ended with 'let's do the analysis'. In practice we stayed client-rendered with caching. The server is not the bottleneck, but I have no browser numbers, so I can't close that question."

**Q44. What if ACS is down?**
"Reads don't call ACS at request time. They read the in-memory snapshot. If the S3 refresh fails, the client keeps the last or the bundled snapshot. So an ACS outage stops new config changes, but forms still load."

**Q45. What if an owner publishes a bad config?**
"Config goes to devo first and is tested in beta before prod. Every ACS change also needs an approved CR. If it still breaks, the lookup fails loud. In beta that happened 175 times in 90 days, about 2% of feature form loads, in five bursts. Each was a config gap, like a country or product type with no record. Those gaps are part of why we moved to ANY. None since October 23. To recover, revert the record or set the feature inactive. For a code bug, roll back the Lambda alias. As a last resort, the weblab hides feature launches."

**Q46. Why no static fallback form?**
"My first draft had one. Aaron asked if keeping ACS plus a static copy loses the point of ACS, and Tahsin suggested relying on ACS caching. I defended it at first. Then Phyllis said each BRD maps to a workflow run, so a static copy would drift, and we should fail loud. I agreed and dropped it, and kept a soft-landing error screen."

**Q47. How would this scale to 500 features?**
"Traffic isn't the limit, because reads are in memory. Three things are. ACS record count and query space, which we hit once already. Snapshot size, because it loads into every Lambda and affects cold start. And the page-id list, which is fixed per container. I'd keep keys minimal, add a per-page metric, and page the feature list on the server."

**Q48. Two people editing at once?**
"Submit checks the launch version. If someone else changed it, it fails with a version mismatch. The page shows 'Configuration was updated elsewhere, please review again' and clears its cache. Rainy built that check in the confirm hook. I show the message on my standalone review page."

### 5.6 Testing, deployment, operations

**Q49. How is it deployed?**
"LADMS goes beta, gamma, prod, with Hydra integration tests in beta and bake time. Feature Hub's pipeline has a beta stage only today. ACS configs move devo to prod through ACS. The ACS snapshot packages are updated by ACS automation."

**Q50. How did you test the backend?**
"Unit tests for the provider and the ACS source. In the CR, I checked the free_trial page by hand: the group, the yes/no radio, the nested days radio and the 'other' text box. I also checked that LA's `brd-inputs` callers didn't change. At the ANY change, LADMS had 948 tests and Commons 1,052."

**Q51. How did you test locally?**
"I ran LADMS with SAM local on my Mac against beta ACS, and called get-feature-detail, get-page-components and create-launch-input. That's how I confirmed the ANY change returned the same results."

**Q52. Was it behind a weblab?**
"The backend provider wasn't. Routing is data-driven: no config, no page. Feature launches only show up in the business launches list when the `DIGITAL_CENTRAL_FEATURE_HUB` weblab is on. I added that gate. The LA BRD rollout in 2025 had its own weblab."

### 5.7 Data

**Q53. What kind of data is in a BRD?**
"Business choices for a feature. For Free Trial: do you want one, and how many days. For Pause and Resume: pause types and minimum lengths. They're saved as key-value strings in the launch record. It's internal business configuration for Amazon teams, not customer data."

**Q54. Where is it stored?**
"In the ClientLaunchInput DynamoDB table, keyed by client onboarding id plus version. Answers are in a map keyed by `launchInput` names, like `freeTrial`. The form version is in WorkflowExecutionDetails, in the workflow account."

**Q55. How much data and traffic?**
"Small. Configs are tens of records, each under about 13,000 characters. In beta, the last 90 days had about 7,500 feature form loads and about 540 feature launch creates, all test traffic. In prod, the shared API serves about 55,000 to 60,000 calls a month, mostly the LA BRD."

**Q56. Who can see and change it?**
"Users sign in with Midway, and console calls go through the Digital Central console authorizer. The requirement is that a business sees only its own launches. I'd want to show you the exact ownership check before I promise how it's enforced. ACS edits need ACS permissions."

### 5.8 Requirements and product

**Q57. Who are the users?**
"Two groups. Business teams, who fill the form to add a feature. And feature owners, who tell us what their form needs. I wrote the ACS records from their details. Our team owns the platform."

**Q58. What was out of scope?**
"Authoring tools for owners, workflows that change based on answers, deep diffing of versions, and partial re-runs on edit."

**Q59. How did requirements change?**
"We dropped the static fallback. Rushikesh asked for only radio and checkbox at first, with layout by option count: three or fewer across, more stacked. Standard versus non-standard became a feature-level flag. And versioning moved from a hash plus DynamoDB to two ACS tables."

**Q60. How do you know it's successful?**
"Feature Hub isn't in prod, so there's no adoption data yet. The leading signals I watch are configs onboarded, 8 to 21 in devo between September 21 and November 2, and beta usage: about 7,500 form loads across 13 features. After dial-up, the design's metrics are onboardings started, workflows started and time to adopt."

### 5.9 Deadlines and planning

**Q61. What was the deadline?**
"Post-launch feature adoption was a 2026 Big Rock and part of Digital Central's S-team goal. My design was reviewed July 9, 2026. The backend provider shipped late July, and the full Feature Hub flow on September 10 to 18. Our deadline is the end of November 2026."

**Q62. How did you estimate?**
"I split it into one-time and per-feature work. One-time frontend about 9 days, backend about 10. Per feature about 2 days to write the config and 1 day of tests. Each feature also needs its own workflow definition in ORCA and task definitions. That's separate from the form."

**Q63. What did you cut to ship?**
"Backend overlay of saved answers, deep diffing, auto-upgrade of in-progress forms, and the old-version read path. Each was safe to defer while there's one version."

### 5.10 Team and collaboration

**Q64. Who did you work with?**
"Rushikesh owned the feature adoption design and wired ACS into the feature APIs. Kyle built the shared form engine. Daniel and Hankai built the original LA dynamic BRD. Siyi built the feature API stubs, the ACS refresher, and much of the Feature Hub review and form seeding. Rainy built the review step and the confirm hook. Deepika built the clone for edits. Sai built the approved-version registry. Phyllis and others reviewed my design. Hesham was the PM."

**Q65. How did you work with Kyle's engine while it was being built?**
"In parallel. He moved the BRD onto one `UIComponent` path in early September. My page used it the next week. When I needed config defaults and the 'tick at least one box' rule, I added them to the engine myself, following his patterns, so LA got them too."

**Q65a. Tell me about working with another team.**
"The ACS team. They opened a ticket because our query space was over their limit. I traced it to my own lookup keys, changed our code, pinned the devo query spaces, and resolved the ticket the next day. One caller I missed, I fixed the day after."

**Q65b. How did you handle review feedback on your design?**
"My July review had a lot of comments. Some were clarity issues. For example, Aaron was confused about a second ACS table, so I wrote down why I had ruled it out. Some changed the design: Phyllis on versioning and on the fallback, Rushikesh on radio and checkbox only. I answered the threads in the doc and wrote the final two-table design as its own section. Some decisions, like dropping the fallback, stayed in the comments. Next time I'd update the body too."

**Q65c. How did you split work with teammates on the same page?**
"Feature Hub had several people in the same files. Rainy had the review step and confirm hook, Siyi the seeding and review rendering, and Kyle the engine. I kept my CRs small, one behavior each, so they were easy to review on a moving base. From September 10 to 18 that was about eight CRs." (**[CONFIRM]** whether there was a formal split or a tracker.)

**Q61a. How are you protecting the deadline?**
"Our deadline is the end of November 2026. To protect it, I kept the scope tight. I deferred the backend answer overlay, deep diffing, auto-upgrade and the old-version read path (Q63). Each is safe to defer while there's one version." (Only say you were "at risk" if that's true.)

### 5.11 Behavioral (short forms; 90-second stories are in 5.13)

**Q66. Tell me about a time you changed your mind after pushback.**
"The static fallback. My first draft served a static copy of the form if the API failed. When Aaron and Tahsin questioned it, I defended it twice. Then Phyllis pointed out that each BRD maps to a workflow run, so a static copy would drift, and we should fail loud. I agreed and dropped it, and kept a clear error screen. To be honest, it wasn't a long fight. The argument about the workflow link convinced me."

**Q67. A time you simplified a design after feedback?**
"Versioning. I proposed a content hash and a DynamoDB snapshot table. Phyllis asked about the trade-off of two stores. I compared them and moved to two ACS tables with a version pointer. No new table, and no extra read on every page load."

**Q68. Something you'd do differently?**
"Two things. I'd wire the version read path together with the write path, with a two-version test. My URL clean-up removed the version, and nothing caught it. And I'd check that every new dependency exists in every region. My ORCA pinning CR called a gateway that wasn't in IAD yet, and prod launches failed until Vaibhav switched it to the legacy client."

**Q69. Dive Deep example?**
"The ANY change. I read the ACS offline client and the query files to see why the space was so big. Real country codes multiplied every record about 251 times, but all our records were at ANY. Once I saw that, the fix was small and safe."

**Q70. Something outside your scope that you fixed?**
"The `requiredGroup` rule. A Feature Hub form needed 'tick at least one box'. The form engine is Kyle's. I added the rule to the shared Commons types and to the engine, with tests, so LA forms can use it too."

### 5.12 Curveballs

**Q71. Isn't this just a form builder? Why not JSON Schema and a library like react-jsonschema-form?**
"The form is the easy part. The hard parts are tying answers to a workflow, versioning them with it, and edits that re-run it. We also already had a wire format, a renderer and Meridian controls in LA. A schema library would still need our answer keys, save model and ORCA link, and LA would have had two renderers." (**[CONFIRM]** whether a library was ever discussed.)

**Q72. Biggest risk in the design today?**
"Published versions in ACS must never be edited in place, and nothing checks that. If someone edits version 1.0, submitted launches would quietly show the new form. I'd protect published versions."

**Q73. Two more months?**
"Wire the old-version read path with a two-version test. Add a breaking-change check to ACS edits. Add alarms and a per-page metric for the feature APIs. Add integration tests to the Feature Hub pipeline. Measure page load in the browser."


### 5.13 Harder follow-ups (from the bar-raiser review)

**Q74. The page-id list is built once per container. How does a new feature become routable?**
"The provider builds its page-id list from the ACS snapshot once per container, and the factory builds its map at startup. So a new feature routes once new containers start. The 60-second refresher updates form content, but not the list. I say 'no code change', not 'no restart'. A fix is a refresh-aware list."

**Q75. The pointer and the config are two ACS features with separate snapshots. What if the pointer moves to 2.0 before the 2.0 record arrives?**
"The lookup finds nothing and throws, so the page shows an error. The order is: add the record, then move the pointer. But the two snapshots refresh on their own. I'd wait until the new record is in the prod snapshot, and add a check that the pointer's version exists. We haven't tested it, since only 1.0 exists."

**Q76. Can an owner use `visibleWhen` or `collection` from ACS?**
"Not today. My ACS mapping doesn't copy `visibleWhen`, `nonStandard`, `collection` or `width`. To add one, I'd add it to the ACS schema and the mapping. Wire fields are optional, so old clients don't break."

**Q77. The frontend drops unknown types. Doesn't that break your 'fail loud' rule?**
"Yes, it's a real gap. A mistyped component type makes the field vanish with no error. If it's required, the backend's submit check limits the damage. I'd reject unknown types in the backend and log a client warning."

**Q78. Different forms for Web Subscription, Apple and Google?**
"Product type is part of the ACS key. The handler reads it from the launch record. For example, free_trial has separate records for Amazon, Apple and Google wallets."

**Q79. Double-click on Save or Confirm?**
"Save is a partial update, safe to repeat. Confirm sends the launch version, so a changed version fails with a mismatch. Creating a feature launch has a uniqueness key, so a duplicate fails." (**[CONFIRM]** whether two confirms on the same version could publish SNS twice.)

**Q80. Walk me through staleness across your caches.**
"The browser keeps the form 10 minutes, keyed by version, launch id, launch version and page id. The Lambda refreshes ACS every 60 seconds. The page-id list is fixed per container. A version mismatch clears the browser cache. So a form change shows up within about 11 minutes. Submitted launches are pinned, so that's fine."

**Q81. Two containers with different snapshots: a problem?**
"For up to a minute, two requests could see different content. For the same version, content shouldn't change, because published versions aren't edited. So the risk is only when someone breaks that rule."

**Q82. How would you know Feature Hub forms are failing in prod?**
"Today, the console route's fault and latency alarms. But they mix all page ids. In beta I used Logs Insights on the provider's log line to split by feature, and found 175 misses in 90 days. Before prod I'd turn that into a metric with alarms, and alarm the feature APIs."

**Q83. Cold start: the snapshot loads into every Lambda. How big can it get?**
"Small today: 21 records in devo, the biggest about 13,000 characters. At hundreds of features I'd watch snapshot size and cold-start time. I haven't measured cold start."

**Q84. What does it cost to run?**
"We didn't measure it on its own. Reads are in memory in a Lambda that already exists, so the compute cost is close to zero. The main cost is people: about 2 days per feature's config, plus 1 day of tests."

**Q85. The Feature Hub pipeline has no integration tests. How do you trust it?**
"Unit tests on the page and engine, unit tests in the backend, and Hydra tests in the LADMS beta stage. The Feature Hub pipeline only runs a static scan and has no prod stage. LA has Hydra tests for Edit BRD and Confirm BRD. Before prod I'd add the same for Feature Hub: render, save, confirm, edit."

**Q86. How do you test a config, not code?**
"Today it's manual, in devo and beta. I'd add a test that loads every record in the snapshot, maps it, and checks types and answer keys. That catches typos before prod."

**Q87. Accessibility?**
"Meridian controls handle labels and keyboard use, and the form focuses the first error. I didn't run a separate accessibility audit for the dynamic form. I would run screen-reader and keyboard checks." (**[CONFIRM]**)

**Q88. Labels are English strings in ACS. How would you localize?**
"Store message keys in ACS and translate on the client. Adding locale as an ACS key would grow the query space again, so I'd avoid that."

**Q89. How would you move the LA BRD onto ACS?**
"Derrick pointed out in review that we have three similar form systems. I'd move the LA base form and per-product overrides into ACS records by product type. Compliance fields would stay API-driven. I'd run both side by side and compare outputs before switching."

**Q90. The model says an empty version means 'latest'. What does the code do?**
"It passes null into the ACS lookup, which misses. In beta, the first feature-page misses on September 2 had a null version. That was before the Feature Hub page existed. I'd make the backend read the pointer when the version is missing."

**Q91. Why two versions, launch version and BRD version?**
"The launch version changes on every edit draft. The BRD version changes only when the form changes. One client can have three launch versions, all on BRD 1.0. Mixing them would force a new form version on every edit."

**Q92. You lock at workflow start. What if the pointer moves while a client is still filling the form?**
"They keep the version from start, which matches their workflow graph. That's on purpose. The LA design wanted auto-upgrade for safe changes, and we cut that."

**Q93. An unknown page id returns a dependency failure, a 5xx. Why does that matter?**
"It makes a client mistake look like our outage. It would page us and hide real dependency failures. It should be an invalid-input error. It's on my gap list."

### 5.14 Leadership principle stories (90 seconds each)

| LP | Story | Use |
|---|---|---|
| Dive Deep, Bias for Action, Ownership | ANY migration | S1 |
| Invent and Simplify, Are Right A Lot | Versioning simplified to two ACS tables | S2 |
| Are Right A Lot, Learn and Be Curious (changed my mind) | Static fallback: defended, then changed my mind | S4 |
| Disagree and Commit / conflict | **None in the evidence yet.** Bring a real one (section 8 item 16). Do not invent one. | — |
| Insist on the Highest Standards | `requiredGroup` in the shared engine | S5 |
| Deliver Results | Full Feature Hub BRD flow, Sep 10–18 | S6 |
| Customer Obsession | Lock, edit as draft, config defaults | S7 |

**S1. ANY migration.**
S: "In early November, the ACS team told us our FeatureBrdConfig query space was over their 100,000 limit. The query space came from my own July design. I had registered country-level lookups that fall back to ANY. It worked, but it grew with every country." T: "I owned the lookups, so I had to fix it without breaking any page." A: "I read the offline client and the query files. It only answers lookups that are pre-built. Because of the country lookups, ACS pre-built each record for about 251 countries. But every record was stored under 'ANY'. I changed LADMS to always send ANY, because ANY was already a valid key. I checked with SAM local against beta that the results didn't change. Then I pinned both devo query spaces to ANY. I missed one caller, the shared Commons reader, and fixed it the next day." R: "The LADMS code and the devo pins shipped November 2, and the Commons fix November 3. The ticket is resolved. Prod comes next, when we sync devo to prod. Same results, and a query space about 251 times smaller. It also ends the per-country misses we saw in beta." L: "Every key in a config lookup multiplies the cost. Send only what you use, and search every caller before you change a key."

**S2. Versioning simplified.**
S: "Feature forms need versions, so submitted launches keep their form." T: "I owned the design." A: "I first proposed a content hash plus a DynamoDB table of snapshots. In review, Phyllis asked about the trade-off of two stores. I compared them. ACS already had versioned records, approvals and in-memory reads. So I moved to two ACS tables: one pointer, one table of versions. I connected the pointer to the workflow record at start." R: "No new table and no extra read per page load. One source of truth." L: "When a reviewer asks 'why two stores', the honest answer is often 'we don't need two'."

**S3. (Dropped.)** The IAD outage isn't a story you tell. If asked, use Q68 and lesson 5.

**S4. Static fallback.**
Use Q66. Keep it honest: you defended it twice, then agreed with Phyllis.

**S5. requiredGroup.**
S: "A feature form needed 'tick at least one box' in a checkbox group." T: "Make it work for that form." A: "I put a `requiredGroup` rule in the shared Commons types and in Kyle's engine, with tests, and revalidation when a box changes." R: "Any form, in LA or Feature Hub, can now use it from config." L: "If a rule belongs to forms in general, put it in the shared engine."

**S6. Full flow in nine days.** (The overall deadline is the end of November 2026.)
S: "By early September the backend could serve feature forms, but Feature Hub had no page for them." T: "Ship the whole client flow." A: "From September 10 to 18 I shipped about 8 CRs: render and save, versioned fetch, lock after submit, edit as a draft, a standalone confirm page, and the edit and confirm gates. The shared engine was changing at the same time, so I kept each CR small and tested." R: "The full flow ran in beta. Since September, testers created about 540 feature launches across 15 features." L: "Small CRs let me move fast on a moving base."

**S7. Customer Obsession.**
"Two customers: the business team filling the form, and the feature owner who defines it. For the business team, I locked a submitted form behind a clear Edit action and made edits go to a draft, so their confirmed answers can't change by accident. I also made the engine honor config defaults, so a client sees the common answer already picked. For the owner, a form change is a config change. I update the ACS record through an approved CR, with no code deploy."

---

## 6. Technical notes, architecture decisions and trade-offs

### 6.1 Decision log

| # | Decision | Options | Chosen | Why | Cost accepted | Who / where |
|---|---|---|---|---|---|---|
| D1 | Form shape source | React page per feature; server-driven list | Server-driven `UIComponent[]` | ~28 planned features, same few controls; change by config | New input types still need code | LA LLD (Daniel), FH LLD (you) |
| D2 | Which API | New API; reuse GetPageComponents | Reuse + optional `brd-version` | One format, one renderer; backward compatible | 5 providers behind one API; all errors look like dependency failures | CR-291558800 |
| D3 | Config store | DynamoDB (PK featureId, SK productType, 2 GSIs); ACS | ACS | Tens of records, rare changes, web editor, devo/prod, in-memory reads | No indexes, listing is a scan, query-space limits (hit once) | PLFA (Rushikesh); Rainy pushed back |
| D4 | One attribute or structure + overrides | A: one config list; B: structure at ANY + per-marketplace value overrides | A, then a separate versioned table | Few overrides; B needs merge logic and can orphan overrides | A marketplace override copies the whole form | FH LLD 5.1 |
| D5 | Version id | 32-bit hash of sorted features (LA LLD); `feature#contentHash` (FH LLD 5.2); explicit version | Explicit `brd_version` + pointer | Readable (Aaron); owner decides; add a version without moving anyone | No automatic change detection | FH LLD 6 |
| D6 | Where old versions live | DynamoDB `BRDConfigSnapshot`; inline on the launch (400 KB risk); ACS record per version | ACS record per version | One source of truth, no extra read | Published versions must never be edited or deleted | Phyllis's trade-off question |
| D7 | When to lock | BRD submit; workflow start | Workflow start, with the workflow version | Graph is fixed at start | A slow client keeps the start-time version | CR-293542477 (ACS read) on Sai's slot |
| D8 | Edit model | Edit in place; clone to draft and re-run | Clone to draft (`FEATURE_ADOPTION_EDIT`), re-run | Same as LA; old run stays readable | Every task re-runs | FH LLD 5.3; Tahsin; clone by Deepika |
| D9 | Graph pinning on edit | Always live; pin per execution | Pin per execution, reuse on edit (your June CR); start side later moved to approved-version contexts (Sai, CR-298718599) | Edit must replay its own graph | First version needed a cross-service call that wasn't in IAD (fixed by Vaibhav, CR-286560484) | CR-282482648 |
| D10 | Fallback on config failure | Static fallback in JAR; fail loud | Fail loud with a clear error | Stale copy breaks the BRD-workflow link | Config outage shows an error | Aaron, Tahsin, then Phyllis |
| D11 | Rendering | Client React; Next.js SSR | Client with React Query + sessionStorage | SSR rebuild cost; server not the bottleneck | One extra API call per page; no browser data | Kyle vs Nitish, LA LLD (left open: "let's do the analysis") |
| D12 | Saved-answer overlay | Backend sets `defaultValue`; frontend seeds | Frontend 3-tier seed | Launch input already cached on client | Backend TODO; other clients repeat logic | FH code (Siyi); engine defaults (you, fd6e67c) |
| D13 | Feature routing | Weblab per feature; data-driven | Page ids = ACS feature ids; workflow name from ACS | No code to route | Page-id list fixed per container; typos fail at request time | CR-291558800, CR-302302351 |
| D14 | Country key | Real ISO country; ANY | ANY everywhere | All records at ANY; real codes blew up the query space ~251x | No per-country forms until needed | CR-318864182, CR-319209174 |
| D15 | Controls | All types; radio + checkbox first | Radio + checkbox first, layout by option count | Matches mocks; less to test | Layout not configurable | Rushikesh, Deepika |

### 6.2 Notes worth knowing cold

- **Two versions.** `clientOnboardingVersion` = launch record version (active vs draft). `brdVersion` = form config version.
- **Wire model is richer than the ACS mapping.** `visibleWhen`, `nonStandard`, `collection`, `width` are not mapped from ACS.
- **Booleans arrive as strings.** ACS `props` are key-value strings, so `defaultValue` arrives as "true". The engine turns "true"/"false" into booleans.
- **Metadata is a stub.** `metadata.featureVersion` is hard-coded "default". The design wanted `featureHash` and `generatedAt`.
- **Null `brd-version`** misses in ACS (seen in beta on Sep 2). The model says "latest".
- **Unknown page id** → `DependencyFailureException`, not `InvalidInputException`.
- **Unknown component type** → silently dropped on the client.
- **Page-id list** is memoized per container.
- **Cache key includes the version.**
- **Hidden-field tombstones** (`MARKED_FOR_DELETE`) keep stale answers out of downstream tasks.
- **Three similar form systems** (feature registry, Dynamic BRD, technical input forms), per Derrick Loke. Direction: one ACS source, one API, one transformer.
- **ACS snapshot packages** are written by ACS automation. LADMS auto-builds the registry one, not the BRD one. New BRD snapshots reach Lambda through the S3 refresher or a version-set merge.
- **Cross-account ACS access** via `ACSAccessRole-Devo/Prod`.

### 6.3 Known gaps (say them before they find them)

1. Old-version read path not wired (page sends "1.0"; URL threading removed in CR-307160550).
2. No breaking-change check on ACS edits; published versions not protected.
3. No alarms on GetFeatures, GetFeatureDetail or the IAM GetPageComponents route; no per-page metric.
4. Backend saved-answer overlay is a TODO.
5. Four wire fields not mapped from ACS.
6. Unknown component types dropped silently; unknown page id is a 5xx.
7. No browser-side load metric (no RUM).
8. Feature Hub pipeline: beta only, no integration tests.

---

## 7. Metrics (with sources and how to say them)

CloudWatch metrics and Logs Insights, pulled read-only on 2026-11-04 with role `IibsAdminAccess-DO-NOT-DELETE` (ViewOnly), re-verified by a second agent. Namespace `LaunchAccelerationDataManagementService`, dimension `MethodName`. Times are server-side Lambda time in ms. Metric windows are 30 days starting on the date shown.

### 7.1 Your part: Feature Hub BRD in beta (LADMS beta 046471611638, us-west-2)

From Logs Insights on the LADMS Lambda log group. The provider logs `Getting feature adoption page components for pageId: <featureId>, productType: ..., countryCode: ..., brdVersion: ...`.

| Metric | Value | Window | How it was measured |
|---|---|---|---|
| Feature form loads | **7,466** across **13 features** (free_trial 3,949; pause_and_resume 1,576; subscription_gifting 562; ...) | 90 days (first on Sep 1, 2026) | count of the provider log line by featureId |
| Share of provider-logged GetPageComponents reads | ~14% (7,466 of 53,097; LA `brd-inputs` 45,631) | 90 days | same query |
| Server time, feature pages | **7 ms p50, 35 ms p90**, 461 ms p99 (4,053 requests) | 30 days | join request id to the Lambda's `GetPageComponentsConsoleLatency` metric |
| Server time, LA `brd-inputs` | 1,334 ms p50, 2,640 ms p90 (17,970 requests) | 30 days | same join |
| Config misses ("No FeatureBrdConfig data found") | 175 (2.3% of feature loads), 5 bursts, none after Oct 23 | 90 days | log count |
| Feature-adoption launch creates | **542** across **15 features** (Sep 223, Oct 251, Nov 1–4 68) | 90 days | `CreateLaunchInputs activity called` + FEATURE_ADOPTION |
| GetFeatures / GetFeatureDetail | 11,139 calls (p50 ~2 ms, p90 ~10 ms) / 2,575 calls (p50 ~3 ms, p90 32–41 ms) | since late Jun 2026 | CloudWatch |
| CloneLaunchInputConsole (all launch types, not only feature edits) | 425 calls | since Aug 29 | CloudWatch |

The 175 misses, by cause: Sep 2 `brdVersion: null`, before the Feature Hub page shipped on Sep 10 (35); Sep 9 null version (2); Sep 22 region code `ROE_EU` not in the query space (72); Oct 14–15 countries with no record (54); Oct 23 an À la carte feature asked with a subscription product type (12). Every one was a loud error, which matches the "no static fallback" decision.

Caveats: beta is test traffic. Creates include retries, so they're not unique launches. No successful edit log lines were found, so don't claim an edit count. DynamoDB scans were denied for the ViewOnly role, so launch counts come from logs.

### 7.2 Prod: Feature Hub not live (LADMS prod 249159673624, us-east-1)

- Feature form loads: **0**; feature launch creates: **0** (logs, 90 days).
- GetFeatures: 7 calls (Aug); GetFeatureDetail: 0.
- ACS prod: 1 BRD config (free_trial / Web Subscription).

### 7.3 The shared path in prod: GetPageComponents (mostly the LA BRD)

Can't be split by page id from metrics.

| 30-day window from | Calls (IAM route) | p50 | p90 | p99 | Faults |
|---|---|---|---|---|---|
| 2025-12-01 | 13,379 | 9 | 28 | 855 | 248 (1.85%) |
| 2025-12-31 | 20,925 | 614 | 927 | 1,883 | 3 |
| 2026-01-30 | 21,129 | 588 | 937 | 2,217 | 31 |
| 2026-03-01 | 56,683 | 393 | 724 | 1,653 | 15 |
| 2026-03-31 | 36,789 | 370 | 774 | 1,737 | 15 |
| 2026-04-30 | 43,318 | 402 | 777 | 1,586 | 17 |
| 2026-05-30 | 53,242 | 613 | 842 | 1,535 | 8 |
| 2026-06-29 | 57,407 | 601 | 837 | 1,469 | 231 (0.40%) |
| 2026-07-29 | 59,828 | 603 | 842 | 1,485 | 75 |
| 2026-08-28 | 59,377 | 443 | 830 | 1,567 | 197 (0.33%) |
| 2026-09-27 | 1,684 | 407 | 825 | 1,542 | 0 |

Console route (`GetPageComponentsConsole`, added Sep 14, 2026; traffic moved here):

| 30-day window from | Calls | p50 | p90 | p99 | Faults |
|---|---|---|---|---|---|
| 2026-08-28 | 1,415 | 668 | 1,043 | 1,859 | 0 |
| 2026-09-27 | 54,149 | 657 | 919 | 1,557 | 13 (0.02%) |
| 2026-10-27 (8 days) | ~19,780 | 640 | 837 | 1,296 | 4 (0.02%) |

Total: **about 499K calls, Dec 2, 2025 – Nov 3, 2026.** Prod alarms on the console route (p50 1.5 s warn / 2 s crit; fault and failure 1% / 5%; error 5%) have not changed state since Aug 1, 2026.

**Why latency jumped in late Dec 2025:** Dec 3–26 daily p50 was 8–11 ms. From Dec 27 it was about 400–800 ms. On the same days, `GetComplianceDefinitionActivity` went from 2–69 calls a day to 510 on Dec 29. Over Dec 29–Jan 2 there were 1.05 to 1.09 compliance calls per GetPageComponents call on four days, with compliance p50 577 ms against 601 ms for the page call. So the LA BRD began adding compliance fields on every load. The beta split in 7.1 (7 ms vs 1,334 ms) says the same thing.

### 7.4 Config and code numbers

| Number | What | Source |
|---|---|---|
| 16 features / 21 configs | BRD forms in devo `FeatureBrdConfig` (all version 1.0, country ANY) | ACS snapshot `AcsFeatureBrdConfigDevo-60` |
| 8 → 21 | Devo BRD config records, Sep 21 → Nov 2, 2026 | snapshot git history |
| 1 | Prod BRD configs | `AcsFeatureBrdConfig-7` |
| 21 / 212 | Devo registry entries / query rows | `AcsFeatureRegistryConfigDevo-57` |
| 17 | ORCA feature DAGs, all with BrdIntake | LaunchAccelerationFeatureWorkflowDefinitions |
| 1 | BRD versions in use ("1.0") | ACS + `ApprovedVersionConfig` |
| ~251x / 100K | Query-space cut allowed by ANY / ACS limit it had passed | CR-318864182, ticket D571469421 |
| 16 / 14 | Wire component ids / form input types | Core Components 2.0 |
| 10 min / 60 s | Browser cache freshness / ACS refresh | Facades hook / `AcsDynamicRefresherUtil` |
| 2 + 1 days | Per-feature cost estimate: config + tests | FH LLD Appendix B |
| ~9 / ~10 days | One-time frontend / backend estimate | FH LLD Appendix B |
| 42 / 12 / 7 | LA default BRD: components / templated fields / sections | LA LLD |

### 7.5 Which numbers to say, and how

| Say this | Because | Don't say |
|---|---|---|
| "16 features in beta, one page, no per-feature UI code" | True and yours | "28 features launched" (28 is the plan) |
| "About 7,500 feature form loads across 13 features in beta" | Yours, from logs | Without "in beta" |
| "Feature form loads take about 7 ms on the server" | Yours, measured | "The page loads in 7 ms" (server only) |
| "About 540 test launches across 15 features" | Yours, from logs | "540 launches" without "test" |
| "The shared API served about 499K prod calls, p90 about 840 to 920 ms" | True; frame as the platform | "My page served 499K calls" |
| "ANY makes the query space ~251x smaller; devo is pinned, prod is next" | From the CRs and the ticket | "Cut prod 251x" (prod pin comes with the devo-to-prod sync) |
| "About 2 days to onboard a feature's form, per my design estimate" | Say it's an estimate | "Saved X weeks per feature" (not measured) |

---

## 8. [CONFIRM] list

**Answered (2026-11-04):**

| # | Question | Answer |
|---|---|---|
| 1 | Who owns the Feature Hub prod plan | We do: the Digital Central / Launch Acceleration / ClientX team |
| 2 | Deadline | End of November 2026 |
| 3 | ACS CR approval on our configs | Yes, it's on |
| 4 | Prod query-space pin to ANY | Not yet. It comes when we sync devo to prod. |
| 5 | Who wrote the ACS BRD records | You did. Feature owners gave the config details. |
| 6 | ORCA pinning outage in IAD | Not needed. S3 is dropped. |
| 7 | LA 2.1 still fetches `brd-inputs` from LADMS | Yes |
| 8 | Core Components 2.0 live in prod | Not needed |
| 9 | Where the business-ownership check runs | Not needed |

**Still open (answer only if you plan to use them):**

10. Whether two confirms on the same version can publish SNS twice.
11. Whether a JSON Schema / form library was ever discussed.
12. Whether an accessibility check was done on the dynamic form.
13. Whether you presented the LLD yourself on Jul 9.
14. Team size and manager's name.
15. Whether you can re-run the latency analysis (7.3) yourself; only claim "I found" if yes.
16. One real disagreement or conflict you held, then committed to or won with data. Don't invent one.
17. Whether beta feature launch creates failed between the Nov 2 devo pin and the Nov 3 Commons fix, and for how long.
18. Whether you considered a Feature Hub-only check before putting `requiredGroup` in the shared engine (only say it if true).

---

## 9. Sources

**Quip:** LA BRD Dynamic Rendering and Versioning LLD gjLrAGBjPcQN (Daniel Saw) · Feature Hub Dynamic Feature Configuration LLD PZgUAK3yi2oE (you) · Post-Launch Feature Adoption Design ioTvAPbu7W80 (Rushikesh Nalla) · DC Strategy WIP 29K7AHvriHAX · DC How is it Built ICnFAvwASHEZ · Feature Registry Mental Model bNzlAlECfIa9 · LA Dynamic BRD Requirements (descoped) OdLaA0Cgzvdd · Handoff Feature Hub yqrUAz4L3B6N · Task BreakDown 0mlYAt0V89yM · DC Feature Adoption Journeys I76UAUWoPaqG · ACS FeatureRegistryConfig + Data Ingestion ecESArVTzskD · Feature Gating GUzbAzfruj42 · UI Architecture and Federation isIkAotX8iBQ (all `https://quip-amazon.com/<id>`).

**ACS:** FeatureBrdConfig and FeatureRegistryConfig (acs-web-editor.harmony.a2z.com, devo). The web pages render in the browser only and could not be read; the schema comes from the offline snapshot packages `ACSFeatureBrdConfigOfflineClient` and `ACSFeatureRegistryConfigOfflineClient`.

**Packages:** LaunchAccelerationDataManagementService, LaunchAccelerationDataManagementCDK, LaunchAccelerationDataManagementServiceModel, LaunchAccelerationDataManagementServiceTypescriptModel, LaunchAccelerationLambdaCommons, LaunchAccelerationApplicationCoreComponents (2.0), LaunchAccelerationApplicationCoreCommons, LaunchAccelerationApplicationCoreFacades, LaunchAccelerationApplicationWebsite (2.1), DigitalCentralFeatureHubWebsite, LaunchAccelerationFeatureWorkflowDefinitions, LaunchAccelerationTaskDefinitions, LaunchAccelerationCommonsCDK.

**Pipelines:** LaunchAccelerationDataManagement 6478955 (beta 046471611638 us-west-2, gamma 424117214711, prod 249159673624 us-east-1) · LaunchAccelerationWorkflow 6423187 (beta 975050332523, gamma 992382503078, prod 654654251425) · LaunchAccelerationApplication 6603829 (prod 381492224122) · DigitalCentralFeatureHubWebsite 9577426 (beta only).

**People:** Daniel Saw (sawdan), Kyle Short (khshort), Vaibhav Tyagi (vibhuvt), Rushikesh Nalla (rushinal), Phyllis Jin (jinzhaof, Sr. SDE, phonetool-verified), Siyi Zhang (siyizhan), Sai Chintalapudi, Hankai Xing, Felipe Diaz, Jane Jiang, Deepika Balam (dbalam), Rainy Jain, Tahsin Kazi, Aaron Lin, Nitish Sekar, Derrick Loke, Hesham Darwish (PM).

---

## 10. Review log

**Round 1 (fact-checker, bar raiser, metrics auditor), 2026-11-04.**
- Fact-checker: 26 issues (3 blockers, 9 major). Fixed: ORCA pinning now shows Sai's August change and the IAD outage; BRD version slot credited to Sai, ACS read to you; seeding (Siyi), confirm hook (Rainy), clone replicator (Deepika), props mapping (Siyi) credited; CR-307160550 added; Q66 rewritten to match the Quip thread; Q70 replaced; CR-302302351 split out; Felipe dates; Q43, Q46, Q52 corrected.
- Bar raiser: 35 new questions (added as Q74–Q93 and the LP stories in 5.14); cheat card added; STAR cut to about 4 minutes; jargon swapped for plain words; inline [CONFIRM] moved out of the speech; "no code change" narrowed to "no per-feature UI code"; unknown-type drop and page-id memoization added as gaps.
- Metrics auditor: all prod numbers re-pulled and match (console last window 19,780, total 499,105). New evidence from logs: 7,466 feature form loads across 13 features, 7 ms p50 / 35 ms p90, 175 misses (2.3%), 542 feature launch creates across 15 features, prod zero. Beta "1–2 s" was the LA BRD, not your page. p90 wording changed to "840 to 920 ms".

**Round 2 (combined fact-check + bar raiser), 2026-11-04.** Verdict on v2: NOT FINAL (0 blockers, 5 major, 10 minor). All round-1 blockers confirmed fixed; 19 claims spot-checked correct; numbers agree across sections. Fixed in v3:
- Q70 no longer calls the ANY work "outside your scope"; it now uses `requiredGroup`. Q24, Q25 and S1 now say the query space came from your own July design, that you pinned both devo query spaces on Nov 2 (CR-318867696, CR-318867776) and resolved the ticket, and that you missed the Commons caller and fixed it Nov 3.
- S7 and Q20 no longer claim hidden-answer clearing (Kyle and Siyi built it).
- S3 has its invented details removed and is gated on what you did (item 6). The cheat card no longer leads with it.
- The Disagree and Commit slot is now empty on purpose (item 16). S4 is relabeled as a change-of-mind story.
- Minor fixes: 60-second "13 of 16 used"; Q22 "in beta"; Q90 and 7.1 null-version timing; CR ids for ff075bf, de1ba09, c48e724, 809ee8f; Q62 adds ORCA PDL + task definitions; 4.1 method name; 7.1 clone row.
- Thin areas filled: Q65a–Q65c (other teams, review feedback, splitting work) and Q61a (deadline risk, gated on item 2).

**Round 3 (verifier), 2026-11-04: FINAL.** 0 blockers, 0 major, 8 minor, all applied: the 5.14 Customer Obsession label, the header version, Q25 timing, the CR row for 298d921, Q65a ticket timing (opened Nov 1, resolved Nov 2, about 34 hours; ORCA sentence dropped), Q65b wording, Q65c wording, and this log. Verified: the devo pins CR-318867696 and CR-318867776 shipped Nov 2 at 20:57 UTC, seconds after CR-318864182; CR-319209174 shipped Nov 3; the CR-to-commit mappings are correct.

**Version 4, 2026-11-04.** Added 4.5, the walkthrough from GetPageComponents JSON to the screen. It's built from code on Core Components `origin/2.0` (c938d1f), Feature Hub `origin/mainline` (fe634b2) and Commons `origin/mainline` (e5a6ad5), and it names no teammates. Applied your answers to section 8 items 1 to 9: the deadline is end of November, ACS CR approval is on, the prod pin comes with the devo-to-prod sync, you wrote the ACS BRD records, LA 2.1 still fetches `brd-inputs`, and S3 is dropped.

**Open items:** section 8 items 10 to 18, only if you plan to use them. Item 16 (a real disagreement) matters most.
