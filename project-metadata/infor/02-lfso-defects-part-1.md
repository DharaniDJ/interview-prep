# Six critical forecasting and scheduling defects in the workforce-management forecasting and scheduling module (Infor, Jul-Nov 2021)

This file explains one project from the Infor experience: six critical defects fixed in the labor forecasting and schedule optimization module (LFSO) of Infor Workforce Management (WFM), and the unit-test and regression work that went with them. The company and team context is in the context file of this folder. The defects are labeled D1 to D6 in this file.

## 1. Summary

- LFSO is the module of Infor WFM that forecasts how much work each retail store will have, turns that into staff needs per 15-minute interval and department, and builds schedules that follow labor rules.
- A large US retail client (a Fortune 500 retailer, about 1,100 stores, about 8 departments per store, stores in several US time zones) logged six critical defects in the module over about four months (July to October 2021). Two were Severity 1 and four were Severity 2.
- The six defects were: daylight saving time broke the 15-minute interval day (D1); a moving holiday (Thanksgiving) was matched by month and day (D2); staff needs were rounded up per interval and inflated required hours by about 8% in small stores (D3); overnight shifts were counted two different ways (D4); the minimum-rest rule could not see the previous schedule week (D5); and split availability kept only the first range of a day (D6).
- For each defect the team reproduced the problem on an approved, masked copy of the client's data, wrote a JUnit test that failed for the same reason, found the root cause, fixed it, got a senior review, passed QA verification and the full LFSO regression suite, and then the client tested it before production.
- The median time from assignment to a merged fix was about 6 working days per defect. Most of that time went to getting data, reproducing and testing, not to writing code.
- Alongside the fixes, about 140 JUnit tests were added to the forecast and schedule-rule code. JaCoCo line coverage on those two packages rose from about 42% (July 2021) to about 72% (November 2021), which is +30 percentage points.
- LFSO regression defects per quarterly release fell from about 10 to about 6 (about 40%), comparing two releases before and two after. It is a team number: the new tests and a review checklist for time zones, holidays and boundaries both helped.

## 2. Context and problem

**Before.** LFSO is a large, older Java codebase. It came from Workbrain, a workforce-management company that Infor bought in 2007. Parts of the forecast and rule code had very few unit tests. The client moved to a newer WFM release in mid-2021, so newer code (a newer interval builder for stores with a configurable business-day start, the automatic "same holiday last year" lift, a newer rule engine for the rest-between-shifts check, new requirement totals, a new availability import) met the client's real store data, and rare calendar days, for the first time.

**What "diagnosed" and "critical" mean.** The client saw symptoms (wrong shifts, schedules over budget). The team found the cause in code (for example the offset read once at midnight, the date-based holiday match). Support set the severity with the client, and all six were in the client's top two severity levels.

**Problem.** Bugs of this kind only show on rare days: a daylight saving change, a moving holiday, a week edge, midnight. Code can run for months before it meets the day that breaks it. The client reported wrong schedules and forecasts in real stores. Support in Infor triaged the incidents and sent the hardest to the engineering team in Hyderabad.

**After.** All six defects were fixed, reviewed, verified by QA and accepted by the client after its own testing. The fixes were merged to the mainline release, not only to a client patch branch, with release notes. The tests stay in the shared build, so they protect every client. Test coverage of the forecast and rule code was much higher, and regression defects per release dropped.

**What the figures mean.** The coverage figure is +30 percentage points (from about 42% to about 72%), not a relative 30%; a relative 30% would be 42% to about 55% (42 x 1.3 = 54.6). The regression figure counts regression defects (JIRA tickets with a "regression" label on the LFSO component) per release, not failed test runs, which change every day.

## 3. Goals, requirements and constraints

| Kind | Item |
|---|---|
| Functional | For each defect: find the root cause, fix it, prove the fix, get it reviewed, verified and shipped. |
| Functional | Keep the fixes correct for every time zone, including Arizona, which does not change clocks. |
| Functional | Respect configuration: minimum rest, premium pay, rounding threshold and business-day start are settings, not constants. |
| Non-functional | Fixes could not break other clients. The code had few tests, so tests had to be added around each area before it was changed. |
| Non-functional | Proof needed for each fix to count as done: the failing test now passes; the client's snapshot gives the right output for the same stores and dates; the client confirms it in its own testing before production; QA's full LFSO regression suite and test-tenant diffs show no unintended change. |
| Non-functional | No client personal data on laptops, in tests, in logs or in commit messages. |
| Constraint | Hard dates: the daylight-saving fix had to be live before the schedules and forecast for the week of Nov 7 were built; the holiday fix had to beat the Thanksgiving-week forecast run and the client's holiday change freeze. |
| Constraint | Patches go to production only in the client's weekly maintenance window (Wednesdays), after the client's user acceptance testing (UAT). |
| In scope | The six defects; unit and characterization tests for the forecast and schedule-rule packages; a review checklist for time zones, holidays and boundaries. |
| Out of scope | Forecast model tuning (how much a COVID year such as 2020 counts, outlier handling) belongs to the forecast settings owners. Legal and business questions about employee-requested shifts. Production deployment (done by the release team). Direct client contact (done by Support). |

## 4. Users and use cases

| User | Need |
|---|---|
| Store managers and planners at the client | Correct forecasts and staff requirements, schedules that stay inside budget, no shifts that break rest or availability rules. |
| Employees (for example students with split availability, overnight workers) | To be offered shifts that fit their availability, with the rest they are entitled to. |
| Infor Support | A clear root-cause note (symptom, cause, fix, tests, how to verify, UAT steps) to answer the client. |
| QA | A fix they can verify on the client snapshot and a test suite for the full LFSO regression run. |
| Release team | A reviewed, tested patch to build and deploy to the client's cloud test environment, then production. |
| Other WFM clients | Fixes in shared code that do not change their results except on the intended days. |

**Team and working model.** The WFM team in Hyderabad had an engineering manager, a senior engineer who gave design and code review, about six developers, about two QA engineers and a DevOps team. The product owner and architects were in North America, with little working-hour overlap with Hyderabad, so updates were written clearly at the end of the day and questions were sent with all the context so one reply was enough. Infor Support owned client contact; the release team owned patch builds. The product owner decided behavior choices (how to round, which day an overnight shift belongs to, how to forecast the repeated fall hour) after the options were written with examples. Support got a daily status; the engineering manager set priorities. Work ran in two-week sprints with JIRA, Git pull requests and code review, Jenkins builds and SonarQube.

## 5. Architecture

### 5.1 Product pipeline

WFM helps large employers plan staff. LFSO does four things: it forecasts volume drivers for each store (sales, transactions, cases delivered), turns the forecast into staff needs per 15-minute interval using labor standards, builds schedules with a rule library, and the posted schedules flow on to time and attendance and then payroll.

| Component | Role | Technology and notes |
|---|---|---|
| Forecast (per store, per volume driver) | Trend of historical averages (ToHA): average of the same weekday over past weeks, by local time of day, adjusted by recent trend, plus holiday and event lift from the holiday calendar. Two other methods exist: a regression method (forecasts a volume driver from other measured drivers; the source gives no more detail on how it works) and a newer ML model (a neural network, one model per store driver, forecasting a day at a time). So LFSO offers three forecast methods: ToHA, regression and the ML model. | Java. The six defects were in the classic path: ToHA, intervals and schedule rules. |
| Interval builder | Turns a store-local business day into 15-minute intervals. | Java time API with the store's own time zone. |
| Staff requirements | Volume divided by a labor standard, per interval and department. Example: one cashier per 25 transactions per 15 minutes, so 60 transactions need 2.4 cashiers. | Fractions per interval. |
| Schedule optimization | Builds shifts for staff groups with a rule library: honor availability, minimum and maximum hours per shift, daily and weekly maximum hours, minimum hours between shifts, schedule to budget. Rules can be hard or soft, with weights. | Rules are configurable per org unit. |
| Posted schedule | Posted about 2 weeks ahead (the client's rule), then sent to time and attendance and payroll. | |
| Support and delivery chain | Client incident (Infor Concierge support portal) to Infor Support triage to a JIRA defect to a developer; then review, QA, release team, client cloud test environment, UAT, production. | JIRA, SonarQube, JaCoCo. |

### 5.2 Text diagram of the LFSO flow

```
point-of-sale and ERP volume data (sales, transactions) per store, per 15-minute interval
   |
   v
1. Forecast per store and volume driver
   trend of historical averages by local time of day + holiday/event lift       <-- D2 moving holidays
   |
   v
2. Interval builder: store-local business day -> 15-minute intervals            <-- D1 daylight saving (92 / 96 / 100)
   |
   v
3. Staff requirements = volume / labor standard, per interval and department    <-- D3 rounding
   |
   v
4. Schedule optimization (staff groups + rule library)
   honor availability                                                           <-- D6 split availability
   min/max hours per shift, daily/weekly max hours                              <-- D4 overnight shifts
   minimum hours between shifts                                                 <-- D5 week boundary
   schedule to budget
   |
   v
5. Posted schedule (about 2 weeks ahead) -> time and attendance -> payroll
```

### 5.3 Scale

About 1,100 stores x about 2 volume drivers = about 2,200 store-driver forecasts a day. About 1,100 stores x about 8 departments = about 8,800 department staff-requirement sets a day. Each set has 96 intervals on a normal day, so about 845,000 (845K) interval requirements a day (8,800 x 96 = 844,800). These are derived figures for the whole client (arithmetic from the client size); a single defect needed only a few stores and a few weeks.

### 5.4 Environments

Local developer machine with an approved masked snapshot; a restricted QA environment (also used with the client snapshot and QA's standard test tenants, which carry several client configurations); the client's cloud test environment (patch plus UAT); production (deployed by the release team and cloud operations).

### 5.5 Facts about time that shape the design

1. LFSO works in time intervals. An interval is 15 minutes, so a normal day has 96.
2. A day is not always 24 hours. In the US, clocks go forward at 2:00 a.m. on the second Sunday of March and back at 2:00 a.m. on the first Sunday of November (in 2021: March 14 and November 7; in 2022: March 13). A spring day has 23 hours (92 intervals). A fall day has 25 hours (100 intervals). Arizona (America/Phoenix) does not change clocks, so it stays at 96.
3. Java's time API handles this when the zone is kept. A ZonedDateTime with a ZoneId knows the zone's rules. In a spring gap, a local time that does not exist is moved later by the gap. In a fall overlap, a local time happens twice and Java picks the earlier offset by default (withLaterOffsetAtOverlap switches it). The zone rules class tells whether a time is in a gap or overlap (getTransition and getValidOffsets). A ZoneOffset read once is a fixed number and does not follow the change.
4. An injected Clock should supply "now". The default clock hard-codes the server's zone, which cloud servers set to UTC, so "today" for a US store could be tomorrow's date in the evening.
5. Thanksgiving moves: it is the fourth Thursday of November (Nov 26, 2020; Nov 25, 2021; Nov 24, 2022). Black Friday is the day after. Matching last year by month and day mixes them up.
6. Rest between shifts is a legal rule in some places. Chicago's Fair Workweek law lets covered employees decline a shift that starts less than 10 hours after the previous day's shift ended; if they work it, they get 1.25 times pay for that shift. Private lawsuits became possible from January 2021. Seattle and Oregon also have a 10-hour rest, at 1.5 times pay, so the value is configuration per location.
7. JaCoCo counts lines from bytecode. A line counts as covered when at least one of its instructions ran, and a line can be only partly covered. Branch coverage is a separate counter for if and switch. Coverage does not prove the tests are good; mutation testing (PIT) addresses that.
8. Why not a plain local date-time (LocalDateTime) for store schedules? It has no zone and no offset, so it cannot know that a day had 23 or 25 hours, and adding hours to it only moves the clock face (adding 1 hour to 1:30 a.m. on the fall day gives 2:30 a.m., skipping the repeated hour). Use a zoned date-time (ZonedDateTime, with the store's zone ID) for store schedules and intervals, and an instant for a real point in time such as stored volume or a shift edge.

## 6. Data model

| Entity | Key fields and notes |
|---|---|
| Store configuration | Time zone (a zone ID such as America/Chicago, not a fixed offset), open hours, departments, business-day start (default midnight; configurable), schedule week start (Sunday). |
| Volume history | Actual volume per 15-minute interval, stored by instant (UTC) plus the store's zone ID, so the repeated 1 a.m. hour on a fall day stays as two separate rows and a table never relies on an index from 0 to 95. |
| Labor standards | Volume-to-people rule per department, for example 1 cashier per 25 transactions per 15 minutes. |
| Holiday calendar | Each holiday has an ID and a date per year; it already knew the date of Thanksgiving for each year. |
| Staff requirement | Per store, department and interval, a fractional number of people (for example 2.4). |
| Employee availability | A list of ranges per day (for example 8-12 and 17-22), possibly crossing midnight (22:00-06:00). |
| Shifts | Start and end instants, belonging to a business day, in a schedule week. |
| Rule configuration | Per org unit: minimum rest hours, premium multiplier, hard or soft, weight. Chicago: 10 hours at 1.25 times. Seattle and Oregon: 10 hours at 1.5 times. |
| Defect record (JIRA) | Severity (Sev 1 or Sev 2), component, "regression" label for regression defects, assignment and merge dates. |

**Time rules for storage.** Store the instant in UTC and the store's zone ID. Convert to local time only for display and for rules about local days (maximum hours per day, a holiday). UTC alone is not enough, because rules are about local days.

**Masked client snapshot.** A config export plus database tables for only the problem stores and dates. Employee names and IDs are masked consistently: the same employee has the same masked ID in every table, so one record can be followed across tables without seeing a name. It lives in a restricted QA environment or an encrypted local database and is deleted after the ticket closes. Test data in the repository is synthetic, built by test-data builders.

**Retention.** Snapshots are deleted when the ticket closes. Tests and fixtures hold no client data.

## 7. Interfaces

| Interface | Detail |
|---|---|
| Incident intake | The client's store operations or IT team logs incidents in Infor Concierge (Infor's support portal). Support sets the severity with the client and creates a JIRA defect. |
| Support interface | Support owns client contact. Developers ask Support for store IDs, dates, expected versus actual numbers and a config export, and sends back a root-cause note (RCA). |
| Volume data in | Volume rows carry an instant, or a local time with its offset, plus the store's work date. A local time with no offset is ambiguous on a fall day, so an API must reject it or require the offset. |
| Internal code contracts | The forecast and the scheduler must agree on intervals and business days. A shared contract test between them is a possible next step. |
| Outputs | Interval requirements per store and department; posted schedules to time and attendance and payroll; exports and reports (the repeated hour is shown with its offset, for example "1:00 CDT" and "1:00 CST"; day totals add all intervals, not 96). |
| Build outputs | JaCoCo XML report fed to SonarQube for coverage on new code in pull requests. |
| Auth and access | Developers never touch client production. Support and cloud operations do. Developers work on masked snapshots and in QA. |

## 8. Configuration, flags and environments

| Setting | Meaning |
|---|---|
| Store zone ID | Drives all interval and calendar math. Never the server zone. |
| Business-day start | Default midnight. The client's 24-hour stores start the day at midnight. A 4 a.m. start is supported by the same fix. |
| Schedule week start | Sunday. |
| Rounding threshold | When a fraction becomes an extra person, for example 0.3: a fraction under 0.3 does not add a person. The product owner chose the default and each client can set its own value. |
| Minimum rest and premium | Per org unit (Chicago 10 hours at 1.25 times; Seattle and Oregon 10 hours at 1.5 times). Rule can be hard or soft, with a weight. |
| Overnight-shift day rule | A shift belongs to the business day it starts on, with a configurable day start. Clients with a split-day policy need configuration. |
| Posting lead | Schedules are posted about 14 days ahead (client rule). Chicago required 10 days notice in 2021 and 14 days from July 2022. |
| Forecast lead | The weekly forecast runs about 3 weeks ahead. |
| Maintenance window | Production patches go out on Wednesdays (Oct 13, 20 and 27, 2021 were Wednesdays). |
| Holiday change freeze | The client's freeze starts about Nov 15 and runs to early January. |
| Build and test setup | Java 11, JUnit 5 (parameterized tests), Mockito, JaCoCo 0.8.7 with Maven (Maven build), SonarQube coverage gate on new code in pull requests (not a global gate, because old code would block every change). Tests run with the default zone set to UTC, and the suite was run once with an India default zone to catch hidden calls to the system clock. |
| Config is not enough for these fixes | D1, D2, D5 and D6 are bug fixes and change behavior for every client, so configuration could not hide them. |

## 9. End-to-end flows

### 9.1 Flow A: working one defect, end to end (same steps every time)

Trigger: a client incident is logged and Support sends a JIRA defect to a developer.

```
client incident (Concierge) -> Support triage and severity -> JIRA defect -> developer
 1 read ticket; ask Support for store IDs, dates, expected vs actual, config export
 2 get approved masked snapshot
 3 reproduce locally or in QA (logs, debugger, SQL on the snapshot)
 4 write a failing JUnit test with the same wrong output
 5 find root cause; write a short RCA note
 6 fix; run all tests; pull request
 7 senior engineer code review
 8 QA verifies on the snapshot; full LFSO regression suite
 9 release team builds patch; client cloud test environment
10 client UAT; production in the weekly window; Support closes the ticket
```

1. The developer reads the ticket. Input: ticket text. Output: a list of what is missing. Rule: ask Support clear, specific questions (which store, which date, what number was expected). If the ticket only says "schedules look wrong", one store, one date and the expected numbers make a small clear case. Some reports are not code bugs (a wrong labor standard is a config change); for these six the cause was code.
2. Support provides an approved masked snapshot with only the problem stores and dates. Employee names and IDs are masked consistently.
3. The developer reproduces: same store, same date, same config, same wrong number. Output compared before and after the fix, interval by interval, for forecast and requirement output.
4. The developer writes a JUnit test that fails for the same reason. This proves the real cause was found, and the test stays in the build so the bug cannot come back quietly.
5. Root cause is found and written as an RCA note: what the client saw, the cause in one or two lines, the fix, the tests added, the risk to other areas, how to verify, and the UAT steps. Support uses it to answer the client.
6. Fix is small and in shared code, one fix per pull request, with no big refactor in a defect fix. Other problems found become separate tickets. Where code needs a small change to be testable (for example one business-day rule moved into one helper because two places had their own version), that is done. Before changing legacy code, characterization tests record what it does today.
7. A senior engineer reviews the design and code, asking questions such as what about Arizona, and what about the week edge.
8. QA verifies on the snapshot and runs the full LFSO regression suite on each patch; QA's standard test tenants (several client configurations) give a before-and-after diff showing only the intended intervals changed.
9. The release team builds a patch and deploys it to the client's cloud test environment. Developers do not deploy to production.
10. The client runs UAT, then production in the maintenance window. After the change day the schedules ran with no new reports and Support closed the ticket. If a fix were wrong in production, the release team could roll back the patch, and config-based parts (for example the rounding threshold) could be changed by the client without a patch.

**Who does what at each step (role, input, output).**

| Step | Role | Input | Output |
|---|---|---|---|
| Incident | Client store operations or IT | A wrong forecast or schedule seen in a store | Incident in the support portal |
| Triage | Support | The incident | Severity (agreed with the client) and a defect ticket with store IDs, dates, expected and actual numbers, config export |
| Data | Support | Request for a snapshot | Approved masked snapshot of the problem stores and dates |
| Reproduce, test, fix | Developer | Ticket and snapshot | Failing test, fix, pull request, root-cause note |
| Behavior choice | Product owner | Written options with examples and their effect | A decision (for example the rounding default, the overnight-shift day, how to forecast the repeated hour) |
| Review | Senior engineer | Pull request | Review questions (for example what about Arizona) and approval |
| Verify | QA | Fix, snapshot, test tenants | Before-and-after diff, full regression suite result |
| Build and deploy | Release team and cloud operations | Reviewed, verified fix | Patch in the client's test environment, then production in the Wednesday window |
| Accept | Client | Patch in its test environment | UAT result |
| Close | Support | Root-cause note and UAT result | Answer to the client; ticket closed |
| Priorities and status | Engineering manager | New tickets, dates | Ranked queue; daily status for Support |

**Prioritization.** When a new ticket arrived, the open ones were re-ranked: severity first, then any date that had to be met, then the number of stores hit. When two had the same level, the one with a date came first. Usually two or three defects were open at once, because they arrived over months, and they were worked one at a time. When two tickets arrived in the same week, the other waited and Support was told when work on it would start. Support got a daily status on both. When blocked waiting for data, the team worked on tests for the next defect.

| Defect | Severity | Arrived | Date to meet | Stores hit | Order once open |
|---|---|---|---|---|---|
| D1 daylight saving intervals | Sev 1 | late Sep | Hard: live by about Oct 20, before the Nov 7 week's forecast re-run and schedule build | 24-hour stores (the newer business-day path) | 1 |
| D5 rest across week boundary | Sev 1 | Aug | No calendar date, but each posted week could create premium pay in Chicago | Stores that close late and open early | 2 |
| D2 moving holidays | Sev 2 | early Oct | Before the Thanksgiving-week forecast run (about Oct 31) and the holiday change freeze (mid-Nov) | All stores | 3 |
| D3 rounding | Sev 2 | Jul | None, but every week was over budget | Mostly small, low-volume stores | 4 |
| D6 split availability | Sev 2 | Jul | None | Stores with many part-time students | 5 |
| D4 overnight shifts | Sev 2 | Aug | None | 24-hour stores | 6 |

So July work was D3 and D6, August D5 then D4, and D1 jumped the queue when it arrived. Sev 1 was assigned even though managers could hand-edit shifts, because hand-editing every affected store every week is not a real workaround with about a thousand stores; D5 also carried legal pay risk.

Severity in general: Severity 1 means a big business impact with no real workaround; Severity 2 means a serious impact with a workaround or limited reach.

### 9.2 Flow B: the deadline chain for D1 and D2 (dates in 2021)

Trigger: the D1 ticket arrives about Sep 27, when the client's planners ran an early November forecast and saw the Nov 7 day shifted.

| Date (2021) | What happened |
|---|---|
| about Sep 27 | D1 ticket. |
| about Oct 5 | D1 fix merged after review (about 6 working days). |
| about Oct 6-8 | QA verification and the full LFSO regression suite. |
| about Oct 11-15 | Patch in the client's test environment; client UAT. |
| about Oct 17 | Normal forecast run for the Nov 7 week, still on the old code. |
| about Oct 20 | D1 patch in production (first Wednesday window after UAT; Oct 13 was too early because UAT ran to Oct 15). |
| about Oct 21 | Forecast and requirements for the Nov 7 week re-run with the fix, for the affected stores only (one week of forecasts). Planners' manual overrides were stored apart from the forecast and applied again after the run; Support told planners before the re-run. |
| about Oct 21-23 | Managers build that week's schedules. |
| about Oct 24 | Schedules for the Nov 7 week posted (14 days ahead). |
| about Oct 27 | D2 patch in production (next Wednesday window). |
| about Oct 28 | Chicago 10-day legal notice date for the Nov 7 week. |
| about Oct 31 | Forecast run for Thanksgiving week (Sun Nov 21 to Sat Nov 27) with the D2 fix. |
| Nov 7 | Daylight saving change. |
| about Nov 15 | Client holiday change freeze starts (to early January). All six fixes were already live. |

Status of each defect. Months are the ticket month. The columns "Fix merged" and "Live in production" hold recorded dates where the cell says "about" with no "by", and derived upper bounds where the cell says "by about". A derived bound is not a recorded date. The rules for the bounds: a defect takes the median of about 6 working days (about 8 calendar days) from assignment to a merged fix; the defects were worked one at a time in the ticket order; the lag from merge to production is the 15 days D1 had (merge about Oct 5, live about Oct 20), because the fix waits for QA, the client's UAT and the next Wednesday window.

| Defect | Ticket | Date to meet | Fix merged | Live in production |
|---|---|---|---|---|
| D3 rounding (worked first in July) | Jul 2021 | none | by about Jul 22 | by about Aug 6 |
| D6 split availability (worked second in July) | Jul 2021 | none | by about Jul 31 | by about Aug 15 |
| D5 rest across the week edge (worked first in August) | Aug 2021 | none | by about Aug 22 | by about Sep 6 |
| D4 overnight shifts (worked second in August) | Aug 2021 | none | by about Aug 31 | by about Sep 15 |
| D1 daylight saving | about Sep 27 | the Oct 20 window | about Oct 5 | about Oct 20 |
| D2 moving holidays | early Oct | live by about Oct 27 | about Oct 12 (derived) | about Oct 27 |

The math behind the bounds. July: D6 must be merged by Jul 31, and it needs about 8 calendar days, so it started by about Jul 23; D3 is worked before it, so D3 is merged by about Jul 22. Adding 15 days gives live by about Aug 6 for D3 and about Aug 15 for D6. August: D4 is merged by Aug 31, so D5 is merged by about Aug 22 (the same 8 days earlier); adding 15 days gives live by about Sep 6 for D5 and about Sep 15 for D4. D2: live about Oct 27 minus the 15-day lag is about Oct 12. Cross-check from the ticket side: a ticket in early Oct (about Oct 1 to 7) plus about 6 working days gives a merge between about Oct 8 and Oct 15, which agrees. Production moves only on Wednesdays, so each live date moves to the next Wednesday (Oct 13, 20 and 27 are Wednesdays).

The recorded timeline is that all six fixes were live by about Nov 15. The bounds are earlier than that, so they do not conflict with it. No source gives the exact merge or live dates of D3 to D6 or the exact merge date of D2.

What the dates mean for the schedules: the Oct 24 posting is 14 days before Nov 7, so it met both the client's 14-day rule and Chicago's 10-day notice date of about Oct 28; derived from the chain: had the D1 patch missed the Oct 20 window, the next window (Oct 27) falls after the Oct 24 posting, so the Nov 7 week would have been posted with shifted intervals. The Oct 31 forecast run for Thanksgiving week is why D2 had to be live on Oct 27. The holiday change freeze starts about Nov 15 and runs to early January; D3 to D6 had no date of their own, and all six fixes were live by about Nov 15 (the derived bounds put them live by mid-September at the latest).

Lead times: weekly forecast about 3 weeks ahead; schedules posted about 14 days ahead.

Day-start dependence: the 100-interval day is Sunday Nov 7 (day 1 of the Nov 7 week) when the business day starts at midnight, as it does for the client's 24-hour stores. With a 4 a.m. start the 2 a.m. change would fall in Saturday Nov 6's business day, in the Oct 31 week, so the deadline would have been a week earlier. The same fix works for both because it walks from this day's start to the next day's start.

Why the D1 defect surfaced in 2021: the newer interval path went live after March 14, 2021, so Nov 7, 2021 was the first time change it met. Stores on the older builder were fine, which is why D1 showed mainly in 24-hour stores.

### 9.3 Flow C: D1, daylight saving time in the interval day (Severity 1)

**Symptom.** In 24-hour stores, on the Sunday clocks changed, staff needs and shifts after 2 a.m. were one hour off. On the fall day, the last hour of the day had no requirements at all.

**Trigger.** Building the 15-minute intervals of a business day for a store.

**Old behavior (steps).**
1. The newer interval builder looked up the store's UTC offset once, at the start of the business day (midnight for these stores).
2. It made 96 fixed 15-minute steps and labeled each with that one offset.
3. On a normal day the offset never changes, so the output was right.
4. On Nov 7, 2021, Chicago is at -05:00 (CDT) at midnight and -06:00 (CST) after 2 a.m. From 2 a.m. on, every label was one hour ahead of the real local time. 96 steps cover only 24 of the day's 25 hours, so 11 p.m. to midnight was missing (midnight CDT is 05:00Z; 96 x 15 minutes ends at 05:00Z on Nov 8, which is 11 p.m. CST, while the real day ends at 06:00Z). On a spring day (for example March 13, 2022) it is the other way round: 23 real hours, so the 96 steps run an hour into Monday.
5. The forecast picks history by local time of day, so the interval that was really 1:00 a.m. CST got the 2:00 a.m. average, and shifts built from those labels were an hour off.
6. A second, smaller cause: some code called the default-zone "today" function, which uses the server's zone; cloud servers run in UTC, so "today" for a US store could be tomorrow's date in the evening.

The offset was cached as an old-style speed-up that skips a zone-rules lookup for every interval. It is right on normal days. The lesson is to keep the ZoneId, not a ZoneOffset.

**Fix (steps).**
1. Build intervals from the store's own ZoneId and its configured day start.
2. Compute the start of this business day and the start of the next business day with ZonedDateTime (a gap moves a start later).
3. Walk from start to end in 15-minute steps on the real instant time-line (plusMinutes on the zoned time), and output for each interval its start and end instants, its local time and its offset.
4. The count comes out right by itself: 92, 96 or 100 intervals.
5. Replace the default-zone "now" with an injected Clock. Production uses the UTC system clock; tests use a fixed clock (for example 2021-11-07T06:30:00Z converted to the Chicago zone gives Nov 7). At that instant the UTC date and the Chicago date are the same, so this example does not show a difference; the example in step 6 does.
6. What the old "today" did in a test. A test built with the old default-zone "today" gave the date of the machine's default zone, so the same test passed or failed depending on the laptop. Worked example: the instant 2021-11-07T04:30:00Z is 11:30 p.m. on Nov 6 in Chicago (CDT, -05:00). Input: that instant. Old code on a UTC server: "today" is Nov 7, one day too late for the store. Fixed code: a fixed Clock at that instant, converted with the Chicago zone, gives Nov 6. A store-zone clock is needed for any test of "now"; the system clock is never read in tests.

**History mapping for the extra and missing hour.** ToHA averages history by local time of day, because past days have 96 intervals. On the fall day, both 1:xx copies take the 1:xx average. This was the product owner's choice; the other option is to split the hour's volume across both copies. On the spring day the 2:xx history is dropped because those intervals do not exist that day. Actual volume is stored by instant, so on the fall day the repeated hour stays as two separate rows. When a history day was itself a change day, its two 1:xx rows were added together before averaging.

Forecast mapping steps (which step decides which history a label gets).
1. Input: store, business day, and the interval list from the builder (100 intervals on the fall day, 92 on the spring day), each with a local label and an instant.
2. The history lookup step takes each interval's local time of day (for example 1:15) and reads the average of that same time of day over the past matching weekdays. This step decides which history average a label maps to.
3. On the fall day both 1:xx copies carry the same local time of day, so both read the same 1:xx averages, interval for interval (the product owner's choice; splitting the hour is the other option). On the spring day no interval has a 2:xx label, so the 2:xx history average is simply not used.
4. Output: one requirement row per interval, so 100 rows on the fall day (the repeated hour gives 8 rows, 4 per copy, and both copies read the same 4 history averages) and 92 rows on the spring day.

Shift edges in the repeated hour. A shift edge (a manager edit or an optimizer shift at 1:30 a.m. on the fall day) is turned into an instant with the store zone. The earlier of the two 1:30s is used by default; the later one needs an explicit choice (the later-offset option). A shift edge in the spring gap (2:30 a.m.) moves to 3:30 and a test asserts no shift starts in the gap.

Volume intake steps. 1. A volume row arrives with an instant, or a local time with its offset, plus the store's work date. 2. The check rejects a local time with no offset (ambiguous on the fall day) or requires the offset. 3. The row is stored by instant plus the store's zone ID, so the two 1:30 rows are different rows. 4. The forecast reads rows by instant and groups them by local interval, so it sees 100 intervals on the fall day. Whether the real volume interface rejects an offset-less time is not recorded in any source; this describes the rule the design follows.

**Blast radius: what else assumed 96.** The team searched the forecast, requirement and schedule code for the number 96, "times 4", "24 times", fixed-size arrays and maps keyed by local time.
- Two places used fixed arrays of 96 numbers; they became lists sized from the builder.
- Maps keyed by the local label would overwrite the repeated 1:xx hour; they became maps keyed by instant.
- Exports and reports show the repeated hour with its offset. Day totals add all intervals, not 96.
- The scheduler already worked in instants for shift times, so it needed no change.
- Intervals were stored by start instant plus the store's zone, so no data migration was needed. If a table had used an index from 0 to 95, the fall day would need indexes to 99 and readers could not assume 96.
- D1 had the widest reach of the six, because other code also assumed 96 intervals a day and every place had to be found and tested over many zones and dates; D2 to D6 were each local to one step.
- Weekly math counts blocks per store and day: the fall-back week has 676 blocks (6 x 96 + 100), the spring week 668 (6 x 96 + 92), and Arizona stays at 672 (7 x 96). Anything summing a week must not assume 672.
- A 10 p.m. to 6 a.m. shift on the fall change night is really 9 hours, so shift length must use real instants (this ties D1 to D4). The same applies to pay: paid hours for that night shift come from instants, so payroll gets 9 paid hours, not 8. The dashboard side of this week is described in the dashboard project file of this folder.

**Tests.** The failing test built Nov 7 for a Chicago store and asserted 100 intervals and the right local labels; the old code gave 96, so it failed on any laptop in any default zone. A parameterized table checked the expected interval count per zone and date:

| Zone | Date | Expected intervals |
|---|---|---|
| America/Chicago | Mar 14, 2021 | 92 |
| America/Chicago | Nov 7, 2021 | 100 |
| America/Chicago | Nov 8, 2021 | 96 |
| America/New_York | Mar 13, 2022 | 92 |
| America/Los_Angeles | Nov 7, 2021 | 100 |
| America/Phoenix | Nov 7, 2021 | 96 (no daylight saving) |

More tests checked that no 2:xx interval exists on the spring day, that each 1:xx label on the fall day has two different instants, that a 4 a.m. day start works on both change days, and that the test result is the same with the build's UTC default zone and with an India default zone. To test something that happens once a year, a fixed Clock and dates in the test rows run Nov 7 any day, on every build. The same table was run against the old builder and gave 92, 96 and 100 on the right days for stores off the newer path; the before-and-after diff on test tenants also showed no change for those stores.

**How it was known to be fixed.** On the snapshot, one Chicago store and one New York store showed 100 intervals on Nov 7. Requirements lined up with actuals from last year's fall change day (Nov 1, 2020), hour by hour, including the repeated hour. QA checked that a Phoenix store stayed at 96. After Nov 7 the schedules ran with no new reports and Support closed the ticket.

**Performance.** ZonedDateTime is slightly slower than adding minutes to a number, but it runs per interval and a day has at most 100; the forecast math costs much more.

**Zone rule changes.** If a state stops daylight saving, Java reads zone rules from tz data, so updating the JDK or tz data changes behavior with no code change for code that uses a ZoneId.

```
D1 sequence (Nov 7, Chicago, midnight start)
old:  offset read once (-05:00) -> 96 steps -> labels after 2 a.m. wrong, 11 p.m. hour missing
new:  start = Nov 7 00:00 zone; end = Nov 8 00:00 zone; walk 15-minute steps on instants -> 100 intervals
```

The file continues in part 2 (flow 9.4 onward, then sections 10 to 22 and the glossary).
