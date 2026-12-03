# Coverage map: dbrd (prep file: interview-prep/dynamic-brd.md)

P1 = project-metadata/dynamic-brd/01-dynamic-brd-part-1.md (sections 1 to 8, section 9 Flows 1 and 2). P2 = 01-dynamic-brd-part-2.md (section 9 Flows 3 to 7, sections 10 to 22). CTX = 00-context.md. GLO = glossary.md. READ = README.md.

| Prep file | Section or question | Topic in plain words | Where covered | Status |
|---|---|---|---|---|
| dynamic-brd.md | Title and header (speaker, version, review list) | Who spoke, version, how it was built | READ, CTX | skipped: ownership or coaching |
| dynamic-brd.md | Cheat card: one line | One-line summary of the project | READ, P1 section 1 | covered |
| dynamic-brd.md | Cheat card: five numbers | 16 features / 21 configs, 7,500 loads, 7 ms and 35 ms, 540 launches, 251x | P1 section 1; P2 section 17.1, 17.4 | covered |
| dynamic-brd.md | Cheat card: three decisions, three honest gaps, two stories | Reuse API, two tables, error not fallback; gaps; ANY and versioning stories | P2 sections 18, 19; P2 Flow 3, Flow 7 | covered |
| dynamic-brd.md | 0. Read this first (ownership table) | Who built which piece, dates, prod status | CTX section 4 (dates and status only); P2 section 20 | skipped: ownership or coaching |
| dynamic-brd.md | 0. Read this first: pieces and prod status | Page-components API, launch BRD, form engine, feature adoption, bundle onboarding, and which are live | CTX sections 2, 4, 6; P1 sections 1, 5.4, 5.6 (bundle onboarding); P2 sections 17.2, 17.3 | covered |
| dynamic-brd.md | 0. Your CRs, in order (table) | Dated list of changes: pinning, provider, version param, version at start, routing, render and save, feature detail version, lock, edit, gates, marketplace fix, URL clean-up, select systems, defaults, required group, ANY | P2 section 20 timeline; P1 flows 2, 3, 4, 7; P2 section 16 | covered |
| dynamic-brd.md | 0. Also built before: multi-step dashboard, review confirmation, routing | Earlier launch pages | P2 section 20 | covered |
| dynamic-brd.md | 0. Three honest points | Not in prod then, one version only, prod numbers belong to the launch BRD | P1 section 1; P2 sections 17.2, 17.3, 19 | covered |
| dynamic-brd.md | 0. Suggested resume bullets | Two resume bullets | READ | covered |
| dynamic-brd.md | 1. Words you will use | Glossary | GLO; P1 intro | covered |
| dynamic-brd.md | 2. The 60-second version | Short summary | P1 section 1 | covered |
| dynamic-brd.md | 3. STAR: Situation | Portal, launch workflow, launch BRD dynamic, 28 features planned | CTX sections 1, 2; P1 sections 1, 2 | covered |
| dynamic-brd.md | 3. STAR: Task | Goals: config only, stable submitted forms, version match | P1 sections 2, 3 | skipped: ownership or coaching |
| dynamic-brd.md | 3. STAR: Action | Config source, versioning, the page | P1 sections 5, 9; P2 section 18 | covered |
| dynamic-brd.md | 3. STAR: Result | 16 features, 7,500 loads, 7 ms and 35 ms, 540 launches, not in prod, one version | P1 section 1; P2 section 17 | covered |
| dynamic-brd.md | 3. STAR: Lessons learned (5) | Version contract, config-driven needs code, config store limits, clear error, check dependencies per region | P2 section 21 | covered |
| dynamic-brd.md | 4.1 The picture | Full architecture diagram | P1 section 5.2 | covered |
| dynamic-brd.md | 4.2 What a config record looks like | Free trial record and how to say it | P1 sections 6.2, 6.4 | covered |
| dynamic-brd.md | 4.3 One request, step by step | 8-step request flow | P1 Flow 2 hops 1 to 11 | covered |
| dynamic-brd.md | 4.4 Two BRD flavours, one renderer | Comparison table | P1 section 5.4 | covered |
| dynamic-brd.md | 4.5 Short version and the picture | Spoken-length rendering path, nine-stage picture | P1 Flow 2 (short walkthrough and diagram) | covered |
| dynamic-brd.md | 4.5 What the browser gets | Wire JSON for free trial | P1 section 6.5 | covered |
| dynamic-brd.md | 4.5 Part 0 Before the JSON: the back end builds it | Config record to UI component mapping | P1 Flow 2 hop 4 steps 18, 19; section 6.2 | covered |
| dynamic-brd.md | 4.5 Part 1 Fetch and cache | Data hook, cache key, 10 minutes | P1 Flow 2 hop 3; P2 Flow 5 | covered |
| dynamic-brd.md | 4.5 Part 2 Share it with every step | Config context provider | P1 Flow 2 hop 5 step 21 | covered |
| dynamic-brd.md | 4.5 Part 3 Translate JSON to form fields | Form builder, field translator, field table | P1 Flow 2 hop 6 | covered |
| dynamic-brd.md | 4.5 Part 4 Fill in the values | Three layers: blank, defaults, saved | P1 Flow 2 hop 5 steps 22, 23 | covered |
| dynamic-brd.md | 4.5 Part 5 Draw | Configuration step, form step, dynamic form, switch, controls, design system | P1 Flow 2 hop 7 | covered |
| dynamic-brd.md | 4.5 Part 6 React to answers | watch, dependent-on, visible-when, toggle | P1 Flow 2 hops 7 (step 33), 8 | covered |
| dynamic-brd.md | 4.5 Part 7 Check | Form trigger, rules, required group | P1 Flow 2 hop 9 step 41 | covered |
| dynamic-brd.md | 4.5 Part 8 Save | Save-payload builder, update, delete marker | P1 Flow 2 hop 9 steps 42 to 50 (update processor steps 45 to 48) | covered |
| dynamic-brd.md | 4.5 Part 9 Review, lock and confirm | Review table, lock, edit draft, confirm | P1 Flow 2 hops 10, 10b, 11, 11b | covered |
| dynamic-brd.md | 4.5 When something goes wrong | Loading, error, empty, unknown id, save failure | P1 Flow 2 (error table) | covered |
| dynamic-brd.md | 4.5 R1 | Why React Hook Form | P1 Flow 2 after hop 7 | covered |
| dynamic-brd.md | 4.5 R2 | Why translate JSON first | P1 Flow 2 after hop 7 | covered |
| dynamic-brd.md | 4.5 R3 | How to add a control type | P1 Flow 2 hop 7 control table | covered |
| dynamic-brd.md | 4.5 R4 | Why check visibility twice | P1 Flow 2 (short walkthrough section) | covered |
| dynamic-brd.md | 4.5 R5 | How it stays fast | P1 Flow 2 (performance of the browser path); P2 section 12 | covered |
| dynamic-brd.md | 4.5 R6 | How rendering is tested | P1 Flow 2 (performance paragraph); P2 section 13 | covered |
| dynamic-brd.md | 5 Question bank intro | Answer style note | none needed | skipped: ownership or coaching |
| dynamic-brd.md | 5.1 Q1 | Why server-driven UI | P1 sections 2, 3; P2 section 18 D1 | covered |
| dynamic-brd.md | 5.1 Q2 | Why reuse the page-components API | P2 section 18 D2 | covered |
| dynamic-brd.md | 5.1 Q3 | How the API picks a provider; page-id caveat | P1 Flow 2 hop 4 step 16; P2 section 18 (provider paragraph) | covered |
| dynamic-brd.md | 5.1 Q4 | Why a config store and not DynamoDB | P2 section 18 D3 | covered |
| dynamic-brd.md | 5.1 Q5 | Data model of one field | P1 sections 6.2, 6.3 | covered |
| dynamic-brd.md | 5.1 Q6 | Why one page id per feature | P2 section 18 (other decisions) | covered |
| dynamic-brd.md | 5.1 Q7 | Where logic lives | P2 section 18 (where logic lives) | covered |
| dynamic-brd.md | 5.1 Q8 | How the BRD connects to the workflow | P2 Flow 4 | covered |
| dynamic-brd.md | 5.1 Q9 | Design patterns | P2 section 18 (patterns used) | covered |
| dynamic-brd.md | 5.1 Q10 | Draw the system | P1 section 5.2 | covered |
| dynamic-brd.md | 5.2 Q11 | How a UI component becomes a React component; unknown id gap | P1 Flow 2 hops 6, 7; P2 sections 10, 19 | covered |
| dynamic-brd.md | 5.2 Q12 | Conditional fields: dependent-on and visible-when | P1 Flow 2 hop 8; section 6.3 | covered |
| dynamic-brd.md | 5.2 Q13 | Answers in a hidden field | P1 Flow 2 hop 9 step 42 | covered |
| dynamic-brd.md | 5.2 Q14 | Pre-filling a started form; backend overlay TODO | P1 Flow 2 hop 5 steps 22, 23; P2 section 19 | covered |
| dynamic-brd.md | 5.2 Q15 | Validation; required group | P1 Flow 2 hops 6, 9 | covered |
| dynamic-brd.md | 5.2 Q16 | UI stack | CTX section 5 | covered |
| dynamic-brd.md | 5.2 Q17 | Caching the page config | P2 Flow 5 | covered |
| dynamic-brd.md | 5.2 Q18 | Errors and loading; no static fallback | P1 Flow 2 hop 7; P2 section 10 | covered |
| dynamic-brd.md | 5.2 Q19 | Read-only review | P1 Flow 2 hop 10 step 51 | covered |
| dynamic-brd.md | 5.2 Q20 | Frontend tests | P2 section 13 | covered |
| dynamic-brd.md | 5.3 Q21 | Back-end walk through | P1 Flow 2 hop 4 | covered |
| dynamic-brd.md | 5.3 Q22 | Fast and fresh reads | P2 Flow 5; P2 section 12 | covered |
| dynamic-brd.md | 5.3 Q23 | Config lookup keys | P1 sections 6.1; P2 section 18 | covered |
| dynamic-brd.md | 5.3 Q24 | The country ANY change | P2 Flow 7; P2 section 16 | covered |
| dynamic-brd.md | 5.3 Q25 | Why code first then query space | P2 Flow 7 | covered |
| dynamic-brd.md | 5.3 Q26 | Errors on the API | P1 section 7; P2 section 10 | covered |
| dynamic-brd.md | 5.3 Q27 | Metrics and alarms | P2 section 15 | covered |
| dynamic-brd.md | 5.3 Q28 | Feature launch picks its workflow | P1 Flow 2 hop 1; P2 Flow 4 | covered |
| dynamic-brd.md | 5.3 Q29 | Marketplace-id bug | P2 section 16 | covered |
| dynamic-brd.md | 5.3 Q30 | Config sizes | P1 section 6.4 | covered |
| dynamic-brd.md | 5.4 Q31 | Why version | P2 Flow 3 | covered |
| dynamic-brd.md | 5.4 Q32 | How versioning works | P2 Flow 3 | covered |
| dynamic-brd.md | 5.4 Q33 | Why not a hash | P2 section 18 | covered |
| dynamic-brd.md | 5.4 Q34 | Why drop the DynamoDB snapshot table | P2 section 18 D6 | covered |
| dynamic-brd.md | 5.4 Q35 | When the version is locked | P2 Flow 3 | covered |
| dynamic-brd.md | 5.4 Q36 | How edits work | P1 Flow 2 hops 11, 11b | covered |
| dynamic-brd.md | 5.4 Q37 | Why re-run the whole workflow | P1 Flow 2 hops 11, 11b | covered |
| dynamic-brd.md | 5.4 Q38 | Workflow context pinning | P2 Flow 4 | covered |
| dynamic-brd.md | 5.4 Q39 | Is old-version rendering working | P2 Flow 3; P2 section 19 | covered |
| dynamic-brd.md | 5.4 Q40 | Detecting breaking config changes | P2 Flow 3 | covered |
| dynamic-brd.md | 5.5 Q41 | Latency target and result | P2 section 12 | covered |
| dynamic-brd.md | 5.5 Q42 | How the compliance call was found to be slow | P2 Flow 6 | covered |
| dynamic-brd.md | 5.5 Q43 | Server-side rendering suggestion | P2 Flow 6; P2 section 18 D11 | covered |
| dynamic-brd.md | 5.5 Q44 | If the config store is down | P2 Flow 5 | covered |
| dynamic-brd.md | 5.5 Q45 | Bad config published | P2 section 10; section 16 | covered |
| dynamic-brd.md | 5.5 Q46 | Why no static fallback | P2 section 10; section 18 D10 | covered |
| dynamic-brd.md | 5.5 Q47 | Scaling to 500 features | P2 section 12 | covered |
| dynamic-brd.md | 5.5 Q48 | Two people editing at once | P1 Flow 2 hop 10 step 59; P2 section 10 | covered |
| dynamic-brd.md | 5.6 Q49 | How it is deployed | P2 section 14 | covered |
| dynamic-brd.md | 5.6 Q50 | Back-end testing | P2 section 13 | covered |
| dynamic-brd.md | 5.6 Q51 | Local testing | P2 section 13 | covered |
| dynamic-brd.md | 5.6 Q52 | Feature flag | P2 section 14 | covered |
| dynamic-brd.md | 5.7 Q53 | What data is in a BRD | P1 section 6.6 | covered |
| dynamic-brd.md | 5.7 Q54 | Where it is stored | P1 section 6.6 | covered |
| dynamic-brd.md | 5.7 Q55 | Data and traffic volume | P2 section 12 | covered |
| dynamic-brd.md | 5.7 Q56 | Who can see and change it | P2 section 11 | covered |
| dynamic-brd.md | 5.8 Q57 | Users | P1 section 4; P2 section 17 | covered |
| dynamic-brd.md | 5.8 Q58 | Out of scope | P1 section 3 | covered |
| dynamic-brd.md | 5.8 Q59 | How requirements changed | P2 section 18 | covered |
| dynamic-brd.md | 5.8 Q60 | How success is known | P1 section 4; P2 section 17 | covered |
| dynamic-brd.md | 5.9 Q61 | Deadline | CTX section 3 (why the work existed and the deadline); P2 section 19 | covered |
| dynamic-brd.md | 5.9 Q62 | Estimates | P2 section 12 | covered |
| dynamic-brd.md | 5.9 Q63 | What was cut to ship | P2 section 19 | covered |
| dynamic-brd.md | 5.10 Q64 | Who the work was done with | CTX section 3 | skipped: ownership or coaching |
| dynamic-brd.md | 5.10 Q65 | Working with a shared engine in parallel | P2 section 18 (shared engine paragraph) | covered |
| dynamic-brd.md | 5.10 Q65a | Working with another team (config-store ticket) | P2 Flow 7; P2 section 16 | covered |
| dynamic-brd.md | 5.10 Q65b | Handling design review feedback | P2 section 21 item 9 | covered |
| dynamic-brd.md | 5.10 Q65c | Splitting work on the same page | P2 section 12 | covered |
| dynamic-brd.md | 5.10 Q61a | Protecting the deadline | P2 section 19 | covered |
| dynamic-brd.md | 5.11 Q66 | Changing a mind after pushback (static fallback) | P2 section 10, 18 D10 | covered |
| dynamic-brd.md | 5.11 Q67 | Simplifying a design after feedback | P2 section 18 D6; section 21 | covered |
| dynamic-brd.md | 5.11 Q68 | Doing it differently | P2 section 21 | covered |
| dynamic-brd.md | 5.11 Q69 | Dive deep example | P2 Flow 7 | covered |
| dynamic-brd.md | 5.11 Q70 | Fixing something in the shared engine | P2 section 21 item 2; P1 Flow 2 hop 6 step 28 | covered |
| dynamic-brd.md | 5.12 Q71 | JSON Schema and form libraries | P2 section 18 (other decisions) | covered |
| dynamic-brd.md | 5.12 Q72 | Biggest risk in the design | P2 section 19 item 2 | covered |
| dynamic-brd.md | 5.12 Q73 | Two more months | P2 section 19 | covered |
| dynamic-brd.md | 5.13 Q74 | Page-id list per container | P1 Flow 2 hop 4 step 16; P2 section 19 item 9 | covered |
| dynamic-brd.md | 5.13 Q75 | Pointer moves before the record arrives | P2 section 10 | covered |
| dynamic-brd.md | 5.13 Q76 | visible-when or collection from config | P1 section 6.3; P2 section 19 item 5 | covered |
| dynamic-brd.md | 5.13 Q77 | Unknown types dropped | P2 sections 10, 19 | covered |
| dynamic-brd.md | 5.13 Q78 | Different forms per product type | P1 section 6.1 (forms per product type); P2 section 17.2 | covered |
| dynamic-brd.md | 5.13 Q79 | Double-click on Save or Confirm | P1 Flow 2 hop 10 step 57; P2 section 10 | covered |
| dynamic-brd.md | 5.13 Q80 | Staleness across caches | P2 Flow 5 | covered |
| dynamic-brd.md | 5.13 Q81 | Containers with different snapshots | P2 Flow 5 | covered |
| dynamic-brd.md | 5.13 Q82 | Knowing forms fail in production | P2 section 15 | covered |
| dynamic-brd.md | 5.13 Q83 | Cold start and snapshot size | P2 section 12 | covered |
| dynamic-brd.md | 5.13 Q84 | Cost | P2 section 12 | covered |
| dynamic-brd.md | 5.13 Q85 | No integration tests in the pipeline | P2 section 13 | covered |
| dynamic-brd.md | 5.13 Q86 | Testing a config | P2 section 13 | covered |
| dynamic-brd.md | 5.13 Q87 | Accessibility | P2 section 11 | covered |
| dynamic-brd.md | 5.13 Q88 | Localization | P2 section 11 | covered |
| dynamic-brd.md | 5.13 Q89 | Moving the launch BRD onto the config store | P1 section 5.5 | covered |
| dynamic-brd.md | 5.13 Q90 | Empty version means latest, code passes null | P2 Flow 3; P2 section 10 | covered |
| dynamic-brd.md | 5.13 Q91 | Two versions: launch and BRD | P1 section 6.6 | covered |
| dynamic-brd.md | 5.13 Q92 | Pointer moves while a client fills the form | P2 Flow 3 | covered |
| dynamic-brd.md | 5.13 Q93 | Unknown page id is a 5xx | P1 section 7; P2 section 10 | covered |
| dynamic-brd.md | 5.14 LP table and stories S1 | The ANY migration story | P2 Flow 7; P2 section 16 | covered |
| dynamic-brd.md | 5.14 S2 | Versioning simplified | P2 section 18 D6; section 21 | covered |
| dynamic-brd.md | 5.14 S3 | Dropped story | none | skipped: ownership or coaching |
| dynamic-brd.md | 5.14 S4 | Static fallback change of mind | P2 section 10, 18 D10 | covered |
| dynamic-brd.md | 5.14 S5 | The required-group rule | P1 Flow 2 hop 6; P2 section 21 | covered |
| dynamic-brd.md | 5.14 S6 | Full flow in nine days | P2 sections 12, 21 | covered |
| dynamic-brd.md | 5.14 S7 | Customer obsession: lock, edit as draft, config defaults | P1 Flow 2 hops 5, 10, 11 | covered |
| dynamic-brd.md | 6.1 Decision log D1 to D15 | Fifteen decisions | P2 section 18 | covered |
| dynamic-brd.md | 6.2 Notes worth knowing cold | Two versions, wire model richer, booleans as strings, metadata stub, null version, unknown ids, memoized ids, cache key, delete markers, three form systems, snapshot packages, cross-account access | P1 sections 5.5, 6.3, 6.6, 8; Flow 2; P2 sections 10, 19 | covered |
| dynamic-brd.md | 6.3 Known gaps | Eight gaps | P2 section 19 | covered |
| dynamic-brd.md | 7 Metrics intro | Source and method of the metrics | P2 section 17 | covered |
| dynamic-brd.md | 7.1 Feature Hub BRD in beta | Loads, shares, latency, misses, creates, other calls, miss causes, caveats | P2 sections 17.1, 16 | covered |
| dynamic-brd.md | 7.2 Prod: not live | Zero loads and creates | P2 section 17.2 | differs: see section 22 |
| dynamic-brd.md | 7.3 The shared path in prod | Two latency tables, 499K total, alarms, why latency jumped | P2 section 17.3; P2 Flow 6 | covered |
| dynamic-brd.md | 7.4 Config and code numbers | Config, code and estimate numbers | P2 section 17.4 | differs: see section 22 |
| dynamic-brd.md | 7.5 Which numbers to say | Safe wording of numbers | P2 section 17.5 | covered |
| dynamic-brd.md | 8 CONFIRM list | Answered and open questions | P1 section 9 (open items recorded as not settled); P2 section 22 | skipped: ownership or coaching |
| dynamic-brd.md | 9 Sources | Source list and people | none (internal names) | skipped: ownership or coaching |
| dynamic-brd.md | 10 Review log | History of the review rounds | none | skipped: ownership or coaching |

## Fix round 3 additions (no new prep rows)

| Prep reference | Topic | Where covered | Status |
|---|---|---|---|
| 4.5 Part 9, 4.3 steps 3 to 8 | Dashboard stages, completion, unlock, landing rules | 01-dynamic-brd-part-1.md section 9 Flow 2 hop 5 steps 24 to 24g | covered |
| 4.5 Part 6, Q76 | Six visible-when operators and unset rule | part 1 hop 6 table, steps 33 and 38 | covered |
| 4.1, 4.3 step 7 | Select systems seed, payload, request, result | part 1 select-systems rows a to f | covered |
| Q79, S1 | Duplicate-launch rule and launch source | part 1 hop 1 step 4, section 7; part 2 section 10, section 20 | covered |
| Q24, S1, 7.4 | BRD snapshot 505 and 1 rows | part 1 hop 0 step 6; part 2 Flow 7 step 1, section 17.4 | covered |
