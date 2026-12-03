# Regression Suites and Standard Jenkins Pipelines (Rheem, 2024)

This file describes one project of the Rheem internship (June to December 2024): growing the automated regression suites for water heater firmware and EcoNet cloud releases, and standardizing how every team runs them in Jenkins through one shared library, with automatic locking of shared lab test benches. Companion files in this folder describe the Jenkins to Jama sync service and the end-to-end test framework whose tests these pipelines run.

Numbers come from one consistent set. "About" marks every figure that is rounded or modeled.

## 1. Summary

- Regression was the slowest part of each Rheem release. For a firmware release, QA needed about four working days. Much of it was hands-on work: people booked test benches in a shared spreadsheet, flashed firmware onto each board by hand, started each test run themselves and collected the logs.
- About 45 Jenkins jobs, each built differently, used different report formats, timeouts and names, so results were hard to compare and hard to send to Jama.
- The team grew a small Jenkins shared library into one standard declarative pipeline. A team's Jenkinsfile shrank to about 10 lines. Every job got the same stages, report format, timeouts, retry rule and notifications.
- Each lab bench became a lockable resource in Jenkins, in pools by heater type. A job asks for a number of benches, waits in a queue, flashes firmware, runs a health check and tests overnight. A broken bench shows as BLOCKED and leaves the pool.
- The automated regression suites doubled, from about 210 to about 420 cases. QA wrote most of the new tests on the end-to-end framework.
- About 45 jobs became about 12 on one library. The firmware regression phase went from about 4 working days to about 1.5, on early data from the first firmware releases after the switch. App and cross-layer regression went from about 2 watched days to an unattended overnight run of about 5 hours.

## 2. Context and problem

### 2.1 Before and after

| | Before | After |
|---|---|---|
| Jobs | About 45 jobs (about 30 older freestyle jobs, mostly firmware; about 15 pipelines, mostly cloud and app), each built differently | About 12 pipeline job definitions on one shared library (section 18) |
| Bench booking | A shared spreadsheet and chat messages | Lockable Resources pools. Jobs queue. Technicians reserve in the Jenkins UI. |
| Firmware flashing | By hand, per board | A pipeline step, then a version check |
| Starting a full regression | The cloud API suite (about 120 cases) already ran nightly. Firmware and app regression were started by hand and watched. | Nightly, on release candidates, and after cloud staging deploys |
| Reports | Different formats | JUnit XML plus an evidence bundle, the same for everyone |
| Results to Jama | Typed by hand until the July pilot (firmware) and late July (cloud and app); then the sync service, still polling the freestyle jobs | Events from every nightly and release-candidate job from the standard pipeline; polling off in December except a nightly safety check |
| Firmware regression phase (working days) | About 4: about 0.5 booking and flashing, about 2.5 attended bench runs, about 1 hardware-only manual tests | About 1.5: one unattended overnight run of about 10 hours, about 0.5 reviewing results, about 1 manual |
| App and cross-layer regression | About 2 days, watched | About 5 hours overnight, unattended |
| Bench time reserved | About a third of the day (24 / 3 = about 8 hours, the same as an 8-hour office day; booked hours from the booking spreadsheet) | About 70% of the day (about 16.8 of 24 hours; lock start and end times from build logs; mostly at night) |
| Time to set up a job for a new suite | About 1 day (copy and edit a freestyle job) | About 1 hour (a short Jenkinsfile), by the team's estimate |

### 2.2 Terms used in this project

| Term | Meaning used |
|---|---|
| Expanded automated regression test suites | About 210 to about 420 cases |
| Across hardware and cloud release pipelines | Hardware means test benches with real control boards. Jenkins runs jobs on lab agents and queues shared benches with the Lockable Resources plugin (a lock with a label and a quantity). Lanes: bench, simulator and API, and mobile. |
| Eliminating manual bottlenecks | The main manual bottlenecks were removed: booking, flashing, starting runs. Some hardware tests (with water and heat) stay manual. |
| Accelerating release cycles | The firmware regression phase went from about 4 days to about 1.5. The release schedule depends on more than testing. |
| Standardizing test execution through Jenkins CI/CD | One shared library with one standard pipeline: same stages, reports, rules and notifications for every team. |

The about 210 new cases are the same ones described in the end-to-end test framework file: written on the framework (mostly by QA) and run by these pipelines. They must not be counted twice.

## 3. Goals, requirements and constraints

### 3.1 Goals

- Grow the automated regression suites for firmware and cloud.
- Every team runs tests the same way in Jenkins.
- Regression that runs unattended, overnight, with the same results format for every team.

### 3.2 Requirements

| Requirement | Detail |
|---|---|
| Unattended overnight runs | No person starts or watches a run |
| Same results format | One report format for all teams so results can be compared and sent to Jama |
| Fair bench sharing | Including manual use by lab technicians |
| Results flow to Jama | Through the sync service |
| Asked for by | The QA lead and the firmware team lead: regression took too long and bench booking caused conflicts |

### 3.3 Constraints

- Benches are scarce. One lab PC drives several benches.
- Teams have special needs (the app team had special setup steps).
- Jenkins was already the company CI tool with the lab agents and credentials in it.
- The firmware release candidate was the deadline: the bench lane had to run that cycle's regression. It was a Q4 2024 release candidate (October to December, after the bench pools took over in October). Firmware moved first and the app moved last.
- Cut: a web dashboard (the Teams summary and Jama were enough); automatic sharding by run time came in the second version.

### 3.4 Out of scope

- Tests that need a full heater with water and heat, installation checks and look-and-feel reviews of the app. Lab technicians kept these manual.
- Choosing which tests to automate was the QA lead's call, using the risk order in section 9.8.
- Blocking a cloud release. The cloud team used the results before they released, and blocking was the cloud team's call.

## 4. Users and use cases

| User | Use |
|---|---|
| QA lead | Chooses which tests to automate; reads morning summaries; approves numbers |
| QA engineers | Write tests on the framework; read Jama and Jenkins results |
| Firmware, cloud and app engineers | Own jobs and a short Jenkinsfile; each team lead approves the team's switch |
| Lab technicians | Set up the bench resources, repair benches, reserve benches for manual work |
| Jenkins admin | Reviews plugins and the trusted library |
| Cloud team | Reads cloud regression results before promoting a staging deploy |
| QA tools owner | Owns the library after the internship |

Use cases:

- A nightly full regression across all lanes.
- A smoke run on every merge (about 15 minutes, simulator and API lanes).
- A release-candidate run of every lane and every bench pool.
- A cloud regression after each staging deploy.
- A technician reserving a bench for manual work.
- A new suite set up in about an hour.

## 5. Architecture

### 5.1 Components

| Component | Role | Technology |
|---|---|---|
| Standard test pipeline | One declarative pipeline used by every team | Jenkins shared library, Groovy |
| Bench health check and firmware flash steps | Check bench readiness; load firmware and read the version back | Library steps; vendor flash tool through the bench PC |
| Suite runner | Runs the end-to-end framework's tests by tag and shard | Library step |
| Results publisher | Publishes JUnit XML and archives the evidence bundle | Jenkins junit and archive steps |
| Notify steps | Send a results event to the sync service (and so to Jama) and a Teams summary | Library steps |
| Lockable Resources | Bench and phone pools, reservations | Jenkins Lockable Resources plugin |
| Library tests | Unit tests of the library and a sandbox job that runs a new tag before release | JenkinsPipelineUnit (its declarative test class) |
| Agents | A general Linux agent (Prepare stage and simulator lanes), lab agents (bench lane), a Mac agent with phones (mobile lane) | Jenkins agents with labels |

### 5.2 A team's Jenkinsfile

A team's Jenkinsfile has about 10 lines. It loads the library at a pinned version tag (for example version 1.6) and calls the standard pipeline with these settings: product, suite (for example regression), lane (bench, simulator, API or mobile), the bench pool label, the number of benches, the firmware artifact, the release version, the number of shards and a timeout in hours. A hook lets a team add custom steps; the app team used it for its special setup. If many teams need the same hook, it moves into the library.

### 5.3 Inside the library

```
Prepare stage (Linux agent)
   validate settings, fetch artifacts, stash the firmware
        |
        v   (one lane per job)
Bench lane (lab agent; skipped before an agent is allocated if the lane is not "bench")
   unstash firmware
   lock N benches from the pool label  (job waits in a queue if none are free)
      inner timeout starts after the lock, so queue time does not count
      health check each bench  -> broken bench: its shard is written as BLOCKED,
                                  the bench leaves the pool, the lab is alerted
      flash firmware, read the version back (a failed flash is treated like a broken bench)
      run the suite: one shard per healthy bench
   post (always, on the same lab agent so the report and evidence are present):
      publish JUnit and evidence, send the sync-service event, send the Teams summary
Simulator and API lane, Mobile lane: same pattern, each with its own post block
```

Design notes:

- The top of the pipeline uses "agent none", so a top-level post block would have no workspace and the JUnit and archive steps would fail. The post block therefore sits inside each lane stage. The files are also on the lab agent.
- A job runs one lane, so each build sends one Jama event.
- The stage condition is evaluated before an agent is allocated, so a job does not ask for a lab agent when it does not need one.
- An outer timeout of 24 hours is a safety net and also counts time waiting for benches. The inner stage timeout (default 8 hours, bench lane about 12 in the example) starts after the lock.
- Build discarder: 30 builds, artifacts for the last 10. Timestamps need the Timestamper plugin.
- Numbered lock variables are used (one per bench), as the plugin advises.

When a bench fails before any test runs, there is no JUnit file, and Jama would show the tests as not run. So the library writes a JUnit file for the broken bench's shard that lists the shard's planned tests as skipped with the message "BLOCKED: <bench> failed health check". The library knows each shard's test list because it split the shards. Jama then shows BLOCKED and the other shards run on the healthy benches. For a release candidate, QA re-runs the blocked shard once a bench is free.

### 5.4 Benches as lockable resources

- Each bench is a resource with labels for its pool (for example hybrid, gas or electric) and properties: serial port, relay channel and board type. The plugin exposes properties to the job as environment variables.
- A job asks for a label and a quantity, for example two hybrid benches. If none are free, it waits in a queue.
- The lock is released when the block ends, even when the build fails.
- Manual work: a lab technician can reserve a bench on the Lockable Resources page. Jobs skip it until released. A reserved bench is never used by jobs.
- Broken bench: after a failed health check the job writes that shard as BLOCKED and uses the plugin's update-lock step to remove the pool label, add a needs-repair label and set a note with the build number. The lab adds the pool label back after the repair. A label change does not wake jobs that are already waiting. They pick the bench up at the next lock event, such as another job's release.
- Why locks and not one agent per bench: one lab PC drives several benches, a job may need a bench across stages, and locks give technicians reservations.
- The lock plugin keeps its state across Jenkins restarts: it saves the state of each resource (free, locked, reserved, labels, note) in the Jenkins controller's configuration. A build that resumes after a restart still holds its lock. A build that fails is re-run per shard and takes a new lock.

### 5.5 Lanes

| Lane | Runs on | Example regression tests |
|---|---|---|
| Bench | Lab PC and real control boards | Mode changes per model, setpoint limits, fault codes from faked sensors, power-loss recovery, Wi-Fi reconnect, firmware version report |
| Simulator and API | Linux agents, the simulated heater and the staging cloud | Login and token, device list, desired to reported for each field, alert count, energy report data, message schema checks |
| Mobile | Mac agent and phones | Login, device list, set temperature, change mode, Away, energy screen, alerts screen |

Power-loss test on a bench: a relay cuts power, waits and restores it. The board must come back with the same settings and reconnect to the cloud in time.

### 5.6 Triggers

| Trigger | What runs | Time |
|---|---|---|
| Merge to main (each team) | Smoke: simulator and API lanes, tagged smoke | About 15 minutes |
| Nightly | Full regression, all lanes | Simulator, API and mobile about 5 hours; bench about 10 hours |
| Release candidate | Full regression plus every bench pool | Overnight |
| Cloud staging deploy | Cloud regression. The cloud deploy pipeline calls the Jenkins remote build trigger (REST) after a successful deploy and passes the build version (see the Remote Access API in the public references). The cloud team reads the result before promoting. Results stay in Jenkins, not Jama. | About 1 to 2 hours |

The cloud result started as a report. The plan was to make it a gate after a few weeks of steady results (section 22 gives both outcomes).

"Nightly" and "release candidate" are several job definitions, one per lane, because a job never runs two lanes. A bench pool (hybrid, gas or electric) is a setting of a bench job, so the three pools are runs of the same definition with different pool settings. "About 12 jobs" counts job definitions, not runs per pool. Count by team and lane: firmware has 2 (bench nightly, bench release candidate); cloud has 5 (simulator nightly, API nightly, smoke, release candidate, staging deploy); app has 3 (mobile nightly, mobile release candidate, smoke); the library's sandbox job and the quarantine job add 2. That is 2 + 5 + 3 + 2 = 12. The cut from 45 to 12 is 1 - 12 / 45 = about 73%.

### 5.7 Environments

Lab network (benches and lab PCs, reachable only by Jenkins agents), staging cloud, Jenkins controller and agents. Benches have control boards and fake sensors, with no water and no gas burner.

## 6. Data model

| Record | Content |
|---|---|
| Bench resource | Name, pool label, properties (serial port, relay channel, board type), reservation state, needs-repair label and note |
| Job settings | Product, suite, lane, bench pool, number of benches, firmware artifact, version, shards, timeout |
| Test tags | smoke, regression and extended. Smoke runs on every merge, regression nightly, extended on release candidates. |
| Shard plan | The tests of each shard, split by past run time. Jenkins keeps each test's duration in its report; the library reads the last run's times. New tests get an average time (second version). |
| JUnit XML | One file per shard, with BLOCKED written as skipped with a "BLOCKED:" message |
| Evidence bundle | Timelines, screenshots, logs from the end-to-end framework |
| Test owner | Each test has an owner in the code |
| Retention | 30 builds per job and artifacts for 10 builds, set by the build discarder. Jama keeps the official record. Failure evidence that Jama links to is saved longer. |

Suite sizes:

| Suite | Before | After | How new tests were picked |
|---|---|---|---|
| Firmware (bench) | About 40 | About 140 | Fault codes, power-loss recovery, mode and limit checks per model, past escaped bugs |
| Cloud (API, MQTT, simulator) | About 120 | About 200 | Every desired and reported field, alerts, energy data, schema checks |
| App (Appium) | About 50 | About 80 | Top user flows on Android and iOS |
| Total | About 210 | About 420 | Risk first: most-used features, safety-related faults, past escaped bugs, high-priority Jama requirements with no automated test |

The bench resource looks like this (names and values are examples):

```
name: bench hybrid 02
labels: pool = hybrid            (after a failed check: pool label removed, label "needs repair" added)
properties: serial port = <port>, relay channel = <channel>, board type = <type>
reservation: none or a technician's name
note: "build <number> failed health check"   (set by the update-lock step)
```

## 7. Interfaces

- Jenkinsfile to library: the settings in section 5.2, a pinned version tag (the global library setting must allow jobs to override the default version).
- Library to Jenkins plugins: lock with a label and a quantity, numbered variables, resource properties as environment variables, the update-lock step for labels and notes, reservations, junit and archive steps.
- Library to sync service: an event at the end of each nightly or release-candidate job with the product and the version. The sync service then updates Jama (see the sync-service file). Merge smoke builds are not sent to Jama, by design.
- Library to Teams: a summary of each run, including which tests were BLOCKED and why.
- Library to bench PCs: the vendor's command-line flash tool; serial reads for the version; relay control.
- Alerts: a Teams alert to the lab for a broken bench.

## 8. Configuration, flags and environments

| Setting | Value |
|---|---|
| Library version | A pinned tag per job (for example version 1.6) |
| Outer timeout | 24 hours, a safety net that includes queue time |
| Inner stage timeout | Default 8 hours; per job in the Jenkinsfile, starts after the lock. The nightly bench lane takes about 10 hours, so a bench job sets the value above the default (the example Jenkinsfile uses about 12). A bench job's value is 2 hours above the 10-hour lane in the example (a 20% margin). |
| Retry | One retry, setup errors only, never for a failed check. The retry wraps only the setup steps (fetch, health check, flash), using the Jenkins retry step. The framework has its own setup-only retry around the lease and the reset (end-to-end framework file). Neither wraps a failed check, so there is at most one retry at each level. |
| Lane | bench, simulator, API or mobile |
| Test tags | smoke on merge, regression nightly, extended on release candidates |
| Bench pools | By heater type (hybrid, gas, electric): 3 pools, with at least 2 benches in the pool of the nightly firmware job and at least 1 in each of the other 2 pools (section 12) |
| Quarantine | Flaky tests go to quarantine with a ticket |
| Secrets | In the Jenkins credentials store, bound only inside the steps that need them, masked in logs |
| Library branch | A protected branch with code review. It is a trusted global library. |
| Build discarder | 30 builds, artifacts for 10 |

## 9. End-to-end flows

### 9.1 Flow: a bench-lane regression run

Trigger: the nightly job, a release-candidate job, or a developer starting a bench run by hand (it waits in the same queue).

| # | Component | Action | Data in and out, rule |
|---|---|---|---|
| 1 | Trigger | Starts the job with the team's settings | Product, suite, lane, bench pool, bench count, firmware, version, shards |
| 2 | Prepare stage (Linux agent) | Validates the settings, fetches the firmware and other artifacts, stashes the firmware | A lab agent has a different workspace, so the firmware is stashed |
| 3 | Bench lane stage | Skipped, before an agent is allocated, when the lane is not bench. Otherwise runs on a lab agent and unstashes the firmware. | Firmware |
| 4 | Lock | Asks the Lockable Resources plugin for the requested number of benches from the pool label. Waits in a queue if none are free. | Numbered variables, one per bench |
| 5 | Inner timeout | Starts after the lock, so queue time does not count | Timeout hours |
| 6 | Health check | Checks each bench. A broken bench gets its shard written as BLOCKED, leaves the pool and the lab is alerted (flow 9.2). | Healthy bench list |
| 7 | Flash | Flashes the firmware with the vendor tool through the bench PC and reads the version back over serial. If the version is wrong after two tries, the result is BLOCKED (flow 9.3). | Version |
| 8 | Suite runner | Runs the suite by tag, one shard per healthy bench, shards split by past run time so they finish together | Shards |
| 9 | Post (always) | On the same lab agent: publishes JUnit and evidence, sends the sync-service event, sends the Teams summary | Results |
| 10 | Lock release | The lock is released when the block ends, even if the build failed | Benches free |

```
Trigger -> Prepare (stash firmware) -> Bench lane -> lock N benches (queue) -> health check
        -> flash + version check -> run shards in parallel -> publish + notify -> release lock
        broken bench at the health check or flash: shard = BLOCKED, bench leaves pool, lab alert
```

### 9.2 Flow: a broken bench

1. The health check fails (or the flash fails) before any test runs.
2. The library writes a JUnit file for that bench's shard that lists the shard's tests as skipped with the message "BLOCKED: <bench> failed health check". Jama then shows BLOCKED, not "not run".
3. The library removes the pool label from the bench, adds a needs-repair label and sets a note with the build number.
4. The lab gets an alert with the reason.
5. The other shards continue on healthy benches.
6. In the morning, the summary shows which tests did not run.
7. Lab technicians recover the board by hand and add the pool label back.
8. For a release candidate, QA re-runs the blocked shard once a bench is free.
9. One catch: a label change does not wake jobs already waiting; they pick the bench up at the next lock event.

### 9.3 Flow: flashing firmware

1. The vendor's command-line flash tool loads the firmware through the bench PC.
2. The pipeline reads the version back over serial.
3. A wrong version leads to one more try. A flash failure is a setup error, so this is the one retry for setup errors: two tries equal the first try plus one retry. The flash tool is the board vendor's command-line programmer.
4. After two tries, the bench's tests are written as BLOCKED, the same way as a failed health check, the bench leaves the pool, the lab is alerted, and the lab recovers the board by hand if it is left dead. The job keeps going on the other bench.

### 9.4 Flow: a technician reserves a bench

1. A technician reserves a bench on the Lockable Resources page for manual work.
2. Jobs skip a reserved bench and wait for others or for its release.
3. The technician releases it, and jobs can take it again.

### 9.5 Flow: smoke on merge

1. A developer merges to main in a team repository.
2. Jenkins runs the smoke tests, tagged smoke, on the simulator and API lanes, in about 15 minutes.
3. Bench tests wait for the nightly run, so a firmware bug can wait until the next morning. This was a known trade-off because benches are scarce.
4. For a risky change, a developer can start a bench run by hand; it waits in the same queue.

### 9.6 Flow: cloud regression on a staging deploy

1. A cloud staging deploy starts the cloud regression job: the cloud deploy pipeline calls the Jenkins remote build trigger (REST) after a successful deploy and passes the build version.
2. The job runs in about 1 to 2 hours. Math: the cloud suite is about 200 cases at about 2 minutes each on the simulator, 200 x 2 = 400 minutes = about 6.7 serial hours. At 3 tests side by side that is about 2.2 hours; at 4, about 1.7 hours. So 1 to 2 hours implies about 3 to 4 heaters in parallel (or a subset of the suite).
3. The cloud team reads the result before promoting to production. Blocking was the cloud team's call. The cloud result started as a report; the plan was a gate once the results were steady (section 22).
4. The cloud API suite already ran nightly, and the manual days removed by this project were app and cross-layer checks. The 2 days of manual checks that the 1 to 2 hour deploy hold replaces is the same figure as the app and cross-layer result: about 2 watched days, about 16 hours at 8 hours a day, now about 5 hours unattended. It is one figure, not an extra saving.
5. Results stay in Jenkins, not in Jama.
6. Cloud deploys at night could clash with nightly regression on staging. The teams agreed on a no-deploy window at night. If a deploy still happened, tests saw broker errors and marked BLOCKED, so it did not look like a product bug.

### 9.7 Flow: migrating teams to the library

1. Inventory the 45 jobs: what they run, the owner and the report format.
2. Build the library with firmware first, the hardest team because of the benches.
3. For one week, old and new jobs take turns on alternate nights, on the same build (benches are too scarce to run both on one night). Results are compared test by test.
4. Switch when they match. Match means: every test gives the same status on both jobs on the same build, and each difference has a cause (a job setting, a library bug or a flaky test). Known flaky tests are in quarantine and are not counted. A week has 7 nights, so each job runs on about 3 or 4 of them; a test is compared only if it ran in both, and the same build is run again on a night that was missed. Each team lead approves the switch and presses the button; work is done in a branch and the team reviews it.
5. Disable the old job and keep it for 30 days, then remove it with the owner's approval. Build history is not lost: Jama keeps the official results.
6. Repeat for cloud with its owners.
7. The app team moved its own jobs with a migration guide. Their Jenkinsfiles were reviewed by the library maintainers.
8. An owner who does not want to move is asked what the job does that the library cannot do. Usually it was one special step, which became a hook. A job is never switched without the owner's approval. A couple of jobs stayed outside the library at first.
9. As freestyle jobs moved, they switched from polling to events for the sync service. In December polling was turned off except for a nightly safety check.

### 9.8 Flow: choosing and growing the suites

1. The QA lead and the engineers pick tests by risk: first the most-used features, then safety-related faults and service-related behavior (power loss, reconnect, fault codes), then every bug that had escaped to a later stage (taken from the bug tracker for the past year, each becoming one regression test; the count of these bugs is at most 140 - 40 = 100 for firmware and at most 420 - 210 = 210 across the whole project, because the new tests also cover fault codes, power loss, mode and limit checks), and high-priority Jama requirements with no automated test.
2. Tags keep the suite from growing without limit: smoke, regression and extended. A review each release to retire tests that no longer catch anything was proposed.
3. QA wrote most of the new tests on the framework.
4. Each test has an owner in the code. Flaky tests go to quarantine with a ticket. The QA lead reviews the suite each release.
5. Tests do not depend on each other: each resets its own heater and gets its own device, so shards can run in any order.

### 9.9 Flow: releasing a library change

1. A change goes through code review on a protected branch.
2. Unit tests (JenkinsPipelineUnit) run.
3. A sandbox job runs the new tag.
4. The tag is released. Jobs pin a version tag and move to the new version when they are ready.
5. Rollback: jobs go back to the previous tag. Early in the rollout, one library change broke every job at once (teams' first moves had loaded the default branch to make switching easier, while the earlier Jama notify step was already pinned). It was rolled back in about 10 minutes. After it, every job pinned a tag and the sandbox job was added.

### 9.10 Flow: Jenkins restart or an agent going offline

- Jenkins restart in the middle of a run: most steps resume. A shell step keeps running on the agent and the pipeline reattaches after the restart. A step in the middle of a network call, such as an HTTP request, can fail. Then that shard is marked failed with a clear reason and re-run. Results are per shard, so only that shard is lost. The lock plugin keeps its state across restarts (see section 5.4), so a resumed build keeps its lock and a re-run shard takes a new one.
- Agent offline: the stage fails with an agent error, not a test failure. The Teams summary says so, and that shard is re-run.

### 9.11 Flow: setting up a new suite

A team copies a short Jenkinsfile, sets the product, suite, lane and the hardware needed, and picks a pinned library tag. By the team's estimate this takes about an hour, against about a day to copy and edit a freestyle job. The setup time was timed for the last two suites.

### 9.12 Flow: sharding

1. Version 1: tests are selected by tag (smoke, regression, extended) and split into shards by test count.
2. Version 2: shards are split by each test's past run time, so shards finish together. Jenkins keeps each test's duration in its report; the library reads the last run's times. A new test with no history gets an average time, so the first nightly after a new test appears still has a time for it.
3. Each shard runs in parallel on its own bench or device.
4. More benches means a shorter run.

### 9.13 Flow: one result from a test to Jama

| # | Component | Action | Data in and out |
|---|---|---|---|
| 1 | Test (end-to-end framework) | Runs and gets a verdict: PASSED, FAILED, BLOCKED or NOT_RUN | Out: verdict; the Jama test case key is in the test name |
| 2 | Reporter (framework) | Writes JUnit XML. BLOCKED and NOT_RUN are written as skipped; BLOCKED has the message prefix "BLOCKED:" and the reason. Writes the evidence bundle and, for Jama cases with steps, a small steps file. | In: verdict. Out: one XML file per shard, evidence bundle |
| 3 | Broken-bench path (library) | If a bench fails before any test runs, the library writes the XML for that shard with its planned tests as skipped "BLOCKED: <bench> failed health check" | Out: XML for the dead shard |
| 4 | Results publisher (library post block, on the same lab agent) | Publishes the JUnit XML and archives the evidence | In: XML. Out: Jenkins results and artifacts |
| 5 | Notify step (library) | Sends one event per nightly or release-candidate build with the product and the version | Out: event to the sync service |
| 6 | Sync service | Reads the build's JUnit results from Jenkins, matches each test by its Jama key, maps the four verdicts one to one to Jama statuses and updates the matching test run | Out: Jama test run statuses and comments |
| 7 | Jama | Holds the official record; a BLOCKED run shows as BLOCKED, not "not run". Evidence that Jama links to is saved longer. | |

```
test -> JUnit XML (Jama key in name) -> publish + archive -> notify event -> sync service -> Jama status
dead bench: library writes BLOCKED XML for the shard -> same path
```

## 10. Reliability and error handling

- Timeouts: an outer 24 hour timeout and an inner timeout per stage, so a hung bench cannot block the queue forever.
- Retry: one retry, only for setup errors, never for a failed check. The pipeline retry covers fetch, health check and flash; the framework retry covers the lease and reset; they never wrap a failed check.
- Broken benches: BLOCKED, removal from the pool, a lab alert; the other benches continue.
- The lock is always released, even when the build fails.
- Library version pins and the sandbox job limit the blast radius of a library change.
- Per-shard results: a lost shard is re-run alone.
- Jenkins restarts and agent loss: section 9.10.
- Controller health: heavy work runs on agents; the library avoids heavy Groovy on the controller; old builds are cleaned by the discarder.
- Staging clashes: the no-deploy window; broker errors give BLOCKED.

## 11. Security and access control

- Secrets are in the Jenkins credentials store, bound only inside the steps that need them, and masked in logs.
- Only reviewed pull requests to a protected branch change the library.
- The library is a trusted global library, so reviewed code runs outside the Groovy sandbox (the sandbox is Jenkins's script safety limit). Reviews are strict for that reason.
- The lab network is internal. Benches and lab PCs are reachable only by Jenkins agents.
- The Jenkins admin reviews plugins and the trusted library.
- Each team lead approves their own switch to the library.

## 12. Performance, scale and cost

| Topic | Fact |
|---|---|
| Run times | Simulator, API and mobile lanes about 5 hours nightly. Bench lane about 10 hours. Smoke about 15 minutes. Cloud staging regression about 1 to 2 hours. |
| Bench lane math | About 140 firmware cases, some run on more than one model, is about 180 bench runs (180 / 140 = about 1.29 runs per case). At about 5 minutes each (mostly the per-test reset) that is 180 x 5 = 900 minutes = about 15 bench-hours of test time. Split across 2 benches it is about 7.5 hours. Flashing and health checks, plus any reset time beyond the per-test reset, add about 2.5 hours, so about 10 hours. Of a 10-hour lock, about 7.5 hours is test time and about 2.5 hours (25%) is flashing, checks and the like; the reset inside the 5 minutes is not counted twice. |
| Benches and pools | Pools are by heater type (hybrid, gas, electric): 3 pools. Derived lower bounds: the nightly firmware job uses 2 benches of its pool (180 runs x 5 min / 2 benches = 450 minutes = 7.5 hours), so that pool has at least 2 benches; the other 2 pools have at least 1 each; so the lab has at least 2 + 1 + 1 = 4 benches. |
| Bench time reserved | About a third of the day (24 / 3 = 8 hours, the same as an 8-hour office day; booked hours from the spreadsheet) to about 70% (0.70 x 24 = about 16.8 lock-hours a day), a ratio of 16.8 / 8 = about 2.1 ("about double"). Benches were the bottleneck: the same hardware gave more test hours, and no new benches were bought. Definition: the 70% is the average, over the benches that firmware jobs lock, of lock hours divided by 24, read from lock start and end times in build logs. The nightly firmware job locks 2 benches of its pool (above), so those 2 benches count; benches of the other pools are locked by release-candidate runs and runs started by hand. A bench reserved by a technician is not counted, because build logs record job locks only. Breakdown of the 70%: the nightly bench lane is about 10 of 24 hours, about 42%. Release-candidate runs are about one a week (one bench run of about 10 hours, 10 / 7 = about 1.4 hours a day, about 6%). That makes about 42% + 6% = about 48%. The other about 22% (about 5.3 hours a day) comes from runs started by hand and from reruns of blocked shards. Test time: in the 10-hour night about 75% is test time (7.5 of 10 hours). If the same 25% overhead applies to the whole 16.8 lock-hours, about 16.8 x 0.75 = 12.6 hours, or about 52% of the 24 hours, is test time. Applied only to the nightly lane and the release-candidate run (about 10 + 1.4 = 11.4 lock-hours, 75% = about 8.6 hours of test time, about 36% of the day), the hand-started runs and reruns, which may have a different overhead, are a separate range. One lab PC drives several benches. |
| Setup cost | About 1 day to about 1 hour for a new suite's job |
| Shards | Split by past run time so they finish together; more benches shorten the run |
| Cost | No new benches were bought for the increase in use. Nightly bench and cloud load on staging increased. |

## 13. Testing and quality

- Library tests: JenkinsPipelineUnit tests (its declarative test class, since the standard pipeline is declarative) plus a sandbox job that runs the new tag before release.
- Comparison week: old and new jobs take turns on the same build, and results are compared test by test before a team switches.
- Smoke, regression and extended tags control the cost of the suite.
- Flaky tests go to quarantine with a ticket and an owner.
- Escaped bugs from the past year became regression tests.
- Test independence: each test resets its own heater and gets its own device.

## 14. Build, CI/CD, deployment and rollout

- The library is a separate git repository with steps in a vars folder and helper classes in a source folder. Teams load it with a version tag.
- Library releases: review, unit tests, sandbox job, tag.
- Rollout: firmware first (hardest, benches), then cloud, then app, which moved its own jobs with a guide. Old jobs are disabled and kept for 30 days.
- The library adds the Jama notify step that existed earlier (pinned since August). The standard pipeline extends that small library.
- Ownership after the internship: the QA tools owner, with the Jenkins admin for reviews. Docs, tests and a release checklist were left behind.

## 15. Monitoring, alarms and operations

- A Teams summary per run lists results and which tests were BLOCKED, with reasons. Each BLOCKED alert came with a reason, which the lab said saved them guessing.
- A Teams alert to the lab for a broken bench.
- Jenkins run times are the source for run-time metrics.
- Lock start and end times in the build logs give bench time. The plugin shows current use, not history.
- Jama shows official results through the sync service.
- Library status: the QA tools owner and the Jenkins admin.
- A simple dashboard of run times and false alarms by lane was not built and is future work.

## 16. Incidents, bugs and fixes

| Date | What broke | Cause | Fix | Result |
|---|---|---|---|---|
| October (early in the rollout) | One library change broke every job one morning | Teams' first moves loaded the default branch of the library instead of a pinned tag | Rollback in about 10 minutes; every job pins a tag; unit tests and a sandbox job added | A bad change reaches only teams that choose to upgrade |
| October (before the bench pools started) | Lab technicians worried that jobs would take benches needed for manual work | No way to protect a bench from jobs | Reservations in Jenkins; a reserved bench is never used by jobs | The worry went away once they saw it |
| October to December | The app team wanted to keep its own job | It had special steps | A hook for custom steps in the library | The team kept its part and still used the standard stages |
| Per run | A bench or flash failed in the middle of the night | Broken board or failed flash | BLOCKED, bench removed from the pool, lab alert; other benches continue | The rest of the run completes |
| Per run | Cloud deploys at night clashed with nightly regression | Shared staging | No-deploy window; broker errors give BLOCKED | Less confusion with product bugs |
| Per run | A job shown "not run" when a bench died before tests | No JUnit file existed | The library writes a BLOCKED JUnit file for the shard | Jama shows BLOCKED |

## 17. Metrics and results

| Number | Meaning | How measured | Period |
|---|---|---|---|
| Automated regression cases, about 210 to about 420 (firmware about 40 to about 140, cloud about 120 to about 200, app about 50 to about 80) | Total automated cases | Jama filter on the "automated" field | Before the project to December 2024 |
| Firmware regression phase, about 4 working days to about 1.5 | Working days of the firmware regression phase per release. Before: about 0.5 booking and flashing, about 2.5 attended bench runs, about 1 hardware-only manual tests. After: one unattended overnight run of about 10 hours, about 0.5 reviewing results, about 1 manual. The overnight hours count as zero working days because nobody attends the run; only the 0.5 day of reviewing counts. The 2.5 days is QA's plan figure for attended runs. Derived check: the before suite of about 40 firmware cases gives about 40 x 1.29 = about 51 bench runs (same ratio as the after suite). At about 5 minutes each that is about 255 minutes = about 4.3 bench-hours of test time. The attended time is 2.5 days x 8 hours = 20 hours, so about 20 h / 51 runs = about 23 minutes of attended time per run, of which about 18 minutes is not test time. For example, the 18 minutes of attended time per run can be: starting the run and choosing the build about 5, watching the run about 5, collecting and renaming logs about 4, restarting after a hang about 4 (5 + 5 + 4 + 4 = 18). Flashing and booking belong to the separate 0.5 day. | Release calendar and QA's plan | Early data from the first firmware releases after the switch. |
| App and cross-layer regression, about 2 watched days to about 5 hours overnight, unattended | The cloud API suite already ran nightly, so this covers the app and the cross-layer checks | Jenkins run times | After the switch |
| Test jobs, about 45 to about 12 | Job definitions, from about 30 freestyle and about 15 pipelines to about 12 pipeline definitions. Rule: one definition per lane and trigger for each team (firmware 2, cloud 5, app 3) plus the sandbox and quarantine jobs, 2 + 5 + 3 + 2 = 12. Cut = 1 - 12 / 45 = about 73%. A bench pool is a setting of a bench job, not a separate definition. | Jenkins | Before to December |
| Bench time reserved, about a third of the day to about 70% | Share of 24 hours | Before: booking spreadsheet (booked hours divided by 24). After: lock start and end times from build logs. Different sources, and booked time is not used time, so the old figure is generous to the old way. The 70% includes flashing and health checks. Math: before about 24 / 3 = 8 hours (an office day), after about 16.8 of 24 hours, ratio about 2.1. Breakdown and definition are in section 12. | Before and after |
| New suite setup, about 1 day to about 1 hour | Time to set up a job for a new suite | The team's estimate, timed for the last two suites | After |
| Job count and library | 45 jobs, one library, Jenkinsfile of about 10 lines | Jenkins | After |

Math: (4 - 1.5) / 4 = 62.5%, so "about 60%" if a percentage is used. That percentage is for the regression phase, not for the whole release.

Scope of the figures: manual testing is not all eliminated. Releases did not double in speed and are not 60% faster; only the regression phase got shorter, and the release date depends on more than testing. QA wrote about 175 of the 210 new tests. The app team moved its own jobs. The 70% bench figure is an average, not a daily level. Bench use before was not measured the same way as after.

What drove the 4 to 1.5 days: the overnight bench lane, automatic flashing and queuing came from the pipeline work. The lab's manual day stayed. About half a day of booking and flashing went away, and about 2.5 days of watched bench runs became one overnight run.

## 18. Decisions and trade-offs

| Decision | Options | Chosen | Why | Trade-off |
|---|---|---|---|---|
| Reuse | Copy templates; shared library | Shared library | Copies drift (in a month 45 jobs would be 45 versions again). A fix is made once and teams get it by bumping a version tag. | One change could break all; fixed with version pins |
| Pipeline style | Scripted; declarative | Declarative with small script blocks | Easier for other teams to read | Less freedom |
| Bench sharing | Spreadsheet; one agent per bench; lockable resources | Lockable resources | Queues, reservations, properties, cross-stage locks; one lab PC drives several benches | One more plugin |
| Broken bench | Fail the job; BLOCKED and remove from the pool | BLOCKED and remove | Other shards keep going; the lab knows | The lab must add the bench back |
| Parallelism | Serial; shards | Shards by past run time | Shards finish together | More moving parts |
| Triggers | Release only; nightly; every merge | Smoke on merge, full nightly, full on release candidate | Fast feedback and deep checks at night | Night-time bench and cloud load; bench bugs found next morning |
| Migration | Big bang; one team at a time | One at a time; old and new take turns on the same build for a week | Trust; easy rollback | Slower |
| Retries | None; any; setup-only | One setup-only retry | Does not hide bugs | Some runs stay red |
| CI tool | Jenkins; GitHub Actions or GitLab CI with self-hosted runners | Jenkins | Already the company tool with lab agents and credentials; changing CI tools was a large job that the QA team could not decide alone. The problem was that every job was built differently, which a shared library fixes. | Jenkins quirks remain |
| Library trust | Sandboxed; trusted | Trusted global library | Needed for the pipeline's steps | Only reviewed code runs outside the Groovy sandbox |
| Custom needs | Fork the library; hook for custom steps | Hook for custom steps | The app team kept its special setup and used standard stages | If many teams need the same hook, it moves into the library |
| Smoke scope | Bench tests on merge; simulator and API only on merge | Simulator and API only | Benches are scarce | Firmware bugs wait until morning |
| Cloud regression and deploy | Hard gate; report | A report to begin with; a gate was the plan once the results were steady; it may have stayed a report or become a staging gate after a few weeks of steady results (section 22) | Keeps the cloud team's release call with the cloud team | Not automatic |
| Job count | 3 jobs; 12 jobs | About 12 job definitions | Many of the 45 were copies, one per model or branch; the library takes those as settings. Separate definitions stay where the trigger differs: one per lane and trigger for each team (firmware 2, cloud 5, app 3) plus the sandbox and quarantine jobs, which makes 2 + 5 + 3 + 2 = 12. | More jobs than the minimum |
| Complexity | Leave it in 45 jobs; move it into one library | One library | Some complexity moved into the library, but in one place with tests and a version, instead of copied 45 times. The real gain is fewer jobs that anyone can read. | One place to break |
| Dashboard | Build a web dashboard; Teams summary and Jama | Teams summary and Jama | Enough for the date | No dashboard |

## 19. Known limits and future work

Known limits:

1. The bench lane is still about 10 hours. More benches or smarter test choice would cut it.
2. No test selection by change yet.
3. No dashboard, only Teams and Jama.
4. Some hardware tests stay manual by design.
5. A firmware bug can wait until the next morning because bench tests run at night.
6. Label changes do not wake waiting jobs.
7. Doubling the suite doubles maintenance; ownership in code and quarantine reduce this. It also hits the bench limit: doubling the firmware cases would give 7.5 x 2 = 15 hours of test time plus about 2.5 hours of overhead = about 17.5 hours on 2 benches, which no longer fits one night. That is the reason for the future-work item of more benches: on 4 benches the same doubled suite is 15 / 2 = 7.5 hours + 2.5 = about 10 hours again.
8. The 4 to 1.5 days figure is early data.
9. A bad library change can still reach teams that upgrade.

Future work: run only the tests a change can affect on merge; add more benches to shorten the bench lane; over-the-air update tests; a dashboard of run times and false alarms by lane.

## 20. Timeline

| Date | Milestone |
|---|---|
| June 2024 | Onboarding; the sync-service work begins |
| July | Sync-service pilot with firmware; manual Jama entry continues for the other teams until late July |
| August | A small library with the pinned Jama notify step exists |
| September to October | End-to-end framework; the nightly cloud tests move onto it |
| October | Standard pipeline and Lockable Resources bench pools take over device locking; suites grow |
| October to December | Firmware and cloud jobs moved with their owners; the app team moves its own jobs; comparison week per team |
| Q4 2024 (October to December), before the firmware release candidate | The bench lane must run that cycle's regression; the date is a Q4 2024 release candidate |
| December | About 45 jobs became about 12; suites at about 420 cases; polling off except the nightly safety check; hand-off docs |

## 21. Lessons learned

1. Standardize the boring parts (stages, reports, names) so teams differ only where they must.
2. Hardware is a shared, scarce resource. Queue it; do not book it in a spreadsheet.
3. Migrate one team at a time and compare old and new on the same build. Switch only when results match. That is how trust is earned.
4. A pipeline people cannot debug will not be trusted. Health checks, clear BLOCKED reasons and one report format made failures easy to read.
5. Ask technicians first what they need. Reservations answered the lab's worry.
6. Pin versions of shared code.

## 22. Where sources give different figures

| Topic | Figure used above | Other figure in the sources |
|---|---|---|
| Firmware regression before | About 4 working days (about 0.5 + 2.5 + 1) | Another description gives most of a working week for regression alone |
| Firmware regression change | About 62.5% shorter (4 to 1.5 days), "about 60%" | A rounded 60% is also used for the same change |
| Release evidence | Early data from the first firmware releases | The overnight bench run is measured at about 10 hours; the 1.5 days is the plan for a release |
| Bench time reserved | About a third to about 70% of the day | Different sources before (spreadsheet) and after (build logs). Locked time is not testing time. |
| Result retention | 30 builds and artifacts for 10 builds | Failure evidence linked from Jama is kept longer |
| Cloud regression and releases | Started as a report; blocking is the cloud team's call | Two outcomes are described: it stayed a report, or it became a staging gate after a few weeks of steady results |
| Cloud regression and manual checks | The cloud API suite already ran nightly; the manual days removed were app and cross-layer checks (about 2 watched days, about 16 hours at 8 hours a day, now about 5 hours unattended) | Another description of the deploy hold gives the same about 2 days |
| Cloud suite before | About 120 cases (the cloud suite) | The same cases are the like-for-like set of the framework file |
| Bench lane duration | About 10 hours | About 7.5 hours of test time on 2 benches plus flashing, checks and resets |
| Firmware attended bench time before | About 2.5 working days = 20 attended hours (QA's plan figure), about 23 minutes per bench run | About 40 cases give about 51 runs at about 5 minutes each = about 4.3 bench-hours; the other about 18 minutes per run is derived in section 17 |
| Bench time reserved after | About 70% of 24 hours (about 16.8 lock-hours a day) | The nightly bench lane is about 10 of 24 hours (about 42%); release-candidate runs add about 6%; the rest (about 22%, about 5.3 hours a day) comes from hand-started runs and reruns |
| New suite setup time | About 1 hour (estimate) | Timed for the last two suites |

## Glossary

| Term | Meaning |
|---|---|
| Regression suite | Tests that check that features which worked before still work after a change |
| Jenkins shared library | Pipeline code in its own git repository. Jenkinsfiles load it with a version tag. Steps live in a vars folder and helper classes in a source folder. |
| Jenkinsfile | The file that defines a pipeline as code |
| Declarative pipeline | A Jenkins pipeline with a fixed structure (stages, post, options), with small script blocks for logic |
| Agent, label, executor | An agent is a machine that runs steps. A label picks which machines a stage can use. Executors are how many jobs an agent runs at once. |
| Lockable Resources plugin | Jenkins plugin that makes items bookable. Labels act as pools, a job asks for a quantity, and technicians can reserve resources. |
| HIL bench | Hardware-in-the-loop: a real control board with a PC that powers, flashes, reads and fakes its sensors |
| Health check | A pre-test check that a bench is ready |
| Shard | One group of tests run in parallel on its own bench or device |
| Freestyle job | An older Jenkins job type configured in the UI |
| BLOCKED | The setup was not ready; not a product failure |
| Smoke, regression, extended | Test tags: on every merge, nightly, on release candidates |
| Release candidate | A build proposed for release |
| Trusted library | A global Jenkins library whose code runs outside the Groovy sandbox |
| Groovy sandbox | Jenkins's script safety limit |
| Stash | A Jenkins way to copy files between stages that run on different agents |
| Build discarder | A Jenkins setting that removes old builds and artifacts |
| JenkinsPipelineUnit | A unit-test library for Jenkins pipelines |
| Jama | Requirements and test management tool |
| Sync service | The Spring Boot service that sends Jenkins results to Jama |

### Public references

| Title | Public link |
|---|---|
| Jenkins Lockable Resources plugin | https://github.com/jenkinsci/lockable-resources-plugin |
| Jenkins HTTP Request step | https://www.jenkins.io/doc/pipeline/steps/http_request/ |
| Jenkins Remote Access API | https://www.jenkins.io/doc/book/using/remote-access-api/ |
| Jenkins shared libraries | https://www.jenkins.io/doc/book/pipeline/shared-libraries/ |
| Jenkins declarative pipeline syntax | https://www.jenkins.io/doc/book/pipeline/syntax/ |
| JenkinsPipelineUnit | https://github.com/jenkinsci/JenkinsPipelineUnit |
