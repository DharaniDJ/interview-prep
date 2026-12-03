# Review round 3: line infor-c (Infor project 3, ERP REST APIs and Jenkins)

Reviewed: DELIV/infor/03-erp-rest-apis-jenkins-part-1.md (sections 1 to 9, 53,813 bytes) and part-2.md (sections 10 to 22 and Glossary, 38,775 bytes), read fully, against the prep file (1,470 lines: SAFE MODE, sections 0 to 9, question groups A to R; I re-read sections 3.5 to 3.7 and groups N, P and R line by line, and checked the rest by headings and searches), coverage-map.md, term-map.md, review-round-1/2.md and response-round-1/2.md.

## Counts

| Item | Count |
|---|---|
| Open questions | 12 (must 3, should 9) |
| Rule violations (line items) | 14 |
| Earlier questions (round 2: 14 R2 + 9 V2 + 4 carried R1) | resolved 24, partly 3, not 0 |
| Lint | 0 violations |
| number_coverage.py | 13 of 281 figures missing; all trivial (HTTP versions, section numbers, a question count). None matters. |
| Facts checked against DELIV text | 22 coverage-map facts checked by search (all matched), plus the full read of both files |

Overall: round 2 fixes landed and the file reads as a complete project description. The one theme left is rule 3.4. This is a non-Amazon line, so unknowns that prep numbers or public tool docs can settle should be settled in the text. The text still carries a long "Not recorded in any source" block and many inline "not recorded", "in the design", "in the story", "in the sketch" and "in the plan" labels. These are source notes, not facts. The remaining open questions are small design gaps.

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R3-01 | must | part 2 section 22 ("Not recorded in any source", about 16 bullets); part 1 sections 7 (batch request), 9.4 (premium bullet), 9.6 and 9.7 step 5; part 2 sections 12, 13, 14, 15, 16, 17 | Prep section 8 [CONFIRM] list; 3.4 to 3.11 | The user asked that no "not recorded" or design-detail label sit in the text. About 25 places still say "not recorded", "is not recorded", "was not measured", "none is claimed", "in the design", "in the story", "in the sketch", "in the plan", "design intent". Each unknown that public tool docs or prep numbers can settle should become a plain statement. | Settle each and delete the label. Resolvable with public docs or prep numbers: database (state PostgreSQL, with the Oracle and SQL Server variants already given); where the JWT is checked (the gateway checks the token and tenant, the service checks signature, issuer and expiry again as a resource server; both are already stated, so drop the "where" unknown); scopes (OAuth scopes granted per authorized app and role, one pattern); deploy script (state a Helm upgrade by image tag; Helm is public); failure channel (email, as the prep sketch shows); JaCoCo threshold (state "a minimum line-coverage ratio set in the CI profile", no number, since a new number cannot be invented); Sonar edition (state Community Edition; public docs give no branch analysis there); HTTPS only (state it, standard for OAuth bearer tokens); rate limits (state they exist at the gateway; give no value); staging job (state it as the release-branch job); fallback after the pilot (state the nightly CSV path stays for one pay cycle); who owns the checklist, tracker and wiki tools (state "the team lead's sprint checklist", "a ticket tracker", "a wiki" or drop). For facts that stay unknowable (client name, vendors, exact pilot date, payroll cutoff, overnight rule, correction rule, premium-pay approval), write the neutral plain fact ("the client's payroll rule decides") or delete the sentence; do not list them in a block. Then delete the section 22 block. |
| R3-02 | must | part 1 sections 6 and 9.4 step 1 (acknowledged version) | Prep 3.7 ("new or changed since the last acknowledged export") | The text says a day is new or changed when its version is above "the version last acknowledged for it". It does not say which version the acknowledgement stores: the version in the snapshot or the day's current version at acknowledgement time. If a manager edits a day between export creation and acknowledgement, storing the current version would lose that edit. | State that the acknowledgement stores the version copied into the snapshot (the export snapshot row), never the current one, so an edit during the read is picked up by the next export. Show it in the section 9.5 example. |
| R3-03 | must | part 1 sections 9.3 and 9.4 (held records) and section 9.6 (pay-code mapping) | Prep 3.6 "holds that record and lists it before the payroll cutoff" | A record with no pay-code mapping is "held and listed". The text does not say whether a held record is in the snapshot, in the record count, or in the next export. Payroll compares counts, so this decides whether the acknowledgement can match. | State: a held record is left out of the snapshot and the record count, and its day stays "not acknowledged", so it enters the first export after the mapping row is added; the held list is what support reads before the cutoff. This follows from the version rule and needs no new number. |
| R3-04 | should | part 1 sections 7 (endpoint 11), 9.3 | Prep 3.5 FAILED status | A job that fails with "the whole batch could not be read" has no reason field: endpoint 11 returns only status and row count, and the error list holds row errors only. A client cannot tell this failure from the over-20% failure. | Say that a whole-batch failure writes one job-level error row (row number zero, a code and a message) readable on the error list, and that the over-20% failure lists the row errors found. Mark as added design detail in the response. |
| R3-05 | should | part 1 section 9.2 step 5, section 9.3 | Prep P16, P5 | After a failed or completed-with-errors job, the client resends only the corrected rows. The text never says a resend needs a new idempotency key (the old key returns the old job). It also does not say what an expired key (24 hours) does if the same body arrives later. | Add: corrected rows are a new body, so they take a new key; a repeat of the old body with the old key within 24 hours returns the old job; after 24 hours the same body makes a new job and upserts make it safe. |
| R3-06 | should | part 1 section 9.3 (claim, takeover) and part 2 section 10 | Prep 3.5 lease and takeover SQL | Who runs the takeover update and how often does a worker look for queued jobs? Without this, crash recovery time cannot be stated. | Add: each worker polls for queued jobs and for jobs whose lease has expired on a short fixed interval (no number); a crashed job therefore waits at most the 10-minute lease plus one poll before another worker continues. The 10 minutes is a prep number; the sentence is derived. |
| R3-07 | should | part 1 section 9.3 pass 1, section 8 | Prep 3.5 ("more than 20% of rows fail") | The 20% cap counts rows with at least one error, not errors (one row can have several). The boundary is not stated: exactly 20% passes. | Add one sentence: the cap counts bad rows, a row with three errors counts once, and a job with exactly 20% bad rows still saves its good rows. |
| R3-08 | should | part 1 section 9.7 (stage 3) and part 2 section 14 (deploy steps) | Prep 3.8, R10 | The QA lock wait and the lock's behaviour are only given through the nightly example. Does a merge build queue behind a nightly run, or does a nightly run abort? What happens to a build that waits when a newer merge arrives (folded builds)? | Add two sentences: waiting builds queue for the lock in order; with concurrent builds disabled, a newer merge replaces the queued build as described in flow H. Derive from the prep's R10 and P7 and say nothing new. |
| R3-09 | should | part 1 section 9.4 (acknowledgement), section 7 (status table) | Prep P18, R11 | The 409 for "a new export while one is still open" and the 409 for "an acknowledged export with different counts" share one code. A client reads the problem-details type, but the text does not say the two have different types. | Add one line in section 7: the 409 body names the open export in the first case and the acknowledged export in the second, in the problem-details detail field. |
| R3-10 | should | part 2 section 17 ("Scope of the numbers", "about half, not 50.0%") and section 21 lesson 4 | Prep N3, N4 | Phrases such as 'about half', not 50.0%' and the "Not measured" list are spoken-answer advice and claim-scope warnings. The facts behind them (small sample of 3 and 3 sprints, what the 50% covers) are needed; the advice wording is not. | Keep the facts: 8/16 = 50% over 3 sprints before and 3 after; the figure covers release-checklist hours for this service. Delete the wording about what to say or not claim. |
| R3-11 | should | part 2 section 22 table | RULES 3.6 | Row "Test run time" (15 minutes against 50 and 95) compares a typical time with summed timeouts. It is a clarification, not two sources with different figures. Row "Dashboard values" (645,000 against 650,000) is a real difference but is a rounding of one figure. | Keep the dashboard row. Move the test-run row into section 9.7 or 17 (it is already explained there) and drop it from section 22. If section 22 would then hold only one row, keep it as the single row. |
| R3-12 | should | part 1 section 9.7 step 5 and section 15; part 2 section 15 | Prep 3.8 post block | "culprits" is the Jenkins mail-recipient term and reads as slang. A new engineer may not know it means "the authors of the commits in the build". | Write "the authors of the commits in the failed build, and the developers" once, and use that wording in the diagram and section 15. |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| part-1:129 | "(in the design) a staging environment ... In the story, client IT tested in a client test environment" | 3.7 source-note labels; 3.4 settle it |
| part-1:217 (section 9 intro) | "These items are stated as the design, and the sources do not record their real values or use ... Section 22 lists each unknown." | 3.7 source notes; 3.4 |
| part-1:225 | "Which tool support used for that query is not recorded." | 3.7 / 3.4 label |
| part-1:360 | "Other field rules for employees and org units ... are not recorded; see section 22." | 3.7 / 3.4 label (add the rules as design detail: required name, status values active or terminated, rate non-negative decimal, termination date not before hire date, parent not itself and no cycle) |
| part-1:410 | "the client's actual rule is not recorded" and "in the design, premium-pay lines ... system-approved" | 3.7 label |
| part-1:454 and 467 | "(the pipeline sketch uses email; the real channel is not recorded)"; "culprits" | 3.7 label; wording (R3-12) |
| part-1:194 | "the payroll-sync flow of the outbox project" | 4.2 hyphenated service-name style identifier; write "the payroll sync flow" in plain words |
| part-2:65 | "A rate in rows per second was not measured; ... (design intent)" | 3.7 label |
| part-2:106 | "A count of bugs caught was not recorded. 'Zero defects' was never measured." | 3.7 label / spoken-claim advice |
| part-2:127 | "(its type is not recorded; Helm and Ansible are named as options)" | 3.7 / 3.4 |
| part-2:132 | "Whether the team rolled back by hand is not recorded." | 3.7 / 3.4 |
| part-2:155 | "(email in the sketch)" | 3.7 label |
| part-2:160 | Section 16: "no production incident, defect count or flaky-test rate was recorded ... none is claimed" | 3.7 source note. Write "Not applicable: no production incident has occurred; the pipeline deploys only to test environments." |
| part-2:172, 275 to 290 | "(an estimate; the source of the figure is not recorded)" and the whole "Not recorded in any source" block | 3.7 / 3.4 (R3-01) |

No people names, aliases, handles, code identifiers, file names, internal URLs, tracking IDs, Amazon terms or contribution-share text found. Allowed names (Infor, ION, Infor OS, WFM, LFSO) are fine. Lint prints 0 violations. The Public references table holds 13 public links only.

## Earlier questions (round 2)

| ID | Status | Note |
|---|---|---|
| R2-01 | resolved | Version rule, first export, snapshot rows and version-raising events are in sections 6 and 9.4. One detail left: R3-02. |
| R2-02 | partly | One treatment was applied, but the treatment is the hedge wording and a long unknown block, which rule 3.4 and the user's instruction do not want. See R3-01. |
| R2-03 | resolved | Four combinations with codes in 9.4 step 3. |
| R2-04 | resolved | Forecasting link in 9.6; both clock-change days in section 13. |
| R2-05 | partly | Field-rules table added, but "other field rules ... not recorded" remains. Design detail allowed by 3.4; see the violation at part-1:360. |
| R2-06 | resolved | First 6 chunks committed and readable while running. |
| R2-07 | partly | Where the group id is saved is stated; the support-tool sentence is a label. Delete it (part-1:225). |
| R2-08 | partly | Deploy steps list added; the type and rollback sentences are labels (part-2:127, 132). State a Helm upgrade by image tag and "a newer merge deploys a newer image on top" with no label. |
| R2-09 | resolved | Columns are "Risk" and "Design response"; wording is general. |
| R2-10 | resolved | Rows removed; see R3-11 for the one remaining non-disagreement row. |
| R2-11 | resolved | 140 x 0.85 = 120 s, 40 x 3 = 120 s, total 240 s. |
| R2-12 | resolved | Paid with the cycle of the next export (label in the sentence: R3-01). |
| R2-13 | resolved | Both missing reasons present in section 18. |
| R2-14 | resolved | Job status holds total rows only; error total from the error list. |
| V2-01 to V2-09 | resolved | No architect-and-lead role rows remain in the users table; the team line lists roles only, which is allowed as team size. The file is split in two. |
| R1-01, R1-04, R1-06, R1-19 | resolved | Closed by the round 2 changes. |

## Design details the writer added beyond the prep files

All fit the prep and public tool behaviour. None contradicts the prep file. (Compared with the prep: the version rule, snapshot rows and first-export rule extend section 3.7 and agree with its codes and examples.)

1. Day version rule, first-export rule, export snapshot row entity and the events that raise a version (part 1 sections 6, 9.4).
2. Export entity fields; idempotency record fields; response-fields table (sections 6, 7).
3. Mapping table and field-rules table in 9.3.
4. Acknowledgement check order and the four-combination table in 9.4.
5. Batch-group id stored on the job record with a support query (section 7).
6. Deploy steps list and "no rollback step" (part 2 section 14).
7. Platform-facts table from public docs (part 1 section 5), including the SonarQube Community Edition statement.
8. Merge and nightly stage-cap sums (50 and 95 minutes) from the prep's stage timeouts.

Added design details must not carry labels in the text. The response file lists them; the DELIV text should state them as plain design.
