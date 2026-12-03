# Project metadata rules

Every writer, reviewer and the integrator follows this file. All paths are absolute.

## 0. Goal

Build one clean knowledge base ("metadata") per work experience. From it alone, a person must be able to explain each project or resume bullet completely: what it is, why it exists, how every part works end to end, its data, interfaces, numbers, decisions, failures, testing, rollout and lessons. It must cover every point of that experience's prep doc. Never edit the prep docs.

## 1. Paths

| Name | Path |
|---|---|
| ROOT | /Users/nvchinta/.kiro/crew/workspace/interview-prep |
| DELIV | ROOT/project-metadata (the clean deliverable) |
| WORK | ROOT/project-metadata-work (term maps, coverage maps, reviews, responses) |
| TOOLS | WORK/_tools (lint_metadata.py, allow-terms-base.txt) |
| CHATS | WORK/_sources/chats (text of the experience chats; may be missing) |
| RESEARCH | ROOT/experience-metadata (raw research; full of internal identifiers) |
| MEMORY | /Users/nvchinta/.kiro/crew/workspace/memory (projects.md and history/) |

## 2. Lines and ownership

| Line | Experience | DELIV folder | Files this line writes | Prep files to cover | Research |
|---|---|---|---|---|---|
| fedkb | Federated KB ingestion pipeline and self-service portal (Amazon) | DELIV/federated-kb | README.md, 00-context.md, 01-ingestion-pipeline.md, 02-self-service-portal.md, glossary.md | ROOT/federated-kb-pipeline-portal.md | RESEARCH/amazon/federated-kb, RESEARCH/amazon/_store |
| ragas | RAGAS evaluation gate (Amazon) | DELIV/ragas-evaluation | README.md, 00-context.md, 01-ragas-evaluation-gate.md, glossary.md | ROOT/ragas-evaluation-gate.md | RESEARCH/amazon/ragas-evaluation, RESEARCH/amazon/_store |
| dbrd | Dynamic BRD: launch BRD rendering and feature-adoption configuration (Amazon) | DELIV/dynamic-brd | README.md, 00-context.md, 01-dynamic-brd.md, glossary.md | ROOT/dynamic-brd.md | RESEARCH/amazon/dynamic-brd, RESEARCH/amazon/_store |
| mewt | SuperPe (previously MEWT) | DELIV/mewt | README.md, 00-context.md, 01-bank-statements-microservice.md, 02-onboarding-pub-sub.md, 03-account-verification-log-pipeline.md, 04-backend-monorepo-aws-sam.md, glossary.md | every file in ROOT/superpe-mewt | RESEARCH/mewt |
| rheem-a | Rheem: context and project 1 | DELIV/rheem | README.md, 00-context.md, 01-jenkins-jama-sync-service.md, glossary.md | ROOT/rheem/00-overview.md, ROOT/rheem/01-jenkins-jama-sync-service.md, ROOT/rheem/full-model/00-overview.md, ROOT/rheem/full-model/01-jenkins-jama-sync-service.md | RESEARCH/rheem |
| rheem-b | Rheem: projects 2 and 3 | DELIV/rheem | 02-e2e-test-framework.md, 03-regression-pipelines.md | ROOT/rheem/02-e2e-test-framework.md, ROOT/rheem/03-regression-pipelines.md and the same two in ROOT/rheem/full-model/ (read ROOT/rheem/00-overview.md for context only) | RESEARCH/rheem |
| infor-a | Infor: context and project 1 | DELIV/infor | README.md, 00-context.md, 01-spring-cloud-kafka-outbox.md, glossary.md | ROOT/infor/00-overview.md, ROOT/infor/01-spring-cloud-kafka-outbox.md | RESEARCH/infor |
| infor-b | Infor: project 2 | DELIV/infor | 02-lfso-defects.md | ROOT/infor/02-lfso-defects.md (read ROOT/infor/00-overview.md for context only) | RESEARCH/infor |
| infor-c | Infor: project 3 | DELIV/infor | 03-erp-rest-apis-jenkins.md | ROOT/infor/03-erp-rest-apis-jenkins.md (read ROOT/infor/00-overview.md for context only) | RESEARCH/infor |
| infor-d | Infor: project 4 | DELIV/infor | 04-web-workers-dashboard.md | ROOT/infor/04-web-workers-dashboard.md (read ROOT/infor/00-overview.md for context only) | RESEARCH/infor |

- Write only the files your line owns, plus your own work folder WORK/<line>/.
- The line that owns a folder's README.md lists the other lines' files in that folder by the names above. A line that does not own glossary.md (rheem-b, infor-b, infor-c, infor-d) ends each of its files with a 'Glossary' section.
- Rounds: version 1, then review rounds 1, 2 and 3, each followed by fix rounds 1, 2 and 3. Fix round 3 is checked only by the lint stamp and the integrator.
- Reviewers never edit DELIV. After every line finishes fix round 3, only the integrator may make mechanical term replacements in DELIV files.
- A project file over about 80 KB is split by sections into NN-<slug>-part-1.md, NN-<slug>-part-2.md; README.md lists the parts.
- Amazon lines are fedkb, ragas and dbrd. Every line may use MEMORY and CHATS (fedkb.md, ragas.md, dbrd.md, rheem.md, mewt.md, infor.md, portfolio.md).

## 3. Content rules

1. Whole project. Describe the whole system and the whole team's work, never one person's part. Write in neutral third person: "the team", "the service", "engineers". Never "I", "you" or "the user".
2. Cover the prep doc fully. Every section, flow, component, number, decision, trade-off, failure story, lesson and every question in its question bank must be answerable from the metadata. Write the facts behind each answer; do not copy the spoken answers.
3. Leave out only who-did-what and coaching: ownership, authorship, credit, contribution share, "read this first" ownership warnings, bullet-wording verdicts, interview-room advice (what to say or avoid), and questions to the person about their own part. Mark these "skipped: ownership or coaching" in the coverage map.
4. Facts only.
   - Amazon lines: every fact and number comes from a source: the prep doc, RESEARCH, MEMORY, CHATS, or live code and docs read with read-only tools. Never invent. If no source records something, leave it out and list it as "not recorded" in your hand-over or response file.
   - Non-Amazon lines: the prep files are the story. Keep their details and numbers exactly. You may add design detail that fits the prep files and the public docs of the tools they name (how Jenkins, Jama, Kafka, Spring or AWS behave). Never add a new number unless you derive it from prep numbers; then show the math in the text.
5. Every number states its meaning, unit, time period and how it was measured.
6. When sources disagree on a figure, use the most direct one (a raw table, log, metric or the code) in the text, and list the other figure in the file's last section, "Where sources give different figures". Neutral wording only.
7. No labels or tags: no [you said], [prep], [public], [CONFIRM], [GUESS], [inferred], [important], [made up], "(made up)", [verified], "Verified in code", and no source notes that name internal items.
8. Plain, simple English with technical terms kept. Tables for lists of facts. Text diagrams inside code blocks.

## 4. What must never appear in DELIV

1. People: no names, aliases, logins, emails or handles. Use a role (engineer, product manager, manager, reviewer) only when the fact needs one.
2. Code identifiers: no repository, package, module, class, function, hook, method, variable or constant names; no file names or paths; no branch names; no commit hashes. Describe each part by its job in plain lowercase words: "the ingestion Lambda", "the form builder", "the page-config hook", "the status column".
3. Internal resource names: no table, queue, bucket, Lambda, state machine, stack, alarm, metric, dashboard, IAM role, flag or experiment names; no AWS account IDs, resource IDs, ARNs or hostnames. Describe a key or path layout in words ("the S3 key starts with the KB id, then the upload folder, then the file name").
4. Tracking IDs: no code review IDs, ticket or issue IDs, doc IDs, task or goal IDs.
5. URLs: no internal URLs. Public reference links go only in the "Public references" table of glossary.md (lines without glossary.md: their own Glossary sections).
6. Amazon lines: no internal product, org, team, tool or system names. Use the generic words below. Public AWS services, public models and public open-source tools keep their names.

| Amazon internal name | Write instead |
|---|---|
| Digital Central, DC | the self-service launch portal |
| Digital Acceleration, DA | the digital launch org |
| ClientX | the portal platform team |
| Admin Console | the admin console |
| Console Registry | the app registry |
| tenant (a portal plug-in app) | tenant app |
| Parker | Parker (allowed, it is in the resume bullets); on first use in each file write 'Parker, the AI assistant' |
| Launch Acceleration, LA | the launch workflow platform |
| LADMS | the launch data service |
| Feature Hub | the feature adoption portal |
| ACS | the managed config store |
| ORCA, PDL | the workflow engine, a workflow definition (DAG) |
| Meridian | the company's React design system |
| Coral | the internal service framework (Smithy-modeled APIs) |
| Brazil, version set | the build system, the dependency set |
| Pipelines, Apollo | the CI/CD pipeline, the deployment system |
| Hydra | the integration-test approval step of the CI/CD pipeline |
| Weblab | a feature flag (A/B experiment) |
| Bindle, BRASS | a permission group, the authorization service |
| SIM, SIM-T, CTI | a ticket, the ticketing system, a ticket category |
| Isengard, Midway | AWS account management, corporate single sign-on |
| Quip, Chorus | a design doc, an internal doc |
| CRUX, CR | code review |
| Mons | the portal's front-door routing layer |
| Kingpin, Taskei, Asana | a goal tracker, a task tracker |
| EP team | an engineering productivity team |

Extend this list in your term map for anything else internal.

Allowed names: the employers (Amazon, Rheem, Infor, SuperPe, MEWT); "Federated KB", "Parker", "BRD"; public services, products, libraries, models and standards (S3, SQS, Lambda, Step Functions, Bedrock, DynamoDB, CloudWatch, EventBridge, KMS, IAM, OpenSearch Serverless, CDK, SAM, Titan, Nova, Claude, Cohere Rerank, RAGAS, React, TypeScript, React Hook Form, TanStack Query, Smithy, Java, Spring Boot, Kafka, Python, Jenkins, Jama, JUnit and the like).

## 5. Deliverable template

Each experience folder holds:

- README.md: one paragraph per project; the resume bullet(s) the prep doc explains, word for word (with any internal name swapped for its generic words); a table of files with one line each.
- 00-context.md: what the company and the org do; the team (size and roles when known); the product and its users; the role title and dates; the tech environment; how the projects fit together.
- One file per project or resume bullet (names in section 2), with these numbered sections in this order. Write "Not applicable" when a section does not apply.
  1. Summary: what, why, how and the result, in 5-8 sentences
  2. Context and problem: before and after
  3. Goals, requirements and constraints: functional, non-functional, in scope, out of scope
  4. Users and use cases
  5. Architecture: component | role | technology table, a text diagram, environments
  6. Data model: entities, keys, fields, example records, retention
  7. Interfaces: APIs, events and messages, contracts, auth
  8. Configuration, flags and environments
  9. End-to-end flows: one subsection per flow with its trigger, numbered steps that each name the component, the action and the data in and out, failure paths, and a text sequence diagram. Each step gives the part's job, its input, its output, and the rule or condition it applies. Say which step decides each outcome (for example, which step decides that a field is hidden)
  10. Reliability and error handling: retries, idempotency, ordering, dead-letter queues, timeouts, recovery
  11. Security and access control
  12. Performance, scale and cost
  13. Testing and quality
  14. Build, CI/CD, deployment and rollout
  15. Monitoring, alarms and operations
  16. Incidents, bugs and fixes: date | what broke | cause | fix | result
  17. Metrics and results: number | meaning | how measured | period
  18. Decisions and trade-offs: decision | options | chosen | why | trade-off
  19. Known limits and future work
  20. Timeline: date | milestone
  21. Lessons learned
  22. Where sources give different figures (only when there are any)
- glossary.md: term | meaning, then a "Public references" table: title | public link.

## 6. Work files (WORK/<line>/; internal names are allowed here only)

- term-map.md: internal term or identifier found in the sources | the words used in DELIV.
- extra-terms.txt: one forbidden term per line: every internal name, identifier and person name from term-map.md. A line that starts with "re:" is a regular expression. The lint reads this file.
- allow-terms.txt: public CamelCase or snake_case names your files use that TOOLS/allow-terms-base.txt lacks. Public names only.
- coverage-map.md: prep file | section heading or question number(s) | topic in plain words | where covered (DELIV file and section number) | status (covered / skipped: ownership or coaching / differs: see section 22). Every section heading of every prep file and every question number must appear. Questions may share a row when they map to one place.
- handover-v1.md, review-round-N.md, response-round-N.md, as sections 8-10 say.

## 7. Lint

Run `python3 /Users/nvchinta/.kiro/crew/workspace/interview-prep/project-metadata-work/_tools/lint_metadata.py --line <line> <your DELIV files or folder>`. It applies the Amazon rules for fedkb, ragas and dbrd, and reads WORK/<line>/extra-terms.txt and allow-terms.txt. Add `--camel` to list every CamelCase and snake_case token, so you can check each one. A line is clean only when the lint prints "0 violations".

- Stamp: `python3 TOOLS/lint_metadata.py --line <line> --coverage WORK/<line>/coverage-map.md --stamp WORK/<line>/stamp-<v1|r1|r2|r3>.txt [--require WORK/<line>/handover-v1.md] [--review WORK/<line>/review-round-N.md --response WORK/<line>/response-round-N.md] <your DELIV files>`. It writes the stamp only when the lint finds 0 violations, the coverage map is complete, every --require file exists, and (fix rounds) every review ID has a status in the response. The stamp is the bar of every writer step. Never write a stamp by hand.
- Number coverage: `python3 TOOLS/number_coverage.py --prep <prep files> --deliv <DELIV files>` lists figures that appear in the prep files but not in the metadata.

## 8. Writer, version 1

1. Call work_brief.
2. Read every prep file of your line fully. Then read your RESEARCH folders and MEMORY, and CHATS when useful. Amazon lines: before you call a fact 'not recorded', search the live code and docs, read-only.
3. Build term-map.md and extra-terms.txt as you read.
4. Write the DELIV files, one project file at a time. Write each file in parts: fs_write the first sections, then fs_append one section at a time.
5. Write coverage-map.md, then fill every gap it shows.
6. Run the lint until it prints "0 violations". Read the --camel list and replace every internal identifier.
7. Write handover-v1.md: files and sizes; the lint result; prep points skipped and why; facts not recorded in any source; and (non-Amazon lines) every design detail you added beyond the prep files.
8. Last, run the stamp command for stamp-v1.txt with --require WORK/<line>/handover-v1.md; fix and re-run until it is written.
9. work_report done with a two-line summary.

## 9. Reviewer, round N (a separate agent; never edit DELIV)

1. Call work_brief.
2. Read every prep file of the line fully, every DELIV file of the line, and WORK/<line>/coverage-map.md and term-map.md. For N above 1, also read review-round-(N-1).md and response-round-(N-1).md.
3. Check:
   a. Coverage: walk the prep files section by section and question by question. Can the metadata alone give the full facts for each? Spot-check at least 30 coverage-map rows against the DELIV text. Run number_coverage.py over the line's prep files and DELIV files, and list each missing figure that matters as an open question.
   b. Completeness: could a new engineer explain the whole project from the metadata alone? Check each template section for depth: every flow step names the component, action and data; every number has meaning, unit, period and method; every decision has options and reasons; failure paths exist; nothing is vague.
   c. Consistency: contradictions between files, with the prep files, or between numbers.
   d. Rules: run the lint, then read for names, identifiers, internal terms, tags, coaching and ownership text the lint misses. Read every file fully for internal names written as plain words, such as team nicknames or product code names in lowercase.
   e. For N above 1: the status of every earlier question (resolved / partly / not).
   Never ask who did what or what the person's own part was.
4. Write WORK/<line>/review-round-N.md:
   - Counts: open questions by severity, rule violations, earlier questions by status.
   - Open questions: ID (RN-01, RN-02 ...) | severity (must / should) | DELIV file and section | prep reference | question | what would resolve it.
   - Rule violations: DELIV file:line | text | rule.
   - For N above 1, earlier questions: ID | status | note.
   - List the design details the writer added beyond the prep files (non-Amazon lines), and flag any that contradict the prep files.
5. work_report done with the counts.

## 10. Writer, fix round N

1. Call work_brief.
2. Read WORK/<line>/review-round-N.md. Address every open question and every violation: find the answer in the sources, then add or fix the content inside the template.
3. Amazon lines may read live code and docs with read-only tools to answer. Non-Amazon lines may add detail as rule 3.4 allows.
4. Update coverage-map.md, term-map.md and extra-terms.txt. Run the lint until it prints "0 violations".
5. Write response-round-N.md: ID | what changed | where (file and section) | status (resolved / not recorded in any source / disagree, with the reason). List every design detail you added. Amazon lines: search the live code and docs, read-only, before you write 'not recorded'.
6. Last, run the stamp command for stamp-rN.txt with --review and --response; fix and re-run until it is written.
7. work_report done with counts by status.

## 11. Integrator (after every line finishes fix round 3)

1. Lint every DELIV folder with its line (DELIV/infor: infor-a's files with --line infor-a, infor-b's with --line infor-b).
2. Fix any violation with mechanical term replacements only; never change facts. Log every replacement (file:line, old, new) in final-lint.md, then re-run the lint.
   - Check each folder written by several lines (rheem, infor) as a whole: README lists every file that exists, 00-context agrees with the project files, shared facts and terms agree, nothing contradicts.
   - Check that every ID in each review-round-3.md has a status in response-round-3.md.
   - Collect every item marked 'not recorded in any source' or 'disagree' from all response files into a 'Needs the owner' table in final-lint.md (line | ID | question).
3. Write DELIV/README.md: what this is, one row per experience folder, the template, how to use it.
4. Add a note at the top of RESEARCH/README.md: it holds raw research with internal identifiers; the clean metadata is in DELIV, and that it stays on this laptop only.
5. Append one line to MEMORY/projects.md that points to DELIV.
6. Last, write WORK/final-lint.md: per folder, the files, sizes and lint counts (all 0).
7. work_report done.

## 12. Line notes

- fedkb: the two bullets share one system. 01 covers the whole architecture and the pipeline; 02 covers the portal and points to 01 for shared parts. Flows to include: KB registration, manual upload, ingestion, delete, bucket integration and sync, the status shown in the portal, access control, feature-flag gating, and how the assistant retrieves the documents.
- ragas: dataset and test data, the evaluation run, metrics and judge models, thresholds and fallbacks, the pipeline gate and its retries, the history of judges and thresholds, where results are stored, the long failure streaks and their causes, and the prompt and reranker parity fix.
- dbrd: both surfaces, the launch BRD and the feature-adoption configuration. Section 9 must trace the full rendering path hop by hop, by each part's job: from the config records, through the page-components API and its providers, to the client hooks, the form builder, the form components and the design-system controls, then edit, save, submit and lock. Also versioning, workflow start, caching on both sides, the compliance path and its latency, and the country "ANY" migration.
- rheem-a and rheem-b: the top-level files hold an interview-safe layer plus background; full-model/ holds the full model. Cover both. Where they differ, the top-level file wins, and section 22 lists the other figure. full-model/ may hold detail the top-level file lacks: cover it too. rheem-a writes the one company context.
- mewt: 00-read-me-first.md lists the behavioral-PDF facts and the conflicts it corrected; follow its corrected timeline.
- infor-a to infor-d: infor-a writes the one company context for all four.
