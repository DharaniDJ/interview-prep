# Review round 2: line infor-c (Infor project 3, ERP REST APIs and Jenkins)

Reviewed: DELIV/infor/03-erp-rest-apis-jenkins.md (now about 87 KB, read fully, including the Glossary) against ROOT/infor/03-erp-rest-apis-jenkins.md (1,470 lines, read fully: SAFE MODE, sections 0 to 9, question groups A to R), plus ROOT/infor/00-overview.md context, coverage-map.md, term-map.md, handover-v1.md, review-round-1.md and response-round-1.md. Line numbers below are file line numbers in the DELIV file.

## Counts

| Item | Count |
|---|---|
| Open questions | 14 (must 2, should 12) |
| Rule violations (line items) | 9 |
| Earlier questions (22 from round 1) | resolved 18, partly 4, not 0 |
| Lint | 0 violations |
| number_coverage.py | 14 of 281 figures missing; 12 are HTTP versions or section numbers, 2 matter (R2-11) |
| Coverage-map rows spot-checked against DELIV text | 36 (all matched; one stale label, see R2-10 note) |

Overall: round 1 fixes landed. No names, code identifiers, URLs outside the Public references table, tracking IDs, tags or Amazon terms found; no "not confirmed", "planned" or "model" words remain. The remaining gaps are (a) the payroll export is described by its rules but not by how the service knows which days are new or changed, (b) several facts are stated as plain story in the body and also listed as "not recorded" in section 22, and (c) a few who-designed and personal-story sentences survive.

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R2-01 | must | 03 sections 6, 9.4, 9.5 (export entity and flow D step 1) | Prep 3.7 snapshot, delta, corrections; G3, P2, R4, R12 | The export is "a snapshot of approved lines on days new or changed since the last acknowledged export", but the file never says how the service knows a day is new or changed, what the first export of a tenant contains, where the snapshot rows live while payroll reads 700 cursor pages (the export entity holds only counts), or what raises a day's version (a manager edit after export? a premium line?). A new engineer cannot rebuild the delta or the cursor. | In section 6 and 9.4 add: the change marker on a timecard day (version or last-changed time compared with the last acknowledged export), the first-export rule (all approved days up to the period end), whether the snapshot is stored as a copy of rows or as day ids plus versions, and which events create a new version. If the prep gives none of this, add it as design detail that fits the prep (exports are stable under cursor paging, so something fixes the set) and list it in the response as an added design detail. |
| R2-02 | must | 03 sections 4, 5, 9.7, 9.10, 11, 14, 15, 17 against section 22 | Prep section 8 items 3, 7, 8, 12, 14, 17, 22, 28, 30; "Do not claim" last bullets | Round 1 asked to state story facts plainly and list unknowns once. Several items are now both plain fact in the body and "not recorded" in section 22, or stated plainly and missing from section 22. A reader cannot tell which the sources support. Items: (1) failure notice by email (9.7, 15) while 22 lists "the failure-notice channel"; (2) premium-pay lines "are system-approved" (line 399) while 22 lists premium-pay approval; the prep says "in the design"; (3) the old file path stays "for one pay cycle" (14, 20) while 22 lists "the length of the fallback" and the prep marks the fallback itself unconfirmed; (4) gateway rate limits and the 429 code (5, 8, 9.1, 10, 11) while 22 lists only the values, not whether limits existed; (5) "HTTPS only at the gateway and inside" (11) while 22 lists it; (6) a release job that promotes to staging (5, 9.10, 14) while 22 lists "who deployed to staging"; (7) "About 25 merges per sprint, measured by Git history" (17) while 22 lists "the source of the merges-per-sprint figure"; (8) the hand-off to DevOps "stayed at about 1 hour but carries more information" (17), not in 22 (prep item 17); (9) "No bank details or national ids" (6, 11), not in 22 (prep item 12); (10) client IT tested in a client test environment (4, 5, 13) while 22 lists it. | For each item pick one treatment and apply it to every place it appears: either state it as the design or story with neutral wording ("in the design", "the plan was") and keep the 22 entry for the unknown part, or move it out of the body. Add items 8 and 9 and the "did rate limits exist" and "did the fallback exist" questions to the section 22 list. |
| R2-03 | should | 03 sections 7 (status table), 9.4 step 3 | Prep 3.7 acknowledgement; P18, R11 | An acknowledgement for an already acknowledged export, with counts that differ from the export, fits two rows: 409 ("acknowledged with different counts") and 422 ("counts do not match the export"). The order of the two checks is not stated. | State the check order in 9.4: for example, first the export's status, then the count match, and name the code for each combination (open and matching: 200; open and not matching: 422; acknowledged and same counts: 200; acknowledged and other counts: 409). |
| R2-04 | should | 03 sections 9.6, 13 | Prep D6, P22, 3.6 "Same edge case as bullet 2" | The prep says the daylight-saving handling reused what the team had learned from the earlier forecasting daylight-saving defect, and that the timecard tests covered both the 25-hour and 23-hour days. The file lists daylight saving only in the volume-driver test row and never links this handling to the daylight-saving defect project. | Add one sentence in 9.6 that the same edge case was fixed earlier in the forecasting module (project 2), and in section 13 say that the timecard tests also cover both clock-change days. |
| R2-05 | should | 03 sections 9.2, 9.3 (pass 1) | Prep 3.3 PUT example, 3.4 row checks, D8, 3.6 | Row checks are listed in full only for volume drivers. For employees and org units the file gives only the home-org-unit and parent lookups, and the PUT example (hire date in the future, blank home org unit). A new engineer cannot say what makes an employee row or an org-unit row invalid (required fields, date order, status values, rate format, unknown parent, parent cycle). | Add a short table: resource, field, rule, error. Use the prep's examples first; for the rest, state "not recorded" in section 22 instead of inventing rules. |
| R2-06 | should | 03 sections 9.3 failure paths, 10 | Prep P3 | P3 asks what the client sees and what is in the database after 6 of 10 chunks. The file says the job stays running, but not that the 6 committed chunks are already readable through the read endpoints while the job still shows running, nor that the client cannot yet trust the batch. | Add one sentence to 9.3 failure paths and the section 10 row: the first 6 chunks are committed and visible to reads; the job shows running; the redo overwrites with the same values. |
| R2-07 | should | 03 sections 7, 9.2, 15 | Prep 3.3 "optional batchGroupId" | The batch-group id "links the calls of one file", and the prep says it lets support see the calls of one logical file together. The file does not say where it is stored, which endpoint or runbook step uses it, or what happens when it is absent. | Say where it is saved (job record), how support finds jobs by group (not through the 12 endpoints), and that it has no effect on processing. Mark any part the sources do not give as not recorded. |
| R2-08 | should | 03 sections 5, 9.7, 14 | Prep 3.8 deploy script, wait-version, 3.11 | The file mentions pods, rolling deploys, a deploy script and a version-wait script, but never says what runs the service (a container orchestrator), what the deploy step does (pull the image by commit id, roll the pods), where the image registry sits, or what happens when a deploy or the API tests fail (is QA left on the bad build, rolled back, or redeployed by the next merge?). The template section 14 expects deploy and rollback. | Add a short "Deploy steps" list: pull by commit id, rolling update, health, version wait, tests. State rollback as "not recorded" in 22, or say that QA keeps the failed build until the next merge, if the prep implies it (it does not say). |
| R2-09 | should | 03 section 10 table "Failure modes the design avoids" | Prep 7 Review log (critic findings) | R1-01 is only partly fixed. The column "Cause it avoids" still reads as a history of defects of this build: "the root build had no service module", "Failsafe bound in the same build as the unit tests", "One job per key held by convention only", "Lease identified by pod name". The sources record these as critic findings on the prep doc, not as events in the project. | Rename the columns to "Risk" and "Design response" and phrase each risk as a general hazard ("a single-module build lets unit and API tests run together"). Drop wording that implies the team shipped the faulty version. |
| R2-10 | should | 03 section 22 rows 4 and 5 | RULES 3.6; R1-19 | R1-19 asked to keep only true disagreements. Row "Manual regression share" ("Same figure, rounded wording") and row "Timecard-day rows" ("Fewer in practice") are not two sources giving different figures. Row "Project window" compares a project window with a pilot date; that is a clarification. The coverage-map still points the prep "Do not claim" list to "D 17 (what is not claimed)", a section that was renamed. | Keep the true differences: 15 minutes against 50 and 95 minutes (caps), about 645,000 against about 650,000, and the dashboard project order if a source gives one. Move the others into section 17 text. Fix the coverage-map label (writer side). |
| R2-11 | should | 03 section 9.7 and 12 (API test timing) | Prep 3.8 test timing, section 6 arithmetic checks | number_coverage flags 0.85 s: the prep gives 140 simple tests at about 0.85 s each (about 120 s) next to 40 import tests at about 3 s (about 120 s). The file says "under a second each (about 120 s)", so the 240 s total cannot be rebuilt from stated per-test figures. | Add: about 140 simple tests x about 0.85 s = about 120 s; about 40 import tests x about 3 s = about 120 s; total about 240 s = 4 minutes. |
| R2-12 | should | 03 sections 9.4 (premium pay bullet), 9.5 | Prep R12 | R12 says the late premium is paid in the next cycle. The file says the late premium goes out in the next export as a new row and that "the exported period is not changed", but not which pay cycle pays it. | Add the sentence: the premium is paid with the cycle that processes the next export. Mark the client's actual rule as not recorded (it is already in the 22 list). |
| R2-13 | should | 03 section 18 "Cross-project comparisons" | Prep R16 | R16 gives three reasons for not adding a server-side rollup: the dashboard API belonged to another team, that team's release was already planned, and moving work to the server does not remove it (the follow-up was written up). The file gives the first and a variant of the last, not the "release already planned" reason or the written follow-up. | Add the two missing facts. |
| R2-14 | should | 03 sections 7 (endpoint 11, response fields) | Prep 3.1, 3.5 | Endpoint 11 says "Status and counts of one batch" but the response-fields table lists job id, status and row count only. A client cannot learn how many rows were saved and how many failed except by paging the error list. | State what "counts" holds: total rows, good rows saved, bad rows, or total only. If the prep gives only the total, state that and say the bad-row count comes from the error list total. |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| 03:82 | "Architect and tech lead ... design the background-job, lease and export flows" | 3.3 who designed what |
| 03:244 | "The architect and tech lead met client IT and wrote the contract as an OpenAPI draft" | 3.3 who did what (the fact "the contract was agreed with client IT and written as an OpenAPI draft" needs no role) |
| 03:685 | "REST with JSON (the architects' decision)" | 3.3 who decided |
| 03:700 | "influencing concern about slowing merges went away" | 3.3 leftover of the behavioral question "influencing without authority" |
| 03:712 | "The pipeline grew stage by stage ... each stage working before the next was added, starting from a small pipeline on a test repository." and "The concern that API tests on every merge would slow merges was answered by ..." | 3.3 personal learning and influencing stories (prep M2, M3) |
| 03:732 | "Engineer joins the Workforce Management team in Hyderabad" | 3.3 career and role timeline row; belongs in 00-context only |
| 03:762, 03:763 | Section 22 rows "Manual regression share" and "Timecard-day rows" | 3.6 not a figure that differs between sources |
| 03:531, 532, 538, 539 | "Cause it avoids" cells that read as past defects | 3.4 (history not in a source); see R2-09 |
| 03 (whole file) | File is about 87,450 bytes, over the roughly 80 KB limit; it is not split | Section 2: a project file over about 80 KB is split into NN-<slug>-part-1.md and part-2.md, and the README lists the parts. The writer's note says the integrator may split; the rule says the writer splits. Suggest the split after section 9 (part 1: sections 1 to 9; part 2: sections 10 to 22 and Glossary). |

No names, aliases, code identifiers, URLs (outside the Public references table), tracking IDs or Amazon terms were found. The read-through for internal names written as plain words found none. "Infor", "ION", "Infor OS", "Hyderabad", "LFSO" are allowed or public.

## Earlier questions (round 1)

| ID | Status | Note |
|---|---|---|
| R1-01 | partly | Section 16 is now "Not applicable" and the dates are gone. The section 10 table still words some risks as past defects (R2-09). |
| R1-02 | resolved | Section 22 row shows 645,000 with the math (40 x 8 x 672 x 3 = 645,120) and the 650,000 figure. |
| R1-03 | resolved | A search for "not confirmed", "planned", "model" and "expected" finds none. Story values are plain. The mix of plain and not-recorded items is a new problem (R2-02). |
| R1-04 | partly | A note at the start of section 9 and section 22 now cover the unique index, one open export, void rows, acknowledgement and POST against first GET. Premium-pay approval (line 399) is still plain fact, and the hand-off change and no-bank-data facts are not in 22 (R2-02). |
| R1-05 | resolved | No 130 or 50 split remains; the suite is written by "the team". |
| R1-06 | partly | "mentor", "proposed" and "agreed by the tech lead" are gone. The personal-story sentences in section 18 (line 712) and "influencing" (line 700) remain. |
| R1-07 | resolved | "Scope of the numbers" replaces the claim list; lesson 6 no longer ends with the coaching sentence. |
| R1-08 | resolved | Mapping table in 9.3 (resource, input, lookup, output, error). Tested against prep 3.1, 3.5, 3.6, D4, D8: matches. |
| R1-09 | resolved | Reason for 200 on a repeated create and 409 on a different repeated acknowledgement is in 9.4. |
| R1-10 | resolved | 668 = 672 - 4 with the 23-hour reasoning is in section 12. |
| R1-11 | resolved | The 699,812 records and 4,861,233.25 hours example is in 9.4. |
| R1-12 | resolved | Response-fields table in section 7 (see R2-14 for the counts detail). |
| R1-13 | resolved | Sequence diagrams exist for flows A, B, C, D, E, G, H, I and J; flow F is a table. |
| R1-14 | resolved | Forecast to labor standards to schedule sentence in section 2 and a glossary row. |
| R1-15 | resolved | The glossary lists SFTP, CSV, Kafka, Outbox, Maven, Surefire, Failsafe, JUnit 5, Mockito, Docker, Helm, Ansible, Actuator, Swagger UI, JDBC, JPA, Bean Validation, Spring Security, SonarQube and the stash step. |
| R1-16 | resolved | 13 public links; all 13 prep sources are present. |
| R1-17 | resolved | "later" is gone; the heading is "How these numbers relate"; the order of the dashboard project is in section 22. |
| R1-18 | resolved | The four items (checklist owner, tracker and wiki tools, client test environment or staging, merges-per-sprint source) are in section 22; each is truly absent from the prep. See R2-02 for the plain-fact overlap. |
| R1-19 | partly | Rows 3 and 4 of the old table were removed or reworded, but two non-disagreements remain (R2-10). |
| R1-20 | resolved | The standard-input registry login and the Sonar environment wrapper are in 9.7. |
| R1-21 | resolved | The unit and slice split is "not recorded"; checked: the prep gives only about 450 and "Spring slice tests" with no count. |
| R1-22 | resolved | Alarm thresholds are listed as not recorded; checked: absent from the prep. |

Check of each "not recorded" item against the prep (all truly absent, except where noted): client name and vendors; real database; JWT check location; scopes or roles; JaCoCo threshold; Sonar edition; deploy mechanism type; failure-notice channel (the prep sketch uses email, so the body wording is the sketch, see R2-02); staging approval; monitoring tool; payroll cutoff; overnight rule; correction rule; repeated-hour treatment on the forecast side; pilot date; the order of the dashboard project. Premium-pay approval: the prep gives a design statement ("in the design, system-approved"), so the body should say "in the design" (R2-02).

## Design details the writer added beyond the prep files

The handover says none; reading against the prep, these are small additions. All fit the prep and public tool behavior; none contradicts the prep.

1. Section 6 export entity fields (status open or acknowledged, pay period end, record count, total hours) and idempotency record fields (request hash, job id, created time), inferred from table names.
2. Section 7 response-fields table (job status, errors page, export created, timecard page, acknowledgement) beyond the prep's JSON samples.
3. Section 9.3 mapping table: per-resource lookup and error (built from the prep row checks and D4, D8).
4. Section 9.9 "about 02:00" for the prep's cron hour-2 expression; section 5 "Spring Security resource server" (prep gives it).
5. Section 9.4 "alert goes to the support team" without a channel (prep gives alert, channel unconfirmed).
6. Section 13 "SonarQube Community Edition has no branch or pull-request analysis" (public fact; the prep says "I think Community").
7. Section 5 "Platform facts" table: public documentation only.
No contradictions with the prep found. Two items need a treatment decision: the prep marks them unconfirmed but the body states them plainly (R2-02).
