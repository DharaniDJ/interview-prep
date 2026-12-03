# Review round 3: dbrd (Dynamic BRD)

Reviewer: a separate agent (not the writer, not the round 1 or round 2 reviewer). P1 = 01-dynamic-brd-part-1.md. P2 = 01-dynamic-brd-part-2.md. CTX = 00-context.md. READ = README.md. GLOS = glossary.md.

Read in full: RULES.md, the prep file (all sections, all questions Q1 to Q93, S1 to S7, D1 to D15), README, CTX, P1, P2, GLOS, term-map, review and response files of rounds 1 and 2.

Live checks, all read-only, in local clones under /Volumes/workplace (git log, git show, git branch --contains, file reads; no fetch, no AWS call, no sign-in):
- Launch data service: origin/mainline log, the November 3 and November 10, 2026 commits, the config-store source test.
- Workflow library: origin/mainline log.
- Task-type listeners package: which branches hold the December 1 catch change and the November 12 and 14 changes.
- Feature adoption website: origin/mainline log, the dashboard controller and step generator, the select-systems step, the confirm hook, the page-components hook.
- Shared form engine and commons library (branch 2.0, dated November 3): id map, form builder, field translator, hydrate step, visibility parser, draw switch, the select-systems payload builder.
- Service model: the comparison operators and the date they were added.
- The cached offline snapshot package of the BRD table (stage version 4, dated October 21, 2026).

## Counts

| Item | Count |
|---|---|
| Open questions, must | 5 |
| Open questions, should | 8 |
| Open questions, total | 13 |
| Rule violations | 1 |
| Earlier questions (round 2, 13): resolved | 10 |
| Earlier questions (round 2): partly | 3 |
| Earlier questions (round 2): not resolved | 0 |
| Round 1 items still "not recorded" in the response files | 2 (R1-07, R1-42), both confirmed after a new search |

Checks run:
- Lint: `lint_metadata.py --line dbrd` over the folder printed 0 violations.
- number_coverage.py: 16 of 299 prep figures missing. All 16 are section references (4.5, 5.13, 5.14, 7.1, 7.3, 4.1, 2.1) or "150 words". No figure that matters is missing.
- Labels: the strings "not recorded", "design detail", "[", "CONFIRM", "verified" and "made up" do not appear in README, CTX, P1, P2 or GLOS (grep). One unsourced guess ("likely") is in P2 section 22 (R3-11).
- README names both part files (rows 3 and 4 of its file table). The parts agree with each other on every shared figure I compared (16 features and 21 configs; 17 DAG files; 7,466 loads; 175 misses; 499,105 calls; 948 and 1,052 tests; 100,000 limit; 10 minutes and 60 seconds). One rounding difference is R3-12.
- Names, aliases, logins: grep for the names in the term map and for every person named in the prep file found none in DELIV. No "I", "you", "my", "we" or "our" in DELIV. No coaching text (how to say, interview, bar-raiser).
- Prep walk: every section, every question and every table was read against P1, P2, CTX and GLOS. 30 or more prep items were checked against the DELIV text itself, not only the map: 4.1 diagram, 4.2 record, 4.3 steps 1 to 8, 4.4 table, 4.5 parts 0 to 9 and R1 to R6, Q71 to Q93, S1, S2, S5 to S7, D1 to D15, 6.2 notes, 6.3 gaps 1 to 8, 7.1 to 7.4 tables. Every one is answerable from the metadata. Nothing from the prep file is missing outright.

## Rendering path, hop by hop, against live code

| Hop | Job, input, output, rule present? | Matches live code? | Result |
|---|---|---|---|
| 0 Publish | Yes (6 steps) | Matches the round 2 check. BRD table snapshot read again: see R3-05 | R3-05 |
| 1 Details to workflow start | Yes (5 steps) | Create path changed on origin/mainline on November 3 and November 10, 2026: the workflow-name lookup no longer takes a country; a duplicate-launch rule and a launch source now apply | R3-02, R3-08, R3-13 |
| 2 Dashboard | Yes | Matches the website controller | ok |
| 3 Fetch and cache | Yes | Matches the page-components hook (10-minute TTL) | ok |
| 3b Gateway | Yes | Model facts given in round 2; the authorizer's own checks are in no available package | ok |
| 4 Back end | Yes (steps 14 to 20) | Matches the config-store source test (one to one mapping, props as strings, children recursive) | ok |
| 5 Provider state, seed, wizard | Step 24 is thin | The live wizard has more stages and gating rules than step 24 states | R3-01 |
| 6 Translate | Yes (steps 25 to 29) | Matches the form builder, field translator and hydrate step. Visible-when operators differ | R3-03 |
| 7 Draw | Yes (steps 30 to 35) | Matches the switch. The draw step also shows a flag beside fields the BRD extraction left for the business, which no hop mentions | R3-06 |
| 8 Client edits | Yes | Matches, except the operator list and the unset rule of the visible-when rule | R3-03 |
| 9 Save | Yes (steps 41 to 50) | Routing rules checked in round 2 | ok |
| Select systems | Rows a to c | Live step has more rules than rows a to c: seed rule, payload rules, request shape, version rule, toasts | R3-04 |
| 10 Review, confirm, lock | Yes (steps 51 to 59) | Step 54: three of the added keys are conditional; no mention of the "still being set up" stop | R3-07 |
| 10b Event to workflow | Yes (steps 60 to 67) | Settings checked in round 2 | ok |
| 11 Edit: clone | Yes | Matches | ok |
| 11b Edit restart | Yes (steps 73 to 78) | The December 1, 2026 catch change is still on the listener package's local main branch only, not on origin/mainline, so describing it as "planned, not on the shared main line" is correct. Step 76 is vague about the task-tracker handler | R3-09 |

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R3-01 | must | P1 Flow 2 hop 5 step 24 | 4.5 Part 9; Q47 to Q50; 4.3 steps 3 to 8 | Step 24 lists four steps (feature configuration, select systems, review, onboarding) and one completion rule. The live dashboard generator and controller (identical on the local main branch and origin/mainline) have five stages: "feature requirements" (holding the nested "feature configuration" step), "select systems", "review", "onboarding" and "launch". Select systems is always on for feature launches. Later stages sit in the main list only once reachable and wait in a collapsed "upcoming" group until then. Unlock rules: select systems opens when the configuration is saved; review opens when select systems is confirmed (or the configuration is saved when select systems is off); onboarding opens when the review is submitted; launch opens when onboarding is complete. The requirements steps are disabled after the review is submitted, except while an edit draft is open. Completion is not "any key has a saved answer": an answer counts only if it is a non-blank string; the configuration counts as saved when one declared key is answered, or when the review is submitted; the review counts as submitted when the confirmation key is "true" or the BRD intake task is in a settled state (success, success while paused or skipped); select systems counts as complete when its confirmation key is "true" or the review is submitted; onboarding and launch follow the launch status. The step the client lands on is picked by walking back from the end: launched, then onboarding complete, then review submitted (to onboarding), then configuration saved (to select systems when not complete, else review), else the configuration. The controller waits for the config keys and the saved answers before it picks the step. A status flipped by an optimistic override clears when a fresh summary reflects it. Which of these does the metadata state? | Replace step 24 with numbered steps (inputs, output, rule) for the five stages, the unlock rules, the completion rules and the landing-step rule, in plain words |
| R3-02 | must | P1 Flow 2 hop 1 step 4; section 7 (get business launches); P2 section 10 (Idempotency), Flow 4 | Q79; 4.3 step 2 | The text says a feature launch "is written with a uniqueness key, so a duplicate create fails". Two changes on origin/mainline of the launch data service (both dated November 10, 2026) say more: (1) feature launches now carry their own launch source ("feature hub"), apart from the launch workflow platform's source; the business launch list adds the feature launches to a platform request only when the feature flag is on; the select-systems provider reads the task catalog under the launch's own source; the storage-event listener accepts launch files that start with that source. (2) Creating a feature launch is rejected as a duplicate (a duplicate-onboarding error) when the same business already has a launch of the same feature id with overlapping country codes; the existing-launch count is now filtered by feature id. The first rule was written for platform launches only. What is the exact duplicate rule and the source rule? | State both rules in hop 1 step 4, section 7 and section 10 (idempotency row), with the date, and replace the vague "uniqueness key" sentence. Add one row to section 20 |
| R3-03 | must | P1 Flow 2 hop 8 steps 37 and 38; hop 6 field table | 4.5 Part 6; Q76 | Step 38 says the visible-when rule has "the operators equals, not equals, in and greater than". The service model lists six: equals, not equals, in, is defined, greater than and less than (added with the tree on August 28, 2026). The draw switch also says the tree wins over dependent-on, and that an unset field is judged by the operator ("reveal when off" is written as not-equals), while dependent-on treats unset as false. A group whose children are all unknown or malformed is dropped, and the field falls back to dependent-on. Step 38 and the field table do not state these rules. | Correct the operator list to six, state the unset rule per mechanism and the fall-back rule |
| R3-04 | must | P1 Flow 2 select-systems table rows a to c | 4.1; 4.3 step 7; Q (select systems) | Reopens R2-09 (answer keys, empty-selection value) and the R1-11 deferral: the website and the commons builder answer them. Live behaviour: (a) the toggle "customize my tasks" is seeded on once, when the launch is already marked required or already holds a saved selection; later refreshes do not overwrite the client's choice. (b) Save asks the shared builder for three things: the inputs, the selected tasks and the selective flag. The inputs are always two keys: the selective-systems confirmation key set to "true" and the selective-systems-required key set to "true" or "false". Selected tasks are sent only when the toggle is on. The tasks are a map of group to task ids; a selected task also pulls in its optional dependencies; a disabled group keeps only its required tasks (or drops out); an enabled group with nothing chosen is kept as an empty list. The selective flag is true only when the toggle is on and the count chosen differs from the count of selectable tasks; it stays undefined (not false) when the toggle was never touched. (c) The request merges the launch's existing answers with those two keys, and sends the selected tasks, the flag and the version (the launch's own version, else the URL version, else "1.0"). (d) On success the step marks itself complete, shows a success toast and moves to review; on error it shows a warning toast and stays. The task execution later writes a skipped record for any task absent from the map. So the empty-selection value is "toggle off: no selected tasks, required = false". Which of this does the metadata state? | Rewrite rows a to c as numbered steps with input, output and rule, including the skipped-task effect and the toggle-off case |
| R3-05 | must | P1 Flow 2 hop 0 step 6; P2 Flow 7 step 1, section 17.4, section 22 | Q24; S1; 7.4 | R1-35 and R2-06 said the BRD table's own query counts are in no source. A cached copy of the BRD table's offline snapshot exists (stage version 4, October 21, 2026, one record: free trial for the wallet product type, version 1.0). Its hierarchical query file has 505 rows for that single record, one per business-country value, and the country values are 505 distinct codes (two-letter and three-letter codes both). Its plain query file has 1 row (country ANY). So the multiplier on the BRD table was 505 per record, against 251 per record in the registry table. The text says "about 251 times" for both tables and says the BRD table "was over 100,000" without a count. 21 records times 505 is 10,605, still below 100,000, so the limit must count something other than built rows. What is the multiplier on the BRD table, which figure ("about 251" or 505) does the ticket's claim rest on, and what does the 100,000 limit count? | Add the 505-row and 1-row figures with date, record count and meaning to Flow 7 step 1 and section 17.4; say which table each ratio belongs to (251 times fewer for the registry table, 505 per record for the BRD table in that snapshot); keep "what the 100,000 limit counts" as not recorded only if no source states it, and say it in plain words in section 22, not as a label |
| R3-06 | should | P1 Flow 2 hop 7 steps 32 and 33; section 5.1; hop 4 | 4.5 Part 5 | The draw loop and the switch call a hook that looks up a flag for each launch input key and draws it beside the field's heading or label. Standalone tables flagged this way get the flag beside the step description. The flag marks a field the BRD extraction left for the business. The launch data service also has a BRD extraction trigger (storage-event driven, added October 6, 2026) and a "prefill new launches from the business's existing launches" change (October 7, 2026). None of this is in DELIV or in the prep file. Is this part of the rendering path, and what does the flag show? | Add one rule to step 33 (what the flag is, where it appears, what sets it) or state in step 33 that it appears only for platform launches, using the code |
| R3-07 | should | P1 hop 10 step 54 | 4.3 step 7 | Step 54 says the confirm call "adds three keys". In the hook, only the confirmation key is always added; the submitter, the summary link and the document-hub link are added only when they have a value. The hook also rebuilds the answers with the save-payload builder, and stops before the call when no workflow execution id exists: it returns "Your launch is still being set up. Wait a few seconds and confirm again." Also the failure paths in step 59 are two kinds (a validation exception and an invalid-input exception, the second also evicting the cached components). | Reword step 54 to say which key is always added and which are conditional, and add the "still being set up" stop to the failure paths |
| R3-08 | should | P1 Flow 2 hop 1 step 3; P2 Flow 4 step 1, Flow 7 steps 2 and 4 | Q8; S1 | The launch input creator's workflow-name lookup (November 3, 2026) takes only the feature id and the product type; it no longer reads a country or demands a country in the marketplace metadata. Flow 4 step 1 says "(country ANY)". Flow 7 step 4 says the shared registry reader sends ANY. Which lookup takes no country and which sends ANY? | Say in Flow 4 step 1 and hop 1 step 3 that the create path's lookup has no country key, and keep ANY for the page and detail lookups |
| R3-09 | should | P1 Flow 2 hop 11b step 76 | Q36 to Q38 | Step 76 lists handlers "by type: ticket, task tracker, approval, default" and does not say what the task-tracker handler does. On the listener package's main line (November 12, 2026) a launch edit that cancels a task-tracker task closes that task. A November 14, 2026 change that skips edit messages for agent-planned launches is on another branch, not on the main line, so it must not be described as current. What does each handler do on an edit? | State one rule per handler (ticket resolved, approval cancelled, tracker task closed, default nothing), with the November 12 date for the tracker one |
| R3-10 | should | P1 Flow 1 steps 10 and 11 | 4.5; 4.4 | The launch BRD wizard step hook is still described only as "one wizard step per section; with no config the dashboard falls back to the commons config". The launch website source is not on this machine (the local clone holds only the shared app and chatbot component packages), so the step order and the section-to-step map are still not in any source I could read. Does a source exist (the research store names the hook)? | Search the research trace for the hook's file text and the section list, or keep the statement as it is (it makes no claim beyond the source) and say nothing more |
| R3-11 | should | P2 section 22, row "Launch BRD components" | Q10; 7.4 | "the rest likely comes from product overrides and compliance fields" is a guess, and rule 3.4 allows facts only. The base JSON size (1,529 characters, 4 sections) and the design doc figure (42 components, 12 templated fields, 7 sections) are both sourced. | Remove the guess; list the two figures only |
| R3-12 | should | P2 section 10 (Bad config published) and section 17.1 | Q82; 7.1 | Section 10 says the 175 misses were "about 2% of feature form loads". Section 17.1 says 2.3% (175 of 7,466 loads is 2.34%). | Use one figure, 2.3%, in both places |
| R3-13 | should | P1 Flow 2 hop 1 steps 1 and 2 | 4.3 steps 1 and 2 | The feature adoption website (origin/mainline, November 3, 2026) changed the details page and the launch date step: the details page shows the registry description, display names for product types and the registry insight; the date picker disables the next two months. These rules shape step 1 and step 2 inputs. Is the two-month rule part of the create path (does the back end enforce it)? | Add the two display rules to hop 1 and say whether the back end checks the date, from the code |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| GLOS:37 | `Bundle ("D+P")` | 4.6: an internal product abbreviation. The round 2 fix changed P1 and left the glossary row. Write "Bundle product" |

Lint printed 0 violations because the string is not in the forbidden list; add it to extra-terms.txt so the lint sees it.

## Earlier questions

| ID | Status | Note |
|---|---|---|
| R2-01 | resolved | Steps 61 and 78 now agree (errors rethrown; retry; dead-letter queue). The December 1, 2026 catch change is in the listener package's local main branch only; origin/mainline does not hold it. The "planned change" note is correct |
| R2-02 | resolved | Hop 2 step 7 matches the key in hop 3 step 9 and Flow 5 |
| R2-03 | resolved | Steps 74 and 74a to 74d are present, each with input, output and rule; Flow 3 step 4 and Flow 4 point to them |
| R2-04 | resolved | Gateway facts are in hop 3b, section 7 and P2 section 11. The authorizer's inner checks stay unrecorded and are not claimed |
| R2-05 | resolved | 13 registry attributes listed; 272 and 212 explained |
| R2-06 | partly | Registry counts are in. The BRD table counts are now answerable (R3-05) |
| R2-07 | resolved | 17 ids and 15 types, with the November 4 date. The local engine copy (November 3) has 16 ids, which matches the "before November 4" statement |
| R2-08 | resolved | Step 60b and the diagram show both queues |
| R2-09 | partly | Answerable from code (R3-04) |
| R2-10 | resolved | Day-level dates only; clock times left out |
| R2-11 | partly | The feature adoption wizard is answerable from code (R3-01). The launch BRD wizard is not (R3-10) |
| R2-12 | resolved | Flows 4, 5 and 6 each have a text diagram |
| R2-13 | resolved | Row reworded |
| Round 2 violations (3) | resolved | "2.1 line", "fallback-configs folder" and the P1 "D+P" are gone (grep). The glossary row remains: see the violations table |
| R1-07 (a general start rule) | not recorded, confirmed | Searched the service and workflow library code and the research store again. Flow 4 steps 3 and 4 give the rules that exist; no source states one more |
| R1-42 (production dial-up order and percentages) | not recorded, confirmed | The flag's role is in the code (the business launch list reads the T1 treatment). Allocation percentages live in the experiment tool, which is not in any source I may read. DELIV makes no claim about them |
| Facts the response file lists as not in any source | still not recorded | Team size, authorizer inner checks, clock times of the ticket, pager list, causes of the three production fault windows, count of the November 3 beta failures, whether the November 5 pin requests merged, post November 20 production, the bundle's long form, payment provider internals. None is claimed in DELIV. I found no source for any |

## Design details added beyond the prep file

Amazon line. The writer added none beyond sources. The new facts above come from live code (origin/mainline of the launch data service, the website, the engine and the commons library) and from the cached BRD table snapshot. Nothing here describes an unmerged change as current: the December 1, 2026 catch change and the November 14, 2026 agent-planned skip are not on the shared main lines and are not claimed.
