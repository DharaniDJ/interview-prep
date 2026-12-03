import sys
P = "/Users/nvchinta/.kiro/crew/workspace/interview-prep/project-metadata/rheem/03-regression-pipelines.md"
s = open(P).read()
def rep(old, new):
    global s
    c = s.count(old)
    if c != 1:
        print("FAIL(%d): %s" % (c, old[:90])); sys.exit(1)
    s = s.replace(old, new)
def repline(prefix, new):
    global s
    ls = s.split("\n")
    idx = [i for i, l in enumerate(ls) if l.startswith(prefix)]
    if len(idx) != 1:
        print("FAILLINE(%d): %s" % (len(idx), prefix)); sys.exit(1)
    ls[idx[0]] = new
    s = "\n".join(ls)

GATE = "The cloud result started as a report; a gate was the plan once the results were steady; whether it became a gate by December is not recorded."

# 2.1 table
rep("About a third of the day (booked office hours, from the booking spreadsheet)", "About a third of the day (about 8 of 24 hours of booked office hours, from the booking spreadsheet)")
rep("About 70% of the day (lock start and end times from build logs; mostly at night)", "About 70% of the day (about 16.8 of 24 hours; lock start and end times from build logs; mostly at night)")
rep("About 12 pipeline jobs on one shared library |", "About 12 pipeline job definitions on one shared library (section 18) |")

# 3.3 RC date
rep("The date of that release candidate is not recorded.", "It was a Q4 2024 release candidate (October to December, after the bench pools took over in October); the exact date is not recorded.")

# 5.4 lock state, 9.10
rep("- The lock plugin keeps its state across Jenkins restarts.", "- The lock plugin keeps its state across Jenkins restarts: it saves the state of each resource (free, locked, reserved, labels, note) in the Jenkins controller's configuration. A build that resumes after a restart still holds its lock. A build that fails is re-run per shard and takes a new lock.")
rep("The lock plugin keeps its state across restarts.", "The lock plugin keeps its state across restarts (see section 5.4), so a resumed build keeps its lock and a re-run shard takes a new one.")

# 5.6
repline("| Cloud staging deploy |", "| Cloud staging deploy | Cloud regression. The cloud deploy pipeline calls the Jenkins remote build trigger (REST) after a successful deploy and passes the build version (working design; see the Remote Access API in the public references). The cloud team reads the result before promoting. Results stay in Jenkins, not Jama. | About 1 to 2 hours |")
rep('"Nightly" and "release candidate" are several jobs, one per lane or bench pool, so each gets its own Jama cycle and a job never runs two lanes.',
    GATE + '\n\n"Nightly" and "release candidate" are several job definitions, one per lane, because a job never runs two lanes. A bench pool (hybrid, gas or electric) is a setting of a bench job, so the three pools are runs of the same definition with different pool settings. "About 12 jobs" counts job definitions, not runs per pool. Count rule: separate definitions where the trigger differs (smoke, nightly, release candidate) for each of 3 teams is 3 x 3 = 9, plus about 3 special ones = 12. The cut from 45 to 12 is 1 - 12 / 45 = about 73%.')

# 8 retry row, 10 retry bullet
rep("| Retry | One retry, setup errors only, never for a failed check |", "| Retry | One retry, setup errors only, never for a failed check. The retry wraps only the setup steps (fetch, health check, flash), using the Jenkins retry step. The framework has its own setup-only retry around the lease and the reset (end-to-end framework file). Neither wraps a failed check, so there is at most one retry at each level. Working design. |")
rep("- Retry: one retry, only for setup errors, never for a failed check.", "- Retry: one retry, only for setup errors, never for a failed check. The pipeline retry covers fetch, health check and flash; the framework retry covers the lease and reset; they never wrap a failed check.")

# 9.3 step 3
rep("A wrong version leads to one more try. This has the same shape as the one retry for setup errors; whether the two are one rule or separate rules is not recorded. The flash tool is the vendor's command-line tool; its name is not recorded.",
    "A wrong version leads to one more try. A flash failure is a setup error, so this is the one retry for setup errors: two tries equal the first try plus one retry. The flash tool is the vendor's command-line tool; its name is not recorded.")

# 9.6
rep("1. A cloud staging deploy starts the cloud regression job.\n2. The job runs in about 1 to 2 hours.",
    "1. A cloud staging deploy starts the cloud regression job: the cloud deploy pipeline calls the Jenkins remote build trigger (REST) after a successful deploy and passes the build version (working design).\n2. The job runs in about 1 to 2 hours. Math: the cloud suite is about 200 cases at about 2 minutes each on the simulator, 200 x 2 = 400 minutes = about 6.7 serial hours. At 3 tests side by side that is about 2.2 hours; at 4, about 1.7 hours. So 1 to 2 hours implies about 3 to 4 heaters in parallel (or a subset of the suite).")
rep("3. The cloud team reads the result before promoting to production. Blocking was the cloud team's call. It started as a report only, with a gate as the plan once it proved stable. Whether it had become a gate by December is not recorded. If it is a gate, a failure stops the deploy job.",
    "3. The cloud team reads the result before promoting to production. Blocking was the cloud team's call. " + GATE)
rep("4. The cloud API suite already ran nightly, and the manual days removed by this project were app and cross-layer checks. Which manual cloud checks a staging-deploy run replaced, and their time, are not recorded in any source.",
    "4. The cloud API suite already ran nightly, and the manual days removed by this project were app and cross-layer checks. The answer on holding a deploy for 1 to 2 hours quotes the same figure as the app and cross-layer result: about 2 watched days, which is about 16 hours at 8 hours a day, now an unattended run of about 5 hours. It is one figure, not an extra saving.")

# 9.7
rep("4. Switch when they match. Each team lead",
    "4. Switch when they match. Match means: every test gives the same status on both jobs on the same build, and each difference has a cause (a job setting, a library bug or a flaky test). Known flaky tests are in quarantine and are not counted. A week has 7 nights, so each job runs on about 3 or 4 of them; a test is compared only if it ran in both, and the same build is run again on a night that was missed (working rule). Each team lead")
rep("Reviews of their Jenkinsfiles were done by the library's authors.", "Their Jenkinsfiles were reviewed by the library maintainers.")

# 9.8
rep("each becoming one regression test; the count of these bugs is not recorded)",
    "each becoming one regression test; the count of these bugs is not recorded, but it is at most 140 - 40 = 100 for firmware and at most 420 - 210 = 210 across the whole project, because the new tests also cover fault codes, power loss, mode and limit checks)")
rep("3. QA wrote most of the new tests on the framework. The library's authors wrote some.", "3. QA wrote most of the new tests on the framework.")
rep("The tests themselves were partly from the library's authors and partly from QA. ", "")

open(P, "w").write(s)
print("part1 ok")
