# Review round 2: dbrd (Dynamic BRD)

Reviewer: separate agent (not the writer, not the round-1 reviewer). P1 = 01-dynamic-brd-part-1.md. P2 = 01-dynamic-brd-part-2.md. CTX = 00-context.md. READ = README.md.

Read in full: the prep file (all of it), README, CTX, P1, P2, glossary, coverage-map, term-map, handover-v1, review-round-1, response-round-1, and the research trace (01-flows.md). Live code was read read-only in the local clones under /Volumes/workplace (launch data service, its model, its CDK, the workflow library, the task-type listeners package and its CDK, the form-engine package, the feature adoption website, the registry snapshot package). One command, `git fetch -q`, ran in the form-engine clone and only refreshed its remote-tracking refs.

## Counts

| Item | Count |
|---|---|
| Open questions, must | 3 |
| Open questions, should | 10 |
| Open questions, total | 13 |
| Rule violations | 3 |
| Earlier questions (41): resolved | 32 |
| Earlier questions: partly | 8 |
| Earlier questions: not resolved | 1 |

Checks run:
- Lint: `lint_metadata.py --line dbrd project-metadata/dynamic-brd` printed 0 violations.
- number_coverage.py: 12 of 299 prep figures missing. All 12 are section references ("4.5", "5.13", "7.1", "7.3", "5.14", "4.1") or "150 words". No figure that matters is missing.
- Coverage map: all 130 rows read. 36 rows spot-checked against the DELIV text (Q1, Q3, Q8, Q12 to Q15, Q20 to Q24, Q27, Q31 to Q39, Q41 to Q48, Q56, Q61, Q65c, Q74 to Q80, Q85, Q89, 4.5 Parts 0 to 9, 7.1, 7.3, 7.4). 35 hold. One holds only in part (Q56, security; see R2-04).
- Prep walk, second pass: every section and question again. Nothing from the prep file is missing outright. The new gaps are about depth and correctness of the rendering path, below.
- Round-1 "not recorded" items: R1-35 and R1-42 were reopened and checked against the research store, memory log and live code. R1-35 is partly answerable (R2-06). R1-42 stays not recorded (see the earlier-questions table).

Overall: round 1 fixed the structure. Every Flow 2 hop now has job, input, output and rule, and the gateway, update, event and restart hops exist. Reading those new hops against live code found three statements that are wrong or contradict another line (R2-01 to R2-03), and several places where the live code or the registry snapshot answers what the text calls "not recorded" or leaves vague.

## Rendering path: hop-by-hop test against the research trace and live code

| Hop | Job, input, output, rule present? | Matches the trace and live code? | Result |
|---|---|---|---|
| 0 Publish | Yes (6 steps) | Matches the trace. Step 2 lists the keys as including BRD version; that is true for the BRD table only (the registry has no BRD-version key and one attribute per field). Registry attribute list is incomplete | R2-05 |
| 1 Details to workflow start | Yes (5 steps) | Matches. The create call also carries a client-business header (gateway rule) | R2-04 |
| 2 Dashboard | Yes | Matches | ok |
| 3 Fetch and cache | Yes | Matches. But hop 2 step 7 says every launch of a feature shares one cache entry; hop 3 step 9 and Flow 5 say the key holds the launch id | R2-02 |
| 3b Gateway | Yes | Matches the model. The model gives more than the text records (no identity source, no result caching, the authorizer reads headers and the session cookie). Deny codes are still not in any source | R2-04 |
| 4 Back end | Yes (steps 14 to 20) | Matches the trace and live code (handler, factory, source, mapping) | ok |
| 5 Provider state, seed, wizard | Yes | Matches. The general start rule is still not recorded (R1-07) | partly |
| 6 Translate | Yes | Matches the trace. The 17 ids and 15 cases are right for the latest engine branch; the 16 and 14 figures are explained by dates | R2-07 |
| 7 Draw | Yes, with control table and collection sub-flow | Matches the trace | ok |
| 8 Client edits | Yes (5 steps) | Matches | ok |
| 9 Save | Yes (steps 41 to 50) | Update routing rules checked against live code (exactly one of launch id and wave id, version required for a launch id): correct | ok |
| Select systems | Yes | Matches. Answer keys are partly known (R2-09) | R2-09 |
| 10 Review, confirm, lock | Yes (steps 51 to 59) | Matches the trace and the submit processor | ok |
| 10b Event to workflow | Yes (steps 60 to 67) | Queue settings checked against the workflow stack: visibility 180 s, retention 14 days, 3 receives then the dead-letter queue (14 days), batch size 1: correct. Send-task-success rule (success or skipped; missing token emits a metric and the task executor resumes later): correct. Step 61 says every processing error is rethrown; that is mainline behaviour. The topic's second consumer is not mentioned | R2-01, R2-08 |
| 11 Edit: clone | Yes | Matches | ok |
| 11b Edit restart | Yes (steps 73 to 78) | Step 74 defers the key rule to another flow and says the old run is "replaced". Step 78 says errors on the engine edit path are not rethrown; that comes from a commit that is not on the shared main line | R2-01, R2-03 |

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R2-01 | must | P1 Flow 2 hop 11b step 78 (and hop 10b step 61) | 4.3 steps 7 and 8; Q36 | Step 78 says "an error in that processing is logged and not rethrown" for an engine-run edit. Step 61 says every processing error is rethrown so the message retries and reaches the dead-letter queue. The two disagree. On the shared main line the engine edit path calls the processor with no catch, so errors are rethrown. The "logged, not rethrown" behaviour exists only in a one-file change dated December 1, 2026 that is in a local commit and not on the shared main line. The reason given in that change is that some product types have no business-use-case mapping, so the processor fails. Which behaviour does the metadata describe? | State the main-line behaviour (error rethrown, message retries, then the dead-letter queue after 3 receives). If the catch change is described at all, label it as a pending change dated December 1, 2026, with its reason (product types with no business-use-case mapping make the processor fail on the edit path). Remove the contradiction between steps 61 and 78 |
| R2-02 | must | P1 Flow 2 hop 2 step 7 | 4.5 Part 1; Q17; Q80 | Step 7 says the launch version is always "1.0", "so every launch of one feature shares one cache entry per BRD version". The cache key (hop 3 step 9, Flow 5) is BRD version, launch id, launch version and page id. The launch id differs per launch, so two launches never share an entry. What is shared is the fixed launch version, not the entry. | Correct the rule: the launch version is fixed at "1.0", so a draft version number never changes the key; each launch still has its own entry per BRD version and page id |
| R2-03 | must | P1 Flow 2 hop 11b step 74; Flow 3 step 4; Flow 4 last paragraph | Q36, Q37, Q38 | Step 74 says "the old run is replaced by the restart" and defers to Flow 4 whether the new run replays the pinned graph. The live restart code answers both. Order: it reads the old run's record and picks the context (the recorded context, else the one the engine reports, else "live") before stopping the old run, because a lookup after the stop finds nothing. Then it stops the old run: the old record is set to canceled, inactive, with an end time; if the stop fails an exception is thrown and the record is left unchanged. Then it starts the new run on the same context and writes a new record (in progress, active) that carries the workflow version and BRD version forward. The approved version is deliberately not resolved again, so an edit never moves a launch to a newer version. What is the full restart mechanism? | Replace step 74 with these steps, each with input, output and rule, and the failure path (stop fails: nothing changes). Make Flow 3 step 4 and Flow 4 refer to the same text |
| R2-04 | should | P1 Flow 2 hop 3b steps 11 to 13; P2 section 11; P1 section 7 error table | Q56 | Round 1 listed the authorizer's checks and deny codes as not recorded. The service model records more. The gateway authorizer is a request-type authorizer with cross-account signed-request auth. No identity source is declared on purpose: the gateway answers 401 before running the authorizer when a declared source is missing, and the old source (a business-id query value) was on only a few of the 25 operations and on no service-to-service caller, so any other operation would have been refused. The authorizer instead reads headers and the session cookie and decides itself when something is missing. Result caching is off (time to live 0) because a decision is per business and per caller; the earlier value was one hour, which could replay an allow to another business. The operation headers are: launch id (update, submit, clone, status update, upload url, add link), wave id (update, submit, clone), client business (create), and a user header on other operations. Which of these does the metadata state? | Add these facts to hop 3b and section 11. Keep "deny status codes and the checks inside the authorizer are not recorded" (the authorizer code is in no available package). Fix "update, submit" to include clone, and say that create carries the client-business header |
| R2-05 | should | P1 section 6.1; Flow 2 hop 0 step 2; section 8 last paragraph | 0; Q23; 6.2; 7.4 | The registry stores one attribute per field. The November 18, 2026 snapshot has 13 attributes (blocked-onboarding, active, group, description, name, BRD version pointer, title, available configuration, is-standard flag, marketplace readiness, workflow name, related features, insight) over 23 feature and product-type records. Marketplace readiness and workflow name exist for 22 records, related features for 17, insight for 4. Section 6.1 omits the feature group and the is-standard flag (the flag behind "standard versus non-standard is a feature-level flag") and lists a preview image that is not in the snapshot. Hop 0 step 2 says the pre-built keys include BRD version, which applies to the BRD table only. Section 8 says it is not recorded what 272 counts; in the snapshot, 272 is the number of query rows in the development registry (23 records over those attributes), and the November 4 figure 212 is also query rows (21 records). | List the 13 attributes, say which are optional and the record counts, state that 272 and 212 are query rows (rows = records times attributes present), and fix the key list in hop 0 per table |
| R2-06 | should | P1 Flow 7 step 1; section 8 | Q24; S1; 7.4 | "Query-space size before and after the pin is not recorded." The registry snapshots in git answer it for the registry table. The October 30, 2026 snapshot had 5,271 hierarchical query rows (21 records times 251 countries; the file was about 2.2 MB). The first snapshot after the pin (November 3) had 21 rows (about 9 KB). That is exactly 251 times fewer. But 5,271 is far below the 100,000 limit. So what does the limit count (the full product of query-set dimensions, not the built rows?), and which table crossed it? The BRD table's snapshot is not in the local clones. | State the registry before and after row counts and the 251 ratio, define what the 100,000 limit counts (or say it is not recorded), and say the BRD table's own counts are not recorded. Reconcile 5,271 with "over 100,000" in plain words |
| R2-07 | should | P1 Flow 2 hop 6 last paragraph; P2 sections 17.4 and 22 | 7.4; Q11 | The text says the code has 17 ids and 15 cases, that how number and section map is not recorded, and that the code does not reproduce 14. Live code explains all of it. In the November 3 tree the id map has 16 ids. The multi-select id was added on November 4, 2026, giving 17. Number maps to text and section maps to group, so the distinct input types are 14 (16 ids) and 15 (17 ids). The 15 draw cases are the 15 types. So 16 and 14 were true before November 4 and 17 and 15 are true after. | Replace "not recorded" with the mapping (number to text, section to group, multi-select added November 4) and show 16 ids = 14 types, 17 ids = 15 types. Section 22: say the two sets of figures are two dates of the same code |
| R2-08 | should | P1 Flow 2 hop 10b; section 5.2 diagram | Q8; 4.3 step 7 | The client-input-update topic has more than one consumer. Besides the workflow listener queue, a second queue feeds a Python ingestion Lambda for the AI assistant's launch data (batch size 1, visibility 3,000 s, dead-letter queue after 3 receives, kept 14 days, 256 MB, 500 s timeout). The topic policy lets the workflow account subscribe and publish. Hop 10b and the diagram show one consumer. The prep file shows the topic going only to the workflow engine. Should the fan-out be stated, since it changes what a submit triggers? | Add one row to hop 10b (or a note under it) that the topic has two queue subscribers and what the second does, with the queue settings above |
| R2-09 | should | P1 Flow 2 select-systems table, rows b and c | 0 (Select Systems CR); 4.1 | Round 1 listed the answer keys as not recorded. The website code shows what is saved: the toggle "selective systems required" (set from the saved launch answers) and the list of selected tasks, built by a shared commons builder and sent in one update call; then the page moves to review. The task list is the first component's props. | Name the two saved items in row c and say a no-systems answer is saved as the toggle value with an empty selection (check the builder), or keep "empty selection rule not recorded" |
| R2-10 | should | P1 Flow 7 step 3; P2 section 22 last-but-one rows | Q24; S1 | The text says the ticket was resolved "about 34 hours after it opened". No opening time is given anywhere in the files. The prep says it was opened November 1 and resolved the next day. The first registry snapshot after the pin is dated November 3. What are the opening time and the resolution time? | Give both times with time zone, or state the day only (opened November 1, resolved November 2) and drop "34 hours" |
| R2-11 | should | P1 Flow 1 step 10 and the paragraph after the failure paths | 4.5; 0 (also built before: multi-step dashboard, review confirmation) | The launch BRD's own wizard is described as "each section becomes a step when a config exists" and "its own step logic is not recorded". The research trace names the hook that builds the steps from the sections and says that with no config (for example subscriptions today) the dashboard falls back to the commons config. What is the step order, how is a section turned into a step, and what is the fallback? | Add numbered steps with input, output and rule from the research store or the launch website code (or state that the step map is not recorded after a search) |
| R2-12 | should | P1 Flows 4, 5 and 6 | RULES section 5, item 9 | Section 9 of the template asks for a text sequence diagram per flow. Flows 1, 2, 3 and 7 have one. Flows 4 (workflow start), 5 (caching) and 6 (compliance) have none. | Add a short diagram to each |
| R2-13 | should | P2 section 16, row 2026-09-02, column "Fix" | Q29; 0 (CR list, September 2) | The sentence "the earlier marketplace-id bug in the next row was first touched in that change" points at the wrong row: the marketplace-id row is the one above it, and the next row is the region-code row. A reader cannot tell which bug is meant. | Reword: name the bug (marketplace id read as a country) and say it was first touched in the September 2 change and fixed on September 21 and 22 |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| P2:322 (section 22, launch website row) | "(the 2.1 line)" | 4.2: a branch name. Write "the newest branch" only |
| P1:344 (Flow 1 step 1, rule column) | "a fallback-configs folder exists" | 4.2: a folder name. Write "a folder of static fallback configs" or drop it |
| P1:151 (section 5.6) | "The "D+P" bundle product" | 4.6: an internal product abbreviation. Write "the digital-plus-physical bundle product" only if a source gives that long form; otherwise write "a bundle product" |

Names, tags, URLs, ticket ids, code review ids and coaching text: none found outside the three lines above. "I", "you" and the person's own part: none found. No question here asks who did what.

## Earlier questions

Status of all 41 round-1 questions, checked in the files themselves and not only in response-round-1.

| ID | Status | Note |
|---|---|---|
| R1-01 | resolved | Five columns in Flow 1 and every Flow 2 hop; no empty cells found |
| R1-02 | partly | Hop 3b exists. Authorizer facts from the model are missing (R2-04); deny codes still not in any source |
| R1-03 | resolved | Hop 4 steps 14 and 15 |
| R1-04 | resolved | Update hop checked against live routing code |
| R1-05 | partly | Hops 10b and 11b exist and match live code; one wrong line, one deferral (R2-01, R2-03) |
| R1-06 | resolved | Hop 0, six steps |
| R1-07 | partly | Step order and completion rule given; a general start rule is still not recorded and no source answers it |
| R1-08 | resolved | Control table |
| R1-09 | resolved | Collection sub-flow |
| R1-10 | resolved | Hop 10 steps 51 to 53 |
| R1-11 | partly | Answer keys can be named from the website code (R2-09) |
| R1-12 | resolved | Hop reference fixed; launch BRD save path stated. Wizard steps still thin (R2-11) |
| R1-13 | resolved | Flow 6 steps 1 and 3 |
| R1-14 | resolved | Providers table |
| R1-15 | resolved | Hop 8, five steps |
| R1-16 | partly | Lists given; the 16/14 versus 17/15 difference is answerable (R2-07) |
| R1-20 | resolved | Change window and November 20 deployment reconciled; approval route is stated as not recorded |
| R1-21 | partly | The meaning of 272 is answerable from the snapshot (R2-05) |
| R1-22 | resolved | Dated statements |
| R1-23 | resolved | Dated status table in 17.2 |
| R1-24 | resolved | One list of five query keys in 6.1 and section 18 |
| R1-25 | resolved | Both sources stated plainly in section 22 |
| R1-26 | resolved | Config version unused |
| R1-27 | resolved | 75,344 and 499,105 used; the sums re-add |
| R1-28 | resolved | Still ambiguous wording (R2-13) |
| R1-29 | resolved | One term, "launch workflow platform", across files |
| R1-30 | resolved | Bundle fact in 5.6 (abbreviation issue in the violations table) |
| R1-31 | resolved | CTX section 2 |
| R1-32 | resolved | 6.1 forms-per-product-type paragraph |
| R1-33 | resolved | Registry record example in 6.1 |
| R1-34 | resolved | Two examples in 6.6 |
| R1-35 | partly | Reopened. The registry snapshots give 5,271 rows before and 21 after (R2-06). The BRD table's counts are in no available source |
| R1-36 | resolved | Third README bullet removed |
| R1-37 | partly | Security by layer is written; model facts missing (R2-04) |
| R1-38 | resolved | Examples and error table in section 7 |
| R1-40 | resolved | Known sizes in P2 section 12 |
| R1-41 | resolved | Runbook table in P2 section 15 |
| R1-42 | not | Still not recorded. Checked the research store, the memory log, the website, service and model code. The only recorded items are the flag name's role (it gates feature launches in the business launch list and the discovery card), a change-management draft created November 18 for the November 19 and 20 window (not submitted as of November 19) that was needed before the dial-up, and the stack deployment on November 20. No source gives percentage, order or the first allocation. Leave as "not recorded" |
| R1-43 | resolved | Three fault-window rows; cause and fix are "not recorded" and no source answers them |
| R1-44 | resolved | Timeline rows labelled |
| R1-45 | resolved | Numbered intended read path in Flow 3 |

## Design details added beyond the prep file

Amazon line. The writer added none beyond sources. Round-2 checks of the new hops against live code found that the facts come from the service, workflow library, listener package and CDK stacks, with the exception noted in R2-01 (a local, unmerged change).

Not re-verified line by line in this round: update processor steps 46 to 48 (only the routing rules were checked), the compliance mapping in Flow 6, and the website hops 2 to 9, which match the research trace (read on the November 3 website tree).
