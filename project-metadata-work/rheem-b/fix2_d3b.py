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

# section 12
repline("| Bench lane math |", "| Bench lane math | About 140 firmware cases, some run on more than one model, is about 180 bench runs (180 / 140 = about 1.29 runs per case). At about 5 minutes each (mostly the per-test reset) that is 180 x 5 = 900 minutes = about 15 bench-hours of test time. Split across 2 benches it is about 7.5 hours. Flashing and health checks, plus any reset time beyond the per-test reset, add about 2.5 hours, so about 10 hours. Of a 10-hour lock, about 7.5 hours is test time and about 2.5 hours (25%) is flashing, checks and the like; the reset inside the 5 minutes is not counted twice. |")
repline("| Bench time reserved | About a third of the day to about 70% of the day.", "| Bench time reserved | About a third of the day (8 of 24 hours of booked office hours) to about 70% (0.70 x 24 = about 16.8 lock-hours a day), a ratio of 16.8 / 8 = about 2.1 (\"about double\"). Benches were the bottleneck: the same hardware gave more test hours, and no new benches were bought. Definition (working design): the 70% is the average over all benches of lock hours divided by 24, read from lock start and end times in build logs. A bench reserved by a technician is not counted, because build logs record job locks only. Breakdown of the 70%: the nightly bench lane is about 10 of 24 hours, about 42%. Release-candidate runs are about one a week (one bench run of about 10 hours, 10 / 7 = about 1.4 hours a day, about 6%). That makes about 42% + 6% = about 48%. The other about 22% (about 5.3 hours a day) comes from runs started by hand and from reruns of blocked shards; the split inside it is not recorded. Of the 16.8 lock-hours, about 75% is test time (7.5 of 10 hours): 16.8 x 0.75 = about 12.6 hours, or about 52% of the 24 hours; the other about 25% is flashing, checks and the like. The lab layout (benches per lab PC) is not recorded; one lab PC drives several benches. |")

# section 17
rep("The 2.5 days is QA's plan figure for attended runs; the sources do not break it into runs per case, minutes per run, benches available, waiting or reruns. For scale: about 40 cases at about 5 minutes each is about 3.3 bench-hours, so the 2.5 days includes time that is not itemised in any source (setup, waiting, reruns and watching).",
    "The 2.5 days is QA's plan figure for attended runs. Derived check: the before suite of about 40 firmware cases gives about 40 x 1.29 = about 51 bench runs (same ratio as the after suite). At about 5 minutes each that is about 255 minutes = about 4.3 bench-hours of test time. The attended time is 2.5 days x 8 hours = 20 hours, so about 20 h / 51 runs = about 23 minutes of attended time per run, of which about 18 minutes is not test time. As an example of what fills those 18 minutes (an illustration, not a measured split): flashing each board and checking the version about 5, setting up each model about 3, watching the run and collecting logs about 5, and waiting for a free bench that was booked in the spreadsheet about 5. The 18 minutes per run is the derived total.")
rep("The 70% includes flashing and health checks. | Before and after |",
    "The 70% includes flashing and health checks. Math: before about 8 of 24 hours (office hours), after about 16.8 of 24 hours, ratio about 2.1. Breakdown and definition are in section 12. | Before and after |")
repline("| Test jobs, about 45 to about 12 |", "| Test jobs, about 45 to about 12 | Job definitions, from about 30 freestyle and about 15 pipelines to about 12 pipeline definitions. Rule: separate definitions where the trigger differs (smoke, nightly, release candidate) for each of 3 teams is 3 x 3 = 9, plus about 3 special ones = 12. Cut = 1 - 12 / 45 = about 73%. A bench pool is a setting of a bench job, not a separate definition. | Jenkins | Before to December |")
rep("The tests themselves were partly from the library's authors and partly from QA. ", "") if "The tests themselves were partly" in s else None
rep("QA wrote about 175 of the 210 new tests. The app team moved its own jobs.", "QA wrote about 175 of the 210 new tests. The app team moved its own jobs.")

# section 18
repline("| Cloud regression and deploy |", "| Cloud regression and deploy | Hard gate; report | A report to begin with; a gate was the plan once the results were steady; whether it became a gate by December is not recorded | Keeps the cloud team's release call with the cloud team | Not automatic |")
repline("| Job count |", "| Job count | 3 jobs; 12 jobs | About 12 job definitions | Many of the 45 were copies, one per model or branch; the library takes those as settings. Separate definitions stay where the trigger differs: smoke, nightly and release candidate for each of 3 teams (3 x 3 = 9), plus about 3 special ones. | More jobs than the minimum |")

# section 19
rep("7. Doubling the suite doubles maintenance; ownership in code and quarantine reduce this.",
    "7. Doubling the suite doubles maintenance; ownership in code and quarantine reduce this. It also hits the bench limit: doubling the firmware cases would give 7.5 x 2 = 15 hours of test time plus about 2.5 hours of overhead = about 17.5 hours on 2 benches, which no longer fits one night. That is the reason for the future-work item of more benches: on 4 benches the same doubled suite is 15 / 2 = 7.5 hours + 2.5 = about 10 hours again (derived).")

# section 20
rep("| Before the firmware release candidate | The bench lane must run that cycle's regression |",
    "| Q4 2024 (October to December), before the firmware release candidate | The bench lane must run that cycle's regression; the exact date is not recorded |")

# section 22
repline("| Firmware regression before |", "| Firmware regression before | About 4 working days (about 0.5 + 2.5 + 1) | Another description gives most of a working week for regression alone |")
repline("| Cloud regression and releases |", "| Cloud regression and releases | Started as a report; blocking is the cloud team's call; whether it became a gate by December is not recorded | The plan was a gate after a few weeks of steady results |")
repline("| Cloud regression and manual checks |", "| Cloud regression and manual checks | The cloud API suite already ran nightly; the manual days removed were app and cross-layer checks (about 2 watched days, about 16 hours at 8 hours a day, now about 5 hours unattended) | The answer on holding a deploy for 1 to 2 hours quotes the same about 2 days: one figure, not an extra saving |")
repline("| Firmware attended bench time before |", "| Firmware attended bench time before | About 2.5 working days = 20 attended hours (QA's plan figure), about 23 minutes per bench run | About 40 cases give about 51 runs at about 5 minutes each = about 4.3 bench-hours; the other about 18 minutes per run is derived in section 17 |")
repline("| Bench time reserved after |", "| Bench time reserved after | About 70% of 24 hours (about 16.8 lock-hours a day) | The nightly bench lane is about 10 of 24 hours (about 42%); release-candidate runs add about 6%; the rest (about 22%, about 5.3 hours a day) comes from hand-started runs and reruns |")
open(P, "w").write(s)
print("part2 ok")
