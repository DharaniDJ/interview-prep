# Response round 3: dbrd

P1 = 01-dynamic-brd-part-1.md, P2 = 01-dynamic-brd-part-2.md. Part sizes after edits: P1 about 78 KB, P2 about 56 KB.

| ID | What changed | Where | Status |
|---|---|---|---|
| R3-01 | Step 24 now points to new steps 24a to 24g: five stages, completion rules, unlock rules, requirements lock and edit-draft reopen, landing-step rule, landing latch and the controller's wait for config keys and answers, optimistic override. Read from the live dashboard controller and step generator | P1 section 9 Flow 2 hop 5 | resolved |
| R3-02 | Duplicate rule (same business, same feature id, overlapping country codes, duplicate-onboarding error) and the own launch source (business list, select-systems catalog, storage listener) stated with the November 10 date; "uniqueness key" sentence replaced; timeline rows added | P1 hop 1 step 4, section 7; P2 section 10 idempotency, section 20 | resolved |
| R3-03 | Operator list corrected to six; unset rule per mechanism (equals and not-equals read unset as "false", in does not, is-defined treats unset or empty as absent, ordering is numeric); drop-and-fall-back rule for empty groups | P1 hop 6 field table, steps 33, 37, 38 | resolved |
| R3-04 | Select-systems rows rewritten as steps a to f: seed rule, payload builder rules (two input keys, selected-task map, dependencies, disabled group, empty group), selective flag, request shape and version rule, toasts, skipped-task effect, toggle-off value | P1 select-systems table | resolved |
| R3-05 | BRD snapshot figures added: 505 hierarchical rows and 1 plain row for one record (development stage version 4, October 21, 2026; read from the cached package). 251 is stated for the registry table only. 21 x 505 = 10,605 is below 100,000 | P1 hop 0 step 6; P2 Flow 7 step 1, section 17.4, section 20 | resolved for the multiplier. What the 100,000 limit counts: not recorded in any source |
| R3-06 | New step 33a: extraction flag icon, where it is drawn, what it means, that no flag means no icon | P1 hop 7 | resolved. Who builds the flag list for the launch website provider: not recorded (the website source is not on this machine) |
| R3-07 | Step 54 now says one key is always added and three are conditional, adds the "still being set up" stop and the rebuild with the save-payload builder; step 59 names validation and invalid-input exceptions | P1 hop 10 steps 54, 59 | resolved |
| R3-08 | Create path's workflow-name lookup has no country key since November 3; page and detail lookups send ANY | P1 hop 1 step 3; P2 Flow 4 step 1 | resolved |
| R3-09 | Step 76 gives one rule per handler plus the common cancel-schedule and mark-canceled steps; the November 14 agent-planned skip is not described (not on the main line) | P1 hop 11b step 76 | resolved |
| R3-10 | No change. The launch BRD wizard step order and section-to-step map are in no source on this machine | P1 Flow 1 steps 10, 11 | not recorded in any source. Would settle it: the launch website source, which is not checked out here |
| R3-11 | Guess removed; the two figures stand | P2 section 17.4 | resolved |
| R3-12 | One figure, 2.3% (175 of 7,466), in section 10 and 17.1 | P2 section 10 | resolved |
| R3-13 | Details page display rules and the two-month date rule added; the back end stores the date and no check was found in the create path | P1 hop 1 steps 1, 2 | resolved |
| Violation GLOS:37 | "Bundle product"; "D+P" added to the forbidden terms | glossary.md; extra-terms.txt | resolved |
| R1-07, R1-42 | Searched again earlier; no new source | not applicable | not recorded in any source (a general start rule; production dial-up order and percentages, which live in the experiment tool) |

Design details added: none. Every addition comes from live code read-only (dashboard controller and step generator, select-systems step and payload builder, confirm hook, visibility parse and evaluate, extraction flag, launch data service commits of November 3 and 10, task-type listener edit handlers) or the cached BRD snapshot files. No AWS call, no sign-in.

Earlier questions carried in the review:

| ID | What changed | Where | Status |
|---|---|---|---|
| R2-01 | resolved earlier; unchanged | see above | resolved |
| R2-02 | resolved earlier; unchanged | see above | resolved |
| R2-03 | resolved earlier; unchanged | see above | resolved |
| R2-04 | resolved earlier; unchanged (authorizer inner checks stay not recorded) | see above | resolved |
| R2-05 | resolved earlier; unchanged | see above | resolved |
| R2-06 | BRD table counts added (R3-05) | see above | resolved |
| R2-07 | resolved earlier; unchanged | see above | resolved |
| R2-08 | resolved earlier; unchanged | see above | resolved |
| R2-09 | answered from live code (R3-04) | see above | resolved |
| R2-10 | resolved earlier; unchanged | see above | resolved |
| R2-11 | feature adoption wizard answered (R3-01); launch BRD wizard not recorded (R3-10) | see above | not recorded in any source |
| R2-12 | resolved earlier; unchanged | see above | resolved |
| R2-13 | resolved earlier; unchanged | see above | resolved |
