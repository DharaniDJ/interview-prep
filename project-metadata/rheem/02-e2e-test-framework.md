# End-to-End Test Framework for the App, the Cloud and the Water Heater (Rheem, 2024)

This file describes one project of the Rheem internship (June to December 2024): a Java framework that tests the EcoNet mobile app, the EcoNet cloud and connected water heaters in a single test. Companion files in this folder describe the Jenkins to Jama sync service and the standard regression pipelines that run these tests.

Numbers in this file come from one consistent set. "About" marks every figure that is rounded or modeled. A "result" means one test case executed once.

## 1. Summary

- Rheem's connected water heaters have three layers: the firmware on the heater, the EcoNet cloud and the EcoNet mobile app. A customer uses all three at once.
- Before this project, automated tests checked one layer at a time. Bugs in the hand-offs between layers were found late and by hand. Many red results were false alarms, so people stopped trusting red results.
- The team built one Java framework (JUnit 5) with three adapters: Appium for the app, REST plus an MQTT client for the cloud, and one device adapter that has a real-bench version and a simulated-heater version.
- One test collects evidence from the app, the cloud and the device, puts it on one timeline and passes only if all three agree within the time the requirements allow.
- A step library of reusable calls lets QA engineers write a test of about 30 lines that runs on every supported model.
- Result on the same 120 cloud test cases: false alarms fell about 70%, from about 2.5 to about 0.75 per 100 results (August on the old tools, November on the framework, 20 nights each). Time to automate a test that reuses existing steps fell from about 1.5 working days to about 3 hours. The five-person QA team wrote about 175 of about 210 new automated cases, and the team size stayed at five.

## 2. Context and problem

### 2.1 The product and its three layers

| Layer | What it is | How a test can reach it |
|---|---|---|
| Heater firmware | Software on the heater's control board and Wi-Fi module | A lab bench (real control board wired to a bench PC) or a simulated heater |
| EcoNet cloud | Staging cloud service that stores accounts and devices and relays messages | REST calls and an MQTT subscription |
| EcoNet mobile app | Android and iOS app for temperature, hot water level, Away mode, energy reports and alerts such as leaks | Appium on real phones or emulators |

Example customer flow: the customer changes the temperature in the app, the app sends the command to the cloud, the cloud sends it to the heater, and the heater reports its new state back.

### 2.2 Before

- App tests only looked at the screen.
- Cloud tests only checked the cloud, against a few shared simulated heaters and a few shared test accounts, using fixed sleeps for timing.
- Firmware tests ran on a bench with no app.
- Hand-off bugs, such as the app showing a change the heater never applied, were found by hand and late in the release.
- About 2 to 3 of every 100 nightly cloud-test results were false alarms (red results that were not product bugs). In the nightly cloud tests the causes were mostly timing, and two tests sharing one test account or heater. QA chased about three of these every morning. Firmware tests had their own noise, such as offline benches.
- Writing one automated test took about 1.5 working days with the old tools (QA's own estimate).

### 2.3 After

- One framework tests the chain app to cloud to heater and back.
- Setup problems show as BLOCKED, product problems as FAILED, so the right group gets each alert.
- False alarms on the migrated cloud tests fell about 70%.
- A test that reuses existing steps takes about 3 hours to automate.

### 2.4 Terms used in this project

| Term | Meaning used in this project |
|---|---|
| End-to-end test automation framework | Three layers can be driven and watched from one test: Appium for the app, REST and MQTT for the cloud, a bench or simulator for the heater. Public client code shows the app sends commands on an MQTT "desired" topic and devices answer on a "reported" topic. |
| Processing multi-source test data | Inputs come from several places (model matrix, device and account pool, Jama test case). Evidence comes from three sources (app screen, cloud messages, device data) and is joined on one timeline. |
| Mobile apps, cloud integrations and IoT water heaters | EcoNet features such as temperature, hot water level, Away mode, energy reports and leak alerts are tested across the layers. |
| Improving test accuracy by 70% | Accuracy is defined as false alarms per 100 results, measured on the same tests before and after: about 2.5 to about 0.75. |
| Scale coverage without additional headcount | About 175 of about 210 new cases were written by QA, and the team stayed at five. |

The same ~210 new cases are counted in the regression pipelines file. They were written on this framework and are run by the standard pipelines. They must not be counted twice.

## 3. Goals, requirements and constraints

### 3.1 Goals

- One framework for the whole chain: app, cloud, heater and back.
- Trustworthy results: a red result should mean a product problem.
- Easy for QA to extend without new hires.

### 3.2 Requirements

| Requirement | Detail |
|---|---|
| Coverage | Main user flows across app, cloud and heater |
| Trust | Separate "product broken" from "setup broken" |
| Self-service | QA can add tests on their own |
| Integration | Runs in Jenkins and reports to Jama (the requirements and test management tool) |
| Asked for by | The QA lead (cross-layer coverage, fewer false alarms) and the manager (more coverage without hiring) |

### 3.3 Constraints and deadline

- The first end-to-end tests had to run nightly before the Q4 release candidate. The setpoint and mode flows were built first, with the step library around them.
- Only the staging cloud, staging test accounts and lab devices are used. Never production, never real customer accounts.
- Phones limit app-test parallelism.
- Benches are scarce and slow. The simulator is fast but only a copy.
- Cut to meet the date: video recording, iOS coverage for some flows at first, and a web report. The Jama link and the evidence bundle were enough.

### 3.4 Out of scope

- Load testing the cloud.
- Security testing.
- Tests that need a full water heater with water and heat. Lab technicians kept doing these by hand.
- Full iOS coverage. Android covered all flows; iOS covered the main flows first and the rest came later. The gap was written in the hand-off document so nobody assumed full iOS coverage.

## 4. Users and use cases

| User | Use |
|---|---|
| QA engineers (about five) | Write and run tests; read the evidence timeline on every failure |
| QA lead | Main customer; set requirements; spot-checked triage labels |
| Manager | Wants coverage to grow without hiring |
| Firmware, cloud and app engineers | Read nightly summaries; the app team added accessibility IDs for stable locators |
| Cloud team | Provided staging test accounts and the simulated heater |
| Lab technicians | Own the benches; receive BLOCKED alerts about setup |

Typical use cases (each is a cross-layer test):

- A setpoint change made in the app reaches the heater and shows back on the screen.
- A mode change (for example Energy Saver) is applied by the heater.
- A faulty sensor input on a bench produces a fault code, the cloud alert count rises and the app shows the alert.
- Power is cut and restored. The heater returns with the same setpoint and mode, reconnects and reports in time.
- A message arrives at the cloud with the expected fields (checked against a JSON schema).
- Away mode, energy report and leak alert behavior.

## 5. Architecture

### 5.1 Components

| Component | Role | Technology |
|---|---|---|
| Test class | A parameterized test, named with the Jama test case key, run once per model that supports the feature | Java, JUnit 5 |
| Step library | Plain calls such as set temperature, wait for the reported state, assert the setpoint | Java |
| App driver and page objects | Drives the phone app like a user (tap, type, read the screen). Page objects share names across platforms with two locator sets, so one step works on Android and iOS. | Appium with UiAutomator2 (Android) and XCUITest (iOS) |
| Cloud client | REST for login and account and device data; an MQTT subscriber on the account's desired and reported topics; JSON schema checks on payloads; removal of duplicate messages | REST client, Eclipse Paho MQTT |
| Device adapter | One interface with two versions: a bench version (reads the control board over a serial link through the bench PC) and a simulator version (talks to the cloud team's simulated heater) | Java |
| Device lease | Gives one test one heater and its test account; resets the heater to a known baseline and checks it | Java |
| Model matrix | Lists which models support which modes, setpoint limits and features (leak detection, energy reports, Away) | YAML kept in git |
| Evidence module | Builds one timeline of events from all sources, plus screenshots and logs, using the test runner's clock | Java, JSON |
| Verdict module | Decides PASSED, FAILED, BLOCKED or NOT_RUN | Java |
| Reporter | Writes JUnit XML (Jama key in the test name) and an evidence bundle | JUnit XML |

### 5.2 Diagram

```
Test (one per model; Jama key in its name)
   |
   v
Step library: set temperature, wait for desired, wait for reported, assert setpoint, ...
   |
   +-- App driver     : Appium (Android: UiAutomator2, iOS: XCUITest), page objects
   +-- Cloud client   : REST (login, account and device data)
   |                    + MQTT subscriber on the desired and reported topics
   +-- Device adapter : bench version (control board over serial via the bench PC)
   |                    simulator version (the cloud team's simulated heater)
   +-- Test data      : model matrix (YAML), device and account pool, Jama key in the test name
   +-- Evidence       : one timeline from all sources + screenshots + logs
   +-- Verdict        : PASSED / FAILED / BLOCKED / NOT_RUN
   |
   v
JUnit XML + evidence bundle -> Jenkins (regression pipelines) -> sync service -> Jama
```

### 5.3 Bench and simulated heater

| Item | Description |
|---|---|
| Bench | A real control board and Wi-Fi module on a lab bench, wired to a bench PC. The PC can power-cycle the board with a relay, flash firmware, read values over a serial link and switch sensor inputs to fake faults. The lab owns the benches. Benches are slow and scarce, but they are the truth. |
| Simulated heater | A program that acts like a heater on the device side of the staging cloud. It applies desired changes and reports them after a set delay. It can inject faults: drop Wi-Fi, answer late, reject a value, raise an alert. The cloud team built and owns it. The framework's simulator adapter and the weekly comparison job belong to the framework. |
| Why both | The simulator is fast and runs many tests in parallel, but it is only a copy. The bench is true but limited. Each week the same suite ran on both and the results were compared. A difference meant a bug in the product or in the simulator. |
| Release decisions | Anything firmware-specific used bench results. |

Run counts depend on the simulator. Without it, cloud tests would run against benches or against the staging cloud only.

### 5.4 Environments

| Environment | Use |
|---|---|
| Staging cloud | All cloud and app tests, with staging test accounts only |
| Lab benches | Firmware-facing tests with real control boards |
| Real phones | Nightly and release runs (Wi-Fi, notifications and OS pop-ups behave differently on real hardware). Derived lower bounds: the app lane has about 80 cases; at an example 5 minutes each that is 80 x 5 = 400 minutes, and a 5-hour lane is 300 minutes, so at least 400 / 300 = 1.3, which means at least 2 phones at a time (one Android and one iOS). The bench lane needs at least 2 benches in the pool of the nightly firmware job (section 12) and at least 1 bench in each of the other 2 pools, so at least 4 benches. |
| Emulators | Quick smoke runs |
| Jenkins | Runs tests; installs the newest nightly test build of the app, supplied by the mobile team, on the phones before a run |
| Production | Never used |

### 5.5 Test pyramid

Most testing stays at unit and API level. End-to-end tests cover a small set of main user flows and the risky hand-offs between layers, which no single-layer test can see. The app's own tests still use mocks of the cloud. Mocks only show what the team expects the cloud to do, so they cannot find a hand-off bug such as the app showing a value the heater never applied.

## 6. Data model

### 6.1 Inputs ("multi-source test data", part 1)

| Source | Content |
|---|---|
| Model matrix (YAML in git) | Per model: supported modes, setpoint limits, features. It comes from product specs and Jama requirements. A test also compares the matrix with what the heater reports (setpoint limits, mode list). A mismatch means a wrong spec or a firmware bug. |
| Device and account pool | Which bench or simulated heater, and which staging test account owns it. At first (September) the framework leased heaters from its own small pool file. From October the Jenkins bench pools locked a set of bench heaters for the whole job, and the framework handed each parallel test one heater from that set. In the simulator lane (which takes no bench lock; see the regression pipelines file) the same lease code took its heaters from the pool file. The pool file lists simulated heaters, each with a serial number and the staging test account that owns it. A Java lease with a block that always closes hands one heater and its account to one test and gives them back when the test ends, also when it fails or is blocked. The pool size is the number of tests that run side by side (section 9.8). Giving every heater its own account is the fix for the August cause, where tests shared accounts and heaters. |
| Jama test case | Expected results and timing rules, linked to the test by the key in the test name |

No customer data is used.

The model matrix record looks like this (field names and values are examples):

```
model: hybrid-50
family: hybrid
modes: Energy Saver, Heat Pump, High Demand, Electric   (from the product spec)
setpoint lower limit: <from spec>    setpoint upper limit: <from spec>
features: leak detection yes, energy report yes, Away yes
```

Device lease record: the lease holds the heater's serial number, the staging test account that owns it and the device kind (bench or simulator). It is released when the test ends, also when the test fails or is blocked, because the test holds it in a block that always closes.

### 6.2 Evidence ("multi-source test data", part 2)

| Source | What is captured | Tool |
|---|---|---|
| App | Screen values, a screenshot per key step, the Appium log | Appium |
| Cloud | MQTT desired and reported messages; REST account and device data | Paho MQTT, REST client |
| Device | Control-board values and the serial log (bench), or the simulator's state | Bench PC, simulated heater |

### 6.3 The timeline

Events are joined by the heater's serial number and by the new value. The app puts a transaction ID on the desired message, which links the tap to that message. Public client code does not show heaters echoing that ID on the reported message, so the framework does not depend on it. All timing uses the test runner's clock (the time each event arrived at the runner), because the phone, the cloud and the bench have clocks that drift. Device times only order events inside one source.

Example timeline for one test run on a hybrid heater model (times in seconds from the tap):

```json
{ "test": "setpoint reaches heater [hybrid-50]",
  "device": "bench hybrid 02",
  "events": [
    { "t": 0.0,  "src": "app",    "what": "tap: set 125F" },
    { "t": 0.9,  "src": "cloud",  "what": "desired setpoint=125", "txn": "<id>" },
    { "t": 6.4,  "src": "cloud",  "what": "reported setpoint=125" },
    { "t": 6.6,  "src": "device", "what": "board setpoint 125 (serial)" },
    { "t": 11.2, "src": "app",    "what": "screen shows 125F" } ],
  "verdict": "PASSED" }
```

### 6.4 Other records

| Record | Content | Retention |
|---|---|---|
| JUnit XML | One entry per test, Jama key in the name; BLOCKED and NOT_RUN written as skipped (see section 9.4) | Jenkins keeps 30 builds per job |
| Evidence bundle | Timeline JSON (small), screenshots for key steps and for failures (the large part), logs | Jenkins keeps artifacts for the last 10 builds of each job, about 10 days for a nightly job. Evidence for failures that Jama links to is copied to a shared folder for longer. |
| Steps file | For the few Jama cases that have steps, a small file of step numbers and statuses so the sync service can set each step; written by step markers that each step-library call produces. Present from October. | In the evidence bundle |
| Triage sheet | QA's daily sheet of every red result, with a required cause pick list (Product bug, Test problem, Environment) and a free-text note | Kept by QA |

Sensitive data: test account emails and lab serial numbers only. Tokens are masked in logs and the evidence stays internal.

## 7. Interfaces

### 7.1 Cloud interfaces (public protocol facts, as seen by open-source clients)

- Login is a REST call that returns a user token.
- Live updates use MQTT over TLS on port 1884 (the port the open-source client uses).
- The app publishes commands to a "desired" topic for the account. Devices publish their state to a "reported" topic for the account.
- Messages carry a transaction ID (set by the client on desired messages), a device name, a serial number and fields such as setpoint (with lower and upper limits), mode (with the allowed modes listed), enabled, away, running, hot water level, alert count, Wi-Fi signal (only on MQTT), leak installed and valve status.
- Water heater modes seen in that library: Off, Energy Saver, Heat Pump, High Demand, Electric, Gas, Performance, Vacation.
- The framework's cloud client uses the test account's own token, the same way the app connects, and only staging accounts.
- Delivery guarantee: the framework's subscriber used MQTT QoS 1 (at least once), so duplicates can happen. They are removed by serial number and value. Order uses the runner's arrival time.

### 7.2 Desired and reported state

The app writes what it wants (desired). The heater applies it and publishes what it is really doing (reported). A test that checks only desired would miss a heater that never applied the change, which is why every check also needs the reported message.

### 7.3 Test to Jenkins to Jama contract

- The test name carries the Jama test case key.
- The reporter writes JUnit XML. Jenkins publishes it. The sync service reads it and updates the matching Jama test run.
- Four verdicts map one to one to Jama statuses: PASSED, FAILED, BLOCKED, NOT_RUN.
- JUnit has only passed, failed and skipped. A BLOCKED test is written as skipped with a message that starts with "BLOCKED:" and the reason. A NOT_RUN test is skipped with any other message. The sync service reads the prefix.
- Some build tools write the method name, not the display name, into the XML. The key is in the method name, so the mapping works either way. A parameterized name prints the model, so the model type needs a text form such as "hybrid-50".

## 8. Configuration, flags and environments

| Setting | Value or behavior |
|---|---|
| Time limits in tests | Examples: 5 s for the desired message, 15 s for the reported message, 20 s for the app screen. Real limits come from the requirement linked in Jama. If no requirement exists, QA and the product owner agree on one and it is added to Jama. |
| Retries | One retry, only for setup errors, never for a failed check. Every retry is logged. The test-level retry wraps the lease and the reset. The pipeline has its own setup-only retry around fetch, health check and flash (regression pipelines file). Neither wraps a failed check, so the most that one test result gets is one retry at each level. |
| Quarantine | A test that flips between pass and fail goes to a separate non-gating lane, with a ticket and an owner, until fixed |
| Framework version | The framework is versioned like a library (a published Java library with major.minor versions, pinned in each job's build file; section 9.10). Jobs use a fixed version. A change to a shared step is tried on the simulator lane first. |
| Model fan-out | Each test runs once per model that has the feature. For a shared feature, the nightly run uses one model per family. All models run only on release candidates. |
| Secrets | Held in the Jenkins credentials store, passed as environment variables, masked in logs |
| Phones | Real phones for nightly and release runs, emulators for quick smoke runs |
| Permissions and pop-ups | Permissions granted at install where the OS allows. A "dismiss known pop-ups" step runs before each test. An unknown pop-up makes the test BLOCKED with a screenshot. |
| Subscription | The subscriber subscribes first and waits for the broker to confirm. Only then does the test tap. |

## 9. End-to-end flows

### 9.1 Flow: one end-to-end test run (set the temperature)

Trigger: a nightly job, a release-candidate job, or a QA engineer running the test locally on the simulator.

| # | Component | Action | Data in | Data out and rule |
|---|---|---|---|---|
| 1 | Test class | Runs once for each model that has setpoint control. The list comes from the model matrix. | Model matrix | One test per model |
| 2 | Device lease | Leases one heater and its test account, so only one test uses that heater at a time. | Pool | Serial number, account |
| 3 | Device lease | Resets the heater to a known baseline (for example 120F, Energy Saver) and waits until the heater reports that baseline. | Baseline | If the heater never reports it, the test is BLOCKED with a reason |
| 4 | Cloud client | Subscribes to the desired and reported topics and waits for the broker to confirm. | Account | Subscription ready, so a fast heater cannot answer before the test listens |
| 5 | App driver | Logs in with the test account, opens the heater and sets the temperature to the model-clamped target (125F, limited by the model's setpoint limits). Records the tap at time zero. | Target | Tap event |
| 6 | Cloud client | Waits for the desired message with the target setpoint within 5 s. | Desired topic | Message with transaction ID |
| 7 | Cloud client | Waits for the reported message with the target setpoint within 15 s. | Reported topic | Message. This step decides FAILED if no report comes in time (unless the broker was down, which is BLOCKED). |
| 8 | Device adapter | Asserts the setpoint. On a bench it reads the value from the control board over serial. On the simulator it reads the simulator's state. | Device | Value. If it disagrees with the reported message, that is a bug. |
| 9 | App driver | Waits for the screen to show the new temperature within 20 s. | Screen | Screen value |
| 10 | Evidence module | Joins all events by serial number and new value on the runner's clock into one timeline. The transaction ID links the tap to the desired message only. | Events | Timeline JSON, screenshots, logs |
| 11 | Verdict module | Applies the verdict rules (section 9.2). | Checks | PASSED, FAILED, BLOCKED or NOT_RUN |
| 12 | Reporter | Writes JUnit XML and the evidence bundle. | Verdict | Files for Jenkins |

Failure paths:

- Reset never finishes, bench offline, app install fails or broker unreachable: BLOCKED with a reason, alert to the lab or test owner through Teams.
- A message never arrives within the limit: FAILED with "no reported message within N seconds".
- Duplicate messages: removed by serial number and value.
- A setup error on the first try: one retry, logged. A failed check is never retried.
- Baseline reset (step 3): if the heater reports a different value than the baseline when the wait ends, the reset did not finish and the test is BLOCKED. The reset takes up to about 5 - 0.2 = about 4.8 minutes on a bench (a bench test is about 5 minutes, the example timeline below is about 11 seconds, about 0.2 minutes) and up to about 2 - 0.2 = about 1.8 minutes on the simulator (a simulator test is about 2 minutes); the rest of the test time is the checks and the teardown. The wait limit sits above the observed reset time. Order: wait for the baseline; if the wait ends without it, run the setup once more (the one retry for setup errors); if that wait also ends without it, the test is BLOCKED.

Checks that decide the verdict (examples of limits: 5 s, 15 s and 20 s; the real limits come from the Jama requirement):

| # | Check | Limit (example) | Fails as |
|---|---|---|---|
| 1 | The desired message carries the target setpoint | 5 s | FAILED (no desired message) |
| 2 | The reported message carries the target setpoint | 15 s | FAILED (no report), BLOCKED if the broker was down |
| 3 | The device value (board or simulator) equals the target and agrees with the reported message | Read after the report | FAILED, a disagreement is a bug |
| 4 | The screen shows the target | 20 s | FAILED |

The waits run one after the other, so each limit counts from the moment the previous check finished (from the tap for the first check). In the example timeline the desired message arrives 0.9 s after the tap (limit 5 s), the reported message 6.4 - 0.9 = 5.5 s later (limit 15 s), and the screen 11.2 - 6.6 = 4.6 s after the board read (limit 20 s). Counted from the tap the same events are at 0.9, 6.4 and 11.2 s. Both readings are inside the limits. The test passes only if all four checks pass. If two checks disagree (for example reported correct, screen wrong), the test is FAILED and the timeline shows which hop broke.

```
Test      Lease     Cloud client   App driver    Device       Evidence/Verdict
 |  lease   |            |             |            |               |
 |--------->| reset + baseline check   |            |               |
 |          |----------->| subscribe, wait for broker confirm       |
 |------------------------------------>| tap set 125F (t=0)        |
 |          |            |<-- desired (t~1 s)       |               |
 |          |            |<-- reported (t~6 s)      |               |
 |---------------------------------------------------> read board   |
 |------------------------------------>| wait for screen (t~11 s)  |
 |------------------------------------------------------------------>| join + verdict
```

### 9.2 Flow: how the verdict is decided

| Situation | Result | Who acts |
|---|---|---|
| All checks pass in time | PASSED | Nobody |
| The product did the wrong thing: wrong value, too slow, no report | FAILED | QA triage, then a bug |
| The setup was not ready: bench offline, reset did not finish, app install failed, broker unreachable | BLOCKED, with a reason | Lab or test owner; Teams alert |
| The model does not have the feature | NOT_RUN | Nobody |

BLOCKED counts as red when false alarms are measured, so relabeling a failure as BLOCKED cannot improve the number.

Reasons for BLOCKED (a closed list: every BLOCKED carries one of these six reasons, and a new reason is added to the list before it is used):

| Reason | Source of the problem |
|---|---|
| Bench offline | Lab |
| Heater reset did not finish, so the baseline never showed on the reported message | Lab or device |
| App install failed | Phone or test build |
| Broker unreachable (for example a staging deploy during the night run) | Staging cloud |
| Unknown pop-up on the phone (with a screenshot) | App or phone |
| Bench failed its health check or firmware flash in the pipeline (see the regression pipelines file) | Lab |

The reason is stored in the skipped message that starts with "BLOCKED:" (section 7.3) and in the cause column of QA's triage sheet. Every BLOCKED result counts as red in the false-alarm number and in the morning summary, and the BLOCKED rate per test is watched.

### 9.3 Flow: a fault test on a bench

1. The bench PC switches a sensor input to a faulty value.
2. The board reports the fault code (read over serial).
3. The cloud's alert count goes up (read before and after, not as a fixed value, so old data cannot break the test).
4. The app shows the alert.
5. The verdict needs all three to agree. Which faults could be faked depends on the bench setup.

### 9.4 Flow: a power-loss test

1. The bench PC cuts power with the relay, waits, then restores power.
2. The heater must come back with the same setpoint and mode.
3. It must reconnect to the cloud and report within the allowed time.
4. Failure: a different setpoint or mode, or no report in time, gives FAILED.

### 9.5 Flow: a QA engineer adds a test

Trigger: a new Jama test case to automate.

1. Pick the Jama test case and copy its key into the test name.
2. Copy a template test (about 30 lines).
3. Use step-library calls. Add a page object only for a new screen.
4. Add any new model feature to the model matrix.
5. Run it locally on the simulator.
6. Open a pull request. At first an engineer on the framework side reviewed these. Later QA engineers reviewed each other.

Most new tests reused existing steps (the typical case), so about 3 hours is the typical time and not an upper bound for every test.

Support given: a two-hour workshop, the template, a short guide, and reviews of the first pull requests. A test that needs a new screen, a new device feature or a new bench feature takes longer, maybe a day.

### 9.6 Flow: weekly bench versus simulator comparison

1. Once a week the same suite runs on the simulator and on benches.
2. Results are compared test by test.
3. Any difference opens a ticket, because it is a bug in the product or in the simulator.
4. The simulator can still drift between weekly comparisons, which is a known gap.
5. The weekly suite is the set of cases that can run on both device kinds. Power-loss and fault tests need a bench and are not in it. A difference is any case whose verdict differs between the bench and the simulator. The weekly set is at most the 140 firmware cases that can run on both kinds, and at most the 330 nightly cases; a weekly run on a few benches uses a subset.

### 9.7 Flow: measuring false alarms (the 70%)

Trigger: the need for a trustworthy, like-for-like number.

1. QA already triaged every red result in a daily sheet. In late July, during the sync-service pilot, the "cause" column became a required pick list: Product bug, Test problem or Environment. QA kept a short free-text note on each row. The reason: the pilot's Jama comments needed to say why a run was red, and QA wanted to stop arguing "test problem or real bug". It later gave a clean August baseline, which was not planned.
2. A false alarm is any red result (FAILED or BLOCKED) not labeled Product bug.
3. The same about 120 cloud test cases, which ran every night in both months, are compared: 20 nights in August on the old tooling (shared test accounts and a few shared simulated heaters, fixed sleeps, no benches) and 20 nights in November after rebuilding the same Jama test cases on the framework. The code changed on purpose, since that is what was measured.
4. Each case ran once a night on one simulated model, so each window has about 2,400 results (120 x 20). Before: about 60 false alarms (2.5 per 100). After: about 18 (0.75 per 100). Per night: about 3 down to about 1.
5. Check that real bugs still show: product-bug results on these cases were about the same in both months.
6. Math: 0.75 / 2.5 = 0.30, so the cut is 70%.
7. Cross-check: all nightly results in November (about 380 a night: about 330 cases in the nightly lanes, some on more than one model) had about 0.8 false alarms per 100, so the new tests were about as clean.
8. Labels are human. The QA lead spot-checked a sample of the results (of about 2,400 per measurement window). The figure is a trend, not a lab-precise measurement. In a dispute between QA and the lab about Product bug, Test problem or Environment: the QA lead decides. A Product bug label needs a linked bug ticket and a free-text note.

### 9.8 Flow: the nightly end-to-end run

1. Jenkins (see the regression pipelines file) locks a set of heaters for the job.
2. The framework gives each parallel test one heater from the set.
3. Tests run side by side, up to the number of heaters the job has. App tests are limited by the number of phones.
4. Each test resets its own heater (not the whole account).
5. Results, timelines and evidence are published. The sync service sends results to Jama.
6. A morning summary shows BLOCKED and FAILED results and the cause per result.

Parallelism implied by the figures: of the about 380 nightly results, about 180 are bench runs (140 firmware cases, some on more than one model; section 12), which run in the 10-hour bench lane. That leaves about 380 - 180 = about 200 simulator and app results: about 120 cloud and schema results on the simulator (120 x 2 = 240 minutes at the example 2 minutes each) and about 80 app results (an example 5 minutes each = 400 minutes). The simulator part fits a 300-minute lane with 1 test at a time (240 / 300 = 0.8); the app part needs at least 400 / 300 = 1.3, so at least 2 phones at a time. These are lower bounds. The bench lane needs about 2 benches (180 x 5 min / 2 = 450 minutes = 7.5 hours of test time). Phones set the real limit for the app part. The smoke and staging-deploy estimates in the regression pipelines file use about 3 heaters side by side.

Heater allocation: in the bench lane, Jenkins locks a set of bench heaters for the job from October and the framework hands each test one. In the simulator lane there is no bench lock; the lease takes one simulated heater and its owning account from the pool file for each parallel test (section 6.1).

### 9.9 Flow: model fan-out

Not every test needs every model. The model matrix lists which features each model has. A test runs only on models that have the feature (others are NOT_RUN). For a shared feature, the nightly run uses one model per family so the run does not grow with every new model. All models run only on release candidates.

### 9.10 Flow: changing a shared step

Example: a shared step used by about 150 tests is changed and breaks them.

1. A change to a shared step-library call is tried on the simulator lane first.
2. If it breaks, teams stay on the old framework version while the fix is made.
3. Jobs pin a fixed framework version, so a bad change reaches only teams that choose to upgrade.
4. The framework is built with a build tool and published with a version number (major.minor) to the team's artifact repository. Each job's build file names the version it uses. A fix reaches a pinned job when the version number in that job is raised. A change to a step that keeps its behavior raises the minor number; a change that alters what a step does raises the major number.

### 9.11 Flow: handling a test that is different on one model

A test that fails on one model but passes on others is FAILED for that model only. In Jenkins each model is its own result. In Jama the worst result wins and the comment lists each model. This pattern often points to a model limit or a firmware branch.

### 9.12 Flow: cleaning up test data

Each test resets the heater, not the whole account. Alert counts are read as a before and after difference, not as fixed values, so old alerts and energy data do not break a test. The cloud team creates the staging test accounts, each account owns one heater, and accounts are reused from night to night and never deleted. Cleanup is therefore the per-test reset plus reading alerts and energy data as differences.

## 10. Reliability and error handling

The eight measures that cut false alarms, in order of impact (the order is the team's judgment; event-based waits helped most, shared accounts and heaters were second):

| # | Measure | How it works |
|---|---|---|
| 1 | Wait on events, not on time | A wait for the reported message waits for the real MQTT message, up to a limit. Old tests used fixed sleeps that were too short on slow nights and wasted time on fast ones. Most August "test problem" rows had notes such as "timeout" or "sleep too short"; those notes dropped the most. |
| 2 | Known start state | Before each test: set the baseline, wait until the heater reports it, and if it never does, the test is BLOCKED |
| 3 | One heater per test | Own pool file in September (also used for simulated heaters afterwards); Jenkins bench pools lock bench heaters from October (section 6.1). |
| 4 | BLOCKED versus FAILED | Setup problems no longer look like product bugs and go to the right people |
| 5 | Model-aware tests | The model matrix stops tests from checking features a model does not have |
| 6 | Stable app locators | The app team added accessibility IDs on key screens. Tests stopped breaking on layout or text changes. The change was small for the app team, and their own UI tests became more stable too. |
| 7 | One retry, only for setup errors | Never for a failed check, so retries cannot hide a product bug. Every retry is logged. |
| 8 | Quarantine | A flipping test goes to a separate non-gating lane with a ticket and an owner |

Other points:

- Duplicates: the subscriber removes duplicate messages by serial number and value.
- Missing message: the wait times out with a clear "no reported message within N seconds". That is FAILED, unless the broker was down, which is BLOCKED.
- Ordering and time: the runner's clock is used. Network delay adds a little (usually under a second) against limits of 5 to 20 seconds. It only makes the tests stricter, not looser.
- Subscribe before tapping, so no message is missed.
- Leftover false alarms: mostly lab Wi-Fi drops and staging deploys during the nightly run. The team asked the cloud team for a no-deploy window at night. If a deploy still happened, tests saw broker errors and marked BLOCKED, so it did not look like a product bug.
- If the framework itself had a bug that turned a real failure into BLOCKED: BLOCKED still counts as red in the morning summary; each BLOCKED needs one of the six reasons in section 9.2; the BLOCKED rate per test is watched (a test that is BLOCKED often gets a person's look); and the weekly bench versus simulator comparison would show it.
- Misses: the framework did not measure missed bugs directly. For any bug found by hand later, the team asked whether a test should have caught it, and if yes, added one as a regression test.
- False passes: a test that checked only the desired message could pass even when the heater never applied the change. Every check now needs the reported message too.

## 11. Security and access control

- Tests use staging endpoints, staging test accounts and lab heaters only. They cannot change a real customer's heater and never run in production.
- Credentials sit in the Jenkins credentials store, are passed as environment variables and are masked in logs.
- The MQTT client uses the test account's own token, the same way the app connects.
- Sensitive data in evidence is limited to test account emails and lab serial numbers. Evidence stays internal.
- No customer data in test data.

## 12. Performance, scale and cost

| Topic | Fact |
|---|---|
| Nightly duration | About 5 hours for the cloud and app lanes, and the bench lane runs overnight, about 10 hours |
| One test | An example: about 2 minutes on the simulator and about 5 minutes on a bench (mostly the per-test reset, about 4.8 minutes; section 9.1). The bench overhead of flashing and health checks comes on top (regression pipelines file section 12: about 2.5 hours of a 10-hour night, 25%). Phones were the real limit; tests per night depend on the number of phones and benches. |
| Nightly volume | About 380 results a night in November (about 330 cases in the nightly lanes, some run on more than one model). The total of automated cases after the project is about 420 (regression pipelines file). Reconciliation (assuming all 140 firmware cases are in the nightly regression tag): 380 results - 330 cases = 50 extra model runs. Firmware gives 40 of them (140 cases become about 180 bench runs, ratio about 1.29), the other about 10 are cloud and app cases run on a second model. So the 380 includes the about 180 bench runs. 420 - 330 = 90 cases carry the extended tag and run only on release candidates. Of the about 280 cloud and app cases (200 + 80), 330 - 140 = about 190 are nightly and about 90 are extended-only. Smoke is a small subset of regression: 15 minutes at about 2 minutes a test on about 3 heaters side by side is 15 x 3 / 2 = about 22, so about 22 cases at most (an upper bound, because the 15 minutes also holds setup). |
| Parallelism | One heater per test lets tests run side by side up to the number of heaters in the job. App tests are limited by the number of phones. At first the framework leased from its own small pool, from October from the Jenkins lock. |
| Evidence size | Timelines are small JSON files. Screenshots and logs are the large part, so screenshots are kept for key steps and failures only. |
| Cost | No new hires. The team's time: about one day a week per QA engineer for automation, from October |
| Model growth | Fan-out controlled by one model per family nightly (section 9.9) |

## 13. Testing and quality

- Test pyramid kept: unit and API tests stay the base; end-to-end covers main flows and hand-offs.
- Each message payload is checked against a JSON schema to catch field changes early. Contract tests are better for message format, but a contract test cannot show that the heater applied the change, which is the bug class this framework targets.
- Weekly bench versus simulator comparison (section 9.6).
- Quarantine lane for flipping tests (section 10).
- Framework versioning and trying changes on the simulator lane first (section 9.10).
- Release gating: end-to-end results are a strong signal, not a hard gate. The app team makes its own release call, reading the nightly summary and the evidence timeline. A gate would need months of trust first.
- Labels used for metrics are checked by a human spot check (QA lead).
- Test code review: pull requests, first reviewed by an engineer on the framework side, later peer review among QA.

## 14. Build, CI/CD, deployment and rollout

- The framework builds and runs through Jenkins pipelines (see the regression pipelines file). JUnit XML plus evidence goes to Jenkins, then through the sync service to Jama.
- Jenkins installs the newest nightly app build for test on the phones before each run.
- Rollout order: framework core, step library and device adapters; the setpoint and mode flows first; then the QA workshop; then the nightly cloud tests moved onto the framework (September and October); the bench pools from October.
- QA onboarding: a two-hour workshop, a template, a short guide, reviews of first pull requests. The first QA reviews were done by an engineer on the framework side.
- Android was covered for all flows; iOS for the main flows first. A hand-off document lists the gap.
- If a team asked for a stable locator and the app team had refused, the backup was the most stable locators available (such as resource IDs) plus a list of broken tests to show the cost.

## 15. Monitoring, alarms and operations

- Morning summary (Teams) and Jenkins results with the cause per red result.
- Teams alerts for BLOCKED results go to the lab or the test owner.
- BLOCKED rate per test is watched.
- The evidence timeline is used on every failure. Before it, QA opened three tools (app, cloud, device) to find where a chain broke. Now one file shows it.
- Weekly bench versus simulator comparison output.
- False alarms by cause is the main trend metric (a dashboard was future work).
- Operations notes: lab Wi-Fi drops and staging deploys are the main remaining noise sources.

## 16. Incidents, bugs and fixes

| Date | What broke | Cause | Fix | Result |
|---|---|---|---|---|
| September (first version) | Some passing tests failed | Events were timed with the device clock; the bench clock was a few seconds off | All timing moved to the test runner's clock | Passing tests stopped failing on clock drift |
| September to November (Monday nights) | False alarms stayed high on Monday nights | Timelines lined up with staging deploys | A no-deploy window agreed with the cloud team; broker errors map to BLOCKED | Fewer night-time false alarms |
| Autumn 2024 | A test passed although the heater never applied the change | The test checked only the desired message | Every check also needs the reported message | No false pass of that kind |
| August (old tools) | About 2.5 false alarms per 100 results in the nightly cloud tests | Fixed sleeps, shared test accounts and heaters, staging hiccups | The measures in section 10 | About 0.75 per 100 in November |
| Autumn 2024 (the sprint after the request for accessibility IDs) | Tests broke on app layout changes | Unstable locators | Accessibility IDs from the app team | Fewer layout-caused breaks |
| Autumn 2024 | Flaky tests | Flipping results | Quarantine lane with a ticket | Gating suite stays trustworthy |

The framework's main value was trust: people acted on red results again. It was built for hand-off bugs. A typical cross-layer bug is an app showing a change the heater never applied after a Wi-Fi reconnect.

## 17. Metrics and results

| Number | Meaning | How measured | Period |
|---|---|---|---|
| False alarms per 100 results about 2.5 to about 0.75 (-70%) | Red results (FAILED or BLOCKED) not labeled Product bug, on the same about 120 cloud test cases, once each per night, on one simulated model | Required cause label plus a free-text note in QA's triage sheet (from late July); about 2,400 results in each window; about 60 versus about 18 false alarms | 20 nights in August (old tools) versus 20 nights in November (framework) |
| False alarms per night about 3 to about 1 | The same measure per night, QA and lab together | 120 x rate | Same |
| All nightly results about 0.8 per 100 | Same label over all November nightly results, about 380 a night | Same labels | November |
| Time to automate one test that reuses steps, about 1.5 days (about 12 h) to about 3 h (-75%) | Working time to write one automated test. Math: 1.5 days x 8 hours = 12 hours (the 12-hour figure implies an 8-hour working day); (12 - 3) / 12 = 75%. | Before: QA's estimate for ten tests with the old tools. After: timed on the same ten tests, median. An estimate against a timing. | Autumn 2024 |
| New automated cases about 210 | Cases added by December; about 175 of them written by QA (needed for the hours math below) | Jama "automated" field and git history | By December |
| QA team size 5 to 5 | No new hires | Headcount | Whole period |
| QA test-writing hours about 500 | About 175 tests at about 3 hours is about 525 hours | About one day a week per engineer (about 40 hours a week for five) over about 11 weeks is about 440 hours; adding about 5 hours a week saved on Jama is about 495 hours, roughly 500. The 495 is the whole sum; the attended bench time that automation freed (2.5 days per firmware release, regression pipelines file) is a separate saving on the bench side and is not in the 495 | October to December |

What the time saving buys: at the old speed of about 12 hours a test, 175 tests would take 175 x 12 = 2,100 hours, against about 525 hours at about 3 hours each (about 1,575 hours saved). At 12 hours a test, the about 495 available hours would give only 495 / 12 = about 41 tests. This is why few tests were written before.

Scope of the figures: the 70% is a cut in false alarms, not a gain in accuracy of any other kind. No count of field bugs prevented is recorded. Manual testing was not replaced (water-and-heat tests stayed manual). The 70% covers only the about 120 tests that existed in both months. The Jama test cases were the same in both months; the code was rebuilt. The 3 hours applies to tests that reuse existing steps. The 1.5 days is an estimate, not a measurement. iOS did not have full coverage. The cloud team and the lab built the simulator and the benches.

Headcount: the plan was to grow coverage for new models. Without the framework that would have needed more QA time. With it, the same five people wrote most of the new tests.

Tests per night: how many tests fit in one night depends on the number of phones and benches. Derived lower bounds are at least 2 phones and at least 4 benches (sections 5.4 and 12).

What drove the 70%: the like-for-like tests were cloud tests. In August they ran on staging with shared test accounts and simulated heaters, and fixed sleeps. They never used benches, so bench locking did not affect them. The standard pipeline's one-retry rule may have helped a little. Most of the improvement came from the framework, not all of it.

## 18. Decisions and trade-offs

| Decision | Options | Chosen | Why | Trade-off |
|---|---|---|---|---|
| Scope | Separate tools per layer; one framework | One framework with three adapters | Tests the hand-offs; one evidence format, one report, one Jama mapping, one way to run in Jenkins | Bigger to learn at first |
| Language | Java with JUnit 5; Python with pytest | Java | The team's services were Java, the Appium Java client is mature, QA already knew some Java, and the framework shares code habits with the sync service | Lab tools (often Python) are wrapped, not reused directly; one more layer when debugging |
| Existing tools | Robot Framework or a paid tool; a thin Java framework on known libraries | Thin Java framework | Needed MQTT and bench control in the same test, plus the team's Java skills. | Less comparison done up front; more comparison is a lesson for next time |
| Waits | Fixed sleeps; polling; events | Waits on MQTT events and UI polling with limits | Fast when fast, patient when slow | More code than a sleep |
| Verdict | UI only; all sources | All sources must agree | Catches false passes too | Slower; needs cloud access |
| Setup failures | FAILED; BLOCKED | BLOCKED with a reason | Honest product results; right owner | One more status to explain |
| Device | Bench only; simulator only; both | Both, compared weekly | Speed and truth | Keeping the simulator current |
| Test data | Shared accounts; leased per test | Leased per test | No collisions | Needs a pool and locks |
| Retries | None; any; setup-only | One retry, setup-only, logged | Does not hide bugs. Some QA engineers wanted retries on every failure to make runs green; the team agreed on setup-only. | Some runs stay red |
| Timing | Device clocks; runner clock | Runner clock | Clocks drift | Includes some network time |
| Evidence | Video; screenshots always; key steps and failures | Key steps and failures | Enough to debug; smaller storage | Less detail on passing tests |
| Join key | Transaction ID on all messages; serial number and value | Serial number and value, with the transaction ID only linking the tap to the desired message | No public proof that heaters echo the transaction ID | Needs the value to change |
| Test layering | Mock the cloud and test the app alone; real chain | Real chain for a small set of key flows; mocks for app-only tests | Risky bugs are in the hand-offs | Slower and costlier tests |
| Message format checks | Contract tests; end-to-end only | JSON schema checks inside end-to-end tests | Catches field changes early; contract tests cannot show the heater applied the change | No separate contract-test suite |
| Release gate | Hard gate on end-to-end results; strong signal | Strong signal | The app team keeps its own release call; a gate needs months of trust | Not automatic |
| iOS | Full coverage; main flows first | Main flows first, Android all flows | Phones and time were not enough; the QA lead was told early | Gap documented |
| Locators | Layout-based; accessibility IDs | Accessibility IDs | Stable. The ask was framed as a small change that helps the app team's own tests too, backed by five tests that broke on a layout change; the IDs arrived in the next sprint. | Needs another team's change |

## 19. Known limits and future work

Known limits:

1. The simulator can drift from real firmware between weekly comparisons.
2. The number of phones limits app-test parallelism.
3. False-alarm labels are human labels.
4. No load testing or security testing.
5. Tests that need a full water heater with water and heat stay manual.
6. Android has all flows; iOS has the main flows.
7. Latency measured on the runner's clock includes a little network time.
8. End-to-end tests are expensive, so they cover only main flows and hand-offs.

Future work:

- Over-the-air firmware update tests end to end.
- Contract tests between the app and the cloud.
- A cloud device farm for more phones.
- A dashboard of false alarms by cause.

## 20. Timeline

| Date | Milestone |
|---|---|
| June 2024 | Onboarding and shadowing QA (the sync-service work) |
| Late July | The cause column in QA's triage sheet became a required pick list |
| August | Baseline window: 20 nights of the old cloud tests (about 2.5 false alarms per 100 results) |
| September | Framework core, app, cloud and device adapters, evidence timeline, a small device pool of its own, the QA workshop. The nightly cloud tests moved onto the framework. |
| October | Jenkins bench pools lock heaters per job; the steps file for Jama cases with steps; QA gets about one day a week for automation |
| November | After window: 20 nights on the framework (about 0.75 per 100) |
| Before the Q4 release candidate | Deadline for the first nightly end-to-end tests |
| December | About 210 new automated cases (about 175 by QA) |

## 21. Lessons learned

1. A test is only useful if people trust it, so false alarms were tracked as a main metric, not only the pass rate.
2. Separate "the product is broken" from "the test setup is broken". Different people fix them, so they need different results.
3. Build for the people who will write the next 200 tests. The step library mattered more than any single test.
4. Simulators give speed and range; real hardware gives truth. Use both and compare them often.
5. Keep each ask to another team small, and show what they get back (the accessibility IDs helped the app team's own tests).
6. Retrying every failure hides real bugs. One retry for setup errors, with every retry logged, keeps results honest.
7. The 1.5 days is an estimate; the 3 hours is a timing.

## 22. Where sources give different figures

| Topic | Figure used above | Other figure in the sources |
|---|---|---|
| False alarms in the "before" state | About 2.5 per 100 results (measured window of 20 nights) | Another description of the same period gives about 2 to 3 in every 100 |
| False alarms per night | About 3 down to about 1 (120 x rate) | Other wording gives about 3 a morning and about one a night for the same tests |
| QA test-writing effort | About 500 hours (about 495 from 440 hours plus about 55 hours of Jama time saved) | 175 tests at about 3 hours each is about 525 hours |
| Time to automate | About 3 hours (timed), about 1.5 days (estimate), a 75% cut | A "day and a half" and "about 12 hours" describe the same before figure |
| Artifact retention | Last 10 builds per job, about 10 days for a nightly job | Evidence linked from Jama is kept longer |
| Tests per night | About 380 results a night in November (about 330 cases in the nightly lanes) | About 120 cloud cases (the like-for-like set) and about 420 total automated cases after the project |
| Test run time | About 5 hours (cloud and app) and about 10 hours (bench lane) | A single end-to-end test is estimated at about 2 minutes on the simulator and about 5 minutes on a bench |
| Cases run nightly versus all automated cases | About 330 cases in the nightly lanes; about 380 results a night | About 420 automated cases in total after the project; the split by trigger is derived in section 12 |
| Device kind behind the heater adapter | Cloud-team simulated heater plus lab benches (full description) | A shorter description of the same work gives lab test heaters only |
| False alarms chased each morning | About 3 a morning (120 x 2.5%) | A shorter description says "a few" every morning |

## Glossary

| Term | Meaning |
|---|---|
| End-to-end test | A test of a full user flow through every layer, the way a customer uses it |
| EcoNet | Rheem's connected-home platform: the mobile app, the cloud and connected heaters |
| Appium | Open-source tool that drives a mobile app like a user (tap, type, read the screen). It uses UiAutomator2 on Android and XCUITest on iOS. |
| MQTT | A small publish-and-subscribe messaging protocol for IoT. Devices and apps send messages to topics; whoever subscribes receives them. |
| QoS 1 | MQTT delivery guarantee of at least once, so duplicates are possible |
| Desired and reported state | The app writes what it wants (desired). The heater applies it and publishes what it is really doing (reported). |
| HIL bench | Hardware-in-the-loop: a real control board on a bench with a PC that can power it, flash it, read it and fake its sensors |
| Serial link | A cable to the control board used to read values |
| Simulated heater | A program that acts like a heater on the device side of the staging cloud |
| Flaky test | A test that passes and fails on the same code |
| False alarm | A red result (FAILED or BLOCKED) that is not a product bug |
| BLOCKED | The setup was not ready; not a product failure |
| NOT_RUN | The model does not have the feature |
| Model matrix | A YAML list of what each heater model supports |
| Step library | Reusable test calls such as set temperature and wait for the reported state |
| Page object | A class that wraps one app screen for tests |
| Evidence timeline | One list of events from app, cloud and device on the runner's clock |
| Quarantine lane | A separate non-gating lane for flipping tests |
| Jama | Requirements and test management tool; test cases, test cycles and test runs |
| Jenkins | CI/CD server |
| JUnit | Java test framework; also its XML result format |
| Jenkins pipeline | Build and test steps written as code |
| Test pyramid | Many unit and API tests, fewer end-to-end tests |
| Accessibility ID | A stable identifier on an app element that tests use as a locator |

### Public references

| Title | Public link |
|---|---|
| Rheem EcoNet features | https://www.rheem.com/econet/ |
| Open-source EcoNet client (REST, MQTT topics, fields, modes) | https://github.com/w1ll1am23/pyeconet |
| Jama REST API Cookbook (test run statuses) | https://dev.jamasoftware.com/cookbook/ |
| Appium documentation | https://appium.io/docs/en/latest/ |
| MQTT specification | https://mqtt.org/ |
| Eclipse Paho | https://eclipse.dev/paho/ |
