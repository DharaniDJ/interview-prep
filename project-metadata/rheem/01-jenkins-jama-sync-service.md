# Project 1: the Jenkins to Jama sync service

## 1. Summary

At Rheem, automated tests ran in Jenkins, but the official test record was Jama Connect. Nothing connected the two, so QA opened each Jenkins report and typed the results into Jama by hand: about 250 results a week, about 6 hours of work, and Jama was usually a day behind. Nightly results never reached Jama at all because typing them was too slow.

The team built a Spring Boot service that connects the two. When a Jenkins build ends, a shared pipeline step sends a small signed event to the service. The service checks the signature, saves the event and answers 202 at once. A background worker then calls Jenkins back for the test report, reads the Jama key from each test name, creates one Jama test cycle for the build and updates every test run. Failed tests get a comment with the error and a link to the build. Each build has a unique key, so repeats do nothing. Jama errors are retried with backoff, a nightly check finds missed builds, and a service problem never fails a build.

Version 1 (polling) already met the 15-minute goal. Version 2 was built because version 1 had three problems: it called Jenkins thousands of times a day, it could miss builds that ended close together, and it had to guess the release from the job name. Events fixed all three; speed was a bonus.

The service covered about 45 test jobs from three teams (firmware, EcoNet cloud, mobile app). QA's weekly time to record results fell about 85%, from about 6 hours to about 0.9 hours. Test end to Jama update fell from the next business day to about 3.4 minutes at the median, and from about 8.5 to about 3.4 minutes against the earlier polling version (-60%).

## 2. Context and problem

| | Before | After |
|---|---|---|
| Who records results | QA, by hand, from each Jenkins report | The service, automatically |
| What reached Jama | Release-candidate results only (about 250 a week at June suite sizes, about one release-candidate build a week across the three teams) | Every nightly and release-candidate run. Merge smoke builds are skipped on purpose |
| Delay | Next business day | About 3.4 minutes at the median (about 5 minutes for the biggest builds) |
| QA time | About 6.0 h a week | About 0.9 h a week |
| Why nightlies were missing | Typing them was too slow | They sync with no QA time |

The three teams (firmware, cloud, app) used different job types. About 30 of the about 45 jobs were older freestyle jobs, mostly firmware. About 15 were pipelines, mostly cloud and app.

In Jama each test case is linked to a requirement. Managers use Jama to decide whether a release is ready, so a day-old record meant release reviews used stale data.

How the 6 hours were made up: about 250 release-candidate results x about 1.2 minutes (find the run in Jama, set the status, paste the error, add a link) = about 5 hours, plus about 1 hour a week to create cycles and write summaries. About 1.2 minutes is an average over the time study. Passes were faster than failures, because a failure needs the error found, pasted and linked. Setting passes in bulk in Jama did not remove the work. Each run still had to be found in the right cycle, and the results came from a report in Jenkins that QA read by hand, so most of the 1.2 minutes went on finding and checking, not on clicking. A failure also needed the error text and the build link.

After the service, QA links bugs to failed runs of the release-candidate cycles, which are the cycles release reviews read. About 20 failed runs a week is about 8% of about 250 results (20 / 250). Nightly failures are triaged in the triage sheet, which neither side of the time study counts.

Why only about 250 results although more automated tests existed: QA typed only release-candidate results. After the service, every run with tests went to Jama, including nightlies, with no extra QA time.

## 3. Goals, requirements and constraints

Functional:

- Every automated result lands in the right Jama test cycle.
- Failures show the reason and a link to the build.
- Tests that cannot be mapped are visible, never dropped quietly.
- It works for all three teams' report formats.

Non-functional:

- Results reach Jama within 15 minutes. The QA lead set this limit so results land before morning triage.
- It never slows down or breaks a build.
- No results are lost.
- Least privilege on both Jama and Jenkins.
- QA can change the mapping without the engineers.

Requirements with their values (Requirement, the target Value, and the Result reached or the design limit):

| Requirement | Value | Result |
|---|---|---|
| Time from test end to Jama | within 15 minutes | Measured: about 3.4 min at the median, about 5 min at the 90th percentile (version 2); about 8.5 and about 12.5 min on version 1 |
| Impact on a build | the notify call waits at most 10 seconds and never fails the build; Jenkins waits well under a second for the 202 | Design limit; the build still passes when the service or Jama is down |
| Lost results | none | Checked for every sync: distinct Jama keys must equal runs updated plus unmapped tests; QA compared every pilot cycle by hand for two weeks |
| Availability | One instance; the nightly check catches up after an outage | The build still passes while the service is down |
| Access | least privilege on Jama and Jenkins | Jama service account limited to Test Center items in the three QA projects; read-only Jenkins token |
| Change of the mapping | by QA, without engineers | A pull request to the mapping file |

Constraints:

- Jama does not allow creating a test run directly (section 7).
- Admins can change Jama item types, fields and pick lists at any time, so nothing about them may be hard-coded.
- Changing Jenkins needed an admin review, so the first version had to work without any Jenkins change.
- The team knew Java.

Role of the service in CI/CD: it is part of the CI/CD flow. Tests run in CI, and the results go to Jama, which the release decision uses. It does not deploy anything itself and does not gate releases.

Who asked for it: the QA lead. QA was losing hours each cycle typing results, and managers wanted current data in release reviews. The pilot had a deadline: QA wanted it before the next firmware release candidate, so the pilot was ready in about eight weeks. The internship started in June and the first four weeks were onboarding, so version 1 and the firmware pilot ran in July (weeks 5 to 8), with the two-week hand comparison of every cycle inside July. The pilot was ready by the end of July (June start + 8 weeks), and the release candidate then fell in late July or early August.

Feasibility check of the idea: a small Spring Boot REST service is a normal choice (one jar or one Docker container). Jama has a REST API for Test Center (create a cycle, find runs, update status), and Jama's own cookbook says much of Jama's own regression library is automated with tools that post results through the same API. Jenkins pipelines can send HTTP requests with the HTTP Request plugin.

Out of scope: creating Jama test cases automatically, filing bugs automatically, and manual test execution.

Conflicting needs: firmware QA wanted step-level results, but cloud tests had no steps. The service supports both: step statuses when the Jama case has steps, and a single run status when it does not.

## 4. Users and use cases

| User | Use case |
|---|---|
| QA engineers | See automated results in Jama with no typing. Link bugs to failed runs. Fix unmapped tests |
| QA lead | Owns the Jama record. Checks that every change shows the service account and a build link. Changes the job-to-plan mapping by pull request |
| Managers | Read current cycle results in release reviews. Release reviews look only at release-candidate cycles |
| Firmware, cloud and app engineers | Add one line to a pipeline; see failures in a chat summary |
| Jenkins admin | Reviews the one shared-library step |
| QA tools owner | Took over the service at the end of the internship, with a runbook and a replay command, and was trained in the handover before the internship ended |

## 5. Architecture

| Component | Role | Technology |
|---|---|---|
| Notify step in the shared pipeline library | Builds the event, signs it, posts it; never fails the build | Jenkins shared library, HTTP Request plugin, HMAC-SHA256 |
| Event endpoint | Checks the signature and time window, saves the event, returns 202 | Spring Boot REST controller |
| Sync worker (4 threads) | Claims events, fetches the report, maps tests, creates the cycle, updates runs | Spring scheduling, thread pool |
| Jama client | OAuth token cache, paging, throttle, retries | Java HTTP client |
| Jenkins client | Read-only test report fetch with the tree parameter | Java HTTP client |
| Key resolver | Test name to Jama key to Jama item id, cached | Java |
| Nightly reconcile job | Finds builds with tests but no finished event and syncs them | Scheduled job |
| Database | Events, per-test results, key cache | PostgreSQL |
| Mapping file | Jenkins job pattern to Jama project and test plan | YAML file kept in git |
| Health and metrics | Health check, counters and a sync-latency timer | Spring Boot Actuator, Micrometer |

```
Jenkins pipeline (Jenkinsfile + shared library)
  1. tests run -> JUnit XML
  2. post always: junit step (Jenkins stores the test report)
  3. post always: notify step -> POST event (small JSON + HMAC header)
                 |
                 v
Sync service (Spring Boot, Docker, internal VM, PostgreSQL)
  4. event endpoint: check HMAC + time window -> save event (unique key job#build) -> 202
  5. sync worker (4 threads, one shared Jama limit; claims an event with a 15-min lease):
       a. GET test report (and steps file if present) from Jenkins
       b. read Jama key from each test name -> Jama item id (cached)
       c. POST test cycle (once per build; cycle id saved before going on)
       d. GET the cycle's runs (50 per page) -> map test case id -> run id
       e. PATCH or PUT each run; POST a comment on failed or blocked runs
       f. throttle (5 calls/s), retry 429/5xx with backoff, save per-test rows
  6. Nightly reconcile: builds with tests but no DONE event -> sync them
  7. Chat alert when an event fails for 24 h ("dead")
                 |
                 v
Jama Test Center: a plan named for the product and release -> a cycle named for the version and build number -> runs PASSED / FAILED / BLOCKED
```

Environment: the service ran on an internal Linux VM with Docker Compose (the service plus PostgreSQL), near Jenkins and Jama, behind TLS, on the internal network only. A sandbox Jama project was used for real end-to-end runs before every service release. The service was written against whichever Jama the company runs. Spring Boot 3, the current line in 2024, needs Java 17 or later, and the Docker image runs the same on any Linux VM.

Deployment of the tools around the service:

| Item | What is known |
|---|---|
| Jama Connect | Used through its REST API with a service account. Jama allows REST access only to users with a Named Creator licence, so the service account has one. The OAuth client-credentials flow and the REST paths are the same for a vendor-hosted and a self-hosted Jama; only the base address differs |
| Jama projects | Three QA projects hold the Test Center items the service writes to |
| Size of the plans | About 210 automated regression cases in June (firmware about 40, cloud about 120, app about 50) and about 420 in December (firmware about 140, cloud about 200, app about 80). About 250 release-candidate results a week were typed by hand in June |
| Jenkins | About 45 test jobs from three teams in June, about 12 pipeline jobs in December. Jenkins keeps the last 30 builds of each job |
| Service host | One internal Linux VM running Docker Compose |

"Event-driven REST callback" in plain words: Jenkins tells the service "build 457 is done" with a small message. The service then calls Jenkins back over REST to get the details.

## 6. Data model

### 6.1 Event (what Jenkins sends)

| Field | Meaning |
|---|---|
| job | Jenkins job name |
| build | Build number |
| build URL | Link to the build |
| result | SUCCESS, UNSTABLE or FAILURE |
| commit | Source commit of the build |
| product | For example the firmware product or the cloud product |
| version | For example "2.4.1-rc3" |
| sent-at | Time the event was sent, in milliseconds |

### 6.2 Stored tables

| Table (in words) | Content |
|---|---|
| Events table | One row per event: unique key "job#build", raw body, status (new, claimed, done, failed, dead, no tests), retry count, lease-until time, Jama cycle id, unmapped list, counts |
| Results table | One row per test: test name, Jama run id, status sent, any error. Kept 90 days for audits |
| Key cache | Jama document key to Jama item id |

Counts stored for each sync: the number of JUnit cases read, the number of distinct Jama keys found in those cases, the number of runs updated, and the unmapped list. One Jama key can have several JUnit cases (one per heater model), so the check is: distinct keys = runs updated + unmapped tests. When it does not hold, the event is flagged. Flagged means the event is set to the failed status with the reason "counts do not add up", a chat alert goes out, and a replay (flow G) runs the sync again after the cause is fixed.

Keys and constraints:

- The events table has a unique key on the job name and build number. This is what makes a duplicate insert a no-op, including when polling and events both report the same build.
- The results table holds one row for each test of an event, so it is found by event and test name. It is the audit trail: it keeps every status the service sent, which is how a wrong write can be listed exactly.
- The key cache maps a Jama document key to a Jama item id. If a later Jama call shows the item was deleted or moved, the entry is dropped and the key is looked up again once. If the key is no longer found, the test goes to the unmapped list.
- A daily purge deletes results rows older than 90 days.
- The "counts" field holds four numbers: JUnit cases read from the report, distinct Jama keys, runs updated, and unmapped tests.

Example records (values are examples; names are described in words):

| Record | Example |
|---|---|
| Event as sent by Jenkins | job: the name of a cloud nightly job; build: 457; build URL: the web address of build 457; result: UNSTABLE; commit: the source commit hash; product: the cloud product name; version: 2.4.1-rc3; sent-at: the send time in milliseconds |
| Row in the events table | key: the job name plus "#457"; status: done; retry count: 0; lease-until: empty; cycle id: the number Jama returned; unmapped list: empty; counts: 35 cases, 35 keys, 35 runs updated, 0 unmapped |
| Row in the results table | test name: the firmware key prefix, TC, 1042 and a short description; Jama run id: the number of the run; status sent: FAILED; error: "Expected 125F, got 120F" |
| Row in the key cache | document key: the firmware prefix, TC, 1042; Jama item id: the number Jama returned |

### 6.3 Test report fields requested from Jenkins

For each case: class name, name, status, duration, error details and skipped message. Requested with the Jenkins tree parameter so only needed fields come back. A big report is a few hundred cases, a few hundred KB of JSON.

### 6.4 Mapping a test to a Jama item

- Every automated test name contains its Jama document key with underscores in place of hyphens. A Jama key is a product prefix, the letters "TC" and a number (for example prefix, TC, 1042), and the test name continues with a short description. One regex finds the key in Java, Python and Appium test names alike.
- The service turns the underscore form into the hyphen form (prefix-TC-1042), calls the Jama abstract-items search by document key, and caches the Jama item id.
- A rename of a test keeps its key, so nothing breaks. A wrong key goes to the unmapped list. Reusing a Jama key would be a real problem, so QA's rule is never to reuse Jama keys.

### 6.5 Retention and volume

- Results rows are kept 90 days.
- About 40 events a day arrive. About 15 a day are nightly or release-candidate runs and get synced (about 25 merge smoke builds a day are skipped). In December, after jobs were merged, about 10 a day were synced.
- Two counts are kept apart. A result is one JUnit case, and a run is one Jama test run, which exists once for each Jama case in the cycle. A heater model that runs the same test again adds a result but not a run. The median synced build has about 35 results for about 35 runs (one result for each key) and needs about 45 Jama calls. A big release-candidate build (December) has about 500 results, which map to at most about 420 runs (the December suite holds about 420 automated cases: 140 + 200 + 80), so about 1.2 results for each run; it needs about 520 Jama calls (split in section 12).
- Source of truth: Jenkins for the raw results, Jama for the official record. If they disagree, the team re-syncs from Jenkins.
- No customer data is stored. Error messages can include test account names or lab device serial numbers, so the service stays internal and full payloads are not logged.

## 7. Interfaces

### 7.1 Event endpoint

- A POST on a versioned events path for Jenkins builds. The body is the event JSON. A signature header carries "sha256=" and the hex HMAC of the raw body.
- Replies:

| Case | Reply |
|---|---|
| Event saved | 202 Accepted |
| Duplicate event | 202 and no change (the insert is a no-op) |
| Missing or wrong signature | 401 |
| Event older than 5 minutes | Rejected with 401 |
| Body that is not valid JSON or lacks a required field | 400 |
| Job not in the mapping file | 202; the event is logged and skipped, so Jenkins sees a success |
- A missing signature header gives the service's own 401, not Spring's default 400, because the header is declared optional in the controller and checked by hand. The signature compare is constant-time.
- The raw body is read as text because the HMAC needs the exact bytes.

### 7.2 Jama REST rules that shape the design (from Jama's public documentation)

1. A test run cannot be created directly: there is no POST on test runs. A test cycle is created in a test plan (POST on the plan's test cycles). Jama then creates one run for each test case in the plan, or only for the test groups chosen.
2. Find a run with a GET on test runs filtered by cycle, test case and plan, or list a cycle's runs with a GET on the cycle's test runs.
3. Update a run without steps with PATCH (JSON Patch on the test-run-status field) or with PUT.
4. Update a run with steps by sending the whole steps array in the original order, with a status on each step. Jama then works out the run status from the steps.
5. Valid statuses: PASSED, NOT_RUN, FAILED, INPROGRESS, BLOCKED.
6. Paging: lists return 20 items by default and 50 at most per page (the maxResults parameter; continue with startAt).
7. Auth: basic auth, or OAuth client credentials at the OAuth token path (a bearer token that expires). Jama's own Python client gets a new token when less than 60 seconds are left. REST access is limited to users with a Named Creator licence, so the service account needs one.
8. Rate limit: Jama documents a throttle limit for its REST API and answers 429 Too Many Requests when a client goes over it (see the public references). Jama's Python client has a special error type for it. The limit itself is set by the Jama instance.
9. Do not hard-code configuration: admins can change item types, fields and pick lists at any time, and Jama's cookbook warns that integrations that hard-code them break.

### 7.3 The Jama calls the service makes

Create the cycle (fields from Jama's API): a POST on the plan's test cycles with a name made of the version and the build number (for example version 2.4.1-rc3, build 457), a start date and end date (the build day), and a run-generation setting that lists the test groups to include.

Update a run without steps: a PATCH on the run with one replace operation on the test-run-status field, for example the value FAILED.

Update a run with steps: a PUT on the run with the whole steps array in order, each step holding a status and optional notes, for example the failed step's note "Expected 125F, got 120F. Build: <link>". Jama computes the run status.

Comment on a failed or blocked run: a POST on comments with the error text and the Jenkins link.

Example comment on a failed run: the build and job, the result FAILED, the first part of the error text (for example "Expected 125F, got 120F"), and the link to the Jenkins build. For a run with steps the same text goes into the notes of the failed step, so a step note is the text attached to one step and a comment is attached to the whole run. When one key had several heater models, the comment adds one line for each model with its result. Long errors are cut to fit Jama's field.

Example cycle description: "sync in progress" while the worker runs; at the end the final counts, for example "35 results, 35 runs updated, 0 unmapped".

### 7.4 Status mapping from the Jenkins JUnit report

| Jenkins case status | Jama status |
|---|---|
| PASSED, FIXED | PASSED |
| FAILED, REGRESSION | FAILED |
| SKIPPED where the skip message starts with "BLOCKED:" (the framework writes it, for example "BLOCKED: bench offline") | BLOCKED |
| SKIPPED with any other message (for example a feature not on this model) | NOT_RUN |

Jama knows five statuses: PASSED, FAILED, BLOCKED, NOT_RUN and INPROGRESS. The service writes only the final four. INPROGRESS is never used, because the service sets a run only once it has the result. A run whose JUnit results are all skipped without a BLOCKED prefix gets NOT_RUN. A build with a bad result but no test report at all is marked "no tests" after the report retries (step 1 of flow C). The sync stops before the create call, so no cycle exists for that build. The chat summary says the build had no tests, the nightly reconcile skips it (it has no tests to sync), and a replay sets it back to new.

JUnit's SKIPPED has no reason of its own. That is why the report query asks for the skipped message, and why the end-to-end framework (project 2) writes the "BLOCKED:" prefix.

One Jama case can have many JUnit results, because a test can run once per heater model. The worst result wins: FAILED, then BLOCKED, then PASSED, then NOT_RUN. The run's comment lists each model and its result, worst first.

How the results are grouped: the key is read from the start of each test name by the same pattern, so a parameter or model name after the key does not matter, and every result with the same key falls into one group. Within one build each key belongs to one job, so the same key cannot arrive from two job types in the same build; the same key in two different builds goes to two different cycles.

### 7.5 Runs with steps

JUnit has no step data. By QA's convention most automated Jama cases have no steps, so they get the run status directly. For the few with steps, the framework writes a small steps file (step number and status) into its evidence bundle, and the service reads it from the build's archived files. This only started in October, when jobs moved to the standard pipeline, which archives the bundle. Before that, and whenever there is no file, every step gets the run's status and the comment says step detail is missing.

### 7.6 BLOCKED from the pipeline itself

Sometimes no test runs at all, for example when a bench fails its health check (project 3). Then the pipeline library writes a JUnit file that lists that shard's planned tests as skipped, with a message "BLOCKED: <bench> failed health check". Jama shows BLOCKED, not NOT_RUN or "no tests".

### 7.7 Jenkins calls

- Test report: the build's test report JSON endpoint with a tree filter for suites, cases, class name, name, status, duration, error details and skipped message.
- Steps file: the build's archived evidence steps file, when present (standard-pipeline jobs only, from October).
- Auth: a read-only Jenkins API token.

### 7.8 Auth to Jama

OAuth client credentials for a service account. The token is cached and refreshed when less than 60 seconds are left.

## 8. Configuration, flags and environments

| Item | Detail |
|---|---|
| Mapping file (YAML in git) | Maps Jenkins job patterns to a Jama project and test plan. Nightly runs go to a "Nightly" plan for each product, because a nightly job has no release version. Release-candidate runs go to that release's plan, because a release-candidate build carries a version. A release branch is built as a release-candidate build, so it follows the second rule. QA leads change it with a pull request when a new release plan starts. A pipeline parameter can override it (the ordered rule is below the tables) |
| Per-job mode | Each job is marked "events" or "polling" in config, so the poller skips event jobs |
| Which jobs sync | Nightly and release-candidate runs only. Merge smoke builds and the cloud team's after-deploy regression runs stay in Jenkins. A job not in the mapping file is logged and skipped |
| Jama plan ids and test groups | Live in config; QA owns them. For each plan the config holds the plan id and the ids of its automated test groups, and these groups are the list passed to the create-cycle call. Manual test groups are left out. If QA adds a group later, QA adds its id to config. A plan with no automated group has nothing to create, so the event is marked failed and a chat alert goes out. Item types and fields are read at startup, never hard-coded |
| Secrets | The HMAC secret is in the Jenkins credentials store. The service runs under Docker Compose, so the HMAC secret, the Jama client secret and the Jenkins token reach it as environment variables from a file on the VM. The file is not in git and only the service user can read it. Never in logs |
| Pipeline settings | The notify call has a 10-second timeout and no retry inside the build |
| Throttle | 5 Jama calls a second shared by all 4 workers |
| Time window | An event older than 5 minutes is rejected |
| Lease | 15 minutes per claimed event |
| Timing and size settings | See the table below |
| Environments | A sandbox Jama project for end-to-end tests; production Jama for real syncs; an internal VM for the service |

All timing and size settings in one table:

| Setting | Value | Used by |
|---|---|---|
| Notify call timeout | 10 seconds, no retry inside the build | Notify step |
| Accepted event age | 5 minutes | Event endpoint |
| Dispatcher interval | every 5 seconds | Dispatcher |
| Worker threads | 4, sharing one throttle | Sync worker |
| Throttle | 5 Jama calls a second in total | Jama client |
| Lease | 15 minutes per claimed event | Dispatcher and sweeper |
| Readiness check of the runs | One check is one list call with page size 1 that reads only the total count of the cycle's runs. About every 16 seconds (about 80 s of waiting / about 5 checks), with a time limit between the 80 s median wait and the 15-minute lease | Sync worker |
| Sweeper interval | every 5 seconds, on the dispatcher's schedule, so a lost claim comes back seconds after its lease ends | Sweeper |
| Missing report (404) | 3 tries over 1 minute, then "no tests" | Sync worker |
| Retry schedule for a failed event | 1, 2, 4 ... up to 60 minutes; dead after 24 hours | Sync worker |
| Jama page size | 50 | Jama client |
| Token refresh | when less than 60 seconds are left | Jama client |
| Poll interval (version 1 and freestyle jobs) | every 10 minutes | Poller |
| Reconcile look-back | one day; runs after the overnight bench runs end (about 10 hours) and before morning triage, so results are in Jama by morning | Nightly reconcile |
| Results retention | 90 days, purged daily | Database |
| Jenkins build history | last 30 builds per job | Jenkins |

How the values were chosen: the 15-minute goal, the 10-second timeout, the 5-minute window and the 24-hour dead limit have their reasons in section 18. The other values follow from the figures in section 17:

| Value | Derivation |
|---|---|
| Throttle of 5 calls a second | A median sync (about 45 calls) needs 45 / 5 = 9 s of call time. A big build (about 520 calls) needs 520 / 5 = 104 s. Both are far inside the 15-minute goal. At 1 call a second a big build would need 520 s (about 8.7 min), which is too slow for the 5-minute end-to-end figure. At 10 calls a second it would need 52 s, which saves little and comes closer to Jama's limit. Jama's own limit is set by the Jama instance (section 7.2) |
| 4 worker threads | The case to cover is a few builds ending together, and a few means 3 to 4. Each worker mostly waits on Jama (about 80 s of every sync), so four threads fit that case while the shared 5-call throttle keeps the load on Jama the same |
| 15-minute lease | A normal sync takes about 2 minutes and a big one about 5, so 15 minutes covers a slow one and frees a crashed one quickly |
| 90-day retention | Long enough for audits; the backup is kept for the same 90 days |
| Readiness check | 80 s / about 5 checks = about 16 s. The median sync has about 7 spare calls (45 calls minus 35 updates, 1 create and 1 to 2 pages), and about 5 of them are readiness checks, each a single call. A spacing of a few seconds would mean about 16 checks and about 56 calls in all, which does not fit the median of about 45 calls. The same 5 checks are used for a big build |
| Readiness limit | Above the median wait of about 80 s, and below the 15-minute lease, so a stuck wait returns the event to the queue before the lease runs out |
| Sweeper tick | Same 5-second schedule as the dispatcher, so reclaim lags the lease by seconds |

How the plan is chosen for one event (ordered rule):

1. If the pipeline passed a plan override parameter, that plan is used.
2. Otherwise the job name is matched against the job patterns of the mapping file. The match gives the Jama project and the product. No match: the event is logged and skipped.
3. If the event has no version, it is a nightly run, and the product's Nightly plan is used. Nightly builds never carry a release version.
4. If the event has a version, it is a release-candidate build. The release part of the version (the text before the "-rc" part, for example 2.4.1) is looked up in the mapping file, which holds one row for each release with the plan id and the automated test group ids. QA adds the row when a release starts (flow H).
5. If no row exists for the release and no override was given, the event is set to failed and a chat alert goes out.
6. The cycle name is the version and the build number for a release candidate, and the job name and the build number for a nightly.

Version 1 had no product or version in the call. It used only step 2 on the job name: a job whose name carried a release part was matched to that release's row, and a job whose name had no release part went to the nightly plan of its product.

## 9. End-to-end flows

### 9.1 Flow A: the notify step in Jenkins (trigger: a build reaches its post section)

In a Jenkinsfile the order matters. The junit step runs first, so the report exists when the service calls back. The notify step comes second, in the "always" part of post, so it runs whatever the result. The first (August) version of the shared library had only this step. The full standard pipeline came later (project 3).

1. Test stage: tests run and write JUnit XML.
2. Junit step (Jenkins): stores the test report. Input: the XML files; output: the build's test report. Empty results are allowed.
3. Notify step (shared library): builds the event JSON from the build's environment (job name, build number, build URL, current result, commit, product and version passed by the pipeline, sent-at time).
4. Notify step: reads the HMAC secret from the Jenkins credentials store and signs the exact JSON body with HMAC-SHA256. The signing runs in a small helper method marked as not part of the saved pipeline state. Reason: Jenkins saves the running pipeline's state at each step, and a crypto object cannot be saved, so keeping it in scope would fail the build with a not-serializable error. The helper keeps it inside one plain method and returns only a string. The library is a trusted global library, so the crypto classes may be called.
5. Notify step: sends the event with the HTTP Request step: POST, JSON content type, a signature header "sha256=<hex>" with its value masked in logs, accepted response codes 200 to 299, 10-second timeout, quiet mode.
6. Failure path: any error is caught and logged ("Jama sync notify failed; the build is not affected"). The nightly reconcile catches the missed build.

Decision point: step 6 decides that a service problem never fails a build.

```
Jenkins build         Notify step          Sync service endpoint
   | tests -> XML          |                       |
   | junit step            |                       |
   |---------------------->| sign JSON (HMAC)      |
   |                       |-- POST event -------->| check sig + time
   |                       |<------ 202 -----------| save event
   | build ends (always)   | (error: log, go on)   |
```

Where the event fields come from: the job name, build number, build link, result and commit come from the build environment. The product and version are passed by the Jenkinsfile as arguments of the notify step. The product is a fixed name for each team's code base (a firmware product name, the cloud product name, the app product name). The version comes from a release-version pipeline parameter that the team fills in for a release-candidate build. A nightly build has no release version, so the version is empty and the mapping file sends it to the nightly plan of its product. A release-candidate event with an empty version cannot pick a release plan, so a pipeline parameter that names the plan overrides it; if neither exists, the event is marked failed and a chat alert goes out. The ordered rule is in section 8.

Example Jenkinsfile shape: select the shared library at a pinned version; an agent with a Linux label; a Test stage that runs the project's build tool test task; in post always, the junit step on the test result files, then the notify step with a product name and a version taken from a release-version parameter.

### 9.2 Flow B: the event endpoint (trigger: an event arrives)

1. Endpoint reads the raw body and the signature header.
2. Endpoint rejects with 401 when the header is missing or the constant-time HMAC compare fails. The signature is checked first, so a bad body with a bad signature gets 401.
3. Endpoint parses the event. A body that is not valid JSON or lacks a required field gets 400. A body with a good signature but a bad shape also gets 400.
4. Endpoint checks sent-at: older than 5 minutes gets 401 (stops replays).
5. Endpoint checks the mapping file: a job not in it (such as a merge smoke build) is logged and skipped, with 202.
6. Endpoint inserts the event with the unique key "job#build"; a duplicate insert is a no-op (this also covers the period when polling and events ran side by side, because both paths use the same key).
7. Endpoint returns 202. Jenkins waits well under a second.

### 9.3 Flow C: syncing one event (trigger: the dispatcher finds a new event)

A scheduled dispatcher runs every 5 seconds. While a worker thread is free, it claims the next event. Claiming is one short database transaction: select with FOR UPDATE SKIP LOCKED, set status to claimed with lease-until = now + 15 minutes, commit. No database lock is held during HTTP calls. A sweeper job returns claimed rows whose lease has run out (a crashed worker) to the queue.

For each claimed event, the worker does:

1. Fetch the test report from Jenkins (about 2 seconds). Input: build URL; output: suites and cases. If the report is not there (404), retry 3 times over 1 minute, then mark "no tests". The junit step runs before the notify step, so it is normally there.
2. Fetch the steps file if one exists (standard-pipeline jobs only).
3. Read the Jama key from each test name and resolve it to a Jama item id (cached). Output: a result for each Jama case. When one key has many JUnit cases, the worst result wins (section 7.4).
4. Find or create the cycle. First the worker lists the plan's cycles and looks for one whose name is the version and build number (or job name and build number). If one exists, its id is saved and reused. If none exists, the worker POSTs the test cycle once and saves the id before any run is updated. The name lookup closes the window where Jama created a cycle but the service crashed before saving the id: the retry finds that cycle by its name, so a build never gets two cycles. A duplicate would be easy to spot by its name. The cycle description says "sync in progress".
5. Wait for Jama to build the runs (about 80 seconds, the biggest part of the sync). The worker does not guess with a sleep. The expected count is the number of test cases in the included test groups, read from Jama right after the create call. The worker then asks for the cycle's runs with a page size of 1 and compares the total count with it (one call for a cycle of any size), checking again about every 16 seconds (about 80 s of waiting / about 5 checks). The time limit is above the median wait of about 80 seconds and below the 15-minute lease. If the count never matches, the event goes back to the queue on the retry schedule. On the retry the saved cycle id is reused, so no second cycle is made, and the worker continues at this step.
6. List the cycle's runs, 50 per page, with startAt until all are read. Output: a map from Jama test case id to test run id.
7. For each Jama result: if a run exists, update it (PATCH without steps, PUT with the whole steps array); if none exists, add the key to the event's unmapped list. About 35 updates take about 7 seconds at 5 calls a second, or about 15 seconds with Jama's response time. A Jama run in the cycle with no matching result in the build (a case of the included groups that did not run) stays NOT_RUN. The summary lists only the unmapped tests; the final counts show the gap as runs in the cycle against runs updated.
8. Add a comment on each failed or blocked run: error text and the Jenkins link (a step note for runs with steps).
9. Check the counts: distinct Jama keys must equal runs updated plus unmapped; otherwise the event is flagged (set to failed with a chat alert, as in section 6.2).
10. Mark the event done. The cycle description changes to the final counts. Unmapped tests are listed in a chat summary for QA.

Decision points: step 3 decides which Jama status a test gets (worst-wins); step 7 decides that a test is unmapped (no key, or key not in this plan). Step 10 decides when a manager sees final counts; before that, a manager sees a cycle with some runs set and some not run yet and the description "sync in progress", usually for a few minutes.

```
Worker            Jenkins              Jama
  | claim event (lease 15m)
  |-- GET report ->|
  |<-- cases ------|
  |-- POST cycle ------------------->|
  |-- GET runs (50/page) ----------->|   (poll until count matches)
  |-- PATCH/PUT run x N ------------>|
  |-- POST comment on failed ------->|
  | mark DONE, update cycle text
```

Timing for a median synced build (about 35 results): fetch about 2 s, create cycle and wait for runs about 80 s, one or two pages of GETs, about 35 updates about 7 to 15 s, a few comments, slack for retries. That is about 1.9 minutes and about 45 Jama calls.

### 9.4 Flow D: the nightly reconcile (trigger: nightly schedule)

1. For each job marked "events" (the polling jobs are covered by the poller), make one Jenkins call that lists the builds of the last day. The call asks for each build's number, result and test totals, so a build with tests is told apart by its test total, with no extra call for each build. This is one call a job, which is the 12 nightly checks in the December count of about 30 calls a day. The run starts after the overnight bench runs end (about 10 hours) and before morning triage. Jenkins keeps the last 30 builds per job, so a build is not deleted that fast.
2. For each build with tests but no DONE event, create an event and sync it as in flow C.
3. This gives at-least-once delivery. During polling-only months it was also the safety check for the freestyle jobs.

### 9.5 Flow E: the poller (version 1 from July to mid-August; the freestyle jobs until they moved, October to December)

Trigger: a scheduled task, every 10 minutes. State: the events table. Its unique key (job and build number) tells the poller which builds it has already seen.

First poller (July to early August):

1. The task reads the job list from the mapping file and skips jobs marked "events" in config.
2. For each of the about 45 jobs it makes one Jenkins call that returns the job's last completed build.
3. It looks up that job and build number in the events table. If the row exists, it does nothing.
4. If there is no row, it inserts an event (the same insert as the event endpoint) and the normal sync of flow C runs. There was no product or version in the call, so it guessed the plan from the job name: the job name was matched against the patterns of the mapping file, a name with a release part went to that release's row, and a name without a release part went to the nightly plan of its product (the rule in section 8).
5. Weakness: it saw only the last completed build. If two builds of one job ended inside one 10-minute window, the older one was never seen. QA noticed a missing result in Jama.

Fixed poller (from the fix to December, used for the freestyle jobs):

1. The task keeps, for each job, the highest build number already stored in the events table.
2. For each job still marked "polling" it asks Jenkins for the builds newer than that number (one call for each job).
3. Each finished build above the stored number becomes an event, in order. Builds still running are left for the next poll.
4. The nightly reconcile still runs as a second safety check.

Polling for the freestyle jobs (mid-August to December): the same fixed poller ran for the about 30 freestyle jobs only: 30 jobs x 6 polls an hour x 24 hours = 4,320 calls a day, the "about 4,300" figure. This holds while all 30 freestyle jobs were still polled (mid-August to the first moves in October); it fell as jobs switched to events. Event jobs were skipped because of the per-job mode in config. When a freestyle job moved to the standard pipeline, its mode was switched to "events". Both paths used the same unique key, so a build could not sync twice.

Known weaknesses of version 1: about 6,500 Jenkins calls a day, mostly finding nothing; it could miss a build when two ended in one 10-minute window; the release had to be guessed from the job name. One filtered query per poll would have cost about 150 calls a day.

### 9.6 Flow F: recovery from wrong writes

A mapping bug writes PASSED on, say, 200 runs that really failed. Because each build has its own cycle, the damage stays in one cycle.

1. Pause the worker.
2. Mark the cycle as invalid in its name and description.
3. List exactly which runs were wrong from the results table, which keeps every status sent.
4. Re-run the sync from the saved Jenkins report into a new cycle.
5. Add a test for the bug before turning the worker back on.

### 9.7 Flow G: replay of a dead or failed event (trigger: someone runs the replay command)

1. A person runs the replay command with the job name and build number. Input: the event key. The command only changes the stored event; it does not call Jama.
2. The command sets the event status to new, sets the retry count to 0 and clears the lease.
3. The dispatcher claims it on its next run and flow C runs. The saved cycle id, if any, is reused, so no second cycle is made.
4. The sync is idempotent, so runs that were already set to the right status change nothing. If the cause was a bug in the service, the fix is released before the replay.

```
Operator -> replay command -> event row: status new
Dispatcher (5 s) -> claims it -> flow C -> done (or back to dead / failed with an alert)
```

### 9.8 Flow H: adding a new job or a new release plan (trigger: a new release starts, or a team adds a job)

1. The QA lead creates the release's test plan in Jama and its automated test groups, and puts the plan id and group ids in config.
2. The QA lead opens a pull request to the mapping file with the job pattern and the plan. A pipeline parameter can override the plan for one build.
3. For a new job, the team adds the one-line notify step to the post section of its pipeline (or the job moves to the standard pipeline), and the job is marked "events" in config.
4. Until the mapping exists, events of the new job are logged and skipped; they are never written to a wrong plan.
5. After the merge the next build of the job syncs as in flow C.

### 9.9 Flow I: what QA does after a sync (trigger: the chat summary arrives)

1. The service posts a summary after each sync: the job, the build, the cycle, the counts, and the list of tests that were not mapped (no key in the name, or a key not in this plan).
2. QA reads the list. For a test with no key QA renames the test to carry its Jama key (the key stays on later renames). For a key missing from the plan QA adds the test case to the plan's automated group.
3. The next build of that job picks up the fix. A past cycle is not changed, unless the build is replayed (flow G).
4. For a red run, QA links a bug to the failed run and reads the comment with the error and the build link.

### 9.10 Flow J: a manager reads a cycle while a sync runs (trigger: a manager opens the cycle)

1. The cycle exists as soon as the create call returns. Its description says "sync in progress".
2. Runs the service has not reached yet show NOT_RUN; runs already updated show their status. This lasts the sync time, usually a few minutes.
3. When the worker marks the event done, the description changes to the final counts and every mapped run has its final status.
4. Release reviews look only at release-candidate cycles, so a nightly cycle in progress is not in their view.

## 10. Reliability and error handling

| Failure | What the service does |
|---|---|
| Duplicate event | The unique key "job#build" is already stored, so the insert is ignored. Updates are idempotent too: setting PASSED twice is still PASSED |
| Service down when Jenkins calls | The notify step times out after 10 s, logs a line, and the build goes on. The nightly reconcile syncs it later |
| Test report not there yet (404) | Retry 3 times over 1 minute, then mark "no tests" |
| Jama 429 or 5xx | Retry with backoff and jitter. Use Retry-After if Jama sends it (Jama's documentation does not promise it). Throttle stays at 5 calls a second |
| Jama down for hours | The event waits and retries at longer gaps (1, 2, 4 ... up to 60 minutes). After 24 h it is marked dead and a chat alert goes out. Anyone can replay it |
| Crash halfway | The 15-minute lease runs out and the sweeper (every 5 seconds) returns the event to the queue. On the retry the worker looks for the cycle by its name before it creates one, so a crash after Jama made the cycle but before the id was saved still gives one cycle. Setting the same status twice changes nothing |
| A bug in the service code (not a network error) | The event is marked FAILED, not retried forever. A chat alert goes out; it can be replayed after a fix |
| Several builds end at once | Nightly jobs start together but end spread out because suites differ in length. When a few did end together, four workers shared one Jama limit; the worst queue wait was a few minutes. Nobody reads nightly results at 2 a.m. |
| Some updates fail | Only the failed rows are retried |
| OAuth token expires | Get a new one when less than 60 s are left (the same rule as Jama's client) |
| Clock drift between servers | Both use the company time server, so drift is seconds. If a real event were rejected, the nightly check still syncs it |
| Jenkins deleted the build | Jenkins keeps 30 builds per job and the check looks back one day, so this does not happen |
| Test renamed or key reused | A rename keeps the key. A wrong key goes to the unmapped list. Key reuse is forbidden by QA rule |

Retry rules in one table:

| Failure | Retryable | Where retried | Schedule | Limit |
|---|---|---|---|---|
| Jama 429 | Yes | Inside the call, then by the event | Backoff with jitter; Retry-After if sent | After the call-level tries the event goes back to the queue |
| Jama 5xx, timeout, network error | Yes | Same as 429 | Same | Same |
| Jama 4xx other than 429 (for example a bad request) | No | Not retried | Not applicable | Event marked failed, chat alert, replay after a fix |
| Test report missing (404) | Yes, briefly | Inside the sync | 3 tries over 1 minute | Then marked "no tests" |
| Runs not yet built by Jama | Yes | Inside the sync, then by the event | Check about every 16 seconds up to a limit, then the event schedule | Same event schedule |
| Key not in the plan or not found | No | Not an error | Not applicable | The test goes to the unmapped list |
| Bug in the service code | No | Not retried | Not applicable | Event marked failed, chat alert, replay after a fix |
| Event schedule | | Back to the queue | 1, 2, 4 ... up to 60 minutes between tries | Dead after 24 hours, chat alert |

The backoff inside one call protects one request; the event schedule protects the whole sync. The number of tries inside one call is a configuration value. It is bounded in words: all the backoff of one request must end well before the 15-minute lease and must not hold a worker thread for long, and a Retry-After value longer than that hands the event to the event schedule at once. The 24-hour limit is the total time an event may keep retrying; the gaps grow up to 60 minutes inside it.

Delivery guarantee: at-least-once delivery with idempotent processing, which gives the same result as exactly-once for this use. Order of events does not matter, because each build has its own cycle: an old build cannot overwrite a newer build's results.

Proof that no results were lost between JUnit and Jama: for every sync the service stores the number of JUnit cases, the number of runs updated and the unmapped list; these must add up. During the pilot, QA also compared each cycle by hand for two weeks.

The service never makes a Jenkins build fail; if Jama or the service breaks, the build still passes.

Single instance: if the VM is down, Jenkins goes on and the nightly check catches up. The database has a daily backup, kept for 90 days like the results rows. After a lost database the service can rebuild what Jenkins still keeps (the last 30 builds of each job, which the reconcile syncs again), and Jama still holds every cycle and run already written, so the official record is not lost. Events and results rows older than what Jenkins keeps exist only in the backup. Two instances could share the queue safely because of SKIP LOCKED; one instance was enough for the load.

## 11. Security and access control

- Not exposed: the service runs only on the internal network, behind TLS. Jenkins and the service share a network zone. There is no internet access to it. Only Jenkins calls it.
- Who can call it: every event has an HMAC-SHA256 signature over the raw body, made with a secret from the Jenkins credentials store. The service rejects bad signatures (401) and events older than 5 minutes (stops replays). An HMAC proves the sender and that the body did not change; with the timestamp it stops replays. A plain token proves only the sender. The cost was a few lines in the shared library.
- Least privilege in Jama: an OAuth client for a service account that can only write Test Center items in the three QA projects.
- Least privilege in Jenkins: a read-only API token (Overall/Read and Job/Read).
- Secrets: in the Jenkins credentials store and in the service's environment. Never in git, never in logs. The mask option hides the signature in Jenkins logs.
- Audit: every Jama change shows the service account as the editor, and each comment links to the Jenkins build. The QA lead, who owned the record, asked for both. Manual tests did not change at all.
- Data sensitivity: no customer data. Full payloads are not logged.
- Approval: the QA lead owned the Jama record, so the setup was agreed with QA first.

## 12. Performance, scale and cost

| Item | Figure |
|---|---|
| Median test end to last Jama update | about 3.4 min (about 1.5 min Jenkins archiving + about 5 s pickup + about 1.9 min sync work; the parts are rounded and add up to about 3.5 min) |
| 90th percentile | about 5 min (big release-candidate builds, or a few nightlies ending together); under version 1 about 12.5 min. The 90th percentile is taken over the synced builds of the same cloud and app jobs in each 2-week window, which is up to about 210 builds (about 15 synced a day x 14 days). The version 1 worst case is 10 min of poll wait + 1.5 min archiving + 1.9 min work = about 13.4 min; the 12.5 is a measured value just below it, because few builds hit the full wait |
| Median sync | about 35 results, about 45 Jama calls, about 1.9 min |
| Big release-candidate build (December) | about 500 results for at most about 420 runs, about 520 Jama calls, about 5 min end to end. The split of the calls and the time is in the note below the table |
| Events per day | about 40 arrive; about 15 synced (about 10 in December); about 25 merge smoke builds skipped |
| Jenkins calls per day | about 6,500 under version 1 (45 jobs x 6 polls an hour x 24) vs about 30 in December |
| Throttle | 5 Jama calls a second, shared by 4 workers |
| Cost | One small VM and one PostgreSQL container; the load is about 40 events a day |

Split of the Jama calls (calculated from the median and big-build figures). Median build: about 35 updates + 1 create + 1 to 2 pages of runs + readiness checks and comments on failed runs = about 45, so the checks and comments take about 7 calls (about 5 readiness checks and about 2 comments). Big build: results and runs are different counts (section 6.5). About 500 results make at most about 420 runs, one for each Jama case, so there are about 420 updates + 9 pages of 50 runs (420 / 50 = 8.4, rounded up) + 1 create + about 5 readiness checks = about 435 calls before comments. The about 520 figure holds when about 85 failed or blocked runs get a comment (520 - 435 = 85), about one run in five. The number of comments depends on how many runs failed.

Time of a big build: the end-to-end figure of about 5 min is the direct figure. With the 85 comments, 520 calls at 5 calls a second take about 104 s (1.7 min). Add the Jenkins archiving (1.5 min), the pickup (about 0.1 min) and the report fetch (about 0.1 min): 1.5 + 0.1 + 0.1 + 1.7 = 3.4 min. The time left for Jama to build about 420 runs is 5 - 3.4 = about 1.6 min. A median plan of about 35 runs takes about 80 s (1.3 min), so building 420 runs takes about 1.3 to 1.6 min, the same order. Jama's own response time adds to this.

Storage: about 15 synced events a day x about 35 results = about 525 rows a day in the results table; x 90 days = about 47,000 rows kept, plus about 1,350 event rows.

Events per day, nightly against release-candidate: about one release-candidate build a week across the three teams (June) is about 1 of about 105 synced events a week (15 x 7), so almost all synced events are nightly runs. In December about 10 a day were synced from about 12 jobs, which is about one nightly run for most jobs a day.

Scaling answers:

- 2,000 tests per build: use more parallel workers under one shared rate limit; skip updates for runs whose status did not change if cycles are reused; ask the Jama admin for a higher limit. The design does not change.
- 10 times the volume: a message broker instead of the database queue, more workers under one rate limit, and skipping unchanged runs.
- Why a database queue and not RabbitMQ or Kafka: volume was about 40 events a day, the service already needed a small PostgreSQL in the same Docker Compose file, so a table with a status and a lease time gave a durable queue with no new system to run.

## 13. Testing and quality

| Level | What it covered |
|---|---|
| Unit tests (JUnit 5, Mockito) | Key regex, status mapping, HMAC checks, the time window |
| Integration tests with WireMock (a fake HTTP server for Jama and Jenkins) | Paging, 429, 500, slow answers, a missing report. The 429 test returns 429 with Retry-After for a few calls, then 200, and checks the service waited, retried and lost no updates |
| Testcontainers PostgreSQL | The event queue, duplicate keys, two workers claiming at once (SKIP LOCKED) |
| Sandbox Jama project | A real end-to-end run before every release of the service |
| Real samples | Test report JSON saved from real Jenkins builds of all three teams |

Named negative cases: a missing signature, a wrong signature, an event older than 5 minutes, a duplicate event, a body with a missing field, a missing report (404), Jama answering 429 and 500, a slow answer, a key that is not in the plan, and a build with no key in the test names.

Rollout check: pilot with one team (firmware). For the first two weeks QA compared Jama with Jenkins for every cycle. The comparison found mapping gaps, not wrong statuses. Then the other teams joined.

## 14. Build, CI/CD, deployment and rollout

- The service has its own Jenkins pipeline: build, tests, Docker image, deploy to an internal Linux VM with Docker Compose (service plus PostgreSQL).
- Version 1 needed no Jenkins change, so a pilot with real users started within a few weeks (the pilot was ready in about eight weeks, before the next firmware release candidate). Version 2 came about three weeks later, after the Jenkins review.
- Stages of the service pipeline: build, unit tests, integration tests (WireMock and Testcontainers), image build, deploy. Each image is tagged with the pipeline's build number, so an earlier image can be started again with Docker Compose to roll the service back. The sandbox Jama end-to-end run is done before every release of the service.
- Rollback of the Jenkins side is easy: remove one line from the pipeline.
- Rollout order: firmware piloted version 1 in July. Cloud and app joined version 1 in late July. In mid-August the about 15 pipeline jobs (mostly cloud and app) switched to events. The about 30 freestyle jobs (mostly firmware) stayed on polling, about 4,300 calls a day, until they moved to the standard pipeline in October to December (project 3). Freestyle jobs cannot call a library step. A curl step in 30 jobs would have needed 30 hand edits and the secret and signing code in each. They moved to pipelines anyway, so they stayed on polling. In December polling was turned off, except the nightly safety check.
- For teams on the shared pipeline the change is no change at all; for the pipeline jobs it was one line added to the post section.
- Release-candidate and nightly cycles live in separate plans so that reviews see only release-candidate cycles.
- Handoff: a runbook, a replay command for dead events, and a handoff document for the QA tools owner.

## 15. Monitoring, alarms and operations

- Spring Boot Actuator health check.
- Micrometer counters: events received, synced and failed, Jama 429s. A timer for sync latency; that timer is where the 3.4-minute figure came from.
- Chat alerts: an event dead after 24 hours; a failed (non-retryable) event; a summary listing unmapped tests after each sync.
Signals and alerts:

| Signal | Meaning | Alert condition | Who reads it |
|---|---|---|---|
| Event dead | Jama or the service failed for 24 hours | Chat alert at 24 hours | QA tools owner and the team chat channel |
| Event failed | A non-retryable error | Chat alert at once | Same |
| Unmapped summary | Tests with no run in the plan | Posted after each sync | QA |
| Stuck queue | The oldest new event or a claimed event is too old | Alert when the oldest new event is older than the 15-minute goal, or a claimed event is older than its 15-minute lease | Service owner |
| Jama 429 counter | Jama throttling | A rising count is watched; no numeric threshold is set | Service owner |
| Health check | The service is up | Fails when the service is down | Service owner |

- Replay: a command lets anyone replay a dead or failed event after a fix.
- Operations: a runbook and a replay command were handed to the QA tools owner.

## 16. Incidents, bugs and fixes

| Date | What broke | Cause | Fix | Result |
|---|---|---|---|---|
| Pilot (July) | A failed test showed as passed in Jama | One Jama key had two JUnit results (one per heater model); the code kept the last result, not the worst | Worst result wins; the comment lists each model | Fixed; per-model detail added |
| Version 1 (July to August) | A result was missing in Jama | The poller looked only at each job's last completed build, so a build was missed when two ended in one 10-minute window | Track build numbers; add the nightly reconcile | Gone with events, because every build sends its own event |
| Early build (before July) | Step runs got the wrong status | A first attempt sent only the failing step | Read the run, keep the step order, send all steps | Correct run status computed by Jama |

## 17. Metrics and results

| Metric | Value | Meaning and how measured | Period |
|---|---|---|---|
| Manual Jama reporting time per week | about 6.0 h to about 0.9 h (-85%) | Time QA spent recording automated results in Jama. Time study with the QA lead, 3 weeks before and 3 weeks after. Triage (deciding why a test failed) is counted on neither side. 0.9 / 6.0 = 0.15, so the cut is 85% | June (before); late August to mid-September (after) |
| What made the 6 h | about 250 release-candidate results x about 1.2 min (find, set, paste, link) = about 5 h, plus about 1 h to create cycles and write summaries | Time study | June |
| What is left after | Link bugs to about 20 failed runs a week in release-candidate cycles (about 8% of about 250 results; about 2 min each), fix a few unmapped tests, read the summary | Time study | After |
| Test end to Jama, version 1 vs 2 | about 8.5 min to about 3.4 min (-60%) | Service timer; same cloud and app jobs, 2 weeks on version 1, 2 weeks on version 2. 3.4 / 8.5 = 0.40 | Late July to early August vs mid to late August |
| Test end to Jama vs manual | next business day to about 3.4 min | Jama last-activity date vs Jenkins build end | Before and after |
| Coverage of Jama | release-candidate runs only to every nightly and release-candidate run (smoke builds skipped by design) | Service logs | After |
| QA hours saved | about 5 h a week; December spot check still about 1 h after tests doubled | 6 - 0.9; a 1-week check in December. The time left is linking bugs, which depends on failures, not the number of tests | December |
| Jenkins calls for syncing | about 6,500 a day to about 30 a day | Version 1 logs (early August, all jobs polled); service logs (December, events only, about 12 jobs). Mid-August to December the freestyle jobs were still polled | Early August; December |
| Jama calls per sync | about 45 (median), about 520 (big release-candidate build, December) | 1 cycle + readiness checks + pages + updates + comments; the split is in section 12 | December |
| Adoption | All three teams' results in Jama by early August (on version 1, then version 2 for pipeline jobs); about 45 jobs mapped and about 15 synced builds a day | Mapping file | Early August |
| Jenkins build finish | about 1.5 min | Publish JUnit, archive evidence | Same in both versions |
| Wait before sync work | about 5 min average, up to 10 (version 1); about 5 s (version 2) | Poll interval vs worker pickup | Same periods |

Version 1 vs version 2:

| | Version 1 polling | Version 2 events |
|---|---|---|
| Trigger | Scheduled every 10 min; ask each of about 45 jobs for new builds | Jenkins sends an event at the end of the build |
| Context | Guessed the plan from the job name | The event carries product and version |
| Jenkins changes needed | None | One shared-library step, approved by the Jenkins admin |
| Bug | Could miss a build when two ended in one window | Gone: every build sends its own event |

The time saved did not vanish: about 5 hours a week went back to QA, and some went into writing tests on the framework (project 2). Most of the coverage growth came from the framework making tests faster to write.

How the latency is measured: the build API of Jenkins gives the test stage's end time; the last Jama update time comes from the service's own log. The same method was used for version 1 and version 2. The metric starts at the end of the test stage. It compares the same cloud and app jobs. The median includes nightly runs. A median hides the slow tail, so the 90th percentile (about 5 minutes) is the companion figure.

Sample sizes: each 2-week latency window covers up to about 210 synced builds (about 15 a day x 14 days), of which the cloud and app jobs are the part compared. Each 3-week time study timed about 5 QA engineers; at June suite sizes that is about 250 results a week x 3 weeks = about 750 results timed in the "before" study. The pilot's two-week hand comparison covered the firmware jobs only. With one team in three, that is about 15 / 3 = about 5 synced builds a day x 14 days = about 70 cycles compared by hand.

The time study cannot remove the effect that people knew they were being timed. The same tasks were timed before and after with the same people, the QA lead checked the numbers, and the change is large enough that a small bias does not change the result. The QA lead reviewed the time study and agreed the before and after numbers.

## 18. Decisions and trade-offs

| Decision | Options | Chosen | Why | Trade-off |
|---|---|---|---|---|
| Trigger | Poll, push, both | Push, plus a nightly poll safety net | Seconds of delay; about 30 Jenkins calls a day once polling was off (December). Polling adds a wait and many calls that find nothing | Needed a Jenkins change and approval |
| Started with polling | Wait for Jenkins approval, start with polling | Start with polling | Needed no Jenkins change; real users in weeks; the mapping problems showed early | Version 2 cost another three weeks and a switch |
| Event content | Full results in the webhook, small event plus pull | Small event plus pull | One source of truth (Jenkins already stores the report); a small Jenkinsfile with no parsing in Groovy; easy retry | Needs a Jenkins token and a network path |
| Processing | Synchronous, asynchronous | Asynchronous (202) | A sync takes minutes; builds never wait; Jama outages do not fail builds | Must track state and retries |
| Queue | In-memory, database table, broker | Database table: short claim with SKIP LOCKED, then a 15-minute lease; a sweeper frees expired leases | Durable; no long database locks; no new system; tiny load | Not built for very high volume |
| Workers | One, a pool | 4 threads under one shared Jama limit | When a few builds end together, the worst queue wait is a few minutes | The rate limit must be shared correctly |
| Where the logic lives | Plugin, per-pipeline script, service | Service | A plugin needs admin install and restarts and is harder to maintain; a script in every pipeline copies logic and secrets and a Jama error could fail a build. One service keeps mapping, retries, secrets and monitoring in one place | One more thing to run |
| Mapping | Separate file, Jama custom field, key in test name | Key in test name | Lives with the code, so a rename keeps the link; one regex for all languages. A separate file drifts | Test names get longer |
| Job-to-plan file | Web page, YAML | YAML in git | Changes once per release; a web page would take time | A pull request to change it |
| Cycles | One per release, one per build | One per build | Clean history; two builds never overwrite each other; order of events does not matter; Jama's cookbook suggests a cycle per release-candidate build | Many cycles, named by version plus build number |
| What goes to Jama | Every build, nightly plus release candidate only | Nightly plus release candidate only | Jama is the official record; about 25 smoke builds a day would bury the real results | Smoke results live only in Jenkins |
| Run update | PUT always, PATCH always | PATCH for no-step runs, PUT for step runs | Jama needs the whole steps array for step runs | Two code paths |
| Failure detail | Attachments, comments, step notes | Step notes or a comment plus build link | Fast and small; no logs uploaded to Jama | Logs live in Jenkins, not Jama |
| Jama auth | Basic, OAuth | OAuth client credentials | No user password; revocable | Token refresh logic |
| Build impact | Fail the build on a sync error, never fail | Never fail | QA and developers trust the pipeline | Jama can lag; the reconcile fixes it |
| Hosting | Cloud, internal VM | Internal VM with Docker Compose | Near Jenkins and Jama; low load; no exposure | Single instance |
| Freestyle jobs | Add a curl step to each, wait | Wait for the move to pipelines | Avoid 30 hand edits with secrets in each | Polling for a few months |
| Spreadsheet import | Weekly CSV import into Jama, a service | Service | Import still needs a person each week, runs a day late, never covers nightlies, and adds no build link or error text | One more thing to run |
| Existing tools | A ready-made integration, build a service | Build a small service | The custom mapping across three teams' report formats did not fit a ready-made option | Own code to maintain |
| Signing helper | Keep the crypto object in the pipeline step, keep it in a helper outside the saved pipeline state | Helper method outside the saved state | A crypto object cannot be saved in the pipeline state, so a step-scope object would crash the build | One more small method |
| Number of workers | 1, 4, more | 4 threads under one shared limit | Enough for about 15 syncs a day; when a few builds end together (a few means 3 to 4) the worst queue wait is a few minutes. Each worker mostly waits on Jama, so four threads share the 5-call throttle without raising the load on Jama | More threads would only queue on the same throttle |
| Throttle | Unthrottled, 1, 5 or 10 calls a second | 5 calls a second | A median sync needs 45 / 5 = 9 s of calls and a big build 520 / 5 = 104 s. At 1 a second a big build would need 520 s (about 8.7 min); at 10 a second it would need 52 s and sit closer to Jama's limit. 429 handling sits on top | Jama's own limit is set by the Jama instance |
| Lease length | 5, 15, 60 minutes | 15 minutes | A normal sync takes about 2 minutes and a big one about 5, so 15 minutes covers a slow one and still frees a crashed event quickly | Set from the sync times above |
| Time window of an event | 1, 5, 60 minutes | 5 minutes | Drift between servers is seconds, so 5 minutes is wide enough, and a replayed message is rejected after that | A very late real event is rejected; the nightly check syncs it |
| Notify timeout | 1, 10, 60 seconds | 10 seconds | A build must not wait on the service; the service answers in well under a second | A slow service means a missed event; the nightly check syncs it |
| Poll interval of version 1 | 1, 10, 60 minutes | 10 minutes | Met the 15-minute goal: 10 minutes of wait plus the work stays near it | Average wait of 5 minutes |
| Retention of results | 30, 90 days, forever | 90 days | Long enough for audits | Rows are purged daily |
| Dead limit | 1 hour, 24 hours, never | 24 hours | A Jama outage of hours should not page anyone, and a day is long enough for a person to react | Events older than a day need a replay |
| Complexity of the design | A simple loop, a bigger design | Signature check, lease queue, 4 workers, nightly reconcile | Each piece fixed a real risk: the HMAC stops anyone on the network writing to the official record; the lease stops a crash leaving an event stuck; the workers handle nights when several builds end together. Each piece was a few dozen lines; a message broker was skipped because the load was small | More parts than about 15 syncs a day strictly need |
| Why Spring Boot | Other stacks | Spring Boot | The team knew Java; it gives a REST server, scheduling, database access, retries and health checks with very little code; the team could own it after the internship | A JVM service needs more memory than a small script |
| Manual tests | Change them, leave them | Leave them | Testers still run manual tests in Jama; automated cycles hold only automated test groups; manual tests have their own cycle in the same plan | None |
| Edited test case mid-cycle | Move the run to the new version, leave it | Leave it | The run stays tied to the version the cycle was created with; Jama has an API to move a run, but it is a human decision for QA | Manual step |
| Plan ids | Hard-code, read config | Read config at startup; plan ids live in config | Admins can change fields and pick lists | Config to maintain |

## 19. Known limits and future work

Known limits:

1. One instance, no high availability.
2. No web page for the mapping; it is a YAML pull request.
3. Logs are links, not Jama attachments.
4. No automatic bug filing.
5. No flaky-test tracking in the service.
6. Step-level results only when the Jama case has steps.
7. The first poller asked each job on its own; one filtered query per poll would have cost about 150 calls a day.
8. The median latency includes nightly runs; nightly and daytime latency were not reported separately.

Future work: upload key logs as Jama attachments; open a bug for new failures with duplicate checks; track flaky tests from history; a small web page for the mapping; a second instance for high availability; batch the poller's Jenkins calls from day one (if polling were kept); a message broker and skipping unchanged runs at 10 times the scale.

## 20. Timeline

| Date | Milestone |
|---|---|
| June 2024, weeks 1 to 4 | Shadow QA for 3 weeks; time the manual Jama work; read the APIs; one-page design reviewed with the QA lead, the mentor and the Jenkins admin |
| July (weeks 5 to 8) | Version 1 (polling every 10 minutes); pilot with firmware QA; for two weeks inside July QA compares every cycle by hand; the pilot is ready by the end of July |
| Late July | Cloud and app jobs join version 1; QA's triage sheet gets a required cause pick list |
| Late July to early August | 2-week version 1 latency measurement |
| Mid-August | Version 2 (events); the about 15 pipeline jobs switch; 2-week version 2 latency measurement |
| Late August to mid-September | "After" time study (3 weeks) |
| October to December | Freestyle jobs move to the standard pipeline and switch to events; steps file read from October |
| December | Polling off except the nightly safety check; 1-week spot check of QA's Jama time (about 1 h); runbook, replay command, handoff document, final demo |

## 21. Lessons learned

1. Measure before building. The time study gave the baseline and showed where the hours went.
2. Start simple, then improve. Polling was the right first step: it got real users in weeks without waiting for approval. Next time, shape the code for events from day one so the switch is smaller.
3. Integrations fail, so design for it. Retries, unique keys and a nightly check mattered more than the happy path.
4. A helper tool must never break the main pipeline. The service could fail and the build still passed; that is why teams trusted it.
5. Report the slow cases, not just the typical time (the median and the 90th percentile together).
6. Check existing tools longer before building.
7. Report nightly and daytime latency separately, not only as one median.

Requirements work that shaped the service: the team sat with QA for three weeks and timed each step, asked what QA needed in Jama, wrote a one-page design, and reviewed it with the QA lead, the mentor and the Jenkins admin. Details such as the build-link comment and the unmapped list came from watching QA work. The Jenkins admin got the request with data, not only a request: the polling load, the missed-build bug, a 10-second timeout with no retry inside the build, and an easy rollback (remove one line). The Jenkins admin's worry was that webhooks from many jobs could slow Jenkins or hang builds. The answer was one shared-library step with a 10-second timeout and no retry inside the build, plus the data that once every job used it, it would replace about 6,500 polling calls a day with about 30. The admin approved it. Adoption was helped by making it a one-line change (or no change for the shared pipeline), by showing the time saved in the pilot, and by making failures visible in chat.

Reading Jama's documentation and testing in a sandbox before writing the poller is how the team found that runs cannot be created directly and that steps need the full ordered array.

## 22. Where sources give different figures

| Topic | Figure used here | Other figure |
|---|---|---|
| Latency vs manual | next business day to about 3.4 min | One statement gives about 3 minutes; the other gives 60% lower latency, against the polling version (about 8.5 to about 3.4 minutes) |
| Events per day | about 40 arrive, about 15 synced (about 25 smoke builds skipped) | In December about 10 a day synced, after jobs were merged |
| Jenkins calls | about 6,500 a day (45 jobs polled separately) | About 150 a day with one filtered query per poll; about 4,300 a day while only freestyle jobs were polled (mid-August to December) |
| Test cases per Jama run | worst result wins | An earlier version kept the last result |
| Latency p90 | about 5 min (events), about 12.5 min (polling) | The median is about 3.4 and about 8.5 min |
| Time saved | about 5 h a week (6 - 0.9) | December spot check about 1 h of QA Jama time |
| Median build-up | about 3.4 min (service timer) | The rounded parts 1.5 min + 5 s + 1.9 min add up to about 3.5 min |
| Version 1 median build-up | about 8.5 min | The rounded parts 1.5 + 5 + 1.9 add up to about 8.4 min |
| Version 1 90th percentile | about 12.5 min (measured) | The worst case 10 + 1.5 + 1.9 = about 13.4 min |
| Latency in another description | next day to about 3 minutes | Another description says "status-update latency by 60%"; the 60% holds against the polling version only |
| Readiness check spacing | about every 16 seconds (80 s / 5 checks) | A shorter description says every few seconds with a time limit; a few seconds would give about 16 checks and about 56 calls, which does not fit the median of about 45 calls |
| Big release-candidate build | about 5 min end to end, including the 1.5 min of Jenkins archiving | The time without the archiving is about 3 min (about 1.7 min of calls + about 1.3 to 1.6 min of run building). The figure of about 520 calls holds with about 85 comments on red runs; without comments it is about 435 calls (section 12) |
