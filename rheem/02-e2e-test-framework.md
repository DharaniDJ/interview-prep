# Interview Prep: End-to-End Test Framework for App, Cloud and Water Heater (Rheem, 2024)

Resume bullet under review:

> Built end-to-end test automation framework processing multi-source test data for mobile apps, cloud integrations, and IoT water heaters -- improving test accuracy by 70% and enabling QA teams to scale coverage without additional headcount.

Speaker: Dharani Chinta, Systems Software Engineering Intern, Rheem Manufacturing, Montgomery, AL (Jun–Dec 2024).

Read `00-overview.md` first. Names marked *(made up)* are examples. Numbers come from the numbers model (overview, section 5). Items marked **[CONFIRM]** need your real answer (section 8).

---

## SAFE MODE: say this part in the interview

Numbers match `00-overview.md` section 0.3. Rules are in section 0.
Everything below this section is background. Don't quote its numbers or stories.

### Bullet (weight: Medium-high, second story)

*Architected an Appium/REST/MQTT end-to-end framework testing the EcoNet app, cloud and water heaters in one flow, cutting false alarms by 70% and test-writing time by 75% with no new QA hires.*

Numbers to say and how to back them: `00-overview.md` section 0.3.

### Safe 60-second version

"At Rheem, our connected water heaters have three layers: the heater, the EcoNet cloud and the mobile app. But our tests checked one layer at a time. So bugs in the hand-offs were found late, by hand. And many red results were false alarms, so people stopped trusting them.

I built one framework that tests the whole chain. A test changes a setting in the app. It watches the cloud messages. And it checks what the heater did. It puts all three on one timeline, and passes only if they agree in time.

On the tests we moved to it, false alarms dropped by about 70%, from about 2.5 per 100 runs to 0.75. A new test took about 3 hours, not 1.5 days. So the same 5-person QA team wrote about 175 new tests, with no new hires."

### Safe STAR speech (about 4 minutes)

**Situation.** "Our connected heaters have three layers: the heater, the EcoNet cloud and the app. A customer uses all three at once. For example, they change the temperature in the app. The cloud passes it to the heater. Then the heater reports back.

But our tests checked one layer at a time. App tests looked at the screen. Cloud tests looked at the cloud. Firmware tests ran on lab hardware. So bugs in the hand-offs were found late, by hand.

And many red results were false alarms. They came from timing, shared test devices, or setup problems, not real bugs. QA chased a few every morning. People started to ignore red results."

**Task.** "My task was one framework for the whole chain: app, cloud, heater and back. Results had to be trustworthy. And it had to be easy, so QA could add tests without new hires. My part was the framework core, the step library and the device adapters. QA wrote most of the tests later."

**Action.** "I built it in three layers. For the app, I used Appium to drive real phones. For the cloud, I used REST calls and MQTT, the messaging protocol for live updates. My tests listened to the same messages the app and the heater use. For the heater, I wrote one device adapter, so a lab test heater could plug in.

The key idea was evidence from all three sources. One test collects what the app showed, what went through the cloud, and what the heater did. It puts them on one timeline. The test passes only if all three agree, in time.

Then I went after false alarms. Three fixes mattered most. Tests wait for real events, not fixed sleeps. Each test gets its own device and test account, reset to a known state. And a broken setup shows as BLOCKED, not FAILED, so the right person gets the alert.

To make it easy for QA, I built a step library. A new test reuses steps like 'set temperature' and 'wait for the heater to report'. I ran a short workshop and reviewed QA's first tests."

**Result.** "On the same 120 cloud tests, false alarms dropped by about 70%. That is about 2.5 per 100 runs in August, and about 0.75 in November. We tracked it from QA's triage labels, 20 nights each. QA went from chasing about 3 false alarms every morning to about 1. A new test that reused steps took about 3 hours, not 1.5 days. So the same 5-person QA team wrote about 175 new tests, with no new hires. I wrote about 35."

**Lessons.**
1. "A test is only useful if people trust it. So I tracked false alarms, not just pass rates."
2. "Separate 'the product is broken' from 'the setup is broken'. Different people fix them."
3. "Build for the people who will write the next hundred tests."

### Safe answers for the risky questions

**"What does 'test accuracy' mean?"**
"Fewer false alarms. A false alarm is a red result that isn't a real bug. That is what made people stop trusting tests."

**"70% of what? How did you measure it?"**
"False alarms on the same tests, before and after we moved them to the framework. QA already marked each red result as a real bug, a test problem or a setup problem. I compared those counts. Real bugs still showed up, so we didn't lower the number by hiding failures."

**"How many false alarms, exactly?"**
"On those 120 tests, about 2.5 per 100 runs in August and about 0.75 in November. That is about 3 a night down to 1."

**"What bugs did it catch?"**
"Its main value was trust. People acted on red results again. It was built for hand-off bugs, like the app showing a change the heater never applied. Single-layer tests can't see those."

**"Real devices or a simulator?"**
"The framework talks to devices through one adapter. So the test doesn't care which device it is. In our case, that was lab test heaters."

**"How many tests did you write?"**
"About 35, mostly the first ones, while I built the step library. QA wrote about 175."

**"How fast can QA add a test now?"**
"A test that reuses existing steps takes about 3 hours. We timed 10 of them. The 1.5 days before was QA's estimate for the same 10 with the old tools. A test that needs a new screen or device feature takes longer."

**"Would they have hired without it?"**
"I can't say they would have. What I can say is the same team added a lot more coverage."

**"Didn't retries hide bugs?"**
"They can. So there was one retry, only for setup errors, never for a failed check. And every retry is logged."

**"Why not mock the cloud and test the app alone?"**
"We still did that for the app's own tests. But mocks only show what we expect. Our risky bugs were in the hand-offs. Only a real chain shows those. So end-to-end tests covered a small set of key flows."

---

## 0. Read this first: does the bullet make sense?

**Short answer: yes, this is a real and common kind of framework.** Two phrases are vague, and an interviewer will press on them: "multi-source test data" and "test accuracy". This file gives both a clear meaning you can defend.

| Part of the bullet | Real-world check | Verdict |
|---|---|---|
| "end-to-end test automation framework" | EcoNet has three layers you can drive and watch from a test: the phone app (Appium), the cloud (REST + MQTT), and the heater (a bench or a simulator). Public client code shows the app sends commands on an MQTT "desired" topic and devices answer on a "reported" topic. A test can listen to both. | Realistic |
| "processing multi-source test data" | Vague. Define it: one test collects evidence from three sources (app screen, cloud messages, device data) and joins them on one timeline. Test inputs also come from more than one place: a model matrix, a device and account pool, and the Jama test case. | Realistic once defined (3.2) |
| "mobile apps, cloud integrations, and IoT water heaters" | EcoNet app features (temperature, hot water level, Away mode, energy reports, leak alerts) make good cross-layer tests. | Realistic |
| "improving test accuracy by 70%" | "Accuracy" has no meaning until you define it. Use: **false alarms** (red results that were not product bugs) per 100 results, measured like for like on the same tests before and after they moved to the framework: ~2.5 → ~0.75. | Needs a definition. Reword to "false alarms". |
| "enabling QA teams to scale coverage without additional headcount" | Fits if QA wrote many new tests with the framework. Model: time to automate a test ~1.5 days (QA's estimate with old tools) → ~3 h (timed); QA wrote ~175 of ~210 new cases; team stayed at 5. | Plausible; give the numbers |

These ~210 new cases are the same ones in file 03: written on this framework, run by the standard pipelines. Don't count them twice.

### Suggested bullet

*Built an end-to-end test framework (Appium, REST, MQTT) that checks the EcoNet app, cloud and connected water heaters in one test by joining evidence from all three; cut false alarms on migrated tests by 70% and the time to automate a test from ~1.5 days to ~3 hours, so QA wrote most new tests with no new hires.*

---

## 1. The 60-second version (model version: say the SAFE MODE one until you confirm)

"At Rheem, our connected water heaters have three layers: the firmware, the EcoNet cloud and the mobile app. But our tests checked one layer at a time. So bugs between layers were found late, by hand. And on our nightly cloud tests, about 2.5 of every 100 results were false alarms. QA stopped trusting red results.

I built one Java framework that tests the whole chain. A test changes the temperature in the app with Appium. It watches the cloud messages over MQTT. And it checks the heater, on a real bench or a simulated heater. It puts the evidence from all three on one timeline. It passes only if they agree in time.

On the tests we moved to it, false alarms dropped 70%. Tests wait for real events. Each test gets its own heater. Broken setups show as BLOCKED, not FAILED. And with a step library, QA could automate a test in about 3 hours instead of a day and a half."

---

## 2. Main STAR speech (model version: say the SAFE MODE one until you confirm)

### Situation (about 50 seconds)

"At Rheem, our connected water heaters have three layers. There is the firmware on the heater, the EcoNet cloud, and the EcoNet app. A customer uses all three at once. For example, they change the temperature in the app. The app sends it to the cloud. The cloud sends it to the heater. Then the heater reports back.

But our automated tests checked one layer at a time. App tests only looked at the screen. Cloud tests only checked the cloud, against a few shared simulated heaters. Firmware tests ran on a bench with no app. So bugs between the layers were only found by hand, late in the release.

And many red results were false alarms. About 2 or 3 in every 100 results were not product bugs. In the nightly cloud tests, it was mostly timing, and two tests sharing one test account or heater. QA chased about three of those every morning. Firmware tests had their own noise, like offline benches. People started to ignore red results."

### Task (about 30 seconds)

"My task was one framework for the whole chain: app to cloud to heater, and back. Its results had to be trustworthy. And it had to be easy, so QA could write new tests themselves, without new hires. The first tests had to run nightly before the Q4 release candidate. **[CONFIRM]**

My part was the framework core, the step library, the device adapters and the first tests. QA wrote most of the tests later. The cloud team owned the simulated heater, and the lab owned the benches."

### Action (about 2 minutes)

"I built it in Java with JUnit 5, in three layers.

For the app, I used Appium to drive real phones. For the cloud, I used REST calls and an MQTT client. MQTT is the messaging protocol EcoNet uses for live updates. My test listened to the same messages that the app and the heater exchange.

For the device, I wrote one interface. One version talked to a real bench. There, we read the control board over a serial link, a cable to the board. The other version talked to the cloud team's simulated heater, for fast, wide tests.

The key idea was multi-source evidence. One test collects events from three places: the app, the cloud, and the heater. It puts them on one timeline. It matches them by the heater's serial number and the value we changed. A test passes only if all three agree, within the time our requirements allow.

Then I went after the false alarms, one cause at a time. Three fixes mattered most. I replaced fixed sleeps with waits on real events. Each test gets its own heater and test account, reset to a known state. And a broken setup shows as BLOCKED, not FAILED, so the right person gets the alert. There were a few smaller fixes too, like a model matrix, a list of what each model supports.

To make it easy for QA, I built a step library. A new test is about 30 lines, and one test runs on every supported model. I ran a two-hour workshop and reviewed the first tests QA wrote."

### Result (about 1 minute)

"I compared the same 120 cloud test cases, before and after we rebuilt them on the framework. False alarms dropped by 70%, from about 2.5 to about 0.75 per 100 results. That is about one red result a night that wasn't a product bug, instead of three. Real bugs still showed up at about the same rate. **[CONFIRM]** And the new end-to-end tests ran at about the same low false-alarm rate.

The time to automate a new test went from about a day and a half to about 3 hours. By December, we had about 210 new automated cases. QA wrote about 175 of them. I wrote about 35, mostly the first ones, while I built the step library. The QA team stayed at five people.

The cross-layer tests also found bugs that one-layer tests could not see. **[CONFIRM: give one real example, like 'the app showed the new temperature, but the heater never applied it after a Wi-Fi reconnect'. Use it only if it happened.]**"

**If you have no real bug to name:** drop that last paragraph. End on trust and speed: fewer false alarms and faster test writing. Then never claim the framework found unique bugs. A bar raiser will ask "so what did it catch?", and a vague answer hurts more than leaving the claim out.

### Lessons learned (about 40 seconds)

1. "**A test is only useful if people trust it.** So I tracked false alarms as a main metric, not only the pass rate."
2. "**Separate 'the product is broken' from 'the test setup is broken'.** Different people fix them, so they need different results."
3. "**Build for the people who will write the next 200 tests.** The step library mattered more than any single test I wrote."
4. "**Simulators give you speed and range. Real hardware gives you truth.** You need both, and you should compare them often."

---

## 3. Deep-dive notes

### 3.1 Architecture

```
JUnit 5 test (e.g. WHFW_TC_1042_setpointReachesHeater, runs once per model)
   |
   v
Step library: app.setTemperature(), cloud.awaitReported(), device.assertSetpoint(), ...
   |
   +-- AppDriver    : Appium (UiAutomator2 on Android, XCUITest on iOS), page objects
   +-- CloudClient  : REST (login, account and device data) + MQTT (Eclipse Paho) subscriber
   |                  user/<account>/device/desired and user/<account>/device/reported
   +-- DeviceAdapter: BenchDevice (control board over serial via the bench PC)
   |                  SimDevice (adapter for the cloud team's simulated heater; "wh-sim" is a made-up name) [CONFIRM]
   +-- TestData     : model matrix (YAML), device and account pool, Jama key in the test name
   +-- Evidence     : one timeline of events from all sources + screenshots + logs
   +-- Verdict      : PASSED / FAILED / BLOCKED / NOT_RUN
   |
   v
JUnit XML + evidence bundle -> Jenkins (file 03) -> jama-sync-service -> Jama (file 01)
```

### 3.2 What "multi-source test data" means

Inputs (what the test needs before it starts):

| Source | Example |
|---|---|
| Model matrix (YAML in git) | Which models support which modes, the setpoint limits, which features (leak detection, energy reports, Away) |
| Device and account pool | Which bench or simulated heater, and which staging test account owns it |
| Jama test case | The expected results and timing rules, linked by the key in the test name |

Evidence (what the test collects while it runs):

| Source | What we capture | Tool |
|---|---|---|
| App | Screen values, a screenshot per key step, Appium log | Appium |
| Cloud | MQTT desired and reported messages; REST account and device data | Paho MQTT, REST client |
| Device | Control-board values and the serial log (bench), or the simulator's state | Bench PC, `wh-sim` |

The framework puts all evidence on **one timeline**. It joins events by serial number and by the new value. The app's transaction ID links the tap to its desired message. Public code does not show heaters echoing that ID, so the framework does not depend on it. It uses **the test runner's clock** for timing, because the phone, the cloud and the bench have different clocks.

Example timeline (times in seconds from the tap):

```json
{ "test": "WHFW_TC_1042_setpointReachesHeater[hybrid-50]",
  "device": "bench-hybrid-02",
  "events": [
    { "t": 0.0,  "src": "app",    "what": "tap: set 125F" },
    { "t": 0.9,  "src": "cloud",  "what": "desired @SETPOINT=125", "txn": "<id>" },
    { "t": 6.4,  "src": "cloud",  "what": "reported @SETPOINT=125" },
    { "t": 6.6,  "src": "device", "what": "board setpoint 125 (serial)" },
    { "t": 11.2, "src": "app",    "what": "screen shows 125F" } ],
  "verdict": "PASSED" }
```

### 3.3 The golden example test

```java
class SetpointE2ETest extends E2EBase {

  @ParameterizedTest(name = "WHFW_TC_1042_setpointReachesHeater[{0}]")
  @MethodSource("modelsWithSetpointControl")                  // from the model matrix
  void WHFW_TC_1042_setpointReachesHeater(Model model) {
    try (DeviceLease lease = devices.lease(model)) {           // one test per heater at a time
      lease.resetTo(Baseline.of(120, Mode.ENERGY_SAVER));       // known start state, checked on "reported"
      int target = model.clampSetpoint(125);

      app.login(lease.account()).openHeater(lease.serial()).setTemperature(target);

      cloud.awaitDesired(lease, m -> m.setpoint() == target, ofSeconds(5));
      cloud.awaitReported(lease, m -> m.setpoint() == target, ofSeconds(15));
      lease.device().assertSetpoint(target);                    // bench: read from the board
      app.awaitShownTemperature(target, ofSeconds(20));
    }
  }
}
```

The time limits (5, 15 and 20 seconds) are examples. Real limits come from the requirement linked in Jama. **[CONFIRM]**

Two small facts about the names. `{0}` prints the model, so `Model` needs a `toString()` that returns `hybrid-50`. And some build tools write the method name, not the display name, into the JUnit XML. The Jama key is in the method name, so the mapping works either way.

### 3.4 Verdict rules

| Situation | Result | Who acts |
|---|---|---|
| All checks pass in time | PASSED | — |
| The product did the wrong thing (wrong value, too slow, no report) | FAILED | QA triage → bug |
| The setup was not ready (bench offline, reset did not finish, app install failed, broker unreachable) | BLOCKED, with a reason | Lab or test owner; Teams alert |
| The model does not have the feature | NOT_RUN | — |

These map one-to-one to Jama's statuses, so file 01's service passes them straight through. JUnit itself has only passed, failed and skipped. So a BLOCKED test is written as skipped with a message that starts with `BLOCKED:` and the reason. A NOT_RUN test is skipped with any other message. The service reads that prefix.

Each step-library call also writes a step marker. For the few Jama cases that have steps, the framework saves a small `steps.json` in the evidence bundle, so the service can set each step. **[CONFIRM: only if true.]**

### 3.5 What cut false alarms (in order of impact) [CONFIRM order]

1. **Wait on events, not on time.** `awaitReported(...)` waits for the real MQTT message, up to a limit. Old tests used fixed sleeps. They were too short on slow nights and wasted time on fast ones.
2. **Known start state.** Before each test: set the baseline, wait until the heater reports it, and if it never does, BLOCKED.
3. **One heater per test.** At first (Sep), the framework leased heaters from its own small pool file. From October, the Jenkins bench pools (file 03) locked a set of heaters for the whole job, and the framework handed each parallel test one heater from that set.
4. **BLOCKED vs. FAILED.** Setup problems no longer look like product bugs, and they go to the right people.
5. **Model-aware tests.** The model matrix stops tests from checking features a model does not have.
6. **Stable app locators.** I asked the app team to add accessibility IDs to key screens, so tests stopped breaking on layout changes.
7. **One retry, only for setup errors.** Never for a failed check, so retries cannot hide a product bug.
8. **Quarantine.** A test that flips between pass and fail goes to a separate, non-gating lane until someone fixes it, with a ticket.

### 3.6 Bench and simulator

- **Bench** *(details [CONFIRM])*: a real control board and Wi-Fi module on a lab bench, wired to a bench PC. The PC can power-cycle the board with a relay, flash firmware, read values over a serial link, and switch sensor inputs to fake faults. Full water heaters stay with lab technicians for the tests that need water and heat.
- **Simulated heater** `wh-sim` *(made-up name; built and owned by the cloud team in this model. [CONFIRM who built it, or whether you had one.])*: a program that acts like a heater on the device side of the staging cloud. It applies desired changes and reports them after a set delay. It can also inject faults: drop Wi-Fi, answer late, reject a value, raise an alert. **My part:** the `SimDevice` adapter and the weekly comparison job.
- **Why both:** benches are slow and scarce, but true. The simulator is fast and can run many tests in parallel, but it is only a copy. Each week we ran the same suite on both and compared the results. A difference meant a bug in the product or in the simulator.
- **If you had no simulator:** many answers change at once. Remove the simulator from 3.1, 3.2, 3.6, 3.7, B1, E5, H2, H3 and P12, and from file 03's "Sim and API" lane. Cloud tests then ran against benches or against the staging cloud only. Run counts drop, so redo the numbers model. **[CONFIRM first.]**

### 3.7 How a QA engineer adds a test

1. Pick the Jama test case and copy its key into the test name.
2. Copy a template test (about 30 lines).
3. Use step-library calls. Add a page object only for a new screen.
4. Add any new model feature to the matrix.
5. Run it locally on the simulator, then open a pull request. At first I reviewed these. Later, QA reviewed each other.

### 3.8 How false alarms were measured

- **The label.** QA already triaged every red result in a daily sheet. In late July, during the sync-service pilot, I made its "cause" column a required pick list: **Product bug**, **Test problem** or **Environment**. QA also wrote a short free-text note on each row, as before. So August already had clean labels. **[CONFIRM]**
- **What the measured tests touched.** In August, the ~120 old cloud tests ran on staging with a few shared test accounts and the cloud team's simulated heaters, using fixed sleeps. No benches. Their false alarms came from timing, shared accounts or heaters, and staging hiccups. In November, the same test cases (same Jama keys, same expected results) ran rebuilt on the framework. The code changed on purpose: that is what was being measured.
- **Check that real bugs still show.** Product-bug results on these cases were about the same in both months, so the framework did not lower false alarms by hiding real failures. **[CONFIRM]**
- **False alarm** = any red result (FAILED or BLOCKED) not labeled Product bug. BLOCKED counts as red, so relabeling alone cannot improve the number.
- **Like for like.** The same ~120 cloud test cases, which ran every night in both months. Before: 20 nights in August, on the old tooling. After: 20 nights in November, after they moved to the framework. This avoids comparing old tests with different new tests.
- **Model numbers:** each cloud case ran once a night, on one simulated model, in both months. So ~2,400 results in each window (120 × 20). Before ~60 false alarms (2.5 per 100). After ~18 (0.75 per 100). Per night: ~3 → ~1. **[CONFIRM]**
- **Math:** 0.75 / 2.5 = 0.30, so the cut is 70%.
- **All nightly results in November** (~380 a night: about 330 cases in the nightly lanes, some run on more than one model): about 0.8 per 100. So the new tests were about as clean. **[CONFIRM]**

---

## 4. Question bank with spoken answers

> **Safe mode:** concept answers here (what Appium, MQTT or a flaky test is, design reasons) are safe. Any answer with **[CONFIRM]**, an exact count, a simulator detail, or a story about a specific event is not safe yet. For those, use the SAFE MODE answers at the top of this file.

### A. Basics

**A1. What is an end-to-end test?**
"A test that checks a full user flow through every layer, the way a customer uses it. Here: app → cloud → heater → back to the app."

**A2. E2E tests are slow and flaky. Why build more of them?**
"I agree they are expensive, so we kept the test pyramid. Most tests stay as unit and API tests. E2E tests cover the main user flows and the risky handoffs between layers, which no single-layer test can see. And I spent most of my effort making them less flaky."

**A3. What is Appium?**
"An open-source tool that drives a mobile app like a user: tap, type, read the screen. It uses UiAutomator2 on Android and XCUITest on iOS."

**A4. What is MQTT?**
"A small publish-and-subscribe messaging protocol made for IoT. Devices and apps send messages to topics, and anyone subscribed to a topic gets them. EcoNet uses it for live updates."

**A5. What are desired and reported state?**
"The app publishes what it wants, like 'setpoint 125', on a desired topic. The heater applies it and publishes what it is really doing on a reported topic. A test that checks only desired would miss a heater that never applied the change."

**A6. What is a HIL bench?**
"Hardware-in-the-loop. A real control board on a bench, connected to a PC that can power it, flash it, read it and fake its sensors. You test real firmware without a full water heater."

**A7. What is a flaky test?**
"A test that passes and fails on the same code. It makes people ignore failures, which is worse than having no test."

### B. Design

**B1. Walk me through the framework.**
"JUnit 5 tests call a step library. Under it are three adapters: Appium for the app, REST and MQTT for the cloud, and a device adapter with a bench version and a simulator version. An evidence module puts events from all three on one timeline. A verdict module decides PASSED, FAILED, BLOCKED or NOT_RUN. The output is JUnit XML plus an evidence bundle."

**B2. Why one framework for all three layers?**
"The value is in the handoffs. With one framework, one test can drive the app and check the cloud and the heater. We also share one evidence format, one report, one Jama mapping and one way to run in Jenkins."

**B3. Why Java?**
"The team's services were Java, the Appium Java client is mature, and QA already knew some Java. For the bench, I didn't rewrite the lab's tools. The adapter calls the bench PC. **[CONFIRM: if it was Python and pytest, say so and adjust.]**"

**B4. Explain 'multi-source test data'.**
"Two things. Inputs come from several places: the model matrix, the device pool and the Jama test case. And evidence comes from three sources: the app screen, the cloud messages and the device. The framework joins the evidence on one timeline, and the verdict uses all of it."

**B5. How do you join events from different sources?**
"By the heater's serial number and by the value we changed. The app puts a transaction ID on the desired message, so I can match the tap to that message. I did not count on the heater echoing it back. Order and timing come from the test runner's clock, not the device clocks."

**B6. Why not use the device timestamps?**
"The phone, the cloud and the bench clocks drift. A drift of a few seconds would turn a pass into a fail. So every event gets the time it arrived at the test runner. Device times only order events inside one source."

**B7. Where do the time limits come from?**
"From the requirements linked to the test case in Jama, like 'a setpoint change shows on the heater within N seconds'. If there was no requirement, QA and the product owner agreed on one, and we added it to Jama. **[CONFIRM]**"

**B8. Why have BLOCKED at all?**
"Because 'the bench was offline' is not a product bug. Before, it looked the same as one, and QA wasted time on it. Now it goes to the lab with the reason, and the product result stays honest."

**B9. How does it connect to Jama?**
"Each test name has the Jama key. Jenkins publishes the JUnit report, and my sync service from my other project updates the right Jama test run, with the same four statuses."

**B10. Why not Robot Framework or a paid tool?**
"**[CONFIRM: start with one true sentence about what you looked at, and why it did not fit.]** We needed MQTT and bench control in the same test, plus the team's Java skills. A thin Java framework on known libraries was the simplest fit." If you did not look, say: "I didn't compare tools enough. Next time I would."

### C. Mobile app

**C1. Real phones or emulators?**
"Both. Emulators for quick smoke runs. Real phones for nightly and release runs, because Wi-Fi, notifications and OS pop-ups behave differently on real hardware. **[CONFIRM: how many phones, and which.]**"

**C2. Android and iOS?**
"Android for all flows, and iOS for the main flows first. The rest of iOS came later. Page objects share names, with two locator sets, so a step like 'set temperature' works on both."

**C3. How did you make locators stable?**
"I asked the app team to add accessibility IDs on key elements. That stopped tests from breaking on layout or text changes. It was a small change for them and a big one for us."

**C4. Where did app builds come from?**
"The mobile team's nightly builds for test. Jenkins installed the newest one on the phones before the run. **[CONFIRM]**"

**C5. How did you handle OS pop-ups and permissions?**
"Permissions were granted at install time where the OS allowed it. A small 'dismiss known pop-ups' step ran before each test. A pop-up we didn't know made the test BLOCKED with a screenshot."

### D. Cloud

**D1. How did you test the cloud part?**
"With REST calls for login and account data, and an MQTT client that subscribed to the account's desired and reported topics. I checked that the right messages arrived, in the right order, in time. And I checked each payload against a JSON schema, to catch field changes early."

**D2. Whose credentials did the MQTT client use?**
"The test account's own token, the same way the app connects. Only staging test accounts, never real customer accounts."

**D3. What about duplicate or missed messages?**
"The subscriber removed duplicates by serial number and value. If a message never came, the wait timed out with a clear 'no reported message within N seconds', which is a product failure, unless the broker was down, which is BLOCKED."

**D4. Did you ever test in production?**
"No. Only the staging cloud and lab devices."

### E. Device

**E1. What is on a bench?**
"A control board and a Wi-Fi module, a bench PC, a relay to cut power, a serial link to read values, and switches to fake sensor faults. **[CONFIRM: the real setup.]**"

**E2. How do you check the heater really changed?**
"Two ways: the reported MQTT message, and on a bench, reading the value from the board over serial. If they disagree, that is a bug."

**E3. How do you test a fault?**
"On a bench, we switch a sensor input to a faulty value. Then we check that the board reports the fault code, the alert count goes up in the cloud, and the app shows the alert. **[CONFIRM: which faults you could fake.]**"

**E4. How do you test power loss?**
"Cut power with the relay, wait, then restore it. The heater must come back with the same setpoint and mode, reconnect to the cloud, and report within the allowed time."

**E5. How do you know the simulator behaves like the real heater?**
"Every week we ran the same suite on the simulator and on benches, and compared the results. Any difference was a bug in the simulator or in the product. Release decisions used bench results for anything firmware-specific."

### F. Data

**F1. What test data did you use?**
"A model matrix in YAML, a pool of staging test accounts and heaters, and the expected results from Jama. No customer data."

**F2. Where did the model matrix come from?**
"From the product specs and the Jama requirements. A test also compared the matrix with what the heater itself reported, such as its setpoint limits and its mode list. A mismatch meant a wrong spec or a firmware bug."

**F3. How big was the evidence?**
"Timelines are small JSON files. Screenshots and logs were the big part, so we kept screenshots for key steps and for failures. Jenkins kept artifacts for the last 10 builds of each job, about 10 days for a nightly job. Evidence for failures that Jama links to was copied to a shared folder for longer. **[CONFIRM]**"

**F4. Any sensitive data?**
"Test account emails and lab serial numbers. Tokens were masked in logs, and the evidence stayed internal."

### G. Accuracy and flakiness

**G1. What does 'test accuracy' mean in your bullet?**
"False alarms: red results that were not product bugs, per 100 results. They count whether QA or the lab handles them. On the same cloud tests, it went from about 2.5 to about 0.75 after we moved them to the framework. That is the 70%."

**G2. How did you measure it?**
"QA already triaged every red result in a sheet, with a short note. In late July, I made its cause column a required pick list: product bug, test problem or environment. Then I compared the same 120 cloud tests over 20 nights in August, on the old tools, and 20 nights in November, on the framework."

**G2b. Why only those 120 tests?**
"To compare like with like. They are the same Jama test cases, and they ran every night in both months. If I compared old tests with new, different tests, the number could change just because the mix changed. For all nightly results in November, new tests included, the rate was about the same, about 0.8 per 100."

**G3. Didn't you just relabel failures as BLOCKED?**
"No. I count BLOCKED as red in the false-alarm number. So relabeling can't improve it. The drop came from real fixes: waits, resets, one heater per test, model checks and stable locators."

**G4. Don't retries hide bugs?**
"They can, so there is one retry, only for setup errors, never for a failed check. And every retry is logged."

**G5. What false alarms were left?**
"Mostly lab Wi-Fi drops and staging deploys during the nightly run. **[CONFIRM: if true, say:]** we agreed with the cloud team on a no-deploy window at night."

**G6. How do you stop flaky tests from coming back?**
"A test that flips too often goes to quarantine, with a ticket and an owner. It leaves the gating suite until it is fixed."

### H. Scale and adoption

**H1. How did QA learn it?**
"A two-hour workshop, a template, a short guide, and my reviews on their first pull requests."

**H2. Is 3 hours to automate a test realistic?**
"For a test that reuses existing steps, yes: copy the template, use the steps, add the Jama key, try it on the simulator. A test that needs a new screen or a new bench feature takes longer. The 3 hours is the median of 10 tests that I timed. The day and a half is QA's estimate for the same 10 tests with the old tools, so it is an estimate against a timing. **[CONFIRM]**"

**H3. How did you run tests in parallel?**
"Each test gets its own heater, so tests can run side by side, up to the number of heaters the job has. At first the framework leased from its own small pool. From October, Jenkins locked a set of heaters for the job, and the framework split them across tests. App tests are limited by the number of phones."

**H4. How long does the nightly E2E run take?**
"About 5 hours for cloud and app, and the bench lane runs overnight, about 10 hours. **[CONFIRM]**"

### I. Security

**I1. How did you handle test credentials?**
"In the Jenkins credentials store, passed to the tests as environment variables, and masked in logs. Test accounts lived only in staging."

**I2. Could a test change a real customer's heater?**
"No. Tests used staging endpoints and staging accounts only, and lab heaters only."

### J. Requirements

**J1. Who asked for this?**
"The QA lead and my manager. QA wanted cross-layer coverage and fewer false alarms. Managers wanted more coverage without hiring."

**J2. What were the requirements?**
"Cover the main user flows across app, cloud and heater. Results must be trustworthy. QA must be able to add tests on their own. It must run in Jenkins and report to Jama."

**J3. What was out of scope?**
"Load testing the cloud, security testing, and the tests that need full water heaters with water and heat. Lab technicians kept doing those by hand."

### K. Deadlines

**K1. Was there a deadline?**
"The first E2E tests had to run nightly before the Q4 release candidate. **[CONFIRM]** So I built the setpoint and mode flows first, and the step library around them."

**K2. What did you cut?**
"Video recording, iOS for some flows at first, and a web report. The Jama link and the evidence bundle were enough."

### L. Team

**L1. Who did what?**
"I designed the framework and wrote the core, the adapters, the step library and about 35 tests, mostly the first ones. QA engineers wrote about 175 tests. The app team added accessibility IDs. The cloud team gave us staging test accounts and their simulated heater, and I wrote the adapter for it. The lab owned the benches. **[CONFIRM who owned the simulator and the benches.]**"

**L2. How did you get help from other teams?**
"I asked for small, clear changes and explained what they would get. The app team added IDs, and their own UI tests got more stable too."

### M. Behavioral

**M1. A mistake you made.**
"In my first version, I timed events with the device clock. Some passing tests failed because the bench clock was a few seconds off. I switched to the test runner's clock for all timing. **[CONFIRM: use only if true.]**"

**M2. A disagreement.**
"Some QA engineers wanted automatic retries on every failure to make runs green. I pushed back, because that hides real bugs. We agreed on one retry, only for setup errors, with every retry logged."

**M3. Influence without authority.**
"I needed the app team to add accessibility IDs. I showed them five tests that broke on a layout change, and how IDs would fix both our tests and theirs. They added them in the next sprint."

**M4. Dive deep.**
"When false alarms stayed high on Monday nights, I compared the timelines. They lined up with staging deploys. That is where the no-deploy window idea came from. **[CONFIRM]**"

### N. Hard follow-ups on the bullet

**N1. "70% of what?"**
"False alarms per 100 results, on the same 120 cloud test cases: about 2.5 in August on the old tools, about 0.75 in November, rebuilt on the framework. Twenty nights each."

**N2. "Did you build all of this alone?"**
"No. I built the framework core, the adapters, the step library and about 35 tests. QA wrote about 175 tests on it. The lab owned the benches, and the cloud team owned the simulated heater. **[CONFIRM]**"

**N3. "How do you know the labels were right?"**
"QA labeled as part of normal triage, and the QA lead spot-checked them. It is a human label, so I present it as a trend, not lab-precise."

**N4. "How many bugs did it find?"**
"**[CONFIRM: a real count, or say:]** I don't have an exact count. The important ones were cross-layer bugs that single-layer tests could not see, like [your example]."

**N5. "'Without additional headcount' — would they have hired?"**
"The plan was to grow coverage for new models. Without the framework, that would have needed more QA time. With it, the same five people wrote most of the new tests. **[CONFIRM: say 'would have hired' only if a manager said so.]**"

### P. Bar-raiser follow-ups (added after review round 1)

**P1. You only measured false alarms. Did the framework miss real bugs?**
"I didn't measure missed bugs directly. That is harder. But for any bug found by hand later, I asked: should a test have caught it? If yes, we added one. That became a regression test."

**P2. Of your eight fixes, which helped most? How do you know?**
"Event-based waits. Most August 'test problem' rows had notes like 'timeout' or 'sleep too short'. After the waits, those notes dropped the most. Shared accounts and heaters were second. **[CONFIRM]**"

**P3. How much of the 70% came from the framework, and how much from the pipeline work in file 03?**
"The like-for-like tests were cloud tests. In August, they ran on staging with shared test accounts and simulated heaters, and fixed sleeps. They never used benches, so bench locking didn't affect them. The standard pipeline's one-retry rule may have helped a little. So I say most of it came from the framework, not all of it."

**P4. You subscribe to MQTT and then tap the app. What if the message comes before you subscribe?**
"I subscribe first and wait until the broker confirms it. Only then does the test tap. Otherwise a fast heater could answer before we listen."

**P5. Which MQTT quality-of-service level? What about duplicates?**
"QoS is the delivery guarantee. We used QoS 1, at least once. **[CONFIRM]** So duplicates can happen. I removed them by serial number and value. For order, I used the runner's arrival time."

**P6. The runner clock includes network delay. Does that make timing checks wrong?**
"It adds a little, usually under a second. Our limits were 5 to 20 seconds, so the error is small. And it only makes tests stricter, not looser."

**P7. Staging is shared and changes often. Why trust a test that depends on it?**
"I don't trust it blindly. If the broker or login fails, the result is BLOCKED, not FAILED. Staging deploys at night caused false alarms. So we asked for a no-deploy window. **[CONFIRM]**"

**P8. Why not contract tests between app and cloud, instead of slow E2E tests?**
"Contract tests are better for message format, and we did check each message against a schema. But a contract test can't show the heater really applied the change. That was the bug class we cared about."

**P9. How long does one E2E test take? How many fit in a night?**
"**[CONFIRM: do this math before the interview.]** For example: about 2 minutes on the simulator, about 5 on a bench, mostly reset time. Phones were the real limit. With [N] phones and [M] benches, we fit about [Y] tests a night."

**P10. How do you clean up test accounts? Alerts and energy data pile up.**
"Each test resets the heater, not the whole account. Alert counts are read as before and after, not as fixed values. So old data doesn't break a test. **[CONFIRM how accounts were cleaned.]**"

**P11. QA wrote about 175 tests at about 3 hours each. That's over 500 hours. Where did it come from?**
"Mostly from planning. From October, the QA lead gave each QA engineer about one day a week for automation. That is about 40 hours a week for the team. Add about 5 hours a week saved on Jama, and the attended bench time we no longer needed. Over about 11 weeks, that is roughly 500 hours. **[CONFIRM]** Before, a test took about 12 hours, so they wrote very few."

**P12. Who built the simulator, and how did you keep it close to real firmware?**
"The cloud team built it. **[CONFIRM]** I wrote the adapter. We compared it with real benches every week, and any difference opened a ticket. Release decisions used bench results for firmware features."

**P13. "Three hours to automate" was for tests that reuse steps. Isn't that cherry-picking?**
"It is the typical case, not every case. A new screen or bench feature takes longer, maybe a day. I say 3 hours only for tests that reuse steps. Most new tests did."

**P14. Did anyone use the evidence timeline?**
"QA used it on every failure. Before, they opened three tools to see what happened. The timeline showed where the chain broke, in one file."

**P15. Did a test ever give a false pass?**
"**[CONFIRM: real story.]** For example: a test checked only the desired message. It passed even though the heater never applied the change. That's why every check now needs the reported message too."

**P16. Why Java when the lab tools were Python?**
"The services and QA's skills were Java. So I wrapped the lab tools instead of rewriting them. The bench adapter calls the bench PC. The cost is one more layer when debugging."

**P17. You asked another team for accessibility IDs. What if they had said no?**
"I had a backup: the most stable locators we had, like resource IDs. And I'd keep a list of broken tests to show the cost. Data usually wins the second time."

**P18. A test fails on one model but passes on the others. What happens?**
"It's FAILED for that model only. In Jenkins, each model is its own result. In Jama, the worst result wins, and the comment lists each model. That pattern often points to a model limit or a firmware branch."

### Q. Fresh-interviewer follow-ups (added after review round 2)

**Q1. You rewrote those 120 cloud tests. Are they really "the same tests"?**
"They are the same Jama test cases, with the same expected results. The code under them changed, and that change is the point. I wanted to know if the same checks gave fewer false alarms on the new framework. I also checked that real bugs still showed as failed. Product-bug counts were about the same in both months. **[CONFIRM]**"

**Q2. Why did you add the cause label in July, before the framework existed?**
"It came from the sync service pilot. Jama comments needed to say why a run was red. And QA wanted to stop arguing about 'test problem or real bug'. So the QA lead and I made it a pick list. Later it gave me a clean August baseline. I didn't plan that at the time. **[CONFIRM the real reason.]**"

**Q3. A framework bug makes a real product failure show as BLOCKED. How would you notice?**
"BLOCKED still counts as red, so it shows in the morning summary. Each BLOCKED needs a reason from a fixed list. I also watched the BLOCKED rate per test. A test that is BLOCKED a lot gets a person's look. And the weekly bench-versus-simulator comparison would show it."

**Q4. Why not mock the cloud and test the app alone? It's faster and steadier.**
"We did that for the app's own tests. But mocks only show what we expect the cloud to do. Our risky bugs were in the hand-offs. For example, the app shows the new value, but the heater never applies it. Only a real chain shows that. So E2E covered a small set of key flows."

**Q5. Every test runs once per model. How did you stop the night from growing with each new model?**
"Not every test needs every model. The model matrix lists which features each model has. For a shared feature, the nightly ran one model per family. All models ran only on release candidates. **[CONFIRM]**"

**Q6. You changed a shared step that 150 tests use, and it broke. What then?**
"The framework had a version, like any library, and jobs used a fixed version. I tried a change on the simulator lane first. If it broke, teams stayed on the old version while I fixed it. **[CONFIRM how the framework was versioned.]**"

**Q7. Did the app team ever block a release on your E2E result?**
"No. E2E results were a strong signal, not a hard gate. The app team made their own release call. They read our nightly summary and the evidence timeline. A gate would need months of trust first. **[CONFIRM]**"

**Q8. Tell me about a time you had to drop part of your plan.**
"I planned full iOS coverage. The phones and the time were not enough. I told the QA lead early. We picked the main flows for iOS first, and Android got all flows. I wrote the gap in the handoff doc, so nobody thought iOS was fully covered."

### O. Future

**O1. What would you add?**
"Over-the-air firmware update tests end to end, contract tests between the app and the cloud, a cloud device farm for more phones, and a dashboard of false alarms by cause."

---

## 5. Technical notes, decisions and trade-offs

### Components

| Component | Job |
|---|---|
| Step library | Plain calls like `setTemperature`, `awaitReported`, `assertSetpoint` |
| `AppDriver` + page objects | Appium on Android and iOS |
| `CloudClient` | REST + MQTT subscriber; JSON schema checks |
| `DeviceAdapter` | `BenchDevice` and `SimDevice` behind one interface |
| `DeviceLease` | One heater per test; reset and check the baseline |
| Model matrix | Expected modes, limits and features per model |
| `Evidence` | One timeline, screenshots, logs; runner clock |
| `Verdict` | PASSED, FAILED, BLOCKED, NOT_RUN |
| Reporter | JUnit XML with the Jama key + evidence bundle |

### Decisions and trade-offs

| Decision | Options | Chosen | Why | Cost |
|---|---|---|---|---|
| Scope | Separate tools per layer, one framework | One framework, three adapters | Tests the handoffs; one report and one mapping | Bigger to learn at first |
| Language | Java + JUnit 5, Python + pytest | Java **[CONFIRM]** | Team skills; Appium Java client; shared with the sync service | Bench tools wrapped, not reused directly |
| Waits | Fixed sleeps, polling, events | Waits on MQTT events and UI polling with limits | Fast when fast; patient when slow | More code than `sleep` |
| Verdict | UI only, all sources | All sources must agree | Catches false passes too | Slower; needs cloud access |
| Setup failures | FAILED, BLOCKED | BLOCKED with a reason | Honest product results; right owner | One more status to explain |
| Device | Bench only, simulator only, both | Both, compared weekly | Speed and truth | Keeping the simulator current |
| Test data | Shared accounts, leased per test | Leased per test | No collisions | Needs a pool and locks |
| Retries | None, any, setup-only | One, setup-only | Doesn't hide bugs | Some runs stay red |
| Timing | Device clocks, runner clock | Runner clock | Clocks drift | Includes some network time |
| Evidence | Video, screenshots always, key steps + failures | Key steps + failures | Enough to debug; smaller storage | Less detail on passing tests |

### Known gaps

1. The simulator can drift from real firmware between weekly comparisons.
2. Phone count limits app-test parallelism.
3. False-alarm labels are human.
4. No load or security testing.
5. Tests that need full water heaters stay manual.

---

## 6. Metrics with justification

From the overview's numbers model (N7–N11). **[CONFIRM each]**

| Metric | Value | How measured | How to say it |
|---|---|---|---|
| False alarms per 100 results, like for like | ~2.5 → ~0.75 (−70%) | Same ~120 cloud tests; 20 nights in Aug (old tools) vs. 20 in Nov (framework); required cause label from late July | "on the same tests, 70% fewer false alarms" |
| False alarms per night from those tests | ~3 → ~1 (QA and lab together) | 120 × rate | "about one a night instead of three" |
| All nightly results in Nov | ~0.8 per 100 (~380 a night) | Same labels | "the new tests were about as clean" |
| Time to automate one test that reuses steps | ~1.5 days → ~3 h | Before: QA's estimate for 10 tests with old tools. After: timed on the same 10 (median). | "from a day and a half to about 3 hours" |
| New automated cases by Dec | ~210 (QA ~175, you ~35) | Jama "automated" field, git history | "QA wrote most of them" |
| QA team size | 5 → 5 | — | "no new hires" |

Math check: 0.75 / 2.5 = 0.30 → −70%. 120 × 2.5% = 3 a night; 120 × 0.75% ≈ 1 a night. 2,400 results × 2.5% = 60; × 0.75% = 18.

### Do not claim

- "70% more accurate" without the definition.
- "Prevented N field bugs" unless you have the count.
- "Replaced manual testing". Hardware tests with water and heat stayed manual.
- "Saved a hire" unless a manager said a hire was planned.
- "70% across all tests". It was measured on the ~120 tests that existed in both months.
- "The same test code". It is the same Jama test cases, rebuilt on the framework.
- "3 hours for any test". It is for tests that reuse existing steps.
- "Measured" for the 1.5 days. That number is QA's estimate.
- "Full iOS coverage". iOS covered the main flows first.
- That you built the simulator or the benches, unless you did.

---

## 7. Review log

| Round | Critic | Found | Fixed |
|---|---|---|---|
| 1 | Fact-checker | No public proof that heaters echo the transaction ID; `{0}` display names need `toString()`, and build tools differ on which name reaches the XML | Join by serial number and value; transaction ID links only the tap to the desired message; name note added |
| 1 | Bar raiser | Grades 4/3/3/3/4. Scope too big for one intern; no real bug example; simulator is load-bearing; 70% overlaps with file 03's bench locks; QA's ~500 test-writing hours not explained | Ownership split (you ~35 tests, QA ~175; cloud team owns the simulator); fallback if no bug; "if you had no simulator" note; P3 attribution answer; P11 hours answer; 18 new questions (section P); shorter speech sentences |
| 1 | Metrics auditor | 70% compared old tests with different new tests; August labels came from a tool built later; "measured" vs. "estimated" for 1.5 days; iOS claims disagreed | Like-for-like on the same ~120 cloud tests; label started late July; estimate vs. timing said plainly; Android all flows, iOS main flows |
| 2 | Verifier | Speech blamed offline benches for cloud-test noise; QA hours still half explained; a "timing" label that the pick list doesn't have; per-model math; basis for ~380 a night | Cloud noise = timing + shared accounts; benches only for firmware; one day a week per QA engineer ≈ 500 h; free-text notes column; one run per case per night; ~330 cases basis |
| 2 | Fresh bar raiser | Grades 3/4/4/3/4. "Same tests" while rewritten; why a July label; eight fixes in one breath; no versioning or model fan-out answer | "Same Jama cases, rebuilt" + product-bug check; label reason; top three fixes in the speech; 8 new questions (section Q) |
| 3 | Final verifier | **READY.** All round-2 SERIOUS items fixed; arithmetic passes (QA hours ≈ 495 h vs. 525 h, "roughly 500"). Minor: "2.5 of every 100" not tied to the cloud tests | Applied |

---

## 8. Things only you can answer [CONFIRM]

1. Language and libraries you really used (Java/JUnit vs. Python/pytest).
2. Did you have a simulator? Who built it? If none, delete 3.6's simulator part and E5.
3. The real bench setup, and which faults you could fake.
4. Real time limits from requirements.
5. Phone count and models; where app builds came from.
6. One real cross-layer bug the framework found.
7. How false alarms were labeled and measured, and the real numbers.
8. Who wrote how many tests (model: QA ~175, you ~35).
8b. When the cause label started in the triage sheet, and whether the same ~120 cloud tests ran every night in both August and November.
9. Whether the no-deploy window or the clock mistake really happened.
10. The deadline and what you cut.

---

## 9. Sources

- Rheem EcoNet features (temperature, hot water level, Away mode, energy reports, alerts): [rheem.com/econet](https://www.rheem.com/econet/)
- EcoNet protocol as seen by an open-source client (REST login, MQTT TLS on port 1884, desired and reported topics, `@SETPOINT` limits, `@MODE` enumText, modes, `@SIGNAL` only on MQTT): [pyeconet](https://github.com/w1ll1am23/pyeconet)
- Jama test-run statuses used in the verdict mapping: [Jama REST API Cookbook](https://dev.jamasoftware.com/cookbook/)

Content from these sources was rephrased for licensing compliance.
