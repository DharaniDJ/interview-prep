# Six critical forecasting and scheduling defects in the workforce-management forecasting and scheduling module (Infor, Jul-Nov 2021) (part 2)

This is part 2 of 2. Part 1 holds sections 1 to 9.3 (summary, context, architecture, data, interfaces, configuration, delivery flow, deadline chain, daylight saving flow). The defects are labeled D1 to D6.

### 9.4 Flow D: D2, moving holidays in the ToHA history (Severity 2)

**Symptom.** In the early Thanksgiving-week forecast, Thursday Nov 25, 2021 looked like a normal Thursday, with no holiday pattern, and Black Friday looked off too.

**How the cause was found (steps).** The forecast looked a little off, not clearly wrong. 1. Trace, for one store, which past days the forecast used for Thanksgiving 2021. 2. The trace showed Nov 25, 2020, the Wednesday before Thanksgiving 2020, was used. 3. That pointed to the way last year's date was matched.

**Cause (steps).**
1. ToHA uses "same holiday last year" to shape a holiday day.
2. The holiday step found last year's holiday by month and day.
3. Thanksgiving 2020 was Nov 26, so for Nov 25, 2021 the code looked at Nov 25, 2020, the Wednesday before Thanksgiving, which has a different pattern.
4. It did not tag Nov 25, 2021 as a holiday, so the real holiday got no lift.
5. Why it survived many Thanksgivings: 2021 was the first year the client used the automatic "same holiday last year" lift. Before that, planners entered holiday overrides by hand. Fixed-date holidays such as July 4 worked, so nobody saw it until Thanksgiving.

**Fix.** Match by holiday ID, not by date. The holiday calendar already had each holiday's date per year, so "Thanksgiving last year" became a lookup of the holiday by ID for the year before (Nov 26, 2020 for year 2021). The same lookup also chose which past days count as holidays, so it was fixed in one place. Fixed-date holidays still work because their ID maps to the same month and day each year. Easter-type moving holidays work too.

**Using 2020 (a COVID year).** The fix is about which day is matched. How much 2020 counts and how outliers are handled are forecast settings owned by the forecast team and the client.

**Test.** Parameterized over the 2020, 2021 and 2022 Thanksgiving and Black Friday dates (Nov 26, 2020; Nov 25, 2021; Nov 24, 2022), plus July 4 as a fixed-date check. It asserted that last year's holiday date is the right one and that the holiday is tagged in the year being forecast. On the snapshot, the 2021 Thanksgiving forecast then used the 2020 Thanksgiving pattern and the holiday lift was applied.

**Deadline.** The D2 patch went out about Oct 27, before the Thanksgiving-week forecast run (about Oct 31) and the holiday change freeze (about Nov 15).

### 9.5 Flow E: D3, rounding staff requirements (Severity 2)

**Symptom.** Small stores were over budget every week. Required hours looked higher than the forecast justified.

**Why it showed in 2021.** The upgrade brought new requirement totals, which is where the per-interval rounding sat. The new requirement totals, a new business-day path and a new availability import are changes that came with the upgrade; which defect came from which is not recorded.

**Cause (steps).**
1. A staff requirement per interval is a fraction, such as 2.4 cashiers.
2. The code rounded each interval up first (ceiling), then summed to get daily required hours.
3. Rounding up adds about half a person per interval on average, whatever the store size: about 20% next to 2.4 (0.5 / 2.4 = 0.21), about 2.5% next to 20.4 (0.5 / 20.4 = 0.025). Small stores have small numbers, so the same rounding hurts more.
4. A related classic bug: a double such as 2.0000000004 is rounded up to 3.

**Worked example (low-volume department open 14 hours, 56 intervals).**

| | Intervals | True need each | Rounded each | True person-intervals | Rounded person-intervals |
|---|---|---|---|---|---|
| Fixed minimum (2 people) | 30 | 2.0 | 2 | 60 | 60 |
| Variable part | 26 | between 2.1 and 2.9, average 2.6 | 3 | 67.6 | 78 |
| Total | 56 | | | 127.6, which is 31.9 hours | 138, which is 34.5 hours |

Each person-interval is 0.25 hour. 34.5 / 31.9 = 1.08, so about 8% more required hours. In big stores the extra half person is a smaller share, so the effect was smaller.

**Fix.** Keep fractions through the sum and round once, at the shift-building step, with a configurable threshold (for example 0.3: a fraction under 0.3 does not add a person). The fractions are summed first and the threshold is applied when shifts are built. The required-hours and budget figure is the sum of the unrounded needs. When shifts are built, the need of each interval is split into whole people plus a fraction, and the fraction adds one person only if it is at or above the threshold. Worked example with 0.3: a need of 2.4 gives 3 people (0.4 is not under 0.3); a need of 2.2 gives 2 people (0.2 is under 0.3). How a fraction exactly equal to the threshold is treated is not recorded. The product owner chose the default; each client can set its own. A simpler option (round down) was rejected because it would understaff stores. The over-budget gap shrank but did not disappear, because shifts still cover whole people and so still add some hours. A team cannot schedule 0.4 of a person; the bug was in the required-hours and budget figure, which was inflated before any shift was built.

**double versus BigDecimal.** Forecast math stays in double, which is fast, and double comparisons in the forecast math use a small tolerance (the tolerance value and the exact comparisons are not recorded). Sums that are compared with the budget use BigDecimal, built with BigDecimal.valueOf(double), not the BigDecimal(double) constructor, which keeps the binary error (0.1 becomes 0.1000000000000000055...). A double sum can come out as 31.899999 and flip an "over budget" check. Each interval need times 0.25 hour is added, and the total is rounded once at the end to 2 decimals with HALF_UP. Rounding once matters more than the mode. For money sums HALF_EVEN is often better because it does not push every tie up. Quarter hours fit exactly in two decimals. BigDecimal is used only for a few thousand additions per store per week, so its cost is tiny next to the optimizer.

**Test.** The table above, plus a store with whole-number needs (no change expected), a 2.0000000004 case, and a budget-boundary case.

**Worked fact.** Needing 2.4 cashiers in every 15-minute interval and counting 3 each time plans too many hours. Adding the 0.4s together and rounding once removes the excess.

### 9.6 Flow F: D4, overnight shifts in 24-hour stores (Severity 2)

**Symptom.** In 24-hour stores, at the week edge, the daily view and the weekly total disagreed. Some employees went over weekly maximum hours with no warning, because 6 hours of a Saturday-night shift fell into the next week's total. Others got a weekly warning for hours that belonged to the other week.

**Why it showed in 2021.** New requirement totals, a new business-day path and a new availability import came with the upgrade; which defect came from which is not recorded.

**Cause (steps).** A 10 p.m. to 6 a.m. shift (8 hours) was handled two ways.
1. Input: a Saturday 10 p.m. to 6 a.m. shift at the week edge.
2. Daily maximum-hours check: puts all 8 hours on the start day, Saturday. Output: 8 on Saturday.
3. Daily totals (used by the weekly check): split the shift at midnight. Output: 2 hours on day 1 (Saturday) and 6 hours on day 2 (Sunday).
4. Weekly check: Saturday's 2 hours land in this week and Sunday's 6 in the next week, while the daily view shows all 8 on Saturday. Output: each week's total is wrong in a different way, so a week could go over the maximum with no warning, or warn for hours that belong to the other week.

**Fix.** One business-day rule in one helper: a shift belongs to the business day it starts on, with a configurable day start (default midnight). The helper takes the shift start in the store zone; if the start's local time is before the day start, the business day is the previous calendar date, otherwise the same date. Every check calls the same helper. Shift length is computed from the start and end instants, so a night shift on the fall daylight saving night is 9 hours, not 8. The rule was chosen over splitting across days or using the end day because it is one rule for every check and is common in WFM. The product owner chose it after the options were written with examples and the effect on maximum-hours checks; it was then made configurable.

**Test.** A 10 p.m. to 6 a.m. shift on Saturday at the week edge, on a normal night and on the daylight saving nights, with daily and weekly checks asserted together.

### 9.7 Flow G: D5, minimum hours between shifts across the week boundary (Severity 1)

**Symptom.** The optimizer gave some employees a Sunday 7 a.m. opening shift after a Saturday close that ended at 11 p.m. That is 8 hours of rest, while the client's rule needs 10 hours (and Chicago's law pays 1.25 times for such a shift).

**Cause (steps).**
1. The rest rule only looked at shifts inside the schedule week being built. The schedule week starts on Sunday.
2. A Saturday shift was in the previous, already posted week, so the rule never saw it.
3. Why it showed in 2021 even though Chicago's rule has applied since July 2020: the mid-2021 release moved the rest check into the newer rule engine, which only saw the week being built. A second possible reason is that in 2021 the client turned the rule on for more locations, so more stores met the week edge.

**Fix (steps).**
1. Load the previous week's shifts that start before the week start and end at or after (week start minus the minimum rest) into the rule context. The upper bound is on the start, not the end: under the D4 start-day rule, a Saturday 6 p.m. to 2 a.m. shift belongs to Saturday but ends at 2 a.m. Sunday, after the week start. A query that stops at "ends before week start" would drop exactly that shift. Any shift that ends earlier than (week start minus minimum rest) cannot break the rule, because the first new shift starts at or after the week start.
2. Compare each loaded shift with the employee's first shift of the new week: it is a violation when the gap between the previous end instant and the next start instant is shorter than the minimum rest. Compare instants, so daylight saving nights are measured right.
3. The same check runs when a posted schedule is edited (for example a swap), and it also looks forward into the next week if that week is already built, because rest is between two shifts and either side can break it. The forward look mirrors the backward one: load next week's shifts that start at or after the week end and before (week end plus the minimum rest), and compare each with the employee's last shift of the week being built; the gap between that shift's end instant and the next shift's start instant must be at least the minimum rest. Example: a shift ending Saturday 11 p.m. in the week being built and a Sunday 7 a.m. shift already built in the next week give 8 hours of rest, a violation. The exact forward query bounds are not recorded in any source; this is the mirror of the backward rule.
4. Minimum rest and premium come from rule configuration per org unit, not code (Chicago 10 hours at 1.25 times; Seattle and Oregon 10 hours at 1.5 times). So the 10 hours was not hard-coded: the same rule reads a different minimum rest and premium for each location. The rule stays hard or soft, with a weight, as in Infor's rule library. The fix only changed which shifts the rule can see.
5. The check is a small extra read: one query per employee group, run once per schedule build, not per shift.
6. If the employee asked for the shift, the law treats it differently. That stayed a business and legal decision handled in configuration and process, not code.

**Tests.** Saturday 3 p.m. to 11 p.m. followed by Sunday 7 a.m. is a violation. Saturday ending 9 p.m. is fine (exactly 10 hours is not a violation). A Saturday 6 p.m. to 2 a.m. shift followed by Sunday 10 a.m. is a violation (8 hours), and the test also asserts the query returns that shift and does not return a Saturday shift that ended at 1 p.m. The same case across the Nov 7 daylight saving night, where 11 p.m. to 7 a.m. is really 9 hours.

**Why Severity 1.** In Chicago the Fair Workweek law gives employees a right to rest. A shift less than 10 hours after the last one pays 1.25 times for that shift and the employee can decline it. A wrong schedule costs money and creates legal risk, and hand-editing is not a workable workaround across about a thousand stores.

### 9.8 Flow H: D6, split availability (Severity 2)

**Symptom.** Evenings were understaffed in some stores. Students who could work evenings were never scheduled then.

**Cause.** Availability for a day can have several ranges, but the loader kept only the first one. "8-12 and 17-22" became "8-12". New requirement totals, a new business-day path and a new availability import came with the upgrade; which defect came from which is not recorded.

**Availability versus shifts across midnight.** D4 is about a shift that crosses midnight and which day its hours count on. D6 is about availability ranges, which can also cross midnight (a night worker free 22:00 to 06:00). If availability were stored as clock times per day, a 22:00-06:00 range would be cut at midnight and then a 22:00-06:00 shift would fit neither piece. So the fix models availability on the week's time-line.

**Fix (steps).**
1. Turn each range into minutes from the start of the schedule week (local clock time), as a start and an end. A range that crosses midnight just has a larger end.
2. Sort the ranges by start and merge overlapping or touching ranges (if a range starts at or before the previous end, extend the previous end to the larger end).
3. A shift fits when it is fully inside one merged range. Real shift length still comes from instants (D4).
4. How a week is read: each employee's per-day ranges for the schedule week are turned into week minutes (step 1). Last week's Saturday-night range that runs past midnight is brought into this week by the loader; the reverse (this week's Saturday night running into next week) is brought in when next week is built. How the repeating weekly pattern is stored and expanded per week is not recorded. When building a week, the loader also reads the previous week's Saturday ranges shifted by minus 10,080 minutes (7 x 24 x 60). Last week's Saturday 22:00 to 06:00 range (Saturday 22:00 is minute 6 x 1,440 + 1,320 = 9,960 of that week, and Sunday 06:00 right after it is minute 10,440) covers this week's Sunday 00:00 to 06:00 (minutes minus 120 to 360), so a Sunday 2 a.m. shift can fit.
5. Availability is entered on the local clock, so in the fall week either copy of 1:30 a.m. counts as available. Shift edges are turned into instants with the zone (earlier offset by default), and paid length comes from instants, so a 10 p.m. to 6 a.m. shift that night is 9 hours.

**Tests.** Two ranges; overlapping ranges; touching ranges; one range; no ranges; an overnight range with an overnight shift (fits); an overnight shift with only an evening range (does not fit); a Sunday 2 a.m. shift covered by last week's Saturday-night range (fits). Masking was consistent across tables, so one student's availability record could be followed from the import to the schedule.

### 9.9 Flow I: coverage and test work

1. Scope: JaCoCo line coverage on two LFSO packages. The two packages are forecast code and schedule-rule code. The defect-test split is derived in section 13: about 36 defect tests, so about 18 in each package (D1, D2 and D3 touch forecast code; D4, D5 and D6 touch schedule-rule code; 36 / 2 = 18, at about 6 per defect); the other 104 tests are not split between the packages. The exact dates and builds of the July and November coverage runs, and the line counts are not recorded in any source. The same packages before and after. Not all of LFSO and not all of WFM.
2. Before each change, add characterization tests: run today's code on a fixed input, save the output, assert it stays the same unless the change is intended.
3. Where legacy code called a static data-access call or a singleton, add a small seam: a repository interface with the old call behind it, so Mockito can mock it and unit tests run in milliseconds without a database. Mockito's inline mock maker (3.4 and later) can mock statics, but it was used only where a seam was too big a change.
4. Add test-data builders so a test can set up a store, department and week in one line (a Chicago store, one department, a week starting Nov 7, 2021). Tests change only what they care about.
5. Add parameterized tests (JUnit 5 parameterized test with a method source) for zones, dates and holidays: one test run per row, so a new zone or date is one line.
6. Use a fixed Clock instead of the system clock.
7. Aim edge-case tests at the risky cases first: daylight saving days, Arizona, moving holidays, week edges, midnight, overnight shifts, split ranges.
8. Run JaCoCo, feed its XML report to SonarQube; SonarQube gates coverage on new code in pull requests (no hard global number, because old code would block every change). Unit tests run in the pull-request build, in seconds because the database is mocked (the measured run time is not recorded in any source).
9. A review checklist for time zones, holidays and boundaries asks, for each change: was a daylight saving day tested, a moving holiday, a week edge, midnight, an overnight shift? A short page on time handling in LFSO gives three rules: use the store zone, inject a clock, test daylight saving days and Arizona. How the checklist was applied (pull request template or review meeting) is not recorded in any source.

```
JaCoCo example (Maven, version 0.8.7): prepare-agent goal at test time; report goal in the verify phase
```

### 9.10 Flow J: shipping to other clients

- D1, D2, D5 and D6 change behavior for every client and cannot hide behind configuration. D3 and D4 contain real business choices (the rounding threshold, the business-day start) with defaults set by the product owner and client-level configuration.
- To show other clients were unaffected: the new tests run in the shared build for every client; a before-and-after diff of forecast and requirement output on QA's standard test tenants shows only the intended intervals changed (daylight saving days, holiday days, week edges); QA runs the full LFSO regression suite on each patch; the release notes list the behavior change.
- Each fix went to the client's patch branch and into the mainline release. Older supported versions were the release team's call. The tests are plain JUnit with no client data, so they can move to another branch as they are.

## 10. Reliability and error handling

| Concern | Handling |
|---|---|
| Fix quality | A failing test first, then the fix, so the test proves the real cause. Characterization tests lock existing behavior before a change. |
| Wrong fix in production | The release team can roll back a patch. Config-based parts can be changed by the client without a patch. The client tests in its test environment first, so most problems show there. |
| Ambiguous times | A local time with no offset is ambiguous on the fall day; store instants and reject or require the offset. The spring gap moves a time to 3:30 and no interval has a 2:xx label; a test asserts no shift starts in the gap. For a manager's edit, showing a message is better than moving the shift silently (what the screen did is not recorded). |
| Repeated hour | Two separate rows, keyed by instant, not by local label. |
| Floating point | BigDecimal for budget sums, tolerance for doubles elsewhere. |
| Server zone dependence | Injected Clock, zone ID from store config, tests run under different default zones. |
| Re-run of a forecast | Only the affected stores for one week; manual overrides stored apart and re-applied; planners informed first. |
| Clients and data | Support owns contact and sends the client a root-cause note. |

## 11. Security and access control

- Client data contains employee names, IDs, availability and pay rates, which is personal data (PII).
- Raw production data is never used on a laptop. Support requests an approved snapshot. Names and IDs are masked the same way in every table. Only the problem stores and dates are included.
- The snapshot lives in a restricted QA environment or an encrypted local database and is deleted after the ticket closes.
- Test data in the repository is synthetic. No client data in tests, logs or commit messages. Root-cause notes use store numbers, not employee names. New code avoids logging employee names or IDs; logs use store numbers and internal keys.
- Developers have no access to client production. Support and the cloud operations team do.

## 12. Performance, scale and cost

- Scale figures are in the architecture section: about 845,000 interval requirements a day across the client.
- Interval building is per interval with at most 100 steps a day; ZonedDateTime cost is negligible next to forecast math.
- The rest-rule previous-week load is a small query per employee group, once per schedule build.
- BigDecimal is used for a few thousand additions per store per week.
- Unit tests run in seconds (database mocked) in the pull-request build; the measured run time is not recorded in any source.
- Cost in money (premium pay avoided, overtime saved) was not measured.

## 13. Testing and quality

| Item | Detail |
|---|---|
| Failing test first | Each defect starts with a JUnit test that fails for the same reason as the client's problem; it stays in the build. |
| Characterization tests | Record today's output of legacy code on a fixed input; any change fails the test unless intended. They gave most of the line-coverage jump because one test runs a whole legacy method end to end (a full ToHA baseline or a full rule check). The edge-case tests gave most of the bug value. |
| Parameterized tests | JUnit 5.7/5.8 parameterized tests with a method source (a static method returns a stream of arguments: zone, date, expected result). |
| Test-data builders | Helpers that create stores, departments, weeks and employees with good defaults. |
| Fixed clock | Injected Clock, fixed in tests. |
| Mockito | Repositories mocked, so tests run in milliseconds; small seams around legacy statics and singletons. |
| Arizona | America/Phoenix added to every daylight saving test; it must always have 96 intervals. |
| Test split | About 36 defect tests (about 6 per defect x 6 defects) and about 104 others (140 - 36 = 104); the defect tests are roughly a quarter (36 / 140 = 26%). |
| Why 140 tests can move 30 points | Line coverage is a share of the lines in the two packages, so the jump depends on package size; the line count is in the JaCoCo report and is not recorded here. Characterization tests cover many lines each and builders made each test cheap to write. |
| Coverage figures | JaCoCo line coverage, forecast and schedule-rule packages, same packages before and after: about 42% (July 2021) to about 72% (November 2021), +30 points. Branch coverage is lower than line coverage, mostly in the rule engine's hard and soft paths; its numbers are not recorded. Line coverage was reported because it was the team's number. |
| The denominator | The fixes added some code, but the same packages were measured and the jump came from new tests, not from deleting code. |
| Limits | Coverage shows which lines ran, not whether asserts are right; a test with no assert raises coverage. Tests were aimed at risky cases first. Mutation testing (PIT) changes code on purpose and checks that a test fails; it was not done. |
| CI gate | SonarQube checks coverage on new code in pull requests. No hard global number. The exact gate setup is not recorded in any source. |
| Verification chain | Passing failing-test; correct output on the client snapshot for the same stores and dates; the client's confirmation in its testing before production; QA's full LFSO regression suite and test-tenant diffs. |
| Regressions | No fix was reported to cause a regression and none of the six came back, as far as is known (a regression would be a JIRA ticket with the regression label on LFSO). |

## 14. Build, CI/CD, deployment and rollout

- Build: Java 11 and Maven with JaCoCo 0.8.7; unit tests in the pull-request build; tests run with default zone UTC; JaCoCo XML to SonarQube.
- Delivery: pull request, senior review, QA verification and regression suite, release team builds the patch, client cloud test environment, client UAT, production in the Wednesday maintenance window.
- Rollout of fixes: client patch branch and mainline release, with release notes; behavior changes listed; older versions at the release team's discretion.
- Rollback: the release team can roll back a patch; configuration values can change without a patch.
- Production deployment belongs to the release team and cloud operations; client contact belongs to Support.

## 15. Monitoring, alarms and operations

- Defect tracking: JIRA with a regression label and an LFSO component; Infor Concierge for client incidents.
- Quality tracking: JaCoCo reports; SonarQube new-code coverage; regression defects per quarterly release.
- After the Nov 7 change day, the schedules ran with no new reports and Support closed the ticket.
- Support got a daily status during busy periods and a root-cause note for each fix.
- Review checklist and a short time-handling page for the team (use the store zone, inject a clock, test daylight saving days and Arizona).

## 16. Incidents, bugs and fixes

| Date (2021) | What broke | Cause | Fix | Result |
|---|---|---|---|---|
| Late Sep (ticket), live about Oct 20 | D1: 24-hour stores had forecasts and shifts one hour off after 2 a.m. on the daylight saving day; no requirements in the last fall hour | Interval builder read the UTC offset once at the start of the day and made 96 fixed steps | Build from the store zone and day start, walk on instants (92/96/100); injected Clock; arrays and maps downstream changed | Nov 7 week forecast re-run before schedules were built; no new reports after Nov 7 |
| Aug (D5 ticket) | D5: Sunday 7 a.m. opening after a Saturday 11 p.m. close with 8 hours of rest | Rest rule only saw the schedule week being built | Load previous-week shifts that start before the week start and end at or after (week start - minimum rest); also on edits and forward | Rule sees the week edge; per-location rest and premium config kept |
| Early Oct (ticket), live about Oct 27 | D2: Thanksgiving 2021 had no holiday lift | Last year's holiday matched by month and day | Match by holiday ID per year | Correct 2020 pattern used for 2021 |
| Jul | D3: small stores over budget every week; about 8% more required hours | Each interval rounded up before summing | Keep fractions, BigDecimal sums, round once with a configurable threshold | Over-budget gap shrank |
| Aug | D4: daily view and weekly total disagreed on overnight shifts | Daily check and weekly totals used different rules | One business-day rule (start day, configurable day start); length from instants | Daily and weekly checks agree |
| Jul | D6: evening availability lost | Loader kept only the first range of a day | Minute-of-week ranges, sorted and merged; previous week's ranges shifted by 10,080 minutes | Overnight and split shifts fit |

## 17. Metrics and results

| Number | Meaning | How measured | Period |
|---|---|---|---|
| 6 | Critical defects resolved (2 Severity 1, 4 Severity 2); the client's top two severity levels | JIRA tickets | Jul-Oct 2021 (about 4 months) |
| about 6 working days | Median time per defect from assignment to a merged fix (days of work, not elapsed calendar days; the median is not a total) | JIRA assignment and merge dates | Jul-Oct 2021 |
| about 42% to about 72% (+30 points) | JaCoCo line coverage of the LFSO forecast and schedule-rule packages | JaCoCo reports, same packages before and after | Jul 2021 to Nov 2021 |
| about 140 | New JUnit tests | Git history | Jul-Nov 2021 |
| about 10 to about 6 per release (-40%) | LFSO regression defects per quarterly release (a change that broke something that worked before; found in QA regression or client testing) | JIRA regression label, LFSO component, two releases before (the quarterly releases of early 2021 and mid 2021; exact release dates are not recorded) and two after (Dec 2021 and Mar 2022); client testing of both "after" releases closed before May 2022 | 2021-2022 |
| about 1,100 stores, about 8 departments per store, about 2 volume drivers per store | Size of the client's store estate; the base of the daily scale figures | Client profile (an approximate figure, not a count from a table) | 2021 |
| 92 / 96 / 100 | Intervals per day on spring, normal and fall days (23, 24, 25 hours x 4) | Arithmetic | n/a |
| 668 / 672 / 676 | Intervals per week | 6 x 96 + 92, 7 x 96, 6 x 96 + 100 | n/a |
| about 8% | Inflated required hours from per-interval rounding in a small low-volume department (34.5 hours rounded versus 31.9 hours true, over 56 intervals) | (30 x 2 + 26 x 3) = 138 versus (30 x 2 + 26 x 2.6) = 127.6 person-intervals; x 0.25 hour = 34.5 versus 31.9 hours; 34.5 / 31.9 = 1.08 | one low-volume department with 56 intervals (the worked example in the rounding flow) |
| about 36 working days | Rough total of defect work if each of the 6 defects took the median about 6 working days (6 x 6 = 36; a rough guide, the median is not a total); compared with about 85 working days from July to October, which left room for coverage work, reviews and waiting for data | Arithmetic from the median | Jul-Oct 2021 |

**The 40% in context.** Two releases on each side is a small sample. At about 10 a release, normal noise is about plus or minus 3 (square root of 10 is about 3.2), so the drop is directional. Release size is assumed to be similar on both sides; a normalized figure would confirm it. It is a team number: more tests in the risky areas and the review checklist both helped. Unit tests were already run in the pull-request build before July, so that is not a cause of the drop. The 40% cannot be split between the new tests and the checklist.

## 18. Decisions and trade-offs

| Decision | Options | Chosen | Why | Trade-off |
|---|---|---|---|---|
| DST fix scope | Special case for change days; fix the interval builder | Fix the builder with the zone ID | Works for every zone and year; no list of dates to maintain; a special case breaks again at the next change and in other zones | Touched more code; more tests |
| Offset handling | One offset per day; zone rules per interval | Zone rules (zoned walk) | The offset changes inside the day | None that mattered |
| Downstream shape | Keep arrays of 96 and pad; lists and instant keys | Lists sized from the builder; instant keys | No silent overwrite of the repeated hour | Two arrays and some maps touched |
| Repeated fall hour in history | Copy the 1:xx average to both; split it | Copy (product owner's choice) | Simple; matches how managers read the day; the repeated hour is a real second hour of trading | Small over-forecast if night traffic is lower in the second hour; splitting would halve a real hour |
| Time source | Default-zone now; injected Clock | Injected Clock | Testable; no server-zone dependency | Wiring in a few classes |
| Storage of times | Local times; UTC instants plus zone ID | UTC instants plus store zone ID | One true time-line; local rules computed when needed | Convert for display |
| Holiday match | Month and day; holiday ID per year | Holiday ID | Moving holidays work; fixed ones still work | Depends on a correct holiday calendar |
| Rounding | Round each interval; round down; round once at shift build | Round once, threshold in configuration | Matches the real need; no over- or under-staffing | Product owner had to agree on the threshold |
| Number type for budget sums | double; BigDecimal | BigDecimal.valueOf for budget sums; double with tolerance elsewhere | Exact comparison where the budget is checked | A little more code |
| Overnight shift day | Split across days; start day; end day | Start day, configurable day start | One rule for every check | Clients with a split-day policy need config |
| Rest rule context | Current week only; last day of previous week; shifts ending after (week start - minimum rest) | Previous-week shifts that start before the week start and end at or after (week start - minimum rest), plus a forward look | Catches the week edge and shifts that end after midnight | One more small read per build |
| Availability model | One range per day; clock ranges per day; minute-of-week ranges | Minute-of-week ranges, merged | An overnight availability is one range, so overnight shifts fit | Convert at load time |
| Legacy code safety | Refactor first; characterization tests first | Characterization tests, minimal change, small seams | Low risk in a patch; behavior locked | Some ugly code stays |
| Coverage target | Global gate; new-code gate; no gate | New-code gate in SonarQube | A global gate would block every change in old code | Old code stays low until touched |
| Shipping to other clients | Client patch branch only; mainline too | Mainline too, with release notes | They were bugs for everyone | Must prove nothing else changed (tenant diffs) |
| Quick patch versus root cause | Ship a quick patch for the date; fix the cause | Fix the cause with tests in several zones | For time bugs a quick patch often fixes one store and breaks another zone | Slower, with pressure to skip steps resisted |
| Modeling the day start for the deadline | Treat all 24-hour stores the same | Day start from configuration | A 4 a.m. start would move the long day a week earlier | n/a |

## 19. Known limits and future work

1. Line coverage only; branch coverage on the rule engine's hard and soft paths was lower and is the first extra test item. A second extra test item: the interaction of daylight saving, overnight shifts and the rest rule at the same time, over more zones.
2. No mutation testing (PIT) to measure test quality; it would be the next step on the rule packages.
3. No property-based tests for statements such as "the intervals add up to the day length" for any zone and date.
4. Time and calendar helpers were fixed in LFSO, not shared across all of WFM; one shared time and calendar library is a possible improvement.
5. The regression number is a small sample, not normalized by release size (for example regressions per 100 merged pull requests).
6. No automatic static-analysis rule against the default-zone "now" without a Clock, or against reading a ZoneOffset once.
7. No contract test between the forecast and the scheduler for intervals and business days.
8. The rest-between-shifts rule exists in the scheduler (prevents short rest when a schedule is built) and in a separate compliance service (records consent and flags premium pay when a later change creates a short rest after posting). They should share one rule configuration per location (10 hours and 1.25 times in Chicago, 10 hours and 1.5 times in Seattle and Oregon). This is a known gap and was not unified.
9. A machine-learning forecast would still need correct intervals and correct holiday features as input, so the fixes help any forecast method.
10. Whether the old labor dashboard had the same fixed-96-block bug is not known. The newer dashboard avoided it with a per-store week length (668, 672 or 676 blocks); the detail, the 40-store and 8-department scope and the forecast series are in the dashboard project file of this folder. What matters here: its forecast series is the staff requirement from this module, so with the rounding fix it can add unrounded hours and compare them with the schedule. Payroll gets paid hours from instants (9 paid hours for the 10 p.m. to 6 a.m. shift on the fall night).

## 20. Timeline

| Date | Milestone |
|---|---|
| mid-2021 | Client moves to a newer WFM release. |
| Jul 2021 | JaCoCo line coverage about 42%. D3 and D6 tickets worked. |
| Aug 2021 | D5 ticket, then D4. |
| late Sep 2021 | D1 ticket. |
| about Oct 5 | D1 fix merged. |
| about Oct 20 | D1 patch in production. |
| about Oct 21 | Nov 7 week forecast re-run. |
| about Oct 27 | D2 patch in production. |
| Nov 7, 2021 | Daylight saving change; schedules ran without new reports. |
| Nov 2021 | Coverage about 72%; about 140 tests added in total. |
| about Nov 15 | Client holiday change freeze begins. |
| Dec 2021 and Mar 2022 | Two "after" quarterly releases for the regression comparison. |
| May 2022 | Client testing of both "after" releases closed before this month and the regression counts were final. |

## 21. Lessons learned

1. Reproduce before fixing. A failing test proves the real cause was found, not just a symptom.
2. Time is local to the store. The team learned the gap and overlap rules by reading the public time API docs and then writing small tests for the change days before touching the real code. Use the store's zone rules, not one offset and not the server's zone, and test the strange days on purpose: daylight saving days, holidays, week edges and midnight. List the edge cases first (a time change, Arizona, a week edge, midnight).
3. Protect old code before changing it. Characterization tests make small fixes safe. Add tests around an area first, then change it.
4. One rule in one place. Two bugs came from two parts of the code using different rules for the same idea (D4, and the business day). Shared helpers prevent it.
5. Coverage is a tool, not the goal. Aim tests at risky cases, not at the percentage.
6. Tests that stay in the build keep a bug from coming back; that mattered as much as the fix.
7. Pressure makes people skip steps and skipping steps makes more bugs: keep the same steps every time (reproduce, test, fix, review) and tell the lead early when something might slip.
8. Clear questions to Support save days. A small clear case (one store, one date, the expected numbers) makes a vague ticket reproducible.
9. Behavior choices (how to round, which day an overnight shift belongs to) belong to the product owner: write the options with examples, let the owner choose, then make it configurable.
10. A fix that works for one store can fail in another time zone, so test several zones before calling a time fix done. Senior review asks exactly this kind of question (what about Arizona, what about the week edge).
11. Next time: add mutation testing so tests are known to catch real changes, and build one shared time and calendar helper earlier so every module uses the same rules.
12. Never read a zone offset once and reuse it; ban the default-zone "now" without a clock with a static analysis rule; keep business-day rules in one place.

## 22. Where sources give different figures

Not applicable: no figure differs between the sources. (The Chicago posting lead of 10 days in 2021 and 14 days from July 2022 is a change over time, given in section 8.)

## Glossary

| Term | Meaning |
|---|---|
| WFM | Infor Workforce Management: forecasting, scheduling, time and attendance, leave, compliance. It came from Workbrain, a Toronto company Infor bought in 2007. |
| LFSO | Labor Forecasting and Schedule Optimization: the WFM module that forecasts store demand and builds schedules. |
| Regression forecast | One of three LFSO forecast methods (with ToHA and the ML model). The source gives no further detail. |
| Volume driver | The thing that creates work (transactions for cashiers, cases delivered for a stock team). |
| Labor standard | A rule that turns volume into people (1 cashier per 25 transactions in 15 minutes). |
| ToHA | Trend of historical averages: average of the same weekday over past weeks by local time of day, adjusted by trend and holidays. |
| Interval | A 15-minute block. 96 on a normal day, 92 on a spring day, 100 on a fall day. |
| Staff group, rule library | Groups of employees scheduled together; configurable rules (hard or soft, with weights) such as honor availability, min/max hours, minimum hours between shifts, schedule to budget. |
| Daylight saving time (DST) | Clocks go forward on the second Sunday of March and back on the first Sunday of November at 2:00 a.m. Arizona does not change. |
| Gap, overlap | The spring local time that does not exist, and the fall local time that happens twice. |
| ZoneId, ZoneOffset | A zone ID (America/Chicago) carries the rules including daylight saving; an offset is a fixed difference. |
| ZonedDateTime, Instant, Clock | Date-time with a zone; a point on the time-line; the injected source of "now". |
| BigDecimal | Exact decimal number type used for sums compared with a budget. |
| Characterization test | A test that records what old code does today so any change is noticed. |
| Parameterized test | One test run once per row of arguments. |
| Mockito | A Java library that creates fake versions of repositories for unit tests. |
| JaCoCo | A Java tool that shows which lines tests ran (line, branch, instruction counters). |
| SonarQube | A code-quality tool; here it gates coverage on new code. |
| PIT | A mutation-testing tool that changes code on purpose and checks that a test fails. |
| JIRA | Ticket system used for defects, with a regression label. |
| Infor Concierge | Infor's support portal where clients log incidents with a severity. |
| Severity 1 and 2 | Severity 1: big business impact, no real workaround. Severity 2: serious impact with a workaround or limited reach. |
| UAT | User acceptance testing by the client before production. |
| LocalDateTime | A date and time with no zone and no offset. It cannot know that a day had 23 or 25 hours, so it is wrong for store schedules; use a zoned date-time or an instant. |
| RCA | Root-cause analysis note: symptom, cause, fix, tests, risk, how to verify. |
| Fair Workweek | Predictive-scheduling laws. Chicago: right to rest of 10 hours, 1.25 times pay if worked; schedules posted ahead. |
| Business day | The day a shift belongs to; starts at a configurable day start (default midnight). |
| Masked snapshot | Approved copy of the client's config and data for problem stores with names and IDs masked consistently. |
| PII | Personal data such as employee names, IDs, availability and pay rates. |

### Public references

| Title | Public link |
|---|---|
| Infor solution summary, machine learning forecasting and optimized workforce scheduling | https://dam.infor.com/api/public/content/972a59982e45485b9d5b8264b47a56cd?v=d92ddc75 |
| Infor Workforce Management product page | https://www.infor.com/solutions/human-capital-management/workforce-management |
| Infor Customer Support | https://www.infor.com/support |
| ZonedDateTime Javadoc, Java 11 | https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/time/ZonedDateTime.html |
| ZoneRules Javadoc, Java 11 | https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/time/zone/ZoneRules.html |
| Clock Javadoc, Java 11 | https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/time/Clock.html |
| BigDecimal Javadoc, Java 11 | https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/math/BigDecimal.html |
| JUnit 5 user guide | https://docs.junit.org/5.8.2/user-guide/ |
| JaCoCo coverage counters | https://www.jacoco.org/jacoco/trunk/doc/counters.html |
| PIT mutation testing | https://pitest.org/ |
| US Naval Observatory, daylight saving time rules | https://aa.usno.navy.mil/faq/daylight_time |
| Chicago Fair Workweek FAQ | https://www.chicago.gov/content/dam/city/depts/bacp/OSL/faqfairworkweekv2final.pdf |
| Thanksgiving is the fourth Thursday in November (CRS fact sheet) | https://www.congress.gov/crs_external_products/R/PDF/R44279/R44279.18.pdf |
| Thanksgiving 2021 date | https://www.calendardate.com/thanksgiving_2021.htm |
| Chicago Fair Workweek private actions allowed from January 2021 | https://www.foxrothschild.com/labor-employment/publications/new-year-brings-end-to-moratorium-on-private-actions-for-violations-of-chicagos-fair-workweek-ordinance |
| Oregon predictive scheduling (14 days, extra pay for late changes) | https://www.oregon.gov/boli/employers/Documents/BOLI_Printable_Predictive_Scheduling.pdf |
| Chicago notice rule: 10 days from July 2020, 14 days from July 1, 2022 | https://www.jacksonlewis.com/insights/final-part-chicagos-predictive-scheduling-law-go-effect-2021 |
