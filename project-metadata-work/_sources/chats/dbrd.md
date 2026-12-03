# Chat extract: dbrd (chat-27-1793813703)

### USER · 2026-11-04T17:42
I will be give you a project/topic/task and i want you to give me whole explanation of that project/task. use the context like company or team name and come up with names for those services or use online to get the names of any tools/microservices...etc. i want you to give me in simple intermediate english and as a speech like how would would talk or explain it in an interview or to a person. use STAR and followed by lesson learned.

your response should include all possibles questions starting from technical to team/requirments or about type of data, deadline...etc etc based on the response you generated

i want another agent to review and ask questions and do this recursively and give me a final answers. you can add additional information in a new section and can include any technical notes or architectural decisions or tradeoffs that were accounted for and finalized

Use the below references like code packages/pipelines/documents and read the commits and comments to understand the information. 

Recursively scan the links present in this document as well. The topic is Dynamic BRD. Look at the CoreComponents package and DigitalCentralFeatureHubWebsite package to understand how it is implemented and how it is being used. talk about the source that is the acs config and getpagecomponents on how it is being used and rendering the output as well

https://quip-amazon.com/ioTvAPbu7W80/Post-Launch-Feature-Adoption-Design
https://quip-amazon.com/gjLrAGBjPcQN/LA-BRD-Dynamic-Rendering-and-Versioning-LLD
https://quip-amazon.com/PZgUAK3yi2oE/Feature-Hub-Dynamic-Feature-Configuration-LLD
https://acs-web-editor.harmony.a2z.com/devo/features/FeatureBrdConfig/info
https://acs-web-editor.harmony.a2z.com/devo/features/FeatureRegistryConfig/info
https://pipelines.amazon.dev/pipelines-wip/LaunchAccelerationWorkflow
https://pipelines.amazon.dev/pipelines-wip/LaunchAccelerationDataManagement
https://pipelines.amazon.dev/pipelines-wip/LaunchAccelerationApplication
https://pipelines.amazon.dev/pipelines-wip/DigitalCentralFeatureHubWebsite

scan nvchinta, sawdan, khshort, vibhuvt commits.

for metrics add those in the new section with proper justification and research. do a thorough review with the a another critic agent and finalize those as well. use the --role=IibsAdminAccess-DO-NOT-DELETE and check the cloudwatch metrics and anyother metrics to strengthen your logic. DO NOT UPDATE/EDIT/MODIFY/DELETE the resources

recursively scan all the comments/links present in the documents and understand it. i want all the quip/document/packages/pipelines to be save in a global memory

https://quip-amazon.com/29K7AHvriHAX/Digital-Central-Strategy-WIP
https://quip-amazon.com/ICnFAvwASHEZ/Digital-Central-How-is-it-Built

### ASSISTANT · 2026-11-04T17:58
I've started the research. Three helper agents are reading the work now:

| Helper | What it reads | Status |
|---|---|---|
| Quip docs | The 5 Quip docs, their comments, and links inside them (2 levels deep) | Running |
| Frontend code | CoreComponents and the Feature Hub website, plus commits | Waiting to start |
| Backend, ACS, pipelines | getPageComponents in LADMS, FeatureBrdConfig, FeatureRegistryConfig, the 4 pipelines, plus commits | Waiting to start |

The Mac is low on memory, so two helpers wait in line. They start on their own when it frees up.

When all three finish, I'll:

1. Read CloudWatch metrics with the IibsAdminAccess-DO-NOT-DELETE role, in ViewOnly mode. I won't change anything.
2. Write the STAR speech, lessons learned, question bank and tech notes.
3. Have critic agents review the doc in rounds until it's final.
4. Save every Quip doc, package and pipeline link to global memory.

The doc will be saved here: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md`

### ASSISTANT · 2026-11-04T18:12
The Quip research is done. The code research is still running.

What the docs show so far:

| Part | Who | When | What |
|---|---|---|---|
| LA Dynamic BRD | Daniel Saw (sawdan) | Q4 2025 | The LA BRD form is built from `GetPageComponents`. The config file is bundled inside the service. |
| Feature Hub Dynamic Feature Configuration | You (nvchinta) | Jul–Sep 2026 | Two ACS configs: `FeatureRegistryConfig` points to the version, and `FeatureBrdConfig` holds each version's form. |
| Version locking | You | Jun–Sep 2026 | CR-282482648, CR-293542477, CR-304967694, CR-305048975 |
| Post-Launch Feature Adoption | Rushikesh Nalla | Apr–May 2026 | The overall Feature Hub design, covering 28 features |

The notes are here: `/Users/nvchinta/.kiro/crew/scratch/runtime-61f37e32/dynbrd/quip-notes.md`

Next I'll wait for the frontend and backend code notes. Then I'll pull metrics.

### ASSISTANT · 2026-11-04T18:26
The frontend code notes are done. The backend notes are still being written.

| What | Found |
|---|---|
| Who built the renderer | Daniel Saw built the first LA version (Nov 2025 to Jan 2026). Kyle Short rebuilt it as one shared form engine in Core Components 2.0 (Aug–Sep 2026). |
| Your part | The Feature Hub BRD from start to finish (Sep 10–18, 2026): render and save, fetching the BRD version, locked edit, edit as a draft copy, confirm, and the edit gate. Later: Select Systems, defaultValue, and the requiredGroup rule. |
| How it renders | `GetPageComponents` returns a list of `UIComponent` items. `buildDynamicForm` turns them into form fields, and Meridian draws them. |
| Caching | sessionStorage, kept for 10 minutes |

On AWS, read-only:

- `654654251425` is the LA Workflow prod account. It holds the ORCA and workflow tables, not the BRD API.
- `046471611638` us-west-2 is the BRD API's **beta** account.
- I still need the prod account for the BRD API. The backend notes should name it.

The notes are here: `/Users/nvchinta/.kiro/crew/scratch/runtime-61f37e32/dynbrd/frontend-notes.md`

[STEERING steer-a30bc005-6bf3-4d50-b464-7b54658880e9: The block was correct. My Lambda query asked for its environment variables, which can hold secrets. I re-ran it without them, asking only for memory, timeout and the stack list. I will not read Lambda environment variables again.]

### ASSISTANT · 2026-11-04T18:48
Draft 1 is written. Three critic agents are reviewing it now.

| Step | Status |
|---|---|
| Research: Quip docs, code, commits, pipelines | Done |
| CloudWatch metrics (read-only, ViewOnly) | Done for prod and beta |
| Draft doc: STAR, lessons, 73 questions, decisions, metrics | Done |
| Global memory: every Quip doc, package, pipeline, account and CR | Saved |
| Critic round 1: fact-checker, bar raiser, metrics auditor | Running |
| Fix the doc, then critic round 2 | Next |

What the data says so far:

- **Your part is the Feature Hub BRD.** You wrote the design (reviewed Jul 9, 2026) and built the backend, versioning, edit flow and the page.
- **Feature Hub is still in beta.** Prod got 7 GetFeatures calls and 0 GetFeatureDetail calls. Prod ACS has 1 BRD config.
- **The shared API is busy in prod.** GetPageComponents served about 499K calls since Dec 2025. In the last 8 days the server p90 was 837 ms. Most of that traffic is the LA BRD, not your page.
- **The slow part is not ACS.** Latency jumped from 9 ms to about 600 ms on Dec 27, 2025. That's when a compliance call was added to every LA BRD load. ACS reads take 2 to 4 ms.

Files:

- Draft: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md`
- Memory index: `/Users/nvchinta/.kiro/crew/workspace/memory/projects.md`

Four small text fixes were made by script. Here is that diff:

```diff
--- /Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md
+++ /Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md
@@ -1,4 +1,4 @@
-So I changed the code to always send ANY first, and then pinned the query space. That cut it by about 251 times with no change in results."
+So I changed the code to always send ANY first. Then the query space can be pinned to ANY, which cuts it by about 251 times with no change in results." **[CONFIRM] whether the prod query-space pin has shipped; the prod snapshot still listed 251 countries on Nov 4.**
-A new feature's form is an ACS change, which goes through ACS's review flow, not a code deploy.
+A new feature's form is an ACS change, not a code deploy.
-Code shipped first, then the query space was pinned to ANY. Results didn't change, and the space dropped by about 251 times."
+Code shipped first. The next step pins the query space to ANY. Results don't change, and the space drops by about 251 times."
-"ACS changes go through a CR, so a second person reviews them. Devo comes before prod.
+"Config goes to devo first and is checked in beta before prod. ACS can also require a CR for each change. **[CONFIRM] whether CR approval is turned on for FeatureBrdConfig.**
```

### ASSISTANT · 2026-11-04T18:54
Feedback from the bar-raiser critic is in. The fact-checker and the metrics auditor are still running. I'll edit the doc once all three are back, so the fixes don't clash.

The bar raiser found these main problems:

| # | Problem | Fix I'll make |
|---|---|---|
| 1 | The STAR answer promises a load time under 1.5 s. In beta, the Feature Hub API itself takes 1 to 2 s (p50). | Say plainly that the target isn't met in beta yet |
| 2 | "Cut the query space 251x" is said as done. The prod pin hasn't shipped. | Say the code change makes that cut possible |
| 3 | "No code change for a new feature" is too broad. Each feature still needs a workflow. New page ids only show up when a new Lambda container starts. | Say "no per-feature UI code" instead |
| 4 | The form drops unknown field types without an error. That contradicts the "fail loud" lesson. | Add it as a known gap |
| 5 | Q66 isn't a real disagreement, and Q70 wrongly says the work was "not in my ticket" | Rewrite both |
| 6 | The doc is too long to rehearse | Add a one-page cheat card, a leadership-principle story map, and a 3-minute STAR |
| 7 | 35 new interviewer questions | Add them as a new section |

On their item 7: Phyllis Jin's title is already checked on phonetool. She is a Sr. SDE.

### ASSISTANT · 2026-11-04T19:01
The fact-check is back. The metrics audit is still running. I'll apply every fix in one pass when it lands.

The fact-checker found that some of the doc's credit goes to the wrong person:

| What the doc says | What git and Quip show |
|---|---|
| You pin each ORCA run at workflow start | You did in June. In August, Sai replaced the workflow-start part with the approved-version registry. Your part that still runs is: edits reuse the old run's version. |
| You save the BRD version per launch | Sai added the place in the workflow record where the version is stored. You connected it to ACS, so feature launches record the ACS version. |
| You fill the form in 3 steps | Siyi wrote that. You made the shared engine use config defaults. |
| Confirm calls SubmitLaunchInput | Rainy wrote the confirm hook. You added the edit path and the edit and confirm gates. |
| The edit clone | Deepika wrote the backend copy. You wrote the frontend edit flow. |
| Old-version read path "not wired yet" | Your own CR-307160550 removed `brdVersion` from the URL 8 days after you added it |
| Q66: "we met in the middle" | You defended the static fallback twice. Then you agreed with Phyllis right away. |
| Q70: "not in my ticket" | Not true. The marketplace bug was in your own July code. |
| ORCA pinning worked cleanly | It broke prod launches. A new gateway wasn't available in IAD yet. Vaibhav fixed it on Jul 3. |
| The LA BRD comes from JSON in LADMS | Since Sep 2026, it may come from Kyle's static list in Commons instead. Needs your check. |

All of these will go into the doc. The 4 ownership claims will move from "I did" to "I connected" or "I added".

### ASSISTANT · 2026-11-04T19:12
Version 2 of the doc is written. A round-2 critic is checking it now.

| Step | Status |
|---|---|
| Round 1: fact-checker, bar raiser, metrics auditor | Done, all fixes applied |
| Version 2 | Done |
| Memory index | Updated with the new numbers and the credit corrections |
| Round 2: one combined check of version 2 | Running |

What changed in version 2:

- **New numbers for your own part**, from beta logs over 90 days: about 7,500 feature form loads across 13 features. Server time is 7 ms p50 and 35 ms p90. Testers created about 540 feature launches across 15 features. 175 loads (2.3%) failed loudly, each one a config gap. Prod had zero of each.
- **The beta "1–2 s" latency was the LA BRD**, not your page. That removes the bar raiser's biggest concern.
- **Credit is fixed** for Sai, Siyi, Rainy, Deepika and Vaibhav. The ORCA pinning outage in IAD is now a "mistake I learned from" story.
- **Easier to rehearse:** a cheat card at the top, a STAR of about 4 minutes, 93 questions, and 7 leadership-principle stories of 90 seconds each.

The doc is here: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md`

### ASSISTANT · 2026-11-04T19:18
Now the S3, S4, S5, S7 stories, the cheat card, and the other minor fixes.

### ASSISTANT · 2026-11-04T19:20
I've applied every round-2 fix. A round-3 critic is now checking them.

What changed in version 3:

| Fix | Before | Now |
|---|---|---|
| The ANY story | "The ACS team's problem" and "the pin comes next" | Your own July design caused it. You pinned devo on Nov 2 and missed the Commons caller. You fixed that on Nov 3. |
| Q70 (outside your scope) | The ANY change | The `requiredGroup` rule in Kyle's engine |
| S7 (Customer Obsession) and Q20 | Claimed hidden-answer clearing | Your real work: the lock, edit as a draft, and config defaults. Kyle and Siyi built the hidden-answer clearing. |
| S3 (the IAD outage) | Made-up details | Details removed. Now it waits for what you actually did. |
| Disagree and Commit | Labeled with the fallback story | Left empty on purpose until you give a real conflict |
| Thin areas | Deadlines and team had few questions | Added Q65a–c (other teams, review feedback, splitting work) and Q61a |
| Small fixes | — | Fixed 4 CR ids, one method name, and 3 wording drifts |

Facts and metrics are final. Three gaps need your answers, because they're your own stories:

- **Item 2:** the deadline you had, and whether the September ship met it.
- **Item 6:** what you personally did during the ORCA outage in IAD.
- **Item 16:** a real disagreement you had and then committed to.

The doc is here: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md`

### ASSISTANT · 2026-11-04T19:24
Round 3 says FINAL. I'll apply the 8 small fixes now.

### ASSISTANT · 2026-11-04T19:25
The Dynamic BRD interview prep is done. Three rounds of critic review found no remaining errors.

**File:** `/Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md` (also sent as a download)

| Part | What's in it |
|---|---|
| Cheat card | One line about the project, 5 numbers, 3 decisions, 3 gaps |
| Section 0 | Who built what. A table of your CRs with dates. |
| STAR + lessons | A 60-second version, a 4-minute STAR, and 5 lessons |
| How it works | From the ACS config, through GetPageComponents, to the page on screen. It includes a real `free_trial` record. |
| Questions | 97 questions with spoken answers: technical, frontend, backend, ACS, versioning, scale, testing, data, product, deadlines, team, behavioral, and harder follow-ups |
| Leadership stories | 7 stories of about 90 seconds each |
| Decisions | 15 decisions, each with options, the choice, and the cost you accepted |
| Metrics | Every number with its source and time window, plus a table of what to say and what not to say |

**Your numbers (beta, last 90 days):**
- 16 features are configured. 13 were used, with about 7,500 form loads.
- Server time is 7 ms p50 and 35 ms p90.
- Testers created about 540 launches across 15 features.
- 175 form loads (2.3%) failed with a clear error. Each one was a config gap.
- Prod has no Feature Hub traffic yet.

**Corrections the critics made:**
- Credit for some pieces now goes to Sai, Siyi, Rainy and Deepika.
- The ANY story now says the query space came from your own July design. You also missed one caller and fixed it the next day.
- Feature Hub is described as beta only.

**I need your answers to these** (section 8 of the doc):
- **Item 2:** your deadline, and whether you hit it.
- **Item 6:** what you did during the ORCA outage in IAD.
- **Item 16:** a real disagreement story.
- **Item 17:** whether beta launches failed between Nov 2 and Nov 3.

**Global memory:** every Quip doc, package, pipeline, AWS account, CR and metric is saved in `/Users/nvchinta/.kiro/crew/workspace/memory/projects.md`.

**AWS:** every call was read-only, using the IibsAdminAccess-DO-NOT-DELETE role in ViewOnly mode. Nothing was changed.

[OPTIONS: Here are my answers to items 2, 6, 16, 17 | Make a 1-page printable version | Quiz me with 10 random questions]

### ASSISTANT · 2026-11-04T19:25
**Goal:** a reviewed interview prep doc on Dynamic BRD. You asked for a STAR answer with lessons, a full question bank, technical notes, and metrics backed by real data. Every link was to go into global memory.

**What 9 agents found, put together:**

| Topic | Finding |
|---|---|
| What's yours | The Feature Hub BRD: your design (Jul 9, 2026), the ACS-backed provider, the ACS version read at workflow start, workflow routing, and the page with its lock, edit and confirm flow |
| What's not yours | LA Dynamic BRD (Daniel, Hankai), the form engine (Kyle), the confirm hook (Rainy), form filling and the props mapping (Siyi), the edit copy (Deepika), the version slot (Sai) |
| Live status | Feature Hub runs in beta only. Prod has 0 feature form loads. Only form version "1.0" exists, and the page still asks for "1.0". |
| Your numbers (beta, 90 days) | 16 features configured, 13 used, about 7,500 form loads. Server time is 7 ms p50 and 35 ms p90. About 540 test launches across 15 features. 175 loads (2.3%) failed with a clear error. |
| Shared API (prod) | About 499K calls since Dec 2025, with server p90 at 840 to 920 ms. Most of that time is a compliance call the LA BRD adds, not the ACS read. |
| Your biggest fix | The ANY change. The ACS query space was over its 100K limit, and the cause was your own July lookup design. You pinned devo Nov 2 and fixed the caller you missed on Nov 3. Prod is next. |
| Your mistakes to own | A marketplace-id bug in July. An ORCA pinning CR that broke prod launch starts in IAD. You also removed the version from the page's URL during a later clean-up. |

**Next actions:**
1. Answer section 8 items 2, 6, 16 and 17. They fill the deadline, outage and conflict stories, which can't be built from code.
2. Rehearse the cheat card and the 4-minute STAR out loud.
3. Before you say "I found" about the latency jump, make sure you can re-run that analysis yourself (item 15).

The doc is here: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md`
The memory index is here: `/Users/nvchinta/.kiro/crew/workspace/memory/projects.md`

[OPTIONS: Here are my answers to items 2, 6, 16, 17 | Make a 1-page printable version | Quiz me with 10 random questions]

### USER · 2026-11-04T19:42
Do explain how the rendering happens from the json response of getPageComponents api. i want to understand each of the part in rendering the json to the frontend. do not mention any teammates name. instead say we worked on and reviewed with the team

8. [CONFIRM] list
1. we, DigitalCentral/LaunchAcceleration/ClientX tem
2. november ending.
3. yes acs cr approval is enabled
4. will be syncing the devo with prod
5. i authored the acs brd records, but we got the config details from the feature owners
6. not important
7. yes
8. not important
9. not important

### ASSISTANT · 2026-11-04T19:49
I added the rendering walkthrough as section 4.5 of the doc and filled in your 9 answers. Section 4.5 uses no teammate names. It says "we built it and reviewed it with the team" instead. Everything in it comes from the current code.

## How the JSON becomes the screen

| Part | Code | What it does |
|---|---|---|
| 0. Build the JSON (you) | `AcsFeatureBrdConfigSource.toUIComponent` | Copies each ACS field into `UIComponent`, one to one. Children are copied the same way, so the tree stays a tree. |
| 1. Fetch and cache | `useGetPageComponents` | React Query keeps the list in sessionStorage for 10 minutes. The cache key is the BRD version, launch id, launch version and page id. |
| 2. Share | `ComponentConfigProvider` | Puts the list in React context. Every step reads the same copy, so there's only one network call. |
| 3. Translate | `buildDynamicForm` and `fromUIComponent` | Turns each JSON component into a form field. Results are grouped by `section`. |
| 4. Fill values | `buildFormSeed`, `hydrateFormValues`, `methods.reset` | Fills the form in three layers: blank, then config defaults, then saved answers. Saved answers win. `"true"` becomes a real true for toggles. |
| 5. Draw | `FeatureConfigurationStep` (you), `BrdStepForm`, `DynamicForm`, `TransformGroupFormInputsToComponents` | A switch picks each control by its type and draws it with Meridian. A group draws a box, then sends its children back through the same switch. |
| 6. React | `shouldRender` and `watch()` | Show and hide rules run again on every answer. Turning a toggle off clears its child answers, but keeps them aside in case it's turned back on. |
| 7. Check | `form.trigger()` | Runs every rule on the visible fields only. |
| 8. Save | `buildStepClientInputs`, then `UpdateLaunchInput` | Walks the same tree. Visible answers are saved under their `launchInput` key. Hidden fields are saved as `MARKED_FOR_DELETE`. |
| 9. Review | `WizardReview` | Shows the same list as a read-only table. Then come the lock, Edit as a draft, and Confirm. |

**How each JSON field is used in part 3:**

| JSON field | Becomes |
|---|---|
| `componentId` | The control type. An unknown id is skipped with no error. |
| `launchInput` | The field's name, and the key its answer is saved under |
| `validationRules` | Form rules: required, length, pattern, named validators |
| `dependentOn` | The show/hide rule |
| `children` | Nested fields, drawn inside the parent's box |
| `props.defaultValue` | The starting value (you) |
| `props.hideFromForm` | Saved, but never drawn |

**Example with `free_trial`:** the screen shows a box with a Yes/No radio. Pick Yes, and the days question appears, because `dependentOn: {freeTrial: "yes"}`. Pick "other", and a text box appears.

**The short version to say out loud:** "One JSON list decides what the client sees, what we check, and what we save. We built the shared engine and reviewed it with the team. I added config defaults and the 'tick at least one box' rule to it."

Section 4.5 also has the full JSON, a version of each part to say out loud, an error-case table, and 6 follow-up questions (R1 to R6).

## Your 9 answers, now in the doc

| # | Answer | Where it changed |
|---|---|---|
| 1 | We own the prod plan | Section 8 |
| 2 | Deadline: end of November 2026 | Q61, Q61a, S6 |
| 3 | ACS CR approval is on | Q4, Q45, picture 4.1 |
| 4 | The prod pin comes with the devo-to-prod sync | Q24, S1, section 0, section 7 |
| 5 | You wrote the ACS records, with details from feature owners | Section 0, Q57, S7, picture 4.1 |
| 6 | Not needed | Story S3 is dropped, and so is its mention on the cheat card |
| 7 | LA 2.1 still fetches `brd-inputs` | Section 0 |
| 8, 9 | Not needed | Their marks are removed |

Items 10 to 18 are still open. Item 16, a real disagreement story, matters most.

The rest of the doc still names teammates, in places like Q64, Q65c and the credit table. I can take the names out there too.

- Doc: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md`
- Memory index: `/Users/nvchinta/.kiro/crew/workspace/memory/projects.md`

These changes were made by script:

```diff
--- /Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md
+++ /Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md
@@ -28 +28 @@
-**Two stories you own:** ... For "a mistake": the marketplace-id bug (Q29), or the ORCA pinning outage in IAD only once you've filled in what you did (S3).
+**Two stories you own:** ... For "a mistake": the marketplace-id bug (Q29).
@@ -39,41 +39,41 @@
-... **[CONFIRM]** whether LA 2.1 still fetches `brd-inputs`, or now uses Kyle's static `UIComponent[]` catalog in Core Commons (Sep 2026). |
+... LA 2.1 still fetches `brd-inputs` from LADMS (confirmed). |
-| ... | Aug 28 – Sep 23, 2026 | Yes in LA **[CONFIRM]** |
+| ... | Aug 28 – Sep 23, 2026 | Used by LA |
-... and the Feature Hub configuration page with its lock, edit and confirm flow. **Shared pieces by others:** ...
+... the Feature Hub configuration page with its lock, edit and confirm flow, and the ACS BRD records themselves (details from feature owners). **Shared pieces by others:** ...
@@ -66 +66 @@
-... can be ~251x smaller. Prod pin pending. |
+... can be ~251x smaller. Prod pin comes when we sync devo to prod. |
@@ -169,2 +169,2 @@
-Feature / product owner
-   | edits records in the ACS web editor (devo -> prod)
+Feature owner gives the form details -> I write the records
+   | in the ACS web editor (approved CR required; devo -> prod)
@@ -266 +266 @@
-... ACS gives owners a web editor, devo-to-prod promotion, and optional CR approval. ...
+... ACS gives us a web editor, devo-to-prod promotion, and CR approval, which is on for our configs. ...
@@ -330 +330 @@
-... I fixed it the next day. The prod query space is the next step. ...
+... I fixed it the next day. Prod comes next, when we sync devo to prod. ...
@@ -397 +397 @@
-"Config goes to devo first and is tested in beta before prod. ACS can also require a CR. ...
+"Config goes to devo first and is tested in beta before prod. Every ACS change also needs an approved CR. ...
@@ -439 +439 @@
-"Two groups. Business teams, who fill the form to add a feature. And feature owners, who write the form in ACS. Our team owns the platform."
+"Two groups. Business teams, who fill the form to add a feature. And feature owners, who tell us what their form needs. I wrote the ACS records from their details. Our team owns the platform."
@@ -453 +453 @@
-... and the full Feature Hub flow on September 10 to 18." (Add the target date from section 8.)
+... and the full Feature Hub flow on September 10 to 18. Our deadline is the end of November 2026."
@@ -478,2 +478,2 @@
-**Q61a. Were you ever at risk of missing a date? What did you do?** (**[CONFIRM]** before using.)
-"Fill in a real example from section 8 item 2. ..."
+**Q61a. How are you protecting the deadline?**
+"Our deadline is the end of November 2026. To protect it, I kept the scope tight. I deferred the backend answer overlay, deep diffing, auto-upgrade and the old-version read path (Q63). Each is safe to defer while there's one version." (Only say you were "at risk" if that's true.)
@@ -578 +577,0 @@
-| Earn Trust (only with your own action, see S3) | ORCA pinning broke prod in IAD | S3 |
@@ -586 +585 @@
-... The ticket is resolved, and prod is next. ...
+... The ticket is resolved. Prod comes next, when we sync devo to prod. ...
@@ -591,3 +590 @@
-**S3. ORCA pinning broke prod.** (Use only after section 8 item 6 is answered ...)
-S: "In June I pinned each ORCA run ..." ... L: "Check every new dependency in every region before prod."
+**S3. (Dropped.)** The IAD outage isn't a story you tell. If asked, use Q68 and lesson 5.
@@ -600 +598 @@
-**S6. Full flow in nine days.** (**[CONFIRM]** the deadline that drove it.)
+**S6. Full flow in nine days.** (The overall deadline is the end of November 2026.)
@@ -604 +602 @@
-"Two customers: the business team filling the form, and the feature owner writing it. ... For the owner, a form change is a config change, not a ticket to us."
+"Two customers: the business team filling the form, and the feature owner who defines it. ... For the owner, a form change is a config change. I update the ACS record through an approved CR, with no code deploy."
@@ -744 +742 @@
-| ... | "Cut prod 251x" (prod pin pending) |
+| ... | "Cut prod 251x" (prod pin comes with the devo-to-prod sync) |
@@ -749,9 +749,20 @@
 ## 8. [CONFIRM] list
-1. Prod plan for Feature Hub: date, weblab dial-up, who owns the prod stack.
-2. ... 9. (old open questions)
+**Answered (2026-11-04):**
+| # | Question | Answer |
+| 1 | Who owns the Feature Hub prod plan | We do: the Digital Central / Launch Acceleration / ClientX team |
+| 2 | Deadline | End of November 2026 |
+| 3 | ACS CR approval on our configs | Yes, it's on |
+| 4 | Prod query-space pin to ANY | Not yet. It comes when we sync devo to prod. |
+| 5 | Who wrote the ACS BRD records | You did. Feature owners gave the config details. |
+| 6 | ORCA pinning outage in IAD | Not needed. S3 is dropped. |
+| 7 | LA 2.1 still fetches `brd-inputs` from LADMS | Yes |
+| 8 | Core Components 2.0 live in prod | Not needed |
+| 9 | Where the business-ownership check runs | Not needed |
+**Still open (answer only if you plan to use them):**
 10. ... 18. (unchanged, items 16 and 17 shortened)
```

```diff
--- /Users/nvchinta/.kiro/crew/workspace/memory/projects.md
+++ /Users/nvchinta/.kiro/crew/workspace/memory/projects.md
@@ -40,0 +41 @@
+Confirmed by nvchinta 2026-11-04: Feature Hub prod plan owned by the DigitalCentral/LaunchAcceleration/ClientX team; deadline end of November 2026; ACS CR approval is ON for FeatureBrdConfig/FeatureRegistryConfig; prod query-space pin to ANY not shipped yet (will come with the devo-to-prod sync); nvchinta authored the ACS BRD records, config details came from feature owners; LA 2.1 still fetches brd-inputs from LADMS GetPageComponents. Doc v4 adds section 4.5 (JSON -> screen rendering walkthrough, no teammate names). Rendering chain: useGetPageComponents -> ComponentConfigProvider -> buildDynamicForm/fromUIComponent -> 3-tier seed -> FeatureConfigurationStep -> BrdStepForm -> DynamicForm -> switch + shouldRender -> Meridian controls -> buildStepClientInputs -> UpdateLaunchInput.
```

[OPTIONS: Remove teammate names from the whole doc | Quiz me on the rendering parts | Make a 1-page printable version]

### USER · 2026-11-04T20:01
using strong action verbs, give me 1 resume bullet points for the changes with proper numbers to quantify. do not make it too long. make it in 1 sentence. https://capd.mit.edu/resources/resume-action-verbs/

### ASSISTANT · 2026-11-04T20:02
**Engineered** a config-driven BRD page that renders 16 features' forms from Amazon Config Store with zero per-feature UI code, serving ~7.5K beta form loads at 7 ms p50 server latency.

### USER · 2026-11-04T20:25
[attached_file 1] /Users/nvchinta/.kiro/crew/uploads/89868b356bba4fcfa1e784161acb7120_Resume-Power-or-Action-Verbs.pdf

### ASSISTANT · 2026-11-04T20:26
**Engineered** a config-driven BRD page that renders 16 features' forms from Amazon Config Store with zero per-feature UI code, serving ~7.5K beta form loads at 7 ms p50 server latency.

"Engineered" is in your PDF's Technical Skills list. Other verbs from the PDF that also fit:

| Verb | List |
|---|---|
| Designed | Technical |
| Built | Technical |
| Pioneered | Accomplishments |
| Spearheaded | Accomplishments |

### USER · 2026-11-05T18:19
should sound technically challenging project. and use some good english and format properly. i want to use the P99 latency for the metric consideration

### ASSISTANT · 2026-11-05T18:20
- **Engineered** a config-driven BRD rendering platform for Digital Central Feature Hub, translating Amazon Config Store schemas into versioned React forms tied to ORCA workflows, and onboarded 16 features with zero per-feature UI code at sub-500 ms P99 server latency.

The P99 is 461 ms. That's server time in beta over the last 30 days, across 4,053 requests.
