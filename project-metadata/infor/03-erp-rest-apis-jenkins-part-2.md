# Infor project 3: ERP and payroll REST APIs with Jenkins CI/CD, part 2 of 2 (sections 10 to 22 and Glossary)

Part 1 holds sections 1 to 9 (summary, context, goals, users, architecture, data model, interfaces, configuration and flows).

## 10. Reliability and error handling

| Concern | Mechanism |
|---|---|
| Retried single writes | PUT by external id is idempotent: the same call twice gives the same result |
| Retried batch posts | Idempotency key stored with a hash of the body and the job id in the same transaction as the job; the same key and body return the same job; a different body gives 422; upserts make any redo safe |
| Partial failure of a batch | Good rows saved, bad rows listed. A failure cap (more than 20% bad) stops the job and saves nothing |
| Worker crash | Job stays running (the chunks already written stay committed and readable); lease expires; another worker takes over and redoes the write pass |
| Stale worker | Per-chunk renewal with the claim's lease token fences it: zero rows updated means roll back and stop |
| Order between batches | One running job per tenant and resource type, oldest first, enforced by a partial unique index; another option, carrying the ERP's last-modified time and skipping older rows in the upsert, was named as an alternative |
| Durability | Job and raw rows saved before the 202 answer |
| Retry of a failed call in a split file | Only the failed call is resent, with the same key |
| Payroll read fails | Re-read from the last cursor; reads change nothing |
| Export acknowledged twice | Same counts: 200 again; different counts on an acknowledged export: 409; counts that do not match the export: 422 and re-read |
| Late corrections | Next export, a new version of the whole day, so the exported period is never changed in place |
| Deadline protection | Alert to the support team when an export is unacknowledged near the cutoff; alarm on the age of the oldest queued job |
| Overload | Gateway rate limits, batch cap, request size cap with 413. Jobs are queued, so a burst becomes a longer queue, not a crash |
| Why accept partial success | One bad interval should not block a week of good forecast data; the client fixes the bad rows and resends only those. Too many bad rows usually means a wrong file |
| Why not 207 | Batches are async, so row results are not known when the response is sent |
| Worker order inside a batch | Org units sorted parents first |
| Error rows hide values | Row number, field and code are enough because the client has its own file; values are not echoed to keep personal data out of logs and proxies |
| Failure modes the design avoids | See the table after this one (general hazards and the design response to each) |
| Flaky tests | A test that fails twice in a week with no code cause goes to quarantine with a ticket for the same sprint. No automatic retries, because retries hide real timing bugs, and timing bugs are exactly what async jobs have |

**Failure modes the design avoids.**

| Failure mode | Risk | Design response |
|---|---|---|
| Build output lost between pipeline stages | Each stage-level agent starts with a clean checkout, and a root build with no service module has nothing to stash | Two modules (service and API tests); build and Sonar on one agent; stash and unstash the jar, so the image holds the jar the unit tests ran on |
| API tests run before anything is deployed | A single-module build lets the unit-test and API-test plugins run together | Failsafe bound only in the API-test profile, run only by the deploy stage |
| Tests run against an old pod | Health stays up on the old pod during a rolling deploy | Git-commit-id plugin, 12-character id on both sides, version-wait script; tests start only when the info endpoint shows this commit |
| One bad row fails a 10,000-row batch | Typed validation of each row in the controller fails the whole request | Envelope-only validation, row fields as strings, row checks in the worker |
| Half the rows saved after a failed job | Validating and writing chunk by chunk leaves earlier chunks saved | Two passes: check, then write; failed means nothing saved |
| A GET creates an export | An export created on the first read, by a safe method | POST creates the export; GET only reads |
| A correction cannot move hours to another pay code | A version kept per line, not per day | Day-level id with version, correction and void change types |
| An older batch overwrites a newer one | A rule that only one job runs per key, kept by convention, fails when two workers race | Oldest-first claim plus a partial unique index on running jobs |
| A restarted pod passes the lease check | A lease identified by pod name is passed by a restarted pod with the same name | New lease token for every claim; renewal with the token fences a stale worker |
| A pull-request build wastes a Docker agent | A stage condition checked after the agent is taken | Condition checked before the agent |
| The nightly run re-pushes an image for an unchanged commit | An image built on every run | Check the registry first and reuse |

## 11. Security and access control

- Tokens: clients get an OAuth 2.0 token through the gateway; the service checks the JWT as a Spring Security resource server.
- One scope (or role) per resource and verb; the payroll client can read timecards and cannot write employees.
- Tenant: checked at the gateway (the tenant is in the URL path of the ION API Gateway and is checked against the token; a mismatch is rejected there). Inside the service the tenant is taken only from the token claim, never from the path or the body, and every query has a tenant filter. A security test calls with tenant A's token and asks for tenant B's job id; it must get 404, not 403, so it does not confirm that the id exists.
- Personal data: employee rows hold names, work email, job code, hire and termination dates, and hourly rate for labor cost. No bank details or national ids are held in WFM. Logs hold only external ids, job ids and counts. Validation errors name the field, never the value. Request bodies are not logged.
- Transport: HTTPS only, at the gateway and inside, because bearer tokens are sent only over TLS.
- Rate limits at the gateway per client; the service also caps batch size (10,000 rows) and request size.
- Pipeline secrets only in the Jenkins credential store, bound with credential binding for one block; Jenkins masks the values in the console log; nothing secret is in the pipeline file or the repository.
- Security API tests (about 15): missing token, wrong scope, other tenant.

## 12. Performance, scale and cost

| Topic | Figure and reasoning |
|---|---|
| Client size | A Fortune 500 US retailer, about 1,100 stores, about 8 departments each, about 2 volume drivers per store (sales and transactions), forecasts in 15-minute intervals (96 a day; 92 on the spring change day; 100 on the fall one); a week has 672 intervals (668 in the spring change week: 672 - 4, because a 23-hour day has 92 intervals, 4 fewer than 96; 676 in the fall one) |
| Volume-driver rows | 1,100 stores x 2 drivers x 96 intervals x 7 days = 1,478,400, about 1.5 million a week; 211,200 a day; about 22 calls of 10,000 rows a day |
| Timecard-day rows | 50,000 employees x 14 days = 700,000 per two-week pay period (an upper bound: not everyone works every day, and some days have more than one pay code); 700,000 / 1,000 per page = 700 pages |
| Largest QA test tenant | About 50,000 employees, sized like the client |
| 2 GB file | About 2,000 calls of about 1 MB, a sign it is the wrong tool |
| Write method | JDBC batches of 1,000 rows, one transaction per chunk. JPA save-all does dirty checks, events and sometimes a select before each insert, which is slower and heavier for hundreds of thousands of simple rows. JPA was still used for small rich objects. The daily volume file is sized to run in minutes, not hours: 211,200 rows in chunks of 1,000 is about 212 transactions |
| Indexes | Unique on tenant plus external id for employees and org units; tenant plus store plus driver plus interval start for volume drivers; tenant plus pay period plus status plus the cursor key for timecards; each matched a real query |
| Cursor versus offset | Offset 500,000 walks 500,000 rows; a cursor jumps by index. A measurement of deep pages showed offset paging slowing down, so cursors were chosen for timecards and page numbers for small lists |
| Scaling | The API layer is stateless, so more pods means more throughput. Workers share a job table with leases, so more pods means more workers. The database was the real limit, so batches were sized to be gentle on it |
| Merge pipeline | About 15 minutes per run; about 25 merges a sprint: 25 x 15 min = 375 min, about 6.25 machine-hours a sprint; about 14 nightly runs a sprint (14 days) plus short pull-request builds. Cheap next to 8 person-hours saved. A merge sometimes waited a few minutes for the run before it; developers kept working while it ran |
| Cost | About 6.25 machine-hours of pipeline time a sprint against about 8 person-hours of release work saved; no dollar figure |

Speed of the merge suite was kept by: small data per test, polling with a time limit instead of sleeps, large imports and slow edge cases only nightly, and watching the slowest tests in the report. Ideas for faster runs: cache Maven dependencies on the agents, run Sonar and the image build in parallel (not done: the API tests need the deploy, and the deploy needs the image, so the long path is a chain), split API tests across threads by resource.

## 13. Testing and quality

**Pyramid.** About 450 unit tests (JUnit 5 and Mockito) covering rules: validation, mapping, time zones, idempotency logic. Spring slice tests for controllers and repositories. About 180 REST Assured API tests against a real QA deploy, covering the real wiring: security, serialization, the database, the async worker and the error format. A small amount of manual exploratory testing on new endpoints at the top. Same rule, different layer, different bugs. The timecard and volume-driver tests cover both clock-change days, the 25-hour day and the 23-hour day.

**Split of the API tests:**

| Area | Tests |
|---|---|
| Employees (upsert, batch, read, validation) | 45 |
| Org units (hierarchy, effective dates) | 25 |
| Volume drivers (intervals, daylight saving, ranges) | 35 |
| Timecards (paging, snapshot, acknowledgement) | 40 |
| Import jobs (status, errors, retries, caps) | 20 |
| Security (missing token, wrong scope, other tenant) | 15 |
| Total | 180 |

The suite was written by the team, developers and QA together, in one API-test project with a shared base class and data helpers. QA added mostly edge cases in the same project, so QA time went to new risks, not to re-checking old ones by hand.

**Shape of an async test.** Post the batch with a fresh idempotency key and check for 202 and a Location header; poll the job until it reaches completed with errors (Awaitility, 60-second limit, 500 ms poll); then read the error list and check total errors 1, row 2 and the unknown-org-unit code. The test fails clearly if the job never finishes.

**Test data rules.**

- Every test creates its own data with a unique per-build prefix, so tests never depend on each other or on order.
- Async checks use Awaitility with a time limit, never a sleep.
- One QA test tenant, sized like the client, holds big reference data. It is loaded once and only read by tests.
- A nightly cleanup deletes rows with the prefix that are older than 2 days.
- Flaky tests: the quarantine tag excludes them; a test that fails twice in a week with no code cause is quarantined with a ticket; no automatic retries. Unique data and polling removed the usual causes.

**Quality gates.** The coverage rule is the JaCoCo check goal in the Maven CI profile, on line coverage of the service packages; if coverage drops below the threshold, the Maven verify fails and so does the build. Sonar runs only on the main development branch for speed, and because SonarQube branch and pull-request analysis needs a paid edition (Community Edition has none). Pull-request builds still run unit tests and the coverage check, so a pull request cannot lower coverage without failing. Reasons for a failed gate and the webhook requirement: see section 5.

**Contract testing.** None with the client at first; the OpenAPI spec was the contract and client IT tested in a client test environment. Consumer contract tests were named as the first improvement.

**Defect detection.** The tests check behavior clients rely on: status codes, error formats, row errors, paging and tenant isolation. A failed merge run stops the change before QA people see it.

**What the 180 are not.** Not UI tests and not other teams' services.

## 14. Build, CI/CD, deployment and rollout

**Pipeline summary.** See flows G to J in section 9. Plugins: Pipeline, Docker Pipeline, Credentials Binding, JUnit, JaCoCo, SonarQube Scanner and Lockable Resources.

**Timeouts.** Stage 1: 15 minutes; Image: 10; deploy: 5; version wait: 5 (300 seconds); tests: 15 on a merge, 60 at night; outer 120 minutes.

**Deploy and run.**

- One Docker image per commit, tagged with the commit id. The same image moves QA, staging, production.
- Spring Boot Actuator health for readiness and info for the commit id; the deploy waits for both.
- Config per environment from environment variables and the config store.
- Logs in JSON with a request id.
- Secrets: credential store only.

**Deploy steps (QA).**

1. The image stage pushes the image, tagged with the commit id, to the container registry.
2. The deploy script runs a Helm upgrade of the QA release to that image tag. The service runs as pods, and a rolling update replaces them one by one.
3. Actuator health shows the new pod is ready.
4. The version-wait script polls the info endpoint until the commit id equals this build's (up to 300 seconds).
5. The API tests run.

If the deploy or the version wait fails or times out, the build fails and the API tests are skipped. The pipeline has no rollback step, so a newer merge deploys a newer image on top. A bad build is fixed by merging a fix, which deploys a newer image.

**Rollout.**

| Phase | Detail |
|---|---|
| Late Aug to Sep 2021 | First version built |
| Mid-Sep to late Oct 2021 | About 3 sprints released by hand (the "before" window) |
| Late Oct 2021 | Pipeline live |
| Nov to mid-Dec 2021 | 3 sprints measured with the pipeline (the "after" window); APIs and pipeline finished by December in the team's own test environments |
| Mid-Nov 2021 to early Jan 2022 | Client holiday change freeze; did not stop the pipeline because it only deployed to the team's own test environments |
| Jan 2022 | Client pilot of the APIs, after the freeze. When the client started using the APIs was the client's decision |
| Pilot cycle | The old nightly CSV path stays available as a fallback for one pay cycle |

**Release ownership.** DevOps owned the Jenkins servers, agents, plugins and production deploys. The team owned the pipeline stages for this service up to the QA deploy and regression. Production is "not continuous deployment": it went through DevOps with a change request, company policy for a multi-tenant cloud.

**Planning.** Worked backward from the pilot date. Contract first, then employees and org units (everything else depends on them), then volume drivers, then timecards (the strictest checks). The pipeline stages grew alongside. Cut to make it: a job list endpoint and some extra query options on volume drivers. Tests and the error format were not cut.

## 15. Monitoring, alarms and operations

- Dashboards for job counts by status, error rate per tenant, the age of the oldest queued job and unacknowledged exports near the cutoff . Old queued jobs and missing acknowledgements were the two alarms that mattered.
- A short runbook for import jobs: how to read a job's errors, how to find a stuck job, how to re-run one safely. Support could answer most client questions without a developer.
- Logs in JSON with a request id; only external ids, job ids and counts are logged.
- Pipeline failure notices go by email to the authors of the commits in the failed build and to the developers; tools named for the team: a ticket tracker, a wiki, Git with pull requests, Jenkins, SonarQube.
- The test report (JUnit, JaCoCo) and the Sonar result are linked from the change request for production.

## 16. Incidents, bugs and fixes

Not applicable: no production incident has occurred. The pipeline deploys only to test environments, and the client pilot began after the period covered. The failure modes the design avoids are listed in section 10 as design reasons.

## 17. Metrics and results

| Number | Meaning | How measured | Period |
|---|---|---|---|
| 5 resources, 12 endpoints | Size of the external API: employees 3, org units 2, volume drivers 2, timecards 3, import jobs 2 | OpenAPI spec | At release |
| About 16 person-hours | Manual release work per two-week sprint before: build and package 2 + deploy to QA 2 + manual Postman regression 7 + fix and redeploy 2 + release notes and sign-off 2 + prod hand-off to DevOps 1 | Release-checklist time log; feature work and code review not counted on either side | 3 sprints before the pipeline |
| About 8 person-hours | After: review pipeline results 1 + exploratory tests on new endpoints 4 + release notes and sign-off 2 + prod hand-off to DevOps 1 | Same log | 3 sprints after |
| 50% | 8 / 16 = 0.50, the cut in manual release checklist work for this service over a sample of 3 sprints before and 3 after | Computed | 3 sprints before and 3 after |
| About 450 unit and about 180 API tests | Tests run on every merge to the main development branch | Jenkins test reports | Per merge |
| About 15 minutes | Time of one merge pipeline run | Jenkins stage times | Per run |
| About 25 merges per sprint | Volume of merges (an estimate of merges to the main development branch in one two-week sprint) | Estimate | Per sprint |
| About 1.3 s | Average API test time (240 s / 180) | Derived | Per merge run |
| 10,000 rows | Batch cap per call | Code | Constant |
| About 1.5 million, about 700,000 | Volume-driver rows per week and timecard-day rows per pay period for the largest test tenant | Arithmetic (see section 12) | Sizing for one large client |
| About 6.25 machine-hours | 25 merges x 15 min per sprint | Derived | Per sprint |
| 95 minutes | Worst-case nightly stage caps (15+10+5+5+60) | Derived | Per nightly run |

**Arithmetic checks.**

- Before: 2 + 2 + 7 + 2 + 2 + 1 = 16 hours. After: 1 + 4 + 2 + 1 = 8 hours. 8 / 16 = 50%.
- What went away: build 2 + deploy 2 + Postman 7 + fix-and-redeploy 2 = 13 hours. What was added: review 1 + exploratory 4 = 5 hours. Unchanged on both sides: release notes and sign-off 2 + hand-off 1. Net: 16 - 13 + 5 = 8 hours.
- Postman share: 7 / 16 is about 44%, the biggest single line, close to half. 16 hours is about two person-days at 8 hours a day.
- Endpoints: 3 + 2 + 2 + 3 + 2 = 12. API test split: 45 + 25 + 35 + 40 + 20 + 15 = 180. Merge time: 1 + 3 + 2 + 1.5 + 2.5 + 4 + 1 = 15.
- Volume: 1,100 x 2 x 96 x 7 = 1,478,400. Batch calls: 211,200 / 10,000 about 21.1, so about 22. Timecards: 50,000 x 14 = 700,000; pages: 700,000 / 1,000 = 700. A 2 GB file at about 1 MB per call is about 2,000 calls. Nightly runs: 14 per sprint.

**Scope of the numbers.** The 50% covers manual release checklist work for this one service (the 16 and 8 hours above, 3 sprints each side). Jenkins deployed to test environments only; production went through DevOps. The pipeline runs on every merge to the main development branch, not on every commit, and merges are folded into the next run.

**How these numbers relate.** The volume API's 1.5 million rows a week is raw input (1,100 stores, 2 drivers, 96 intervals a day, 7 days). The labor dashboard (the dashboard project) shows about 645,000 values for one district (40 stores x 8 departments x 672 intervals a week x 3 series = 645,120); that is forecast output for a smaller scope, a different stage of the same flow.

**Project window and rows.** The project (build and pipeline) ran late Aug to Dec 2021; the client pilot began in Jan 2022, after it. The 7 of 16 hours for manual regression (about 44%) is the "close to half" share. The 700,000 timecard-day rows per pay period is an upper bound (50,000 x 14); fewer in practice.

**Result for the client.** Before, the client heard about a failed file the next morning; now bad rows come back in seconds, each with a reason. About 8 hours of release work remain and are real work: reviewing pipeline results, hand-testing new endpoints, writing release notes, handing the release to DevOps. The hand-off stayed at about 1 hour and carries more information because the change request links the pipeline run, the test report and the quality-gate result.

## 18. Decisions and trade-offs

| Decision | Options | Chosen | Why | Trade-off |
|---|---|---|---|---|
| Transport | Nightly files, ION BODs, REST, streaming (Kafka) | REST with JSON | Fast feedback, row errors, easy for client IT; client systems were batch-based and not all Infor products; a stream would require the client to run a producer and track offsets | Clients must handle tokens and polling. No ION monitoring and replay for free, so the service has its own job status |
| Single writes | POST, PUT by external id | PUT by external id | Idempotent by nature; the ERP owns the id | The service's internal id is hidden from clients; full record always sent |
| Big writes | Synchronous, async job | Async job with 202 and Location | No long HTTP calls; restart-safe | Clients poll; more tables |
| Partial failure | All or nothing; partial success | Partial success with a failure cap | One bad row does not block good data | Clients must read the error list |
| Row checks | Validation on each row in the controller; in the worker | Envelope in the controller, rows in the worker with fields as strings | One bad row cannot turn a batch into a 400 | Type errors show up later, in the job |
| Worker shape | Validate and write chunk by chunk; two passes | Check pass then write pass | Failed means nothing saved | Rows are read twice |
| Export creation | First GET creates it; explicit POST | Explicit POST | GET stays safe | One more call for payroll |
| Corrections | Change the old export; reversal plus new line; new version of the line; new version of the day | New version of the whole day in the next export, void for a removed day | Payroll never guesses; locked periods stay locked | Payroll must handle versions |
| Acknowledgement numbers | Hash of rows; record count plus total hours | Count plus total hours | Payroll can compute both without a shared hashing format | Weaker than a hash |
| Very large inputs | One big body; chunks; file upload | Chunks of 10,000 rows; 413 above the limit | About 22 calls a day; each chunk retried alone | Clients split files |
| Order between jobs | Any order; one job per key; source timestamp | Oldest-first claim, one running job per tenant and type (partial unique index) | Older data cannot overwrite newer even when two workers race | Less parallel work per tenant |
| Retries | Nothing; client-side only; idempotency key | Idempotency key plus upserts | A repeated batch is the same job | Key table and cleanup |
| Pagination | Offset; cursor | Cursor for timecards; page and size for small lists | Fast and stable on deep pages | Cursor harder for clients than page numbers (they were easier for clients) |
| Delete | Delete endpoints; status change | Status change with a date | History must stay; past timecards point to them | Data is kept |
| Versioning | Path; header | Path (v1) | Simple at the gateway, visible to client IT | Breaking change means v2 |
| Merge suite | Everything on every merge; split | Merge suite (about 15 min) plus nightly (switch by trigger cause) | Fast enough that people keep it on; slow tests move to the nightly run so merges are not slowed | Some bugs found the next morning |
| Build output across agents | Rebuild per stage; stash; one agent | Two modules; build and Sonar on one agent; stash the jar for the image | Sonar sees classes; the image holds the tested jar | Stash size limits for large files |
| Sonar on pull requests | Everywhere; main development branch only | Main branch only | Speed; Community Edition had no pull-request analysis | Pull requests only get unit tests and coverage |
| QA environment | Shared freely; locked | Lock per deploy-and-test | No cross-merge confusion | Short waits; serializes merges |
| Production deploy | Jenkins; DevOps change | DevOps through a change request | Company policy for a multi-tenant cloud | Not continuous deployment |
| JPA versus JDBC for imports | JPA save-all; JDBC batches | JDBC batches for imports, JPA for small objects | Speed and memory | More hand-written SQL |
| Flaky tests | Auto-retry; quarantine | Quarantine with a ticket | Retries hide timing bugs | A test leaves the merge run until fixed |
| Rebuild for each environment | Rebuild; one image | One image tagged by commit id | The tested thing is the shipped thing | None |
| Parallel stages | Parallel; chain | Chain | API tests need the deploy; the deploy needs the image. Speed came from moving slow tests to the nightly run | Longer path |

**Cross-project comparisons.** The same idea, save first, process later and make retries safe, is used in this project and in the Kafka outbox project. Inside the team's own platform both ends were owned, so events fit; for the client, REST fit. The API's idempotency key and the consumer's processed-event table both save the key in the same transaction as the work: in the API the client picks the key and a hash of the body is stored with the job (the same key and body return the same job, a different body gets 422); in the consumer the event id comes from the outbox row and a repeat is skipped. A server-side rollup endpoint to speed up the labor dashboard was not chosen in the dashboard project because the dashboard API belonged to another team, that team's release was already planned, this service is for integration and not reporting, and moving work to the server does not remove it. A server-side rollup was written up as a follow-up.

**Working decisions.** Cursor paging was chosen for timecards over offset paging after measuring deep pages. A short runbook for import jobs lets support answer most client questions. The pipeline is built in stages (build, tests, image, deploy, API tests), each working before the next is added. API tests on every merge are kept from slowing merges by holding the merge run near 15 minutes and moving slow tests to the nightly run.

## 19. Known limits and future work

1. No consumer contract tests with the client at first; add them early so changes on either side are caught before QA.
2. Clients poll job status; a webhook or event when a job finishes would remove polling. For Infor products, sending BODs through ION would make sense because they already speak it; the REST API would stay for reference data.
3. API tests run in one thread; splitting by resource could cut minutes. Caching Maven dependencies and running Sonar and the image build in parallel could also shorten the run.
4. Release-effort numbers measured once, not tracked every sprint; publishing them every sprint would show the improvement over time.
5. The QA lock serializes merges; ephemeral test environments per merge would remove it.
6. No self-service view of import health for the client.
7. No file-upload path for very large files (object storage plus a streaming worker).
8. No job-list endpoint in the first release.
9. The quality-gate wait holds a build agent for up to 5 minutes; it could move to its own stage with no agent.
10. A full replacement by PUT needs the full record; PATCH with JSON Merge Patch was not built.
11. Premium-pay lines are system-approved; a late premium goes out in the next export and the client's payroll rule decides its pay cycle.

## 20. Timeline

| Date | Milestone |
|---|---|
| Late Aug 2021 | Build of the integration service begins |
| Sep 2021 | First version built |
| Mid-Sep to late Oct 2021 | About 3 sprints released by hand; the checklist log gives the "before" figure |
| Late Oct 2021 | Pipeline live |
| Nov to mid-Dec 2021 | 3 sprints measured with the pipeline; the "after" figure |
| 7 Nov 2021 | The fall time change; the pay period ending 13 Nov has 676 weekly intervals |
| Mid-Nov 2021 to early Jan 2022 | Client holiday change freeze |
| Dec 2021 | APIs and pipeline finished in the team's own test environments |
| Jan 2022 | Client pilot of the APIs; the nightly CSV path stays as a fallback for one pay cycle |
| 2022 | Premium-pay lines from the outbox and premium-pay project start to appear in the timecard export |

## 21. Lessons learned

1. Bad data is the normal case in integration. Row-level errors give the sender something they can fix. "The file failed" is not enough.
2. Make retries safe from day one. PUT by external id and an idempotency key made "just send it again" a safe answer.
3. A fast pipeline is a trusted pipeline. The merge run stayed near 15 minutes and slow tests ran at night, so people kept using it.
4. Measure the boring work. The checklist time log turned "it feels faster" into a number.
5. Automation removed the repeated part of release work, not the judgment part (reviewing results, exploratory tests, release notes, sign-off, hand-off). That is why about 8 hours remain and not zero.
6. Writing the API tests took time, but that was feature work spent once; the manual checks were spent every sprint and repeated the same clicks. Failures are now caught at merge and their fix time sits in feature work, which neither number counts.
7. Add contract tests with the client earlier, and publish the release-effort numbers every sprint.
8. The hardest requirement was row-level errors (row, field, an actionable reason); it shaped the whole async job design. The hardest technical problem was mapping: the ERP and WFM use different codes for pay types and departments, and timecards depend on the store's local date, so a mapping table per client and an unknown code becoming a row error, never a silent default.

## 22. Where sources give different figures

| Item | Figure used | Other figure | Note |
|---|---|---|---|
| Dashboard values for one district | About 645,000 (40 x 8 x 672 x 3 = 645,120) | About 650,000 | The rounded figure used for the dashboard bullet |

## Glossary

| Term | Meaning |
|---|---|
| WFM | Workforce Management: Infor software that forecasts labor need, schedules staff, tracks time and attendance and sends hours to payroll |
| ERP | Enterprise resource planning system: the client's system of record for employees, stores and sales |
| Volume driver | A measure that creates work in a store, such as sales dollars or transaction count per 15-minute interval |
| Timecard | Approved worked hours for one employee on one work date, split by pay code |
| Pay code | A label such as regular, overtime or a night premium that payroll turns into money |
| Org unit | A store, department or cost center in the hierarchy |
| Tenant | One client's isolated data space in a multi-tenant platform |
| ION | Infor's integration layer; moves business messages between systems |
| BOD | Business Object Document: an XML message with a noun and a verb |
| ION API Gateway | Infor's gateway that puts REST APIs behind OAuth 2.0 |
| OAuth 2.0 | Token-based authorization; clients send a bearer token |
| JWT | A signed token with claims such as the tenant |
| PUT | HTTP method that replaces a resource; repeating it gives the same result |
| 202 Accepted | Response meaning the request was accepted and is still being processed |
| Idempotency key | A unique key a client sends so a retry does not repeat the work |
| Upsert | Insert a row, or update it if it exists |
| Lease | A time-limited claim on a job by one worker |
| Fencing | Using a unique token so a stale worker cannot commit after another has taken over |
| Problem details (RFC 7807) | Standard JSON error shape |
| Cursor (keyset) pagination | Paging by "after this key" instead of an offset |
| Snapshot | A fixed set of records taken at one moment |
| Multibranch pipeline | A Jenkins job that creates a build job for each branch and pull request |
| Declarative pipeline | A Jenkins pipeline written as structured code in the repository |
| Quality gate | A SonarQube pass-or-fail rule set for code quality |
| JaCoCo | A Java code-coverage tool |
| REST Assured | A Java library for API tests |
| Awaitility | A Java library for waiting on async results with a time limit |
| springdoc-openapi | Library that builds the OpenAPI spec and Swagger page from Spring controllers |
| Postman | A tool for calling APIs by hand |
| LFSO | Labor Forecasting and Schedule Optimization: the WFM forecasting and scheduling module |
| Labor standard | A rule that turns forecast volume into the staff time needed per 15-minute interval |
| SFTP | Secure file transfer over SSH, used for the nightly CSV files |
| CSV | Comma-separated text file |
| Kafka | A distributed event log used for streaming messages |
| Outbox | A pattern that saves an event in the same database transaction as the data change and publishes it later |
| Maven | Java build tool; runs the build and test phases |
| Surefire | Maven plugin that runs unit tests |
| Failsafe | Maven plugin that runs integration or API tests in the verify phase |
| JUnit 5 | Java test framework |
| Mockito | Java library for test doubles |
| Docker | Packages an app and its runtime into an image |
| Helm | Package manager for Kubernetes deployments |
| Ansible | Tool that runs deployment steps from scripts |
| Actuator | Spring Boot module that exposes health and info endpoints |
| Swagger UI | A web page generated from the OpenAPI spec for trying API calls |
| JDBC | Java database access interface; supports batch statements |
| JPA | Java object-relational mapping standard |
| Bean Validation | Java annotation-based field checks |
| Spring Security | Spring module for authentication and authorization |
| SonarQube | Code quality server with a pass-or-fail quality gate |
| Jenkins stash step | Saves files in one stage so a later stage on another agent can restore them |
| DevOps | The separate team that owns Jenkins servers and production deploys |

**Public references**

| Title | Public link |
|---|---|
| Infor Developer Portal: how to call an ION API | https://developer.infor.com/tutorials/enterprise-integration/how-to-call-an-ion-api/ |
| Infor Developer Portal: adding APIs in the API Gateway | https://developer.infor.com/tutorials/api-gateway/adding-apis-in-the-infor-os-api-gateway |
| Infor docs: BOD messaging | https://docs.infor.com/ln/latest/fr-fr/lnolh/ffog/ffcommoncommon_ff_bod_messaging.html |
| Infor Developer Portal: ION object schemas | https://developer.infor.com/tutorials/enterprise-integration/customize-object-schema-bod-json-any |
| RFC 7807: Problem Details for HTTP APIs | https://www.rfc-editor.org/rfc/rfc7807 |
| IETF draft: idempotency HTTP header field | https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ |
| Jenkins Pipeline syntax | https://www.jenkins.io/doc/book/pipeline/syntax/ |
| SonarQube scanner steps for Jenkins | https://jenkins.io/doc/pipeline/steps/sonar |
| SonarQube pipeline pause and webhook | https://docs.sonarsource.com/sonarqube-server/10.7/analyzing-source-code/ci-integration/jenkins-integration/pipeline-pause |
| springdoc-openapi getting started | https://springdoc.org/getting-started.html |
| springdoc-openapi features | https://springdoc.org/features.html |
| Infor ION API SDK: OAuth 2.0 inbound calls | https://github.com/infor-cloud/ion-api-sdk/blob/master/DotNetWebClientOAuth2/README.md |
| REST Assured usage guide | https://github.com/rest-assured/rest-assured/wiki/Usage |
