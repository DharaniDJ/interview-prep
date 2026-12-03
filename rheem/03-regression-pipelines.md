# Interview Prep: Regression Suites and Standard Jenkins Pipelines (Rheem, 2024)

Resume bullet under review:

> Expanded automated regression test suites across hardware and cloud release pipelines -- eliminating manual bottlenecks and accelerating release cycles by standardizing test execution through Jenkins CI/CD.

Speaker: Dharani Chinta, Systems Software Engineering Intern, Rheem Manufacturing, Montgomery, AL (Jun–Dec 2024).

Read `00-overview.md` first. Names marked *(made up)* are examples. Numbers come from the numbers model (overview, section 5). Items marked **[CONFIRM]** need your real answer (section 8).

---

## SAFE MODE: say this part in the interview

Numbers match `00-overview.md` section 0.3. Rules are in section 0.
Everything below this section is background. Don't quote its numbers or stories.

### Bullet (weight: Medium, follow-on story)

*Doubled automated regression coverage (210 → 420 cases) and consolidated 45 Jenkins jobs into 12 on one shared library with automatic test-bench locking, cutting firmware regression time by 60%.*

Numbers to say and how to back them: `00-overview.md` section 0.3. The 60% is the weakest number: call it early data.

### Safe 60-second version

"At Rheem, regression was the slowest part of each release. Much of it was hands-on work. People booked shared lab hardware by hand. They loaded firmware and started runs themselves. And each team's Jenkins jobs were built differently.

I built one standard pipeline in a Jenkins shared library. A team's Jenkinsfile became a few lines. Every job got the same stages, reports and retry rule. Jenkins handled access to the shared lab devices, so jobs waited their turn instead of clashing. Then we grew the automated suites, and QA wrote most of the new tests.

About 45 different jobs became about 12 on one library. Automated cases went from about 210 to 420. And on early data, the firmware regression phase went from about 4 days to 1.5."

### Safe STAR speech (about 4 minutes)

**Situation.** "Regression was the slowest part of each release. A lot of it was hands-on work. People booked shared lab hardware by hand. They loaded firmware and started each run themselves.

Also, each team's Jenkins jobs were built differently. Reports, timeouts and names didn't match. So results were hard to compare, and hard to send to Jama."

**Task.** "My task was to grow the automated regression suites, and make every team run tests the same way in Jenkins. The goal was regression that runs on its own, with the same results format for every team. My part was the standard pipeline and the hardware steps. Each team moved its own jobs with me. The QA lead chose which tests to automate first."

**Action.** "I built one standard pipeline in a Jenkins shared library. A team's Jenkinsfile became a few lines: the product, the suite, and the hardware it needs. Every job got the same stages, reports, timeouts and retry rule. And results went to Jama the same way.

For hardware, Jenkins now handled access to the shared lab devices. A job asks for the devices it needs, waits its turn, and gets them. Before tests, the pipeline loads the firmware and runs a health check. If a device is broken, its tests show as BLOCKED, and the lab gets an alert. The other devices keep testing.

Then we grew the suites by risk. First the most-used features. Then error handling. Then bugs that had escaped before. QA wrote most of the new tests on the framework.

We moved one team at a time. Before switching, we compared old and new results on the same build. We switched only when they matched."

**Result.** "About 45 different jobs became about 12 on one library, so results looked the same everywhere. Automated regression doubled, from about 210 cases to 420. QA wrote most of the new tests. Nobody booked hardware or started runs by hand anymore. On the first releases, the firmware regression phase went from about 4 days to 1.5. Most of that came from runs moving overnight, unattended."

**Lessons.**
1. "Standardize the boring parts, so teams differ only where they must."
2. "Shared hardware needs a queue, not manual booking."
3. "Move one team at a time, and compare before you switch."

### Safe answers for the risky questions

**"How much faster did releases get?"**
"I only claim the testing part. The firmware regression phase went from about 4 days to 1.5, on early data from the first releases. About half a day of booking and flashing went away. And about 2.5 days of watched bench runs became one overnight run. The release date depends on more than testing, so I don't claim that."

**"Did the cloud deploy wait for your tests?"**
"The cloud team used our results before they released. Blocking a release was their call, not mine."

**"How many jobs, tests or devices?"**
"About 45 jobs became about 12. Cases went from about 210 to 420; firmware grew most, about 40 to 140. Those new cases are the ones from the framework, not extra ones. I don't remember the exact device count, so I won't guess."

**"Did you move every team's jobs yourself?"**
"No. I built the pipeline and helped each team move. Each team approved its own switch."

**"How did you share the lab hardware?"**
"Jenkins kept a queue for the shared devices. A job waits until the devices it needs are free. When the job ends, they are released, even if it failed."

**"What if a device breaks in the middle of the night?"**
"The health check catches it before tests run. Its tests show as BLOCKED, not FAILED. The device leaves the pool, and the lab gets an alert. The other devices keep testing."

**"Won't one shared library break everyone at once?"**
"It can, so jobs use a fixed version of the library. A change is tested first. Teams move to the new version when they are ready."

**"Why not a different CI tool?"**
"Jenkins was already the company tool, with the lab agents in it. The real problem wasn't Jenkins. It was that every job was built differently. A shared library fixed that."

**"What stayed manual?"**
"Tests that need a full heater with water and heat, and look-and-feel checks of the app. Lab staff kept those."

**"What would you do next?"**
"Run only the tests a change can affect. Add more lab devices to shorten long runs. And add a simple dashboard of run times and false alarms."

---

## 0. Read this first: does the bullet make sense?

**Short answer: yes, this is normal CI/CD work. But the bullet has no number, and two words claim too much.**

| Part of the bullet | Real-world check | Verdict |
|---|---|---|
| "Expanded automated regression test suites" | Normal work. Give the size: ~210 → ~420 cases. | Realistic; add the number |
| "across hardware and cloud release pipelines" | Hardware means test benches with real control boards. Jenkins can run jobs on lab agents and queue shared benches with the Lockable Resources plugin (`lock` with a label and a quantity). | Realistic. Explain the bench part. |
| "eliminating manual bottlenecks" | "Eliminating" is absolute. Some hardware tests (with water and heat) stay manual. | Say "removing" or "cutting", and name the bottlenecks |
| "accelerating release cycles" | An intern does not set the release schedule. Claim what you can show: the regression phase got shorter. | Reword: "cut the regression phase from ~4 days to ~1.5" |
| "by standardizing test execution through Jenkins CI/CD" | One shared library with one standard pipeline. Same stages, reports, rules and notifications for every team. | Realistic |

### Suggested bullet

*Expanded automated regression for water heater firmware and EcoNet cloud releases (~210 → ~420 cases) and standardized them on one Jenkins shared library with automatic test-bench booking; cut the firmware regression phase from ~4 days to ~1.5 days.*

---

## 1. The 60-second version (model version: say the SAFE MODE one until you confirm)

"At Rheem, regression was the slowest part of each release. A firmware regression took about four working days. People booked test benches in a spreadsheet, flashed boards by hand, and started each run themselves. And about 45 Jenkins jobs were each built differently.

I grew our shared Jenkins library into one standard pipeline. A team's Jenkinsfile became about 10 lines. Every job got the same stages, report format, timeouts, retry rule and notifications. For hardware, the lab and I made each bench a lockable resource, in pools by heater type. Jobs wait in a queue, flash the firmware, run a health check, and test overnight. Then the automated regression suites doubled, from about 210 to about 420 cases. QA wrote most of the new tests.

On the first firmware releases after the switch, the regression phase went from about 4 days to about 1.5. App and cross-layer regression became an overnight run."

---

## 2. Main STAR speech (model version: say the SAFE MODE one until you confirm)

### Situation (about 50 seconds)

"Regression was the slowest part of each release. For a firmware release, QA needed about four working days. Regression alone took most of a working week. A big reason was manual work. People booked test benches in a shared spreadsheet. They flashed firmware onto each board by hand. They started each test run themselves, and collected the logs.

Also, each team had its own Jenkins jobs, about 45 in total, all built differently. They used different report formats, timeouts and names. So results were hard to compare, and hard to send to Jama. The cloud API tests already ran every night. But the app tests and the cross-layer checks took about two days, and someone had to watch them."

### Task (about 30 seconds)

"My task was to grow the automated regression suites for firmware and cloud. And every team had to run tests the same way in Jenkins. The goal was regression that runs unattended, overnight, with results that look the same for every team.

My part was the standard pipeline, the bench steps, and moving the firmware and cloud jobs. The QA lead decided which tests to automate first. The app team moved their own jobs."

### Action (about 2 minutes)

"First, I listed all 45 jobs: what they ran, who owned them, and what they produced.

Then I grew our small shared Jenkins library into one standard pipeline. Until then, it had only the Jama notify step. A team's Jenkinsfile became about 10 lines: product, suite, lane, and how many devices. Every job now gets the same stages and reports. Same timeouts, same retry rule. And every nightly and release-candidate job sends its results to Jama.

For hardware, the hard part was the benches. With the lab, we turned each bench into a lockable resource, a bookable item in Jenkins. Benches sit in pools by heater type. A job asks for 'two hybrid benches', waits in a queue, and gets them. No more spreadsheet. Each bench stores its serial port and relay channel as properties. I wrote the steps that lock, check and flash them.

Before the tests, the pipeline flashes the firmware, checks the version, and runs a health check. If a bench is broken, its tests show as BLOCKED in Jama. The bench leaves the pool, and the lab gets an alert. The other benches keep testing. And lab technicians can reserve a bench in Jenkins for manual work, so the queue respects them.

For the cloud, each staging deploy also starts our regression job. The cloud team reads the result before they promote. **[CONFIRM: say "gate" only if it really blocked the deploy.]**

Then we grew the suites. With the QA lead, I picked tests by risk. First the most-used features. Then fault codes and power-loss recovery. And every bug that had escaped before. QA wrote most of them on the framework, and I wrote some.

We moved teams one at a time. I moved firmware first, because it was the hardest, and then cloud, each with the job owners. The app team moved their own jobs with my guide. For one week, the old and new jobs took turns on the same build, and we compared the results. We switched only when they matched."

### Result (about 1 minute)

"The firmware regression phase went from about 4 working days to about 1.5. That is from the [two] firmware releases after the switch, so it is early data. **[CONFIRM the count]** The automated part runs overnight, in about 10 hours. Then lab techs spend a day on hardware-only tests.

App and cross-layer regression went from about 2 watched days to an unattended overnight run of about 5 hours.

Automated regression cases doubled, from about 210 to about 420. The 45 jobs became about 12, all on one library. Benches used to be booked for about a third of the day. Now they are locked by jobs about 70% of the day, mostly at night. By my estimate, a job for a new suite now takes about an hour to set up, not a day."

### Lessons learned (about 40 seconds)

1. "**Standardize the boring parts**, like stages, reports and names, so teams only differ where they really must."
2. "**Hardware is a shared, scarce resource.** Queue it. Don't book it in a spreadsheet."
3. "**Migrate one team at a time, and compare old and new on the same build.** Switch only when results match. That is how you earn trust."
4. "**A pipeline people can't debug won't be trusted.** Health checks, clear BLOCKED reasons and one report format made failures easy to read."

---

## 3. Deep-dive notes

### 3.1 Before and after

| | Before | After |
|---|---|---|
| Jobs | ~45 jobs (~30 freestyle, ~15 pipelines), each built differently | ~12 pipeline jobs on `qa-pipeline-lib` *(made up)* |
| Bench booking | Shared spreadsheet and chat messages | Lockable Resources pools; jobs queue; techs reserve in the UI |
| Firmware flashing | By hand, per board | Pipeline step, then a version check |
| Start a full regression | The cloud API suite (~120 cases) already ran nightly. Firmware and app regression were started by hand and watched. | Nightly, on release candidates, and after staging deploys |
| Reports | Different formats | JUnit XML + evidence bundle, same for everyone |
| Results to Jama | Typed by hand until the July pilot (firmware) and late July (cloud and app); then file 01's service, still polling the freestyle jobs | Events from every job, from the standard pipeline; polling off in December |
| Firmware regression phase (working days) | ~4: ~0.5 booking and flashing, ~2.5 attended bench runs, ~1 hardware-only manual tests | ~1.5: one unattended ~10 h overnight run, ~0.5 reviewing results, ~1 manual |
| App and cross-layer regression | ~2 days, watched | ~5 h overnight, unattended |
| Bench time reserved | About a third of the day (booked office hours, from the booking spreadsheet) | ~70% of the day (lock start and end times from build logs; the plugin shows current use, not history) |

The suites grew from ~210 to ~420 cases. These ~210 new cases are the same ones as in file 02: written on the framework (mostly by QA), run by these pipelines. Don't count them twice.

### 3.2 A team's Jenkinsfile

```groovy
@Library('qa-pipeline-lib@v1.6') _          // pinned version
standardTestPipeline(
  product:   'wh-firmware',
  suite:     'regression',
  lane:      'bench',                        // bench | sim | api | mobile
  benchPool: 'wh-bench-hybrid',              // a lockable-resource label
  benches:   2,
  firmware:  params.FW_ARTIFACT,
  version:   params.RELEASE_VERSION,
  shards:    2,
  timeoutHours: 12
)
```

### 3.3 Inside the library (sketch)

```groovy
// vars/standardTestPipeline.groovy
def call(Map cfg) {
  pipeline {
    agent none
    options {
      timestamps()
      timeout(time: 24, unit: 'HOURS')      // outer safety net only; it also counts time waiting for benches
      buildDiscarder(logRotator(numToKeepStr: '30', artifactNumToKeepStr: '10'))
    }
    stages {
      stage('Prepare') {
        agent { label 'linux' }
        steps {
          script { validateConfig(cfg); fetchArtifacts(cfg) }
          stash name: 'fw', includes: 'firmware/**'   // the lab agent has a different workspace
        }
      }
      stage('Bench lane') {
        when { beforeAgent true; expression { cfg.lane == 'bench' } }   // skip before asking for a lab agent
        agent { label 'hil-lab' }
        steps {
          unstash 'fw'
          lock(label: cfg.benchPool, quantity: cfg.benches, variable: 'BENCH') {
            timeout(time: cfg.timeoutHours ?: 8, unit: 'HOURS') {   // starts after the lock, so queue time doesn't count
              script {
                def benches = (0..<cfg.benches).collect { env."BENCH${it}" }   // numbered vars, as the plugin advises
                def healthy = benchHealthCheck(benches)    // a broken bench: its shard is written as BLOCKED,
                                                           // the bench leaves the pool, and the lab is alerted
                flashFirmware(healthy, 'firmware/')        // then read back the version; a failed flash = same as above
                runSuite(cfg, healthy)                     // runs the econet-e2e tests, one shard per healthy bench
              }
            }
          }
        }
        post {
          always {                            // on the same agent, so the JUnit XML and evidence are here
            publishResults()                  // junit + archiveArtifacts for the evidence bundle
            notifyJamaSync(product: cfg.product, version: cfg.version)
            notifyTeams(cfg)
          }
        }
      }
      // 'Sim and API lane' and 'Mobile lane' follow the same pattern, each with its own post block
    }
  }
}
```

Why the `post` is inside the lane stage: with `agent none` at the top, a top-level `post` has no workspace, so `junit` and `archiveArtifacts` would fail. The files are also on the lab agent. A job runs one lane, so each build still sends one Jama event. `timestamps()` needs the Timestamper plugin.

**When a bench fails before any test runs.** No test means no JUnit file, and Jama would show the tests as not run. So the library writes a JUnit file for the broken bench's shard. It lists that shard's planned tests as skipped, with the message `BLOCKED: bench-hybrid-02 failed health check`. The library already knows each shard's test list, because it split the shards. Jama then shows BLOCKED, and the other shards run on the healthy benches. For a release candidate, QA re-runs the blocked shard once a bench is free.

### 3.4 Benches as lockable resources

- Each bench is a resource, like `bench-hybrid-02` *(made up)*, with labels for its pool (`wh-bench-hybrid`) and properties: serial port, relay channel, board type. The plugin exposes properties to the job as environment variables.
- A job asks for a label and a quantity: `lock(label: 'wh-bench-hybrid', quantity: 2, variable: 'BENCH')`. If none are free, it waits in a queue.
- The lock is released when the block ends, even when the build fails.
- **Manual work:** a lab technician can reserve a bench in the Lockable Resources page. Jobs skip it until it is released.
- **Broken bench:** the health check fails, so the job writes that shard's tests as BLOCKED (see 3.3) and runs `updateLock` to remove the pool label, add `needs-repair` and set a note with the build number. The lab adds the label back after the repair. One catch: changing a label does not wake up jobs that are already waiting. They pick the bench up at the next lock event, such as another job's release.
- **Why locks and not "one agent per bench":** one lab PC drives several benches. A job may need a bench across stages. And locks give technicians reservations. **[CONFIRM: your lab layout.]**

### 3.5 What runs where

| Lane | Runs on | Example regression tests |
|---|---|---|
| Bench | Lab PC + real control boards | Mode changes per model, setpoint limits, fault codes from faked sensors, power-loss recovery, Wi-Fi reconnect, firmware version report |
| Sim and API | Linux agents + `wh-sim` + staging cloud | Login and token, device list, desired → reported for each field, alert count, energy report data, message schema checks |
| Mobile | Mac agent + phones | Login, device list, set temperature, change mode, Away, energy screen, alerts screen |

### 3.6 Triggers

| Trigger | What runs | Time |
|---|---|---|
| Merge to main (each team) | Smoke: sim and API lanes, tagged `smoke` | ~15 min |
| Nightly | Full regression: all lanes | Sim/API/mobile ~5 h; bench ~10 h |
| Release candidate | Full regression + every bench pool | Overnight |
| Staging deploy (cloud) | Cloud regression. The cloud team reads the result before they promote **[CONFIRM: a hard gate, or a report?]**. Results stay in Jenkins, not Jama. | ~1–2 h **[CONFIRM]** |

"Nightly" and "release candidate" are several jobs, one per lane or bench pool. So each gets its own Jama cycle, and a job never runs two lanes.

### 3.7 How the suites grew (model) [CONFIRM]

| Suite | Before | After | How we picked new tests |
|---|---|---|---|
| Firmware (bench) | ~40 | ~140 | Fault codes, power-loss recovery, mode and limit checks per model, escaped bugs |
| Cloud (API, MQTT, sim) | ~120 | ~200 | Every desired/reported field, alerts, energy data, schema checks |
| App (Appium) | ~50 | ~80 | Top user flows on Android and iOS |
| **Total** | **~210** | **~420** | Risk first: most-used features, safety-related faults, past escaped bugs, high-priority Jama requirements with no automated test |

Not automated: tests that need full heaters with water and heat, installation checks, and look-and-feel reviews. Lab technicians kept those manual.

### 3.8 Migration plan

1. Inventory the 45 jobs: what they run, the owner, the report format.
2. Build the library with firmware first, the hardest team (benches).
3. For one week, old and new jobs take turns on alternate nights, on the same build (benches are too scarce to run both on one night). Compare results test by test.
4. Switch when they match. Disable the old job and keep it 30 days, then remove it with the owner's OK.
5. Repeat for cloud with its owners. The app team moved their own jobs with my migration guide, and I reviewed their Jenkinsfiles.

### 3.9 Keeping the library safe

- Jobs pin a version tag: `@Library('qa-pipeline-lib@v1.6')`. This needs the global library setting that lets jobs override the default version.
- Library changes go through code review on a protected branch.
- Unit tests with JenkinsPipelineUnit (its declarative test class, since the standard pipeline is declarative), plus a sandbox job that runs the new tag before release.
- It is a trusted global library, so only reviewed code runs outside the Groovy sandbox.
- **[CONFIRM: if true]** Early on, one library change broke every job at once. I rolled it back in about 10 minutes. That is why jobs now pin versions, and why the sandbox job exists.
  - Fit with file 01: the August Jama step was already pinned (`@v1.0`). In this story, when the standard pipeline came out, teams' first moves loaded the default branch, to make switching easier. That gap is what broke. After it, every job pinned a tag. If the story is not true, drop this bullet, J2 and P14.

---

## 4. Question bank with spoken answers

> **Safe mode:** concept answers here (what a shared library, an agent or a regression suite is, design reasons) are safe. Any answer with **[CONFIRM]**, an exact count, a release-time number, or a story about a specific event is not safe yet. For those, use the SAFE MODE answers at the top of this file.

### A. Basics

**A1. What is a regression suite?**
"Tests that check that features which worked before still work after a change. You run them on every release candidate, and the important ones every night."

**A2. Declarative or scripted pipeline?**
"Declarative for the structure: stages, post, options. Small `script` blocks for logic. Declarative is easier for other teams to read."

**A3. What is a Jenkins shared library?**
"Pipeline code in its own git repo. Jenkinsfiles load it with `@Library`. Steps live in `vars/`, and helper classes in `src/`. You fix it once, and teams get the fix by bumping one version tag."

**A4. Agents, labels, executors?**
"An agent is a machine that runs steps. A label picks which machines a stage can use, like `hil-lab` or `linux`. Executors are how many jobs an agent runs at once."

**A5. What is hardware-in-the-loop?**
"Testing real firmware on a real control board, with a PC that powers it, flashes it, reads it and fakes its sensors. You get real behavior without a full water heater."

### B. Design

**B1. Walk me through the standard pipeline.**
"Prepare: check the config and fetch the build. Then a lane: bench, sim and API, or mobile. The bench lane locks benches, checks their health, flashes firmware and runs the suite in shards. Post: publish JUnit and evidence, send the Jama sync event and a Teams summary."

**B2. Why a shared library and not copy-paste templates?**
"Copies drift. Within a month, 45 jobs would be 45 versions again. With a library, a fix is made once. Teams get it by bumping one version tag, and they only set what is different."

**B3. Won't one library break everyone at once?**
"It can, so jobs pin a version tag. A new version is tested with unit tests and a sandbox job first. Teams move to it when they are ready."

**B4. Why Lockable Resources for benches?**
"One lab PC drives several benches, so an executor doesn't match a bench. A lock can cover several stages. And technicians can reserve a bench in the UI for manual work. Jobs just wait in a queue."

**B5. What happens when a bench is broken?**
"The health check fails before any test runs. So the library writes that bench's tests as skipped, with 'BLOCKED: bench failed health check'. Jama then shows BLOCKED, not 'not run'. The pipeline takes the bench out of the pool and alerts the lab. The other shards run on the healthy benches. The lab puts it back after the fix."

**B6. How do you make the overnight run shorter?**
"Shards. Tests are split by tag into groups, and each group runs in parallel on its own bench or device. More benches means a shorter run. I also split shards by past run time, not by test count, so they finish together."

**B7. How does cloud regression affect a release?**
"Each staging deploy starts our regression job. The cloud team reads the result before they promote to production. **[CONFIRM: if it was a hard gate, add:]** If it fails, the deploy job stops, and they don't promote."

**B8. How long do you keep results?**
"Thirty builds and ten builds of artifacts per job, set by the build discarder. Jama keeps the official record. Failure evidence that Jama links to is saved longer."

**B9. Timeouts and retries?**
"A timeout for each job and each stage, so a hung bench can't block the queue forever. One retry, only for setup errors. Never for a failed check."

### C. Hardware

**C1. How many benches were there?**
"About [N] benches in [M] pools: hybrid, gas and electric. **[CONFIRM]**"

Do this math once with your real numbers, because an interviewer may: ~140 firmware cases, some run on more than one model, is about 180 bench runs. At ~5 minutes each, that is ~15 bench-hours. Split across 2 benches, it is ~7.5 hours, plus flashing, checks and resets, so about 10 hours. **[CONFIRM]**

**C2. How do you flash firmware?**
"With the vendor's command-line flash tool, through the bench PC. Then the pipeline reads the version back over serial. If the version is wrong after two tries, the result is BLOCKED. **[CONFIRM: tool name.]**"

**C3. What is safe to run on a bench?**
"Benches have control boards and fake sensors, no water and no gas burner. Tests that need real heat and water stay with lab technicians."

**C4. How do you test power loss?**
"A relay cuts power, waits, and restores it. The board must come back with the same settings and reconnect to the cloud in time."

### D. Suites

**D1. How did you choose what to automate?**
"By risk. First the most-used features. Then faults that matter for safety and service, power loss and reconnect. Then every bug that had escaped to a later stage before. And high-priority Jama requirements with no automated test."

**D2. How do you stop the suite from growing forever?**
"Tags: smoke, regression and extended. Smoke runs on every merge. Regression runs nightly. Extended runs on release candidates. I also proposed a review each release to retire tests that no longer catch anything."

**D3. Do tests depend on each other?**
"No. Each test resets its own heater and gets its own device. So shards can run in any order."

**D4. What stayed manual?**
"Tests with water and heat, installation checks, and look-and-feel reviews of the app."

### E. Reliability

**E1. What if Jenkins restarts during a run?**
"Most steps resume. A shell step keeps running on the agent, and the pipeline reattaches after the restart. But a step in the middle of a network call, like an HTTP request, can fail. Then that shard is marked failed with a clear reason and re-run. Results are per shard, so we only lose that shard."

**E2. What if an agent goes offline?**
"Its stage fails with an agent error, not a test failure. The Teams summary says so, and we re-run that shard."

**E3. How do you keep the Jenkins controller healthy?**
"Heavy work runs on agents. The library avoids heavy Groovy on the controller, and old builds are cleaned up by the discarder."

### F. Security

**F1. How are secrets handled?**
"In the Jenkins credentials store, bound only inside the steps that need them, and masked in logs."

**F2. Who can change the library?**
"Only through reviewed pull requests to a protected branch. It runs as a trusted library, so we keep reviews strict."

**F3. Is the lab network open?**
"No. Benches and lab PCs are on the internal lab network. Only Jenkins agents talk to them. **[CONFIRM]**"

### G. Requirements and stakeholders

**G1. Who wanted this?**
"The QA lead and the firmware team lead. Regression took too long, and bench booking caused fights. **[CONFIRM]**"

**G2. What were the requirements?**
"Unattended overnight runs, the same results format for all teams, fair bench sharing including manual use, and results flowing to Jama."

**G3. What did teams push back on?**
"The app team wanted to keep their own job, because it had special steps. The library got a hook for custom steps, so they kept that part and still used the standard stages."

### H. Deadlines

**H1. Was there a deadline?**
"The firmware release candidate in [month]. The bench lane had to run that cycle's regression. **[CONFIRM]** So firmware moved first, and app moved last."

**H2. What did you cut?**
"A web dashboard. The Teams summary and Jama were enough. And auto-sharding by run time came in the second version."

### I. Team

**I1. Who did what?**
"I built the standard pipeline and the bench steps, and I moved the firmware and cloud jobs with their owners. The app team moved their own jobs with my guide. QA wrote most of the new tests, about 175 of 210, and I wrote about 35. Lab technicians set up the bench resources and fixed benches. The Jenkins admin reviewed plugins and the trusted library. Each team lead approved their switch."

### J. Behavioral

**J1. A conflict.**
"Lab technicians were worried that jobs would take benches they needed for manual work. I showed them the reservation feature, and we agreed that a reserved bench is never used by jobs. Their worry went away once they saw it. **[CONFIRM]**"

**J2. A mistake.**
"A library change broke every team's job one morning. I rolled back in about 10 minutes. Then I made jobs pin versions, added JenkinsPipelineUnit tests and a sandbox job. **[CONFIRM: use only if true.]**"

**J3. Earn trust.**
"The comparison week. Old and new jobs took turns on the same build, and teams saw the same results from both before they switched."

### K. Hard follow-ups on the bullet

**K1. "Did releases actually get faster?"**
"The regression phase got shorter: about 4 days to 1.5 for firmware. The release date itself depends on more than testing, so I claim the regression time, not the whole release. **[CONFIRM: if a team really moved to faster releases, say so with their words.]**"

**K2. "How much of 4 → 1.5 days is yours?"**
"The overnight bench lane, auto flashing and queuing are mine. The tests themselves were partly mine and partly QA's. The lab's manual day stayed."

**K3b. "How did you measure bench use before? Lockable Resources didn't exist yet."**
"Right. Before, I used the booking spreadsheet: booked hours divided by 24. After, I used the lock start and end times in the build logs. Booked time is not the same as used time, so 'about a third' is generous to the old way, if anything. That is why I say 'about double', not an exact number."

**K3. "Bench use going from a third to 70% sounds like a vanity number."**
"It matters because benches were the bottleneck. Same hardware, more test hours, no new benches bought."

**K4. "'Eliminating manual bottlenecks' — all of them?"**
"No. Booking, flashing and starting runs became automatic. Tests with water and heat are still manual. I would say 'removed the main manual bottlenecks'."

### P. Bar-raiser follow-ups (added after review round 1)

**P1. How many firmware releases ran on the new pipeline before you left?**
"**[CONFIRM: the real count, e.g. two.]** So the release-level number is early data. The overnight bench run itself ran many times, about 10 hours each. I'm confident in the run time. The release number needs more releases."

If the real count is zero, do not claim "4 → 1.5 days". Say: "QA's plan for the next release was about 1.5 days, down from about 4. The overnight run time is what I measured."

**P2. Benches were scarce. How did you run old and new jobs side by side for a week?**
"Not on the same night. Old and new took turns on alternate nights, on the same firmware build. Then I compared results test by test. **[CONFIRM what really happened.]**"

**P3. What were the 45 jobs, and why did they become 12, not 3?**
"Many were copies: one per model or per branch. The library takes those as settings. We kept separate jobs where the trigger differed: smoke, nightly and release candidate, per team, plus a few special ones."

**P4. You removed old jobs. Did you lose build history?**
"No. I disabled old jobs and kept them 30 days. Jama kept the official results. Each owner said OK before we removed them."

**P5. You're an intern. How did you get to change other teams' jobs?**
"I didn't change them alone. Each team lead approved their switch. I did the work in a branch. The team reviewed it, and they pressed the button."

**P6. Flashing can fail and leave a board dead. What then?**
"The flash step checks the version after. If it fails twice, that bench's tests are written as BLOCKED, the same way as a failed health check. The bench leaves the pool, and the lab gets an alert. Lab techs recover the board by hand. **[CONFIRM the real recovery.]**"

**P7. Jenkins restarts in the middle of a 10-hour bench run. What about the locks?**
"The lock plugin keeps its state across restarts. **[CONFIRM]** If the running shard fails, we re-run only that shard. Each shard reports on its own, so the other results are kept."

**P8. Your cloud regression holds the staging deploy for 1 to 2 hours. Did the cloud team accept that?**
"**[CONFIRM: gate or report.]** If it was a gate: they agreed, because it replaced about 2 days of manual checks. If it was a report: it started as a report, and a gate was the plan once it proved stable."

**P9. Nightly regression runs on staging, and cloud deploys at night. How did you avoid clashes?**
"We agreed on a no-deploy window at night. **[CONFIRM]** If a deploy still happened, tests saw broker errors and marked BLOCKED. So it didn't look like a product bug."

**P10. Shards are split by past run time. Where is that stored? What about new tests?**
"Jenkins keeps each test's duration in its report. The library reads the last run's times. New tests get an average time. That came in the second version."

**P11. What runs when a firmware developer merges?**
"Smoke on the simulator and API lanes, about 15 minutes. Bench tests wait for the nightly run. So a firmware bug can wait until morning. That was a known trade-off, because benches are scarce."

**P12. Doubling the suite doubles maintenance. Who fixes broken tests now?**
"Each test has an owner in the code. Flaky tests go to quarantine with a ticket. And the QA lead reviews the suite each release."

**P13. How many escaped bugs did you add tests for? How did you find them?**
"I took bugs found after regression in the past year, from the bug tracker. **[CONFIRM the count.]** Each became one regression test. That was the QA lead's top ask."

**P14. A library change broke every job once. Doesn't that show the design was risky?**
"Yes. That's why I added version pins. A bad change now only hits teams that choose to upgrade. And the sandbox job catches most problems first. **[Use only if the story is true.]**"

**P15. Your Jenkinsfile is 10 lines. What if a team needs something the library can't do?**
"The library has a hook for custom steps. The app team used it for their special setup. If many teams need the same hook, it moves into the library."

**P16. Who owns the library now?**
"The QA tools owner, with the Jenkins admin for reviews. I left docs, tests and a release checklist. **[CONFIRM]**"

**P17. "Setup went from a day to an hour" is your own estimate. Why believe it?**
"It's an estimate, so I say 'about'. Before, a new job meant copying and editing a freestyle job. Now it's a 10-line file. I timed my own setup for the last two suites. **[CONFIRM]**"

**P18. A trusted library runs outside the sandbox. Isn't that a security risk?**
"Yes, so only reviewed code goes in. The sandbox is Jenkins's script safety limit. Changes need a pull request and an approval on a protected branch. Secrets are only bound inside the steps that need them."

**P19. If you had one more month, what would you do?**
"Run only the tests a change can affect. Cut the 10-hour bench lane. And add a simple dashboard of run times and false alarms by lane."

### Q. Fresh-interviewer follow-ups (added after review round 2)

**Q1. Who agreed to let an intern's job hold up the cloud team's deploy?**
"The cloud team lead decided that, not me. It started as a report only. **[CONFIRM: if it later became a gate, say:]** After a few weeks of steady results, they made it a gate for staging. **[If it stayed a report, stop after 'report only'.]**"

**Q2. Locked is not the same as testing. How much of the 70% was real test time?**
"Good point. 70% is locked time from the build logs. Some of it is flashing and health checks. **[CONFIRM a real share from the logs, or don't give one.]** That's why I say 'benches now work at night', not '70% busy'."

**Q3. A flash step bricks one of the job's two hybrid benches at 1 a.m. What does the morning look like?**
"The version check fails, so that bench's tests show as BLOCKED. The bench leaves the pool, and the lab gets an alert. The job keeps going on the other bench. In the morning, the summary shows which tests didn't run. The lab recovers the board by hand. **[CONFIRM]**"

**Q4. Bench tests run only at night. A developer merges at 10 a.m. When do they learn they broke the board?**
"The next morning. That was a known trade-off, because benches were scarce. Smoke tests on the simulator ran on every merge, in about 15 minutes. For a risky change, a developer could start a bench run by hand. It waited in the same queue."

**Q5. Why not GitHub Actions or GitLab CI with self-hosted runners in the lab?**
"Jenkins was already the company tool, and the lab agents and credentials were already in it. Moving CI tools was not my call, and not a six-month job. The real problem wasn't Jenkins. It was that every job was built differently. A shared library fixed that."

**Q6. 45 jobs had owners. What about an owner who didn't want to move?**
"I asked what their job did that the library couldn't. Usually it was one special step, so I added a hook for it. I never switched a job without the owner's OK. A couple of jobs stayed outside the library at first. **[CONFIRM]**"

**Q7. Is 45 → 12 jobs a real gain, or did the complexity just move into the library?**
"Some moved into the library, yes. But now it is in one place, with tests and a version. Before, the same logic was copied 45 times. The real gain is fewer jobs that anyone can read, not the count itself."

**Q8. The lab technicians weren't your team. How did you earn their trust?**
"I asked them first what they needed. They needed benches for manual work, so I showed them reservations in Jenkins. A reserved bench is never used by jobs. And every BLOCKED alert came with a reason. They said it saved them guessing. **[CONFIRM]**"

### L. Future

**L1. What next?**
"Run only the tests affected by a change on merge. Add more benches to shorten the bench lane. Add over-the-air update tests. And add a dashboard of run times and false alarms by lane."

---

## 5. Technical notes, decisions and trade-offs

### Components

| Component | Job |
|---|---|
| `standardTestPipeline` | One declarative pipeline for every team |
| `benchHealthCheck`, `flashFirmware` | Bench readiness and firmware load |
| `runSuite` | Runs `econet-e2e` tests by tag and shard |
| `publishResults` | `junit` + `archiveArtifacts` |
| `notifyJamaSync`, `notifyTeams` | Results to Jama (file 01) and a summary |
| Lockable Resources | Bench and phone pools, reservations |
| JenkinsPipelineUnit tests + sandbox job | Safe library releases |

### Decisions and trade-offs

| Decision | Options | Chosen | Why | Cost |
|---|---|---|---|---|
| Reuse | Copy templates, shared library | Shared library | One fix, made once; teams take it by bumping a version tag | One change could break all; fixed with version pins |
| Pipeline style | Scripted, declarative | Declarative + small script blocks | Readable for all teams | Less freedom |
| Bench sharing | Spreadsheet, one agent per bench, lockable resources | Lockable resources | Queues, reservations, properties, cross-stage locks | One more plugin |
| Broken bench | Fail the job, BLOCKED + remove from pool | BLOCKED + remove | Other jobs keep going; lab knows | Lab must re-add it |
| Parallelism | Serial, shards | Shards by past run time | Shards finish together | More moving parts |
| Triggers | Release only, nightly, every merge | Smoke on merge, full nightly, RC full | Fast feedback, deep checks at night | Night-time bench and cloud load |
| Migration | Big bang, one team at a time | One at a time; old and new take turns on the same build for a week | Trust; easy rollback | Slower |
| Retries | None, any, setup-only | One retry, setup-only | Doesn't hide bugs | Some runs stay red |

### Known gaps

1. The bench lane is still about 10 hours; more benches or smarter test choice would cut it.
2. No test selection by change yet.
3. No dashboard; Teams and Jama only.
4. Some hardware tests stay manual by design.

---

## 6. Metrics with justification

From the overview's numbers model (N12–N17). **[CONFIRM each]**

| Metric | Value | How measured | How to say it |
|---|---|---|---|
| Automated regression cases | ~210 → ~420 (firmware 40 → 140, cloud 120 → 200, app 50 → 80) | Jama filter on the "automated" field | "doubled, to about 420" |
| Firmware regression phase (working days) | ~4 (0.5 booking and flashing + 2.5 attended runs + 1 manual) → ~1.5 (unattended overnight run + 0.5 review + 1 manual) | Release calendar and QA's plan | "about 4 working days to 1.5" |
| App and cross-layer regression (cloud API suite already ran nightly) | ~2 watched days → ~5 h overnight | Jenkins run times | "an overnight run" |
| Test jobs | ~45 → ~12 | Jenkins | "45 jobs became 12 on one library" |
| Bench time reserved | about a third of the day → ~70% | Before: booking spreadsheet (booked hours ÷ 24). After: lock start and end times from build logs. | "benches now work at night" |
| New suite setup | ~1 day → ~1 h | Your estimate | "about an hour" |

Math check: (4 − 1.5) / 4 = 62.5%, so say "about 60%" if you use a percent.

### Do not claim

- "Eliminated all manual testing", or the bullet's own word "eliminating". Say "removed the main manual bottlenecks".
- "Doubled the release speed", "released twice as often" or "60% faster releases", unless a team lead said it. The 60% is the regression phase only.
- That you wrote all 210 new tests. QA wrote about 175.
- That you moved all 45 jobs yourself. The app team moved their own.
- That benches are 70% busy every day. It is an average.
- That bench use before was "measured" the same way. It came from the booking spreadsheet.

---

## 7. Review log

| Round | Critic | Found | Fixed |
|---|---|---|---|
| 1 | Fact-checker | With `agent none`, a top-level `post` has no workspace, so `junit` and `archiveArtifacts` fail; `when` ran after agent allocation; the plugin has no usage history; label changes don't wake waiting jobs; restart answer was wrong for shell steps | `post` moved into the lane stage; `beforeAgent true`; bench use from build-log lock times; caveat added; E1 rewritten |
| 1 | Bar raiser | Grades 4/4/3/3/4. Release sample size; bench "before" source; pinned versions vs. "every job at once"; scope of moving 45 jobs; long sentences | Release count [CONFIRM] said in the speech; spreadsheet source; B2 reworded; app team moved their own jobs; 19 new questions (section P); shorter sentences |
| 1 | Metrics auditor | Bench "before" from a tool that did not exist yet; no breakdown of the 4 days; default 6 h timeout vs. ~5 h nightly; duplicate removal broke the 210 math | Spreadsheet source; 0.5 + 2.5 + 1 breakdown; 8 h default; duplicate sentence removed |
| 2 | Verifier | Cloud "before" state disagreed with file 02; a broken bench never showed BLOCKED in Jama; firmware file not on the lab agent; timeout counted queue time; "every job sends to Jama" | Cloud API suite already nightly, N14 = app + cross-layer; BLOCKED JUnit for a dead shard; `stash`/`unstash`; inner timeout after the lock; "nightly and RC jobs" |
| 2 | Fresh bar raiser | Grades 4/4/3/3/4. Release count for 4 → 1.5 days; cloud gate said as fact; pin story vs. the pinned August Jenkinsfile; two versions of the comparison week; "in use" vs. locked | "First releases after the switch" + zero-release fallback; "the cloud team reads the result" until confirmed; pin story explained or dropped; "took turns on the same build"; "locked"; 8 new questions (section Q); bench math |
| 3 | Final verifier | **READY.** All round-2 SERIOUS items fixed. Minor: Q3 had a job holding 3 benches when it locks 2 | Applied |

---

## 8. Things only you can answer [CONFIRM]

1. Real job counts, bench counts and pools, phones.
2. The flash tool and the lab layout (one PC for several benches, or one per bench).
3. Was cloud regression a hard gate or a report?
4. Real suite sizes before and after.
5. Real regression times before and after.
6. The real deadline.
7. Whether the "library broke everyone" story and the lab-reservation conflict happened.
8. Whether any team's release pace really changed.

---

## 9. Sources

- Jenkins Lockable Resources plugin (labels as pools, quantity, numbered variables, resource properties as environment variables, `updateLock` to change labels and notes, reservations): [lockable-resources-plugin](https://github.com/jenkinsci/lockable-resources-plugin)
- Jenkins `httpRequest` step (used by the Jama notify step): [jenkins.io](https://www.jenkins.io/doc/pipeline/steps/http_request/)
- Jenkins Remote Access API: [jenkins.io](https://www.jenkins.io/doc/book/using/remote-access-api/)

Content from these sources was rephrased for licensing compliance.
