# Response round 2: dbrd

P1 = 01-dynamic-brd-part-1.md. P2 = 01-dynamic-brd-part-2.md. CTX = 00-context.md. READ = README.md.

Size note: P1 had reached 81.5 KB. Flows 3 to 7 of section 9 moved to the start of P2 under "9. End-to-end flows, continued". P1 is now 71 KB and P2 55 KB. README and the coverage map point to the new places. Section numbers did not change.

Live checks (read-only, local clones): restart code in the shared lambda commons (restart, stop, context, carry-forward); the edit listener package, where the catch change is one local commit dated December 1, 2026 that is not on the shared main line; the service model main file and its gateway-response settings; registry snapshot history (queries and hierarchical queries on October 30, November 3 and November 18, 2026). The launch website and feature adoption website clones are not present on this machine, so R2-09 and R2-11 rest on the research trace and the reviewer's reading.

## Open questions

| ID | What changed | Where | Status |
|---|---|---|---|
| R2-01 | Step 78 now says errors on the engine edit path are rethrown like any other (step 61), so the message retries and reaches the dead-letter queue after 3 receives. Step 61 points to hop 11b. The December 1, 2026 catch change is described only as a planned change with its reason (some product types have no business-use-case mapping), in a note under hop 11b and in section 19 item 14a | P1 Flow 2 hop 10b step 61, hop 11b step 78 and note; P2 section 19 | resolved |
| R2-02 | Hop 2 step 7 corrected: the fixed launch version means a draft number never changes the key; each launch keeps its own entry per BRD version and page id because the key holds the launch id | P1 Flow 2 hop 2 step 7 | resolved |
| R2-03 | Step 74 split into 74 and 74a to 74d, each with input, output and rule: read old record and pick the context (recorded, else engine, else "live") before the stop; stop the old run (record canceled, inactive, end time; on failure an error is thrown and nothing changes); start the new run on the same context without looking up the approved version again; write the new record (in progress, active, versions carried forward). Flow 3 step 4 and Flow 4 refer to these steps | P1 hop 11b; P2 Flow 3 step 4, Flow 4 | resolved |
| R2-04 | Gateway facts added: request-type authorizer with cross-account signed-request auth, no declared identity source and why, caching off and why, header list per operation, create carries the client-business header, clone added. The deny status is in the model settings: 400 with a JSON body (message, error type, request id), not 403 because the front-door routing layer turns a 403 from an IAM back end into an empty 500. The "not recorded" row in section 11 was removed. What the authorizer Lambda checks inside is in no available package, so it is left out | P1 hop 3b steps 11 and 12, section 7 error table; P2 section 11 | resolved for the model facts; the authorizer's inner checks are not recorded in any source |
| R2-05 | Section 6.1 lists the 13 registry attributes, which are optional (counts 22, 17, 4 of 23 records), the is-standard flag and the feature group, and drops the preview image. Hop 0 step 2: BRD version key applies to the BRD table only. Section 8: 272 and 212 are query rows, rows = records times attributes present; 23 records and 272 rows on November 18; 21 records and 212 rows on November 3-4 | P1 sections 6.1, 8, hop 0 step 2; P2 section 17.4 | resolved |
| R2-06 | Flow 7 step 1 gives the registry table counts: 5,271 hierarchical query rows on October 30, 2026 (21 records times 251) and 21 on November 3, 2026, exactly 251 times fewer. It says the ticket named the BRD table's query space as over 100,000. Section 17.4 has the same figures. How the limit is counted and the BRD table's own row counts are in no available source, so the text does not define them | P1 hop 0 step 6 (unchanged); P2 Flow 7 step 1, section 17.4 | resolved for the registry table; BRD table counts and the limit's counting rule are not recorded in any source |
| R2-07 | Hop 6: number maps to text and section maps to group, 15 distinct input types and 15 draw cases for 17 ids; the multi-select id was added on November 4, 2026, so 16 ids and 14 types were true before. Section 22 and 17.4 say the figures are two dates of the same code | P1 hop 6; P2 sections 17.4, 22 | resolved |
| R2-08 | Hop 10b has new step 60b: the second queue for the AI assistant's ingestion Lambda with its settings and the topic policy. The 5.2 diagram shows both consumers. Section 10 retries row states both queues | P1 hop 10b, section 5.2; P2 section 10 | resolved |
| R2-09 | Select-systems row c names the two saved items: the selective-systems-required toggle (set from the saved launch answers) and the selected-task list from a shared builder, sent in one update call. The exact stored key names and the empty-selection value are left out | P1 Flow 2 select-systems table row c | resolved in part; the empty-selection rule is not recorded in any source I could read |
| R2-10 | The "34 hours" is gone. Flow 7 step 3 and section 22 say opened November 1, resolved November 2, 2026. The opening and resolution clock times are in no source | P1/P2 Flow 7 step 3; P2 section 22 | resolved at day level; clock times not recorded in any source |
| R2-11 | Flow 1 now has step 10 (step hook: components grouped by section, one wizard step per section; with no page config, as for subscriptions today, the dashboard falls back to the commons config for its steps) and step 11 (the shared chain). The step order and the exact section-to-step mapping are in no source I could read (the launch website clone is not on this machine) | P1 Flow 1 steps 10 and 11 | resolved in part; step order not recorded in any source |
| R2-12 | A short text diagram added to Flows 4, 5 and 6 | P2 Flows 4, 5, 6 | resolved |
| R2-13 | Row reworded: the marketplace-id bug (marketplace id read as a country) is named, said to be in the row above, first touched in the September 2 change and fixed on September 21 and 22 | P2 section 16 row 2026-09-02 | resolved |

## Rule violations

| File:line | What changed | Status |
|---|---|---|
| P2 section 22 "(the 2.1 line)" | Now "the newest branch" in both places in that row | resolved |
| P1 Flow 1 step 1 "fallback-configs folder" | Now "a folder of static fallback configs" | resolved |
| P1 section 5.6 "D+P" | Now "A bundle product"; the long form is in no source | resolved |

## Earlier items (all 41 round-1 questions)

| ID | What changed | Status |
|---|---|---|
| R1-01 | No change needed; checked again in the files | resolved |
| R1-02 | Model facts added (R2-04); deny status 400 found in the model settings | resolved |
| R1-03 | No change needed; checked again in the files | resolved |
| R1-04 | No change needed; checked again in the files | resolved |
| R1-05 | Hops 10b and 11b made consistent (R2-01, R2-03) | resolved |
| R1-06 | No change needed; checked again in the files | resolved |
| R1-07 | The sentence about a general start rule was removed from DELIV; no source states the rule | not recorded in any source |
| R1-08 | No change needed; checked again in the files | resolved |
| R1-09 | No change needed; checked again in the files | resolved |
| R1-10 | No change needed; checked again in the files | resolved |
| R1-11 | Two saved items named (R2-09); empty-selection value left out | resolved |
| R1-12 | Wizard step hook added (R2-11) | resolved |
| R1-13 | No change needed; checked again in the files | resolved |
| R1-14 | No change needed; checked again in the files | resolved |
| R1-15 | No change needed; checked again in the files | resolved |
| R1-16 | Mapping given (R2-07) | resolved |
| R1-20 | No change needed; checked again in the files | resolved |
| R1-21 | Meaning of 272 given (R2-05) | resolved |
| R1-22 | No change needed; checked again in the files | resolved |
| R1-23 | No change needed; checked again in the files | resolved |
| R1-24 | No change needed; checked again in the files | resolved |
| R1-25 | No change needed; checked again in the files | resolved |
| R1-26 | No change needed; checked again in the files | resolved |
| R1-27 | No change needed; checked again in the files | resolved |
| R1-28 | Row reworded (R2-13) | resolved |
| R1-29 | No change needed; checked again in the files | resolved |
| R1-30 | No change needed; checked again in the files | resolved |
| R1-31 | No change needed; checked again in the files | resolved |
| R1-32 | No change needed; checked again in the files | resolved |
| R1-33 | No change needed; checked again in the files | resolved |
| R1-34 | No change needed; checked again in the files | resolved |
| R1-35 | Registry counts given (R2-06); BRD table counts are in no source | resolved |
| R1-36 | No change needed; checked again in the files | resolved |
| R1-37 | Security by layer now has the model facts (R2-04) | resolved |
| R1-38 | No change needed; checked again in the files | resolved |
| R1-40 | No change needed; checked again in the files | resolved |
| R1-41 | No change needed; checked again in the files | resolved |
| R1-42 | Searched research store, memory, websites, service and model code again; no source gives flag percentage, order or first allocation. The "not recorded" wording was removed from DELIV | not recorded in any source |
| R1-43 | No change needed; checked again in the files | resolved |
| R1-44 | No change needed; checked again in the files | resolved |
| R1-45 | No change needed; checked again in the files | resolved |

## Facts left out of DELIV and not recorded in any source

Team size; authorizer inner checks; BRD table query-space counts and the limit's counting rule; clock times of the config-store ticket; production dial-up percentage and order; who is paged; cause and fix of the three production fault windows (December 2025, June to July 2026, August to September 2026); count and duration of the November 3 beta failures; whether the November 5 production pin requests merged; whether the website's pipeline got integration tests after November 20; the bundle product's long form; which page ids and approved versions were registered for the bundle; payment provider internals; launch BRD wizard step order; the empty-selection value for select systems; whether a form library was discussed; what happened after November 20 in production.

## Design details added

None. Every added fact comes from the live code, the registry snapshot history or the earlier sources above.
