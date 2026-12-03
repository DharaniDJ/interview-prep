# Results review: finished metadata and the integrator plan

Reviewer: separate agent. Read RULES.md fully. Edited nothing except this file.
Paths: WORK = interview-prep/project-metadata-work, DELIV = interview-prep/project-metadata. Line numbers are DELIV file lines.

## Counts

| Type | Count |
|---|---|
| mechanical (M1 to M12; M3 exempt) | 12 |
| content (C1 to C8) | 8 |
| content (weakest sections, part D) | 6 |
| plan (P1 to P7) | 7 |

Per-line lints (run by me, step 1 commands, each with its own --line): fedkb, ragas, dbrd, mewt, rheem-a, rheem-b, infor-a, infor-b, infor-c, infor-d. All printed "0 violations". All 10 stamp-r3.txt files exist.
Structure check: every project file has the 22 numbered sections in order (part files split at 8/9 or 9/10; dbrd part 2 opens with "9 continued"). No file has a section missing. Part 1 and part 2 of every split file are named in the folder README. No URLs, emails, ARNs, account IDs, file names or square-bracket tags found outside the Public references / Glossary sections. No internal Amazon names found in the three Amazon folders (Kendra is a public AWS service).

## A. The integrator plan

| # | Step | Finding | Type |
|---|---|---|---|
| P1 | 1 and 2 | The lint passes everywhere, so it finds nothing to fix. The lint does NOT check non-inclusive terms, first or second person, or source notes. Step 2 as written will log "0 replacements" and miss section B. Add four greps to step 2: non-inclusive words, `\b(we|our|you|your|my)\b`, `the prep|resume note|interview answer|work log`, and `design detail|inferred`. | plan |
| P2 | 2 | A URL cannot take a term replacement. infor/03 part 2 line 346 holds a public link with `/blob/master/`. Leave it, and log it as an exempt public link. | plan |
| P3 | 3 | README check by file name passes for all 6 folders (fedkb and mewt READMEs do not list themselves; fine). Also check each README's one-line description against its file: rheem and infor READMEs say which file ends with its own Glossary section; keep that true after any edit. | plan |
| P4 | 4 | The grep "not recorded" / "design detail" is too narrow. Amazon lines removed "not recorded" from DELIV and now say "no source", "stated in no source", "not measured", "unknown", "inferred", "derived". Hits: "not recorded" 19 lines (all infor-b, plus infor part 1 line 304); "design detail" 1 line (infor/04 line 182); gap wording in all 6 folders (about 150 lines). Widen the grep to `not specified\|in no source\|no source\|not in any source\|not measured\|unknown\|inferred` and report counts per file. | plan |
| P5 | 5 | The ID check must use all ID forms. review-round-3.md files also hold earlier IDs (R1-, R2-, V2-, C3-). I ran a full-form check: every round-3 ID has a status in response-round-3.md. The only IDs without a row there are earlier-round IDs that the reviewer already closed in the "earlier questions" table (dbrd R1-11, R1-35; ragas R1-06, R1-22, R1-32 "held by owner" via R2-07, R2-10, R2-11; infor-c R1-01, R1-04, R1-06, R1-19, V2-01, V2-09; rheem-a R1-04, R1-05, R1-07, R1-13, R1-14, R1-20, R1-23, R1-27). That is fine. Do not treat them as missing. | plan |
| P6 | 6 | "Needs the owner" must use the LATEST status per ID, not every row. Round 1 and 2 rows are often superseded (dbrd R1-42 "not recorded" in round 1, then the wording was removed; fedkb R1-xx rows repeat as R2-xx and again in round 3). Also include rows that read "resolved (X not recorded)": the owner needs X. Also read the response rows of the non-Amazon lines (infor-b R1-04, R1-07, R1-09, R1-10, R1-12, R1-13, R1-17; mewt R1-03, R1-06, R1-07, R1-11): these are design or number gaps. Group the table by line, and for Amazon lines mark the ones that need AWS metrics or logs (fedkb R3-12 list) apart from ones that need a person (dbrd R3-10 wizard step order; fedkb R3-07 target date). | plan |
| P7 | 7 | The DELIV README must warn that mewt (and the Rheem and Infor design detail) holds modeled figures the owner has not confirmed. Memory says: for modeled numbers, also give a safe-mode layer. Only mewt/README.md line 34 says "Figures beyond the listed values are example values". Add the same note to DELIV/README.md and say which folders it covers. Do not add facts. | plan |

## B. Rule findings in DELIV (section b)

| # | file:line | what | rule | smallest fix | Type |
|---|---|---|---|---|---|
| M1 | infor/00-context.md:76 | "master's degree" | inclusive language | "graduate degree" | mechanical |
| M2 | infor/03-erp-rest-apis-jenkins-part-1.md:36 | "master data" | inclusive language | "reference data" | mechanical |
| M3 | infor/03-erp-rest-apis-jenkins-part-2.md:346 | public URL contains `/blob/master/` | inclusive language | leave; log as exempt (changing it breaks the link) | mechanical (exempt) |
| M4 | mewt/03-account-verification-log-pipeline.md:413 | "The prep names no percentile" | 3.7 source note | "The goal names no percentile" | mechanical |
| M5 | mewt/04-backend-monorepo-aws-sam.md:315 | "The final resume note speaks of 'eight data points'" | 3.7 source note | "The final summary says 'eight data points'" | mechanical |
| M6 | mewt/04-backend-monorepo-aws-sam.md:314 | "Another figure in circulation: over 50%" | 3.6 neutral wording | "Another figure given: over 50%" | mechanical |
| M7 | rheem/01-jenkins-jama-sync-service.md:744 | "The interview answer says every few seconds" | 3.3 coaching reference | "A shorter description says every few seconds" | mechanical |
| M8 | dynamic-brd/01-dynamic-brd-part-2.md:421 | "(recorded in the project work log, not in the design notes)" | 4.4, source note | delete the parenthesis | mechanical |
| M9 | federated-kb/01-ingestion-pipeline-part-2.md:202 and infor/03-erp-rest-apis-jenkins-part-2.md:200 | "copy to ours", "Our internal id" | 3.1 neutral third person | "copy to the pipeline's buckets"; "The service's internal id" | mechanical |
| M10 | infor/01-spring-cloud-kafka-outbox-part-2.md:534 | "your own event", "reading your own writes" | 3.1 no second person | "its own event", "reading its own writes" | mechanical |
| M11 | federated-kb/01-ingestion-pipeline-part-2.md:271 and dynamic-brd/01-dynamic-brd-part-2.md:432 | lessons phrased as orders to "you" ("input you do not own", "Send only the keys you use") | 3.1 | "input from another team", "Send only the keys in use" | mechanical |
| C1 | infor/02-lfso-defects-part-2.md:112 | "which classes sit in which is inferred from the areas the six defects touched" | 3.7 inference note in the text | keep the fact; owner to confirm or the line to restate as "the packages are the forecast and schedule-rule code" | content |
| C2 | rheem/00-context.md:159, rheem/01-jenkins-jama-sync-service.md:734 | text says "The reworded bullet says ... the original resume bullet says" | 3.7 and 4.4 source notes naming the bullets | allowed in README; in section 22 rows keep only the two figures and what each measures | content |

Greps with no hit: "I", "my", "you" as the speaker; ownership words used for a person's credit (hits are about the portal or bucket owner, the QA lead, DevOps, product owner: roles with a fact, allowed); square-bracket tags; "design detail" as a tag (the one hit, infor/04 line 182, is plain text "This mapping is a design detail that fits the data" and should read "This mapping fits the data": mechanical, counted in M9's group of source wording; see M12).

| M12 | infor/04-web-workers-dashboard.md:182 | "This mapping is a design detail that fits the data." | 3.7 | "This mapping fits the data." | mechanical |

## C. Cross-file facts (section c)

| Folder | Result |
|---|---|
| rheem | Figures agree across README, 00-context, 01, 02, 03: 8.5 to 3.4 min, 6 h to under 1 h, 210 to 420 cases, 45 jobs to 12, 4 to 1.5 days, 2.5 to 0.75 false alarms per 100. My checks of the bench math agree (180 x 5 min / 2 = 7.5 h; 7.5 h + 2.5 h = 10 h, 25% overhead). |
| infor | 45,000 events (50/s x 15 min), 39,000 lost (87%), 650K values, 3 s to 150 ms, 42% to 72%, 140 tests, 180 API tests, 12 endpoints: same in README, 00-context and project files. |
| fedkb | Arithmetic holds (98,101 = 49,053 + 49,048; 300 / 2.5 = 120 ms). Headline numbers (112,426 files, 18 teams, 143,263 responses, 39.5% / 78.5% success) are only in 01 part 2; 00-context holds none of them. |
| dbrd | 21 x 251 = 5,271 and 21 x 505 = 10,605 hold. 00-context and README carry 251 and about 28 features, same as the files. |
| ragas | 80K written as 79.7K; 52 of 56 runs agree in part 1 and part 2. |
| mewt | The README resume bullets and file figures agree. The 3 old plus 5 new setup points are consistent. |

## D. Weakest section per folder (section d)

Sizes are characters in the section, from my count.

| Folder | Weakest section | What it lacks | Type |
|---|---|---|---|
| fedkb | 02-self-service-portal 14 Build, CI/CD (316), 12 Performance (331), 15 Monitoring (362) | The portal's own delivery path, load figures and what is monitored; they only point to file 01. A new engineer cannot say how the portal ships. | content |
| ragas | 01 part 2 section 15 Monitoring (805); part 1 section 4 Users (963) | Who reads the alarms and results, and how a failed gate is noticed. | content |
| dbrd | 01 part 1 section 4 Users and use cases (920); part 2 section 21 Lessons (1,662) | Who edits config records and who uses each surface; short compared with the 78 KB flow section. The launch wizard step order is stated as not recorded (dbrd R3-10). | content |
| mewt | 04 sections 11 Security (324), 12 Performance (262), 8 Configuration (342), 4 Users (324); 01 section 19 (220); 02 section 20 (395) | The thinnest folder (four projects in 23 to 35 KB). Missing: per-service security and per-stage settings. Also all four files rest on modeled numbers (see P7). | content |
| rheem | 02-e2e-test-framework 11 Security (484) and 15 Monitoring (555); 03 section 13 Testing (560) | How secrets for the app, cloud and bench are held and who is alerted when a nightly run fails. | content |
| infor | 03-erp-rest-apis-jenkins part 2 section 16 Incidents (233: "no production incident has occurred"); 01 part 2 section 16 (501) | The only failure story for project 3 is none. The 22-section template is met, but a new engineer gets no failure example beyond the design review rows. | content |

## E. Could a new engineer explain each project end to end from DELIV alone?

| Folder | Verdict |
|---|---|
| fedkb | Yes for the pipeline (flows, data model, incidents, metrics all numbered and with math). Weak for the portal's delivery and operations (above). |
| ragas | Yes. Largest and most complete; section 22 lists where figures differ. |
| dbrd | Yes for the rendering path (67 hops, with inputs and outputs). The wizard step order and who builds the extraction flag list are stated as unknown. |
| mewt | Yes for the stories; the least depth per section. Modeled figures need the P7 note. |
| rheem | Yes. Three projects share one story; numbers agree. |
| infor | Yes. Four projects, each with the 22 sections and a Glossary. Design reasoning is derived with the math shown. |

## F. Content findings the integrator must not touch

| # | Where | What | Owner line |
|---|---|---|---|
| C3 | fedkb R3-12 list | Counts that need AWS metrics: 143,263 window, flag ramp, per-API counts with P90 and P99, other buckets' counts, workflow run counts, split of 14,509. | fedkb (needs credentials) |
| C4 | dbrd R3-10 | Launch BRD wizard step order and section-to-step map; the website source is not on this machine. | dbrd |
| C5 | infor-b R3-01 | Defect dates replaced by derived upper bounds with math ("6 working days is about 8 calendar days; 15-day merge-to-live lag"). Check the math against the prep file before the owner relies on it. | infor-b |
| C6 | mewt README line 34 | Modeled figures are disclosed only in the README. | mewt (or the integrator via P7) |
| C7 | rheem and infor | The added design detail is listed only in handover-v1.md and the response files, not in DELIV. This is correct under RULES, but the DELIV README should say the figures not found in the prep story are derived. | integrator (P7) |
| C8 | all folders | Gaps stated as "not recorded", "no source" or "unknown" are about 150 lines. They are the honest list of what the owner has to confirm. | owner table (P6) |

## Summary for the integrator

1. Run the 4 extra greps in P1; apply M1, M2, M4 to M12 as term replacements; log M3 as exempt.
2. Build the owner table from the latest status per ID (P6).
3. Write the DELIV README with the modeled-figures note (P7) before the final lint.
4. Leave C1 to C8 to the owning lines or the owner.
