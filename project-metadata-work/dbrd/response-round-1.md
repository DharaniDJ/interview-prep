# Response round 1: dbrd

P1 = 01-dynamic-brd-part-1.md. P2 = 01-dynamic-brd-part-2.md. CTX = 00-context.md. READ = README.md.

Live code was read read-only on the local workspace copies (launch data service, its model, the task-type listeners package, the workflow CDK, the form-engine package) to answer R1-02, R1-04, R1-05, R1-13, R1-37. The code is the source for the update processor, the update data-access step, the update handler, the compliance mapping, the SNS to SQS to listener path and the edit restart.

## Open questions

| ID | What changed | Where | Status |
|---|---|---|---|
| R1-01 | Flow 1 and every Flow 2 table re-cut to five columns: part and job, input, output, rule or condition. Every cell filled; "none" only where true | P1 Flow 1, Flow 2 hops 0 to 11b | resolved |
| R1-02 | New hop 3b (gateway, authorizer, console activity) with input, output and rule; reused in the save and confirm hops. Deny status codes and the authorizer's internal checks are listed as not recorded in section 11 of P2 | P1 Flow 2 hop 3b steps 11 to 13; P2 section 11 | resolved |
| R1-03 | Launch read and aggregate steps: read key, no-version rule, merge order, missing-record error | P1 Flow 2 hop 4 steps 14, 15 | resolved |
| R1-04 | Update hop written from live code: gateway, handler routing rules, single-launch processor, validator rules, merge and delete-marker rule, whole-record write, error mapping, response | P1 Flow 2 hop 9 steps 43 to 48 | resolved |
| R1-05 | New hop 10b (SNS to SQS to listener Lambda to processor to Step Functions task success) and hop 11b (edit restart, skip of the edited task, cancel of in-flight tasks, task record insert) from live code | P1 Flow 2 hops 10b, 11b steps 60 to 78 | resolved |
| R1-06 | Publish chain as hop 0 with six steps: editor, automation, build, S3 refresher, wrapper, query space | P1 Flow 2 hop 0 | resolved |
| R1-07 | Step order and completion rule stated. A general start rule is listed as not recorded in the step | P1 Flow 2 hop 5 step 24 | resolved |
| R1-08 | Control table: design-system control, value in, value out, rule | P1 Flow 2 hop 7 control table | resolved |
| R1-09 | Collection sub-flow (seed, draw, add and delete rows, validate, save as one string, parse back) | P1 Flow 2 hop 7 collection sub-flow | resolved |
| R1-10 | Review step input, output and rule, including hidden fields and collections | P1 Flow 2 hop 10 steps 51 to 53 | resolved |
| R1-11 | Select-systems sub-flow with fetch, provider output, save and move to review; exact answer keys noted as not recorded | P1 Flow 2 after hop 9 | resolved |
| R1-12 | Hop reference corrected to hop 5; launch BRD save, review, confirm and edit stated: same console operations and lock rule | P1 Flow 1 step 10 and the paragraph after the failure paths | resolved |
| R1-13 | Request fields, attribute-to-component mapping (select, business setup section, key, label, description, options, skip when no values) and the save fold-in | P1 Flow 6 steps 1 and 3 | resolved |
| R1-14 | Providers table with page ids, source and output | P1 Flow 2 end, "Providers behind the page-components API" | resolved |
| R1-15 | Hop 8 turned into five numbered steps with the rule for each: dependent-on, visible-when, toggle stash, checkbox group | P1 Flow 2 hop 8 steps 36 to 40 | resolved |
| R1-16 | The 17 ids and the 15 draw cases are listed. The figure 14 is not reproduced by the code; both figures sit in section 22 | P1 Flow 2 hop 6; P2 section 22 | resolved |
| R1-20 | The conflict is reconciled: the window closed the pipelines with pending changes; the feature adoption website's new production stack waited on the calendar and deployed November 20; the approval route is stated as not recorded | P2 section 14 | resolved |
| R1-21 | 21 and 212 are the November 4 snapshot; 272 is a later count whose meaning is not recorded, so the text relies on 21 and 212 | P1 section 8 last paragraph | resolved |
| R1-22 | Pipeline statement dated (November 4, static scan only); production stage added November 20; later test status not recorded | P2 section 13, section 19 item 8 | resolved |
| R1-23 | New dated status table, with stale wording removed | P2 section 17.2 | resolved |
| R1-24 | One list of five query keys, with the fixed attribute name explained | P1 section 6.1; P2 section 18 | resolved |
| R1-25 | Both sources stated plainly, with the role of each branch and what would settle it | P2 section 22 | resolved |
| R1-26 | Config version is unused by the feature adoption page and by the launch BRD | P1 Flow 2 hop 5 step 21 | resolved |
| R1-27 | 75,344 and 499,105 used everywhere; the earlier figures moved to section 22 | P2 sections 17.3, 22 | resolved |
| R1-28 | The September 2 row now mentions the earlier touch of the marketplace-id bug in the version-at-start change | P2 section 16 | resolved |
| R1-29 | "launch platform" replaced by "launch workflow platform" in all files; the launch website defined in the glossary | P1, P2, glossary | resolved |
| R1-30 | Bundle onboarding fact added (what it is, when, live). Page ids and approved versions are not recorded in any source | P1 section 5.6; coverage map | resolved |
| R1-31 | Goal framing added in neutral words | CTX section 3 | resolved |
| R1-32 | Forms-per-product-type paragraph with the free-trial example and the no-record path | P1 section 6.1 | resolved |
| R1-33 | Shortened registry record example | P1 section 6.1 | resolved |
| R1-34 | Launch-input record and workflow execution record examples | P1 section 6.6 | resolved |
| R1-35 | Query-space size before and after the pin is not recorded; the text says so and states what 251 counts (countries the store pre-builds per record) | P1 Flow 7 step 1 | not recorded in any source |
| R1-36 | Third bullet removed; it was not in the prep file. The P99 figure stays in section 17.1 | READ | resolved |
| R1-37 | Security table by layer from the model and the service code. Authorizer internals, header comparison and deny codes are listed as not recorded | P2 section 11 | resolved |
| R1-38 | Update, submit and clone examples and an error table | P1 section 7 | resolved |
| R1-40 | Known sizes added; bytes, memory and cold start listed as not measured | P2 section 12 | resolved |
| R1-41 | Runbook table: symptom, where to look, query, causes, fix | P2 section 15 | resolved |
| R1-42 | Recorded rollout facts added; flag, percentage and order are not recorded in any source; rollback unchanged | P2 section 14 | not recorded in any source |
| R1-43 | Rows for the three fault windows added with cause and fix as not recorded | P2 section 16 | resolved |
| R1-44 | Each row without a source in the design notes is labelled as taken from the project work log | P2 section 20 | resolved |
| R1-45 | Numbered intended read path for a second version with input, output and rule | P1 Flow 3 | resolved |

## Rule violations

| Item | Fix |
|---|---|
| Spoken walkthrough heading and repeated text | Renamed "Summary of the rendering path", rewritten as facts |
| "How to say it" line | Replaced by a factual sentence |
| Section 17.5 "How to state the numbers" | Replaced by "What each headline number measures" with no say or do-not-say wording |
| Lesson 7 wording | Stated as a fact |
| "16 in the prep notes", "earlier summaries", "spoken form" | Neutral wording ("an earlier summary") |
| "Not fixed in the code read" | "Not fixed as of November 2026" |
| "its internals were not read in depth", "no idempotency check was found in the lines read" | Replaced by the hop content and a plain statement |
| Class comment and Javadoc notes | Behavior only |
| Prop names in the translator table | Described by job |
| README bullet verdict | Removed |
| "Why React Hook Form" spoken answer | Short "Design reasons" paragraph in plain statements |
| "re-verified by a second pass" | Method only (read-only queries, second pass) |

## Design details added

None. Facts added come from live code read with read-only tools or from the project work log.
