# Review round 1: line infor-c (Infor project 3, ERP REST APIs and Jenkins)

Reviewed: DELIV/infor/03-erp-rest-apis-jenkins.md (766 lines, about 83 KB) against ROOT/infor/03-erp-rest-apis-jenkins.md (1,470 lines, read fully, including SAFE MODE, sections 0 to 9 and question groups A to R) and ROOT/infor/00-overview.md (context only). Also read coverage-map.md, term-map.md, handover-v1.md.

## Counts

| Item | Count |
|---|---|
| Open questions | 22 (must 8, should 14) |
| Rule violations (line items) | 17 |
| Earlier questions | none (round 1) |
| Lint | 0 violations |
| number_coverage.py | 16 of 281 figures missing; 15 are section or HTTP-version numbers, 1 matters (R1-11) |
| Coverage-map rows spot-checked against DELIV text | 34 (all matched except rows noted in R1-01 and R1-05) |

Overall: coverage of the prep is strong. Almost every flow, number, decision and question has a place. The main problems are (a) section 16 turns the prep's own review log into invented 2021 events, (b) unsupported or tag-like status wording ("not confirmed", "planned", "model") used 50+ times, (c) who-did-what text that survived, and (d) several facts the prep calls "in the design" are stated as plain fact without a matching entry in section 22.

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R1-01 | must | 03 section 16 (whole table; heading "Design review (Aug to Dec 2021)") | Prep section 7 Review log (critic rounds on the prep doc itself) | Section 16 presents 11 "design review" rows, dated "Aug to Dec 2021", as things that broke. The prep's review log records critics reviewing the interview prep, not a 2021 design review. Which of these were real events, and when? The file also says no incident was recorded, so the table contradicts its own lead-in. | State "Not applicable: no incidents recorded" and move each pitfall (stage output lost, API tests run before deploy, old pod passes health check, one bad row fails batch, half-written job, GET creates export, correction to another pay code, unenforced one-job-per-key, lease by pod name, agent wasted on PR build, nightly re-push) into sections 10, 14 and 18 as design reasons with no dates and no "Design review" label. |
| R1-02 | must | 03 sections 17 and 22 | Prep P21 and overview N20 | The prep question P21 says the dashboard shows 650,000 numbers; the file says about 645,000. The prep resume bullet and several other places use 650K. The difference is not listed in section 22. | Add a row to section 22: figure used 645,000 (40 x 8 x 672 x 3 = 645,120 arithmetic), other figure about 650,000 (rounded figure used for the dashboard bullet). Show the math. |
| R1-03 | must | 03 whole file (about 34 "not confirmed", 8 "planned", 6 "model", 2 "expected") | Prep [CONFIRM] items 1 to 30; RULES 3.4 and 3.7 | Status words work as tags (the same job as [CONFIRM] or [GUESS]) and break rule 3.7. They also make the facts read as doubtful in the body (for example the lease, failure cap and key lifetime are "planned" in sections 6 and 8 but stated plainly in section 9.3). Which items are story facts (state plainly, as in the prep) and which are genuinely unknown (move to section 22)? | State each prep-story detail plainly (lease 10 minutes, 20% cap, 24-hour key, 10,000-row cap, 1,000-row chunks, about 130 and 50 split, January 2022 pilot, one pay cycle fallback). Keep a single place, section 22 "Not recorded in any source", for what the sources do not give. Remove "(not confirmed)", "(planned ...)", "(model)", "(expected ...)" from the body and table cells. |
| R1-04 | must | 03 sections 9.3, 9.4, 10, 18 | Prep section 6 "Do not claim" last bullets; section 8 items 3, 24, 26, 27 | The prep says four things hold only "in the design" until confirmed: the one-open-export rule, VOID rows, the unique index on running jobs, premium-pay approval. The file states the first three as plain fact and none appears in section 22. A reader cannot tell design from what shipped. | Add to section 22 "Not recorded": whether the database enforced one running job per tenant and type; whether one open export per tenant existed; whether void rows existed; whether payroll acknowledged exports (prep item 3 asks "acknowledgement, or did payroll just read?"); whether the export was created by POST or by the first GET. State the design neutrally ("the design is ...") in the flows. |
| R1-05 | must | 03 section 13 (lines 521, 608), section 22 (line 711) | Prep 3.9 "Who wrote them", L3, Safe answer "How many of the 180" | The file says about 130 tests were written by "the developer who set up the project", "the main developer" and about 50 by QA. That is contribution share. Rule 3.3 skips ownership and credit. | Say "the suite was written by the team: developers and QA, QA mostly edge cases" with no counts by person. Remove the 130/50 figures from sections 13, 17 and 22, or keep only "130 + 50 = 180" as team split developers vs QA (without "main developer"). |
| R1-06 | must | 03 section 4 (line 84), 12 (line 498), 18 (line 660), 21 | Prep M2, M3, M4, M5, P12 | Personal behavioral stories are kept as facts about an unnamed person: "a tech lead who was also a mentor", "cursor paging was proposed in review with a quick measurement ... agreed by the tech lead", "the first pipeline file was learned from the declarative syntax docs", "a short runbook was written". These are who-did-what and coaching. | Keep the engineering facts only: cursor paging was chosen over offset after measuring deep pages; a runbook for import jobs exists; the merge run was held near 15 minutes to answer concern about slow merges. Drop "proposed", "learned", "agreed by the tech lead", "mentor". |
| R1-07 | must | 03 section 17 ("What is not claimed"), section 21 point 6, section 3 | Prep section 6 "Do not claim", N4 | The "What is not claimed" paragraph copies the prep's "Do not claim" coaching list ("Do not claim ..."). Lesson 6 ends "That is why only release-checklist time is claimed", which is interview coaching. | Rewrite as scope facts in section 17: what the 50% covers (manual release checklist work for this service) and what was not measured (release frequency, lead time, defect escapes, import speed, dollar savings). Cut "claimed" wording and the last sentence of lesson 6. |
| R1-08 | must | 03 section 6, rows for pay-code mapping and employees; section 9.3 pass 1 | Prep 3.1, 3.5, 3.6, D4, D8 | Pass 1 is said to "parse, validate and map every row", but the file never states what "map" produces for each resource: external store id to internal org-unit key, interval to UTC plus local work date, the unknown pay or org code as a row error. A new engineer cannot tell what is mapped at import and what at export. | In 9.3 add a table: resource, input field, lookup, output field, error code if missing (employees: home org unit external id; org units: parent external id; volume drivers: store external id and time zone; timecards export: pay-code mapping outbound). |
| R1-09 | should | 03 section 9.5 and 10 | Prep R11 | R11 asks why a repeated create-export POST returns 200 with the same export but a repeated acknowledgement with different counts returns 409. The reason (same request again is a safe retry; different counts means payroll read something different and must not be hidden) is not stated. | Add the two-line reason to section 9.4 rules, or to section 18 as a decision row. |
| R1-10 | should | 03 section 12 | Prep P22, R15, section 6 | "668 in the spring change week" is a new number with no math. Prep gives 672, 676 (fall) and 92-interval spring day only. | Show 672 - 4 = 668 (a 23-hour day has 92 intervals, 4 fewer than 96), or remove 668. |
| R1-11 | should | 03 section 9.4 and 7 | Prep 3.7 ack example (recordCount 699812, totalHours "4861233.25") | number_coverage flags the total-hours figure. The file gives the record count but not the total-hours example, so the check numbers (count plus total hours) have no worked example. | Add the example: 699,812 records and 4,861,233.25 hours, with the meaning (sum of hours over all rows in the export, void rows adding zero). |
| R1-12 | should | 03 section 7 | Prep 3.3 error list JSON; 3.2 | The shape of the job-error list response is not described: job id, page, size, total errors, and a list of items with row, field, code, message. The job-status response fields beyond job id, status, row count are not listed (counts of good and bad rows?). The timecard page response (rows plus next cursor) is only implied. | Add a short "Response fields" table for: batch accepted, job status, job errors page, export created, timecard page, acknowledgement response. |
| R1-13 | should | 03 section 9 (flows E, F, H, I, J) | RULES section 5 item 9 | The template asks a text sequence diagram per flow. Flow E (correction), F, H, I and J have none. | Add short text sequence diagrams, at least for E (correction over two exports) and H (three merges, two runs). |
| R1-14 | should | 03 section 5 and glossary | Prep A3, A1, section 3.1 | The volume-driver explanation omits the downstream chain: forecast predicts the volume, labor standards turn it into staff needs per 15 minutes, then schedules. "Labor standards" is not in the file. | Add one sentence in section 2 or 4 and a glossary row "Labor standard". |
| R1-15 | should | 03 glossary | Terms used in the file | Used but not defined: SFTP, CSV, Maven, Surefire, Failsafe, JUnit 5, Mockito, Docker, Helm, Ansible, Actuator, Swagger, JDBC, JPA, Bean Validation, Spring Security, SonarQube, Jenkins stash step, Kafka, outbox. | Add rows (public meaning only). |
| R1-16 | should | 03 glossary, Public references | Prep section 9 Sources | The prep lists 13 sources; the file lists 11. Missing: the Infor ION API SDK page (OAuth 2.0 inbound calls) and the springdoc features page. | Add both public links (titles only; no copied text). |
| R1-17 | should | 03 section 2 ("Where the work sits"), 17 ("Pre-existing relationship") | Overview section 0 flow diagram and N20 | The dashboard is called "a later project" and the premium-pay project "a later project (premium pay from shift swaps, 2022)". Prep calls it "shift billboard" and only the outbox project (bullet 1) is dated 2022. The order of the dashboard project relative to this one is not given in any source read. "Pre-existing relationship" is an odd, confusing heading. | Call them "the dashboard project" and "the outbox and premium-pay project" without "later" unless a source gives the order. Rename the heading to "How these numbers relate". |
| R1-18 | should | 03 section 22 | Prep section 8 items 9, 16, 17, 22 | "Not recorded" lacks: who owned the release checklist, the issue tracker and wiki tools, whether client IT tested in a client test environment or staging, the merges-per-sprint source. Prep marks them [CONFIRM]. Also the file states client IT used "a client test environment" (sections 4, 5) as fact. | Add these items to the not-recorded paragraph (neutral wording) and keep section 4 and 5 as the prep story. |
| R1-19 | should | 03 section 22, row 3 and 6 | RULES 3.6 | Rows say "Overview and this file", "model figure", "Most of them; QA wrote the rest". These refer to prep files and coaching phrases, not to figures that differ. Rule 3.6 wants the figures that disagree. | Keep only true disagreements: 15 minutes vs 50 and 95 minute caps (explained), 650,000 vs 645,000, late Aug to Dec project window vs January 2022 pilot, and the manual regression share (7 of 16 hours, about 44%). Remove rows 3, 4 and 5 (same figures or ownership). |
| R1-20 | should | 03 section 9.7 and 14 | Prep 3.8 plugin list, Docker login, emailext | Small prep details not stated: the registry login pipes the secret on standard input; the failure mail uses the recipient providers "culprits" and "developers" (stated); the Sonar environment wrapper; the build discarder keeps 30 builds (stated). Only the stdin-login and the Sonar environment wrapper are missing. | Add one line each, or note they were left out as minor. |
| R1-21 | should | 03 section 13 | Prep F1, F8, N7 | Spring "slice tests" are named, but there is no figure or list of what they cover, and the prep gives none. Fine. However the file never states how many tests are Spring slice vs plain unit among the 450. | Say "not recorded" in section 22 (the 450 is unit plus slice, split not given), or state that 450 is "unit tests" as in the prep. |
| R1-22 | should | 03 section 15 | Prep G6, section 3.11 | Alarm thresholds are not given (how old a queued job triggers an alarm, how close to the cutoff counts as "near"). | Add to not-recorded, or give neutral wording ("thresholds not recorded"). |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| 03:84 | "a tech lead who was also a mentor" | 3.3 (ownership, personal role) |
| 03:498 | "A quick measurement of deep pages was shown in review, and cursors were chosen" | 3.3 who-did-what |
| 03:509 | "Split of the API tests (model):" | 3.7 tag-like label |
| 03:426 | "Time per merge run (model that adds up to about 15 minutes):" | 3.7 tag-like label |
| 03:521 | "About 130 were written by the developer who set up the project and about 50 by QA ... (the split was not confirmed). One developer set up the API-test project, base class and data helpers." | 3.3 contribution share; 3.7 |
| 03:608 | "API tests by the main developer and by QA (not confirmed)" | 3.3; 3.7 |
| 03:623 | "What is not claimed. ..." (coaching list) | 3.3 interview coaching |
| 03:625 | "Pre-existing relationship to other numbers." | 3.8 unclear label; see R1-17 |
| 03:660 | "Cursor paging for timecards was proposed in review ... agreed by the tech lead ... The first pipeline file was learned from the declarative syntax docs" | 3.3 who-did-what |
| 03:699 | "That is why only release-checklist time is claimed." | 3.3 coaching |
| 03:711 | "Test authorship ... About 130 by the developer, about 50 by QA" | 3.3 |
| 03:712 | "Overview and this file" | 3.7 source note naming an internal item; 3.6 |
| 03:710 | "A model figure; not confirmed" | 3.7 |
| 03:151, 481 | "No bank details or national ids in WFM (expected, not confirmed)" | 3.7 |
| 03:90, 99, 151 and about 31 other places | "(not confirmed)", "(planned value, not confirmed)", "(not confirmed with the client)" | 3.7; see R1-03 |
| 03:7 | "Short form used elsewhere" | 3.7 source note |
| 03:579-595 (section 16) | "Design review (Aug to Dec 2021)" dated rows | 3.4 invented facts; see R1-01 |

No names, aliases, code identifiers, URLs (outside the Public references table), tracking IDs or Amazon terms found. The read-through for internal names written as plain words found none. "Infor", "ION", "Infor OS", "Hyderabad" are allowed or public. "LFSO" in the glossary is an Infor module name used in the prep and is public product language.

## Design details added beyond the prep files (non-Amazon line)

The handover says none were added. Reading the file against the prep, these are small additions, all consistent with the prep and with public tool behavior; none contradicts the prep:

1. Section 6: the Employee field list "name, work email, job code, home org unit, status" (prep gives names, work email, job code, hire and end dates, hourly rate; "home org unit" comes from the validation example).
2. Section 6 and 8: the idempotency record, export and mapping table field lists are inferred from the prep table names.
3. Section 9.6 and 9.9: "about 02:00" cron (prep: a cron of 2 a.m. hour) and "Monday after the pay period ends" (prep diagram).
4. Section 5: Spring Security resource server, Bean Validation starter note (prep gives these).
5. Section 9.7: "Docker agent", "Maven agent with JDK 11" are agent labels from the sketch.
6. Section 12 "92 on the spring change day": prep says 92 (N0).

One tension with the prep: section 17 says the prod hand-off "stayed at about 1 hour but became more useful"; the prep (N6) marks that as unconfirmed. Treat with R1-03.

## Spot-check notes (30 or more coverage-map rows)

Checked and matched: bullet and short bullet; 60-second and STAR facts; section 0 facts 1 to 8; 12 endpoint table; batch request and errors; split of checks; very large inputs; controller and envelope; row checks; problem handler; idempotency check and race; JDBC upsert; job statuses; claim SQL, heartbeat, fencing, order between batches; mapping table; export flow and corrections; Jenkinsfile stages, options, timeouts, notes; time table; REST Assured test shape and split; security; deploy and timeline; question groups A to R (all numbers present: 16 and 8 hours, 13 and 5 hours, 22 calls, 2,000 calls, 700 pages, 6.25 hours, 95 and 50 minutes, 676 and 672, 25 and 23 hours, 9 paid hours).
