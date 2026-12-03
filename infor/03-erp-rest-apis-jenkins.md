# Interview Prep: ERP and Payroll REST APIs + Jenkins CI/CD (Infor, late Aug–Dec 2021)

Resume bullet under review:

> Developed RESTful APIs for ERP system integration with Spring Boot, deployed via Jenkins CI/CD -- reducing manual release effort by 50% per sprint with automated regression on every merge.

Speaker: Dharani Chinta, Associate Software Engineer, Infor (India) Pvt. Ltd, Hyderabad (Jun 2021 – May 2022). Team: Infor Workforce Management (WFM).

Read `00-overview.md` first. Names marked *(made up)* are examples. Numbers come from the numbers model (overview, section 5: N0 and N15–N19). Items marked **[CONFIRM]** need your real answer (section 8).

---

## SAFE MODE: say this part in the interview

Numbers match `00-overview.md` section 0.3. Rules are in overview section 0.1.
Everything below this section is background. Don't quote its numbers or stories until you confirm them.

### Bullet (weight: Medium, from overview 0.2; mention as a follow-on story)

*Developed Spring Boot REST APIs linking Infor WFM to client ERP and payroll systems, and automated 180 API regression tests on every merge in Jenkins, halving manual release effort per sprint.*

Numbers you may say (nothing else):

- 5 resources: employees, org units, volume drivers, timecards and import jobs. If pushed: 12 endpoints.
- About 180 API tests on every merge, about 15 minutes per run.
- About 16 person-hours of manual release work per sprint, down to about 8.
- Measured over 3 sprints before and 3 after.

### Safe 60-second version

"At Infor, I worked on Workforce Management. That product forecasts store traffic, builds staff schedules, and sends worked hours to payroll. It needs data from the client's ERP and HR systems. And payroll needs our approved hours back.

Before, this moved through nightly files with custom scripts. If a file failed, we found out the next morning.

The team built a new integration service with REST APIs. My tech lead and an architect designed the contract and the background jobs. I wrote the code for five resources: employees, org units, volume drivers (sales and transactions), timecards and import jobs. Big uploads run in the background. The sender gets errors row by row.

I also wrote the Jenkins stages. On every merge, Jenkins builds the code and runs the unit tests. Then it deploys to QA and runs about 180 API tests. That takes about 15 minutes.

Manual release work per sprint dropped by about half. It went from about 16 person-hours to about 8. We logged it for 3 sprints before and 3 after."

### Safe STAR speech (about 4 minutes)

**Situation.** "I joined Infor in 2021 as an associate engineer, on Workforce Management, or WFM. WFM forecasts how busy each store will be. It builds schedules from that forecast. And it sends approved hours to payroll.

To do that, WFM needs data from the client's other systems. Employees and stores come from the ERP and HR systems. Volume drivers, like sales and transactions, come from the ERP or the point-of-sale system. And payroll needs our approved timecards.

For a large US retail client, this moved through nightly files. Each file had its own script. If a file failed, we found out the next morning. Someone fixed it and reran it by hand. And the sender did not learn which rows were wrong.

The new service had a second problem. Its first versions were released by hand, for about three sprints. Each sprint, someone built and deployed it by hand. Then they ran a long list of API checks by hand. It took about 16 person-hours every sprint."

**Task.** "The team wanted REST APIs instead of files. My tech lead and an integration architect agreed the API contract with the client. They also designed how big uploads run as background jobs.

I built it. I wrote the code for the 5 resources and the input checks. I also wrote the API docs and most of the API tests. QA wrote the rest. And I owned the Jenkins pipeline stages for this service. The DevOps team owned the Jenkins servers and the production deploys."

**Action.** "I built the service in Spring Boot. Each resource got clear URLs and a version in the path, like `/v1/employees`.

Small changes are normal calls. For example, update one employee. Big uploads are different. A week of volume drivers is a lot of rows. So a big upload answers 'accepted' right away, with a job ID. A background worker checks every row. Good rows are saved. Bad rows go into an error list the sender can read. So one bad row does not block the whole upload.

Batch uploads also take an idempotency key. That is a unique ID the sender picks. If they send the same batch twice by mistake, we don't load it twice.

For timecards, payroll reads approved hours page by page. If a read fails, payroll just reads that page again.

Then the pipeline. I wrote a declarative Jenkinsfile. That is a pipeline written as code, in the repo. Pull requests get a compile and unit tests. On every merge, Jenkins builds the code and runs the unit tests. Then a code-quality check runs. If it fails, the build stops. Then Jenkins deploys to QA and runs about 180 API tests. A full run takes about 15 minutes. If merges land close together, the next run tests them together. Slower tests run every night instead."

**Result.** "Every merge is now covered by the same regression checks, automatically. Manual release work per sprint dropped by about half, from about 16 person-hours to about 8. We logged the release checklist time for 3 sprints before and 3 after.

About 8 hours are left, and they are real work. We review the pipeline results and test new endpoints by hand. Then we write release notes and hand the release to DevOps. Feature work and code review were not counted, before or after."

**Lessons.**
1. "Design for bad data, not only good data. Row-level errors give the sender something they can fix."
2. "Keep the merge pipeline fast. If it is slow, people stop trusting it. So we moved slow tests to a nightly run."
3. "Measure before you change things. The checklist time log made the result easy to show."

### Safe answers for the risky questions

**"50% of what?"**
"Of the manual release work for this service each sprint. Before, we built and deployed by hand. We ran the API checks by hand. We fixed and redeployed. Then we wrote notes and handed off to DevOps. The manual checks were the biggest part. It is not half of all QA work. It went from about 16 person-hours to about 8."

**"How did you measure it?"**
"The team kept a release checklist. We logged the time for each checklist step. We compared 3 sprints before the pipeline with 3 sprints after. It is a small sample, so I say 'about half'."

**"What does 'automated regression on every merge' mean?"**
"After every merge to the main development branch, Jenkins deploys to QA. Then it runs all the API tests against it. That is about 180 tests, in about 15 minutes. If merges land close together, the next run tests them together. Pull requests run a smaller check: compile and unit tests. It does not mean every merge goes to production."

**"Did Jenkins deploy to production?"**
"No. Jenkins deployed to QA on every merge. Production went through DevOps, with a change request. I owned the stages up to QA."

**"How many endpoints?"**
"Five resources: employees, org units, volume drivers, timecards and import jobs. Twelve endpoints in total. Big uploads were async. The caller gets a job ID back and checks it later."

**"How many of the 180 tests did you write?"**
"I set up the API test project and wrote most of the tests. QA wrote the rest, mostly edge cases. The suite was about 180 by the end."

**"Which ERP or payroll system?"**
"The client's ERP and payroll systems. I can't name the vendor or the client."

**"How were the APIs exposed?"**
"Through the company's API gateway, with OAuth 2.0 tokens."

**"How much data?"**
"I don't want to give you exact counts I can't back up. It was a large retail chain. Volume drivers come in 15-minute intervals for every store, so batches were big. That is why big uploads ran in the background."

**"Why REST and not files, or Infor's own messaging?"**
"Files gave no fast feedback. A failure showed up the next morning. With REST, the sender gets an answer in seconds, and errors row by row. REST was easy for a non-Infor system to call. Infor's messaging layer was still an option for Infor's own products."

**"What was the hardest part?"**
"Mapping. The ERP and WFM use different codes for pay types and departments. And timecards depend on the store's local date. We kept a mapping table for each client. An unknown code became a clear row error, not a silent default."

**"What if a payroll export fails?"**
"Payroll read approved hours page by page. A failed read could simply be repeated from the last page. Each export was a fixed list of records. So a retry got the same rows again."

**"What if a timecard is corrected after payroll read it?"**
"Payroll should not have to guess. In the design, each employee's work day has an ID and a version. A change comes in the next export, as a new version of that whole day. The exported period is not changed in place."

**"What if someone sends a huge file?"**
"We didn't take a huge file in one call, on purpose. Senders split their data into batches of a set size. Each batch is retried on its own. A body over the limit gets a clear 'too large' error."

**"Did you go live during the holidays?"**
"Retail clients freeze changes over the holidays. Our pipeline only deployed to our own test environments, so the freeze did not stop it. When the client started using the APIs was the client's call."

**"Did you design this?"**
"No. My tech lead and an integration architect agreed the API contract. They also designed the background jobs. I wrote the code for the five resources and the input checks. I also wrote the docs, most of the API tests and the pipeline stages."

**"What would you do differently?"**
"I'd add contract tests with the client earlier, so changes on either side are caught before QA. And I'd publish the release-effort numbers every sprint, not only once."

---

## 0. Read this first: does the bullet make sense?

**Short answer: yes.** Spring Boot REST services for HR and payroll integration are very common. A Jenkins pipeline that deploys to a QA environment and runs API tests on every merge is a standard setup. Two words need care: "deployed via Jenkins" (Jenkins deployed to QA, not to production) and "50%" (it needs a clear baseline: manual release work for this service, per sprint).

| Part of the original bullet | Real-world check | Verdict |
|---|---|---|
| "Developed RESTful APIs" | Spring Boot 2.5 with Spring MVC, Bean Validation and Spring Security's OAuth 2.0 resource server is a normal 2021 stack. | Realistic |
| "for ERP system integration" | Too vague. WFM needs employees and org units from ERP/HR, volume drivers from ERP or POS, and sends approved timecards to payroll. Say what the APIs connect. Infor's own integration layer, ION, moves XML business messages (BODs) and can also carry JSON. Infor puts REST APIs behind the ION API Gateway with OAuth 2.0. | Realistic; make it concrete |
| "with Spring Boot" | Fine. | Realistic |
| "deployed via Jenkins CI/CD" | A declarative Jenkinsfile in a multibranch pipeline can build, test, push a Docker image and deploy to QA. Production deploys in a regulated multi-tenant cloud usually go through a change process owned by operations. | Needs care: say "deployed to QA by Jenkins; production by DevOps" |
| "reducing manual release effort by 50% per sprint" | Fits if the manual checklist went from ~16 to ~8 person-hours per sprint (N16). Needs a before/after log, and a clear list of what was counted. | Plausible; keep the breakdown ready (section 6) |
| "with automated regression on every merge" | Normal, if the merge suite stays short (~15 min, N17) and slow tests move to a nightly run. "Every merge" means merges to the main development branch, not every commit. | Realistic; define "merge" |

### Facts from the docs that shape the design

1. **ION and BODs.** Infor's docs describe a BOD as an XML message with a noun (what the data is) and a verb (what to do with it). ION also supports other object schemas like JSON and CSV. So REST and ION are not enemies. ION is the message bus for Infor products. REST was simpler for a non-Infor client system to call. **[CONFIRM: was the client ERP an Infor product?]**
2. **ION API Gateway.** Infor's developer portal says ION API calls use OAuth 2.0 bearer tokens. A backend service gets credentials from an "authorized app" created in the API Gateway. Apps already signed in to Infor OS can use their Infor OS token. **[CONFIRM: say "the company API gateway" if unsure.]**
3. **Errors as problem details (RFC 7807).** A standard JSON shape for errors, with the media type `application/problem+json`. Fields: `type`, `title`, `status`, `detail`, `instance`, plus your own extension fields. The RFC's own example puts a list of invalid parameters in an extension field. That is the model for our row-level errors. Spring Boot 2.5 has no built-in `ProblemDetail` class (that came in Spring 6), so we wrote a small `@RestControllerAdvice`.
4. **Idempotency-Key header (IETF draft).** A client sends a unique key with a POST, so a retry does not repeat the work. The draft says the server should answer 422 if a key is reused with a different body, and 409 if the first request is still running. It was a draft in 2021 and is still a draft. Say "we followed the draft's idea".
5. **Jenkins declarative pipeline.** `post` blocks (`always`, `success`, `failure`), stage-level `input` with `submitter`, `when` with `beforeAgent`, `withCredentials` (masked in logs) and the `junit` step.
6. **SonarQube quality gate.** `waitForQualityGate abortPipeline: true` fails the build on a red gate. It needs a SonarQube webhook back to Jenkins, or it only times out.
7. **springdoc-openapi 1.x** (the Spring Boot 2 line) builds the OpenAPI 3 spec at runtime: `/v3/api-docs` and `/swagger-ui.html`.
8. **REST Assured.** Java API tests in a `given().when().then()` style, with JSON path and JSON schema checks.

### Suggested bullet

*Developed Spring Boot REST APIs linking Infor WFM to client ERP and payroll systems, and automated 180 API regression tests on every merge in Jenkins, halving manual release effort per sprint.*

Why: it says what the APIs connect, gives a strong countable number (the Jenkins test report shows 180), and drops "deployed via Jenkins", which an interviewer would push on. "Halving" says the same thing as "50%" in fewer characters.

---

## 1. The 60-second version (model version: say the SAFE MODE one until you confirm)

"At Infor, I was on the Workforce Management team. WFM forecasts store traffic, builds schedules, and sends approved hours to payroll. For a large US retail client with about 1,100 stores, data moved through nightly CSV files over SFTP. Each feed had its own script. Failures showed up the next morning. And senders got no row-level feedback.

The team built a new service, `wfm-erp-integration-service`. The tech lead designed the job and lease pattern and the export flow. I implemented the API side: 5 resources and 12 endpoints. Employees, org units, volume drivers, timecards and import jobs. A big batch returns 202, which means 'accepted, still working', with a job ID. A worker checks every row first. Then it saves the good ones and lists the bad ones. Batches take an idempotency key, so a retry does not load data twice.

I also wrote the Jenkinsfile stages. Every merge builds the service and runs about 450 unit tests. Then it deploys to QA and runs about 180 API tests. That takes about 15 minutes, about 25 times a sprint. Manual release work dropped from about 16 person-hours a sprint to about 8."

---

## 2. Main STAR speech (model version: say the SAFE MODE one until you confirm)

### Situation (about 1 minute)

"In 2021, I was an associate engineer on Infor Workforce Management, in Hyderabad. Our big client was a Fortune 500 US retailer with about 1,100 stores.

WFM needs data from the client's other systems. Employees come from HR and ERP. Stores, departments and cost centers come from the ERP. Sales and transactions come in 15-minute intervals. Those numbers drive the labor forecast. And at the end of each pay period, payroll needs our approved timecards.

All of this moved through nightly CSV files over SFTP. Each feed had its own client-specific script. If a file failed at 2 a.m., we found out in the morning. Someone fixed it and reran it by hand. The sender got a log line at best. Not 'row 4,512 has an unknown store'.

The new service had slow releases too. From mid-September, its first versions were released by hand for about three sprints. Every sprint, someone built it, copied it to QA, and ran a long Postman checklist by hand. Postman is a tool for calling APIs. That was about 16 person-hours every sprint."

### Task (about 30 seconds)

"The architects decided to replace the files with REST APIs. My tech lead and an integration architect agreed the contract with the client's IT team. The tech lead also designed the job and lease pattern and the export flow.

I built it. I wrote the code for the 5 resources and the input checks. I implemented the job service and the import worker for my resources, to the tech lead's design. I also built the error format. I also wrote the API docs and most of the API tests. QA wrote the rest. And I owned the Jenkinsfile stages, up to the QA deploy and regression. DevOps owned the Jenkins servers and production."

### Action (about 2 minutes)

"I built the service with Spring Boot 2.5 and Java 11. It has 12 endpoints in 5 resources.

First, small and big writes are different. One employee change is a simple `PUT` by the ERP's employee ID. It is safe to repeat. But a week of volume drivers for all stores is about one and a half million rows. So batch uploads return 202 Accepted with a job ID. Each call holds up to 10,000 rows. A background worker works in two passes. First it checks and maps every row. If too many rows are bad, it stops and saves nothing. Otherwise it saves the good rows in JDBC batches. Bad rows go to an error table. The sender reads the job status and the errors page by page.

Second, retries. Networks fail, and senders retry. So every batch POST carries an `Idempotency-Key` header. If the same key comes again with the same body, we return the same job. If the body is different, we answer 422.

Third, errors. Every error uses the problem-details format from RFC 7807. A validation error lists each bad field and the reason.

Fourth, mapping. The ERP's pay codes and org IDs are not ours. We kept a mapping table per client. Timecards use the store's local date. So time zones and clock changes don't move hours to the wrong day.

Then the pipeline. I wrote a declarative Jenkinsfile in a multibranch pipeline. Pull requests run compile and unit tests. A merge runs the full pipeline. It builds the code and runs about 450 unit tests. SonarQube checks code quality. Then it deploys to QA and runs about 180 API tests. Each test makes its own data with a unique prefix, so tests don't fight. Slow tests, like a full-size import, run nightly. The whole merge run takes about 15 minutes. Merges that land close together are tested together in the next run."

### Result (about 1 minute)

"About 25 merges a sprint were now covered by the same 180 API checks, with no one clicking anything. Manual release work went from about 16 person-hours a sprint to about 8. We logged the release checklist for 3 sprints before and 3 after.

About 8 hours are left. We review the pipeline results and test new endpoints by hand. Then we write release notes and hand the release to DevOps. Feature work and code review were not part of either number.

Before, the client heard about a failed file the next morning. Now bad rows came back in seconds, each with a reason."

### Lessons learned (about 40 seconds)

1. "**Bad data is the normal case in integration.** Row-level errors give the sender something they can fix."
2. "**Make retries safe from day one.** `PUT` by external ID and an idempotency key made 'just send it again' a safe answer."
3. "**A fast pipeline is a trusted pipeline.** We kept the merge run near 15 minutes. Slow tests ran at night. That's why people kept using it."
4. "**Measure the boring work.** The checklist time log turned 'it feels faster' into a number."

---

## 3. Deep-dive notes (use these when they ask for more)

### 3.1 The flow, step by step

```
Client ERP / HR / POS                         Client payroll
   |  (OAuth 2.0 token from the gateway)          ^   |
   v                                              |   v
Company API gateway (ION API Gateway [CONFIRM]): token check, body size cap (413), rate limits [CONFIRM], routing
   |
   v
wfm-erp-integration-service (made up; Spring Boot 2.5, Java 11, Docker)
   1. Controller: check scope + tenant, check headers, Bean Validation on the envelope only
   2a. Small write (PUT one employee): upsert in one transaction -> 200 or 201
   2b. Batch write: save job + raw rows (one transaction) -> 202 Accepted + Location: /v1/import-jobs/{id}
   3. ImportWorker (background): claim the oldest QUEUED job whose tenant + type has none RUNNING,
      with a lease token, then two passes
        pass 1: parse, validate and map every row -> row errors keyed (job, row number, field)
                over the error cap? -> FAILED, nothing written
        pass 2: good rows -> JDBC batch upsert in 1,000-row chunks, lease renewed per chunk
        -> job status: COMPLETED / COMPLETED_WITH_ERRORS (RUNNING until the last chunk commits)
   4. Sender polls GET /v1/import-jobs/{id} and GET /v1/import-jobs/{id}/errors
   5. Payroll: POST /v1/timecard-exports {payPeriodEnd} -> exportId (snapshot of new + changed employee-days;
      one open export per tenant)
        -> GET /v1/timecard-exports/{id}/timecards?cursor=... (cursor pages)
        -> POST /v1/timecard-exports/{id}/acknowledgement (count + total hours) -> export marked done
   |
   v
WFM database (tenant-scoped tables) -> LFSO forecast (volume drivers), scheduling, time and attendance
```

### 3.2 The 12 endpoints (N15: 5 resources, 12 endpoints)

| # | Resource | Method and path | What it does | Response |
|---|---|---|---|---|
| 1 | Employees | `PUT /v1/employees/{externalId}` | Create or update one employee by the ERP's ID | 201 created, 200 updated |
| 2 | Employees | `POST /v1/employees/batch` | Async batch upsert (up to 10,000 rows) | 202 + job ID |
| 3 | Employees | `GET /v1/employees/{externalId}` | Read one employee as WFM sees it | 200, 404 |
| 4 | Org units | `POST /v1/org-units/batch` | Async batch upsert of stores, departments, cost centers | 202 + job ID |
| 5 | Org units | `GET /v1/org-units/{externalId}` | Read one org unit and its parent | 200, 404 |
| 6 | Volume drivers | `POST /v1/volume-drivers/batch` | Async import of sales / transactions per 15-minute interval | 202 + job ID |
| 7 | Volume drivers | `GET /v1/volume-drivers?storeId=&driver=&from=&to=` | Query by store and date range (max 31 days), paged | 200 |
| 8 | Timecards | `POST /v1/timecard-exports` (body: `payPeriodEnd`) | Create the export for a pay period: a snapshot of approved lines (work date up to the period end) on days that are new or changed since the last acknowledged export. Same period again returns the same open export. One open export per tenant. | 201 + exportId, 200 (existing), 409 |
| 9 | Timecards | `GET /v1/timecard-exports/{exportId}/timecards?cursor=&limit=` | Read one page of the export. Reads change nothing. | 200, 404 |
| 10 | Timecards | `POST /v1/timecard-exports/{exportId}/acknowledgement` | Payroll confirms what it read (record count + total hours) | 200, 409, 422 |
| 11 | Import jobs | `GET /v1/import-jobs/{jobId}` | Status and counts of one batch | 200, 404 |
| 12 | Import jobs | `GET /v1/import-jobs/{jobId}/errors?page=&size=` | Row-level errors of a batch | 200, 404 |

Count: employees 3 + org units 2 + volume drivers 2 + timecards 3 + import jobs 2 = **12**. A job list (`GET /v1/import-jobs?status=`) was cut to a later release (see K3). The 12 are the external API only. The bullet 1 `payroll-sync-service` writes its premium-pay lines through an internal WFM API, not one of these.

Design notes:

- **Nouns, not verbs.** Resources are plural nouns. "Export" and "acknowledgement" are resources the client creates with `POST`, not `/acknowledgeExport`.
- **No GET creates anything.** A GET is a safe method: caches, proxies or a monitoring probe may call it. So the export is created by `POST`, and GET only reads its pages.
- **`PUT` by external ID** for single employee writes. The ERP knows its own ID, not ours. `PUT` is idempotent: sending it twice gives the same result. `PUT` means full replacement, so the contract says the ERP always sends the full record. A partial send would blank fields. `PATCH` (JSON Merge Patch) was the alternative; nobody needed it.
- **Org units have no single-record write.** Closing one store is a one-row batch. Org-unit changes are rare and come in the daily feed.
- **`POST .../batch`** for big writes, because a batch is a new job, not a resource the client names.
- **Versioning in the path** (`/v1`). Simple to route at the gateway, and easy for client IT to see. Breaking changes would go to `/v2`, and `/v1` would stay for a deprecation period. **[CONFIRM]**
- **No DELETE endpoints.** Employees are terminated with a status and a date, not deleted, because payroll and history still need them. Org units are closed with an end date.

### 3.3 A batch request and its errors (sketch)

Request:

```http
POST /v1/volume-drivers/batch HTTP/1.1
Authorization: Bearer eyJ...
Idempotency-Key: 4f9c2d1e-8a7b-4c33-9f10-2b6d3a1e7c55
Content-Type: application/json

{
  "rows": [
    { "storeId": "ST-0412", "driver": "SALES",
      "intervalStart": "2021-11-07T01:45:00-05:00", "value": "1843.50" },
    { "storeId": "ST-9999", "driver": "TRANSACTIONS",
      "intervalStart": "2021-11-07T02:00:00-05:00", "value": "61" }
  ]
}
```

Response:

```http
HTTP/1.1 202 Accepted
Location: /v1/import-jobs/7d1f...
Content-Type: application/json

{ "jobId": "7d1f...", "status": "QUEUED", "rowCount": 2 }
```

Later, `GET /v1/import-jobs/7d1f.../errors`:

```json
{
  "jobId": "7d1f...",
  "page": 0, "size": 100, "totalErrors": 1,
  "errors": [
    { "row": 2, "field": "storeId", "code": "UNKNOWN_ORG_UNIT",
      "message": "Store ST-9999 is not known for this tenant." }
  ]
}
```

Row fields arrive as strings on purpose (see 3.4). Then a bad date or number in one row becomes a row error, not a whole-batch 400.

A request that is wrong as a whole (bad JSON, more than 10,000 rows, missing key) is rejected at once with problem details. The example below is a single `PUT`, where every field is checked at once:

```http
HTTP/1.1 400 Bad Request
Content-Type: application/problem+json

{
  "type": "https://api.example.com/problems/validation-error",
  "title": "The request is not valid.",
  "status": 400,
  "detail": "2 fields failed validation.",
  "instance": "/v1/employees/E10023",
  "invalidParams": [
    { "name": "hireDate", "reason": "must not be in the future" },
    { "name": "homeOrgUnitId", "reason": "must not be blank" }
  ]
}
```

Rule: **the whole request is wrong → 4xx at once. Some rows are wrong → 202, then row errors in the job.** That keeps one bad row from blocking 9,999 good ones. The split, said once:

| Check | Where | Result |
|---|---|---|
| Structure: valid JSON, `rows` is a list, 1–10,000 rows, `Idempotency-Key` present | Controller (Bean Validation on the envelope) | Whole request 400 |
| Body too large in bytes | Gateway, and a request-size filter in the service | 413 Payload Too Large |
| Business rules: a null row, unknown store, bad date or number, interval not on a 15-minute boundary, offset not valid for that store, negative value | Worker, pass 1 | Row error in the job |

**Very large inputs (the "2 GB file" question).** We did not accept one huge body, on purpose.

- An oversized body gets 413 at the gateway. The service also has its own limit, so it does not parse a giant body into memory. Spring Boot 2.5 has no JSON body limit of its own (`max-http-form-post-size` covers form posts only). So a servlet filter rejects a large `Content-Length`, and counts bytes when there is none (chunked transfer).
- The client splits a file into calls of up to 10,000 rows (~1 MB). A 2 GB file would be about 2,000 calls, which is a sign it is the wrong tool.
- Each call has its own `Idempotency-Key`. If call 37 of 150 fails, the client resends only call 37, with the same key.
- An optional `batchGroupId` field lets support see the calls of one logical file together.
- For truly large files, the right design is a file upload to object storage plus a streaming worker. That was out of scope. The client's daily volume was about 22 calls (211,200 rows / 10,000).

### 3.4 Service code (short sketches; Spring Boot 2.5, Java 11)

Controller for a batch:

```java
@RestController
@RequestMapping("/v1/volume-drivers")
@Validated
class VolumeDriverController {

    private final ImportJobService jobs;

    VolumeDriverController(ImportJobService jobs) { this.jobs = jobs; }

    @PostMapping("/batch")
    @PreAuthorize("hasAuthority('SCOPE_wfm.volume-drivers.write')")
    ResponseEntity<JobAccepted> importBatch(
            @RequestHeader("Idempotency-Key") @Size(min = 8, max = 64) String key,
            @Valid @RequestBody VolumeDriverBatch batch,
            @AuthenticationPrincipal Jwt jwt) {

        String tenant = TenantResolver.fromToken(jwt);           // never from the body
        JobAccepted job = jobs.submit(tenant, JobType.VOLUME_DRIVERS, key, batch);
        return ResponseEntity.accepted()
                .location(URI.create("/v1/import-jobs/" + job.getJobId()))
                .body(job);
    }
}
```

Envelope validation only. There is no `@Valid` on the rows, and row fields are strings. If rows had `@Valid` and typed fields, one blank `storeId` would throw `MethodArgumentNotValidException`, and one bad date would throw `HttpMessageNotReadableException`. Either one would turn the whole 10,000-row batch into a 400.

```java
class VolumeDriverBatch {
    @NotNull @Size(min = 1, max = 10_000)
    private List<RawVolumeRow> rows;     // no @Valid: row rules run in the worker
    private String batchGroupId;         // optional, links the calls of one file
    // getters, setters
}

class RawVolumeRow {                     // everything as text, checked in pass 1
    private String storeId;
    private String driver;               // "SALES", "TRANSACTIONS"
    private String intervalStart;        // ISO 8601 with offset
    private String value;                // decimal as text
}
```

Row checks in the worker (pass 1), one result per row:

```java
RowResult check(int rowNo, RawVolumeRow r, TenantContext t) {
    if (r == null) return RowResult.failed(List.of(RowError.of(rowNo, "row", "EMPTY_ROW")));
    List<RowError> errs = new ArrayList<>();
    OrgUnit store = t.storeByExternalId(r.getStoreId());
    if (store == null) errs.add(RowError.of(rowNo, "storeId", "UNKNOWN_ORG_UNIT"));
    OffsetDateTime start = Parse.offsetDateTime(r.getIntervalStart());   // null if bad
    if (start == null) errs.add(RowError.of(rowNo, "intervalStart", "BAD_DATE_TIME"));
    else if (start.getMinute() % 15 != 0 || start.getSecond() != 0)
        errs.add(RowError.of(rowNo, "intervalStart", "NOT_ON_15_MIN_BOUNDARY"));
    else if (store != null && !store.zone().getRules().isValidOffset(
                 start.toLocalDateTime(), start.getOffset()))
        errs.add(RowError.of(rowNo, "intervalStart", "OFFSET_NOT_VALID_FOR_STORE"));
    BigDecimal value = Parse.decimal(r.getValue());
    if (value == null || value.signum() < 0) errs.add(RowError.of(rowNo, "value", "BAD_VALUE"));
    return errs.isEmpty() ? RowResult.ok(rowNo, store, start, value) : RowResult.failed(errs);
}
```

Note: since Spring Boot 2.3, Bean Validation needs `spring-boot-starter-validation` on the classpath.

Problem details handler (Spring 5.3 has no `ProblemDetail` class, so we built the body ourselves):

```java
@RestControllerAdvice
class ProblemHandler {

    @ExceptionHandler(MethodArgumentNotValidException.class)
    ResponseEntity<Map<String, Object>> invalid(MethodArgumentNotValidException ex,
                                                HttpServletRequest req) {
        List<Map<String, String>> params = ex.getBindingResult().getFieldErrors().stream()
                .map(e -> Map.of("name", e.getField(),
                                 "reason", String.valueOf(e.getDefaultMessage())))
                .collect(Collectors.toList());

        Map<String, Object> body = new LinkedHashMap<>();
        body.put("type", "https://api.example.com/problems/validation-error");
        body.put("title", "The request is not valid.");
        body.put("status", 400);
        body.put("instance", req.getRequestURI());
        body.put("invalidParams", params);   // values are never echoed back (PII)

        return ResponseEntity.badRequest()
                .contentType(MediaType.APPLICATION_PROBLEM_JSON)
                .body(body);
    }
}
```

The same advice also handles `ConstraintViolationException` (the `@Size` on the header, which Spring would otherwise turn into a 500), `MissingRequestHeaderException` and `HttpMessageNotReadableException` (unreadable JSON). All three come out as 400 problem details.

Idempotency check inside `submit` (one transaction):

```java
// table idempotency_key(tenant_id, key, request_hash, job_id, created_at), unique (tenant_id, key)
Optional<IdemRecord> existing = idemRepo.find(tenant, key);
if (existing.isPresent()) {
    if (!existing.get().getRequestHash().equals(hash)) {
        throw new IdempotencyConflict(422, "Key reused with a different body");
    }
    return JobAccepted.of(existing.get().getJobId());   // same answer as the first time
}
// else: insert job, raw rows and key together. If two requests race,
// the unique index lets one win; the loser reads the winner's job ID.
```

The draft allows 409 when the first request is still being processed. We didn't need it. The key is saved in the same transaction as the job, so once the key exists, the job exists too. A retry gets the same job ID, even while that job is still QUEUED or RUNNING. That is the normal answer for an async API.

Keys expire after 24 hours **[CONFIRM]**, cleaned by a nightly job.

Worker writing good rows in JDBC batches:

```java
jdbc.batchUpdate(UPSERT_VOLUME_SQL, goodRows, 1_000, (ps, r) -> {
    ps.setString(1, tenant);
    ps.setLong(2, r.orgUnitKey());
    ps.setString(3, r.driver().name());
    ps.setObject(4, r.intervalStartUtc());   // stored in UTC, plus the local work date
    ps.setObject(5, r.localWorkDate());
    ps.setBigDecimal(6, r.value());
});
```

`UPSERT_VOLUME_SQL` is a `MERGE` (Oracle / SQL Server) or `INSERT ... ON CONFLICT` (PostgreSQL). **[CONFIRM the database]**

### 3.5 Async jobs and partial failures

| Job status | Meaning |
|---|---|
| `QUEUED` | Saved, not started |
| `RUNNING` | A worker holds the lease. Shown until the last chunk commits, so a half-written batch is not shown as done. |
| `COMPLETED` | All rows saved |
| `COMPLETED_WITH_ERRORS` | Good rows saved; bad rows listed |
| `FAILED` | Nothing saved. Pass 1 found too many bad rows, or the whole batch could not be read (for example, an unknown tenant config). |

The tech lead designed the job and lease pattern. I implemented the job service and the import worker for my resources, to that design.

**The worker runs in two passes.** This is what makes `FAILED` really mean "nothing saved".

1. **Check pass.** The raw rows are already in `import_job_row`. The worker parses, validates and maps every row, and writes nothing to the business tables. Row errors go to `import_job_error`, keyed by (job ID, row number, field), because one row can have several errors. If more than 20% of rows fail **[CONFIRM]**, the job ends as `FAILED`, with the errors listed. That usually means a wrong file or a wrong mapping, not a few bad rows.
2. **Write pass.** Good rows are upserted in 1,000-row chunks, one transaction per chunk. If the pod dies after 6 of 10 chunks, the job stays `RUNNING`. The lease runs out, another worker takes the job and redoes the write pass. Upserts make the redo safe. Error rows use an upsert on (job ID, row number, field), so a redo does not duplicate errors or counts.

**Claiming a job (oldest first, one RUNNING job per key, lease not a long lock):**

```sql
-- At most one RUNNING job per tenant and type, enforced by the database.
-- PostgreSQL partial index. In Oracle: a unique function-based index on
-- CASE WHEN status = 'RUNNING' THEN tenant_id || ':' || type END.
CREATE UNIQUE INDEX import_job_one_running
    ON import_job (tenant_id, type) WHERE status = 'RUNNING';

-- Claim the oldest QUEUED job whose tenant + type has nothing RUNNING.
UPDATE import_job j
   SET status = 'RUNNING', lease_token = :token, lease_until = :now + INTERVAL '10' MINUTE
 WHERE j.status = 'QUEUED'
   AND j.id = (SELECT q.id
                 FROM import_job q
                WHERE q.status = 'QUEUED'
                  AND NOT EXISTS (SELECT 1 FROM import_job r
                                   WHERE r.tenant_id = q.tenant_id
                                     AND r.type = q.type
                                     AND r.status = 'RUNNING')
                ORDER BY q.created_at
                LIMIT 1);                 -- Oracle: FETCH FIRST 1 ROWS ONLY
-- 1 row = this worker owns the job. 0 rows, or a unique-index error = another
-- worker won the race; try again. :token is a new UUID for every claim.

-- Take over a job whose lease ran out (it stays RUNNING, so the index is not touched).
UPDATE import_job
   SET lease_token = :token, lease_until = :now + INTERVAL '10' MINUTE
 WHERE id = :jobId AND status = 'RUNNING' AND lease_until < :now;
```

PostgreSQL syntax is shown **[CONFIRM the database]**.

- **Heartbeat.** The worker renews the lease at the start of every chunk transaction. A slow job can run longer than 10 minutes without losing it.
- **Fencing check, with a rollback rule.** Each chunk transaction first runs `UPDATE import_job SET lease_until = :now + INTERVAL '10' MINUTE WHERE id = :jobId AND lease_token = :token AND status = 'RUNNING'`. If that updates 0 rows, another worker took over. The chunk is rolled back, so none of its upserts commit, and the old worker stops. The token is new for each claim, not the pod name, so a restarted pod with the same name can't pass the check.
- **Durable, not in memory.** The job and its raw rows are saved before we answer 202. If the pod restarts, the job is still there.
- **Order inside a batch.** Org units are sorted parents first, so a department can point to a store in the same batch.
- **Order between batches.** With several workers, an older employee batch could finish after a newer one and overwrite it. So at most one job per tenant and resource type is `RUNNING`. The claim takes the oldest `QUEUED` job, and only if nothing for its tenant and type is running. The partial unique index makes the race safe: two workers can't both start a job for the same key. Volume drivers are keyed per interval, so the same rule keeps a resent day in order. Employees reference org units, so the client sends org units first. An unknown org unit is a row error, not a crash.
- **Error rows hide values.** Row number, field and code are enough, because the client has its own file. We don't echo values, to keep PII out of logs and proxies.

### 3.6 Mapping problems (ERP to WFM)

| Problem | What we did |
|---|---|
| Pay codes differ (ERP "E01 Regular", WFM `REG`) | Per-tenant mapping table. Timecards go out with the client's code. A WFM pay code with no mapping holds that record and lists it before the payroll cutoff. |
| Org IDs differ | WFM keeps the ERP's external ID next to its own key. APIs use only the external ID. |
| Hierarchy changes (a store moves district) | Upsert with an effective date. History stays with the old parent. |
| Time zones | Each store has an IANA zone (like `America/Chicago`). Intervals are stored in UTC plus the local work date. Timecards are grouped by store-local work date. |
| Daylight saving | A fall-back day has 100 intervals, a spring-forward day has 92. Validation checks the offset is valid for that store and moment. (Same edge case as bullet 2.) |
| Overnight shifts | A shift is counted on the work date it starts on **[CONFIRM the client's rule]**. |
| Late corrections after export | Each employee's work day has a stable `timecardId` (not tied to a pay code) and a `version`. A changed day goes out in the next export with all its current lines, a higher version and `changeType: CORRECTION`. Payroll replaces the old lines of that day. A day with no hours left goes out as `changeType: VOID`, one row with 0 hours. The exported period is not changed in place (see 3.7). The client's payroll rule decides how it pays the difference **[CONFIRM]**. |
| Premium pay (from 2022) | The premium-pay pay code needs a row in each client's mapping table. Without one, the line is held and listed before the cutoff, like any unmapped code. |

### 3.7 Timecards and the payroll export

```
Payroll (Monday after the pay period ends)            WFM
  POST /v1/timecard-exports  { "payPeriodEnd": "2021-11-13" }
        <- 201 { exportId: "E-123", recordCount: 699812 }
           (snapshot: approved lines, work date up to the period end, on days
            new or changed since the last acknowledged export; the same period
            again returns E-123; another period while E-123 is open -> 409)
  GET /v1/timecard-exports/E-123/timecards?limit=1000
        <- page 1 + nextCursor (encodes E-123 + last key)
  GET ...?cursor=... (repeat until no nextCursor)          ~700 pages for ~700K rows
  POST /v1/timecard-exports/E-123/acknowledgement
        { recordCount: 699812, totalHours: "4861233.25" }
        <- 200: counts match, export marked ACKNOWLEDGED (a repeat with the same counts: 200 again)
        <- 422: counts differ from the export -> payroll re-reads; nothing is marked
        <- 409: already acknowledged with different counts
```

Each row in an export:

```json
{ "timecardId": "TC-88412-20211108", "version": 1, "changeType": "NEW",
  "employeeId": "E10023", "workDate": "2021-11-08", "payCode": "E01",
  "hours": "8.00" }
```

The `timecardId` names the employee's work day, not the pay code. A manager moves those 8 hours to sick leave after export. The next export sends the whole day again:

```json
{ "timecardId": "TC-88412-20211108", "version": 2, "changeType": "CORRECTION",
  "employeeId": "E10023", "workDate": "2021-11-08", "payCode": "S01",
  "hours": "8.00" }
```

If the whole day is removed instead, version 2 is one row with `"changeType": "VOID"`, no pay code and `"hours": "0.00"`.

- **POST creates, GET reads.** A GET must not create anything, so the export is an explicit `POST`. Creating it twice for the same period returns the same open export, so a retry is safe.
- **Keyset (cursor) pagination over a snapshot.** Offset pages get slow on deep pages and can skip or repeat rows if data changes. A cursor that means "after this key, in export E-123" is fast and stable.
- **Reads are safe to repeat.** If payroll's job dies at page 400, it starts again from its last cursor.
- **Corrections after export.** Each export is a delta of employee-days that are new or changed since the last acknowledged export. A changed day comes with all its current lines, the same `timecardId`, a higher `version`, and `changeType: CORRECTION`. Payroll replaces every line of the old version with the new set and pays the difference. So 8 REG → 6 REG + 2 OT works, and so does moving all 8 hours to a sick code: the REG line is simply not in version 2. A removed day comes as `VOID` with 0 hours, so payroll reverses it. Payroll does not have to guess, and it doesn't double-pay. VOID rows count in the record count, with 0 hours. The other common option is a reversal line plus a new line. Which one fits depends on the client's payroll rule **[CONFIRM]**.
- **Changes during the export.** Anything approved or changed after the snapshot waits for the next export. The exported snapshot is not changed in place.
- **One open export per tenant.** A POST for a new period while one export is still unacknowledged gets 409, naming the open export. So two deltas never hold the same days. A POST for a period that is already acknowledged also gets 409; later changes go into the next period's export.
- **The check numbers.** Record count plus total hours. Payroll can compute both from what it read, with no shared hashing rule. A SHA-256 over the rows was the first idea, but both sides would need the exact same input format.
- **The acknowledgement is the "done" signal.** No acknowledgement before the cutoff → an alert to the support team **[CONFIRM channel]**.
- **One row = one line: one employee, one work date, one pay code**, with hours. That is the "timecard-day row" in N19. The `timecardId` names the day, not the line, so a pay code can change or go away. A VOID row is the one exception: no pay code, 0 hours.
- **Premium pay from bullet 1 (from 2022).** From 2022, premium-pay lines from the shift billboard services (bullet 1) also show up here, as their own pay code. `payroll-sync-service` adds them to the WFM timecard through an internal WFM API. Payroll then reads them in this export like any other line. In the design, premium lines are system-approved and carry the shift's work date. A premium line added after its period was exported goes out in the next export as a new row: its day comes again as a new version. The exported period is not changed **[CONFIRM]**. Each client's mapping table needs a row for the premium pay code (3.6).

### 3.8 The Jenkins pipeline (Jenkinsfile sketch)

```groovy
// Jenkinsfile (multibranch pipeline). Plugins: Pipeline, Docker Pipeline,
// Credentials Binding, JUnit, JaCoCo, SonarQube Scanner, Lockable Resources.
// Repo: root pom.xml (<packaging>pom</packaging>) with two modules:
//   app/        the Spring Boot service jar; unit tests with Surefire
//   api-tests/  REST Assured tests; Failsafe bound only in its 'api-tests' profile
pipeline {
    agent none
    options {
        timeout(time: 120, unit: 'MINUTES')    // outer limit, includes any wait for the QA lock
        buildDiscarder(logRotator(numToKeepStr: '30'))
        disableConcurrentBuilds()              // one running + one queued build per branch
    }
    triggers {
        // nightly full suite only on the development branch
        cron(env.BRANCH_NAME == 'develop' ? 'H 2 * * *' : '')
    }
    stages {
        stage('Build, unit test and quality gate') {
            agent { label 'maven-jdk11' }      // one agent: Sonar sees the compiled classes
            options { timeout(time: 15, unit: 'MINUTES') }
            steps {
                script {
                    env.GIT_SHA = env.GIT_COMMIT.substring(0, 12)
                    env.IMAGE   = "registry.example.com/wfm/erp-integration:${env.GIT_SHA}"
                }
                sh 'mvn -B clean verify -Pci -pl app -am'   // app only: ~450 unit tests, JaCoCo check
                script {
                    if (env.BRANCH_NAME == 'develop') {
                        withSonarQubeEnv('sonar') { sh 'mvn -B sonar:sonar -pl app' }
                        timeout(time: 5, unit: 'MINUTES') {
                            waitForQualityGate abortPipeline: true
                        }
                    }
                }
                stash name: 'app', includes: 'app/target/*.jar, Dockerfile'
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: 'app/target/surefire-reports/*.xml'
                    jacoco execPattern: 'app/target/jacoco.exec'
                }
            }
        }
        stage('Image') {
            when {
                beforeAgent true                       // skip before taking an agent
                branch 'develop'
            }
            agent { label 'docker' }
            options { timeout(time: 10, unit: 'MINUTES') }
            steps {
                unstash 'app'                          // the jar that passed the unit tests
                withCredentials([usernamePassword(credentialsId: 'registry-push',
                        usernameVariable: 'REG_USER', passwordVariable: 'REG_PASS')]) {
                    sh '''
                      echo "$REG_PASS" | docker login registry.example.com -u "$REG_USER" --password-stdin
                      if docker manifest inspect "$IMAGE" > /dev/null 2>&1; then
                        echo "Image for this commit exists; reusing it"   # nightly, same SHA
                      else
                        docker build -t "$IMAGE" .      # Dockerfile copies app/target/*.jar
                        docker push "$IMAGE"
                      fi
                    '''
                }
            }
        }
        stage('Deploy QA and API regression') {
            when {
                beforeAgent true
                branch 'develop'
            }
            agent { label 'maven-jdk11' }              // fresh checkout: api-tests module
            steps {
                script {
                    // the cron build is found by its trigger cause and adds the nightly tag
                    boolean nightly = !currentBuild.getBuildCauses(
                        'hudson.triggers.TimerTrigger$TimerTriggerCause').isEmpty()
                    env.TEST_GROUPS = nightly ? 'merge,nightly' : 'merge'
                    int testMinutes = nightly ? 60 : 15

                    lock('wfm-erp-qa') {               // also guards QA from other jobs
                        timeout(time: 5, unit: 'MINUTES') {
                            withCredentials([string(credentialsId: 'qa-deploy-token', variable: 'DEPLOY_TOKEN')]) {
                                sh './deploy/deploy-qa.sh "$IMAGE"'   // [CONFIRM: script, Helm or Ansible]
                            }
                        }
                        // health UP *and* /actuator/info shows this commit (git.commit.id)
                        sh './deploy/wait-version.sh https://qa.example.com "$GIT_SHA" 300'
                        timeout(time: testMinutes, unit: 'MINUTES') {
                            withCredentials([usernamePassword(credentialsId: 'qa-api-client',
                                    usernameVariable: 'CLIENT_ID', passwordVariable: 'CLIENT_SECRET')]) {
                                sh '''mvn -B -pl api-tests -Papi-tests verify \
                                      -Dgroups="$TEST_GROUPS" -DexcludedGroups=quarantine \
                                      -DbaseUrl=https://qa.example.com'''
                            }
                        }
                    }
                }
            }
            post {
                always {
                    junit allowEmptyResults: true,
                          testResults: 'api-tests/target/failsafe-reports/*.xml'   // ~180 tests
                }
            }
        }
    }
    post {
        failure {
            // [CONFIRM channel: email or Teams]
            emailext subject: "FAILED: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                     body: "${env.BUILD_URL}", recipientProviders: [culprits(), developers()]
        }
    }
}
```

The commit check needs one plugin in `app/pom.xml` (version and the `revision` goal come from the Spring Boot 2.5 parent):

```xml
<plugin>
  <groupId>pl.project13.maven</groupId>
  <artifactId>git-commit-id-plugin</artifactId>
  <configuration>
    <abbrevLength>12</abbrevLength>   <!-- same length as GIT_SHA and the image tag -->
  </configuration>
</plugin>
```

And in `application.properties`: `management.endpoints.web.exposure.include=health,info`. Spring Boot 2.5 no longer exposes `info` over HTTP by default, and with Spring Security it needs an explicit permit in the security config.

Notes:

- **Module layout.** The root POM has `<packaging>pom</packaging>` and two modules. `app` builds the service jar and runs the unit tests. `api-tests` holds the REST Assured tests, with Failsafe bound only in its `api-tests` profile. Stage 1 builds `-pl app -am`, so it never runs them. The API tests are their own module, run only after the QA deploy.
- **`agent none` at the top**, with an agent per stage. Each stage-level agent gets a fresh checkout, with no `target/` folder.
- **Getting the build output to later stages.** Build and Sonar run in one stage on one agent, so Sonar sees the compiled classes and the JaCoCo report. The jar (`app/target/*.jar`) is passed to the Docker stage with `stash` / `unstash`. So the image holds the same jar the unit tests ran on. The API test stage needs only the `api-tests` source, which its own checkout gives it.
- **PR builds** run only the first stage, without Sonar (the `develop` checks are skipped).
- **Nightly run.** The cron build is found by its trigger cause (`TimerTrigger`) and adds the nightly tag: `-Dgroups=merge,nightly`. It adds large imports (a full-week volume file for the test tenant) and slower edge cases. It gets a 60-minute test timeout instead of 15.
- **"Every merge" with `disableConcurrentBuilds()`.** Jenkins keeps one running build and one queued build per branch. If more merges land during a run, they all fold into one queued build. That build tests the newest commit, which holds all of them. So every merge is covered by a run, but not every merge gets its own run.
- **Why a lock as well.** `disableConcurrentBuilds()` only stops two builds of the same branch. The `lock` also guards QA from other jobs that touch it, such as a hotfix branch build or a QA data reload **[CONFIRM]**.
- **Image tag = commit SHA.** Branch names like `release/1.4` are not valid Docker tags, and a build number can't be found from a release commit. The release job promotes the image for its release commit.
- **Nightly run on an unchanged commit.** If nothing merged that day, the nightly build has the same SHA. The Image stage checks the registry first and reuses the existing image. So one commit has one image digest, and a registry with immutable tags doesn't reject the push.
- **`beforeAgent true`.** The `when` is checked before an agent is taken. So a PR build does not grab a Docker or Maven agent (and a checkout) only to skip the stage.
- **Timeouts.** Stage 1 has 15 minutes, Image 10, the deploy 5, the version wait 5 (300 s), and the tests 15 on a merge or 60 at night. The outer 120 minutes includes any wait for the QA lock. Worst nightly case: 15 + 10 + 5 + 5 + 60 = 95 minutes, plus the lock wait.
- **Quarantine.** `-DexcludedGroups=quarantine` drops a quarantined test even if it still has the `merge` tag.
- **`substring(0, 12)`, not `take(12)`.** Both work in plain Groovy. In the pipeline sandbox, some Groovy extension methods need script approval, so the plain Java method is the safe choice.
- **"Is the new build live?"** During a rolling deploy, an old pod can still answer UP. So `wait-version.sh` also polls `/actuator/info` until `git.commit.id` equals this build's 12-character SHA. The commit comes from `git.properties`, written at build time by the git-commit-id Maven plugin. Spring Boot shows the short ID there by default (7 characters unless set), so `abbrevLength` is 12 on both sides. The build-info goal would only add the version and build time.
- **`junit allowEmptyResults: true`.** If the deploy fails, there are no API test reports. Without this flag, `junit` would add a second error and hide the real one.
- **What fails a build:** a compile error, any failing unit or API test, the JaCoCo `check` goal (line coverage on the service packages, threshold **[CONFIRM]**, set in the `ci` Maven profile, not in the Jenkinsfile), a red Sonar quality gate, a failed deploy or version check, or a stage timeout.
- **Why no Sonar on PRs.** Speed. Also, SonarQube Community Edition had no branch or PR analysis in 2021 **[CONFIRM edition]**. PR builds still run unit tests and the coverage check.
- **Staging promotion:** a separate job on release branches, re-using the same image **[CONFIRM whether it had an `input` approval step]**. It does not rebuild.
- **Production:** DevOps deploys the same image after a change request. The change request links the Jenkins run, the test report and the Sonar result.
- **Secrets:** only via `withCredentials` from the Jenkins credentials store. Jenkins masks the values in the console log. Nothing secret is in the Jenkinsfile or the repo.

Time per merge run (model, adds up to ~15 min, N17):

| Step | Minutes |
|---|---|
| Checkout and compile | 1 |
| ~450 unit tests + JaCoCo | 3 |
| Sonar upload (~1) + quality gate wait (~1) | 2 |
| Stash, Docker build and push | 1.5 |
| Deploy to QA + wait for the new version | 2.5 |
| ~180 REST Assured tests | 4 |
| Reports and notification | 1 |
| **Total** | **15** |

API test timing: 4 minutes for 180 tests is about 1.3 s each on average (240 s / 180). About 40 import tests wait for the worker and take about 3 s each (~120 s). The other ~140 are simple calls at under a second each (~120 s). Tests run one at a time.

### 3.9 The API tests (REST Assured sketch)

```java
@Tag("merge")
class VolumeDriverImportIT extends ApiTestBase {     // base gets a token and sets baseUrl

    @Test
    void badRowIsReportedAndGoodRowsAreSaved() {
        String store = testData.newStore("RUN-" + runId);   // unique prefix per build

        String jobId =
            given().spec(authSpec())
                   .header("Idempotency-Key", UUID.randomUUID().toString())
                   .contentType(ContentType.JSON)
                   .body(VolumeFixtures.twoRows(store, "ST-UNKNOWN"))
            .when().post("/v1/volume-drivers/batch")
            .then().statusCode(202)
                   .header("Location", containsString("/v1/import-jobs/"))
                   .extract().path("jobId");

        await().atMost(Duration.ofSeconds(60)).pollInterval(Duration.ofMillis(500))
               .until(() -> jobStatus(jobId), is("COMPLETED_WITH_ERRORS"));

        given().spec(authSpec())
        .when().get("/v1/import-jobs/{id}/errors", jobId)
        .then().statusCode(200)
               .body("totalErrors", equalTo(1))
               .body("errors[0].row", equalTo(2))
               .body("errors[0].code", equalTo("UNKNOWN_ORG_UNIT"));
    }
}
```

Split of the ~180 API tests (model):

| Area | Tests |
|---|---|
| Employees (upsert, batch, read, validation) | 45 |
| Org units (hierarchy, effective dates) | 25 |
| Volume drivers (intervals, DST, ranges) | 35 |
| Timecards (paging, snapshot, acknowledgement) | 40 |
| Import jobs (status, errors, retries, caps) | 20 |
| Security (missing token, wrong scope, other tenant) | 15 |
| **Total** | **180** |

Who wrote them: about 130 by me and about 50 by QA, mostly edge cases (N17) **[CONFIRM]**. I set up the test project, the base class and the data helpers.

Test data rules:

- Every test makes its own data, with the prefix `RUN-<build number>-`. Tests never depend on each other or on order.
- Async checks use Awaitility with a time limit, never `Thread.sleep`.
- One QA test tenant, sized like the client (N19), holds the big reference data. It is loaded once and only read by tests.
- A nightly cleanup deletes rows with a `RUN-` prefix older than 2 days.
- A flaky test is tagged `quarantine` (the run excludes that tag with `-DexcludedGroups=quarantine`) and gets a ticket to fix in the same sprint. The rule: a test that fails twice in a week with no code cause goes to quarantine. We chose not to auto-retry failed tests, because retries hide real timing bugs.

### 3.10 Security

- **Tokens.** Clients get an OAuth 2.0 token through the gateway. The service is a Spring Security resource server and checks the JWT (signature, issuer, expiry) **[CONFIRM: whether the gateway or the service did the JWT check, or both]**.
- **Scopes or roles per resource and verb,** one pattern: `wfm.<resource>.<read|write>`, for example `wfm.employees.write`, `wfm.volume-drivers.write`, `wfm.timecards.read`. The payroll client can read timecards but cannot write employees. ION API authorized apps usually grant access per app and role, so this may have been roles, not fine-grained OAuth scopes **[CONFIRM]**.
- **Tenant: checked at the gateway, taken from the token in the service.** On the ION API Gateway, the tenant is in the URL path, and the gateway checks it against the token. A mismatch is rejected there. Inside the service, we take the tenant only from the token claim, not from the path or the body **[CONFIRM whether the service saw the client's JWT or gateway-added headers]**. Every query has `tenant_id = ?`. A security test calls with tenant A's token and asks for tenant B's job ID. It must get 404, not 403, so it does not even confirm the ID exists.
- **PII.** Employee rows hold names, work email, job code, hire and termination dates, and hourly rate for labor cost **[CONFIRM]**. No bank details or national IDs in WFM **[CONFIRM]**. Logs hold only external IDs and job IDs. Validation errors never echo field values back.
- **Transport:** HTTPS only, at the gateway and inside **[CONFIRM]**.
- **Rate limits** at the gateway per client **[CONFIRM values]**. The service also caps batch size (10,000 rows) and request size.
- **Pipeline secrets** only in the Jenkins credentials store.

### 3.11 Deploy and run

- One Docker image per commit, tagged with the git commit SHA. The same image moves QA → staging → production.
- Spring Boot Actuator `/actuator/health` for readiness, and `/actuator/info` for the commit (`git.properties`). The deploy waits for both.
- Config per environment (database, token issuer, gateway URL) from environment variables and the config store **[CONFIRM]**.
- Logs in JSON with a request ID, so a client's job ID can be traced from the gateway to the worker.
- Dashboards for job counts by status, error rate per tenant, and the age of the oldest queued job **[CONFIRM tool]**.
- **Timeline.** Late Aug–Sep 2021: first version built. Mid-Sep to late Oct: about 3 sprints released by hand (the "before" window) **[CONFIRM]**. Late Oct: pipeline live. Nov to mid-Dec: 3 sprints measured (the "after" window). The pipeline deployed only to our test environments (QA, and staging through a release job **[CONFIRM]**), so the client's holiday change freeze (mid-Nov to early Jan) did not stop it. The client pilot of the APIs started in January 2022, after the freeze **[CONFIRM]**.
- During the pilot, the old nightly CSV path stayed available as a fallback for one pay cycle **[CONFIRM]**.
- **Client testing** was against a client test environment, not our internal QA, which is redeployed about 25 times a sprint and holds `RUN-` test data **[CONFIRM which environment]**.

---

## 4. Question bank with spoken answers

> **Safe mode:** concept answers here (REST rules, Jenkins features, design reasons) are safe. Any answer with **[CONFIRM]**, an exact count beyond overview 0.3, or a story about a specific event is not safe yet. For those, use the SAFE MODE answers at the top of this file.

### A. Basics

**A1. What does Infor WFM do, in one breath?**
"It forecasts how much work each store will have. It turns that into staff needs per 15 minutes. Then it builds schedules and tracks worked time. And it sends approved hours to payroll."

**A2. Why does WFM need ERP data at all?**
"WFM can't schedule people it doesn't know about. Employees, stores and departments live in the ERP or HR system. Sales numbers drive the forecast. So WFM is downstream of the ERP for master data, and upstream of payroll for hours."

**A3. What is a volume driver?**
"It is the thing that creates work in a store. For example, sales dollars or the number of transactions in a 15-minute interval. The forecast predicts it, and labor standards turn it into staff."

**A4. What is a timecard here?**
"Approved worked hours for one employee on one work date, split by pay code. Pay codes are things like regular, overtime or a night premium. Payroll turns those into money."

**A5. What does 'RESTful' mean to you?**
"Resources with clear URLs, standard HTTP verbs with their normal meaning, status codes that tell the truth, and no server session between calls. Each request carries its own token."

### B. REST design

**B1. Why `PUT` for one employee and not `POST`?**
"The ERP already has its own employee ID. So the client knows the URL. `PUT` means 'make it look like this', and doing it twice gives the same result. That makes retries safe without any extra key."

**B2. Which status codes did you use?**
"For success: 200 for a read or an update. 201 when something new was created. 202 when a batch was accepted for later.

For client errors: 400 for a bad request, and 413 for a body that is too large. 401 for no valid token, 403 for a missing scope. 404 when not found, including another tenant's IDs.

Two special ones. 422 for an idempotency key reused with a different body, or an acknowledgement whose counts don't match. 409 for an export already acknowledged with different counts, or a new export while one is still open. 429 came from the gateway's rate limit."

**B3. Why 202 for batches?**
"A big batch can take seconds or minutes. Holding the HTTP call open that long breaks on timeouts and proxies. With 202, the client gets a job ID at once. The `Location` header points to the job. The client checks back."

**B4. Why not 207 Multi-Status for partial success?**
"207 fits a synchronous answer with many results. Our batches were async, so at the time of the response we didn't know row results yet. The job's error list gives the same detail later, with paging."

**B5. How did you do pagination?**
"Two kinds. Small lists, like row errors, use simple page and size. Timecards use a cursor. A cursor is a token that means 'continue after this key'. It stays fast on deep pages and doesn't skip rows when data changes."

**B6. How did you handle errors?**
"One format everywhere: problem details from RFC 7807, with `application/problem+json`. It has a type, a title, the status and a detail. For validation, we added a list of fields and reasons. Clients could write one error handler for every endpoint."

**B7. How did you document the API?**
"With springdoc-openapi. It builds an OpenAPI 3 spec from the controllers and annotations. Client IT tried calls on the Swagger page in a client test environment, not our internal QA [CONFIRM]. The spec was also the contract we checked in review."

**B8. Why no DELETE?**
"In HR and payroll, records rarely disappear. An employee is terminated with a date. A store is closed with an end date. History must stay, because past timecards point to them. So 'delete' became a status change."

**B9. How did you keep the API backward compatible?**
"Add, don't change. New optional fields were fine. Renaming or removing a field, or changing a meaning, would need `/v2`. Clients were told to ignore unknown fields."

### C. Batches, async jobs and ION

**C1. Why REST instead of the nightly files?**
"Feedback. With files, a failure showed up the next morning, as a log line. With REST, the client knows in seconds if the request is valid. And they get each bad row with a reason. Reruns also became a normal API call, not a manual job."

**C2. Infor has ION and BODs. Why not use those?**
"ION is Infor's message layer. BODs are XML messages with a noun and a verb, and they work well between Infor products. This client's systems were not all Infor products [CONFIRM], and their IT team preferred plain REST and JSON. The architects made that call. ION can also call REST APIs, so the two can sit together."

**C3. Why not streaming, like Kafka?**
"The client's systems were batch-based. They produced data at the end of a day or a pay period. A stream would need them to run a producer and handle offsets. REST batches matched how they worked. Inside our own platform, events went through Kafka later, in my outbox work."

**C4. How does the async job work?**
"The tech lead designed the job and lease pattern. I implemented the job service and the import worker for my resources, to that design. We save the job and its rows in one transaction, then answer 202. A worker claims the oldest queued job for that tenant and type, only if none is running, with a short lease. First it checks and maps every row, and writes nothing. If too many rows are bad, the job fails with nothing saved. Otherwise it saves the good rows in chunks and sets the final status."

**C5. What happens if the worker dies in the middle?**
"The job stays RUNNING, so the client doesn't see a half-done batch as done. The lease runs out and another worker picks the job up. It redoes the write pass. Every write is an upsert, so redoing rows is safe. The job may take longer, but the data ends up the same."

**C6. Why accept partial success?**
"For volume drivers, one bad interval should not block a week of good data. The forecast needs the good data on time. The client fixes the bad rows and sends only those again. But if too many rows fail, we stop the job. That usually means a wrong file, not bad rows."

**C7. Explain the Idempotency-Key.**
"The client sends a unique key with each batch POST. We store the key with a hash of the body and the job ID. Same key and same body: we return the same job, and nothing runs twice. Same key with a different body: 422, because that is a client bug. We followed the IETF draft's idea."

### D. Data, mapping and time

**D1. What data types moved through the API?**
"Master data, like employees and org units. Time series, like volume drivers per 15 minutes. And transactions, like approved timecards. Each has a different size and a different rhythm."

**D2. What format?**
"JSON over HTTPS. Dates as ISO 8601 with an offset. Money and hours as decimals, never floats. Enums like `SALES` and `TRANSACTIONS` as strings."

**D3. Why decimals and not doubles?**
"A double can't store most decimal fractions exactly. 7.1 hours could become 7.0999999. Payroll needs exact values. So we used `BigDecimal` in Java and decimal columns in the database."

**D4. How did you handle pay code mapping?**
"Each client has its own pay codes. We kept a mapping table per tenant, from WFM codes to the client's codes. If a timecard had a code with no mapping, that record was held and reported before the payroll cutoff. Never sent with a guess."

**D5. How did you handle time zones?**
"Each store has a time zone, like `America/Chicago`. We stored interval times in UTC, plus the store's local work date. Timecards are grouped by the local work date, because that is how payroll and labor law see a day."

**D6. What about daylight saving?**
"A fall-back day has 25 hours, so 100 intervals. A spring-forward day has 23 hours, so 92. Validation checks that each time and offset is real for that store. I had already fixed a daylight-saving bug in forecasting, so I added tests for both days."

**D7. What PII was in the data?**
"Names, work email, job codes, hire and end dates, and hourly rate for labor cost [CONFIRM]. No bank details or national IDs in WFM [CONFIRM]. We kept PII out of logs. Logs used external IDs and job IDs only."

**D8. What if the ERP sends an employee before their store exists?**
"That row fails with 'unknown org unit'. The client sends org units first in their daily order. And inside one org-unit batch, we sort parents first, so a department can point to a store in the same batch."

### E. Jenkins and CI/CD

**E1. What is a multibranch pipeline?**
"Jenkins scans the repo and makes a job for each branch and pull request that has a Jenkinsfile. So feature branches and PRs get builds without anyone setting up jobs by hand."

**E2. What fails the build?**
"A compile error, a failing unit or API test, the coverage rule, a red quality gate, a failed deploy or version check, or a timeout. All of these stop the merge from being called 'green'."

**E3. How did the Sonar quality gate work in Jenkins?**
"A quality gate is a set of pass or fail rules for code quality, like coverage and new bugs. `withSonarQubeEnv` runs the analysis. Then `waitForQualityGate` waits for SonarQube's verdict. SonarQube calls back through a webhook. If the gate is red, the pipeline stops. Without the webhook, that step only times out, so it matters."

**E4. How did you handle credentials?**
"Only through the Jenkins credentials store, with `withCredentials`. The values are injected as environment variables for one block, and Jenkins masks them in logs. Nothing secret was in the Jenkinsfile or the repo."

**E5. What if two merges deploy to QA at once?**
"They would test each other's build. Jenkins runs one build of the branch at a time, and a waiting merge is folded into the next run. The deploy and API test stage also takes a lock on QA, because other jobs can touch QA too. With about 25 merges a sprint, the wait was short."

**E6. Did you use parallel stages?**
"Some steps could run side by side, like the Sonar check and the image build. But the API tests need the deploy, and the deploy needs the image. So the long path is a chain. Most of the speed came from moving slow tests to the nightly run."

**E7. Who owned Jenkins?**
"DevOps owned the Jenkins servers, agents, plugins and the production deploys. I owned the Jenkinsfile for this service: the stages, the test steps and the QA deploy step."

**E8. How was staging promoted?**
"A release-branch job promoted the same image that passed QA. It did not rebuild. I think it had an approval step: Jenkins pauses with an `input` step, and only a named group can approve [CONFIRM]. Safe fallback: 'Production went through DevOps with a change request. I owned the stages up to QA.'"

**E9. Why the same image everywhere?**
"If you rebuild for production, you ship something you didn't test. One image, tagged once, moving through QA, staging and production, means the tested thing is the shipped thing."

### F. Testing

**F1. Describe your testing pyramid.**
"Many fast unit tests at the bottom, about 450, with JUnit 5 and Mockito. Then Spring slice tests for controllers and repositories. Then about 180 API tests with REST Assured against a real QA deploy. At the top, a small amount of manual exploratory testing on new endpoints."

**F2. Why REST Assured?**
"It is Java, so it fits the team. Its `given / when / then` style reads like the API contract. It checks status codes, headers and JSON paths easily. And it can validate against a JSON schema."

**F3. How did you keep the merge suite near 15 minutes?**
"Each test makes small data. No sleeps: async checks use polling with a time limit. Large imports and slow edge cases run nightly. And we watched the slowest tests in the report and fixed them."

**F4. How did you handle flaky tests?**
"A flaky test was tagged 'quarantine', so it left the merge run, and it got a ticket for the same sprint. We didn't auto-retry. Retries hide timing bugs, and timing bugs are exactly what async jobs have."

**F5. How did you set up and clean test data in QA?**
"Each test creates its own data with a prefix like `RUN-` plus the build number. Tests never share records or depend on order. A large reference tenant, sized like the client, is loaded once and only read. A nightly job deletes old `RUN-` rows."

**F6. How do you test an async endpoint?**
"Post the batch, check for 202 and a job ID. Then poll the job until it finishes, with a time limit, using Awaitility. Then check the counts and the error list. The test fails clearly if the job never finishes."

**F7. Did you have contract tests with the client?**
"Not at first. The OpenAPI spec was the contract, and client IT tested in their own test environment [CONFIRM]. If I did it again, I'd add consumer contract tests earlier, so a change on either side is caught before QA."

**F8. What did unit tests cover vs. API tests?**
"Unit tests covered rules: validation, mapping, time zones, idempotency logic. API tests covered the real wiring: security, serialization, the database, the async worker and the error format. Same rule, different layer, different bugs."

### G. Reliability and payroll deadlines

**G1. What is the payroll cutoff, and why does it matter?**
"Payroll has a fixed time to calculate pay after the period ends. If our hours are late or wrong, people get paid late or wrong. So the timecard export is the one with no slack. [CONFIRM the client's cutoff time]"

**G2. What happens if a payroll export fails halfway?**
"Payroll reads again from its last cursor. Reads don't change anything, so that's safe. The export only counts as done after payroll confirms the record count and total hours. If no confirmation arrives before the cutoff, support gets an alert."

**G3. Why a snapshot for the export?**
"Managers can approve timecards while payroll is reading. Without a snapshot, page 300 could shift and a row could be skipped or read twice. So payroll first creates the export with a POST. That fixes the set of records. Later approvals go into the next export."

**G4. What if a timecard changes after export?**
"Each employee's work day has an ID and a version. The fix goes out in the next export: the whole day again, with a higher version, marked as a correction. Payroll replaces the old lines and pays the difference. If a pay code goes away, the new version simply doesn't have it. If the whole day goes away, it comes as a void with zero hours, so payroll reverses it. The exported period is not changed in place. The client's exact payroll rule is [CONFIRM]."

**G5. How did you protect the service from a client sending too much?**
"Rate limits at the gateway [CONFIRM], a batch cap of 10,000 rows, and a request size cap with a 413 answer. Jobs are queued, so a burst becomes a longer queue, not a crash."

**G6. What did you monitor?**
"Jobs by status, error rate per tenant, the age of the oldest queued job, and unacknowledged exports near the cutoff. Old jobs and missing acknowledgements were the two alarms that mattered. [CONFIRM tool]"

### H. Scale and performance

**H1. How fast were imports?**
"I don't want to give an exact rate I can't back up. The design choices were JDBC batches of 1,000 rows, one transaction per chunk, and indexes on the natural keys. That kept a daily volume file to minutes, not hours."

**H2. Why JDBC batching instead of JPA `saveAll`?**
"JPA does a lot per entity: dirty checks, events, and sometimes a select before each insert. For hundreds of thousands of simple rows, a plain batched upsert is much faster and uses less memory. We still used JPA for small, rich objects."

**H3. Which indexes mattered?**
"A unique index on tenant plus external ID for employees and org units. For volume drivers, tenant plus store plus driver plus interval start. For timecards, tenant plus pay period plus status plus the cursor key. Each matched a real query."

**H4. What does deep offset pagination cost?**
"With `OFFSET 500000`, the database still walks past 500,000 rows to find the page. It gets slower each page. A cursor jumps straight to 'after this key' with the index. For about 700 pages of timecards, that difference is big."

**H5. How did the service scale?**
"The API layer is stateless, so more pods means more throughput. The workers share a job table with leases, so more pods also means more workers. The database was the real limit, so we sized batches to be kind to it."

### I. Security

**I1. How did clients authenticate?**
"OAuth 2.0. The client gets a token through the company's API gateway and sends it as a bearer token. The gateway checks it and routes the call. In Infor's platform, that is the ION API Gateway, with an authorized app for each client. [CONFIRM]"

**I2. How did you use scopes?**
"One scope or role per resource and action, in one pattern. For example, `wfm.timecards.read` or `wfm.employees.write`. The payroll client can read timecards but can't change employees. In Spring, each endpoint has a `hasAuthority` check. Whether these were OAuth scopes or gateway roles is [CONFIRM]."

**I3. How did you keep tenants apart?**
"At the gateway, the tenant is in the URL, and the gateway checks it against the token. Inside the service, we take the tenant only from the token, not from the path or body. Every query filters by tenant. And a test calls with tenant A's token for tenant B's data. It must get 404."

**I4. How did you keep PII out of logs?**
"Log IDs, not people. We logged external IDs, job IDs and counts. Error messages name the field, not the value. And request bodies were not logged."

### J. Requirements and stakeholders

**J1. Who were the stakeholders?**
"The client's IT team, who called the APIs. The client's payroll team, who needed timecards on time. Our integration architect and tech lead, who owned the contract. QA, who tested it. And DevOps, who ran Jenkins and production."

**J2. How were requirements agreed?**
"The architect and tech lead met with client IT and wrote the contract as an OpenAPI draft. I turned it into code and kept the spec in the repo. Changes went through review with the architect. [CONFIRM]"

**J3. What was the hardest requirement?**
"Row-level errors. 'The file failed' was not enough for the client. They wanted the row, the field and a reason they could act on. That shaped the whole async job design."

**J4. What was out of scope?**
"Real-time sync, deletes, and any bank or tax data. Also any UI, and uploads of very large files. Client IT used the Swagger page in their test environment and their own tools [CONFIRM]."

### K. Deadlines

**K1. What was the deadline?**
"The APIs and pipeline had to be ready by December. The client's holiday change freeze ran from mid-November to early January. So the client pilot started in January 2022, after the freeze, next to the files [CONFIRM]. Our pipeline only deployed to our test environments (QA, and staging through a release job [CONFIRM]), so the freeze did not stop our work. Safe fallback: 'When the client started using the APIs was the client's call.'"

**K2. How did you plan to it?**
"Backward from the pilot date. Contract first. Then employees and org units, since everything else depends on them. Then volume drivers, then timecards, which had the strictest checks. The pipeline stages grew alongside."

**K3. What did you cut to make it?**
"Nice-to-haves. For example, an endpoint to list all import jobs, and some extra query options on volume drivers. Clients kept their own job IDs, so they could live without the list. Those came after. We didn't cut tests or the error format."

### L. Team

**L1. Who was on the team?**
"About six developers, two QA engineers, a tech lead who was my mentor, an integration architect, and DevOps as a separate team. I was an associate, so I owned clear slices and got reviews on everything."

**L2. How did code review work?**
"Pull requests in Git, with at least one senior reviewer. The PR build had to be green before merge. For API changes, the architect also checked the spec diff."

**L3. How did you work with QA?**
"I set up the API test project and wrote most of the tests. QA wrote the rest, mostly edge cases, in the same project. If I give a number, it is about 130 of the 180 [CONFIRM]. That way QA spent time on new risks, not on re-checking old ones by hand."

### M. Behavioral (decisions, not invented incidents)

**M1. Tell me about a trade-off you made.**
"Partial success for batches. Rejecting the whole batch is simpler. But one bad row would block a week of good forecast data. So we saved good rows and listed bad ones, with a cap: if too many rows fail, the job stops."

**M2. Tell me about influencing without authority.**
"I wanted API tests on every merge. People worried it would slow merges. I kept the merge run to about 15 minutes, and moved slow tests to a nightly run. Then the concern went away."

**M3. Tell me about learning something fast.**
"I hadn't written a Jenkinsfile before. I read the declarative syntax docs, built a small pipeline on a test repo, and then moved stage by stage: build, tests, image, deploy, API tests. Each stage worked before I added the next."

**M4. Tell me about ownership.**
"I wrote a short runbook for the import jobs. How to read a job's errors, how to find a stuck job, and how to re-run one safely. Support could answer most client questions without a developer."

**M5. A time you disagreed?**
"I'd rather not tell a story I can't back up in detail. A design example: I preferred cursor paging for timecards over simple page numbers. Page numbers were easier for clients. I proposed cursors in review, with a quick measurement of deep pages. The tech lead agreed. We used cursors for timecards and page numbers for small lists."

**M6. What would you do differently?**
"Add consumer contract tests early. And publish the release-effort numbers every sprint, not only once. Then the improvement is visible over time, not just at one point."

### N. Hard follow-ups on the bullet

**N1. "Halving manual release effort": from what to what?**
"About 16 person-hours a sprint to about 8. Before: build and package 2, deploy to QA 2, manual Postman regression 7, fix and redeploy 2, release notes and sign-off 2, prod handoff to DevOps 1. After: review pipeline results 1, exploratory tests on new endpoints 4, release notes and sign-off 2, prod handoff to DevOps 1."

**N2. What was not counted?**
"Feature development and code review, before and after. Also the pipeline's machine time. Only human time on the release checklist."

**N3. Three sprints is a small sample. Why trust it?**
"It is small, so I say 'about half'. But the change was big and steady. The manual regression line went away, and it was the biggest line. A small sample can't prove 50.0%, but it shows the size of the change."

**N4. Isn't this just shifting work to writing tests?**
"Partly, yes. Writing the API tests took time, and that was feature work, not release work. But that time is spent once. The manual checks were spent every sprint, and they repeated the same clicks. Fix time didn't vanish either. Failures are now caught at merge, and that fix time sits in feature work, which we didn't count on either side. That's why I only claim release-checklist time."

**N5. Why is 'after' still 8 hours? Why not zero?**
"Some release work needs a person. Looking at new endpoints with fresh eyes. Writing release notes. Signing off. And the prod handoff to DevOps. Automation removed the repeated part, not the judgment part."

**N6. The prod handoff to DevOps is 1 hour before and after. Did it change?**
"The time stayed about the same, about 1 hour. It got more useful, though. The change request now links the pipeline run, the test report and the Sonar result. Before, someone attached the Postman results by hand. [CONFIRM]"

**N7. What exactly is in the 180 tests?**
"API tests across the resources: employees, org units, volume drivers, timecards and import jobs, plus security tests. They run against a fresh deploy in QA. It is not UI testing, and it is not other teams' services."

**N8. How do you know the tests catch real bugs?**
"They check behavior that clients rely on: status codes, error formats, row errors, paging and tenant isolation. A failed merge run stops the change before QA people see it. I don't have a count of bugs caught that I can back up."

**N9. 15 minutes for 180 tests sounds slow.**
"The 180 tests are only about 4 of the 15 minutes. That is about a second each on average. Simple reads take well under a second. The async import tests take a few seconds each, because they wait for the worker. The rest of the 15 minutes is build, unit tests, the quality gate, the image and the deploy."

**N10. 25 merges a sprint, 15 minutes each. Did that block people?**
"It was about six machine-hours a sprint for merges. Add the nightly runs and the short PR builds. That is cheap next to 8 person-hours. A merge sometimes waited a few minutes for the run before it. Developers kept working while it ran. [CONFIRM]"

### O. Future and improvements

**O1. What would you add next?**
"Consumer contract tests with the client. Webhooks or events so the client doesn't have to poll job status. And dashboards for the client's own import health."

**O2. Would you move to events or ION later?**
"For Infor products, sending BODs through ION makes sense, because they already speak it. For this client, a webhook when a job finishes would remove polling. The REST API would stay for master data."

**O3. How would you make the pipeline faster?**
"Cache Maven dependencies on the agents. Run Sonar and the image build in parallel. Split the API tests across threads by resource. And keep moving anything slow to the nightly run."

### P. Bar-raiser follow-ups (round 1)

**P1. "Your GET creates an export. Isn't that a side effect?"**
"It would be, so the export is created with a POST. Payroll posts the pay period and gets an export ID. Then GET only reads pages of that export. Posting the same period twice returns the same open export, so a retry is safe."

**P2. "Payroll pulled a timecard, then a manager fixed it. What does payroll receive? How does it not double-pay?"**
"Each employee's work day has a stable timecard ID and a version. The fix comes in the next export: the whole day again, same ID, version 2, marked as a correction. Payroll replaces version 1 and pays only the difference. If a pay code goes away, version 2 doesn't have it, so payroll reverses it; a removed day comes as a void with zero hours. The exported period is not changed in place. Whether the client wanted that or a reversal line plus a new line is [CONFIRM]."

**P3. "The worker crashed after 6 of 10 chunks. What does the client see? What's in the database?"**
"The client sees RUNNING, not COMPLETED. The database has 6 chunks of good rows. The lease runs out, and another worker redoes the write pass. Upserts make the first 6 chunks safe to write again. Error rows are keyed by job, row number and field, so nothing is counted twice."

**P4. "A client sends a 2 GB file."**
"The gateway answers 413, too large. We asked for calls of about ten thousand rows, which is around a megabyte. Each call has its own idempotency key, so only a failed call is resent. For truly big files, the right design is an upload to object storage and a streaming worker. Daily volume was only about 22 calls, so that was out of scope."

**P5. "Two batches for the same employee are processed out of order."**
"That could overwrite new data with old. So the claim takes the oldest queued job for that tenant and type, and only if none is running. A unique index on running jobs makes the race safe. The next one waits in the queue. Another way is to carry the ERP's last-modified time and skip older rows in the upsert."

**P6. "Why REST and not ION BODs, given you were at Infor?"**
"The client's systems were not all Infor products [CONFIRM], and their IT team preferred plain REST and JSON. The architects made that call. ION can call REST APIs, so the two can sit together. The cost: we didn't get ION's monitoring and replay for free, so the service has its own job status. Safe fallback: 'REST was easy for a non-Infor system to call.'"

**P7. "Three merges land in 10 minutes. How many regression runs?"**
"Two. One is already running, and one waits in the queue. Jenkins folds the waiting merges into that one queued build. It tests the newest commit, which holds both. So every merge is covered by a run, but not every merge gets its own run."

**P8. "How does your Docker stage get the jar built on another agent?"**
"Each stage agent starts with a clean checkout, so it wouldn't. The build stage stashes the jar, and the Docker stage unstashes it. Build and Sonar run in one stage on one agent, so Sonar sees the compiled classes. The image holds the same jar the unit tests ran on."

**P9. "How does the cron build know to run the nightly tests?"**
"It checks its own trigger cause. If the build was started by the timer, it adds the nightly tag to the test groups. It also gets a longer test timeout, 60 minutes instead of 15. A merge build runs only the merge tag."

**P10. "How do you know the API tests ran against the new build, not an old pod?"**
"During a rolling deploy, an old pod can still say it is healthy. So we didn't stop at the health check. The script also polls the info endpoint until it reports this build's commit. A Maven plugin writes the commit into a `git.properties` file, and both sides use the same 12-character ID. Only then do the tests start."

**P11. "What was your flaky-test rate, and how did you find flakes?"**
"I don't want to give a rate I can't back up. The rule was simple. A test that failed twice in a week with no code cause went to quarantine, with a ticket. We used polling with a time limit instead of sleeps, and unique data per run. That removed the usual causes."

**P12. "Who designed the job, lease and idempotency pattern?"**
"The tech lead designed it. I implemented it for my resources and tested it. One thing I proposed was cursor paging for timecards. I showed a quick measurement in review, and the tech lead agreed."

**P13. "You piloted a payroll integration with a US retailer in November and December?"**
"No. Retailers freeze changes over the holidays. We finished the APIs and pipeline by December, in our own test environments. The client pilot started in January 2022, after the freeze [CONFIRM]. Safe fallback: 'When the client started using the APIs was the client's call.'"

**P14. "What's in the coverage rule? What threshold?"**
"It is the JaCoCo check goal in the Maven CI profile. It checks line coverage on the service packages. If coverage drops below the threshold, `mvn verify` fails, so the build fails. The exact threshold is [CONFIRM]. Safe fallback: 'A minimum line coverage, set in the build file.'"

**P15. "Why PUT with full replacement? What if the ERP only sends changed fields?"**
"PUT means 'make it look like this'. A partial send would blank the missing fields. So the contract said the ERP always sends the full record. PATCH with JSON Merge Patch was the other option. The ERP could send full records easily, so nobody needed it."

**P16. "What does the idempotency key do if the first request is still being saved?"**
"The key and the job are saved in one transaction, with a unique index on tenant and key. If two requests race, one wins. The other reads the winner's job ID and gets the same answer. The draft allows a 409 there, but returning the same job was simpler for an async API. Keys expire after 24 hours [CONFIRM]."

**P17. "Why is Sonar only on the development branch, not on PRs?"**
"Mostly speed. Also, branch and PR analysis needed a paid SonarQube edition, and I think we had Community Edition [CONFIRM]. PR builds still ran the unit tests and the coverage check. So a PR could not lower coverage without failing."

**P18. "What if payroll sends the acknowledgement twice?"**
"Same export, same counts: 200 again, with the same result. Different counts from an export already acknowledged: 409. Counts that don't match the export at all: 422, and payroll re-reads. So a retry is safe."

**P19. "Your worker holds a 10-minute lease. What if a job takes 15?"**
"The worker renews the lease after every chunk, like a heartbeat. So a long job keeps its lease. Each chunk transaction first checks the lease token from this worker's claim. If another worker took over, that check updates nothing, the chunk rolls back, and the old worker stops."

**P20. "16 hours down to 8. Which lines went away and which were added?"** (cross review)
"Four lines went away: build 2, deploy 2, Postman regression 7, and fix and redeploy 2. That is 13 hours. Two lines were added: review pipeline results 1, and exploratory tests 4. That is 5 hours. Release notes and sign-off, 2, and the prod handoff to DevOps, 1, stayed on both sides. So 16 minus 13 plus 5 is 8."

**P21. "Your volume API takes 1.5 million rows a week. Your dashboard shows 650,000 numbers. How do they relate?"** (cross review)
"They are different stages of the same flow. 1.5 million is raw input: about 1,100 stores, 2 drivers, 96 intervals a day, 7 days. The forecast turns that into labor per department. The dashboard's number is labor output for one district: 40 stores, 8 departments, a week of intervals, and 3 series. These are model numbers [CONFIRM]."

**P22. "Your pay period ends November 13, 2021. What about the November 7 time change?"** (cross review)
"That day had 25 hours, so 100 intervals, and that week had 676, not 672. We store times in UTC plus the store's local work date. So a 10 p.m. to 6 a.m. shift that night counts as 9 paid hours, not 8. Arizona doesn't change clocks, so its stores stay at 672. Timecard tests covered both days."

### R. Fresh-interviewer follow-ups (round 2)

**R1. "Show me your module layout. Why doesn't `mvn verify` in stage 1 run the API tests?"**
"The root POM only lists two modules. `app` is the Spring Boot service, and `api-tests` holds the REST Assured tests. Stage 1 builds only `app`, with `-pl app -am`. Failsafe in `api-tests` runs only under its own profile. Only the deploy stage turns it on, after QA has the new build."

**R2. "Where does `/actuator/info` get the commit from?"**
"From a `git.properties` file. The git-commit-id Maven plugin writes it at build time, and Spring Boot shows it as `git.commit.id`. By default that is a short ID, so we set the plugin's short length to 12, the same as the image tag. The build-info file only gives the version and build time."

**R3. "Two workers grab two queued employee jobs for the same tenant at the same moment. What stops them?"**
"In the design, the claim takes the oldest queued job, and only if nothing for that tenant and type is running. A unique index on tenant and type, for running jobs only, backs it up. So if two workers race, only one can start a job for that key. The other gets zero rows and tries again. Whether that index was really in the database is [CONFIRM]. Safe fallback: 'Only one job per tenant and type ran at a time, so an older batch could not overwrite a newer one.'"

**R4. "A manager moves 8 regular hours to sick leave after export. What does payroll get?"**
"The next export sends that whole day again, as version 2. It has one line: 8 hours of sick pay. Payroll replaces version 1, so the regular hours are reversed and the sick hours are added. If the whole day was wrong, version 2 is a void with zero hours. The client's exact payroll rule is [CONFIRM]."

**R5. "Payroll creates the export for period 23 but never acknowledges it, then asks for period 24."**
"In the design, there is one open export per tenant. So the POST for period 24 gets a 409 that names the open export. That way two exports never hold the same days. Support gets an alert when an export is still open near the cutoff [CONFIRM channel]."

**R6. "Your old worker's lease was taken over in the middle of a chunk. Are its upserts committed?"**
"No. Each chunk transaction first renews the lease, using the token from that worker's claim. If someone else took the job, that update changes zero rows. Then the chunk is rolled back and the old worker stops. The token is new for every claim, so a restarted pod with the same name can't pass."

**R7. "Your nightly build rebuilt the image for the same commit. Is it still the tested image?"**
"It doesn't rebuild. The image stage checks the registry first. If an image for that commit already exists, it reuses it. So one commit has one image, and the nightly run tests the same image a merge run tested."

**R8. "Why does a PR build take a Docker agent?"**
"It shouldn't. Without `beforeAgent true`, Jenkins takes the stage's agent first and checks the `when` after. So the `when` blocks have `beforeAgent true`. A PR build then skips those stages without taking an agent."

**R9. "Is a premium-pay line from the billboard flow approved by a manager before payroll sees it?"**
"In the design, no. A rule creates it, so it is system-approved, and it carries the shift's work date. If it shows up after that period was exported, its day goes out in the next export as a new version, and the premium is a new row there [CONFIRM]. That flow started in 2022. Safe fallback: 'I'd need to check how the client approved those lines.'"

**R10. "What if the nightly run waits 30 minutes for the QA lock?"**
"The lock wait counts toward the outer 120-minute limit. The stage limits add up to about 95 minutes in the worst nightly case. So a 30-minute wait can push the run over, and it fails with a timeout. The team gets the failure notice. The next run tests the newest commit anyway."

**R11. "Why return 200 with the same export on a repeat POST, but 409 on a repeat acknowledgement with other counts?"**
"A repeat POST for the same period is the same request again, so it is a safe retry. Returning the same export is the honest answer. A repeat acknowledgement with other counts means payroll read something different. That must not be hidden, so it gets a 409 and someone looks."

**R12. "Compliance flags premium pay after payroll already exported that pay period. What does payroll see?"** (cross, bullet 1 → 3)
"In the design, the premium line is added to the WFM timecard for that day. So the day has changed since the last acknowledged export. The next export carries it, as a new version with the premium as a new row. The exported period is not edited, and the premium is paid in the next cycle [CONFIRM]. This flow started in 2022, after the APIs were live."

**R13. "In 2021 you used REST batches for the ERP. In 2022 you used Kafka between services. Why not events for the ERP too?"** (cross, bullets 1 and 3)
"The client's systems worked in batches, and they could call REST easily. Running a Kafka producer and tracking offsets would have been a big ask for their IT team. Inside our own platform, we owned both ends, so events fit there. The idea was the same both times. Save first, process later, and make retries safe."

**R14. "You used idempotency in both bullets. Compare the API's Idempotency-Key with the consumer's processed-event table."** (cross, bullets 1 and 3)
"Both save the key in the same transaction as the work. In the API, we save the client's key with a hash of the body and the job. The same key and body return the same job, and a different body gets 422. In the consumer, the event ID is saved with the change, and a repeat is skipped. The difference is who picks the key: the client picks the API key, and the event ID comes from the outbox row."

**R15. "On November 7 the 1:00 a.m. hour happens twice. How does a 1:30 a.m. volume row land? Does the forecast see 100 blocks?"** (cross, bullet 3 → 2)
"Each row carries its time with an offset. So 1:30 at minus five and 1:30 at minus six are two different rows. A time with no offset is rejected as a bad date-time, because it is ambiguous that night. We store UTC plus the store's local work date, so a Chicago store has 100 blocks that day. How the forecast treated the repeated hour is [CONFIRM]. Safe fallback: 'Every row has its own offset, so the repeated hour doesn't collide.'"

**R16. "You built a backend service in bullet 3. Why not add a rollup endpoint instead of Web Workers?"** (cross, bullets 3 and 4)
"The dashboard API belonged to another team, and their release was already planned. My service in bullet 3 was for integration, not reporting. Web Workers were the fix inside my scope. I wrote up a server-side rollup as a follow-up. Moving work to the server doesn't remove it."

---

## 5. Technical notes, decisions and trade-offs

### Components

| Component | Job |
|---|---|
| `wfm-erp-integration-service` *(made up)* | Spring Boot 2.5 service, Java 11, one Docker image |
| Resource controllers (employees, org units, volume drivers, timecards, import jobs) | Scope and tenant checks, envelope validation, 200/201/202 answers |
| `ImportJobService` *(made up)* | Idempotency check, saves job and raw rows in one transaction |
| `ImportWorker` *(made up)* | Claims the oldest queued job per tenant + type (one RUNNING, unique index), lease token checked at the start of each chunk, check pass then write pass, JDBC batch upserts, row errors keyed by (job, row, field) |
| `MappingService` *(made up)* | Per-tenant pay code and org ID mapping |
| `TimecardExportService` *(made up)* | `POST` creates the export (delta of employee-days with `timecardId` + `version`, NEW / CORRECTION / VOID; one open export per tenant), cursor pages, acknowledgement with count and total hours |
| `ProblemHandler` | One `@RestControllerAdvice` for RFC 7807 errors |
| springdoc-openapi 1.x | OpenAPI 3 spec and Swagger UI in QA |
| Tables | `import_job`, `import_job_row`, `import_job_error`, `idempotency_key`, `timecard_export`, `pay_code_map` *(made up)* |
| `api-tests` module | ~180 REST Assured tests (JUnit 5, Awaitility) |
| Jenkinsfile | Multibranch; PR build; merge pipeline to QA; nightly suite |

### Decisions and trade-offs

| Decision | Options | Chosen | Why | Cost |
|---|---|---|---|---|
| Transport | Nightly files, ION BODs, REST, streaming | REST + JSON (architects' call) | Fast feedback, row errors, easy for client IT | Clients must handle tokens and polling |
| Single writes | `POST`, `PUT` by external ID | `PUT` by external ID | Idempotent by nature; the ERP owns the ID | Our internal ID is hidden from clients |
| Big writes | Synchronous, async job | Async job, 202 + `Location` | No long HTTP calls; restart-safe | Clients poll; more tables |
| Partial failure | All-or-nothing, partial success | Partial success with a failure cap | One bad row doesn't block good data | Clients must read the error list |
| Where rows are checked | `@Valid` on each row, worker | Envelope in the controller, rows in the worker (fields as strings) | One bad row can't turn a batch into a 400 | Type errors show up later, in the job |
| Worker shape | Validate and write chunk by chunk, two passes | Check pass, then write pass | `FAILED` really means nothing saved | Rows are read twice |
| Export creation | First GET creates it, explicit `POST` | `POST /timecard-exports` | GET stays safe; no export made by a probe | One more call for payroll |
| Corrections | Change the old export, reversal + new line, new version of the line, new version of the day | New version of the whole day in the next export; VOID for a removed day **[CONFIRM client rule]** | Payroll never guesses; locked periods stay locked | Payroll must handle versions |
| Very large inputs | One big body, chunks, file upload | Chunks of 10,000 rows, 413 above the limit | Matches ~22 calls a day; each chunk retried alone | Clients split files |
| Order between jobs | Any order, one job per key, source timestamp | Oldest-first claim, one RUNNING job per tenant + resource type (partial unique index) | Older data can't overwrite newer, even when two workers race | Less parallel work per tenant |
| Retries | Nothing, client-side only, `Idempotency-Key` | `Idempotency-Key` + upserts | Repeated batch = same job, no double work | Key table and cleanup |
| Merge suite | Everything on every merge, split | Merge suite (~15 min) + nightly (trigger-cause switch) | Fast enough that people keep it on | Some bugs found the next morning |
| Build output across agents | Rebuild per stage, stash, one agent | `app` + `api-tests` modules; build + Sonar on one agent; `stash` `app/target/*.jar` for the image | Sonar sees classes; the image holds the tested jar | Stash size limits large files |
| QA environment | Shared freely, locked | Lock per deploy-and-test | No cross-merge confusion | Short waits |
| Production deploy | Jenkins, DevOps change | DevOps via change request | Company policy for a multi-tenant cloud | Not "continuous deployment" |

### Known gaps (good "what would you improve" answers)

1. No consumer contract tests with the client at first.
2. Clients poll job status; no webhook when a job finishes.
3. Tests run in one thread; splitting by resource could cut minutes.
4. Release-effort numbers measured once, not tracked every sprint.
5. The QA lock serializes merges; ephemeral test environments per merge would remove it.
6. No self-service view for the client's import health.
7. No file-upload path for very large files (object storage plus a streaming worker).
8. No job list endpoint in the first release.
9. `waitForQualityGate` holds a build agent for up to 5 minutes while it waits; it could move to its own stage with no agent.

---

## 6. Metrics with justification

All numbers come from the overview's numbers model (N0, N15–N19). **[CONFIRM each]**

| Metric | Value | How it was measured | How to say it | Confidence |
|---|---|---|---|---|
| Client size (N0) | ~1,100 stores, ~8 departments each, 96 intervals a day | Client config | "a large US retail chain" (safe); "about 1,100 stores" only if confirmed | Model |
| API size (N15) | 5 resources, 12 endpoints | OpenAPI spec | "five resources" (safe, overview 0.3); "twelve endpoints" if pushed | Model |
| Manual release work per sprint (N16) | ~16 → ~8 person-hours (−50%) | Release-checklist time log, 3 sprints before vs. 3 after | "about 16 hours a sprint down to about 8" | Model |
| Tests on every merge (N17) | ~450 unit + ~180 REST Assured API tests | Jenkins test reports | "about 180 API tests on every merge"; "I wrote most of them, and QA wrote the rest" | Model (strong once confirmed) |
| Who wrote the API tests (N17) | ~130 by him, ~50 by QA | Git history of `api-tests` | only "most of them"; the split only if confirmed | Model **[CONFIRM]** |
| API test time per test (new) | ~1.3 s average | 240 s / 180 | "about a second on average" | Derived |
| Merge pipeline time (N17) | ~15 min | Jenkins stage times | "about 15 minutes" | Model |
| Merges per sprint (N18) | ~25 | Git history | only if asked | Model |
| Employees in largest test tenant (N19) | ~50K | Test tenant data | only if asked | Model |
| Volume-driver rows per week (N19) | ~1.5M | Arithmetic | "about a million and a half rows a week" | Derived |
| Timecard-day rows per pay period (N19) | ~700K | Arithmetic | only if asked | Derived |
| Batch cap (new) | 10,000 rows per request | Code | "about ten thousand rows" | Model **[CONFIRM]** |
| Machine time per sprint (new) | ~6.25 h for merges, plus ~14 nightly runs and PR builds | 25 × 15 min | "about six machine-hours a sprint for merges" | Derived |
| Nightly worst case (new, round 2) | 95 min of stage caps, plus any lock wait, under a 120-min outer limit | 15 + 10 + 5 + 5 + 60 | only if asked | Derived |

### Arithmetic checks

- **N16 before:** 2 (build and package) + 2 (deploy to QA) + 7 (manual Postman regression) + 2 (fix and redeploy) + 2 (release notes and sign-off) + 1 (prod handoff to DevOps) = **16 h**.
- **N16 after:** 1 (review pipeline results) + 4 (exploratory tests on new endpoints) + 2 (release notes and sign-off) + 1 (prod handoff to DevOps) = **8 h**.
- **Change:** 8 / 16 = 0.50, so the cut is **50%**.
- **What went away:** build 2 + deploy 2 + Postman 7 + fix-and-redeploy 2 = **13 h** removed. What was added: review 1 + exploratory 4 = **5 h**. Unchanged on both sides: release notes and sign-off 2 + prod handoff to DevOps 1. Net: 16 − 13 + 5 = **8 h**. ✔
- **Postman share:** 7 / 16 ≈ 44%, "the biggest single line, close to half".
- **"About two person-days":** 16 h / 8 h per day = 2 days.
- **N15:** employees 3 + org units 2 + volume drivers 2 + timecards 3 + import jobs 2 = **12** endpoints in **5** resources. ✔
- **N17 authorship:** ~130 + ~50 = 180. ✔
- **API test time (new):** 240 s / 180 ≈ 1.3 s each. About 40 import tests × ~3 s ≈ 120 s, plus about 140 simple tests × ~0.85 s ≈ 120 s. Total ≈ 240 s = 4 min. ✔
- **Nightly runs (new):** 14 days in a sprint = about 14 nightly runs.
- **2 GB file (new):** 2 GB / ~1 MB per 10,000-row call ≈ 2,000 calls.
- **N17 time:** 1 + 3 + 2 + 1.5 + 2.5 + 4 + 1 = **15 min**. ✔
- **API test split:** 45 + 25 + 35 + 40 + 20 + 15 = **180**. ✔
- **N19 volume drivers:** 1,100 stores × 2 drivers × 96 intervals × 7 days = 1,478,400 ≈ **1.5M** a week. Per day: 1,100 × 2 × 96 = 211,200 rows.
- **Batches per day (new):** 211,200 / 10,000 ≈ 21.1, so about **22** batch calls a day for volume drivers.
- **N19 timecards:** 50,000 employees × 14 days = **700,000** timecard-day rows (upper bound; not everyone works every day, and some days have more than one pay code).
- **Timecard pages (new):** 700,000 / 1,000 per page = **700** pages per export.
- **Machine time (new):** 25 merges × 15 min = 375 min ≈ **6.25 h** per sprint.
- **Timeout caps (round 2):** stage 1 15 + Image 10 + deploy 5 + version wait 5 + nightly tests 60 = **95 min** < 120 min outer limit. A merge run's caps: 15 + 10 + 5 + 5 + 15 = 50 min. The normal merge run is still ~15 min (N17).

### Do not claim

- "50% less QA work." It is 50% of the manual **release checklist** work for this service.
- "50% faster releases." Release frequency and lead time were not measured.
- "Deployed to production with Jenkins" or "continuous deployment." Jenkins deployed to QA; DevOps deployed production.
- "Regression on every commit." It is every merge to the main development branch.
- "Every merge got its own run." Merges close together were folded into the next run; say "every merge was covered by a run".
- "I wrote all 180 tests." Say "most of them; QA wrote the rest".
- "I designed the async jobs / lease pattern / export flow." The tech lead designed them; you implemented them.
- "We went live with the client in November or December." The client pilot was after the holiday freeze **[CONFIRM]**.
- A staging approval step, a payroll acknowledgement in production, gateway rate limits or the pilot file fallback, until confirmed.
- The one-open-export rule, VOID rows, the unique index on running jobs, or how premium-pay lines were approved, as real facts. Say "in the design" until confirmed.
- "Premium pay went through these APIs in 2021." The premium-pay flow started in 2022.
- "Zero defects" or "no bugs reached production." Not measured.
- "I designed the API contract" or "I architected the integration." The tech lead and architect agreed it.
- The client's name, the ERP or payroll vendor, or the store count, until confirmed.
- Import speed (rows per second), until confirmed.
- Dollar savings.
- "ION API Gateway," unless you remember it. Say "the company API gateway".

---

## 7. Review log

| Round | Critic | Found | Fixed |
|---|---|---|---|
| 1 | Bar raiser + fact-checker | 13 serious (Jenkinsfile artifacts, nightly switch, build folding, `@Valid` rows, FAILED vs. chunks, GET side effect, corrections, 2 GB input, ownership, test authorship, holiday pilot, SAFE [CONFIRM] facts, test timing), 19 minor | All fixed: stash + one-agent Sonar, trigger-cause switch, two-pass worker, `POST` export, versioned rows, 413 + chunks, ownership lines, pilot Jan 2022 [CONFIRM], group P (27 questions) |
| 1 | Cross-file auditor | Old N16 split; 5/12 not in SAFE; [CONFIRM] facts in SAFE; no "before" window story; premium pay had no endpoint; "most of two days"; long sentences | New N16 split everywhere; 5 resources (12 if pushed); SAFE cleaned; first releases by hand ~3 sprints; premium-pay pay code in the export; "about two person-days"; rewrites applied |
| 2 | Fresh interviewer + verifier | 4 serious (no service module in the Maven build, commit not in `/actuator/info` and SHA lengths differ, "one job per key" not enforced, corrections can't move hours to another pay code), 13 minor (open exports, fencing rollback, error key, nightly re-push, `beforeAgent`, deploy timeout, quarantine, `take(12)`, fold wording, F7, chunked 413, premium approval, null row), 11 new questions | `app` + `api-tests` modules, Failsafe in a profile; git-commit-id plugin with `abbrevLength` 12; oldest-first claim + partial unique index; day-level `timecardId` with CORRECTION / VOID; all 13 minors fixed; group R (16 questions) |
| 2 | Cross-file auditor | SAFE leaks (SonarQube, payroll confirm, time box, REST reason, client outcome, "sales volumes"); premium pay before 2022; late premium and approval; staging owner; tight Sep window; 6 hard sentences; 5 cross-bullet questions | SAFE softened; "from 2022", late premium as a new row [CONFIRM], premium mapping row; staging through a release job [CONFIRM]; late Aug–Dec timeline; sentences rewritten; R12–R16; P trimmed to 22 and 16 more duplicate questions cut (groups renumbered), O4 cut |
| 3 | Final verifier | All 4 round-2 SERIOUS fixed; Jenkinsfile, Maven layout, git-commit-id, actuator, claim SQL, timecard rows, 12 endpoints, N16 checked OK; 6 small nits (SAFE "two person-days" and "Postman" not in 0.3, "exactly" in a SAFE heading, P3 error key, VOID row vs "one pay code", B2 missing open-export 409) | All 6 fixed in place |

---

## 8. Things only you can answer [CONFIRM]

1. Was the client's ERP or payroll an Infor product, or another vendor? (Changes C2 and O2.)
2. Was the API exposed through the ION API Gateway, or another company gateway? Did the gateway or the service check the JWT, or both? Did the service see the client's JWT or gateway-added headers? OAuth scopes or gateway roles? Gateway rate limits?
3. The real resources and endpoint count (N15). Did you have a timecard acknowledgement, or did payroll just read? Was the export created by a POST, or by the first GET?
4. The database (Oracle, SQL Server or PostgreSQL). Changes the upsert SQL.
5. The real batch cap, the idempotency key lifetime, and the failure cap for jobs.
6. How the QA deploy worked: a script, Helm, Ansible or something else. Where images were stored.
7. How failures were announced: email, Teams or another channel.
8. Was there a staging approval step with `input`? Who could approve?
9. The real release-checklist lines and hours (N16), and who owned the checklist.
10. Real test counts (N17: ~450 unit, ~180 API) and run time (~15 min).
11. Merges per sprint (N18).
12. What PII was in employee data. Hourly rate? Any bank or national ID data? (Expected: none.)
13. The client's payroll cutoff, overnight-shift rule, and how late corrections were handled.
14. Was the old file path kept as a fallback in the pilot? For how long?
15. The pilot date and what was cut to make it (K1, K3).
16. Tools: JIRA, Confluence, SonarQube, the monitoring tool.
17. Whether the prod handoff to DevOps changed after the pipeline (question N6 in section 4).
18. How many of the 180 API tests you wrote (model: ~130, QA ~50).
19. Who designed the job, lease and export flow (model: the tech lead).
20. How corrections after export reached payroll: a new version, or a reversal plus a new line.
21. The client's holiday change freeze, and when the client pilot started (model: January 2022).
22. Where client IT tested: a client test environment or staging?
23. The JaCoCo coverage threshold, and the SonarQube edition (Community had no PR analysis).
24. The lease length (model: 10 minutes) and whether only one job per tenant and resource type ran at a time.
25. Whether the release job had an `input` approval step, and whether other jobs touched QA (the reason for the lock).
26. Was "one running job per tenant and type" enforced in the database (unique index or slot row), or only by convention?
27. Did a changed day go out as a full-day replacement (with VOID for a removed day), or as reversal lines? Was there one open export per tenant?
28. How premium-pay lines (2022) were approved, and how a late one reached payroll.
29. When the build started (model: late August) and when the first by-hand release went out (model: mid-September).
30. Who deployed to staging: a release job, DevOps, or nobody?

---

## 9. Sources

- Infor Developer Portal, "How to call an ION API" (OAuth 2.0; Infor OS token for signed-in apps; authorized apps for other clients): [developer.infor.com](https://developer.infor.com/tutorials/enterprise-integration/how-to-call-an-ion-api/)
- Infor Developer Portal, adding APIs and authorized apps in the API Gateway: [developer.infor.com](https://developer.infor.com/tutorials/api-gateway/adding-apis-in-the-infor-os-api-gateway)
- Infor ION API SDK (inbound calls need OAuth 2.0 tokens): [github.com/infor-cloud/ion-api-sdk](https://github.com/infor-cloud/ion-api-sdk/blob/master/DotNetWebClientOAuth2/README.md)
- Infor docs, BOD messaging (XML messages with a noun and a verb): [docs.infor.com](https://docs.infor.com/ln/latest/fr-fr/lnolh/ffog/ffcommoncommon_ff_bod_messaging.html)
- Infor Developer Portal, ION object schemas (BOD, JSON, CSV, DSV, ANY): [developer.infor.com](https://developer.infor.com/tutorials/enterprise-integration/customize-object-schema-bod-json-any)
- RFC 7807, Problem Details for HTTP APIs (`application/problem+json`, members, invalid-params example): [rfc-editor.org](https://www.rfc-editor.org/rfc/rfc7807)
- IETF draft, The Idempotency-Key HTTP Header Field (purpose, uniqueness, expiry, error handling): [datatracker.ietf.org](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/)
- Jenkins Pipeline syntax (declarative sections, `agent`, `tools`, stage-level `input` with `submitter`, `when`): [jenkins.io](https://www.jenkins.io/doc/book/pipeline/syntax/)
- SonarQube Scanner steps for Jenkins (`waitForQualityGate`, `abortPipeline`): [jenkins.io](https://jenkins.io/doc/pipeline/steps/sonar)
- SonarQube docs, pipeline pause and the required webhook to Jenkins: [docs.sonarsource.com](https://docs.sonarsource.com/sonarqube-server/10.7/analyzing-source-code/ci-integration/jenkins-integration/pipeline-pause)
- springdoc-openapi getting started and features (spec from controllers at runtime, Swagger UI): [springdoc.org](https://springdoc.org/getting-started.html), [springdoc.org/features](https://springdoc.org/features.html)
- REST Assured usage guide (`given/when/then`, JSON path checks, JSON schema validation): [github.com/rest-assured](https://github.com/rest-assured/rest-assured/wiki/Usage)

Content from these sources was rephrased for compliance with licensing restrictions.
