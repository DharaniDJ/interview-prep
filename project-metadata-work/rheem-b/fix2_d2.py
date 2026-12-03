import sys
P = "/Users/nvchinta/.kiro/crew/workspace/interview-prep/project-metadata/rheem/02-e2e-test-framework.md"
s = open(P).read()
n = 0
def rep(old, new):
    global s, n
    c = s.count(old)
    if c != 1:
        print("FAIL(%d): %s" % (c, old[:80])); sys.exit(1)
    s = s.replace(old, new); n += 1

# R2-05 allocation (6.1)
rep("How simulated heaters and test accounts were handed out per test in the simulator lane is not recorded (the pipeline's simulator lane takes no bench lock; see the regression pipelines file).",
"In the simulator lane (which takes no bench lock; see the regression pipelines file) the same lease code took its heaters from the pool file. The pool file lists simulated heaters, each with a serial number and the staging test account that owns it. A Java lease with a block that always closes hands one heater and its account to one test and gives them back when the test ends, also when it fails or is blocked. The pool size is the number of tests that run side by side (section 9.8). Giving every heater its own account is the fix for the August cause, where tests shared accounts and heaters. This is the working design that fits the facts above.")

# R2-09 + R2-07 failure path and check note (9.1)
rep("The wait limit is not recorded. A reset that never finishes is a setup error, so the one retry may run it again; a second failure gives BLOCKED.",
"The reset takes most of a test's time: about 5 - 0.2 = about 4.8 minutes on a bench (a bench test is about 5 minutes, the example timeline below is about 11 seconds, about 0.2 minutes) and about 2 - 0.2 = about 1.8 minutes on the simulator (a simulator test is about 2 minutes). The wait limit sits above these times; its exact value is not recorded. Order: wait for the baseline; if the wait ends without it, run the setup once more (the one retry for setup errors); if that wait also ends without it, the test is BLOCKED.")
rep("The example timeline measures every event in seconds from the tap, so the limits count from the tap. Whether each limit counts from the tap or from the previous event is not recorded. The test passes only if all four checks pass.",
"The waits run one after the other, so each limit counts from the moment the previous check finished (from the tap for the first check). In the example timeline the desired message arrives 0.9 s after the tap (limit 5 s), the reported message 6.4 - 0.9 = 5.5 s later (limit 15 s), and the screen 11.2 - 6.6 = 4.6 s after the board read (limit 20 s). Counted from the tap the same events are at 0.9, 6.4 and 11.2 s. Both readings are inside the limits. The test passes only if all four checks pass.")

# R2-10 (9.2)
rep("Reasons the sources record for BLOCKED (each BLOCKED needs a reason; a complete fixed list is not recorded):",
"Reasons for BLOCKED (a closed list: every BLOCKED carries one of these six reasons, and a new reason is added to the list before it is used):")

# R2-18/19/22 reliability bullet
rep("each BLOCKED needs a reason from a fixed list;",
"each BLOCKED needs one of the six reasons in section 9.2;")

# R2-11 (9.7 item 8)
rep("How many rows were spot-checked and how a dispute between QA and the lab about Product bug, Test problem or Environment was settled are not recorded in any source.",
"Working rule for a dispute between QA and the lab about Product bug, Test problem or Environment: the QA lead decides. A Product bug label needs a linked bug ticket and a free-text note. How many rows the QA lead spot-checked is not recorded in any source.")

# R2-08 (9.8)
rep("Parallelism implied by the figures: if all about 380 nightly results ran in the 5-hour lanes at the example 2 minutes each, that is about 760 minutes of serial time (about 12.7 hours); fitting it into 5 hours (300 minutes) needs at least about 3 tests running side by side (760 / 300 = 2.5). The actual number of parallel heaters is not recorded.",
"Parallelism implied by the figures: of the about 380 nightly results, about 180 are bench runs (140 firmware cases, some on more than one model; section 12), which run in the 10-hour bench lane. That leaves about 380 - 180 = about 200 simulator and app results. At the example 2 minutes each that is about 400 minutes of serial time; fitting it into the 5-hour lanes (300 minutes) needs at least 2 tests side by side (400 / 300 = 1.3). The bench lane needs about 2 benches (180 x 5 min / 2 = 450 minutes = 7.5 hours of test time). Phones set the real limit for the app part. The actual number of parallel heaters is not recorded; the smoke and staging-deploy estimates in the regression pipelines file use about 3.")
rep("In the simulator lane, the lane takes no bench lock; how each parallel test gets its own simulated heater and test account is not recorded.",
"In the simulator lane there is no bench lock; the lease takes one simulated heater and its owning account from the pool file for each parallel test (section 6.1).")

# R2-18 versioning (9.10)
rep("3. Jobs pin a fixed framework version, so a bad change reaches only teams that choose to upgrade.",
"3. Jobs pin a fixed framework version, so a bad change reaches only teams that choose to upgrade.\n4. Working design (the usual way for a Java library): the framework is built with a build tool and published with a version number (major.minor) to the team's artifact repository. Each job's build file names the version it uses. A fix reaches a pinned job when the version number in that job is raised. A change to a step that keeps its behavior raises the minor number; a change that alters what a step does raises the major number.")

# R2-19 (9.12)
rep("Each test resets the heater, not the whole account. Alert counts are read as a before and after difference, not as fixed values, so old alerts and energy data do not break a test.",
"Each test resets the heater, not the whole account. Alert counts are read as a before and after difference, not as fixed values, so old alerts and energy data do not break a test. Working design: the cloud team creates the staging test accounts, each account owns one heater, and accounts are reused from night to night and never deleted. Cleanup is therefore the per-test reset plus reading alerts and energy data as differences.")

# R2-24 (9.6)
rep("4. The simulator can still drift between weekly comparisons, which is a known gap.",
"4. The simulator can still drift between weekly comparisons, which is a known gap.\n5. Working design: the weekly suite is the set of cases that can run on both device kinds. Power-loss and fault tests need a bench and are not in it. A difference is any case whose verdict differs between the bench and the simulator. The number of cases in the weekly set is not recorded.")

# R2-22 retries row (8)
rep("| Retries | One retry, only for setup errors, never for a failed check. Every retry is logged. |",
"| Retries | One retry, only for setup errors, never for a failed check. Every retry is logged. The test-level retry wraps the lease and the reset. The pipeline has its own setup-only retry around fetch, health check and flash (regression pipelines file). Neither wraps a failed check, so the most that one test result gets is one retry at each level. Working design. |")
rep("| Framework version | The framework is versioned like a library. Jobs use a fixed version. A change to a shared step is tried on the simulator lane first. |",
"| Framework version | The framework is versioned like a library (a published Java library with major.minor versions, pinned in each job's build file; section 9.10). Jobs use a fixed version. A change to a shared step is tried on the simulator lane first. |")

# 10 measure 3
rep("| 3 | One heater per test | Own pool file in September; Jenkins bench pools lock bench heaters from October. How simulated heaters were allocated per test is not recorded. |",
"| 3 | One heater per test | Own pool file in September (also used for simulated heaters afterwards); Jenkins bench pools lock bench heaters from October (section 6.1). |")

# violations: authors
rep("6. Open a pull request. At first the framework's authors reviewed these. Later QA engineers reviewed each other.",
"6. Open a pull request. At first an engineer on the framework side reviewed these. Later QA engineers reviewed each other.")
rep("- Test code review: pull requests, first by the framework's authors, later peer review among QA.",
"- Test code review: pull requests, first reviewed by an engineer on the framework side, later peer review among QA.")
rep("The first QA reviews were done by the framework's authors.",
"The first QA reviews were done by an engineer on the framework side.")
rep("QA about 175, framework authors about 35 (mostly the first ones, written while building the step library)",
"about 175 of them written by QA (needed for the hours math below)")

# 12 volume + reset
rep("An example: about 2 minutes on the simulator and about 5 minutes on a bench (mostly reset time).",
"An example: about 2 minutes on the simulator and about 5 minutes on a bench (mostly the per-test reset, about 4.8 minutes; section 9.1). The bench overhead of flashing and health checks comes on top (regression pipelines file section 12: about 2.5 hours of a 10-hour night, 25%).")
rep("Cases per lane per trigger (smoke, regression, extended) are not recorded, so the 330 and the 380 cannot be rebuilt from a per-lane count. Cases tagged extended run only on release candidates; the difference between 420 and 330 is not itemised in any source, and whether the 380 includes bench runs is not recorded.",
"Reconciliation (derived; assumes all 140 firmware cases are in the nightly regression tag): 380 results - 330 cases = 50 extra model runs. Firmware gives 40 of them (140 cases become about 180 bench runs, ratio about 1.29), the other about 10 are cloud and app cases run on a second model. So the 380 includes the about 180 bench runs. 420 - 330 = 90 cases carry the extended tag and run only on release candidates. Of the about 280 cloud and app cases (200 + 80), 330 - 140 = about 190 are nightly and about 90 are extended-only. Smoke is a small subset of regression: 15 minutes at about 2 minutes a test on about 3 heaters side by side is 15 x 3 / 2 = about 22, so about 20 cases at most. Exact counts per lane and trigger are not recorded.")

# R2-20 + 17
rep("Cases added by December; QA about 175, framework authors about 35 (mostly the first ones, written while building the step library) |",
"Cases added by December; about 175 of them written by QA |") if "Cases added by December; QA about 175, framework authors" in s else None
open(P, "w").write(s)
print("ok", n)
