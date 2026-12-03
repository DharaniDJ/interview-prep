# Infor project 3: ERP and payroll REST APIs with Jenkins CI/CD (late Aug to Dec 2021)

Resume bullet this file explains:

> Developed RESTful APIs for ERP system integration with Spring Boot, deployed via Jenkins CI/CD -- reducing manual release effort by 50% per sprint with automated regression on every merge.

Short form of the bullet: Spring Boot REST APIs linking Infor Workforce Management (WFM) to client ERP and payroll systems, with about 180 API regression tests run on every merge in Jenkins, which halved manual release effort per sprint.

## 1. Summary

Infor Workforce Management (WFM) forecasts store traffic, builds staff schedules and sends approved worked hours to payroll. For a large US retail client it needed employee, store and sales data from the client's ERP and HR systems, and payroll needed approved timecards back. In 2021 all of this moved as nightly CSV files over SFTP, one client-specific script per feed. A failed file was found the next morning, was fixed and re-run by hand, and the sender never learned which rows were wrong.

The team built an integration service with REST APIs: 5 resources (employees, org units, volume drivers, timecards, import jobs) and 12 endpoints, on Spring Boot 2.5 and Java 11. Single writes are idempotent PUT calls. Large uploads (up to 10,000 rows per call) return 202 Accepted with a job id; a background worker checks every row, saves the good rows, and lists the bad rows for the sender. Batch calls carry an idempotency key so a retry does not load data twice. Payroll reads timecards through an export that is created with a POST, read page by page with a cursor, and closed with an acknowledgement that carries a record count and total hours.

The service's first versions were released by hand for about three sprints: build, deploy to QA, a long manual Postman regression, fixes and redeploys, release notes and a hand-off to DevOps. This took about 16 person-hours per two-week sprint. A declarative Jenkins pipeline then built the service on every merge to the main development branch, ran about 450 unit tests, a code-quality gate, deployed to QA and ran about 180 REST Assured API tests in about 15 minutes. Manual release work fell to about 8 person-hours per sprint (a 50% cut), measured on the release checklist over 3 sprints before and 3 sprints after. Jenkins deployed to QA only; DevOps deployed to production through a change request.

## 2. Context and problem

**Before.**

| Area | State before the project |
|---|---|
| Data movement | Nightly CSV files over SFTP, one client-specific script per feed |
| Failure feedback | A failure at about 2 a.m. was found in the morning, fixed and re-run by hand. The sender got a log line at best, not "row 4,512 has an unknown store" |
| Row-level feedback | None. The sender did not learn which rows were wrong |
| Releases of the new service | First versions released by hand for about 3 sprints (mid-September to late October). Each sprint someone built, copied to QA and ran a long Postman checklist by hand: about 16 person-hours |

**After.**

| Area | State after |
|---|---|
| Data movement | REST APIs; the sender gets an answer in seconds and bad rows come back one by one with a reason |
| Reruns | A normal API call, not a manual job |
| Releases | A pipeline builds, tests, deploys to QA and runs the API regression on every merge; manual release work about 8 person-hours per sprint |

**Why it mattered.** WFM is downstream of the ERP for master data (employees, stores, departments) and for sales numbers that drive the forecast, and upstream of payroll for hours. Payroll has a fixed time to calculate pay after a period ends, so late or wrong hours mean late or wrong pay. The export to payroll is the flow with no slack.

**Where the work sits in the wider story.** A volume driver feeds the forecast; labor standards then turn the forecast volume into staff needed per 15-minute interval, and schedules are built from that. Sales data still reached the forecast through nightly files in 2021. The client pilot of the APIs started in January 2022, after the client's holiday change freeze. The outbox and premium-pay project (premium pay from shift swaps, 2022) adds premium-pay lines to the WFM timecard through an internal WFM interface, and payroll then reads them through the timecard export as their own pay code.

## 3. Goals, requirements and constraints

**Functional goals**

- Replace nightly files with REST APIs for employees, org units (stores, departments, cost centers), volume drivers (sales and transactions per 15-minute interval), timecards for payroll, and import-job status.
- Accept big uploads without long HTTP calls, with row-level errors that name the row, the field and a reason the sender can act on.
- Make every retry safe: single writes and batch posts.
- Give payroll a stable, repeatable way to read approved hours, with a done signal, and a clean way to receive corrections after export.
- Run the same regression checks automatically on every merge to the main development branch, so the manual release checklist shrinks.

**Non-functional goals**

- Multi-tenant isolation: one client never sees another's data.
- Exact decimals for hours and money, correct time zones and daylight-saving days.
- Personal data kept out of logs and error messages.
- A merge pipeline fast enough (about 15 minutes) that people keep trusting it.

**In scope**: the five resources, async jobs, the timecard export, OpenAPI documentation, API tests, and the Jenkins stages up to the QA deploy and regression.

**Out of scope**: real-time sync, delete endpoints, bank or tax data, any user interface, upload of very large files (a 2 GB file would need object storage and a streaming worker), a job-list endpoint (cut to a later release), production deploys (owned by DevOps), and the Jenkins servers.

**Constraints**

| Constraint | Detail |
|---|---|
| Stack | Spring Boot 2.5, Java 11, Maven, Docker, Jenkins, SonarQube, JaCoCo, REST Assured |
| Spring Boot 2.5 | No built-in problem-details class (that arrived in Spring 6); no JSON body size limit of its own (the form-post limit covers forms only) |
| Client | Client systems worked in batches (end of day or end of pay period) and called REST easily; running a Kafka producer would have been a large ask for their IT team |
| Holiday freeze | The retail client froze changes from mid-November to early January. Jenkins deployed only to the team's own test environments, so the freeze did not stop the pipeline |
| Production | A multi-tenant cloud: production deploys go through a change process owned by DevOps |

## 4. Users and use cases

| User | Use case |
|---|---|
| Client ERP, HR and point-of-sale systems | Send employees, org units and volume drivers; read job status and row errors |
| Client payroll system | Create an export for a pay period, read timecards page by page, acknowledge the counts, receive corrections in later exports |
| Client IT team | Try calls on the generated Swagger page in a client test environment; read the OpenAPI contract |
| Support team | Read a job's errors, find a stuck job, re-run one safely (a short runbook covers this); get an alert when an export is unacknowledged near the cutoff |
| Developers | Merge to the main development branch and get a green or red answer from the pipeline |
| QA engineers | Add API tests (mostly edge cases) in the same API-test project; test new endpoints by hand |
| DevOps | Own the Jenkins servers, agents, plugins and production deploys; read the change request that links the pipeline run, the test report and the quality-gate result |
| Architect and tech lead | Agree the API contract with client IT; design the background-job, lease and export flows |

The team: about six developers, two QA engineers, a tech lead, an integration architect, and DevOps as a separate team. Two-week sprints. Pull requests with at least one senior reviewer; the pull-request build had to be green before merge, and for API changes the architect also checked the spec difference.

## 5. Architecture

| Component | Role | Technology |
|---|---|---|
| Company API gateway (the ION API Gateway in Infor's platform) | Token check, tenant check against the token, request body size cap (413), per-client rate limits, routing | Infor OS API gateway, OAuth 2.0 bearer tokens |
| Integration service | One service with resource controllers, job service, import worker, mapping service, export service and an error handler | Spring Boot 2.5, Java 11, one Docker image |
| Resource controllers (employees, org units, volume drivers, timecards, import jobs) | Scope and tenant checks, header checks, envelope validation, 200/201/202 answers | Spring MVC, Bean Validation (needs the validation starter since Spring Boot 2.3), Spring Security resource server |
| Job service | Idempotency check; saves a job and its raw rows in one transaction | Spring, JDBC |
| Import worker | Claims the oldest queued job per tenant and type, two passes (check, then write), JDBC batch upserts, row errors | Background worker in the same service, JDBC batching |
| Mapping service | Per-tenant pay-code and org-id mapping | Mapping table per client |
| Export service | Creates the timecard export, serves cursor pages, records the acknowledgement | Spring, SQL |
| Error handler | One advice class that turns exceptions into problem-details JSON | RFC 7807 shape, hand-built body |
| API documentation | OpenAPI 3 spec and Swagger UI from the controllers | springdoc-openapi 1.x |
| Tables | Job, raw rows, row errors, idempotency keys, exports, pay-code mapping | Relational database (Oracle, SQL Server or PostgreSQL) |
| API-test module | About 180 REST Assured tests with JUnit 5 and Awaitility | Separate Maven module |
| Pipeline | Multibranch Jenkins pipeline: pull-request build, merge pipeline to QA, nightly full suite | Declarative pipeline file in the repository |

```
Client ERP / HR / POS                         Client payroll
   |  (OAuth 2.0 token from the gateway)          ^   |
   v                                              |   v
Company API gateway: token check, tenant check, body size cap (413), rate limits, routing
   |
   v
Integration service (Spring Boot 2.5, Java 11, Docker)
   1. Controller: check scope and tenant, check headers, validate the envelope only
   2a. Small write (PUT one employee): upsert in one transaction -> 200 or 201
   2b. Batch write: save job and raw rows (one transaction) -> 202 Accepted + Location of the job
   3. Import worker (background): claim the oldest queued job whose tenant and type has none running,
      with a lease token, then two passes
        pass 1: parse, validate and map every row -> row errors keyed by (job, row number, field)
                too many errors? -> job failed, nothing written
        pass 2: good rows -> JDBC batch upsert in 1,000-row chunks, lease renewed per chunk
        -> job status: completed / completed with errors (running until the last chunk commits)
   4. Sender polls the job status and the job's error list
   5. Payroll: POST create export for a pay period -> export id (snapshot of new and changed employee-days;
      one open export per tenant)
        -> GET pages of the export with a cursor
        -> POST acknowledgement (record count + total hours) -> export marked done
   |
   v
WFM database (tenant-scoped tables) -> forecast (volume drivers), scheduling, time and attendance
```

**Environments.** Developer machines, a shared QA environment (redeployed about 25 times a sprint, holds per-build test data, locked during deploy-and-test), a staging environment reached through a release-branch job that promotes the same image, and production (DevOps, change request). Client IT tested in a client test environment, not the internal QA. One QA test tenant, sized like the client, holds the large reference data.

**Platform facts the design relies on (public documentation).**

| Topic | Fact |
|---|---|
| ION and BODs | A BOD is an XML business message with a noun (what the data is) and a verb (what to do with it). ION also supports other object schemas such as JSON and CSV. ION is the message bus for Infor products; REST was simpler for a non-Infor client system to call. The two can sit together because ION can call REST APIs |
| ION API Gateway | ION API calls use OAuth 2.0 bearer tokens. A backend service gets credentials from an authorized app created in the gateway. Apps already signed in to Infor OS can use their Infor OS token |
| Problem details (RFC 7807) | A standard JSON error shape with the media type for problem details; fields for type, title, status, detail, instance, plus extension fields. The RFC's own example puts a list of invalid parameters in an extension field, which is the model for row-level errors |
| Idempotency header (IETF draft) | A client sends a unique key with a POST so a retry does not repeat the work. The draft says the server answers 422 if a key is reused with a different body, and 409 if the first request is still running. It was a draft in 2021 and is still a draft; the team followed its idea |
| Jenkins declarative pipeline | Post blocks (always, success, failure), stage-level input with a submitter list, a when condition that can be checked before an agent is taken, credential binding (values masked in logs), and a step that publishes test reports |
| SonarQube quality gate | A set of pass-or-fail rules (coverage, new bugs). The wait-for-gate step fails the build on a red gate and needs a SonarQube webhook back to Jenkins, otherwise it only times out |
| springdoc-openapi 1.x | The Spring Boot 2 line; builds the OpenAPI 3 spec at runtime and serves a Swagger page |
| REST Assured | Java API tests in a given-when-then style, with JSON path and JSON schema checks |

## 6. Data model

**Entities**

| Entity | Key | Main fields | Notes |
|---|---|---|---|
| Employee | tenant plus the ERP's external id | name, work email, job code, home org unit, hire date, termination date, status, hourly rate (for labor cost) | Terminated with a status and date, never deleted. No bank details or national ids are held in WFM |
| Org unit | tenant plus external id | name, type (store, department, cost center), parent, effective dates, IANA time zone | Closed with an end date; hierarchy changes use effective dates and history stays with the old parent. Parents sorted first inside a batch |
| Volume-driver row | tenant, store, driver, interval start | value (decimal), interval start in UTC, store-local work date | Driver is sales or transactions; 15-minute intervals; stored in UTC plus local work date |
| Timecard-day line | employee, work date, pay code, plus a day-level timecard id and a version | hours (decimal), change type (new, correction, void) | One line is one employee, one work date, one pay code. The timecard id names the day, not the pay code. A void row has no pay code and zero hours |
| Import job | job id | tenant, type, status, lease token, lease expiry, created time, row counts | Statuses: queued, running, completed, completed with errors, failed |
| Raw row | job id plus row number | the row as text | Saved with the job before the 202 answer |
| Row error | job id, row number, field | error code, message | Upserted so a redo does not duplicate errors or counts. Values are never stored in the message |
| Idempotency record | tenant plus key | request hash, job id, created time | Unique on tenant and key; expires after 24 hours; cleaned by a nightly job |
| Timecard export | export id | tenant, pay period end, status (open, acknowledged), record count, total hours | One open export per tenant |
| Pay-code mapping | tenant plus WFM pay code | the client's pay code | A WFM code with no mapping holds the record and lists it before the payroll cutoff |

**Example volume row (as sent, all text):** store id, driver "sales", interval start "2021-11-07T01:45:00-05:00", value "1843.50".

**Example error record:** row 2, field store id, code "unknown org unit", message that the store is not known for this tenant.

**Example export line:** timecard id for one employee and day, version 1, change type new, employee id, work date 2021-11-08, pay code "E01", hours "8.00". After a manager moves the 8 hours to sick leave, version 2 carries pay code "S01" with 8.00 hours and change type correction. If the whole day is removed, version 2 is one row with change type void, no pay code and 0.00 hours.

**Rules for the data**

- Dates are ISO 8601 with an offset. Hours and money are decimals (an exact decimal type in Java, decimal columns in the database), never floats, because a double cannot hold most decimal fractions exactly (7.1 hours could become 7.0999999).
- Enums such as the driver type are strings.
- Time: each store has an IANA time zone. Intervals are stored in UTC plus the local work date. Timecards are grouped by the store-local work date, because that is how payroll and labor law see a day.
- Retention: idempotency keys 24 hours; test data older than 2 days is deleted nightly; no other retention was recorded.

## 7. Interfaces

**The 12 external endpoints (5 resources).** Count: employees 3 + org units 2 + volume drivers 2 + timecards 3 + import jobs 2 = 12.

| # | Resource | Call | What it does | Responses |
|---|---|---|---|---|
| 1 | Employees | PUT one employee by the ERP's external id | Create or update one employee | 201 created, 200 updated |
| 2 | Employees | POST batch | Async batch upsert, up to 10,000 rows | 202 with a job id |
| 3 | Employees | GET one employee by external id | Read the employee as WFM sees it | 200, 404 |
| 4 | Org units | POST batch | Async batch upsert of stores, departments, cost centers | 202 with a job id |
| 5 | Org units | GET one org unit by external id | Read it with its parent | 200, 404 |
| 6 | Volume drivers | POST batch | Async import of sales or transactions per 15-minute interval | 202 with a job id |
| 7 | Volume drivers | GET query by store, driver and date range | Maximum 31 days, paged | 200 |
| 8 | Timecards | POST create export (body: pay period end) | Snapshot of approved lines, work date up to the period end, on days new or changed since the last acknowledged export. The same period again returns the same open export. One open export per tenant | 201 with export id, 200 (existing), 409 |
| 9 | Timecards | GET one page of an export, with cursor and limit | Reads change nothing | 200, 404 |
| 10 | Timecards | POST acknowledgement of an export | Payroll confirms record count and total hours | 200, 409, 422 |
| 11 | Import jobs | GET one job | Status and counts of one batch | 200, 404 |
| 12 | Import jobs | GET the errors of one job, paged | Row-level errors | 200, 404 |

A job list endpoint was cut to a later release. Clients kept their own job ids, so they could live without it. The 12 are the external API only; the payroll-sync flow of the outbox project writes premium-pay lines through an internal WFM interface, not through these.

**Design rules**

- Resources are plural nouns. "Export" and "acknowledgement" are resources the client creates with POST, not verbs in a path.
- No GET creates anything. A GET is a safe method: caches, proxies or a monitoring probe may call it. So the export is created with POST, and GET only reads its pages.
- Single employee writes use PUT by external id, because the ERP knows its own id, not WFM's. PUT is idempotent. PUT means full replacement, so the contract says the ERP always sends the full record; a partial send would blank fields. PATCH with JSON Merge Patch was the alternative and nobody needed it.
- Org units have no single-record write. Closing one store is a one-row batch, because org-unit changes are rare and come in the daily feed.
- Batch writes use POST on a batch path, because a batch is a new job, not a resource the client names.
- The version is in the path (v1). That is simple to route at the gateway and easy for client IT to see. A breaking change would go to v2, with v1 kept for a deprecation period. Adding optional fields is allowed; renaming, removing or changing the meaning of a field needs v2. Clients were told to ignore unknown fields.
- No delete endpoints. Employees are terminated with a status and date, and org units are closed with an end date, because payroll and history still need them.
- Dates are ISO 8601 with an offset; hours are decimal text.

**Status codes used**

| Code | When |
|---|---|
| 200 | A read or an update; a repeated export POST; a repeated acknowledgement with the same counts |
| 201 | Something new was created (a new employee; a new export) |
| 202 | A batch was accepted for later processing, with a Location header pointing at the job |
| 400 | Whole request is wrong: bad JSON, more than 10,000 rows, missing idempotency key, failed validation of a single PUT |
| 401 | No valid token |
| 403 | Missing scope |
| 404 | Not found, including another tenant's ids (so the response does not confirm that the id exists) |
| 409 | An export already acknowledged with different counts; a new export while one is still open; a new export for a period already acknowledged |
| 413 | Body too large (gateway and a request-size filter in the service) |
| 422 | Idempotency key reused with a different body; acknowledgement whose counts do not match the export |
| 429 | Came from the gateway's rate limit |

207 Multi-Status was not used: it fits a synchronous answer with many results, but batches were async, so row results were not known at response time.

**A batch request.** A POST of a JSON body with a list of rows, an Authorization bearer token, an idempotency header and optionally a batch-group id that links the calls of one logical file. Response: 202 with a job id, status queued and the row count.

**Error format.** Every error is problem-details JSON (the problem media type) with type, title, status, detail, instance and, for validation, a list of invalid parameters (name and reason). Field values are never echoed back, to keep personal data out of logs and proxies. One error handler covers invalid bodies, constraint violations (for example the size check on the header, which Spring would otherwise turn into a 500), a missing required header and unreadable JSON; all come out as 400 problem details. Clients could write one error handler for every endpoint.

**Response fields.**

| Response | Fields |
|---|---|
| Batch accepted (202) | Job id, status queued, row count; Location header for the job |
| Job status | Job id, status, row count |
| Job errors (paged) | Page, size, total errors, and a list of items each with row number, field, error code and message |
| Export created | Export id, record count |
| Timecard page | Rows and a next cursor (absent on the last page) |
| Acknowledgement | The export with its status, after the counts match |

**Pagination.** Small lists (row errors) use page and size. Timecards use a cursor that encodes the export id and the last key ("continue after this key, in this export"). Offset paging gets slower on deep pages because the database walks past all earlier rows (a 500,000 offset still walks 500,000 rows) and can skip or repeat rows when data changes. About 700 pages of 1,000 rows form one full export.

**Authentication and authorization.** OAuth 2.0 bearer tokens through the company gateway; the service acts as a Spring Security resource server and checks the JWT (signature, issuer, expiry). One scope (or gateway role) per resource and verb, in one pattern: for example employees write, volume drivers write, timecards read. The payroll client can read timecards but cannot write employees. In Spring each endpoint has an authority check. A scope can be an OAuth scope or a gateway role, because ION API authorized apps usually grant access per app and role.

**Documentation.** springdoc-openapi builds the OpenAPI 3 spec from controllers and annotations at runtime. The architect and tech lead met client IT and wrote the contract as an OpenAPI draft; the spec lived in the repository and changes went through review with the architect. The spec was also the contract checked in review.

## 8. Configuration, flags and environments

| Item | Detail |
|---|---|
| Per-environment config | Database, token issuer and gateway URL come from environment variables and the config store |
| Batch cap | 10,000 rows per call (about 1 MB) |
| Failure cap for a job | More than 20% bad rows ends the job as failed |
| Write chunk | 1,000 rows per transaction |
| Lease | 10 minutes, renewed at the start of every chunk |
| Idempotency key lifetime | 24 hours |
| Date range limit | Volume-driver query: maximum 31 days |
| Actuator | Health and info endpoints exposed (Spring Boot 2.5 no longer exposes info over HTTP by default; with Spring Security it needs an explicit permit) |
| Build profile | A CI profile in Maven holds the coverage rule (JaCoCo check); a separate API-test profile enables the API-test run |
| Test tags | Merge tag (runs on every merge), nightly tag (adds large imports), quarantine tag (excluded from runs) |
| Logging | JSON logs with a request id, so a client's job id can be traced from the gateway to the worker |
| Rate limits | At the gateway per client; the service also caps batch size and request size |

## 9. End-to-end flows

The flows describe the service design as built and tested in the team's own test environments. Section 22 lists which rules the sources do not say were enforced as designed.

### 9.1 Flow A: single employee write

Trigger: the ERP changes one employee.

1. Client: sends a PUT for the employee's external id with the full record and a bearer token. Output: the request.
2. Gateway: checks the token, checks the tenant in the URL against the token, applies the body size cap and rate limit, routes. A mismatch is rejected here.
3. Controller: checks the authority for the employees-write scope and takes the tenant from the token claim only, never from the path or body. Output: a tenant context.
4. Controller: runs Bean Validation on every field of the record at once. If any field fails, a 400 problem-details response lists each invalid parameter and reason (for example a hire date in the future, a blank home org unit).
5. Service: upserts the employee in one transaction, scoped by tenant. Output: 201 if new, 200 if updated.

Sending the same PUT twice gives the same result, so a retry needs no key. Sequence:

```
Client -> Gateway -> Controller -> Service -> Database
  PUT      token/tenant   scope, tenant,   upsert in one    201 / 200
           check          validation       transaction
```

### 9.2 Flow B: batch import (volume drivers as the example)

Trigger: the ERP or point-of-sale system has a day or week of intervals to send. A week of volume drivers for about 1,100 stores is about 1.5 million rows; a day is 211,200 rows, so about 22 calls of up to 10,000 rows (about 1 MB each).

1. Client: splits the file into calls of up to 10,000 rows; each call gets its own idempotency key; an optional batch-group id links the calls of one file. Output: a POST with a rows list.
2. Gateway: token and tenant check; rejects an oversized body with 413.
3. Request-size filter in the service: rejects a large content length itself, and counts bytes when there is none (chunked transfer), because Spring Boot 2.5 has no JSON body limit of its own. Result: 413.
4. Controller: checks the authority, takes the tenant from the token, validates the envelope only: a valid JSON body, the rows list present with 1 to 10,000 rows, the idempotency key present (8 to 64 characters). The rows themselves are not validated here and their fields arrive as strings. Failure: the whole request gets a 400 at once.
5. Job service: looks up the idempotency record for (tenant, key) in one transaction.
   - Found with the same request hash: returns the same job id, even if the job is still queued or running (nothing runs twice).
   - Found with a different hash: 422, because that is a client bug.
   - Not found: inserts the job, the raw rows and the key together. If two requests race, the unique index lets one win and the loser reads the winner's job id. The draft allows 409 for an in-flight first request; returning the same job was simpler for an async API.
6. Controller: answers 202 Accepted with a Location header for the job and a body of job id, status queued, row count.
7. Worker: processes the job (flow C).
8. Client: polls the job status and, if there were errors, reads the error list page by page.

Which step decides what: the whole-request checks (structure, size, missing key) at steps 2 to 4 decide a 4xx; row business rules in the worker decide row errors, and the job stays 202. The split is stated once:

| Check | Where | Result |
|---|---|---|
| Structure: valid JSON, rows is a list, 1 to 10,000 rows, key present | Controller (Bean Validation on the envelope) | Whole request 400 |
| Body too large in bytes | Gateway and the request-size filter | 413 |
| Business rules: a null row, unknown store, bad date or number, interval not on a 15-minute boundary, offset not valid for that store, negative value | Worker, pass 1 | Row error in the job |

Why rows are not validated in the controller: with typed fields and validation on each row, one blank store id would raise a method-argument-not-valid exception and one bad date an unreadable-message exception; either would turn the whole 10,000-row batch into a 400. With string fields, a bad value becomes a row error.

Failure paths: the client retries the same call with the same key; a failed call 37 of 150 is resent alone with the same key. If a client sends one huge file, the gateway answers 413; for truly large files the right design is an upload to object storage plus a streaming worker, out of scope.

```
Client        Gateway      Controller     Job service           Database      Worker
  | POST rows --> | token,tenant |              |                   |             |
  |               |-- size ok -->| envelope ok  |                   |             |
  |               |              |-- submit --->| find (tenant,key) |             |
  |               |              |              |-- insert job,rows,key (1 txn) ->|
  |<---- 202 + Location + job id ----------------|                   |             |
  |                                                                 |<- claim ----|
  | GET job / GET errors ... (polling)                              |             |
```

### 9.3 Flow C: the import worker (claim, two passes, crash recovery)

Trigger: a queued job exists.

1. Worker: claims the oldest queued job whose tenant and type has none running. The claim is one update statement that sets status running, a new lease token (a new UUID for every claim) and a lease expiry 10 minutes ahead, choosing the oldest queued job by created time with a not-exists check for a running job of the same tenant and type. One row updated means this worker owns the job. Zero rows, or a unique-index error, means another worker won the race and this one tries again. A partial unique index on (tenant, type) where status is running makes the race safe in the database (in Oracle a unique function-based index on a case expression gives the same effect; the syntax shown is PostgreSQL). Only one job per tenant and resource type runs at a time, so an older employee batch cannot finish after a newer one and overwrite it. Volume drivers are keyed per interval, so the same rule keeps a resent day in order. Employees reference org units, so the client sends org units first; an unknown org unit is a row error, not a crash.
2. Pass 1, the check pass: the raw rows are already saved. The worker parses, validates and maps every row, writing nothing to the business tables. Row checks, one result per row: an empty (null) row is an error; the store must exist for the tenant; the interval start must parse as a date-time with an offset (a time with no offset is rejected as a bad date-time because it is ambiguous on the fall-back night); the minute must be on a 15-minute boundary with zero seconds; the offset must be valid for that store's time zone at that moment; the value must be a non-negative decimal. A row can have several errors. Row errors go to the error table keyed by (job, row number, field). Org-unit batches are sorted parents first, so a department can point to a store in the same batch.
3. Decision: if more than 20% of rows fail, the job ends as failed, with the errors listed and nothing saved. That usually means a wrong file or a wrong mapping, not a few bad rows. This is why failed truly means nothing saved.
4. Pass 2, the write pass: good rows are upserted in JDBC batches of 1,000 rows, one transaction per chunk. Each volume row is stored with the tenant, the org-unit key, the driver, the UTC interval start, the local work date and the value. The upsert is a MERGE (Oracle, SQL Server) or INSERT with ON CONFLICT (PostgreSQL).
5. Each chunk transaction first renews the lease with an update that matches the job id, this worker's lease token and status running, setting the expiry 10 minutes ahead. This is the heartbeat and also the fence: if the update touches zero rows, another worker has taken over, so the chunk is rolled back (none of its upserts commit) and the old worker stops. The token is new for each claim, not the pod name, so a restarted pod with the same name cannot pass the check.
6. After the last chunk commits, the status becomes completed (no errors) or completed with errors (bad rows listed).

Failure paths:

- The pod dies after 6 of 10 chunks: the job stays running, so the client does not see a half-done batch as done. The lease runs out; another worker takes the job (an update that matches status running and an expired lease, leaving it running so the unique index is untouched) and redoes the write pass. Upserts make redoing the first 6 chunks safe. Error rows use an upsert on (job, row number, field), so a redo does not duplicate errors or counts.
- A slow job running longer than 10 minutes keeps its lease through the per-chunk renewal.
- The job and its raw rows are saved before the 202 answer, so a pod restart does not lose it.
- The whole batch cannot be read (for example an unknown tenant config): the job fails with nothing saved.

What pass 1 maps and what the export maps back:

| Resource | Input field | Lookup | Output | Error when missing or wrong |
|---|---|---|---|---|
| Employees | Home org unit, by the ERP's external id | Org units of the same tenant | The internal org-unit key | Row error, "unknown org unit" |
| Org units | Parent, by external id | Org units of the same tenant; parents are sorted first in the batch | The internal parent key, with effective dates | Row error for an unknown parent |
| Volume drivers | Store, by external id; interval start with its offset | Org unit and the store's IANA time zone | Org-unit key, UTC interval start, store-local work date | Row error: unknown org unit, offset not valid for the store, interval not on a 15-minute boundary |
| Timecards (outbound, at export) | WFM pay code | Pay-code mapping table of the tenant | The client's pay code | Record held and listed before the payroll cutoff; never sent with a guess |

Job status table:

| Status | Meaning |
|---|---|
| Queued | Saved, not started |
| Running | A worker holds the lease. Shown until the last chunk commits |
| Completed | All rows saved |
| Completed with errors | Good rows saved; bad rows listed |
| Failed | Nothing saved: pass 1 found too many bad rows, or the whole batch could not be read |

```
Worker             Database
  | claim oldest queued (unique running index) ->|
  |<-- 1 row: owns job, lease token -------------|
  | pass 1: parse/validate/map every row; row errors saved
  | too many errors? -> status failed, stop
  | for each 1,000-row chunk:
  |    renew lease where token matches  (0 rows -> roll back, stop)
  |    upsert chunk -> commit
  | status completed / completed with errors
```

### 9.4 Flow D: timecard export to payroll

Trigger: payroll (on the Monday after a pay period ends) needs approved hours. Example: pay period ending 2021-11-13.

1. Payroll: POSTs create export with the pay period end. Export service: takes a snapshot of approved lines with work date up to the period end, on employee-days that are new or changed since the last acknowledged export. Output: 201 with an export id and the record count (for example 699,812). The same period again returns the same open export (200). A different period while an export is open gets 409 naming the open export, so two deltas never hold the same days. A period already acknowledged also gets 409; later changes go into the next period's export.
2. Payroll: GETs pages (limit 1,000) with a cursor; each page returns rows plus a next cursor that encodes the export id and the last key. About 700 pages for about 700,000 rows. Reads change nothing, so if the payroll job dies at page 400 it restarts from its last cursor.
3. Payroll: POSTs the acknowledgement with the record count and total hours it read. Export service: if the counts match the export, marks it acknowledged (200); a repeat with the same counts is 200 again; counts that differ from the export give 422 and nothing is marked, so payroll re-reads; an export already acknowledged with different counts gives 409. Void rows count in the record count, with 0 hours.
4. No acknowledgement before the cutoff: an alert goes to the support team.

```
Payroll                                   Export service
  | POST create export {period end} ------->| snapshot -> 201 {export id, record count}
  | GET page 1 ------------------------------>| rows + next cursor
  | GET page 2 (cursor) ... until no cursor --|
  | POST acknowledgement {count, hours} ---->| match -> 200 acknowledged
  |                                          | mismatch -> 422 (re-read)
```

Rules and reasons:

- Snapshot: managers can approve timecards while payroll reads. Without a snapshot page 300 could shift and a row be skipped or read twice. Anything approved or changed after the snapshot waits for the next export; the exported snapshot is not changed in place.
- Cursor (keyset) pagination over a snapshot is fast and stable; offset paging is neither.
- Check numbers: record count plus total hours can be computed by payroll from what it read, with no shared hashing rule. A SHA-256 over the rows was the first idea, but both sides would need the exact same input format.
- Repeat answers: the same create-export request again returns 200 with the same export, because a repeat is a safe retry. A repeated acknowledgement with different counts gets 409, because payroll read something different from what it confirmed before, and that must not be hidden by a quiet 200.
- Check-number example: an export of 699,812 records with total hours 4,861,233.25 is acknowledged with the same two values. Total hours is the sum of hours over all rows in the export; void rows add zero hours but count as records.
- Corrections (flow E). One row is one line; the day-level timecard id names the employee's work day.
- Premium pay (from 2022): premium-pay lines created by the compliance flow of the outbox project are system-approved, carry the shift's work date, and are added to the WFM timecard through an internal interface. Payroll reads them in the export as their own pay code. A premium line added after its period was exported goes out in the next export as a new row, as a new version of its day; the exported period is not changed. Each client's mapping table needs a row for the premium pay code.

### 9.5 Flow E: a correction after export

Trigger: a manager changes a timecard day after payroll read it.

1. WFM: the day is new or changed since the last acknowledged export, so it enters the next export (flow D step 1).
2. Export service: sends the whole day again with all its current lines, the same timecard id, a higher version and change type correction. Example: 8 regular hours moved to sick leave goes out as version 2 with one sick-pay line of 8 hours.
3. Payroll: replaces every line of the old version with the new set and pays the difference. 8 regular becomes 6 regular plus 2 overtime works, and so does moving all 8 hours to a sick code, because the regular line is simply not in version 2.
4. If the whole day is removed: version 2 is a void row (no pay code, 0.00 hours), and payroll reverses the day.

Payroll never has to guess and does not double-pay. The other common option, a reversal line plus a new line, depends on the client's payroll rule. The client's own rule decides how payroll pays the difference. Late corrections that arrive during an export wait for the next one.

```
Manager      WFM            Export 1           Export 2          Payroll
  | change day |               |                  |                |
  |----------->| day is changed since last acknowledged export
  |            |               |                  |-- POST create export (next period)
  |            |-- whole day again: same id, version 2, correction (or void) -->|
  |            |               |                  |<-- payroll replaces all lines of version 1 and pays the difference
```

### 9.6 Flow F: mapping and time handling during import and export

| Problem | Handling |
|---|---|
| Pay codes differ (ERP "E01 Regular", WFM "REG") | Per-tenant mapping table; timecards go out with the client's code; a WFM pay code with no mapping holds that record and lists it before the payroll cutoff, never sent with a guess; an unknown code on import is a clear row error, not a silent default |
| Org ids differ | WFM keeps the ERP's external id next to its own key; APIs use only the external id |
| Hierarchy changes (a store moves district) | Upsert with an effective date; history stays with the old parent |
| Time zones | Each store has an IANA zone (for example Chicago); intervals in UTC plus the store-local work date; timecards grouped by local work date |
| Daylight saving | A fall-back day has 25 hours so 100 intervals; a spring-forward day has 23 hours so 92. Validation checks that the offset is valid for that store and moment. Each row carries its own offset, so 1:30 at minus five and 1:30 at minus six are two different rows and the repeated hour does not collide. |
| Week of the fall time change (pay period ending 2021-11-13) | That week had 676 intervals, not 672. A 10 p.m. to 6 a.m. shift that night counts as 9 paid hours. Arizona stores do not change clocks and stay at 672 |
| Overnight shifts | A shift is counted on the work date it starts on |

### 9.7 Flow G: the merge pipeline (build, test, quality gate, image, deploy to QA, API regression)

Trigger: a merge to the main development branch. Pull-request builds run only the first stage. A multibranch pipeline makes a job for each branch and pull request that has a pipeline file, so feature branches and pull requests get builds without anyone creating jobs by hand.

Pipeline options: no default agent (each stage names its agent, and each stage-level agent gets a fresh checkout with no build output folder); an outer timeout of 120 minutes (includes any wait for the QA lock); the last 30 builds are kept; concurrent builds of the same branch are disabled; a nightly cron trigger only on the main development branch.

1. Stage 1, build, unit test and quality gate (one Maven agent with JDK 11, 15-minute timeout). Steps: derive the 12-character commit id and the image name; run a Maven clean verify with the CI profile on the service module only (about 450 unit tests plus the JaCoCo check); on the main development branch only, run the Sonar analysis inside the Sonar environment wrapper (it supplies the server address and token) and wait up to 5 minutes for the quality gate (abort on red); stash the service jar and the image recipe. Reports from the unit tests and JaCoCo are published even on failure. Build and Sonar run on one agent so Sonar sees the compiled classes and the coverage report.
2. Stage 2, image (docker agent, main development branch only, 10-minute timeout). The stage condition is checked before an agent is taken, so a pull-request build does not grab a Docker agent and a checkout only to skip the stage. Steps: unstash the jar that passed the unit tests; log in to the registry with a credential bound only for this block (the secret is piped on standard input, never put on the command line); if an image for this commit already exists in the registry, reuse it (so the nightly run on an unchanged commit does not rebuild or re-push); else build and push. The image tag is the commit id (branch names like release/1.4 are not valid Docker tags, and a build number cannot be found from a release commit). The release job promotes the image for its release commit.
3. Stage 3, deploy to QA and API regression (Maven agent, main development branch only). The stage takes a lock on the QA environment, which also guards QA from other jobs such as a hotfix-branch build or a QA data reload. Inside the lock: the deploy script runs with a deploy token (5-minute timeout); a version-wait script polls until health is up and the info endpoint's commit id equals this build's 12-character commit id (300 seconds); then the API tests run (15-minute timeout on merge, 60 at night) with the test groups set by the build cause.
4. Reports: the API-test reports are published with allow-empty so that a failed deploy, which produces no reports, does not add a second error and hide the real one.
5. On failure: an email goes to the culprits and developers.

What fails a build: a compile error, any failing unit or API test, the JaCoCo check goal (line coverage on the service packages; the threshold is set in the CI profile, not in the pipeline file), a red Sonar quality gate, a failed deploy or version check, or a stage timeout.

The version check exists because during a rolling deploy an old pod can still answer "up". The commit id comes from a build-time file written by the git-commit-id Maven plugin and shown by the info endpoint; Spring Boot shows a short id (7 characters) by default, so the plugin's abbreviation length is 12 on both sides, the same as the image tag. The build-info goal would only add the version and build time.

Module layout: the root build file has two modules. The service module builds the Spring Boot jar and runs the unit tests with Surefire. The API-test module holds the REST Assured tests with Failsafe bound only in its API-test profile. Stage 1 builds only the service module (with its dependencies), so it never runs the API tests; the API tests run only after the QA deploy, and need only the API-test source, which the stage's own checkout gives them.

```
Merge -> Stage 1: compile + ~450 unit tests + coverage -> Sonar upload + gate (main dev branch only)
      -> stash jar
      -> Stage 2: unstash, reuse or build+push image tagged by commit id
      -> Stage 3: lock QA -> deploy -> wait until info shows this commit -> ~180 API tests -> reports
      -> failure: email to culprits and developers
```

Time per merge run (adds up to about 15 minutes):

| Step | Minutes |
|---|---|
| Checkout and compile | 1 |
| About 450 unit tests plus JaCoCo | 3 |
| Sonar upload (about 1) plus quality-gate wait (about 1) | 2 |
| Stash, Docker build and push | 1.5 |
| Deploy to QA plus wait for the new version | 2.5 |
| About 180 REST Assured tests | 4 |
| Reports and notification | 1 |
| Total | 15 |

About 180 tests in 4 minutes is about 1.3 seconds each on average (240 s / 180). About 40 import tests wait for the worker and take about 3 seconds each (about 120 s); the other about 140 are simple calls at under a second each (about 120 s). Tests run one at a time.

### 9.8 Flow H: "every merge" with folded builds

With concurrent builds disabled, Jenkins keeps one running build and one queued build per branch. If three merges land in 10 minutes, there are two runs: one already running and one queued that folds the waiting merges and tests the newest commit, which holds all of them. So every merge is covered by a run, but not every merge gets its own run. "Every merge" means merges to the main development branch, not every commit and not a deploy to production. Pull requests run a smaller check: compile and unit tests.

```
Merges M1 M2 M3 within 10 minutes (concurrent builds disabled)
  M1 -> build 1 runs
  M2, M3 -> one queued build 2 (tests the newest commit, which holds M1, M2 and M3)
  result: two runs cover three merges
```

### 9.9 Flow I: the nightly run

Trigger: a cron at about 02:00 on the main development branch. The build finds out that the timer started it from its build cause (a plain Java substring is used for the commit id because some Groovy extension methods need script approval in the sandbox) and adds the nightly tag to the test groups, so the run includes large imports (a full-week volume file for the test tenant) and slower edge cases, with a 60-minute test timeout instead of 15. The Image stage reuses the existing image when nothing merged that day, so one commit has one image digest and a registry with immutable tags does not reject the push. A quarantined test is excluded even if it still has the merge tag. Worst-case stage caps for a nightly run: 15 + 10 + 5 + 5 + 60 = 95 minutes, plus any wait for the QA lock, under the 120-minute outer limit. A 30-minute lock wait can push a nightly run over the limit and fail it with a timeout; the failure notice goes out and the next run tests the newest commit anyway. The merge run's caps are 15 + 10 + 5 + 5 + 15 = 50 minutes while its normal time is about 15.

```
cron about 02:00 -> build cause = timer -> test groups = merge + nightly (quarantine excluded)
  -> image stage reuses the image of an unchanged commit -> deploy to QA -> API tests (60-minute cap)
```

### 9.10 Flow J: promotion to staging and production

A separate job on release branches promotes the same image that passed QA; it does not rebuild. A Jenkins stage-level input step can pause such a job and allow only a named submitter group. Production: DevOps deploys the same image after a change request. The change request links the Jenkins run, the test report and the quality-gate result; before the pipeline, someone attached the Postman results by hand. Rebuilding for production would ship something that was not tested, so one image tagged once moves through QA, staging and production.

```
Release-branch job -> promote the image that passed QA (no rebuild) -> staging
Production: DevOps change request (links run, test report, gate result) -> same image
```

## 10. Reliability and error handling

| Concern | Mechanism |
|---|---|
| Retried single writes | PUT by external id is idempotent: the same call twice gives the same result |
| Retried batch posts | Idempotency key stored with a hash of the body and the job id in the same transaction as the job; the same key and body return the same job; a different body gives 422; upserts make any redo safe |
| Partial failure of a batch | Good rows saved, bad rows listed. A failure cap (more than 20% bad) stops the job and saves nothing |
| Worker crash | Job stays running; lease expires; another worker takes over and redoes the write pass |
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
| Failure modes the design avoids | See the table after this one |
| Flaky tests | A test that fails twice in a week with no code cause goes to quarantine with a ticket for the same sprint. No automatic retries, because retries hide real timing bugs, and timing bugs are exactly what async jobs have |

**Failure modes the design avoids.**

| Failure mode | Cause it avoids | Design response |
|---|---|---|
| Build output lost between pipeline stages | Each stage-level agent starts with a clean checkout, and the root build had no service module | Two modules (service and API tests); build and Sonar on one agent; stash and unstash the jar, so the image holds the jar the unit tests ran on |
| API tests run before anything is deployed | Failsafe bound in the same build as the unit tests | Failsafe bound only in the API-test profile, run only by the deploy stage |
| Tests run against an old pod | Health stays up on the old pod during a rolling deploy | Git-commit-id plugin, 12-character id on both sides, version-wait script; tests start only when the info endpoint shows this commit |
| One bad row fails a 10,000-row batch | Validation of each typed row in the controller | Envelope-only validation, row fields as strings, row checks in the worker |
| Half the rows saved after a failed job | Validate-and-write chunk by chunk | Two passes: check, then write; failed means nothing saved |
| A GET creates an export | Export created on the first read | POST creates the export; GET only reads |
| A correction cannot move hours to another pay code | Line-level version | Day-level id with version, correction and void change types |
| An older batch overwrites a newer one | One job per key held by convention only | Oldest-first claim plus a partial unique index on running jobs |
| A restarted pod passes the lease check | Lease identified by pod name | New lease token for every claim; renewal with the token fences a stale worker |
| A pull-request build wastes a Docker agent | Condition checked after the agent is taken | Condition checked before the agent |
| The nightly run re-pushes an image for an unchanged commit | Image built every run | Check the registry first and reuse |

## 11. Security and access control

- Tokens: clients get an OAuth 2.0 token through the gateway; the service checks the JWT as a Spring Security resource server.
- One scope (or role) per resource and verb; the payroll client can read timecards and cannot write employees.
- Tenant: checked at the gateway (the tenant is in the URL path of the ION API Gateway and is checked against the token; a mismatch is rejected there). Inside the service the tenant is taken only from the token claim, never from the path or the body, and every query has a tenant filter. A security test calls with tenant A's token and asks for tenant B's job id; it must get 404, not 403, so it does not confirm that the id exists.
- Personal data: employee rows hold names, work email, job code, hire and termination dates, and hourly rate for labor cost. No bank details or national ids are held in WFM. Logs hold only external ids, job ids and counts. Validation errors name the field, never the value. Request bodies are not logged.
- Transport: HTTPS only at the gateway and inside.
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
| Write method | JDBC batches of 1,000 rows, one transaction per chunk. JPA save-all does dirty checks, events and sometimes a select before each insert, which is slower and heavier for hundreds of thousands of simple rows. JPA was still used for small rich objects. A rate in rows per second was not measured; the daily volume file ran in minutes, not hours (design intent) |
| Indexes | Unique on tenant plus external id for employees and org units; tenant plus store plus driver plus interval start for volume drivers; tenant plus pay period plus status plus the cursor key for timecards; each matched a real query |
| Cursor versus offset | Offset 500,000 walks 500,000 rows; a cursor jumps by index. A measurement of deep pages showed offset paging slowing down, so cursors were chosen for timecards and page numbers for small lists |
| Scaling | The API layer is stateless, so more pods means more throughput. Workers share a job table with leases, so more pods means more workers. The database was the real limit, so batches were sized to be gentle on it |
| Merge pipeline | About 15 minutes per run; about 25 merges a sprint: 25 x 15 min = 375 min, about 6.25 machine-hours a sprint; about 14 nightly runs a sprint (14 days) plus short pull-request builds. Cheap next to 8 person-hours saved. A merge sometimes waited a few minutes for the run before it; developers kept working while it ran |
| Cost | No dollar savings were claimed or measured |

Speed of the merge suite was kept by: small data per test, polling with a time limit instead of sleeps, large imports and slow edge cases only nightly, and watching the slowest tests in the report. Ideas for faster runs: cache Maven dependencies on the agents, run Sonar and the image build in parallel (not done: the API tests need the deploy, and the deploy needs the image, so the long path is a chain), split API tests across threads by resource.

## 13. Testing and quality

**Pyramid.** About 450 unit tests (JUnit 5 and Mockito) covering rules: validation, mapping, time zones, idempotency logic. Spring slice tests for controllers and repositories. About 180 REST Assured API tests against a real QA deploy, covering the real wiring: security, serialization, the database, the async worker and the error format. A small amount of manual exploratory testing on new endpoints at the top. Same rule, different layer, different bugs.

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
- Flaky tests: the quarantine tag excludes them; a test that fails twice in a week with no code cause is quarantined with a ticket; no automatic retries. Unique data and polling removed the usual causes. A flaky-test rate was not measured.

**Quality gates.** The coverage rule is the JaCoCo check goal in the Maven CI profile, on line coverage of the service packages; if coverage drops below the threshold, the Maven verify fails and so does the build. Sonar runs only on the main development branch for speed, and because SonarQube branch and pull-request analysis needs a paid edition (Community Edition has none). Pull-request builds still run unit tests and the coverage check, so a pull request cannot lower coverage without failing. Reasons for a failed gate and the webhook requirement: see section 5.

**Contract testing.** None with the client at first; the OpenAPI spec was the contract and client IT tested in a client test environment. Consumer contract tests were named as the first improvement.

**Defect detection.** The tests check behavior clients rely on: status codes, error formats, row errors, paging and tenant isolation. A failed merge run stops the change before QA people see it. A count of bugs caught was not recorded. "Zero defects" was never measured.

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

**Rollout.**

| Phase | Detail |
|---|---|
| Late Aug to Sep 2021 | First version built |
| Mid-Sep to late Oct 2021 | About 3 sprints released by hand (the "before" window) |
| Late Oct 2021 | Pipeline live |
| Nov to mid-Dec 2021 | 3 sprints measured with the pipeline (the "after" window); APIs and pipeline finished by December in the team's own test environments |
| Mid-Nov 2021 to early Jan 2022 | Client holiday change freeze; did not stop the pipeline because it only deployed to the team's own test environments |
| Jan 2022 | Client pilot of the APIs, after the freeze. When the client started using the APIs was the client's decision |
| Pilot cycle | The old nightly CSV path stayed available as a fallback for one pay cycle |

**Release ownership.** DevOps owned the Jenkins servers, agents, plugins and production deploys. The team owned the pipeline stages for this service up to the QA deploy and regression. Production is "not continuous deployment": it went through DevOps with a change request, company policy for a multi-tenant cloud.

**Planning.** Worked backward from the pilot date. Contract first, then employees and org units (everything else depends on them), then volume drivers, then timecards (the strictest checks). The pipeline stages grew alongside. Cut to make it: a job list endpoint and some extra query options on volume drivers. Tests and the error format were not cut.

## 15. Monitoring, alarms and operations

- Dashboards for job counts by status, error rate per tenant, the age of the oldest queued job and unacknowledged exports near the cutoff . Old queued jobs and missing acknowledgements were the two alarms that mattered.
- A short runbook for import jobs: how to read a job's errors, how to find a stuck job, how to re-run one safely. Support could answer most client questions without a developer.
- Logs in JSON with a request id; only external ids, job ids and counts are logged.
- Pipeline failure emails go to the culprits and developers; tools named for the team: a ticket tracker, a wiki, Git with pull requests, Jenkins, SonarQube.
- The test report (JUnit, JaCoCo) and the Sonar result are linked from the change request for production.

## 16. Incidents, bugs and fixes

Not applicable: no production incident, defect count or flaky-test rate was recorded for this project, and none is claimed. The pipeline deployed only to test environments, and the client pilot began after the period covered. The failure modes the design avoids are listed in section 10 as design reasons.

## 17. Metrics and results

| Number | Meaning | How measured | Period |
|---|---|---|---|
| 5 resources, 12 endpoints | Size of the external API: employees 3, org units 2, volume drivers 2, timecards 3, import jobs 2 | OpenAPI spec | At release |
| About 16 person-hours | Manual release work per two-week sprint before: build and package 2 + deploy to QA 2 + manual Postman regression 7 + fix and redeploy 2 + release notes and sign-off 2 + prod hand-off to DevOps 1 | Release-checklist time log; feature work and code review not counted on either side | 3 sprints before the pipeline |
| About 8 person-hours | After: review pipeline results 1 + exploratory tests on new endpoints 4 + release notes and sign-off 2 + prod hand-off to DevOps 1 | Same log | 3 sprints after |
| 50% | 8 / 16 = 0.50, the cut in manual release checklist work for this service (not 50% less QA work, not 50% faster releases; release frequency and lead time were not measured) | Computed | Small sample, so "about half" |
| About 450 unit and about 180 API tests | Tests run on every merge to the main development branch | Jenkins test reports | Per merge |
| About 15 minutes | Time of one merge pipeline run | Jenkins stage times | Per run |
| About 25 merges per sprint | Volume of merges | Git history | Per sprint |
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

**Scope of the numbers.** The 50% covers manual release checklist work for this one service (the 16 and 8 hours above). Not measured: release frequency, lead time, defect escapes, import speed in rows per second, dollar savings. Jenkins deployed to test environments only; production went through DevOps. The pipeline runs on every merge to the main development branch, not on every commit, and merges are folded into the next run.

**How these numbers relate.** The volume API's 1.5 million rows a week is raw input (1,100 stores, 2 drivers, 96 intervals a day, 7 days). The labor dashboard (the dashboard project) shows about 645,000 values for one district (40 stores x 8 departments x 672 intervals a week x 3 series = 645,120); that is forecast output for a smaller scope, a different stage of the same flow.

**Result for the client.** Before, the client heard about a failed file the next morning; now bad rows come back in seconds, each with a reason. About 8 hours of release work remain and are real work: reviewing pipeline results, hand-testing new endpoints, writing release notes, handing the release to DevOps. The hand-off stayed at about 1 hour and carries more information because the change request links the pipeline run, the test report and the quality-gate result.

## 18. Decisions and trade-offs

| Decision | Options | Chosen | Why | Trade-off |
|---|---|---|---|---|
| Transport | Nightly files, ION BODs, REST, streaming (Kafka) | REST with JSON (the architects' decision) | Fast feedback, row errors, easy for client IT; client systems were batch-based and not all Infor products; a stream would require the client to run a producer and track offsets | Clients must handle tokens and polling. No ION monitoring and replay for free, so the service has its own job status |
| Single writes | POST, PUT by external id | PUT by external id | Idempotent by nature; the ERP owns the id | Our internal id is hidden from clients; full record always sent |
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
| Merge suite | Everything on every merge; split | Merge suite (about 15 min) plus nightly (switch by trigger cause) | Fast enough that people keep it on; influencing concern about slowing merges went away | Some bugs found the next morning |
| Build output across agents | Rebuild per stage; stash; one agent | Two modules; build and Sonar on one agent; stash the jar for the image | Sonar sees classes; the image holds the tested jar | Stash size limits for large files |
| Sonar on pull requests | Everywhere; main development branch only | Main branch only | Speed; Community Edition had no pull-request analysis | Pull requests only get unit tests and coverage |
| QA environment | Shared freely; locked | Lock per deploy-and-test | No cross-merge confusion | Short waits; serializes merges |
| Production deploy | Jenkins; DevOps change | DevOps through a change request | Company policy for a multi-tenant cloud | Not continuous deployment |
| JPA versus JDBC for imports | JPA save-all; JDBC batches | JDBC batches for imports, JPA for small objects | Speed and memory | More hand-written SQL |
| Flaky tests | Auto-retry; quarantine | Quarantine with a ticket | Retries hide timing bugs | A test leaves the merge run until fixed |
| Rebuild for each environment | Rebuild; one image | One image tagged by commit id | The tested thing is the shipped thing | None recorded |
| Parallel stages | Parallel; chain | Chain | API tests need the deploy; the deploy needs the image. Speed came from moving slow tests to the nightly run | Longer path |

**Cross-project comparisons.** The same idea, save first, process later and make retries safe, is used in this project and in the Kafka outbox project. Inside the team's own platform both ends were owned, so events fit; for the client, REST fit. The API's idempotency key and the consumer's processed-event table both save the key in the same transaction as the work: in the API the client picks the key and a hash of the body is stored with the job (the same key and body return the same job, a different body gets 422); in the consumer the event id comes from the outbox row and a repeat is skipped. A server-side rollup endpoint to speed up the labor dashboard was not chosen in the dashboard project because the dashboard API belonged to another team and this service is for integration, not reporting.

**Working decisions.** Cursor paging was chosen for timecards over offset paging after measuring deep pages. A short runbook for import jobs lets support answer most client questions. The pipeline grew stage by stage (build, tests, image, deploy, API tests), each stage working before the next was added, starting from a small pipeline on a test repository. The concern that API tests on every merge would slow merges was answered by keeping the merge run near 15 minutes and moving slow tests to the nightly run.

## 19. Known limits and future work

1. No consumer contract tests with the client at first; add them early so changes on either side are caught before QA.
2. Clients poll job status; a webhook or event when a job finishes would remove polling. For Infor products, sending BODs through ION would make sense because they already speak it; the REST API would stay for master data.
3. API tests run in one thread; splitting by resource could cut minutes. Caching Maven dependencies and running Sonar and the image build in parallel could also shorten the run.
4. Release-effort numbers measured once, not tracked every sprint; publishing them every sprint would show the improvement over time.
5. The QA lock serializes merges; ephemeral test environments per merge would remove it.
6. No self-service view of import health for the client.
7. No file-upload path for very large files (object storage plus a streaming worker).
8. No job-list endpoint in the first release.
9. The quality-gate wait holds a build agent for up to 5 minutes; it could move to its own stage with no agent.
10. A full replacement by PUT needs the full record; PATCH with JSON Merge Patch was not built.
11. Premium-pay approval and late premium handling are open points (see section 22).

## 20. Timeline

| Date | Milestone |
|---|---|
| Jun 2021 | Engineer joins the Workforce Management team in Hyderabad |
| Late Aug 2021 | Build of the integration service begins |
| Sep 2021 | First version built |
| Mid-Sep to late Oct 2021 | About 3 sprints released by hand; the checklist log gives the "before" figure |
| Late Oct 2021 | Pipeline live |
| Nov to mid-Dec 2021 | 3 sprints measured with the pipeline; the "after" figure |
| 7 Nov 2021 | The fall time change; the pay period ending 13 Nov has 676 weekly intervals |
| Mid-Nov 2021 to early Jan 2022 | Client holiday change freeze |
| Dec 2021 | APIs and pipeline finished in the team's own test environments |
| Jan 2022 | Client pilot of the APIs; the nightly CSV path remains as a fallback for one pay cycle |
| 2022 | Premium-pay lines from the outbox and premium-pay project start to appear in the timecard export |

## 21. Lessons learned

1. Bad data is the normal case in integration. Row-level errors give the sender something they can fix. "The file failed" is not enough.
2. Make retries safe from day one. PUT by external id and an idempotency key made "just send it again" a safe answer.
3. A fast pipeline is a trusted pipeline. The merge run stayed near 15 minutes and slow tests ran at night, so people kept using it.
4. Measure the boring work. The checklist time log turned "it feels faster" into a number. A small sample (3 sprints before and 3 after) means "about half", not 50.0%.
5. Automation removed the repeated part of release work, not the judgment part (reviewing results, exploratory tests, release notes, sign-off, hand-off). That is why about 8 hours remain and not zero.
6. Writing the API tests took time, but that was feature work spent once; the manual checks were spent every sprint and repeated the same clicks. Failures are now caught at merge and their fix time sits in feature work, which neither number counts.
7. Add contract tests with the client earlier, and publish the release-effort numbers every sprint.
8. The hardest requirement was row-level errors (row, field, an actionable reason); it shaped the whole async job design. The hardest technical problem was mapping: the ERP and WFM use different codes for pay types and departments, and timecards depend on the store's local date, so a mapping table per client and an unknown code becoming a row error, never a silent default.

## 22. Where sources give different figures

| Item | Figure used | Other figure | Note |
|---|---|---|---|
| Test run time | About 15 minutes per merge run (the normal run) | 50 minutes (sum of stage timeouts on a merge) and 95 minutes (nightly stage caps) | The timeouts are caps, not typical times |
| Dashboard values for one district | About 645,000 (40 x 8 x 672 x 3 = 645,120) | About 650,000 | The rounded figure used for the dashboard bullet |
| Project window | Late Aug to Dec 2021 | The client pilot began in Jan 2022 | The project is the build and pipeline; the pilot comes after |
| Manual regression share | 7 of 16 hours, about 44% | "Close to half" | Same figure, rounded wording |
| Timecard-day rows | About 700,000 per pay period | Fewer in practice | 50,000 x 14 is an upper bound |

**Not recorded in any source.**

- Client and vendors: the client's name; the ERP and payroll vendors; the exact store count.
- Platform: the real database; rate-limit values; where the JWT is checked (gateway, service or both); whether the scopes were OAuth scopes or gateway roles; whether the connection was HTTPS only inside the platform.
- Design rules, whether enforced as designed: one running job per tenant and type held by a unique index in the database; one open export per tenant; void rows in the export; whether payroll acknowledged exports or only read them; whether the export was created by the POST or by a first read.
- Settings used in the design: lease 10 minutes, failure cap 20%, key lifetime 24 hours. The values the client's systems actually ran with are not recorded.
- Pipeline: the JaCoCo threshold; the SonarQube edition; the deploy script type; the failure-notice channel; the staging approval step and who deployed to staging; who owned the release checklist; the issue tracker and wiki tools; the source of the merges-per-sprint figure; how the 450 unit tests split between plain unit and Spring slice tests.
- Operations: the monitoring tool; alarm thresholds (how old a queued job triggers an alarm, how close to the cutoff counts as near); whether client IT tested in a client test environment or in staging.
- Client rules: the payroll cutoff; the overnight-shift rule; the correction rule; premium-pay approval and late premium handling; how the forecast treated the repeated hour on the fall time change.
- Dates: the exact pilot date and the length of the fallback; the order of the dashboard project relative to this one.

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
