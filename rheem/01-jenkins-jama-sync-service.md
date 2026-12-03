# Interview Prep: Jenkins → Jama Sync Service (Rheem, 2024)

Resume bullet under review:

> Advanced Technology Integration: Designed and implemented a Spring Boot CI/CD integration service connecting Jenkins pipelines to Jama test management via event-driven REST callbacks -- cutting manual QA workflow time by 85% and reducing test status update latency by 60%.

Speaker: Dharani Chinta, Systems Software Engineering Intern, Rheem Manufacturing, Montgomery, AL (Jun–Dec 2024).

Read `00-overview.md` first. Names marked *(made up)* are examples. Numbers come from the numbers model (overview, section 5). Items marked **[CONFIRM]** need your real answer (section 8).

---

## SAFE MODE: say this part in the interview

Numbers match `00-overview.md` section 0.3. Rules are in section 0.
Everything below this section is background. Don't quote its numbers or stories.

### Bullet (weight: High, lead story)

*Engineered a Spring Boot service linking 45 Jenkins jobs to Jama Connect via event-driven REST callbacks, cutting QA's manual reporting time by 85% and status delay from next day to ~3 minutes.*

Numbers to say and how to back them: `00-overview.md` section 0.3.

### Safe 60-second version

"At Rheem, our tests ran in Jenkins. But the official test record was Jama Connect. Nothing connected the two. So QA typed the results into Jama by hand. It took most of a day each week, and Jama was often a day behind.

I built a small Spring Boot service to connect them. When a build ends, Jenkins sends my service a short message. The service answers right away. Then it reads the test report from Jenkins. It finds the Jama ID in each test name. And it updates the matching test runs in Jama. It retries on errors, ignores repeats, and never breaks a build.

It covered about 45 jobs from three teams. QA's manual reporting time dropped by about 85%, from about 6 hours a week to under 1. And results reached Jama in about 3 minutes, not the next day."

### Safe STAR speech (about 4 minutes)

**Situation.** "I was a Systems Software Engineering intern at Rheem in 2024. Rheem makes water heaters, and many connect to the EcoNet app. So one release can touch the heater's firmware, the cloud and the app.

Our automated tests ran in Jenkins. But the official test record was Jama Connect. In Jama, each test is linked to a requirement. Managers use it to decide if a release is ready.

Nothing connected the two tools. So QA opened each Jenkins report and typed the results into Jama by hand. It took most of a day every week. And Jama was often a day behind."

**Task.** "My task was to connect Jenkins and Jama. Results had to reach Jama on their own, in the right place, within minutes. It had to work for three teams: firmware, cloud and app. And it could never slow down or break a build. This part was mine: the design, the code, the tests and the rollout. My mentor reviewed my design and my code."

**Action.** "First, I timed the manual Jama work with QA. That gave me a baseline.

Then I studied the Jama REST API. One rule shaped the design. You can't create a test run directly. You create a test cycle in a test plan, and Jama creates the runs. Then you update each run.

I built the service in Spring Boot, because the team knew Java. I made it event-driven. When a build ends, a shared Jenkins step sends a small message to my service. The service checks it, saves it, and replies right away. A background worker does the real work. It reads the test report from Jenkins. It finds the Jama ID in each test name. It creates the cycle and updates each run. Failed tests get a comment with the error and a link to the build.

I also designed for failure. Each build has a unique key, so a repeat message does nothing. If Jama is busy or down, the service waits and tries again. A nightly check catches any build it missed. And if my service has a problem, the build still passes."

**Result.** "It covered about 45 test jobs from three teams. QA's manual reporting time dropped by about 85%, from about 6 hours a week to under 1. We timed it for 3 weeks before and 3 weeks after. What was left was linking bugs to failed tests, which needs a person. Results reached Jama in about 3 minutes, not the next day. So release reviews used current data."

**Lessons.**
1. "Measure before you build. The baseline made the result clear."
2. "Integrations fail, so design for it. Retries, unique keys and a nightly check mattered most."
3. "A helper tool must never break the main pipeline. That is why teams trusted it."

### Safe answers for the risky questions

**"85% of what?"**
"Of the time QA spent typing automated results into Jama. It is not 85% of all QA work. It went from about 6 hours a week to under 1."

**"How did you measure it?"**
"With a simple time check. We timed the Jama work for a few weeks before and a few weeks after. The QA lead agreed with the result."

**"How many jobs and teams?"**
"About 45 test jobs, from three teams: firmware, cloud and app. About 30 were older freestyle jobs, mostly firmware."

**"How many results or API calls?"**
"I don't want to give you a number I can't back up. It was enough that typing it took about 6 hours a week."

**"Where do the 3 minutes go?"**
"Most of it is Jenkins saving the test report, then my service writing to Jama. No time is spent waiting for a person or a timer."

**"Your resume says 60% faster status updates." (only if an old resume says it)**
"The real change was next day to minutes. 60% was a narrower comparison. I'd rather talk about the big change."

**"Why event-driven and not polling?"**
"Polling adds a wait. Results sit until the next check. It also makes many calls that find nothing. An event starts the work the moment a build ends. A nightly check covers anything an event missed."

**"Did you look at existing tools first?"**
"I don't remember a ready-made option that fit. The deciding factor was our custom mapping across three teams' tests. Next time I'd spend more time on that check."

**"Who approved a tool writing to the official record?"**
"The QA lead owned the Jama record, so we set it up with them. Every change shows the service account as the editor. And every result links to its Jenkins build. That makes it easy to audit."

**"What was the hardest part?"**
"Mapping tests to Jama. Every automated test needed its Jama ID in its name. A test without one went to an 'unmapped' list. So no result was ever lost quietly."

**"What if it writes wrong results?"**
"Each build has its own Jama cycle. So a bad sync stays in one cycle. First, I'd stop the worker and mark that cycle invalid. Then I'd re-run the sync from the saved Jenkins report. And I'd add a test for the bug."

**"How did you keep it secure?"**
"It ran only on the internal network. It used a service account that could only write test results. Secrets stayed in the credential store, never in code or logs."

**"What would you do differently?"**
"Report the slow cases, not just the typical time. And check existing tools longer before building."

---

## 0. Read this first: does the bullet make sense?

**Short answer: yes, it can be built, and teams do build it.** Jama's own REST cookbook says much of Jama's own regression library is automated, and their tools post results through this same API. Two parts need care: the "60%" needs a clear baseline, and the "Advanced Technology Integration:" label reads like a heading.

| Part of the bullet | Real-world check | Verdict |
|---|---|---|
| "Spring Boot CI/CD integration service" | A small Spring Boot REST service is a normal choice for this. It runs as one jar or one Docker container. | Realistic |
| "connecting Jenkins pipelines to Jama test management" | Jama has a REST API for its Test Center: create a test cycle, find the test runs, update their status. Jenkins pipelines can send HTTP requests with the HTTP Request plugin (`httpRequest` step). | Realistic |
| "via event-driven REST callbacks" | When a build ends, Jenkins sends a small HTTP event to the service. The service then calls Jenkins's REST API back to read the test report. | Realistic. Explain it in plain words (section 3.1). |
| "cutting manual QA workflow time by 85%" | Fits if QA spent ~6 h a week typing results into Jama and now spends ~0.9 h. You need a before/after time study to back it, and you must say what was counted. | Plausible; keep the time study ready |
| "reducing test status update latency by 60%" | Too small if the old way was manual. Next day → 3 minutes is more than 99%. It only makes sense against an earlier automated version, such as your first polling design. | Needs a baseline. Say "vs. my first, polling version" or change the wording. |

### Jama rules that shape the design (from Jama's docs)

1. **You cannot create a test run directly.** There is no POST on `/testruns`. You create a **test cycle** in a test plan (`POST /testplans/{id}/testcycles`). Jama then creates one test run for each test case in the plan, or only for the test groups you pick.
2. **Find a run** with `GET /testruns?testCycle={c}&testCase={t}&testPlan={p}`, or list a cycle's runs with `GET /testcycles/{id}/testruns`.
3. **Update a run without steps** with `PATCH /testruns/{id}` (JSON Patch on `/fields/testRunStatus`) or with `PUT`.
4. **Update a run with steps** by sending the **whole steps array, in the original order**, with a status on each step. Jama then works out the run's status from the steps.
5. **Valid statuses:** `PASSED`, `NOT_RUN`, `FAILED`, `INPROGRESS`, `BLOCKED`.
6. **Paging:** lists return 20 items by default and **50 at most** per page.
7. **Auth:** basic auth, or **OAuth client credentials** at `/rest/oauth/token` (a bearer token that expires). Jama's own Python client gets a new token when less than 60 seconds are left.
8. **Rate limit:** Jama can answer **429 Too Many Requests**. Jama's Python client has a special error type for it.
9. **Don't hard-code configuration.** Admins can change item types, fields and pick lists at any time. Jama's cookbook warns that integrations which hard-code these will break.

### Suggested bullet

*Designed a Spring Boot service linking Jenkins pipelines to Jama Connect through event-driven REST callbacks, so every automated result reaches Jama on its own; cut QA's manual Jama reporting time by 85% (~6 h → under 1 h a week) and status-update latency by 60%.*

If you never had a polling version: *"...and made results visible in Jama within minutes instead of the next day."* **[CONFIRM which story is true]**

---

## 1. The 60-second version (model version: say the SAFE MODE one until you confirm)

"At Rheem, our tests ran in Jenkins. But the official test record was Jama Connect. Nothing connected the two. So QA typed about 250 results a week into Jama by hand. That took about 6 hours a week, and Jama was usually a day behind.

I built a Spring Boot service to connect them. When a Jenkins build ends, Jenkins sends a small signed message to my service. The service answers right away. Then it calls Jenkins back for the test report. It reads the Jama ID from each test name. It creates the test cycle. Then it updates every test run in Jama. It retries on errors, ignores duplicates, and never breaks a build.

QA's manual Jama time dropped 85%, from about 6 hours a week to under 1. And results reached Jama 60% faster than in my first version, which polled. Now it takes about three and a half minutes."

---

## 2. Main STAR speech (model version: say the SAFE MODE one until you confirm)

### Situation (about 1 minute)

"At Rheem, I was a Systems Software Engineering intern in Montgomery, Alabama, from June to December 2024. Rheem makes water heaters, and many new models are connected. They have Wi-Fi and work with the EcoNet app. So one release can touch three things: the firmware in the water heater, the EcoNet cloud, and the mobile app.

Our automated tests ran in Jenkins. But the official test record was Jama Connect. In Jama, each test case is linked to a requirement. Managers use Jama to decide if a release is ready. The problem was that nothing connected the two tools.

For each release candidate, QA opened the Jenkins report. They found each test in Jama. Then they set the result by hand. That was about 250 results a week, and about 6 hours of typing. Nightly results never reached Jama at all, because typing them was too slow. And Jama was usually a day behind."

### Task (about 30 seconds)

"My task was to connect Jenkins to Jama. Results had to show up in Jama by themselves, in the right test cycle, within 15 minutes. The QA lead set that limit, so results land before morning triage. **[CONFIRM]** It had to work for the firmware, cloud and app teams. And it could never slow down or break a build. This one was fully mine: the design, the code and the rollout. My mentor reviewed my design and my code."

### Action (about 2 minutes)

"First, I measured the problem. I sat with QA for three weeks and timed each step. Then I studied the Jama REST API. I learned one important rule: you can't create a test run directly. You create a test cycle inside a test plan. Then Jama creates the test runs, and you update each one.

I built the service in Spring Boot, because the team knew Java. Version 1 polled Jenkins every 10 minutes. It needed no Jenkins change. So I started a pilot with firmware QA in a few weeks. Then the cloud and app teams joined.

It met the 15-minute goal. But it had three problems. It called Jenkins about 6,500 times a day, mostly for nothing. It could miss a build when two ended close together. **[CONFIRM: drop this sentence if it didn't happen, and say "two problems".]** And it had to guess the release from the job name.

So in version 2, I made it event-driven. I started a small shared Jenkins library with one step. Pipeline jobs added it in one line. The old freestyle jobs stayed on polling until they moved to pipelines later.

Now, when a build ends, Jenkins sends a small signed message to my service. The service checks the signature, saves the event, and answers right away. Then a background worker does the real work. It calls Jenkins back for the test report. It reads the Jama ID from each test name. It creates the test cycle and updates every test run. Failed tests get a comment with the error and a link to the build.

I also designed for failure. Each build has a unique key, so a duplicate message does not create a second cycle. If Jama says 'too many requests', or is down, the service waits and tries again. A nightly job finds any build that was missed. And if anything goes wrong, the build itself is not affected."

### Result (about 1 minute)

"QA's manual Jama time went from about 6 hours a week to under 1 hour. That is an 85% cut. What is left is linking bugs to failed runs, which needs a person.

I also compared it to my first version, which polled. Updates got 60% faster. They went from about eight and a half minutes to about three and a half. Once every job used events, calls to Jenkins dropped from thousands a day to about 30.

By early August, all three teams' results flowed into Jama. Nightly results were in Jama for the first time, not only release candidates. Release reviews used live data, not day-old data. In December, after our tests had doubled, a spot check showed QA still spent about an hour a week."

### Lessons learned (about 40 seconds)

1. "**Measure before you build.** The time study gave me my baseline. It also showed me where the hours really went."
2. "**Start simple, then improve.** Polling was still the right first step. It got real users in weeks, without waiting for approval. Next time, I would shape the code for events from day one, so the switch is smaller."
3. "**Integrations fail, so design for it.** Retries, unique keys and a nightly check mattered more than the happy path."
4. "**A helper tool must never break the main pipeline.** My service could fail, and the build still passed. That is why the teams trusted it."

---

## 3. Deep-dive notes (use these when they ask for more)

### 3.1 The flow, step by step

```
Jenkins pipeline (Jenkinsfile + qa-pipeline-lib)
  1. tests run -> JUnit XML
  2. post { always }: junit step (Jenkins stores the test report)
  3. post { always }: notifyJamaSync() -> POST /api/v1/events/jenkins (small JSON + HMAC header)
                 |
                 v
jama-sync-service (made up name; Spring Boot, Docker, internal VM, PostgreSQL)
  4. EventController: check the HMAC and the time window -> save event (unique key job#build) -> 202 Accepted
     (jobs not in the mapping file, like merge smoke builds, are logged and skipped: Jama gets nightly and RC runs only)
  5. SyncWorker (4 threads, one shared Jama limit; each claims an event with a 15-min lease):
     a. GET {buildUrl}testReport/api/json?tree=suites[cases[className,name,status,duration,errorDetails,skippedMessage]]
        and, if present, GET {buildUrl}artifact/evidence/steps.json  (only jobs on the standard pipeline archive it, from Oct)
     b. read the Jama key from each test name (WHFW_TC_1042 -> WHFW-TC-1042) -> Jama item id (cached)
     c. POST /testplans/{planId}/testcycles  (once per build; cycle id saved before going on)
     d. GET  /testcycles/{cycleId}/testruns  (50 per page) -> map test case id -> test run id
     e. PATCH /testruns/{id} testRunStatus   (runs without steps)
        PUT   /testruns/{id} full steps array (runs with steps)
        POST  /comments on failed or blocked runs: error text + Jenkins link
     f. throttle (5 calls/s), retry 429/5xx with backoff, save per-test result rows
  6. Nightly reconcile: find builds with tests but no DONE event -> sync them
  7. Teams alert when an event fails for 24 h ("dead")
                 |
                 v
Jama Connect Test Center: plan "WH FW 2.4.1" -> cycle "2.4.1-rc3, Jenkins #457" -> runs PASSED / FAILED / BLOCKED
```

"Event-driven REST callbacks", in plain words: "Jenkins tells my service 'build 457 is done' with a small message. My service then calls Jenkins back over REST to get the details."

### 3.2 The Jenkins side (shared library step)

```groovy
// vars/notifyJamaSync.groovy in qa-pipeline-lib (a trusted global library, so javax.crypto may be called)
import groovy.json.JsonOutput
import javax.crypto.Mac
import javax.crypto.spec.SecretKeySpec

def call(Map cfg = [:]) {
  String body = JsonOutput.toJson([
    job: env.JOB_NAME, build: env.BUILD_NUMBER as int, buildUrl: env.BUILD_URL,
    result: currentBuild.currentResult,            // SUCCESS, UNSTABLE or FAILURE
    commit: env.GIT_COMMIT, product: cfg.product,  // e.g. "wh-firmware"
    version: cfg.version,                          // e.g. "2.4.1-rc3"
    sentAt: System.currentTimeMillis()
  ])
  withCredentials([string(credentialsId: 'jama-sync-hmac', variable: 'SECRET')]) {
    String sig = hmacHex(body, env.SECRET)         // only a String crosses the step boundary
    try {
      httpRequest(httpMode: 'POST', url: "${env.JAMA_SYNC_URL}/api/v1/events/jenkins",
                  contentType: 'APPLICATION_JSON', requestBody: body,
                  customHeaders: [[name: 'X-Signature', value: "sha256=${sig}", maskValue: true]],
                  validResponseCodes: '200:299', timeout: 10, quiet: true)
    } catch (err) {
      echo "Jama sync notify failed; the build is not affected: ${err}"   // nightly reconcile catches it
    }
  }
}

@NonCPS   // javax.crypto.Mac is not Serializable; keep it out of the saved pipeline state
String hmacHex(String body, String key) {
  Mac mac = Mac.getInstance('HmacSHA256')
  mac.init(new SecretKeySpec(key.getBytes('UTF-8'), 'HmacSHA256'))
  return mac.doFinal(body.getBytes('UTF-8')).encodeHex().toString()
}
```

Why `@NonCPS`: Jenkins saves the running pipeline's state at each step, like `httpRequest`. A `Mac` object cannot be saved, so the build would fail with `NotSerializableException` if it were still in scope. The helper keeps it inside one plain method and returns only a string.

In a Jenkinsfile, the order matters. `junit` runs first, so the report exists when the service calls back. This is the August version, when the library had only this step. The full standard pipeline came later (file 03).

```groovy
@Library('qa-pipeline-lib@v1.0') _
pipeline {
  agent { label 'linux' }
  stages { stage('Test') { steps { sh './gradlew test' } } }
  post {
    always {
      junit testResults: '**/build/test-results/test/*.xml', allowEmptyResults: true
      notifyJamaSync(product: 'econet-cloud', version: params.RELEASE_VERSION)
    }
  }
}
```

### 3.3 The service side (sketch)

```java
@RestController
@RequestMapping("/api/v1/events")
class JenkinsEventController {
  @PostMapping("/jenkins")
  ResponseEntity<Void> buildFinished(
      @RequestHeader(value = "X-Signature", required = false) String signature,  // missing -> our own 401, not Spring's 400
      @RequestBody String rawBody) {                    // raw bytes are needed for the HMAC
    if (signature == null || !verifier.isValid(rawBody, signature))   // constant-time compare (MessageDigest.isEqual)
      return ResponseEntity.status(401).build();
    JenkinsEvent event = JenkinsEvent.parse(rawBody);  // required fields; sentAt within 5 minutes
    events.insertIfAbsent(event.job() + "#" + event.build(), rawBody);   // unique key: a duplicate is a no-op
    return ResponseEntity.accepted().build();          // 202: the real work happens in the background
  }
}

@Scheduled(fixedDelay = 5_000)                         // needs @EnableScheduling
void dispatch() {
  while (workers.hasFreeThread()) {                    // 4 threads share one Jama rate limit (5 calls/s)
    Optional<SyncEvent> next = events.claimNext(Duration.ofMinutes(15));
    // claimNext is one SHORT transaction: SELECT ... FOR UPDATE SKIP LOCKED,
    // set status=CLAIMED and lease_until=now+15min, commit. No DB lock is held during HTTP calls.
    if (next.isEmpty()) return;
    workers.submit(() -> sync(next.get()));
  }
}

void sync(SyncEvent event) {
  try {
    TestReport report = jenkins.testReport(event.buildUrl());
    long cycleId = cycles.findOrCreate(event);         // POST once; the id is saved before runs are updated
    Map<Long, TestRun> runsByCase = jama.runsByTestCase(cycleId);
    for (JamaCaseResult r : report.groupByJamaKey()) { // worst result wins when one key has many JUnit cases
      Optional.ofNullable(runsByCase.get(r.testCaseId()))
          .ifPresentOrElse(run -> jama.update(run, r), () -> event.addUnmapped(r.key()));
    }
    events.markDone(event);
  } catch (RetryableException e) {
    events.retryLater(event, e);                       // 1, 2, 4 ... 60 minutes; dead after 24 h
  } catch (Exception e) {
    events.markFailed(event, e);                       // not retryable: Teams alert, replay by hand
  }
}
// A sweeper job returns CLAIMED rows whose lease ran out (a crashed worker) to the queue.
```

### 3.4 The Jama calls

Create the cycle (fields from Jama's API):

```http
POST /rest/v1/testplans/2045/testcycles
{ "fields": { "name": "2.4.1-rc3 - Jenkins #457", "startDate": "2024-09-12", "endDate": "2024-09-12" },
  "testRunGenerationConfig": { "testGroupsToInclude": [311, 312] } }
```

Update a run without steps:

```http
PATCH /rest/v1/testruns/20539
[ { "op": "replace", "path": "/fields/testRunStatus", "value": "FAILED" } ]
```

Update a run with steps (the whole array, in order; Jama computes the run status):

```http
PUT /rest/v1/testruns/20569
{ "fields": { "testRunSteps": [ { "status": "PASSED" }, { "status": "FAILED", "notes": "Expected 125F, got 120F. Build: <link>" } ] } }
```

Status mapping from the Jenkins JUnit report:

| Jenkins case status | Jama status |
|---|---|
| PASSED, FIXED | PASSED |
| FAILED, REGRESSION | FAILED |
| SKIPPED, and the skip message starts with `BLOCKED:` (the framework writes it, e.g. `BLOCKED: bench offline`) | BLOCKED |
| SKIPPED with any other message (feature not on this model) | NOT_RUN |

JUnit's SKIPPED has no reason of its own. That is why the `tree` query asks for `skippedMessage`, and why the framework (file 02) writes the `BLOCKED:` prefix.

**One Jama case, many JUnit results.** A test can run once per heater model (file 02), so one Jama key can have several JUnit results. The worst result wins: FAILED, then BLOCKED, then PASSED, then NOT_RUN. The run's comment lists each model and its result.

**Runs with steps.** JUnit has no step data. By QA's convention, most automated Jama cases have no steps, so they get the run status directly. For the few with steps, the framework writes a small `steps.json` (step number and status) into the evidence bundle, and the service reads it from the build's archived files. That only started in October, when jobs moved to the standard pipeline, which archives the bundle. Before that, and whenever there is no file, every step gets the run's status, and the comment says step detail is missing. **[CONFIRM: if this is not what you did, say "step runs got the run status only".]**

**BLOCKED from the pipeline itself.** Sometimes no test runs at all, for example when a bench fails its health check (file 03). Then the pipeline library writes a JUnit file that lists that shard's planned tests as skipped, with `BLOCKED: <bench> failed health check`. So Jama shows BLOCKED, not NOT_RUN or "no tests".

### 3.5 Mapping tests to Jama

- **Rule:** every automated test name contains its Jama document key with underscores, for example `WHFW_TC_1042_setpointReachesDevice`. One regex finds it in Java, Python and Appium test names alike.
- **Resolve:** the service turns `WHFW_TC_1042` into `WHFW-TC-1042`. Then it calls `GET /abstractitems?documentKey=WHFW-TC-1042` and caches the Jama item id.
- **Which runs sync:** nightly and release-candidate runs only. Merge smoke builds and the cloud team's after-deploy regression runs stay in Jenkins.
- **Which plan:** a YAML file in git maps Jenkins job patterns to a Jama project and test plan. Nightly runs go to a "Nightly" plan for each product. Release-candidate runs go to that release's plan, so release reviews see only RC cycles. QA leads change the file with a pull request when a new release plan starts. A pipeline parameter can override it.
- **Manual tests:** automated cycles hold only the automated test groups (`testGroupsToInclude`). Manual tests have their own cycle in the same plan.
- **While a sync runs:** the cycle description says "sync in progress", and changes to the final counts when it is done.
- **Unmapped tests** (no key, or the key is not in this plan) are never dropped quietly. They are listed in the Teams summary, so QA can fix them.
- **One cycle per build.** Two builds never write into the same cycle, so the order of events does not matter. Jama's own cookbook gives "one cycle per release candidate build" as an example.

### 3.6 Failure handling

| Failure | What the service does |
|---|---|
| Duplicate event | Unique key `job#build` → ignored |
| Service down when Jenkins calls | The notify step times out after 10 s, logs a line, and the build goes on. The nightly reconcile syncs it later. |
| Test report not there yet (404) | Retry 3 times over 1 minute, then mark "no tests" |
| Jama 429 or 5xx | Retry with backoff and jitter. Use `Retry-After` if Jama sends it. Throttle stays at 5 calls/s. |
| Jama down for hours | The event waits and retries at longer gaps. After 24 h it is marked dead and a Teams alert goes out. |
| Crash halfway | The event's 15-minute lease runs out, and a sweeper puts it back in the queue. The cycle id was saved first, so no second cycle. Setting the same status twice changes nothing. |
| A bug in my code (not a network error) | The event is marked FAILED, not retried forever. A Teams alert goes out, and it can be replayed after a fix. |
| Several builds end at once | Nightly jobs start together but end spread out, because suites have different lengths. When a few did end together, four workers shared one Jama limit. The worst queue wait was a few minutes. **[CONFIRM]** |
| Some updates fail | Only the failed rows are retried |
| OAuth token expires | Get a new one when less than 60 s are left (the same rule as Jama's client) |

### 3.7 v1 polling vs. v2 events (the 60%)

The latency metric is measured **from the end of the test stage to the last Jama update**. It compares the same cloud and app jobs: 2 weeks on v1 (late Jul–early Aug), then 2 weeks on v2 (mid–late Aug).

| | v1 polling (measured late Jul–early Aug) | v2 events (measured mid–late Aug; the calls row is December) |
|---|---|---|
| Trigger | `@Scheduled` every 10 min; ask each of ~45 test jobs for new builds | Jenkins sends an event at the end of the build |
| Jenkins finishes the build (publish JUnit, archive evidence) | ~1.5 min | ~1.5 min (same) |
| Wait before sync work starts | ~5 min on average, up to 10 | ~5 s (the worker's pickup time) |
| Sync work (median synced build, ~35 results) | ~1.9 min | ~1.9 min (same) |
| Median test end → Jama | **~8.5 min** | **~3.4 min (−60%)** |
| p90 (9 in 10 finish by) **[CONFIRM]** | ~12.5 min (poll wait up to 10 min + work) | ~5 min (big RC builds, or a few nightlies ending together) |
| Jenkins calls per day | ~6,500 (early Aug, all ~45 jobs: 45 × 6 × 24) | ~30 (Dec, after polling was off and jobs were merged to ~12: ~10 report fetches + ~10 steps-file checks + ~12 nightly safety checks) |
| Context | Guessed the plan from the job name | The event carries product and version |
| Jenkins changes needed | None | One shared-library step, approved by the Jenkins admin |
| Bug found | Saw only the last completed build, so it missed a build when two ended in one window **[CONFIRM: use only if true]** | Gone: every build sends its own event |

The median includes nightly runs. They started together but ended spread out, because the suites had different lengths. So with four workers, most syncs waited only seconds in the queue. The worst wait was a few minutes. **[CONFIRM]**

Where the ~1.9 min of sync work goes, for a median synced build (~35 results): fetch the report (~2 s), create the cycle and wait while Jama builds the runs for the plan's groups (~80 s, the biggest part), one or two pages of GETs, ~35 updates (~7 s at 5 calls/s, ~15 s with Jama's response time), a few comments, and some slack for retries. That is about 45 Jama calls. By December, a big release-candidate build with ~500 results made about 520 calls and took about 5 minutes end to end.

Rollout: firmware piloted v1 in July. Cloud and app joined v1 in late July. The ~15 pipeline jobs (mostly cloud and app) switched to events in mid-August. The ~30 freestyle jobs (mostly firmware) stayed on polling, about 4,300 calls a day, until they moved to the standard pipeline in Oct–Dec (file 03). In December, polling was turned off, except the nightly safety check.

### 3.8 Security

- **Not exposed:** the service runs only on the internal network, behind TLS. Jenkins and the service share a network zone. There is no internet access to it.
- **Who can call it:** every event has an HMAC-SHA256 signature over the raw body, made with a secret from the Jenkins credentials store. The service rejects bad signatures (401) and events older than 5 minutes (stops replays).
- **Least privilege in Jama:** an OAuth client for a service account, `svc-jama-sync` *(made up)*, that can only write Test Center items in the three QA projects.
- **Least privilege in Jenkins:** a read-only API token (Overall/Read and Job/Read).
- **Secrets:** stored in Jenkins credentials and in the service's environment. Never in git, never in logs. The `maskValue` option hides the signature in Jenkins logs. **[CONFIRM: what secret store Rheem used.]**
- **Audit:** every Jama change shows `svc-jama-sync` as the editor, and each comment links to the Jenkins build.

### 3.9 How I tested the service

- **Unit tests** (JUnit 5, Mockito): key regex, status mapping, HMAC checks, the time window.
- **Integration tests with WireMock**, a fake HTTP server, standing in for Jama and Jenkins: paging, 429, 500, slow answers, a missing report.
- **Testcontainers PostgreSQL**: the event queue, duplicate keys, and two workers claiming at once (`SKIP LOCKED`).
- **Sandbox Jama project**: a real end-to-end run before every release of the service.
- **Real samples**: test report JSON saved from real Jenkins builds of all three teams.
- Line coverage: use your real number **[CONFIRM]**. Avoid saying "85%" here too, so it does not mix with the 85% time saving.

### 3.10 Deploy and run

- Its own Jenkins pipeline: build, tests, Docker image, then deploy to an internal Linux VM with Docker Compose (service plus PostgreSQL). **[CONFIRM where it ran]**
- Spring Boot Actuator health check. Micrometer counters for events received, synced and failed, Jama 429s, and a timer for sync latency. That timer is where the 3.4 minutes came from.
- A runbook and handoff to the QA tools owner before I left.

---

## 4. Question bank with spoken answers

> **Safe mode:** concept answers here (what Jama is, how the API works, design reasons) are safe. Any answer with **[CONFIRM]**, an exact count, or a story about a specific event is not safe yet. For those, use the SAFE MODE answers at the top of this file.

### A. Basics

**A1. What is Jama Connect?**
"It is a requirements and test management tool. Teams write requirements, link test cases to them, and record test results. That link is called traceability. It lets you show which requirement was tested, by which test, and with what result."

**A2. Explain Jama's Test Center objects.**
"A test case is the written test. A test plan is the set of test cases for a release. Test groups organize cases inside a plan. A test cycle is one execution of the plan, like one release-candidate build. When you create a cycle, Jama creates one test run per test case. The test run is where the status goes."

**A3. What is Jenkins, and what is a pipeline?**
"Jenkins is a CI/CD server. A pipeline is the list of build and test steps, written as code in a Jenkinsfile. A shared library is pipeline code that many Jenkinsfiles reuse."

**A4. What does 'event-driven REST callback' mean here?**
"Jenkins tells my service 'build 457 is done' with a small HTTP message. My service then calls Jenkins back over REST to get the test report. So the event starts the work, and the callback gets the details."

**A5. Why Spring Boot?**
"The team knew Java. Spring Boot gave me a REST server, scheduling, database access, retries and health checks with very little code. And it was easy for the team to own after I left."

**A6. What does CI/CD mean in this bullet?**
"The service is part of the CI/CD flow. Tests run in CI, and the results go to Jama, which is what the release decision uses. It does not deploy anything itself."

### B. Design and architecture

**B1. Walk me through the design.**
"Jenkins runs the tests and publishes a JUnit report. In the post section, a shared-library step sends a small signed event to my service. The service checks it, saves it and returns 202. A background worker then gets the test report from Jenkins, maps each test to Jama, creates the test cycle, and updates the runs. A nightly job catches any missed build."

**B2. Why push instead of poll?**
"Polling adds a wait. With a 10-minute poll, results waited 5 minutes on average. It also called Jenkins about 6,500 times a day, mostly to learn that nothing changed. Push starts the work in seconds and calls Jenkins once per build. I kept a nightly poll only as a safety net."

**B3. Why did you start with polling?**
"It needed no Jenkins changes. Changing Jenkins meant an admin review. Polling let me run a pilot with real users in a few weeks and learn the mapping problems early. Then I moved to events once the Jenkins change was approved."

**B4. Why send a small event and pull the report, instead of sending all results in the webhook?**
"Three reasons. First, Jenkins already stores the test report, so I read it from one source of truth. Second, the Jenkinsfile stays small: no parsing in Groovy. Third, retries are easy: if the sync fails, the service can fetch the report again later. The cost is that my service needs a Jenkins API token and must reach Jenkins."

**B5. Why return 202 and work in the background?**
"A sync takes minutes. If Jenkins waited for it, builds would slow down, and a Jama outage would fail builds. With 202, Jenkins waits less than a second, and the service can retry on its own time."

**B6. Why a separate service and not a Jenkins plugin or a script in each pipeline?**
"A plugin needs admin install and Jenkins restarts, and it is harder to maintain. A script in every pipeline copies the logic and the secrets into many places, and a Jama error could fail a build. One service keeps the mapping, retries, secrets and monitoring in one place."

**B7. Why a database queue and not RabbitMQ or Kafka?**
"Volume was small: about 40 events a day. The service already needed a small PostgreSQL, in the same Docker Compose file. So a table with a status and a lease time gave me a durable queue, with no new system for the team to run. A worker claims a row in a short transaction with `SKIP LOCKED`, then does the slow HTTP work outside it. If volume grew a lot, a broker would make sense."

**B8. Why one test cycle per build?**
"It keeps a clean history, and two builds never overwrite each other. So events can arrive in any order. Jama's own docs suggest a cycle per release-candidate build. The cost is many cycles, so we named them clearly: version plus build number."

**B9. How do you map a Jenkins test to a Jama test case?**
"Each test name contains its Jama key, like `WHFW_TC_1042`. The service turns it into `WHFW-TC-1042`, looks it up once with the abstract items search, and caches the id. If a test has no key, it goes on an 'unmapped' list that QA sees."

**B10. Why not put the mapping in a separate file?**
"A separate file drifts. The key in the test name lives with the test code, so a rename in code keeps the link. The only file I kept maps Jenkins jobs to Jama plans, because that changes once per release."

**B11. Did you look at existing tools first?**
"**[CONFIRM: start with one true sentence: what you checked, for example an existing Jama integration or a Jenkins plugin, and the one reason it did not fit: cost, no support for our setup, or no custom mapping.]** So we chose a small service, because we needed our own mapping across three teams' report formats."

If you did not really check, say so: "I didn't check enough. Next time, I would start there." A vague "we looked" is worse than an honest gap. **This is one of the first questions a domain expert asks.**

**B11b. Does every build go to Jama?**
"No. Only nightly and release-candidate runs. Jama is the official record, and about 25 smoke builds a day would bury the real results. Smoke results stay in Jenkins. The mapping file decides which jobs sync."

**B12. What happens to manual tests?**
"Nothing changes for them. Testers still run manual tests in Jama. Automated cycles hold only the automated test groups. Manual tests run in their own cycle, in the same plan."

### C. Jama API

**C1. How do you create test runs?**
"You can't create them directly. You create a test cycle in the plan with `POST /testplans/{id}/testcycles`. You can pass the test groups to include. Jama then creates the runs."

**C2. How do you update a run with steps?**
"You send the whole steps array in the original order, each step with a status. Jama then sets the run status from the steps. My first try sent only the failing step, and that was wrong, so I changed it to read the run, keep the order, and send all steps. **[CONFIRM: use the 'first try' part only if true.]**"

**C3. Which statuses exist?**
"PASSED, FAILED, BLOCKED, NOT_RUN and INPROGRESS. I mapped Jenkins passed to PASSED, failed to FAILED, setup problems to BLOCKED, and planned skips to NOT_RUN."

**C4. How does paging work?**
"Lists come back in pages. The default is 20 and the max is 50, so I asked for 50 and looped with `startAt` until I had them all."

**C5. How did you authenticate?**
"OAuth client credentials. The service posts its client id and secret to `/rest/oauth/token` and gets a bearer token. I cached the token and refreshed it when less than a minute was left."

**C6. What about rate limits?**
"Jama can answer 429. I throttled to 5 calls a second, retried 429s and 5xx errors with backoff, and used `Retry-After` when Jama sent it. **[CONFIRM: the real limit you were given, if any.]**"

**C7. Where do failure details go?**
"For runs with steps, the error text goes in the failed step's notes. For runs without steps, the service adds a comment on the run with the error and a Jenkins link. I did not upload logs as attachments, to save time and space. The link was enough."

**C8. What if someone edits a test case during a cycle?**
"The run stays tied to the version the cycle was created with. Jama has an API to move a run to the newest test case version, but we left that to QA, because it is a human decision."

**C9. Why not hard-code Jama ids?**
"Admins can change item types, fields and pick lists. So I read config at startup and resolved keys by search. Only the plan ids live in config, and QA owns them."

### D. Jenkins

**D1. How does the pipeline send the event?**
"With the `httpRequest` step from the HTTP Request plugin. It posts JSON with a signature header, a 10-second timeout, and the header value masked in logs. It is wrapped in try/catch, so a failure never fails the build."

**D2. How does the service read results?**
"From the Jenkins REST API: the build's `testReport/api/json`. I used the `tree` parameter to ask only for the fields I needed: suites, cases, names, status, duration, error details and the skip message. From October, it also read the archived steps file, when there was one."

**D3. What if the report isn't ready yet?**
"The `junit` step runs before the notify step, so it is usually there. If I get a 404, I retry three times over a minute. If there is still none, the build had no tests, and I mark it that way."

**D4. How did you get 45 jobs to send events?**
"In two steps. In August, the about 15 pipeline jobs added one line to their post section. The about 30 old freestyle jobs could not call a library step, so they stayed on polling. In the fall, when they moved to the standard pipeline, they got the step for free. Then I turned polling off, except the nightly safety check."

### E. Data

**E1. What data flows through the service?**
"The event: job, build number, build URL, result, commit, product, version and time. The test report: suite, test name, status, duration and error message. And Jama ids: plan, cycle, test case and run. No customer data."

**E2. How much data?**
"Small. About 40 events a day arrive. About 15 are nightly or release-candidate runs, and those get synced. That dropped to about 10 a day in December, after the jobs were merged. Merge smoke builds are skipped on purpose. A big report is a few hundred cases, a few hundred KB of JSON. A median synced build needs about 45 Jama calls; a big release-candidate build about 520."

**E3. What do you store?**
"An events table with a status, retries and the cycle id. A results table with one row per test: name, Jama run id, status sent and any error. And a cache of Jama key to id. I kept 90 days of rows for audits. **[CONFIRM]**"

**E4. Is there sensitive data?**
"No customer data. Error messages can include test account names or lab device serials, so I kept the service internal and didn't log full payloads."

**E5. Which is the source of truth?**
"Jenkins for the raw results, Jama for the official record. If they disagree, we re-sync from Jenkins."

### F. Reliability

**F1. What if the same event arrives twice?**
"The key `job#build` is unique in the database, so the second insert does nothing. Updates are idempotent too: setting PASSED twice is still PASSED."

**F2. What if the service crashes halfway?**
"Each claimed event has a 15-minute lease. If the worker dies, the lease runs out, and a sweeper puts the event back in the queue. The cycle id was saved before any run update, so no second cycle is made. The status updates repeat safely."

**F3. What if Jama is down?**
"Events wait and retry at longer and longer gaps, up to an hour. Builds are not affected. After 24 hours an event is marked dead and we get a Teams alert, and anyone can replay it."

**F4. What if your service is down when a build ends?**
"The notify call fails after 10 seconds and the build goes on. The nightly reconcile job lists recent builds and syncs any without a finished event. So we get at-least-once delivery."

**F5. Exactly-once or at-least-once?**
"At-least-once delivery, with idempotent processing. Together, the result is the same as exactly-once for this use."

**F6. What if events arrive out of order?**
"It doesn't matter, because each build has its own cycle. An old build can't overwrite a newer build's results."

### G. Scale and performance

**G1. How long does one sync take?**
"About 3.4 minutes from the end of the tests to the last Jama update, at the median. About 1.5 minutes of that is Jenkins archiving the evidence before it sends the event. The rest is mostly waiting while Jama builds the cycle's runs, plus about 35 updates under our throttle. The biggest release-candidate builds take about 5 minutes."

**G2. How would you handle 2,000 tests per build?**
"Use more parallel workers under one shared rate limit. Skip updates for runs whose status didn't change, if we reuse cycles. And ask the Jama admin for a higher limit. The design doesn't change."

**G3. Can it run on two instances?**
"Yes. `SKIP LOCKED` lets two workers share the queue safely. We ran one instance, because the load was small and a short outage only delays updates."

### H. Security

**H1. How do you stop fake events?**
"Every event is signed with HMAC-SHA256 using a shared secret. The service checks the signature on the raw body and rejects events older than 5 minutes, so an old message can't be replayed."

**H2. Why HMAC and not just a token?**
"A token proves who sent it. An HMAC also proves nobody changed the body, and with the timestamp it stops replays. The cost was a few lines in the shared library."

**H3. Is the service exposed to the internet?**
"No. It is only on the internal network, with TLS. Only Jenkins calls it."

**H4. What permissions does it have?**
"Jama: a service account that can only write Test Center items in three projects. Jenkins: a read-only token. Secrets are in the credential store and environment, not in code or logs."

### I. Testing the service

**I1. How did you test it?**
"Unit tests for the parts with logic, WireMock fakes for Jama and Jenkins including errors, Testcontainers for the database queue, and a sandbox Jama project for real end-to-end runs."

**I2. How did you test the 429 path?**
"WireMock returned 429 with `Retry-After` for a few calls, then 200. The test checked that we waited, retried and finished with no lost updates."

**I3. How did you roll it out safely?**
"Pilot with one team. For the first two weeks, QA compared Jama with Jenkins for every cycle. We found mapping gaps, not wrong statuses. Then the other teams joined. **[CONFIRM]**"

### J. Requirements and stakeholders

**J1. Who asked for this?**
"The QA lead. QA was losing hours each cycle typing results, and managers wanted current data in release reviews. **[CONFIRM]**"

**J2. How did you gather requirements?**
"I sat with QA for three weeks, timed the steps, and asked what they needed in Jama. Then I wrote a one-page design and reviewed it with the QA lead, my mentor and the Jenkins admin."

**J3. What were the requirements?**
"Functional: every automated result lands in the right cycle; failures show the reason and a build link; unmapped tests are visible; it works for all three teams. Non-functional: results within 15 minutes; never slow or break a build; no lost results; least privilege; QA can change the mapping without me."

**J4. What was out of scope?**
"Creating Jama test cases automatically, filing bugs automatically, and manual test execution."

**J5. Any conflicting needs?**
"Firmware QA wanted step-level results. Cloud tests had no steps. So the service supports both: steps when the Jama case has steps, a single status when it doesn't."

### K. Deadlines

**K1. Was there a deadline?**
"Yes. QA wanted it before the next firmware release candidate in [month], so the pilot had to be ready in about eight weeks. **[CONFIRM]**"

**K2. What did you cut to make it?**
"I started with polling so I didn't wait for Jenkins approval. I used a YAML file for mapping instead of a web page. And I linked to logs instead of uploading them to Jama."

**K3. Did you hit it?**
"Yes for the pilot. The event version came about three weeks later, after the Jenkins review. **[CONFIRM]**"

### L. Team

**L1. Who did what?**
"I designed, built, tested and rolled it out. My mentor reviewed the design and code. The QA lead defined the needs and checked the results. The Jenkins admin reviewed the shared-library change. The Jama admin set up the service account."

**L2. How did you get teams to adopt it?**
"I made it a one-line change, or no change for teams on the shared pipeline. I showed QA the time saved in the pilot. And I made failures visible in Teams, so people trusted it."

### M. Behavioral

**M1. Tell me about a disagreement.**
"The Jenkins admin worried that webhooks from many jobs could slow Jenkins or hang builds. I proposed one shared-library step with a 10-second timeout and no retry inside the build. I also showed that, once every job used it, it would replace about 6,500 polling calls a day with about 30. The admin approved it. **[CONFIRM]**"

**M2. Tell me about a mistake.**
"My first poller looked only at each job's last completed build. When two builds ended in one 10-minute window, it missed one. QA noticed a missing result. I fixed it by tracking build numbers, and I added the nightly reconcile. **[CONFIRM: use only if true; otherwise use C2's steps mistake or your own.]**"

**M3. Customer obsession.**
"I sat with QA before writing code. Things like the comment with a build link and the unmapped list came from watching them work."

**M4. Dive deep.**
"Before polling, I read the Jama cookbook and tested in a sandbox. That is how I found that runs can't be created directly, and that steps need the full ordered array."

**M5. Ownership.**
"I wrote a runbook, a replay command for dead events, and a handoff doc. I trained the QA tools owner before I left."

**M6. Bias for action.**
"I didn't wait for the Jenkins approval to start. Polling got real users on it in weeks, and it taught me the mapping problems early."

### N. Hard follow-ups on the bullet

**N1. "85% of what?"**
"Of QA time spent recording automated results in Jama, per week. Before: about 6 hours of typing and cycle setup. After: about 0.9 hours, mostly linking bugs to failed runs. Triage itself, deciding why a test failed, is not counted on either side. And it is not 85% of all QA work."

**N2. "Automation should cut latency by about 100%, not 60%."**
"Right. Against the manual way, it went from next day to about three and a half minutes. The 60% compares my event version with my first, polling version: about 8.5 minutes down to about 3.4."

**N3. "How did you measure?"**
"Before: a time study with QA over three weeks. After: the same for three weeks. For latency, the service logged when the tests ended and when the last Jama run was updated, for every sync. I compared the same jobs for 2 weeks before and 2 weeks after they switched to events."

**N4. "Is 6 hours for 250 results believable?"**
"About a minute and a bit per result: find the run in Jama, set the status, paste the error, add a link. That is about 5 hours. Plus about an hour a week to create cycles and write summaries."

**N4b. "If it took 6 hours, why only 250 results? You had more automated tests."**
"Because QA only typed release-candidate results. Nightly results never went to Jama, because typing them was too slow. After the service, every run with tests went to Jama, including nightlies, with no extra QA time."

**N5. "Who checked your numbers?"**
"The QA lead reviewed the time study and agreed with the before and after numbers. **[CONFIRM]**"

**N6. "Did the saved time turn into something?"**
"Partly. About 5 hours a week went back to QA, and some of it went into writing tests on the framework I built next. Most of the coverage growth came from the framework making tests faster to write."

**N8. "Did QA's Jama time really stay flat when tests doubled?"**
"I did a one-week spot check in December. It was still about an hour, because the time left is linking bugs, and that depends on failures, not on the number of tests. **[CONFIRM]**"

**N7. "What does 'Advanced Technology Integration' mean?"**
"**[CONFIRM: your team's name, or drop the label.]**"

### P. Bar-raiser follow-ups (added after review round 1)

**P1. Polling already met the 15-minute goal. Why build v2?**
"v1 met the time goal. But it had three problems. It called Jenkins thousands of times a day. It could miss builds that ended close together. **[CONFIRM: drop this one if it didn't happen.]** And it had to guess the release from the job name. Events fixed all of them. Speed was a bonus."

**P2. Why 6,500 calls? One Jenkins query can list all jobs at once.**
"Fair point. My first poller asked each job on its own. That was simple, but wasteful. One filtered query per poll would cost about 150 calls a day. I still moved to events, for the missed builds and the release info."

**P3. Freestyle jobs can't use library steps. Why not add a curl step to them?**
"I could have. But that meant editing 30 jobs by hand, and each would hold the secret and the signing code. They were moving to pipelines that fall anyway. So I left them on polling for a few months."

**P4. Your worker holds a database lock while it makes minutes of HTTP calls?**
"No. A worker claims a row in a short transaction. It sets the status to claimed, with a lease time, and commits. Then it does the HTTP work. If the worker dies, a sweeper frees the row when the lease runs out."

**P5. Many nightly builds end at once. How late is the last one?**
"They didn't all end together. They started together, but the suites had different lengths. When a few did end close together, four workers shared one Jama limit. The worst queue wait was a few minutes. And nobody reads nightly results at 2 a.m. **[CONFIRM]**"

**P6. One Jama test case maps to many JUnit results, one per heater model. Which wins?**
"The worst result wins. Any FAILED makes the run FAILED. Then BLOCKED, then PASSED. The comment lists each model and its result, so QA sees which model failed."

**P7. JUnit has no steps. How did you set step status in Jama?**
"Most automated Jama cases had no steps, by QA's convention. For the few that did, the framework wrote a small steps file into the evidence. The service read it and set each step. Without the file, each step got the run's status. **[CONFIRM, or say: step runs got the run status only.]**"

**P8. JUnit has 'skipped', not 'blocked'. How did you tell two kinds of skip apart?**
"The framework wrote a reason in the skip message, like 'BLOCKED: bench offline'. The service asked Jenkins for the skip message and read that prefix. A skip without it became NOT_RUN."

**P9. Forty cycles a day. How did managers find the right one?**
"Only nightly and release-candidate runs went to Jama, about 15 a day. Nightlies went to a separate nightly plan. Release candidates went to the release plan, with the version in the cycle name. So reviews only looked at RC cycles."

**P10. A sync is halfway done. What does a manager see?**
"A cycle with some runs set and some not run yet. The cycle description says 'sync in progress'. It changes to the final counts when done, usually in a few minutes."

**P11. 1.2 minutes per result sounds high. Can't QA bulk-set passes in Jama?**
"Passes were faster, yes. Failures were slower: find the error, paste it, add the link. 1.2 minutes is the average from the time study. **[CONFIRM: what share of the time went to failures.]**"

**P12. People knew you were timing them. Why trust the time study?**
"I can't remove that effect fully. I timed the same tasks before and after, with the same people. The QA lead checked the numbers. And the change is big, so a small bias doesn't change the story."

**P13. Your 60% is against your own first version. Why is that a business result?**
"The business result is 'next day to minutes'. The 60% only shows the v2 design choice paid off. I keep the two apart on purpose. I never claim 60% against the manual way."

**P14. Your replay check uses a 5-minute window. What if the two clocks drift?**
"Both servers use the company time server, so drift is seconds, not minutes. If a real event were rejected, the nightly check would still sync it. So nothing is lost."

**P15. The nightly check lists Jenkins builds. What if Jenkins already deleted a build?**
"Jenkins keeps the last 30 builds per job. The check runs every night and looks back one day. So a build is never deleted that fast."

**P16. A test is renamed, or its Jama key is reused. What breaks?**
"A rename keeps the key, so nothing breaks. A wrong key goes to the unmapped list. Reusing a key would be a real problem, so QA's rule was never to reuse Jama keys."

**P17. One VM with its own database. What about backups and failover?**
"One instance was enough for the load. If it is down, Jenkins goes on, and the nightly check catches up. The database had a daily backup **[CONFIRM]**. And the data can be rebuilt from Jenkins."

**P18. How did an intern get the Jenkins admin to approve a library change?**
"I came with data, not a request. I showed the polling load, and the missed-build bug **[CONFIRM: only if it happened]**. I offered a 10-second timeout and no retries inside the build. And I offered an easy rollback: remove one line."

**P19. What would you do differently?**
"Check existing tools longer before building. Batch the poller's Jenkins calls into one query from day one. And report nightly and daytime latency separately, not only as one median."

**P20. Who owns it now? Is it still running?**
"The QA tools owner took it. I left a runbook and a replay command. **[CONFIRM: if you know it still runs, say so. If not: 'I don't know. I would ask.']**"

### Q. Fresh-interviewer follow-ups (added after review round 2)

**Q1. Jama is the official record for release decisions. Who approved a robot writing to it?**
"The QA lead owned the record, so I checked with them first. They asked for two things. Every change had to show the service account as the editor. And every result had to link to its Jenkins build. That gave us an audit trail. Manual tests didn't change at all. **[CONFIRM who signed off, and whether quality or compliance was involved.]**"

**Q2. A mapping bug writes PASSED on 200 runs that really failed. How do you undo it?**
"Each build has its own cycle, so the damage stays in one cycle. First, I pause the worker. Then I mark that cycle as invalid in its name and description. I re-run the sync from the saved Jenkins report into a new cycle. My results table keeps every status I sent, so I can list exactly which runs were wrong. And I add a test for the bug before I turn the worker back on."

**Q3. Jama can import results from a spreadsheet. Why not export to CSV and import once a week?**
"It would cut the typing. But it still needs a person every week. It still runs a day late. It would never cover nightlies. And it wouldn't add the build link and error text to each run. The service did all of that with no person in the loop. **[CONFIRM you looked at import.]**"

**Q4. How do you prove no results were lost between JUnit and Jama?**
"I counted both sides for every sync. The service stored the number of JUnit cases, the number of runs it updated, and the unmapped list. Those had to add up. If not, the event was flagged. During the pilot, QA also compared each cycle by hand for two weeks."

**Q5. Your latency starts at 'test end'. Where does that time come from?**
"From Jenkins. The build API gives the test stage's end time. The last Jama update time comes from my own log. I used the same method for v1 and v2."

**Q6. That's a median. What about the slow tail?**
"The p90 was about 5 minutes. The slow ones were big release-candidate builds, or a few nightlies ending together. **[CONFIRM the real p90.]** I should have reported it from the start, next to the median."

**Q7. Fifteen syncs a day. Isn't a lease queue, four workers and HMAC over-engineering?**
"Fair question. Each piece fixed a real risk. HMAC stops anyone on the network from writing to the official record. The lease stops a crash from leaving an event stuck. The workers handle nights when several builds end together. Each piece was a few dozen lines. I skipped a message broker, because the load was small."

**Q8. From August to December, polling and events ran side by side. How did you stop a build syncing twice?**
"Both paths used the same unique key: job name plus build number. Whichever came first created the row. The second did nothing. Each job was also marked in config as 'events' or 'polling', so the poller skipped event jobs."

**Q9. Jama takes time to build a cycle's runs. How did you know it was done?**
"I didn't guess with a sleep. After the create call, I listed the cycle's runs and compared the count to the test groups' case count. I checked again every few seconds, with a time limit. If it never matched, the event was retried later."

**Q10. Tell me about a time a user said your tool was wrong.**
"In the pilot, a QA engineer said a failed test showed as passed in Jama. We checked the build together. One Jama key had two JUnit results, one per model. My code kept the last result, not the worst. I fixed it so the worst result wins, and I added the per-model list to the comment. **[CONFIRM: use only if true.]**"

### O. Future

**O1. What would you improve?**
"Upload key logs as Jama attachments. Open a bug for new failures, with duplicate checks. Track flaky tests from history. Add a small web page for the mapping. And add a second instance for high availability."

**O2. What would change at 10 times the scale?**
"A message broker instead of the database queue, more workers under one rate limit, and skipping unchanged runs."

---

## 5. Technical notes, decisions and trade-offs

### Components

| Component | Job |
|---|---|
| `notifyJamaSync` step in `qa-pipeline-lib` *(made up)* | Builds the event, signs it, posts it; never fails the build |
| `JenkinsEventController` | Checks HMAC and time window, saves event, returns 202 |
| `SyncWorker` | Claims events, fetches report, maps, creates cycle, updates runs |
| `JamaClient` | OAuth token cache, paging, throttle, retries |
| `JenkinsClient` | Read-only test report fetch with `tree` |
| `KeyResolver` | Test name → Jama key → item id, cached |
| `Reconciler` (nightly) | Finds builds with tests but no finished event |
| PostgreSQL | Events, per-test results, key cache |
| Mapping YAML | Jenkins job pattern → Jama project and plan |

### Decisions and trade-offs

| Decision | Options | Chosen | Why | Cost |
|---|---|---|---|---|
| Trigger | Poll, push, both | Push + nightly poll safety net | Seconds of delay; ~30 Jenkins calls a day once polling was off (Dec) | Needed a Jenkins change and approval |
| Event content | Full results in the webhook, small event + pull | Small event + pull | One source of truth; simple Jenkinsfile; easy retry | Needs a Jenkins token and network path |
| Processing | Synchronous, async | Async (202) | Builds never wait; outages don't fail builds | Must track state and retries |
| Queue | In-memory, DB table, broker | DB table: short claim with `SKIP LOCKED`, then a 15-min lease; a sweeper frees expired leases | Durable; no long DB locks; no new system; tiny load | Not built for very high volume |
| Workers | One, a pool | 4 threads under one shared Jama limit | When a few builds end together, the worst queue wait is a few minutes | Must share the rate limit correctly |
| Where logic lives | Plugin, per-pipeline script, service | Service | One place for mapping, secrets, retries, monitoring | One more thing to run |
| Mapping | Separate file, Jama custom field, key in test name | Key in test name | Lives with the code; one regex for all languages | Test names get longer |
| Cycles | One per release, one per build | One per build | Clean history; order of events doesn't matter | Many cycles |
| What goes to Jama | Every build, nightly + RC only | Nightly + RC only; smoke builds skipped | Jama is the official record; smoke builds would bury it | Smoke results live only in Jenkins |
| Run update | PUT always, PATCH always | PATCH for no-step runs, PUT for step runs | Jama needs the full steps array for step runs | Two code paths |
| Failure detail | Attachments, comments, step notes | Step notes or a comment + build link | Fast, small | Logs live in Jenkins, not Jama |
| Jama auth | Basic, OAuth | OAuth client credentials | No user password; revocable | Token refresh logic |
| Build impact | Fail build on sync error, never fail | Never fail | QA and devs trust the pipeline | Jama can lag; reconcile fixes it |
| Hosting | Cloud, internal VM | Internal VM + Docker Compose | Near Jenkins and Jama; low load; no exposure | Single instance |

### Known gaps (good "what would you improve" answers)

1. One instance, no high availability.
2. No web page for the mapping; it is a YAML pull request.
3. Logs are links, not Jama attachments.
4. No automatic bug filing.
5. No flaky-test tracking in the service.
6. Step-level results only when the Jama case has steps.

---

## 6. Metrics with justification

All numbers are from the overview's numbers model (N1–N6). **[CONFIRM each]**

| Metric | Value | How it was measured | How to say it | Confidence |
|---|---|---|---|---|
| Manual Jama reporting time per week | ~6.0 h → ~0.9 h (−85%) | Time study, 3 weeks before and 3 after, with the QA lead | "about 6 hours a week down to under 1" | Model |
| What made the 6 h | ~250 release-candidate results × ~1.2 min (find, set, paste, link) = ~5 h, + ~1 h to create cycles and write summaries | Time study | "about a minute per result, plus an hour of setup" | Model |
| What is left after | Link bugs to ~20 failed runs (~2 min each), fix a few unmapped tests, read the summary | Time study | "what is left is linking bugs" | Model |
| What was not counted | Triage (deciding why a test failed), on both sides | — | "triage is real work, so I left it out of both numbers" | — |
| Test end → Jama, v1 vs v2 | ~8.5 min → ~3.4 min (−60%) | Service timer; same jobs, 2 weeks before vs. 2 weeks after the switch | "60% faster than my polling version" | Model |
| Test end → Jama vs manual | next business day → ~3.4 min | Jama last-activity date vs. build end | "from next day to minutes" | Model |
| Coverage of Jama | release-candidate runs only → every nightly and RC run (smoke builds skipped by design) | Service logs | "nightly results reached Jama for the first time" | Model |
| QA hours saved | ~5 h a week; Dec spot check still ~1 h after tests doubled | 6 − 0.9; 1-week check in Dec | "about 5 hours a week" | Derived |
| Jenkins calls for syncing | ~6,500 a day (early Aug, all jobs polled) → ~30 a day (Dec, events only) | v1 logs; service logs | "from thousands to dozens" | Model |
| Jama calls per sync | ~45 (median synced build), ~520 (big RC build in Dec) | 1 cycle + readiness checks + pages + updates + comments | only if asked | Derived |
| Adoption | 3 teams' results by early August (on v1, then v2 for pipeline jobs) | Mapping file | "all three teams" | Model |

How to check the 85%: 0.9 / 6.0 = 0.15, so the cut is 85%.
How to check the 60%: 3.4 / 8.5 = 0.40, so the cut is 60%.

### Do not claim

- "85% less QA work" in general. It is 85% of results-recording time.
- "60% faster than manual". It is 60% faster than your own polling version.
- "Zero errors" or "100% sync". Say "no lost results, thanks to the nightly reconcile".
- Dollar savings, unless you can show the hourly cost you used.
- That it deployed software or gated releases. It recorded results.
- "About 30 Jenkins calls a day" for any time before December. Freestyle jobs were polled until then.
- "Results reach Jama in real time". Say "in about three and a half minutes at the median, about 5 for the biggest builds".
- "Reporting time stayed flat" without the December spot check.
- "Advanced Technology Integration" as your team's name, unless you confirm it.

---

## 7. Review log

| Round | Critic | Found | Fixed |
|---|---|---|---|
| 1 | Fact-checker | Groovy HMAC code would crash (`Mac` is not serializable at a step boundary); a missing signature header gives Spring's 400, not 401; SKIPPED has no reason, so BLOCKED vs. NOT_RUN needs the skip message; queue design gap; `Retry-After` not documented by Jama | `@NonCPS` helper; `required = false` + constant-time compare; `skippedMessage` + `BLOCKED:` prefix; lease queue; "if Jama sends it" kept |
| 1 | Bar raiser | Grades 5/4/4/4/4. Row lock held during minutes of HTTP; one worker vs. nightly burst; many JUnit results per Jama case; step status with no step data; empty "we looked first"; long sentences | Lease queue + sweeper + 4 workers; worst result wins; `steps.json`; honest fallback for B11; speech split into short sentences; 20 new questions (section P) |
| 1 | Metrics auditor | Daily volume did not match file 02; latency before/after used different jobs; ~40 calls a day only true from December; 80 ÷ 5 = 16 s; per-cycle vs. per-week baseline | Smoke builds not synced (~15 syncs a day, ~45 calls each); same cloud/app jobs on v1 then v2; ~30 calls from December; new sync breakdown; per-week baseline everywhere; Do-not-claim list extended |
| 2 | Verifier | All round-1 SERIOUS items fixed or partly fixed. New: a "12 builds at 2 a.m." burst broke the 3.4-min median; BLOCKED from a failed bench never reached Jama; B12 and D2 out of date; steps file only exists from October | Nightlies end spread out, worst wait a few minutes; the library writes BLOCKED JUnit for a dead shard; B12, D2, headers, dates and `env.SECRET` fixed |
| 2 | Fresh bar raiser | Grades 5/4/5/4/4, "inclined to hire". No owner named for the official record; no rollback for wrong writes; no p90; "why not Jama import?"; the 15-minute limit had no source | 10 new questions (section Q); p90 row; the 15-minute limit tied to morning triage; the missed-build line marked [CONFIRM] in the speech |
| 3 | Final verifier | **READY.** All round-2 SERIOUS items fixed; arithmetic passes. Minor: Workers row, missed-build bug stated as fact in P1/P18, December call counts | All applied |

---

## 8. Things only you can answer [CONFIRM]

1. Was there a polling v1 before the event version? If not, use the other bullet wording and drop 3.7 and N2.
2. Real numbers: results typed per week, hours before and after, what the time study counted, latency.
3. Your team name, and what "Advanced Technology Integration" means.
4. What existing tools or integrations you checked first (B11).
5. Real stack: Spring Boot version, Java version, database, where it ran, secret store.
6. The test-name key convention you really used.
7. Whether Jama gave you a rate limit.
8. The real deadline and release (K1, K3).
9. Your real disagreement and mistake stories (M1, M2, C2).
10. Who reviewed and approved the numbers (N5).
11. Line coverage and how long rows were kept.

---

## 9. Sources

- Jama REST API Cookbook (Test Center flow, PATCH/PUT examples, statuses, "don't hard-code configuration"): [dev.jamasoftware.com/cookbook](https://dev.jamasoftware.com/cookbook/)
- Jama REST API reference (testruns endpoints, `maxResults` ≤ 50, `documentKey` filter): [rest.jamasoftware.com](https://rest.jamasoftware.com/)
- Jama Python client (OAuth client credentials, token refresh 60 s before expiry, 429 error, `testRunGenerationConfig`): [py-jama-rest-client](https://github.com/jamasoftware-ps/py-jama-rest-client)
- Jenkins `httpRequest` step (httpMode, customHeaders with maskValue, validResponseCodes, timeout): [jenkins.io](https://www.jenkins.io/doc/pipeline/steps/http_request/)
- Jenkins Remote Access API (`/api/json`, `tree`, API tokens): [jenkins.io](https://www.jenkins.io/doc/book/using/remote-access-api/)

Content from these sources was rephrased for licensing compliance.
