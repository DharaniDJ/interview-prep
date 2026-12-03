# Rheem: Projects and Flows

Labels: [you said], [prep], [public]. Everything in this file beyond the three resume bullets is [prep] unless a [public] label is shown. All service names (`jama-sync-service`, `qa-pipeline-lib`, `econet-e2e`, `wh-sim`, `svc-jama-sync`) are made up in the prep docs. No code or internal Rheem doc was available to verify them.

---

# Project 1. Jenkins to Jama sync service

## What and why
- Problem [prep]: automated tests ran in Jenkins; the official record was Jama. QA copied results by hand, about 6 hours a week, and Jama lagged by a day.
- Goal [you said, bullet]: connect Jenkins pipelines to Jama via event-driven REST callbacks, cut manual QA time by 85%.
- Your part [prep]: design, code, tests, rollout, runbook. Mentor reviewed; Jenkins admin approved the library step; Jama admin made the service account.

## Components

| Component | Job | Basis |
|---|---|---|
| `notifyJamaSync` step in `qa-pipeline-lib` | Builds JSON event, signs with HMAC-SHA256, POSTs to the service, never fails the build | [prep] |
| `JenkinsEventController` | Checks HMAC and 5-minute time window, saves event with unique key `job#build`, returns 202 | [prep] |
| `SyncWorker` | 4 threads sharing one Jama limit (5 calls/s); each claims an event with a 15-minute lease | [prep] |
| `JamaClient` | OAuth token cache, paging (max 50), throttle, retry | [prep]; Jama facts [public] |
| `JenkinsClient` | Read-only fetch of test report with `tree` | [prep]; API [public] |
| `KeyResolver` | Test name to Jama key to item id, cached | [prep] |
| `Reconciler` (nightly) | Finds builds with tests but no finished event | [prep] |
| PostgreSQL | Events, per-test results, key cache | [prep] |
| Mapping YAML in git | Jenkins job pattern to Jama project and test plan | [prep] |

```
Jenkins build ends -> junit step -> notifyJamaSync -> POST /api/v1/events/jenkins (signed)
   -> service: verify, store, 202
   -> worker: GET testReport (+ steps.json) -> map keys -> POST testcycle -> GET testruns
      -> PATCH/PUT testruns, POST comments on failures
   -> nightly reconcile for missed builds; Teams alert when an event is dead after 24 h
```

## Flow A: normal sync (event-driven, v2) [prep]

| # | Component | Step | Data in / out |
|---|---|---|---|
| 1 | Jenkins pipeline | Tests run, `junit` step stores the JUnit report | JUnit XML |
| 2 | `notifyJamaSync` | `post { always }`: build JSON (job, build, buildUrl, result, commit, product, version, sentAt); sign body with HMAC-SHA256 from Jenkins credential `jama-sync-hmac`; `httpRequest` POST, 10 s timeout, header `X-Signature: sha256=<hex>` (masked) | In: env vars. Out: HTTP 2xx |
| 3 | Controller | Missing or bad signature gives 401 (constant-time compare). Reject if `sentAt` older than 5 minutes. Insert event with unique key; duplicate is a no-op. Jobs not in the mapping (merge smoke builds) are logged and skipped. Return 202 | Raw body in; 202 out |
| 4 | Dispatcher | `@Scheduled` every 5 s. `claimNext` is one short transaction: `SELECT ... FOR UPDATE SKIP LOCKED`, set CLAIMED and `lease_until = now + 15 min`, commit. No DB lock is held during HTTP calls | Event row |
| 5 | Worker | `GET {buildUrl}testReport/api/json?tree=suites[cases[className,name,status,duration,errorDetails,skippedMessage]]`; also `GET {buildUrl}artifact/evidence/steps.json` if present (only from Oct, standard pipeline) | JSON report |
| 6 | KeyResolver | Regex finds Jama key in test name (`WHFW_TC_1042_...` to `WHFW-TC-1042`), then `GET /abstractitems?documentKey=WHFW-TC-1042`, cached | Jama item id |
| 7 | JamaClient | `POST /testplans/{planId}/testcycles` once per build; cycle id saved before going on. Cycle name like `2.4.1-rc3 - Jenkins #457`, `testRunGenerationConfig.testGroupsToInclude` limits to automated groups | Cycle id |
| 8 | JamaClient | `GET /testcycles/{cycleId}/testruns` (50 per page) to map test case id to run id | Run ids |
| 9 | JamaClient | No-step runs: `PATCH /testruns/{id}` replace `/fields/testRunStatus`. Runs with steps: `PUT /testruns/{id}` with the full steps array in order. Failed or blocked runs: comment with error text and Jenkins link | Status per run |
| 10 | Worker | Throttle 5 calls/s; retry 429 and 5xx with backoff; save per-test result rows; mark DONE; cycle description changes from "sync in progress" to final counts | DB rows |
| 11 | Reconciler | Nightly: sync builds with tests but no DONE event | |

Status mapping [prep]:

| Jenkins JUnit | Jama |
|---|---|
| PASSED, FIXED | PASSED |
| FAILED, REGRESSION | FAILED |
| SKIPPED with message starting `BLOCKED:` | BLOCKED |
| SKIPPED, other message | NOT_RUN |

Many JUnit results for one Jama key (one test per heater model): worst wins, order FAILED, BLOCKED, PASSED, NOT_RUN. The comment lists each model [prep].

Jama API rules this relies on [public, Jama REST API Cookbook and reference]: test runs cannot be created directly, a test cycle in a test plan generates them; valid statuses PASSED, NOT_RUN, FAILED, INPROGRESS, BLOCKED; lists return 20 by default and at most 50 per page; OAuth client credentials at `/rest/oauth/token`; Jama can return 429.

## Failure paths [prep]

| Failure | Behavior |
|---|---|
| Duplicate event | Unique key `job#build`, ignored |
| Service down | Notify step times out in 10 s, logs, build continues; nightly reconcile syncs later |
| Report 404 | Retry 3 times over 1 minute, then mark "no tests" |
| Jama 429 or 5xx | Backoff with jitter, `Retry-After` if sent; throttle stays 5 calls/s |
| Jama down for hours | Retry at longer gaps (1, 2, 4 ... 60 min); dead after 24 h with Teams alert |
| Worker crash | Lease expires, sweeper re-queues; cycle id saved first so no second cycle; same status set twice changes nothing |
| Code bug (not network) | Event FAILED, no endless retry, Teams alert, replay after fix |
| Several builds end together | 4 workers share Jama limit; worst wait a few minutes (CONFIRM) |
| Partial update failure | Only failed rows retried |
| OAuth token near expiry | New token when less than 60 s left |
| Bench fails health check, no tests run | Pipeline library writes a JUnit file listing the shard's planned tests as skipped with `BLOCKED: <bench> failed health check` |
| Test without key | Listed as unmapped in the Teams summary, never dropped silently |

## Data model [prep]
- Event row: key `job#build`, raw body, status (new, CLAIMED, DONE, FAILED, dead), `lease_until`, attempt count.
- Per-test result rows; key-to-item-id cache; mapping YAML (job pattern to project and plan; nightly runs to a "Nightly" plan per product; RC runs to the release plan).
- One cycle per build, so event order does not matter.

## Integrations and auth [prep]
- Jenkins side: HMAC secret in Jenkins credentials; read-only API token (Overall/Read, Job/Read).
- Jama side: OAuth client for service account `svc-jama-sync` limited to Test Center items in three QA projects. Jama shows that account as editor; each comment links the build.
- Network: internal only, behind TLS.

## Numbers and how measured [prep]

| Number | How measured |
|---|---|
| About 6 h to about 0.9 h a week (85%) | Time study with QA lead, 3 weeks before (June) and 3 weeks after (late Aug to mid-Sep). About 250 results x 1.2 min + about 1 h setup before. Triage not counted |
| Next business day to about 3.4 min | Jama last-activity date vs. build end; service timer |
| About 8.5 to 3.4 min (60%) | Same cloud and app jobs, 2 weeks on polling v1 vs. 2 weeks on v2. v1: 1.5 min Jenkins archive + about 5 min poll wait + 1.9 min work; v2: 1.5 + about 5 s + 1.9 |
| p90 about 12.5 to about 5 min | Marked CONFIRM |
| About 6,500 to about 30 Jenkins calls a day | v1 logs early Aug (45 x 6 x 24); service logs Dec |
| About 45 Jama calls per median sync (about 35 results); about 520 calls and about 5 min for a 500-result RC build | Derived |

## Decisions and trade-offs [prep]

| Decision | Chosen | Rejected | Why |
|---|---|---|---|
| Trigger | Push event plus nightly safety poll | Poll only | Seconds of delay, far fewer calls |
| Event content | Small event, service pulls the report | Full results in webhook | One source of truth, simple Jenkinsfile, easy retry |
| Processing | Async, 202 | Synchronous | Builds never wait |
| Queue | DB table with short claim and lease | In-memory, broker | Durable, no new system |
| Mapping | Key in test name | Separate file, Jama custom field | Lives with code, one regex |
| Cycles | One per build | One per release | Clean history |
| Sent to Jama | Nightly and RC only | Every build | Jama is the official record |
| Auth | OAuth client credentials | Basic | No user password |
| Build impact | Never fail build | Fail on sync error | Trust in pipeline |
| Hosting | Internal VM, Docker Compose | Cloud | Near Jenkins and Jama |

## Testing and deployment [prep]
- JUnit 5 and Mockito unit tests (key regex, status mapping, HMAC, time window).
- WireMock for Jama and Jenkins (paging, 429, 500, slow, missing report); Testcontainers PostgreSQL for queue and `SKIP LOCKED`; sandbox Jama project before each release; saved real report JSON from three teams.
- Own Jenkins pipeline: build, tests, Docker image, deploy to internal Linux VM with Docker Compose (service plus PostgreSQL). Spring Boot Actuator health, Micrometer counters and timer. Runbook and handoff to QA tools owner.
- Line coverage: not stated; CONFIRM.

## Lessons [prep]
Measure before building; integrations fail so design for it (retries, unique keys, nightly check); a helper must never break the main pipeline.

## Known gaps [prep]
One instance, no high availability; mapping is a YAML pull request; logs are links not attachments; no automatic bug filing; no flaky tracking; step-level results only when the Jama case has steps.

Verified: Jama and Jenkins endpoint behavior [public]. Rheem's actual implementation: not verified, no source.

---

# Project 2. End-to-end test framework

## What and why
- Problem [prep]: tests checked one layer at a time (app screen, cloud, firmware bench), so hand-off bugs were found late and many red results were false alarms.
- Goal [you said, bullet]: framework processing multi-source test data for mobile apps, cloud integrations and IoT water heaters; better accuracy; QA scales without extra headcount.
- "Multi-source test data" meaning [prep]: inputs (model matrix YAML, device and account pool, Jama test case) and evidence (app screens and screenshots, MQTT and REST cloud data, device or simulator state).
- Your part [prep]: framework core, step library, device adapters, evidence timeline, verdict rules, about 35 tests, QA workshop. QA wrote about 175 tests; cloud team built the simulated heater; app team added accessibility IDs; lab owned benches.

## Architecture [prep]

| Component | Job |
|---|---|
| JUnit 5 test | Name carries Jama key, runs once per model |
| Step library | `app.setTemperature()`, `cloud.awaitReported()`, `device.assertSetpoint()` |
| `AppDriver` + page objects | Appium, UiAutomator2 (Android), XCUITest (iOS) |
| `CloudClient` | REST login and data plus MQTT subscriber (Eclipse Paho) on desired and reported topics |
| `DeviceAdapter` | `BenchDevice` (control board over serial through bench PC) and `SimDevice` (adapter for cloud team's simulated heater, `wh-sim`) |
| `DeviceLease` | One heater per test; reset to a baseline and check it |
| Model matrix (YAML) | Modes, setpoint limits, features per model |
| `Evidence` | One timeline from all sources, screenshots, logs; runner clock |
| `Verdict` | PASSED, FAILED, BLOCKED, NOT_RUN |
| Reporter | JUnit XML with Jama key plus evidence bundle |

```
JUnit test -> step library -> AppDriver | CloudClient | DeviceAdapter
           -> Evidence timeline -> Verdict -> JUnit XML + bundle -> Jenkins -> jama-sync-service -> Jama
```

## Flow B: one end-to-end test run (set temperature) [prep]

| # | Component | Step | Data |
|---|---|---|---|
| 1 | Test | Parameterized over models with setpoint control (from model matrix) | Model |
| 2 | `DeviceLease` | Lease one heater, set baseline (for example 120F, Energy Saver), wait until heater reports it; if it never does, BLOCKED | Serial, account |
| 3 | `AppDriver` | Log in, open heater, set temperature to model-clamped target (125F) | Tap event at t=0 |
| 4 | `CloudClient` | `awaitDesired` within 5 s (MQTT desired `@SETPOINT`) | Message |
| 5 | `CloudClient` | `awaitReported` within 15 s | Message |
| 6 | `DeviceAdapter` | `assertSetpoint`: bench reads board by serial; or simulator state | Value |
| 7 | `AppDriver` | `awaitShownTemperature` within 20 s | Screen value |
| 8 | `Evidence` | Join events by serial number and new value on the test runner's clock (devices have different clocks); app transaction ID links tap to desired message only | Timeline JSON |
| 9 | `Verdict` | All checks pass in time = PASSED; product wrong = FAILED; setup not ready = BLOCKED with reason; feature missing on model = NOT_RUN | JUnit XML (BLOCKED written as skipped with `BLOCKED:` prefix) |

Time limits 5, 15, 20 s are examples; real limits should come from the Jama requirement (CONFIRM) [prep].

Public protocol facts used [public, open-source pyeconet client and Rheem EcoNet page]: login by REST, live updates over MQTT with TLS, topics `user/<account_id>/device/desired` and `.../reported`, fields such as `@SETPOINT`, `@MODE`, `@ENABLED`, `@AWAY`, `@RUNNING`. The prep says to avoid host names, ports and vendor names in the room.

## What cut false alarms (in order of impact, CONFIRM order) [prep]
1. Wait on events, not fixed sleeps.
2. Known start state per test.
3. One heater per test (own pool file in Sep; Jenkins bench pools from Oct).
4. BLOCKED vs FAILED split.
5. Model-aware tests.
6. Stable app locators (accessibility IDs).
7. One retry, only for setup errors, logged.
8. Quarantine lane for flipping tests.

## How a QA engineer adds a test [prep]
Pick Jama case, copy key into test name, copy a template (about 30 lines), use step calls, add a model feature to the matrix if needed, run locally on the simulator, open a PR (reviewed by you at first, later by QA peers).

## Data model [prep]
Model matrix YAML; device and account pool; evidence timeline JSON (test, device, events with `t`, `src`, `what`, `txn`, verdict); `steps.json` (step number and status) for Jama cases with steps, from October.

## How measured [prep]

| Number | Method |
|---|---|
| False alarms 2.5 to 0.75 per 100 results (70%) | Same about 120 cloud test cases, 20 nights Aug (old tools) vs 20 nights Nov (rebuilt on framework). A false alarm is any red result (FAILED or BLOCKED) not labeled Product bug in QA's triage sheet. About 2,400 results per window: about 60 vs about 18 false alarms. Required cause label from late July. Product-bug results about equal in both months (CONFIRM) |
| About 3 to about 1 false alarm per night | 120 x rate |
| About 380 nightly results in Nov at about 0.8 per 100 | Same labels (CONFIRM) |
| Test writing about 1.5 days to about 3 h (75%) | Before: QA estimate for 10 tests with old tooling. After: timed on those 10, median |
| About 210 new cases: QA 175, you 35 | Jama "automated" field and git history. QA about one day a week each, Oct to Dec, about 500 h |
| Team 5 to 5 | |

## Decisions and trade-offs [prep]
One framework with three adapters vs separate tools; Java + JUnit 5 vs Python + pytest (Java chosen, CONFIRM); event waits vs sleeps; all sources must agree vs UI only; BLOCKED vs FAILED; bench and simulator both, compared weekly; leased devices vs shared accounts; one setup-only retry; runner clock; evidence on key steps and failures only.

## Failure handling [prep]
BLOCKED with reason for setup failures; Teams alert to lab or test owner; retry once for setup errors only; quarantine lane; weekly bench-vs-simulator comparison to catch simulator drift.

## Testing, deployment [prep]
Tests run through Jenkins (project 3). Android covered all flows; iOS main flows first. Phone count limits app parallelism.

## Lessons [prep]
Trust matters more than pass rate; separate "product broken" from "setup broken"; build for the people who will write the next hundred tests.

## Known gaps [prep]
Simulator drift; phone count; human labels; no load or security testing; water-and-heat tests stay manual.

Verified: pyeconet and EcoNet facts [public]. Simulator, benches, counts: not verified.

---

# Project 3. Regression suites and standard Jenkins pipelines

## What and why
- Problem [prep]: regression was slowest part of a release; benches booked by spreadsheet and chat; firmware flashed by hand; about 45 jobs, each built differently with different reports.
- Goal [you said, bullet]: expand automated regression across hardware and cloud pipelines, standardize execution through Jenkins CI/CD.
- Your part [prep]: standard pipeline, bench locking, flash and health-check steps, moved firmware and cloud jobs. App team moved their own jobs with your guide. Lab set up bench resources. QA lead chose what to automate.

## Components [prep]

| Component | Job |
|---|---|
| `standardTestPipeline` | One declarative pipeline for every team |
| `benchHealthCheck`, `flashFirmware` | Readiness check; firmware load and version read-back |
| `runSuite` | Runs `econet-e2e` tests by tag and shard |
| `publishResults` | `junit` + `archiveArtifacts` |
| `notifyJamaSync`, `notifyTeams` | Results to Jama (project 1) and summary |
| Lockable Resources | Bench and phone pools, reservations |
| JenkinsPipelineUnit tests + sandbox job | Safe library releases |

A team's Jenkinsfile [prep]: `@Library('qa-pipeline-lib@v1.6') _` then `standardTestPipeline(product, suite, lane, benchPool, benches, firmware, version, shards, timeoutHours)`.

## Flow C: a bench-lane regression run [prep]

| # | Component | Step |
|---|---|---|
| 1 | Trigger | Nightly, release candidate, or staging deploy (cloud). Merge to main runs smoke only (about 15 min, sim and API lanes) |
| 2 | Prepare stage (agent label `linux`) | `validateConfig`, `fetchArtifacts`, `stash` firmware |
| 3 | Bench lane (`when { beforeAgent true; ... }`, agent `hil-lab`) | `unstash`; `lock(label: benchPool, quantity: benches, variable: 'BENCH')`; job queues if none free |
| 4 | Inside lock | `timeout(hours)` starts after the lock so queue time does not count; collect numbered `BENCH0`, `BENCH1` variables |
| 5 | `benchHealthCheck` | Broken bench: its shard written as BLOCKED, `updateLock` removes the pool label and adds `needs-repair` with a note, lab alerted. Waiting jobs are not woken by label changes |
| 6 | `flashFirmware` | Flash, read back version; failure treated as broken bench |
| 7 | `runSuite` | One shard per healthy bench; shards by past run time |
| 8 | `post { always }` inside the lane stage (workspace exists) | `publishResults`, `notifyJamaSync`, `notifyTeams` |
| 9 | Lock released | Even if the build failed |

| Lane | Runs on | Example tests |
|---|---|---|
| Bench | Lab PC + real control boards | Mode changes per model, setpoint limits, fault codes, power-loss recovery, Wi-Fi reconnect |
| Sim and API | Linux agents + `wh-sim` + staging cloud | Login, device list, desired to reported per field, alerts, schema checks |
| Mobile | Mac agent + phones | Login, set temperature, mode, Away, energy and alerts screens |

Run times [prep]: sim, API and mobile about 5 h nightly; bench about 10 h; outer timeout 24 h; inner default 8 h.

## Migration flow [prep]
Inventory 45 jobs; build library with firmware first; for one week old and new jobs take turns on alternate nights on the same build and results are compared test by test; switch when they match; disable old job and keep 30 days; repeat for cloud; app team moves with a guide.

## Suite growth [prep]

| Suite | Before | After |
|---|---|---|
| Firmware (bench) | about 40 | about 140 |
| Cloud (API, MQTT, sim) | about 120 | about 200 |
| App (Appium) | about 50 | about 80 |
| Total | about 210 | about 420 |

Picked by risk: most-used features, safety-related faults, past escaped bugs, high-priority Jama requirements with no automated test. Not automated: water-and-heat tests, installation checks, look-and-feel.

## Numbers [prep]

| Number | Method |
|---|---|
| 4 to 1.5 working days, firmware regression | Before: 0.5 booking and flashing + 2.5 attended runs + 1 manual. After: one unattended about 10 h overnight run + 0.5 review + 1 manual. Release calendar and QA plan. Early data from first releases after the switch; release count unknown, drop claim if none ran |
| App and cross-layer about 2 watched days to about 5 h overnight | Jenkins run times (cloud API suite already ran nightly) |
| About 45 to about 12 jobs | Jenkins |
| Bench time reserved about a third to about 70% | Before: booking spreadsheet. After: lock start and end from build logs. Two different sources |
| New suite setup about 1 day to about 1 h | Your estimate |

## Decisions and trade-offs [prep]
Shared library vs copied templates (risk: one bad change hits all, so version pins); declarative with script blocks; Lockable Resources vs spreadsheet or one agent per bench; BLOCKED and remove from pool vs fail job; shards by past run time; smoke on merge, full nightly; one team at a time migration; one setup-only retry.

## Library safety [prep]
Version tags (`@v1.6`), protected branch with review, JenkinsPipelineUnit tests plus a sandbox job, trusted global library. Optional story (CONFIRM): one library change broke every job and was rolled back in about 10 minutes; if not true, drop it.

## Public facts [public]
Lockable Resources plugin: labels as pools, quantity, numbered variables, resource properties as environment variables, `updateLock`, reservations. Jenkins `httpRequest` step.

## Lessons [prep]
Standardize boring parts; shared hardware needs a queue; move one team at a time and compare before switching.

## Known gaps [prep]
Bench lane still about 10 h; no change-based test selection; no dashboard; some hardware tests stay manual.

Verified: plugin behavior [public]. Rheem lab layout, counts: not verified.

---

# How the three projects connect [prep]

```
02 framework (tests app + cloud + device) -> 03 standard pipeline (same run rules) -> 01 sync service (results to Jama)
   JUnit XML + evidence bundle                 junit step + notify event                 Jama cycle + runs
```
