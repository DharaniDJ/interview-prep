# Review round 3 (infor-a, last review round)

Files reviewed (project-metadata/infor): README.md (4,633 bytes), 00-context.md (12,701), 01-spring-cloud-kafka-outbox-part-1.md (35,435; sections 1 to 8), 01-spring-cloud-kafka-outbox-part-2.md (64,322; sections 9 to 22), glossary.md (13,927). Prep files read: infor/00-overview.md (all sections; 0.x skim) and infor/01-spring-cloud-kafka-outbox.md (section 0, 3.10 to 3.16, question groups K to R, sections 5 and 6 in full; the rest by headings and searches). Also read: coverage-map.md, term-map.md, handover-v1.md, review-round-1/2.md, response-round-1/2.md, and review-round-3.md of infor-b, infor-c and infor-d. For cross-file checks I read the section lists and timelines of files 02, 03 and 04.

Overall: all 26 round 2 questions and 14 round 2 violations were acted on, and the arithmetic holds. Two things are left. (1) One real contradiction about the "schedule synced" event. (2) The owner's request that no "not recorded" or "design detail" label sit in the text is almost met: the words "not recorded" are gone, but 13 "derived" tags, one "the prep does not fix", and two "recorded" source-note phrases remain. The rest are small gaps and wording points.

## Counts

| Item | Count |
|---|---|
| Open questions: must | 2 (R3-01, R3-02) |
| Open questions: should | 11 (R3-03 to R3-13) |
| Open questions: total | 13 |
| Rule violations | 20 (V3-01 to V3-20); 15 of them are the label rows (V3-01 to V3-15) fixed by one pass in R3-02 |
| Earlier questions R2-01 to R2-26 | resolved 22, partly 4 (R2-03, R2-13, R2-19, R2-24), not 0 |
| Earlier violations V2-01 to V2-14 | resolved 12, partly 2 (V2-06, V2-07), not 0 |
| Violations carried from infor-b, infor-c, infor-d review 3 | 2 listed against infor-a files (infor-b V3-01 README, V3-02 00-context); both already fixed. infor-c and infor-d list none in README, 00-context, glossary or file 01. |
| Lint | 0 violations (run on README, 00-context, both 01 parts, glossary) |
| number_coverage.py | 35 of 570 figures missing. All are prep section numbers (0.2, 3.4, 3.12 and so on), review-log counts, file size notes, and project 4 figures that belong to file 04. The 0.83 s and 0.33 s figures are now present. The only figure that matters is "up to 30 s" pause in the 150 s drain case (R3-10) |
| Coverage-map rows spot-checked | 36 against the DELIV text. All hold except 01 "3.2 five services" (the schedule synced consumer, R3-01), 01 "R16" (rule shape, R3-05) and overview 0.4 "Was it remote?" (R3-11) |
| "not recorded" / "design detail" labels left in DELIV | "not recorded": 0. "derived" tags: 13. "the prep": 1. "was recorded" / "are recorded" source notes: 2 (V3-01 to V3-15) |
| README names every file | Yes: README, 00-context, 01 part-1, 01 part-2, 02 part-1, 02 part-2, 03 part-1, 03 part-2, 04, glossary. All 10 exist in the folder under the same names. Section ranges for the 02 and 03 parts are missing (R3-12) |

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R3-01 | must | 01 part-1 section 6.1 (last paragraph) against section 5 (consumer tables), part-2 section 13 (notes under the drills table) and section 17 | Prep 3.2 (eight event types), 3.12 ("Downstream events (ScheduleSynced, PremiumPayFlagged) were checked the same way"), overview N1 | Section 6.1 says "Schedule synced" tells the notification service and support that the core schedule matches. Section 5 says the notification service reads the five billboard types plus "sync failed" only, and no other consumer reads "schedule synced". So who consumes it? The drill note says downstream events were "checked the same way", which needs a consumer database to count against. Also "Schedule-sync service publishes 2 event types" counts it among the 8. | State one position from the prep's own tables: "schedule synced" is published for audit and support (a record that the core schedule was written, read from the outbox and the topic) and no service consumes it in the first version; or add it to a consumer. Then say how the drill counted it (outbox rows against the topic offsets, since no consumer database holds it). Make 5, 6.1, 13 and 17 agree. |
| R3-02 | must | Both 01 parts, listed row by row in V3-01 to V3-15 | Owner's request for this round: no "not recorded" or "design detail" label in the text; rule 3.4 and rule 3.7 | The writer replaced "not recorded" with "derived" tags, "the prep does not fix", "pilot estimate", "recorded" notes. They still describe the sources, not the system. A reader of the metadata alone should meet plain statements. | Delete each tag and write the sentence as a plain fact with its math where one exists (for example "about 25 ms per event, so about 40 events a second per thread"). Keep the arithmetic; drop the words "derived", "the prep", "is not fixed by the figures", "was recorded". Keep the list of derived items in response-round-3.md, where it belongs. |
| R3-03 | should | 01 part-2 section 9.12 (rest rule row), part-1 section 5 (components table, diagram), 7.3 (calls to other systems), 11 | Prep 3.2 ("why compliance cares"), R8, R16 | The rest rule says compliance "reads the employee's neighbouring shifts from the core schedule". That is a call from the compliance service to the core schedule API. It is missing from the component table (technology: Spring Boot and PostgreSQL only), from the text diagram, from the table of calls to other systems, and from the service role table. Also, is the read made at decision time for every approved change, and what happens when the core is down at that moment? | Add the call to 5, 7.3 (read only, no key needed), and 11 (service identity). Say what compliance does when the read fails: it follows the same error classification as flow D (core down is retried in place; other errors go to the dead-letter topic), so the flag is delayed, not lost. |
| R3-04 | should | 01 part-2 section 9.12 (lateness rule row) | Prep 3.2, K1, K2; overview section 2 (notice rule) | The only worked example is an employee-requested swap, which is exempt, so the example never shows a flag being raised. A new engineer cannot see what the service decides for an employer-initiated change. | Add one second example from the same envelope: a manager cancels at 2022-04-08 18:00 UTC a shift starting 2022-04-15 19:00 UTC. Notice is 7 days 1 hour, under the 10-day window, the employer made the change, so the service flags premium pay: pay code, hours of the shift, reason "late employer change". Show the math. Say which step of flow K publishes it. |
| R3-05 | should | 01 part-2 section 9.12 (row "Per-location rule shape") against section 18 (last paragraphs, "two were not unified") | Prep R16; file 02 (rule configuration per org unit) | The compliance service is said to have a rule shape of "minimum rest hours, premium multiplier, hard or soft, weight". "Hard or soft" and "weight" belong to the scheduler (file 02), where a rule can be broken at a cost. Section 18 says the two services keep separate rules and are not unified. If compliance has its own shape, does it have hard or soft and a weight, and what would they mean for a legal rule? | Say compliance keeps minimum rest hours and the premium multiplier per location (a law has no soft setting); the scheduler's hard or soft flag and weight exist only in the scheduling code. Keep "not unified" and say what unifying would mean: one shared per-location record read by both. |
| R3-06 | should | 01 part-1 section 5 ("Instances and concurrency") | Prep 3.6 ("with 2 to 3 instances"), 3.9, N6 | The text applies "2 to 3 instances" (a figure for publishing services) to the notification consumer: "with 3 instances that is 4 threads per instance". The notification service publishes nothing, so the figure does not cover it. Also the paragraph states the thread ceiling and the 25 ms per event as if measured. | Say the consumer instance count is a planning figure of 3 for this estimate (12 threads over 3 instances is 4 each), or state the minimum as threads only (about 11 threads for 425 events a second) and drop the instance count. State the 25 ms per event as an assumption of the estimate in plain words. |
| R3-07 | should | 01 part-2 section 9.2 (last paragraph, "Decision points") | RULES section 5 item 9 | The line says "step 3 (the relay's ack check) decides the order of sending". Step 3 is the query of the oldest 300 rows; the ack is awaited in steps 4 and 5. The numbering is wrong, so a reader cannot tell which step decides what. Also "step 5 decides stop and pause": the pause is set in step 6. | Rewrite: step 3 decides order (oldest first, by sequence); step 4 (the probe) decides whether to send the rest; step 5 stops at the first failure; step 6 sets the pause; step 7 decides when a row counts as sent. |
| R3-08 | should | 01 part-2 section 12 (Cost paragraph) and section 3 (Constraints, last-but-one bullet) | Prep L1, Q14 | "The pilot date: the drills had to pass in staging before the pilot" is a constraint with no content: it gives neither a date nor a window. Section 20 gives "late April to May 2022" for the pilot. Also what the pilot covered (how many tenants or stores, which services) is not stated, though the 10 events a second peak is "a pilot estimate". | Replace the bullet with the window: drills passed in April, the pilot ran late April to the end of May 2022. Say what the pilot covered in plain design terms: the five services in production for a limited set of tenants and stores, sized to the 10 events a second peak on the schedule-posting day. |
| R3-09 | should | 01 part-2 section 22 | RULES 3.6 | Section 22 should list two sources giving different figures. Row 1 ("Some descriptions say 'most events'") and row 4 ("Descriptions of the delay say 'about a second'") are the same figure in other words, not different figures. Row 2 explains the loss window and is already in section 2. Row 3 is a real difference (300, 360, 600 per second). | Keep row 3. Drop rows 1, 2 and 4, or replace them with a real difference if one exists (for example the 7-day retention and the platform's real setting if they differ; if none, say the section holds one row). |
| R3-10 | should | 01 part-2 section 12 (last relay paragraph) and section 17 (Drain bullet) | Prep section 6 arithmetic: "If a relay pause ate up to 30 s right after Kafka returned, the drain ran in ~150 s" | The text says "if the relay pause ate the first seconds after Kafka returned, 54,000 events in about 150 s". It never says why 150 s: the observed drain was 180 s and a pause of up to 30 s (the backoff cap) at the start accounts for the 30 s difference. | Add: 180 s minus a pause of up to 30 s is 150 s of real sending; 54,000 / 150 = 360 events per second. |
| R3-11 | should | 00-context sections 6 and 8; README.md (project 2 paragraph) | Overview section 3 (Jun 2021 row "remote at first"), 0.4 "Was it remote?" | (a) Section 6 is titled "Role, dates and work location" but gives no work mode. The prep timeline says the first months were remote. (b) README says project 2 ran "July to November 2021"; 00-context section 8 says "Jul to Oct 2021" for project 2 and "Jul to Nov 2021" for the coverage work; file 02 has the last defect fix in October and the coverage figure in November. The three do not use one window. (c) The reason the period ended in May 2022 is not stated. | (a) Add "worked remotely for the first months, then from the Hyderabad site" as the prep's model value. (b) Use "July to November 2021" in both places and say the defect fixes were done by late October and coverage work ran to November. (c) State the prep's model reason (to start a master's degree) as the end-of-period fact, or drop the sentence "end of the period covered" ambiguity. |
| R3-12 | should | README.md Files table | RULES section 2 (README lists parts); infor-b R3 V3-01 | Rows for 02 and 03 give content but no section ranges. File 02 part-1 holds sections 1 to 9 (up to flow 9.3) and part-2 the rest of 9 and 10 to 22; file 03 part-1 holds sections 1 to 9 and part-2 sections 10 to 22. A reader cannot tell where a given section is. | Add the ranges to the rows (same style as the two 01 rows), checked against each file's headings. |
| R3-13 | should | glossary.md | Prep section 7 (glossary), 3.10 | (a) A blank line at line 70 splits the terms table; the rows after "Transferable" (from "Two-phase commit (XA)") render outside the table. (b) Terms used in file 01 and still undefined: heartbeat and lease (Eureka), UUID, in-sync replica, notice window, consent log, parked row, auto-configuration, p95 is defined but "p99" is not used. (c) The Public references row about the 2020 acquisition names the buyer in its title and link text; 00-context says only "a large private industrial group". | (a) Delete the blank line. (b) Add the terms. (c) Pick one wording for both files; public names are allowed by the rules, so either name the owner in 00-context or keep the neutral phrase and neutralise the row title. |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| V3-01: 01-part-1:183 | "The prep does not fix the concurrency per instance." | 3.7 (source note) |
| V3-02: 01-part-1:183 | "(about 25 ms per event, derived)" | 3.7 |
| V3-03: 01-part-1:183 | "The mix of event types in the drill load is not fixed by the figures" | 3.7 (describes the sources, not the system) |
| V3-04: 01-part-1:213 | "(the fields follow the envelope above; the fields of the seven types other than the approved swap are derived from it and from what the consumers need)" | 3.7 |
| V3-05: 01-part-1:315 | "Client calls of the billboard service (derived from the project 3 API pattern):" | 3.7 |
| V3-06: 01-part-1:344 | "14 days (derived, to match the processed-events retention)" | 3.7 |
| V3-07: 01-part-2:182 | "(derived: those whose role or skill matches the open shift)" | 3.7 |
| V3-08: 01-part-2:226 | "Who is told for each event (derived; the notification service finds contact details from IDs itself)" | 3.7 |
| V3-09: 01-part-2:243 | "(derived design detail)" in the rest rule row | 3.7 and the owner's "design detail" label rule |
| V3-10: 01-part-2:340 | "Roles (derived; the role comes from a JWT claim ...)" | 3.7 |
| V3-11: 01-part-2:357 and 471 | "(a pilot estimate, not a measurement)" and "Pilot estimate" as the method of the 10 events a second figure | 3.7 and rule 5 (state how it was reached: the expected number of changes on the posting day) |
| V3-12: 01-part-2:374 | "no infrastructure cost for the pilot, the extra broker load or the outbox storage was recorded. A derived upper bound ..." | 3.7 |
| V3-13: 01-part-2:376 | "Derived volumes (about 1 KB per event):" | 3.7 |
| V3-14: 01-part-2:429 | "(derived; stage 1 of project 3 runs on a Maven agent and the image stage on a Docker agent, so these services use ...)" | 3.7 |
| V3-15: 01-part-2:486, 487 | "Drain (derived):" and "Drill B catch-up (derived):" | 3.7 |
| V3-16: 01-part-2:463 | "No other incidents are recorded." | 3.7 (source note). Write: "Design pitfalls that were found and avoided are in section 10." |
| V3-17: 01-part-1:42 | "if you send before commit and the commit then fails" | 3.1 (no "you") |
| V3-18: 01-part-2:71 | "Why backoff is relay-wide: say row 50 fails ..." | 3.1 and tone (imperative). Write "Suppose row 50 fails ..." |
| V3-19: 01-part-2:573 (lesson 3) | "The first drill changed minds more than any design document." | 3.3 (a persuasion story, round 2 V2-06 left this half) and 3.4. Keep: "A drill gives numbers a design document cannot." |
| V3-20: 01-part-1:7 (section 1) | Summary holds 9 sentences | RULES section 5 item 1 (5 to 8 sentences). Merge the last two sentences |

Checked and clean: no names, aliases, logins, emails, ticket IDs, internal URLs, code identifiers, class, file or table names (the table, column and header names are written in words). No bracket tags. No "who did what" or interview-room advice. Authorship words are gone (the design lead appears once as a stakeholder role, and the senior engineer row in 00-context is a role description). "Honestly" and "honest" are gone. Upper-case status values are written in words. The word "pilot" and "drill" are used consistently.

## Earlier questions

| ID | Status | Note |
|---|---|---|
| R2-01 | resolved | Section 1, 14, 20 and 00-context section 8 give one position (drills April, pilot late April to May, wider rollout after). |
| R2-02 | resolved | Payload table for all 8 event types in 6.1. The consumer of "schedule synced" is a new question (R3-01). |
| R2-03 | partly | Lateness rule, math (3 days 9 h 45 min checks out: 09:15:02 to 19:00 UTC on 15 April) and previous-shift source are in. The only example is exempt (R3-04), and the core read is missing from the architecture (R3-03). |
| R2-04 | resolved | Client call table with key, 409 and 422 behavior, two-manager case. |
| R2-05 | resolved | Sections 7.2, 13, 19, 21 say the same: schema files by convention, no every-build contract tests in version 1. |
| R2-06 | resolved | Who-is-told table in 9.12; flows H to K carry it. |
| R2-07 | resolved | Consent capture stated. |
| R2-08 | resolved | Pay code and hours only; multiplier in the location rule; payroll maps the amount. Agrees with file 03. |
| R2-09 | resolved | Docker containers on EC2 in 14 and 00-context section 7. |
| R2-10 | resolved | Environment table filled; per-profile differences listed. |
| R2-11 | resolved | Paging rule in section 15. |
| R2-12 | resolved | Re-checked: 1+2+4+8+16 = 31 s, plus 15 waits of 30 s = 481 s (about 8 min), for "over 20 attempts" (the 21st failure); 21 probes at 90 s = 31.5 min (about 30 min). Correct. |
| R2-13 | partly | Instance and thread text added, but it reuses the publisher instance figure for a consumer (R3-06). |
| R2-14 | resolved | Header, 14-day key retention, response classes. |
| R2-15 | resolved | Integration tests in stage 1 on a Docker-capable agent; 15-minute limit matches file 03 (one Maven agent, 15-minute timeout). |
| R2-16 | resolved | 7-day Kafka default; dead-letter topics same. |
| R2-17 | resolved | First drill between February and early April 2022. |
| R2-18 | resolved | Example rows in 6.5a. |
| R2-19 | partly | Decision points now exist in every flow. Flow B points at the wrong steps (R3-07). |
| R2-20 | resolved | "50 records times a 2 s call timeout, plus one 30 s back-off wait, is 130 s". |
| R2-21 | resolved | 25 terms and 8 links added; table break and a few terms remain (R3-13). |
| R2-22 | resolved | Role table with checks. |
| R2-23 | resolved | Consent log kept at least 3 years, never cleaned by the 7-day or 14-day jobs. |
| R2-24 | partly | 0.83 s and 0.33 s math and the volumes are in. The "up to 30 s pause" reason for 150 s is missing (R3-10). Volumes re-checked: 45 MB; 180 MB, 540 MB; 864,000 x 14 = 12.1 million; 6 GB for 7 days. |
| R2-25 | resolved | "(an upper bound)" in 00-context section 10, same as file 03. |
| R2-26 | resolved | Split into part-1 (35 KB) and part-2 (64 KB); README lists both. Section 1 is 9 sentences (V3-20). |
| V2-01 | resolved | Effort-share paragraph gone from 00-context; the README "30%" line explains the old bullet wording only. |
| V2-02 | resolved | |
| V2-03 | resolved | "the design lead" appears as a stakeholder role only. |
| V2-04 | resolved | |
| V2-05 | resolved | |
| V2-06 | partly | Lesson 3 still says "changed minds" (V3-19). |
| V2-07 | partly | "Not recorded" is gone; "derived" tags and "recorded" notes replaced it (R3-02, V3-01 to V3-16). |
| V2-08 | resolved | |
| V2-09 | resolved | |
| V2-10 | resolved | |
| V2-11 | resolved | Section 4 points to 00-context for the Fair Workweek rules. |
| V2-12 | resolved | |
| V2-13 | resolved | |
| V2-14 | resolved | Hand-over now lists the added design details (work file; not in DELIV). |

## Consistency (README, 00-context, files 02, 03, 04)

- Agree: dates of projects 3 and 4 (late Aug to Dec 2021 with the pilot in January 2022; December 2021 to January 2022); about 6 developers and 2 QA engineers (file 02); 1,100 stores, 668, 672 and 676 intervals; 700,000 timecard-day rows as an upper bound (file 03); 5 resources, 12 endpoints, about 180 API tests; the Maven agent and 15-minute stage limit; Chicago rest rule 10 hours at 1.25 and Seattle and Oregon at 1.5 (file 02); QA, then staging by a release job, production by the platform team.
- Differ: project 2 window (R3-11 b). File names in README and 00-context section 9 match the folder exactly; the stale names that infor-b listed are gone.
- 00-context agrees with the 01 files on 5 services, 8 event types, about 45,000 events, 15-minute drill.

## Design details the writer added beyond the prep files

All are allowed by rule 3.4; none contradicts the prep. The three that clash with other DELIV text are flagged.

- Payload fields for seven event types; the client call table with status codes; idempotency key storage with a body hash (from the project 3 pattern).
- The lateness and rest rules, with the core schedule read (flag: missing from the architecture, R3-03); the per-location rule shape (flag: hard or soft and weight, R3-05).
- Who is told for each event; the paging rule; the role table.
- Docker containers on EC2; dev and QA data; per-profile differences; integration tests in stage 1; 14-day receiver key retention; consent log kept at least 3 years.
- Thread count estimate and 25 ms per event (flag: consumer instance count taken from the publisher figure, R3-06).
- First drill window (February to early April 2022); pilot window (late April to May 2022).
- "Schedule synced" and "sync failed" payloads (flag: no consumer for "schedule synced", R3-01).
- Example rows for each table; 12 million rows and other volume estimates.

## Notes for fix round 3

- Fix R3-01 and R3-02 first. R3-02 is one pass: delete the 15 tags and keep the math.
- R3-03 to R3-13 are one to three sentences each; V3-16 to V3-20 are wording edits. Fix round 3 is checked by the lint stamp and the integrator only, so list every added design detail in response-round-3.md and give each ID a status.
