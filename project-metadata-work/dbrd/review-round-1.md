
# Review round 1: dbrd (Dynamic BRD)

Reviewer: separate agent. Files read in full: prep file (dynamic-brd.md, all 1,024 lines), README, 00-context, 01-dynamic-brd-part-1, 01-dynamic-brd-part-2, glossary, coverage-map, term-map, handover-v1. Rendering path tested against the research trace (01-flows.md, Flows 1 to 7).

P1 = 01-dynamic-brd-part-1.md. P2 = 01-dynamic-brd-part-2.md. CTX = 00-context.md. READ = README.md.

## Counts

| Item | Count |
|---|---|
| Open questions, must | 7 |
| Open questions, should | 34 |
| Open questions, total | 41 |
| Rule violations | 17 |
| Earlier questions | not applicable (round 1) |

Checks run:
- Lint: `lint_metadata.py --line dbrd` printed 0 violations.
- number_coverage.py: 16 of 299 prep figures missing. All 16 are section references ("4.5", "5.13", "7.1", "2.1", "5.14", "4.1", "150 words"). No figure that matters is missing.
- Coverage-map spot check: 34 rows read against the DELIV text. 29 hold. 5 do not hold: the bundle onboarding row, Q78, Q61, Q60 (partly) and the 4.5 "Part 0" row (see R1-01, R1-30, R1-31, R1-32).
- Sums re-added: 175 misses (35+2+72+54+12), 542 creates (223+251+68), 53,097 reads, 23 production forms (3+6+5+9) and the IAM total 423,761 all agree. The console total does not (R1-27).

Overall: the content is thorough and close to the prep file and the research trace. The gaps are (a) hops in the rendering path that have no job, input, output and rule, (b) the template asks for these in every step and the Flow 2 tables have only "Part / Action / Data", (c) several facts the owner asked for are missing (bundle onboarding, the goal framing, per-product-type forms), (d) interview-room advice that rule 3.3 forbids, and (e) a few contradictions.

## Open questions

### A. Rendering path: hop by hop (owner asked for "the whole rendering path")

The research trace has hops 0 to 11 and 52 numbered steps. The DELIV flow has the same hops and steps. What is missing is the content of each hop as the rules require: job, input, output, rule.

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R1-01 | must | P1 Flow 2, every hop table (hops 1 to 11) | 4.3, 4.5 | The tables have columns "Part / Action / Data" (hop 6 adds "Rule"). Section 5 of RULES says each step gives the part's job, its input, its output, and the rule or condition it applies. Many rows have an empty Data cell (steps 8, 11, 12, 14, 17, 28 and others) and no rule. A reader cannot tell the input and output of the hop. | Re-cut every Flow 2 table (and Flow 1) to five columns: # / Part and job / Input / Output / Rule or condition. Fill every cell. Write "none" only where true. |
| R1-02 | must | P1 Flow 2 hop 4 (steps 11 to 17) | 4.1 | The path from the browser GET to the Lambda is incomplete in Flow 2. The API gateway authorizer and route (console route with authorizer, and the IAM route) appear only in Flow 1 step 3. Which identity does the authorizer pass on, what does it check, what does it return on failure (401/403), and how does the request reach the activity? | Add a hop between step 10 and step 11: the gateway, the authorizer, the route, the activity. Give input, output and failure result. |
| R1-03 | should | P1 Flow 2 step 12 | 4.1 | "Loads the launch input and aggregates launch inputs": which record (which version), what is aggregated, what happens if the record is missing or inactive, which keys the provider later reads. | State the read key (launch id plus version), the merge rule, the output map and the not-found path. |
| R1-04 | must | P1 Flow 2 step 37 (hop 9) | 4.5 Part 8 | The back-end save hop says "its internals were not read in depth". This is a hop on the owner's path (save) with no job, validation, write rule or output. What does the update processor validate, how does it treat the delete marker, does it check the record version, which table does it write, what does it return? | Read the live code read-only and write the hop. If no source records it after that, list it as "not recorded". |
| R1-05 | must | P1 Flow 2 steps 45 and 52 (hops 10, 11) | 4.3 step 7 and 8; Q8; Q36 | After the SNS message the path stops. "The workflow engine marks the BRD intake task done and starts the next tasks" and "starts a new run on the same pinned graph" have no mechanism: what listens to the topic, how the event finds the waiting task, how an edit message starts a new run, how the new run gets the pinned context, what the old run does. The research marks this "not read". | Read the live code and docs read-only. Add a hop 10b (event to task completion) and 11b (edit restart) with input, output, rule. |
| R1-06 | should | P1 Flow 2 hop 0 | 4.1, Q22, 6.2 | How a config record change reaches the Lambda is partial. Missing: who builds the snapshot package, how it enters the service build, what the S3 refresher reads (which object, who writes it, when), and how a refresh replaces the in-memory snapshot. | Add the publish chain as numbered steps with input, output and timing (the 60 s poll and the "effective cadence follows invocation rate" rule). |
| R1-07 | should | P1 Flow 2 step 21 (hop 5) | 4.5 | The wizard hop is thin. How are steps ordered (configuration, select systems, review, onboarding)? What does "step completion is derived from whether any declared key has a saved answer" do when a key is optional? What decides which step opens first? | List the step map, the order, the start rule and the completion rule. |
| R1-08 | should | P1 Flow 2 steps 31 to 33 (hop 7) | 4.5 Part 5, R3 | The control hop names the bindings but not their job, input and output. For each wrapper (checkbox, input, radio button, textarea, searchable select, toggle): what value goes in and out, how the error text is shown, how disabled or read-only is applied, how a control gets its name. Step 33 also does not say which design-system control each wrapper uses. | Add a table: control | design-system control kind | value in | value out | error and disabled rule. |
| R1-09 | should | P1 Flow 2 hop 7 and step 32 | 4.5 Part 3 (collection) | The collection control (table of rows) has no flow. How does the client add and remove rows, what does a row hold, how is the list stored as one string (the payload builder "serialized list"), and how is it parsed back on load? | Add a short sub-flow for collection: draw, add row, validate, save, load. |
| R1-10 | should | P1 Flow 2 step 40 (hop 10) | 4.5 Part 9, Q19 | The review hop: how the step descriptors are built from the components, which visibility transform runs before the table is drawn, what the table shows for hidden fields, toggles and collections. | Add input, output and rule for the review step and the standalone review page. |
| R1-11 | should | P1 Flow 2 select-systems paragraph | 0 (Select Systems CR), 4.1 | The select-systems step: what it saves, under which keys, through which call, what its provider returns besides "the first component's props", and how the page moves to review. The paragraph gives only the fetch. | Add the select-systems hop with save and next-step rule. |
| R1-12 | must | P1 Flow 1 step 10 | 4.5 | Flow 1 says the browser chain is the "same as Flow 2 from hop 6". The research says from hop 5 (provider state, seed, wizard). Hop 5 is skipped for the launch BRD. The launch BRD's own save, review, confirm and lock path is never described (the prep says LA has integration tests for Edit BRD and Confirm BRD). Does the launch BRD use the same update, submit and clone calls and the same lock rule? | Correct the hop reference. Add a short "launch BRD: save, review, confirm, edit" section, or state in words which Flow 2 hops it shares and which differ. |
| R1-13 | should | P1 Flow 1 step 8 and Flow 6 | 7.3, Q42 | The compliance hop has no input/output detail. What does the compliance-definition call take and return, how is each decision attribute turned into a UI component (which component id, label, validation), what "business setup section" holds, and how its answers are saved. | Add the request fields, the attribute-to-component mapping rule and the save fold-in rule. |
| R1-14 | should | P1 section 5.2 and D2 | 4.1, D2 ("5 providers") | Five providers sit behind one API, but only the launch BRD, feature and select-systems providers are described. The payment providers (two page kinds in the prep diagram) have no job, input or output. | One short table: provider | page ids | source | output. |
| R1-15 | should | P1 Flow 2 hop 8 | 4.5 Part 6 | Hop 8 is a paragraph, with no numbered steps. The rule evaluation is only partly given: which operators exist in visible-when (the text lists equals, not equals, in, greater than), what "an unanswered field counts as false" means for a radio, how the toggle stash is stored and restored. | Turn hop 8 into numbered steps with the rule for each (dependent-on, visible-when, toggle, checkbox group). |
| R1-16 | should | P1 Flow 2 hop 6 step 22 to 26 | 4.5 Part 3 | The text says the engine has "17 ids" and P2 17.4 says "17 and 14 wire component ids and form input types". The 14 input types are never listed or explained. The prep says 16 ids and 14 types. | List the 14 input types and how the 17 ids map to them, or explain why the figure is 14. |

### B. Content missing from the prep file

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R1-30 | must | CTX section 2; P1 | 0 (Bundle onboarding row) | The prep says the bundle product (digital plus physical bundle) was onboarded to the page-components registry with approved workflow versions, live in the launch platform. The word "bundle" does not appear in any DELIV file. The coverage-map row says "covered" and points to CTX section 2, 4 and 6, which do not hold it. | Add the bundle onboarding fact (what it is, which page ids and approved versions, when, live status) in P1 section 5 and CTX, or mark it skipped. Fix the coverage row. |
| R1-31 | should | CTX section 4; P2 section 19, 20 | Q61 | The prep says feature adoption was a 2026 top-priority program and part of a senior-leader goal. The DELIV gives only the deadline. | Add the goal framing in neutral words in CTX (why the work existed and the deadline). |
| R1-32 | should | P1 section 6.1, 6.6; P2 section 17.2 | Q78 | "Different forms for Web Subscription, Apple and Google?" The DELIV says product type is a key but does not say that the same feature has separate records per product type (free trial: separate records for Amazon wallet, Apple, Google), that the handler reads product type from the launch record, or what happens when a product type has no record. 17.2 gives the counts (3, 6, 5, 9) without explaining them. | Add a short "forms per product type" paragraph with the free-trial example and the no-record path. |
| R1-33 | should | P1 section 6.1 | 4.2, Q5 | No registry record example. Section 6.4 gives a BRD record but the template wants example records for each store. | Add a shortened registry record (feature, product type, country, version pointer, workflow name, flags) with plain-word field names. |
| R1-34 | should | P1 section 6.6 | Q54 | No example of a launch-input record or a workflow execution record (the version slot, context). | Add two short examples (fields and sample values, no real ids). |
| R1-35 | should | P1 Flow 7; P2 section 17.4 | Q24, S1 | "About 251 times" and "over 100,000" are given but not the actual query-space size before the change or after the pin, and what the 251 counts (countries and regions in the client's list). | Give before and after counts from the snapshot metadata, or write "not recorded" and show the math (records x 251). |
| R1-36 | should | READ bullet 3 | 0 (suggested bullets: two) | README lists a third resume bullet ("sub-500 ms P99") that is not in the prep file. The text is not a fact from a source in the prep. | Give the source (resume text) or remove it. The P99 figure (461 ms) itself is in P2 17.1. |
| R1-37 | should | P1 section 11 (P2 section 11) | Q56 | Security is thin: what the console authorizer checks, what the "required permission" header on get-launch-input is, who may call clone and submit, and how a business is limited to its own launches. The note says "not recorded". | Read the live code read-only (authorizer, permission header, business-permission check) and write the rules. |
| R1-38 | should | P1 section 7 | Q21, 4.3 | Interfaces list operations but give no request and response example for update, submit and clone, and no error table (status codes by case). | Add one example payload (keys only, sample values) for update and submit, and a table of error cases and results. |

### C. Consistency

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R1-20 | must | P2 section 14 (change window row) and P1 section 5.3, CTX section 4 | 0, 7 | Section 14 says production was closed by a change window from November 12 to 30, 2026, and the change draft was "not submitted as of November 19". Elsewhere the production stage "deployed on November 20". A deploy inside a closed window with no submitted change is a contradiction, or needs an explanation (exception, different scope). | Reconcile. State what exactly deployed on November 20 and under what approval, or correct the window or date. |
| R1-21 | should | P1 section 8 (last line) | 7.4 | "21 registry records ... 272 development registry records on November 18-19" in one line. Both cannot be the record count of one table. 17.4 says 21 and 212 (rows). | Say what 272 counts (records, rows, forms) and why it grew, or fix it. |
| R1-22 | should | P2 section 13 row "Integration tests"; P2 section 19 item 8 | 6.3 gap 8 | These say the feature adoption pipeline "runs only a static scan and has none". A production stage was added on November 20. Did the pipeline change then? | State the pipeline's stages and tests as of the latest source date, or label the statement with its date. |
| R1-23 | should | P1 section 1, 4, 17.2 vs P2 section 19 | 0, 8 | Several places still say "feature adoption not in production" (as of November 4) next to the November 20 deployment. A reader cannot tell the current state. | Give one dated status table in P2 section 17.2: stage, date, what is live, what is not recorded (usage after November 20). Remove stale present-tense wording. |
| R1-24 | should | P1 section 6.1 and P2 section 18 ("Config lookup keys") | Q23 | Section 6.1 says the BRD table has five query keys (country, attribute name, feature, version, product type). Section 18 says four ("feature id, product type, country and form version"). | Use one list. State that attribute name is the fifth key and why it is fixed. |
| R1-25 | should | P1 Flow 1 step 1; P2 section 22 row "launch website's newest branch" | 0, 8 item 7 | The prep records the owner's answer that LA 2.1 still fetches the launch BRD. The DELIV says "not settled" and lists the other figure vaguely. Which branch serves production, and what is each branch's behavior? | State both sources plainly (the owner's answer and the code search), name the branches by role (older, newest), and say what would settle it. |
| R1-26 | should | P1 Flow 2 hop 5 step 18 and Flow 3 | 6.2 | "The launch BRD's metadata uses a different key" and "config version is undefined for launch BRD pages": is anything read from config version? What does the feature adoption page do with it? | Say where the config version is used or state that it is unused. |
| R1-27 | should | P2 section 17.3 and section 22 | 7.3 | The console route windows add to 1,415 + 54,149 + 19,780 = 75,344, not 75,333. The prep total is 499,105 (423,761 + 75,344). The DELIV writes 75,333 and 499,094, a figure no source gives. | Use 75,344 and 499,105, or show which number is the source of 75,333. |
| R1-28 | should | P2 section 16 vs prep section 0 CR list | 0 | The marketplace-id bug: prep dates the first fix at September 2 (in the version-at-start change) and the later fixes on September 21 and 22. The DELIV gives September 21 and 22 only. | Add the earlier fix or say why it is left out. |
| R1-29 | should | Whole set | RULES 3.8 | The files use "launch platform", "launch workflow platform", "launch website" and "portal" for related things. The required generic word is "the launch workflow platform". | One term per concept across all files. |

### D. Completeness of other template sections

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R1-40 | should | P2 section 12 | Q47, Q83 | Scale and cold-start: no numbers on snapshot size in bytes, record counts after November 18 (23 production forms, 272), or memory use. "Not measured" is given but the size that is known is not. | Give the known sizes (bytes or record counts per table) and the date. |
| R1-41 | should | P2 section 15 | Q27, Q82 | The runbook is thin: which alarm fires for a bad feature form (it mixes all page ids), who gets the page, how to find the failing feature from the log line. | Add steps: symptom, where to look, query, fix. |
| R1-42 | should | P2 section 14 | Q49, Q52 | Rollout to production for feature adoption: what the dial-up plan is (flag, percentage, order), what was tested before November 20, and the rollback step. Only "stated, not tested" appears. | State the plan from the sources, or write "not recorded" per item. |
| R1-43 | should | P2 section 16 | Q45, 7.1 | The incident table lacks a row for the 2025 production fault rate (248 faults, 1.85%, Dec 2025 window) and the June and August 2026 fault windows (231 and 197). Cause and fix are not stated. | Add rows with cause or "not recorded". |
| R1-44 | should | P2 section 20 | 0 | Timeline has gaps: the 2026-11-06 row (pause-and-resume card split) and the 2026-11-18/19 rows have no source in the prep file; the launch BRD rollout dates (design reviews to first calls) are present but the launch weblab/flag rollout dates are not. | Confirm the source for each row or mark "not recorded". |
| R1-45 | should | P1 Flow 3 step 6 and P2 section 19 item 1 | Q39 | The old-version read path: say exactly which request parameters the dashboard and standalone review send today, and what the test at the named line says, in neutral words. The text is close; add the input and output of the read path as numbered steps. | Add a numbered "intended read path" for a second version with input, output and rule. |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| P1:467 | "#### The short rendering walkthrough (spoken-length version of the same facts)" | 3.3: interview-room advice (spoken form). Remove the heading framing and the repeat of the facts, or rename it "Summary of the rendering path". |
| P1:469 to 487 | The walkthrough and the paragraph "Nine parts of the browser path... Gaps in this path... Performance of the browser path" repeat Flow 2 as spoken text | 3.2: write facts, do not copy the spoken answers. |
| P2:149 | "How to say it: the shared API served about 499K production calls..." | 3.3: what to say. |
| P2:168 to 180 | Section 17.5 "How to state the numbers" with "Say / Because / Do not say" and the line "Latency explanation used earlier" | 3.3: what to say or avoid. Delete the section. Keep any correct number in 17.1 to 17.4. |
| P2:279 | Lesson 7 "the honest answer is often 'we do not need two'" | 3.3: coaching phrasing. State the lesson as a fact. |
| P2:287 | "16 in the prep notes" | 3.7 and 3.6: a source note naming an internal item. Write "16 in an earlier summary" or "another source". |
| P2:293 | `"1 to 2 seconds" earlier summaries` | 3.6 (neutral wording). |
| P2:296 | `"p50 near 580 ms" in the spoken form` | 3.3 and 3.6. |
| P2:91 | "Not fixed in the code read | Open" | 3.7: source note. Write the status as a fact ("not fixed as of November 2026 per the sources"). |
| P1:418 | "its internals were not read in depth" | 3.7: source note (and see R1-04). |
| P1:439 | "no idempotency check was found in the lines read" | 3.7: source note. Rewrite as "the submit processor has no idempotency check; two confirms ... not ruled out". |
| P1:575 | "(the class comment says every record is stored under ANY...)" | 4.2 and 3.7: code-level source note. |
| P1:257 | "the Javadoc notes the effective cadence follows invocation rate" | 4.2 and 3.7: code-level source note. Write the behavior only. |
| P1:387 | "wave-section exception, message configuration" | 4.2/4.6: names of props from code. Describe each by job in plain words, or omit. |
| READ:16 | "Bullet 3 is the P99 version" | 3.3 (bullet wording verdict). Also see R1-36. |
| P1 Flow 2 hop 7 paragraph "Why React Hook Form..." | Spoken answer to R1 and R2 of the prep | 3.2. Keep as a short "Design reasons" note in plain statements. |
| P2:104 | "re-verified by a second pass" | 3.7: source note. Keep only the method (read-only, date). |

Names and internal terms: no person names, aliases, ticket or code review ids, URLs, package names, table names or account ids were found outside glossary public links. Plain-word internal names checked: "config store", "launch data service", "workflow engine", "feature flag" are the allowed generic words. No product nicknames found in lowercase. Terms still close to internal names: "launch BRD" and "select systems" (page names, acceptable if glossary defines them; the glossary does).

## Design details added beyond the prep file

Amazon line. None added beyond sources. The handover states the live code was not re-read in this pass, so the facts come from the prep file and the research trace. The research trace itself marks as "not read": the update processor, the workflow listener for the SNS event, the code that starts the new run on edit, three facade hooks, the validation and required-group bodies, and the live production config snapshot. Each of those is raised above (R1-04, R1-05, R1-15) and should be read from live code in the fix round.

## Not asked (by design)

No question here asks who built a part or what any person's own part was.
