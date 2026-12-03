# Interview Prep: Six LFSO Forecasting and Scheduling Defects (Infor, Jul–Nov 2021)

Resume bullet under review:

> LFSO Module: Diagnosed and resolved 6 critical scheduling/forecasting defects in the WFM LFSO module for a Fortune 500 client, expanding JUnit test coverage by 30% and reducing regression failures by 40%.

Speaker: Dharani Chinta, Associate Software Engineer, Infor (India) Pvt. Ltd, Hyderabad (Jun 2021 – May 2022). Team: Infor Workforce Management (WFM).

Read `00-overview.md` first. Names marked *(made up)* are examples. Numbers come from the numbers model (overview, section 5: N0 and N10–N14). Items marked **[CONFIRM]** need your real answer (section 8). The six defects below are a **model**: a realistic set that fits LFSO. Replace each with your real defect if you remember it, and keep the same story pattern (symptom, root cause, fix, test, proof).

Timeline in one line (Jul–Nov 2021): defects Jul–Oct, coverage work to Nov (overview section 3).

---

## SAFE MODE: say this part in the interview

Numbers match `00-overview.md` section 0.3. Rules are in overview section 0.1.
Everything below this section is background. Don't quote its numbers or stories until you confirm them.
Say the detailed causes of each defect only after you confirm them (section 8, item 1).

### Bullet (weight: High, lead story for general software roles; from overview 0.2)

*Resolved 6 critical forecasting and scheduling defects in Infor WFM's LFSO module for a Fortune 500 retailer, raising JUnit line coverage from 42% to 72% and cutting regression defects by 40%.*

Numbers to say and how to back them: overview section 0.3. Say "about" before each one.

### Safe 60-second version

"At Infor, I worked on Workforce Management. It forecasts how busy each store will be. Then it turns that into staff needs and builds schedules. The module is called LFSO: Labor Forecasting and Schedule Optimization.

A large US retail client had six critical defects in it. Some were about time. A daylight-saving bug, a holiday bug, and a bug with rest time between shifts.

**[CONFIRM the three types (overview 0.3). If unsure, say: "Mostly time and calendar edge cases in forecasting and scheduling rules." If yours differ, also change "hardest one", "ship on time" and "disagree" below.]**

For each one, I reproduced it with the client's setup, locally or in QA. I wrote a failing JUnit test first. Then I fixed the code, and a senior engineer reviewed it. QA checked it, and the client tested it before it went live.

I also added about 140 tests to the forecast and rule code. Line coverage went from about 42% to about 72%. And regression defects in LFSO dropped about 40% over the next two releases. That last one is a team number."

### Safe STAR speech (about 4 minutes)

**Situation.** "This was my first job. I joined Infor in Hyderabad in June 2021, on the Workforce Management team. The product forecasts how much work each store will have. It does this in 15-minute blocks. Then it works out how many people each department needs. Then it builds schedules that follow labor rules.

The module that does this is called LFSO. It is a large, older Java codebase. A large US retail client used it. They logged their problems in Infor's support portal. Support then sent the hardest ones to our team."

**Task.** "I was given six defects in the client's top two severity levels. My job was to find each root cause, fix it and prove the fix. Some had dates. A daylight-saving bug had to be fixed before the schedules for that week were built. The fixes also could not break anything else, and that code had few tests. A senior engineer reviewed my work. QA verified it, and Support talked to the client."

**Action.** "First, I put the open defects in order. I looked at severity, at any date we had to meet, and at how many stores were hit.

For each defect, I followed the same steps. I reproduced the problem with the client's setup, locally or in QA. Then I wrote a JUnit test that failed for the same reason. Only then did I change the code.

Most root causes were about time and edge cases. For example, code that assumed every day has the same length, or that a holiday falls on the same date every year. I moved the time code to Java's time API, with the store's own time zone.

Since the code had few tests, I added tests around each area before I touched it. I wrote small helpers to create test data. With them, a test could set up a store and a week in a few lines. I also used parameterized tests. That means one test, run with many dates and time zones."

**Result.** "All six were fixed, reviewed and accepted by the client. Line coverage of the forecast and rule code went from about 42% to about 72%. We measured it with JaCoCo, a Java tool that shows which lines the tests run. Same packages, before and after. I added about 140 tests.

Regression defects in LFSO dropped about 40% over the next two releases. That is a team number. My tests helped, and so did a review checklist for time zones and holidays."

**Lessons.**
1. "Reproduce before you fix. A failing test is the proof that you found the real cause."
2. "Time is hard. Use the time zone of the place, not the server. And test the strange days on purpose."
3. "In old code, add tests around the area first. Then change it. It makes small fixes much safer."
4. "Tests that stay in the build keep a bug from coming back. That mattered as much as the fix."

### Safe answers for the risky questions

**"Who was the client?"**
"A large US retail client. I can't name them."

**"How many stores?"**
"A large retail chain, with many stores across US time zones." Say "over a thousand stores" only if you confirm it.

**"Why do you say Fortune 500?"**
"It was a Fortune 500 retailer. I can't name them. What mattered for my work was that they had many stores, in several US time zones."

**"What does 'critical' mean?"**
"They were in the client's top two severity levels. All of them affected schedules in real stores."

**"What did the client see?"**
"Wrong schedules in real stores, mostly around time changes, holidays and rest rules. Support had the details from the client."

**"Did you find these bugs, or were they given to you?"**
"The client reported the symptoms. My part was finding the root cause and fixing it. That is what 'diagnosed' means here."

**"Why did these bugs show up then, in an old product?"**
"Bugs like these only show on rare days. A time change, a moving holiday, a week edge. Code can run for months before it meets the day that breaks it. So I tested those days on purpose." **[CONFIRM: if the client had just moved to a newer release, add: "The client had just upgraded, so newer code met these dates for the first time."]**

**"30% coverage. Is that relative?"**
"No. It is percentage points. Line coverage went from about 42% to about 72%, on the same packages. We used JaCoCo."

**"Is 72% good?"**
"For that area, it was a big step up. But coverage only shows which lines ran. It does not prove the tests check the right thing. So I focused on the risky cases: time changes, holidays and boundaries."

**"40% fewer regressions. How do you know it was you?"**
"I don't claim it was only me. It is a team number. It went from about 10 per release to about 6, over two releases. More tests and a review checklist for time zones, holidays and edge cases both helped."

**"How do you know you didn't break other clients?"**
"The fixes were in shared code, so the new tests protect every client. Each patch went through QA's regression testing before release." **[CONFIRM: say the second sentence only if you remember it.]**

**"Did all fixes ship on time?"**
"The daylight-saving fix had a hard date. Schedules for that week are built and posted ahead of time. So we planned backward from that date, and it shipped before then. I don't remember every exact date."

**"What was the hardest one?"**
"The daylight-saving one. On the day clocks go back, the day is 25 hours long. A normal day has 96 fifteen-minute blocks, and that day has 100. Code that assumed every day was the same length broke. So I looked for every place with that assumption, and tested many zones and dates."

**"Tell me about a mistake."**
"I learned to test more zones and dates before calling a fix done. Time bugs hide in the cases you don't try. Now I list the edge cases first: a time change, Arizona, a week edge, midnight."

**"Did you disagree with anyone?"**
"I prefer the root-cause fix over a patch when the bug will come back. For the daylight-saving bug, a patch for one date would break again at the next time change. So I prefer fixing how the day is built, with tests."

**"How did you work with the client?"**
"Through Infor Support. Support owned the client contact. I wrote clear notes on the cause and the fix for Support. The client tested each fix before it went live."

**"What would you do differently?"**
"I would add mutation testing, so we know the tests catch real changes. And I would build one shared time and calendar helper earlier, so every module uses the same rules."

---

## 0. Read this first: does the bullet make sense?

**Short answer: yes.** LFSO is a real Infor WFM module (Labor Forecasting and Schedule Optimization). It forecasts store demand in time intervals and builds schedules with a rule library. Edge-case bugs about time zones, holidays, rounding and rest rules are very common in this kind of product. Two parts need care: "coverage by 30%" is unclear, and "regression failures" is a vague word.

| Part of the original bullet | Real-world check | Verdict |
|---|---|---|
| "LFSO Module:" label | It repeats what the bullet says. It reads like a heading. | Drop it |
| "Diagnosed and resolved 6 critical ... defects" | Realistic for an associate: clients log incidents in Infor Concierge (Infor's support portal), Support escalates them, and developers find the root cause and fix it. Six over about four months fits a median of about 6 working days each (N11). | Realistic. Be ready to explain "diagnosed" (you found the cause; the client found the symptom). |
| "scheduling/forecasting defects" | The public solution summary says LFSO forecasts volume drivers (ToHA, regression, a newer ML model) and schedules with rules like honor availability, min/max hours per shift and minimum hours between shifts. All six model defects hit those exact areas. | Realistic |
| "for a Fortune 500 client" | You can say it without naming the client. It invites "who?". | Needs care. Answer: "a large US retail client, I can't name them." |
| "expanding JUnit test coverage by 30%" | "By 30%" could mean +30 points or ×1.3. JaCoCo reports line, branch, instruction, method and class counters, so you must also say which one. | Fix: "line coverage from 42% to 72%" |
| "reducing regression failures by 40%" | "Failures" could mean failed test runs. What you can count per release is regression **defects** (tickets with a "regression" label). It is a team number with several causes. | Fix: "regression defects", and say it is a team number |

### Facts from the docs that shape the design

1. **LFSO works in time intervals.** Forecasts become staff requirements per interval. Here an interval is 15 minutes, so a normal day has 96 (overview N0).
2. **A day is not always 24 hours.** In the US, clocks go forward at 2:00 a.m. on the second Sunday of March and back at 2:00 a.m. on the first Sunday of November. In 2021 that was March 14 and November 7. In 2022 it was March 13. A spring day has 23 hours (92 intervals). A fall day has 25 hours (100 intervals). Arizona (`America/Phoenix`) does not change clocks.
3. **Java's time API handles this if you let it.** `ZonedDateTime` with a `ZoneId` knows the zone's rules. In a gap (spring), a local time that does not exist is moved later by the gap. In an overlap (fall), a local time happens twice, and Java picks the earlier offset by default. `ZoneRules.getTransition` and `getValidOffsets` tell you when a time is in a gap or an overlap. A `ZoneOffset` read once is a fixed number. It does not follow the change.
4. **Use an injected `Clock` for "now".** The Javadoc for `ZonedDateTime.now(Clock)` says this lets tests use a different clock. `Clock.systemDefaultZone()` hard-codes the server's zone, which is what you want to avoid.
5. **Thanksgiving moves.** It is the fourth Thursday of November: November 26, 2020, November 25, 2021, and November 24, 2022. Black Friday is the day after. Matching last year by month and day mixes them up.
6. **Rest between shifts is a legal rule in some places.** Chicago's Fair Workweek law lets covered employees decline a shift that starts less than 10 hours after the previous day's shift ended. If they work it, they get 1.25 times their pay for that shift. Private lawsuits became possible from January 2021. Other places differ (for example Seattle and Oregon pay 1.5 times), so the value must be config per location.
7. **The rule library is configurable.** The Infor summary lists rules such as honor availability, minimum/maximum hours per shift, minimum hours between shifts and schedule to budget. Rules can be hard or soft, with weights. So a fix must respect config, not hard-code a value.
8. **JaCoCo counts lines from bytecode.** A line counts as covered when at least one of its bytecode instructions ran. A line can be only partly covered. Branch coverage is a separate counter for `if` and `switch`. So "line coverage" and "branch coverage" are different numbers.
9. **Coverage does not prove the tests are good.** The PIT mutation-testing docs make this point: line and branch coverage only show which code ran, not whether the tests would catch a fault.

### Suggested bullet

*Resolved 6 critical forecasting and scheduling defects in Infor WFM's LFSO module for a Fortune 500 retailer, raising JUnit line coverage from 42% to 72% and cutting regression defects by 40%.*

Why it changed (overview section 6): "by 30%" becomes a clear before → after. "Regression failures" becomes "regression defects", which you can count per release. The "LFSO Module:" label is dropped. "Diagnosed" is dropped to save space; you still explain it when asked.

No-number fallback (overview 0.2): *"...and expanded JUnit coverage of the forecast and schedule-rule code, which reduced regression defects."*

---

## 1. The 60-second version (model version: say the SAFE MODE one until you confirm)

"At Infor, I was on the Workforce Management team. Our LFSO module forecasts how busy each store will be, in 15-minute blocks. It turns that into staff needs per department. Then it builds schedules that follow labor rules.

A Fortune 500 retailer, with about 1,100 stores, had six critical defects. Two were Severity 1 and four were Severity 2. A daylight-saving bug put shifts an hour off. A holiday bug used the wrong day from last year for Thanksgiving. A rounding bug pushed schedules over budget. Overnight shifts were counted two different ways. The rest rule missed the gap between Saturday night and Sunday morning. And split availability lost the evening part.

For each one, I reproduced it on a masked copy of the client's data. I wrote a failing JUnit test, fixed it, and got a senior review. The median time was about six working days per defect.

I also added about 140 tests. Line coverage on the forecast and rule packages went from about 42% to about 72%. And LFSO regression defects dropped from about 10 to about 6 per release."

---

## 2. Main STAR speech (model version: say the SAFE MODE one until you confirm)

### Situation (about 1 minute)

"I joined Infor in Hyderabad in June 2021. It was my first full-time job. I was an Associate Software Engineer on Workforce Management, or WFM.

WFM helps big employers plan their staff. Our module was LFSO. It does four things. First, it forecasts volume drivers for each store, like sales and transactions. It uses methods like trend of historical averages, called ToHA. Second, it turns the forecast into staff needs per 15-minute interval. It uses labor standards, like one cashier for every 25 transactions. Third, it builds schedules with rules: availability, shift length, rest between shifts and budget. Fourth, the posted schedules flow to time and attendance and then payroll.

The code is large and old. It came from Workbrain, a company Infor bought in 2007. Some parts had very few tests.

One client was a Fortune 500 retailer, with about 1,100 stores and about 8 departments each. **[CONFIRM]** Their stores are in several US time zones. In mid-2021 they moved to a newer WFM release. So new code met their real store data for the first time. **[CONFIRM]** They logged incidents in Infor Concierge, Infor's support portal. Infor Support sent the hardest ones to our team in Hyderabad."

### Task (about 30 seconds)

"I was given six critical defects. Two were Severity 1 and four were Severity 2. For each one, I had to find the root cause, fix it, test it and get it shipped. Some had real dates. Schedules are posted about two weeks ahead. So a daylight-saving fix had to be live before the schedules for that week were built. The fixes also could not break anything else. A senior engineer reviewed my code. QA verified each fix. Support talked to the client. The release team shipped the patches."

### Action (about 2 minutes)

"The tickets came in over a few months. Each time a new one came, I re-ranked the open ones. Severity first, then any date we had to meet, then how many stores were hit. When the daylight-saving bug arrived, it went straight to the top. It had a hard date.

Then I used the same steps for each one. Support got a copy of the client's config and data for the problem stores, with names and IDs masked. I loaded it locally or in QA, and I reproduced the problem. I used logs, the debugger and SQL on the snapshot. I compared forecast output before and after. Then I wrote a JUnit test that failed for the same reason. Only then did I change code.

Here are the six causes in short.

One. Some newer code split the day into 15-minute blocks. It was used for 24-hour stores. It read the store's time offset once, at midnight, when their day starts. Then it added 96 steps of 15 minutes with that one offset. On the day clocks change, the offset changes at 2 a.m. So every block after 2 a.m. had the wrong local time. I rebuilt it with `ZonedDateTime` and the store's `ZoneId`.

Two. The holiday step found last year's Thanksgiving by month and day. In 2020 it was November 26, in 2021 November 25. So it used the wrong day from last year. I changed it to match by holiday ID, resolved for each year.

Three. The code rounded up each interval's staff need before adding them up. That added about 8% to required hours in small stores. Schedules went over budget. I kept the fractions and rounded once.

Four. An overnight shift was counted on one day for one check and split across two days for another. I made one rule: a shift belongs to the business day it starts on. Every check now uses it.

Five. The rest check only looked inside one schedule week. A Saturday close and a Sunday open had only 8 hours between them. I loaded the previous week's late shifts into the check.

Six. Availability with two ranges in a day kept only the first one. So students who could work evenings were never offered evening shifts. I changed it to a list of ranges and merged them, even across midnight.

Because the code had few tests, I wrote characterization tests first. These record what the code does today, so I would notice any change I did not mean. I wrote small helpers to create test data. I used parameterized tests for zones and dates."

### Result (about 1 minute)

"All six were fixed and accepted by the client after their testing. The median was about six working days from assignment to merged fix. The daylight-saving fix was live around October 20. Then the forecast for the November 7 week was re-run, before managers built those schedules.

I added about 140 JUnit tests. Line coverage of the forecast and schedule-rule packages went from about 42% in July to about 72% in November. That is JaCoCo, on the same packages.

Regression defects in LFSO went from about 10 per release to about 6. We compared two releases before and two after. That is about 40% fewer. It is a team number. The new tests helped, and so did a review checklist for time zones, holidays and boundaries."

### Lessons learned (about 40 seconds)

1. "**Reproduce first.** A failing test proves you found the real cause, not just a symptom."
2. "**Time is local to the store.** Use the store's zone rules, not one offset and not the server's zone. And test the strange days on purpose: daylight-saving days, holidays, week edges and midnight."
3. "**Protect old code before you change it.** Characterization tests made small fixes safe."
4. "**One rule, one place.** Two bugs came from two parts of the code using different rules for the same idea. Shared helpers prevent that."
5. "**Coverage is a tool, not the goal.** I aimed tests at risky cases, not at the percentage."

---

## 3. Deep-dive notes (use these when they ask for more)

### 3.1 The LFSO flow, step by step

```
POS / ERP volume data (sales, transactions) per store, per 15-min interval
   │
   ▼
1. Forecast (per store, per volume driver)
   ToHA: average of the same weekday over past weeks, by local time of day,
         adjusted by recent trend
   + holiday / event lift from the holiday calendar                 <── D2 (moving holidays)
   (newer option: ML model, one model per store driver)
   │
   ▼
2. Interval builder: store-local business day → 15-min intervals    <── D1 (DST: 92 / 96 / 100)
   │
   ▼
3. Staff requirements = volume ÷ labor standard, per interval, per department
   e.g. 1 cashier per 25 transactions per 15 min → 2.4 cashiers      <── D3 (rounding)
   │
   ▼
4. Schedule optimization (staff groups + rule library)
   honor availability                                              <── D6 (split availability)
   min/max hours per shift, daily/weekly max hours                  <── D4 (overnight shifts)
   minimum hours between shifts                                     <── D5 (week boundary)
   schedule to budget
   │
   ▼
5. Posted schedule (about 2 weeks ahead) → time and attendance → payroll
```

Scale (overview N0, background only): about 1,100 stores × about 2 volume drivers = about 2,200 store-driver forecasts a day. Those feed about 1,100 × 8 = about 8,800 department staff-requirement sets a day. Each set has 96 intervals on a normal day, so about 845,000 interval requirements a day (8,800 × 96 = 844,800).

### 3.2 Why these bugs showed up in 2021 (model) [CONFIRM]

An interviewer will ask: "How does a DST bug survive in a 15-year-old product?" The model answer:

- **The client moved to a newer WFM release in mid-2021.** Several defects lived in code that came with it, so they met real store data, and rare dates, for the first time. **[CONFIRM]**
- **D1:** the newer release added a configurable business-day start, with its own interval builder. The client used it for its 24-hour stores, with the day starting at midnight. **[CONFIRM the start time.]** So the 100-interval day was Sunday Nov 7, the first day of the Nov 7 week, and the deadline chain in 3.5 holds. The path went live after March 14, 2021, so November 7, 2021 was the first time change it met. Stores on the older builder were fine. That is why D1 showed mainly in 24-hour stores. **[CONFIRM]** (A store with a 4 a.m. start is handled by the same fix, but it is not part of the deadline story. See O3.)
- **D2:** 2021 was the first year the client used the automatic "same holiday last year" lift. Before, planners entered holiday overrides by hand. Fixed-date holidays like July 4 worked, so nobody saw it until the Thanksgiving forecast. **[CONFIRM]**
- **D5:** Chicago's rest rule has applied since July 2020, and the client had it on. The mid-2021 release moved the rest check into the newer rule engine, which only saw the week being built. **[CONFIRM]** Fallback: "In 2021 the client turned the rule on for more locations, so more stores met the week edge."
- **D3, D4, D6:** came with the upgrade too (new requirement totals, the new business-day path, a new availability import). **[CONFIRM which]**

Safe fallback: "Bugs like these only show on rare days. Code can run for months before it meets the day that breaks it."

### 3.3 How I worked each defect (same steps every time)

```
Concierge incident (client) ──> Infor Support (triage, severity) ──> JIRA defect ──> me
   1. Read the ticket. Ask Support for: store IDs, dates, expected vs actual, config export.
   2. Get an approved, anonymized snapshot (config + data for the problem stores). PII masked.
   3. Reproduce locally or in QA. Logs, debugger, SQL on the snapshot.
   4. Write a failing JUnit test that shows the same wrong output.
   5. Find the root cause. Write a short RCA note (cause, fix, risk, tests).
   6. Fix. Run all tests. Pull request.
   7. Senior engineer code review.
   8. QA verifies on the snapshot and runs the full LFSO regression suite.
   9. Release team builds the patch. Deploy to the client's cloud test environment.
  10. Client UAT (user acceptance testing). Then production. Close the ticket.
```

"Reproduce" here means: the same store, the same date, the same config, and the same wrong number. I compared the forecast and requirement outputs before and after the fix, interval by interval.

Masked IDs stayed consistent: the same employee got the same masked ID in every table. So I could follow one record across tables without seeing a name **[CONFIRM]**.

### 3.4 How I prioritized the six (model order) [CONFIRM]

| Defect | Severity | Arrived | Date to meet | Stores hit | Order once open |
|---|---|---|---|---|---|
| D1 DST intervals | Sev 1 | late Sep | Hard: live by ~Oct 20, before the Nov 7 week's forecast re-run and schedule build | 24-hour stores (the new business-day path) | 1 |
| D5 Rest across week boundary | Sev 1 | Aug | No calendar date, but each posted week could create premium pay in Chicago | Stores that close late and open early | 2 |
| D2 Moving holidays | Sev 2 | early Oct | Before the Thanksgiving week forecast run (~Oct 31) and the holiday change freeze (mid-Nov) | All stores | 3 |
| D3 Rounding | Sev 2 | Jul | None, but every week was over budget | Mostly small, low-volume stores | 4 |
| D6 Split availability | Sev 2 | Jul | None | Stores with many part-time students | 5 |
| D4 Overnight shifts | Sev 2 | Aug | None | 24-hour stores | 6 |

The rule was simple. Severity first. Then a hard date. Then how many stores. When two had the same level, I took the one with a date. So in July I worked D3 and D6, in August D5 then D4, and D1 jumped the queue when it came in.

**Why Sev 1 if managers could edit shifts by hand?** With about a thousand stores, hand-editing every affected store each week is not a real workaround. D5 also carried legal pay risk.

### 3.5 Deadline order (model) [CONFIRM]

Lead times: the weekly forecast runs about 3 weeks ahead. Schedules are posted about 14 days ahead (the client's rule). Chicago's legal minimum in 2021 was 10 days.

| Date (2021) | What happened |
|---|---|
| ~Sep 27 | D1 ticket. The client's planners ran an early November forecast and saw the Nov 7 day shifted. |
| ~Oct 5 | D1 fix merged after review (~6 working days). |
| ~Oct 6–8 | QA verification and the full LFSO regression suite. |
| ~Oct 11–15 | Patch in the client's test environment; client UAT. |
| ~Oct 17 | Normal forecast run for the Nov 7 week. Still the old code. |
| **~Oct 20** | **D1 patch in production.** |
| ~Oct 21 | Forecast and requirements for the Nov 7 week re-run with the fix. |
| ~Oct 21–23 | Managers build that week's schedules. |
| ~Oct 24 | Schedules for the Nov 7 week posted (14 days ahead). |
| ~Oct 27 | D2 patch in production. |
| ~Oct 28 | Chicago 10-day legal notice date for the Nov 7 week. |
| ~Oct 31 | Forecast run for Thanksgiving week (Sun Nov 21 – Sat Nov 27), with the D2 fix. |
| Nov 7 | DST change. |
| ~Nov 15 | Client holiday change freeze starts (to early Jan). All six fixes were already live. |

**Why Oct 20, not right after UAT?** Patches go to production in the client's weekly maintenance window, on Wednesdays **[CONFIRM]**. Oct 13 was too early, because UAT ran to Oct 15. So Oct 20 was the first window after UAT. We knew the Oct 17 run would use the old code, so the Oct 21 re-run was planned. It was cheap: one week of forecasts, for the affected stores only. D2 went out in the next window, Wed Oct 27.

Safe fallback: "It shipped before that week's schedules were built."

### 3.6 D1: Daylight saving time (Sev 1)

**Symptom.** In 24-hour stores, on the Sunday clocks changed, staff needs and shifts after 2 a.m. were one hour off. On the fall day, the last hour of the day had no requirements at all.

**Root cause.** The new interval builder looked up the store's UTC offset once, at the start of the business day (midnight for these stores **[CONFIRM]**). Then it made 96 fixed 15-minute steps and labeled each with that one offset. On a normal day the offset never changes, so the output was right. On Nov 7, 2021, Chicago is at −05:00 (CDT) at midnight and −06:00 (CST) after 2 a.m. So from 2 a.m. on, every label was one hour ahead of the real local time. And 96 steps covered only 24 of the day's 25 hours, so 11 p.m.–midnight was missing. On a spring day (for example Mar 13, 2022), it is the other way round: 23 real hours, so the 96 steps run an hour into Monday.

```java
// Old code (sketch). Right on every day without a time change.
// dayStart comes from config: midnight for the client's 24-hour stores [CONFIRM]
ZonedDateTime start = businessDay.atTime(dayStart).atZone(storeZone);
ZoneOffset offset = start.getOffset();                   // read once
for (int i = 0; i < 96; i++) {
    Instant t = start.toInstant().plusSeconds(900L * i);
    LocalTime label = t.atOffset(offset).toLocalTime();  // wrong after 2 a.m. on change days
    ...
}
```

The forecast picks history by local time of day. So the interval that was really 1:00 a.m. CST got the 2:00 a.m. average. Shifts built from those labels were an hour off.

A second, smaller part: some code called `LocalDate.now()`, which uses the server's default zone. Cloud servers run in UTC. So "today" for a US store could be tomorrow's date in the evening. I fixed that with an injected `Clock`.

**Fix.** Build intervals from the store's own `ZoneId` and its configured day start. Walk from the start of this business day to the start of the next one, on the real time-line. The count then comes out right by itself.

```java
// IntervalBuilder (made up). Java 11.
public List<Interval> build(LocalDate businessDay, LocalTime dayStart, ZoneId storeZone) {
    ZonedDateTime start = ZonedDateTime.of(businessDay, dayStart, storeZone);         // a gap moves it later
    ZonedDateTime end = ZonedDateTime.of(businessDay.plusDays(1), dayStart, storeZone);
    List<Interval> out = new ArrayList<>(100);
    for (ZonedDateTime t = start; t.isBefore(end); t = t.plusMinutes(15)) {           // instant time-line
        out.add(new Interval(t.toInstant(), t.plusMinutes(15).toInstant(), t.toLocalTime(), t.getOffset()));
    }
    return out; // 92, 96 or 100 intervals
}
```

```java
// "now": production uses Clock.systemUTC(); tests use a fixed clock
Clock clock = Clock.fixed(Instant.parse("2021-11-07T06:30:00Z"), ZoneOffset.UTC);
LocalDate storeToday = LocalDate.now(clock.withZone(ZoneId.of("America/Chicago")));  // Nov 7
```

**History mapping for the extra and missing hour.** ToHA averages history by local time of day, because past days have 96 intervals. On the fall day, both 1:xx copies take the 1:xx average. That was the product owner's choice; the other option is to split the hour's volume across both copies. On the spring day, the 2:xx history is dropped, because those intervals don't exist that day. Actual volume is stored by instant, so on the fall day the repeated hour stays as two separate rows. When a history day was itself a change day, its two 1:xx rows were added together before averaging **[CONFIRM]**.

**Blast radius: what else assumed 96?** After the builder, I searched the forecast, requirement and schedule code for `96`, `* 4`, `24 *`, fixed-size arrays and maps keyed by `LocalTime`.

- Two places used fixed `double[96]` arrays **[CONFIRM]**. I changed them to lists sized from the builder.
- Maps keyed by the local label would overwrite the repeated 1:xx hour. They became maps keyed by instant.
- Exports and reports show the repeated hour with its offset, for example "1:00 CDT" and "1:00 CST". Day totals add all intervals, not 96.
- The scheduler already worked in instants for shift times, so it needed no change **[CONFIRM]**.

**Test.** The failing test came first. It built Nov 7 for a Chicago store and asserted 100 intervals and the right local labels. The old code gave 96, so it failed on any laptop, in any default zone. Then the table:

```java
@ParameterizedTest(name = "{0} on {1} has {2} intervals")
@MethodSource
void intervalsPerDay(String zone, LocalDate day, int expected) {
    assertEquals(expected, builder.build(day, LocalTime.MIDNIGHT, ZoneId.of(zone)).size());
}

static Stream<Arguments> intervalsPerDay() {
    return Stream.of(
        arguments("America/Chicago",     LocalDate.of(2021, 3, 14), 92),
        arguments("America/Chicago",     LocalDate.of(2021, 11, 7), 100),
        arguments("America/Chicago",     LocalDate.of(2021, 11, 8), 96),
        arguments("America/New_York",    LocalDate.of(2022, 3, 13), 92),
        arguments("America/Los_Angeles", LocalDate.of(2021, 11, 7), 100),
        arguments("America/Phoenix",     LocalDate.of(2021, 11, 7), 96)); // Arizona: no DST
}
```

More tests checked that no 2:xx interval exists on the spring day, that each 1:xx label on the fall day has two different instants, and that a 4 a.m. day start works on both change days. The build ran tests with `-Duser.timezone=UTC` **[CONFIRM]**, and I ran the suite once with an India default zone to catch hidden `now()` calls **[CONFIRM]**.

**How I knew it was fixed.** On the snapshot, one Chicago store and one New York store showed 100 intervals on Nov 7. The requirements lined up with actuals from last year's fall change day (Nov 1, 2020), hour by hour, including the repeated hour. QA also checked that a Phoenix store stayed at 96. After Nov 7 the schedules ran with no new reports, and Support closed the ticket **[CONFIRM]**.

**Deadline.** See 3.5. Schedules for the Nov 7 week were posted about 14 days ahead (the client's rule **[CONFIRM]**; Chicago required 10 days in 2021, rising to 14 days from July 2022). So the fix had to be live by about Oct 20, and the forecast for that week was re-run after it.

### 3.7 D2: Moving holidays in the ToHA history (Sev 2)

**Symptom.** In the early Thanksgiving week forecast, Thursday Nov 25, 2021 looked like a normal Thursday, with no holiday pattern. Black Friday looked off as well.

**Root cause.** ToHA uses "same holiday last year" to shape a holiday day. The holiday step found last year's holiday by month and day (`MM-dd`). Thanksgiving 2020 was Nov 26. So for Nov 25, 2021, the code looked at Nov 25, 2020: the Wednesday before Thanksgiving, which has a different pattern. It did not tag Nov 25, 2021 as a holiday, so the real holiday got no lift.

**Fix.** Match by holiday ID, not date. The holiday calendar already had each holiday's date per year. So "Thanksgiving last year" became `holidayCalendar.dateOf(THANKSGIVING, year - 1)`.

```java
// HolidayHistoryResolver (made up)
Optional<LocalDate> lastYear(Holiday h, int year) {
    return holidayCalendar.dateOf(h.id(), year - 1); // Nov 26, 2020 for year 2021
}
```

The same lookup also chose which past days count as holidays, so that was fixed in one place. Fixed-date holidays (like July 4) still work, because their ID maps to the same `MM-dd` each year.

**Why use 2020, a COVID year?** The fix is about which day is matched. How much 2020 counts, and outlier handling, are forecast settings the forecast team owns.

**Test.** Parameterized over 2020, 2021 and 2022 Thanksgiving and Black Friday, plus July 4 as a fixed-date check. Asserted that last year's holiday date is the right one, and that the holiday is tagged in the year being forecast.

**How I knew it was fixed.** On the snapshot, the 2021 Thanksgiving forecast now used the 2020 Thanksgiving pattern, and the holiday lift was applied.

### 3.8 D3: Rounding staff requirements (Sev 2)

**Symptom.** Small stores were "over budget" every week. Required hours looked higher than the forecast justified.

**Root cause.** A staff requirement per interval is a fraction, like 2.4 cashiers. The code rounded up each interval first (`Math.ceil`), then summed to get daily required hours. Rounding up adds about half a person per interval on average, whatever the size. That is a lot next to 2.4, and little next to 20.4. A classic version of the same bug: a `double` like 2.0000000004 is rounded up to 3.

**Worked example (model, low-volume department, 14 open hours = 56 intervals).**

| | Intervals | True need each | Rounded each | True person-intervals | Rounded person-intervals |
|---|---|---|---|---|---|
| Fixed minimum (2 people) | 30 | 2.0 | 2 | 60 | 60 |
| Variable part | 26 | each between 2.1 and 2.9, average 2.6 | 3 | 67.6 | 78 |
| Total | 56 | | | 127.6 → 31.9 h | 138 → 34.5 h |

34.5 ÷ 31.9 = 1.08, so about 8% more required hours. In big stores, the extra half person is a smaller share, so the effect was smaller.

**"You can't schedule 0.4 of a person."** True. Shifts still cover whole people. The bug was in the required-hours and budget figure, which was inflated before any shift was built. The fix keeps fractions through the sum and rounds once, when building shifts, with a configurable threshold. For example, with a 0.3 threshold, a fraction under 0.3 does not add a person. **[CONFIRM the real threshold.]** The over-budget gap shrank. It did not disappear, because whole-person shifts still add some hours.

**double vs BigDecimal.** Summing many `double` values can give 31.899999. The code then compared it to a budget with `>`. I used `BigDecimal` for the sums that are compared to the budget, built with `BigDecimal.valueOf(d)`, not `new BigDecimal(d)`. The `new BigDecimal(double)` form keeps the binary error (0.1 becomes 0.1000000000000000055...). Where `double` stayed (the forecast math), comparisons used a small tolerance.

```java
static final BigDecimal QUARTER_HOUR = new BigDecimal("0.25");
BigDecimal requiredHours = reqs.stream()
        .map(r -> BigDecimal.valueOf(r.staff()).multiply(QUARTER_HOUR))
        .reduce(BigDecimal.ZERO, BigDecimal::add)
        .setScale(2, RoundingMode.HALF_UP); // round once, at the end
```

**Test.** The table above as a test, plus a store with whole-number needs (no change expected), a 2.0000000004 case, and a budget-boundary case.

### 3.9 D4: Overnight shifts in 24-hour stores (Sev 2)

**Symptom.** In 24-hour stores, at the week edge, the daily view and the weekly total disagreed. Some employees went over weekly max hours with no warning, because 6 hours of a Saturday-night shift fell into the next week's total. Others got a weekly warning for hours that belonged to the other week.

**Root cause.** A 10 p.m.–6 a.m. shift was handled two ways. The daily max-hours check put all 8 hours on the start day. The daily totals (used by the weekly check) split it: 2 hours on day 1 and 6 hours on day 2. So for a Saturday 10 p.m.–6 a.m. shift, the weekly check put 2 hours in this week and 6 in the next, while the daily view showed all 8 on Saturday. Each week's total was wrong in a different way.

**Fix.** One business-day rule, in one helper. A shift belongs to the business day it starts on, with a configurable day start (default midnight). Every check calls the same helper.

```java
// BusinessDayRule (made up)
LocalDate businessDayOf(ZonedDateTime shiftStart, LocalTime dayStart) {
    LocalDate d = shiftStart.toLocalDate();
    return shiftStart.toLocalTime().isBefore(dayStart) ? d.minusDays(1) : d;
}
```

Shift length was computed with `Duration.between(startInstant, endInstant)`. So a night shift on the fall DST night is 9 hours, not 8. That linked D4 to D1.

**Test.** A 10 p.m.–6 a.m. shift on Saturday at the week edge, on a normal night and on the DST nights, with daily and weekly checks asserted together.

### 3.10 D5: Minimum hours between shifts across the week boundary (Sev 1)

**Symptom.** The optimizer gave some employees a Sunday 7 a.m. opening shift after a Saturday close that ended at 11 p.m. That is 8 hours of rest. The client's rule needs 10 hours (and Chicago's law pays 1.25 times for such a shift).

**Root cause.** The rule only looked at shifts inside the schedule week being built. The schedule week started on Sunday **[CONFIRM]**. Saturday's shift was in the previous, already posted week, so the rule never saw it.

**Fix.** Load the previous week's shifts that start before the week start and end at or after (week start − minimum rest) into the rule context. Then compare each one with the employee's first shift of the new week. Any shift that ends earlier than that cannot break the rule, because the first new shift starts at or after the week start. The upper bound is on the *start*, not the end: by D4's start-day rule, a Saturday 6 p.m.–2 a.m. shift belongs to Saturday but ends at 2 a.m. Sunday, after the week start. A query that stops at "ends before week start" would drop exactly that shift. Compare instants, so DST nights are measured right.

```java
// MinHoursBetweenShiftsRule (made up). weekStart is an Instant.
// Previous-week shifts: start < weekStart AND end >= weekStart - minRest.
// This includes shifts that run past weekStart (Sat 6 p.m. - Sun 2 a.m.).
List<Shift> context = shiftRepo.findPrevWeekShiftsEndingAfter(employeeId,
        weekStart.minus(minRest), weekStart);
// Compare with the employee's first shift of the new week (starts at or after weekStart).
boolean edgeViolation = firstShiftOfWeek.isPresent() && context.stream()
        .anyMatch(prev -> violates(prev, firstShiftOfWeek.get(), minRest));

// Helper method in the same class:
boolean violates(Shift prev, Shift next, Duration minRest) {
    return Duration.between(prev.endInstant(), next.startInstant()).compareTo(minRest) < 0;
}
```

- **Both directions and edits.** The same check runs when a posted schedule is edited (for example a swap), and it also looks forward into the next week if that week is already built.
- **Config per location.** Minimum rest and the premium came from rule config per org unit, not code: Chicago 10 hours at 1.25 times, Seattle and Oregon 10 hours at 1.5 times **[CONFIRM]**. The rule stayed hard or soft, with a weight, as in Infor's rule library.
- **Employee requests.** If the employee asked for the shift, the law treats it differently. That stayed a business decision, not code.

**Test.** Saturday 3–11 p.m. + Sunday 7 a.m. = violation. Saturday ends 9 p.m. = OK (exactly 10 hours is not a violation). A Saturday 6 p.m.–2 a.m. shift + Sunday 10 a.m. = violation (8 hours). That test also asserts the query returns the Saturday 6 p.m.–2 a.m. shift, and does not return a Saturday shift that ended at 1 p.m. Same case across the Nov 7 DST night, where 11 p.m. to 7 a.m. is really 9 hours.

### 3.11 D6: Split availability (Sev 2)

**Symptom.** Evenings were understaffed in some stores. Students who could work evenings were never scheduled then.

**Root cause.** Availability for a day can have several ranges, but the loader kept only the first one. So "8–12 and 17–22" became "8–12".

**Availability vs shifts across midnight.** These are two different things. D4 is about a *shift* that crosses midnight: which day its hours count on. D6 is about *availability* ranges, which can also cross midnight (a night worker free 22:00–06:00). If you store availability as clock times per day, a 22:00–06:00 range must be cut at midnight. Then a 22:00–06:00 shift fits neither piece. So the fix models availability on the week's time-line.

**Fix.** Turn each range into minutes from the start of the schedule week (local clock time), as start and end. A range that crosses midnight just has a larger end. Sort and merge overlaps or touching ranges. A shift fits if it is fully inside one merged range. Real shift length still comes from instants (D4).

```java
// AvailabilityMerger (made up). Minutes from week start, local clock. Java 11, no records.
static final class Range {
    final int start, end;
    Range(int start, int end) { this.start = start; this.end = end; }
}

List<Range> merge(List<Range> in) {
    List<Range> sorted = new ArrayList<>(in);
    sorted.sort(Comparator.comparingInt(r -> r.start));
    List<Range> out = new ArrayList<>();
    for (Range r : sorted) {
        Range last = out.isEmpty() ? null : out.get(out.size() - 1);
        if (last != null && r.start <= last.end) {
            out.set(out.size() - 1, new Range(last.start, Math.max(last.end, r.end)));
        } else {
            out.add(r);
        }
    }
    return out;
}

boolean fits(Range shift, List<Range> merged) {
    return merged.stream().anyMatch(a -> a.start <= shift.start && shift.end <= a.end);
}
```

Across the week edge: when building a week, the loader also reads the previous week's Saturday ranges, shifted by −10,080 minutes (one week). So last week's Saturday 22:00–06:00 range covers this week's Sunday 00:00–06:00 (minutes −120 to 360), and a Sunday 2 a.m. shift can fit.

**Test.** Two ranges, overlapping ranges, touching ranges, one range, no ranges, an overnight range with an overnight shift (fits), an overnight shift with only an evening range (does not fit), and a Sunday 2 a.m. shift covered by last week's Saturday-night range (fits).

### 3.12 Coverage work (N12, N13)

- **Scope.** JaCoCo line coverage on two LFSO packages: forecast and schedule rules, for example `com.infor.wfm.lfso.forecast` and `com.infor.wfm.lfso.schedule.rules` *(made up)*. Same packages before and after. Not all of LFSO, and not all of WFM.
- **Numbers.** About 42% (July 2021) to about 72% (November 2021) = +30 percentage points. About 140 new JUnit 5 tests.
- **Why 140 tests can move 30 points.** Line coverage is a share of the lines in those two packages, so the jump depends on their size. I don't remember the line count, and I won't guess one; it is in the JaCoCo report. Two things made it plausible. First, characterization tests run a whole legacy method end to end, like a full ToHA baseline or a full rule check, so one test covers many lines. Second, the builders made each test cheap to write. **Characterization tests gave most of the line jump. The edge-case tests gave most of the bug value.**
- **What the tests were.**
  - Characterization tests on legacy code before each change: run today's code on a fixed input, save the output, assert it stays the same unless the change is intended.
  - `@ParameterizedTest` with `@MethodSource` for zones, dates and holidays (JUnit 5.7/5.8; the APIs are the same).
  - Test-data builders: `LfsoTestDataBuilder` *(made up)*, so `aStore().inZone("America/Chicago").withDepartment("FRONT_END").withWeek(2021, 11, 7).build()` sets up a test in one line.
  - A fixed `Clock` instead of the system clock.
  - Mockito for repositories (database reads), so the tests ran in milliseconds without a database. Where legacy code called a static DAO or a singleton, I added a small seam: a repository interface with the old call behind it. Mockito's inline mock maker (3.4+) can mock statics, but I used it only where a seam was too big a change **[CONFIRM]**.
- **Branch coverage.** Lower than line coverage, mostly in the rule engine's hard and soft paths **[CONFIRM the number]**.
- **Gate.** SonarQube coverage on new code in pull requests **[CONFIRM]**. JaCoCo XML report fed to SonarQube.

```xml
<!-- pom.xml (sketch; Maven + JaCoCo 0.8.7) [CONFIRM the real build tool] -->
<plugin>
  <groupId>org.jacoco</groupId>
  <artifactId>jacoco-maven-plugin</artifactId>
  <version>0.8.7</version>
  <executions>
    <execution><goals><goal>prepare-agent</goal></goals></execution>
    <execution><id>report</id><phase>verify</phase><goals><goal>report</goal></goals></execution>
  </executions>
</plugin>
```

- **Limits.** Coverage shows which lines ran. It does not prove the asserts are right. A test with no assert can raise coverage. So I aimed tests at the risky cases first. Mutation testing (PIT) would be the next step: it changes the code on purpose and checks that some test fails.

### 3.13 Regression defects (N14)

- **Definition.** A regression defect is a change that broke something that worked before. Found in QA regression or in client testing. Counted in JIRA with a "regression" label, LFSO component only.
- **Numbers.** About 10 per quarterly release (two releases before the work, early and mid 2021) to about 6 (two releases after, Dec 2021 and Mar 2022). That is −40%. Client testing for both "after" releases closed before May 2022 **[CONFIRM]**.
- **Causes (team).** More tests in the risky areas. A review checklist: "Did you test a DST day, a moving holiday, a week edge, midnight, an overnight shift?". I wrote the first draft of the checklist **[CONFIRM]**. The PR build already ran unit tests before July **[CONFIRM]**, so it is not a cause of the drop.
- **Honest limit.** Two releases on each side is a small sample. Normal noise at about 10 a release is about ±3 (√10 ≈ 3.2). So the drop is directional. Release size was similar on both sides **[CONFIRM, for example regressions per 100 merged PRs]**. I say "about 40%", call it a team number, and stop.

### 3.14 Data safety

- The client's data contains employee names, IDs, availability and pay rates. That is PII (personal data).
- We never used raw production data on a laptop. Support requested an approved snapshot. Names and IDs were masked, the same way in every table. Only the problem stores and dates were included. It lived in a restricted QA environment or an encrypted local database, and was deleted after the ticket closed **[CONFIRM the real process]**.
- Test data in the repo was synthetic, made by the builders. No client data in tests or in commit messages. RCA notes used store numbers, not employee names.

### 3.15 Releases, deploy and other clients

- I did not deploy to production. The release team built patches. Patches went to the client's cloud test environment first, then the client ran UAT, then production.
- **D1, D2, D5 and D6 change behavior for every client.** They were bug fixes, so they could not hide behind config. To show they did not break other clients:
  - The new tests stay in the shared build, so they run for every client's build.
  - Characterization tests plus a before/after diff of forecast and requirement output on QA's standard test tenants (several client configs). Only the intended intervals changed: DST days, holiday days, week edges.
  - QA ran the full LFSO regression suite on each patch.
  - Each fix was merged to the mainline release, not only to the client's patch branch. The next release notes listed the behavior change. **[CONFIRM backports to other supported versions]**
- D3 and D4 had a real business choice inside them (the rounding threshold, the business-day start). The product owner chose the defaults, and each client could set its own value in config **[CONFIRM]**.

---

## 4. Question bank with spoken answers

> **Safe mode:** concept answers here (what LFSO is, how ToHA works, how DST works in Java, why coverage has limits) are safe. Any answer with **[CONFIRM]**, an exact count beyond overview 0.3, or a story about a specific event is not safe yet. For those, use the SAFE MODE answers at the top of this file. Question IDs here (A1, T11, P5...) are question numbers, not the overview's N-ids or the defects D1–D6. The testing group uses T1–T11 so it does not clash with the defect names.

### A. Basics

**A1. What is Infor WFM?**
"It is Infor's workforce management product. It helps large employers plan staff. It forecasts work, builds schedules, tracks time and attendance, and sends worked hours to payroll. It came from Workbrain, which Infor bought in 2007."

**A2. What is LFSO, in simple words?**
"Labor Forecasting and Schedule Optimization. It predicts how busy each store will be, in 15-minute blocks. It turns that into how many people each department needs. Then it builds shifts that cover those needs and follow the rules."

**A3. What is a volume driver?**
"The thing that creates work. For a cashier, it is transactions. For a stock team, it might be cases delivered. LFSO forecasts each driver per store, and the staff need comes from the drivers."

**A4. What is a labor standard?**
"A rule that turns volume into people. For example, one cashier for every 25 transactions in 15 minutes. So 60 transactions means 2.4 cashiers."

**A5. What is ToHA?**
"Trend of historical averages. You take the same weekday over the past few weeks and average it, block by block, by local time of day. Then you adjust it by the recent trend, and for holidays and events. It is simple and easy to explain, which is why many clients still used it."

**A6. Did LFSO use machine learning?**
"Infor's newer forecasting has an ML option. It uses a neural network, one model per store driver, and forecasts a day at a time. The defects I worked on were in the classic path: ToHA, intervals and the schedule rules."

**A7. What does 'schedule optimization' mean here?**
"Assigning shifts to employees. The goal is to cover each interval's need, keep the rules, and stay inside budget. Rules include availability, shift length, rest between shifts and budget. Some rules are hard, some are soft with a weight."

**A8. What was your role?**
"I was an Associate Software Engineer, my first job. For these six defects, I did the root cause, the fix and the tests. A senior engineer reviewed. QA verified. Support talked to the client. The release team shipped."

### B. The six defects (deep dives)

**B1. Walk me through the daylight-saving defect.**
"A newer interval builder read the store's UTC offset once, at local midnight. Then it made 96 steps of 15 minutes with that one offset. On a normal day that is right. On the day clocks go back, the offset changes at 2 a.m., and the day has 100 blocks. So every block after 2 a.m. had the wrong local time, and the last hour was missing. I rebuilt it with `ZonedDateTime` and the store's `ZoneId`. It walks from this day's start to the next day's start, and gives 92, 96 or 100 blocks by itself."

**B2. How did you test the DST fix?**
"Parameterized JUnit tests. Each row was a zone, a date and the expected interval count. Chicago and New York on both 2021 change days and the 2022 spring day. A normal day. And Phoenix, which does not change clocks. I also checked that the repeated 1 a.m. hour had two different instants."

**B3. Why was the DST fix a deadline?**
"Schedules are posted about two weeks ahead. So schedules for the week of November 7 were built in late October. The fix went live around October 20. Then we re-ran the forecast for that week, before managers built the schedules." **[CONFIRM exact dates; safe: "before the schedules for that week were built".]**

**B4. Explain the holiday defect.**
"ToHA uses last year's holiday to shape this year's. The code found last year's holiday by month and day. But Thanksgiving moves. In 2020 it was November 26. In 2021 it was November 25. So the code used the Wednesday before Thanksgiving 2020, which has a different pattern. And the real holiday got no holiday lift."

**B5. How did you fix it?**
"I matched by the holiday itself, not the date. The holiday calendar already knew each holiday's date per year. So 'Thanksgiving last year' became a lookup by holiday ID for the year before. The same lookup decides which past days are holidays, so that was fixed too."

**B6. Explain the rounding defect.**
"Staff need per interval is a fraction, like 2.4. The code rounded up each interval first, then added them. That adds a little in every interval. In small stores it added about 8% to required hours. So schedules looked over budget. The fix was to keep fractions and round once, when building shifts."

**B7. Why did small stores suffer more?**
"Rounding up adds about half a person per interval on average, whatever the size. Next to 2.4, half a person is about 20%. Next to 20.4, it is about 2.5%. Small stores have small numbers, so the same rounding hurts more."

**B8. Explain the overnight shift defect.**
"In 24-hour stores, a 10 p.m. to 6 a.m. shift was counted two ways. The daily check put all 8 hours on the start day. The weekly total split them across two days. So on a Saturday night, 6 hours landed in next week's total. Some people went over weekly max with no warning, and others got a warning for the wrong week. I made one rule: a shift belongs to the business day it starts on. Every check now calls the same helper."

**B9. Explain the rest-between-shifts defect.**
"The rule needs 10 hours between shifts. But it only looked inside the week being built. A Saturday close ending at 11 p.m. was in the previous week. So a Sunday 7 a.m. open was allowed, with only 8 hours of rest. I loaded the previous week's late shifts into the rule. Now it sees the Saturday shift."

**B10. Why did that one matter so much?**
"In Chicago, the Fair Workweek law gives the employee a right to rest. A shift less than 10 hours after the last one pays 1.25 times for that shift, and the employee can decline it. So a wrong schedule costs money and creates legal risk. That is why it was Severity 1."

**B11. Explain the split availability defect.**
"Some employees, like students, can work 8 to 12 and then 5 to 10. The code kept only the first range. So they were never offered evening shifts, and evenings were short of staff. I changed it to a list of ranges on the week's time-line, sorted and merged."

**B12. How did you know each fix was really fixed?**
"Three checks. The failing test now passed. The client's snapshot gave the right output for the same stores and dates. And the client confirmed it in their testing before production."

**B13. Which defect was hardest?**
"Daylight saving. The fix itself was small. But other code also assumed 96 blocks a day: arrays, maps keyed by clock time, exports. So I had to find every place and test many zones and dates. The others were more local."

**B14. Were any of these related?**
"Yes. The overnight shift and DST bugs touch each other. A 10 p.m. to 6 a.m. shift on the fall change night is really 9 hours. So shift length had to use real instants, not clock times. I added a test for that case."

### C. Java time and numbers

**C1. Why is `LocalDateTime` dangerous here?**
"It has no time zone. So it cannot know that a day had 23 or 25 hours. Adding hours to it just moves the clock face. For store schedules, you need `ZonedDateTime` with the store's zone, or `Instant` for real time."

**C2. What happens in a DST gap and overlap in Java?**
"In the spring gap, a local time like 2:30 a.m. does not exist. `ZonedDateTime` moves it later by the gap, so 3:30 a.m. In the fall overlap, 1:30 a.m. happens twice. Java picks the earlier offset by default. You can switch with `withLaterOffsetAtOverlap`."

**C3. Why inject a `Clock`?**
"So tests can control 'now'. If code calls `LocalDate.now()`, it uses the server's zone and the real date. With an injected `Clock`, a test can set the time to the morning of November 7 and check what happens."

**C4. `ZoneId` vs `ZoneOffset`?**
"A `ZoneOffset` is a fixed difference, like minus 6 hours. A `ZoneId` like `America/Chicago` has the rules, including DST changes. Our bug was exactly this: an offset read once and reused all day. A store needs a `ZoneId`."

**C5. How do you store times in the database?**
"Store the instant, in UTC. Also store the store's zone ID. Convert to local time only for display and for rules that are about local days. That way, nothing depends on the server's zone."

**C6. How do you test a store that does not use DST?**
"Arizona. I added `America/Phoenix` to every DST test. It should always have 96 intervals. That catches code that assumes all US stores change clocks."

**C7. double or BigDecimal?**
"For forecast math, `double` is fine. It is fast and small errors do not matter. For sums compared to a budget, I used `BigDecimal`. A `double` sum can be 31.899999, and a check like 'over budget' flips. I built them with `BigDecimal.valueOf`, not `new BigDecimal(double)`, which keeps the binary error."

**C8. What `RoundingMode` did you use?**
"`HALF_UP` with two decimals, once, at the end of the sum. The important part was rounding once, not at every interval."

### D. Testing and coverage (questions T1–T11)

**T1. What is a characterization test?**
"A test that records what old code does today. You run it on a fixed input and save the output. Then any change in output fails the test. It protects behavior you don't fully understand yet."

**T2. Why write the failing test first?**
"It proves I found the real cause. If my test fails for the same reason as the client's problem, and passes after the fix, I fixed that cause. It also stays in the build, so the bug can't come back quietly."

**T3. How did you use parameterized tests?**
"With `@ParameterizedTest` and `@MethodSource`. A static method returns a stream of arguments: zone, date and expected result. JUnit runs the test once per row. I could add a new zone or date in one line."

**T4. What are test-data builders?**
"Small helper classes that create test objects with good defaults. For example, a store in Chicago, one department, one week. A test then changes only what it cares about. It made tests short and easy to read."

**T5. How did you deal with the database in tests?**
"Most rule and forecast code took data through repository interfaces. I mocked those with Mockito. So unit tests ran in milliseconds. For a few end-to-end checks, QA used the client snapshot in the QA environment."

**T6. What does 42% to 72% mean?**
"JaCoCo line coverage on the LFSO forecast and schedule-rule packages. In July, about 42% of executable lines in those packages ran during tests. In November, about 72%. Same packages, same tool."

**T7. Line vs branch coverage?**
"Line coverage counts a line as covered if any of its instructions ran. Branch coverage counts each path of an `if` or `switch`. A line with an `if` can be covered while one branch never ran. So branch coverage is stricter. I reported line coverage because that was the team's number."

**T8. Is coverage a good goal?**
"Not by itself. A test with no assert raises coverage. I used coverage to find untested risky code, then wrote real checks there. Mutation testing, like PIT, is a better measure of test quality."

**T9. How long did the tests take to run?**
"Unit tests were fast, seconds to run, because they mocked the database. They ran in the pull-request build." **[CONFIRM real time.]**

**T10. Did you add any gate in CI?**
"SonarQube checked coverage on new code. I did not set a hard global coverage number, because old code would block every change." **[CONFIRM the gate.]**

**T11. How many tests were for the six defects, and how many for coverage?**
"Roughly a quarter were direct defect tests. The rest were characterization and edge-case tests around the same code." Background model: about 36 defect tests (about 6 per defect), about 104 others. **[CONFIRM]**

### E. Data

**E1. What data did you work with?**
"Store config, like time zone, open hours and departments. Volume history per 15-minute interval. Labor standards. Holiday calendars. Employee availability and shifts. And the schedule rules."

**E2. How big was the data?**
"Big for the full client. About 1,100 stores with about 2 volume drivers each gives about 2,200 store-driver forecasts a day. Those become about 8,800 department staff-requirement sets a day, with 96 blocks each on a normal day. But for a defect, I only needed a few stores and a few weeks." Safe: "Large, but I only needed a small slice for each defect."

**E3. Was there personal data?**
"Yes. Employee names, IDs, availability and pay rates. So we used an approved snapshot with names and IDs masked. Only the stores and dates in the ticket."

**E4. What format was the snapshot?**
"A config export and database tables for the problem stores. I loaded them into a local or QA database and used SQL to check them." **[CONFIRM]**

**E5. How did you compare outputs?**
"I exported interval requirements before and after the fix, per store and department. Then I compared them interval by interval. Only the intervals I expected to change should change."

### F. Legacy code and reliability

**F1. How did you work safely in old code?**
"Small changes. Characterization tests first. One fix per pull request. No big refactors in a defect fix. If I saw other problems, I wrote a separate ticket."

**F2. Did you refactor?**
"Only a little, where the fix needed it. For example, I moved the business-day rule into one helper, because two places had their own version. A big refactor would have been too risky for a patch."

**F3. How did you avoid breaking other clients?**
"Most of these fixes change behavior for every client, so config can't hide them. So I relied on tests and diffs. The new tests run in the shared build for every client. QA's standard test tenants, with several client configs, showed only the intended intervals changed: DST days, holiday days and week edges. QA ran the full LFSO regression suite. And the fixes went into the mainline release, with release notes." **[CONFIRM]**

**F4. What if a fix was wrong in production?**
"The release team could roll back the patch. For the parts that were config, like the rounding threshold, a client could change the value without a patch. And the client tested in their test environment first, so most problems would show there."

**F5. How did you write the RCA?**
"A short note. What the client saw. The root cause in one or two lines. The fix. The tests added. The risk to other areas. How to verify it, and the UAT steps. Support used it to answer the client."

### G. Scale and performance

**G1. Did your fixes slow anything down?**
"Not in a way that mattered. `ZonedDateTime` is a bit slower than adding minutes to a number. But it is per interval, and a day has at most 100. The forecast math cost much more."

**G2. Loading the previous week for the rest rule: is that expensive?**
"I loaded only the previous week's shifts that ended in the last few hours before the week start, or that run past it, like a Saturday 6 p.m. to 2 a.m. shift. That is a small query per employee group. It ran once per schedule build, not per shift."

**G3. BigDecimal is slow. Was that a problem?**
"I used it only for sums compared to budgets. That is a few thousand additions per store per week. The cost was tiny compared to the optimizer."

### H. Security and privacy

**H1. How did you keep client data safe?**
"Approved snapshots only, with personal data masked. Stored in a restricted place. Deleted after the ticket closed. No client data in tests, logs or commits." **[CONFIRM the real process.]**

**H2. Could you access the client's production system?**
"No. I never touched production. Support and the cloud operations team did. I worked on snapshots and in QA." **[CONFIRM]**

**H3. What about logs?**
"I avoided logging employee names or IDs in new code. Logs used store numbers and internal keys."

### I. Requirements, stakeholders and Support

**I1. Who reported the defects?**
"The client's store operations or IT team logged incidents in Infor Concierge. Support triaged them, set the severity, and sent the hardest ones to our team."

**I2. What do the severity levels mean?**
"In general, Severity 1 means a big business impact with no real workaround. Severity 2 means a serious impact, but there is a workaround or it is limited. Managers could hand-edit some shifts. But with about a thousand stores, that is not a real workaround. Two of mine were Severity 1 and four were Severity 2." **[CONFIRM Infor's exact definitions.]**

**I3. How did you get the information you needed?**
"Through Support, which owned client contact. I asked for store IDs, dates, expected and actual numbers, and a config export. Clear questions saved days."

**I4. What if the ticket was unclear?**
"I wrote back with a specific question. For example: 'Which store and which date, and what number did you expect?' Then I tried to reproduce. If I couldn't, I said so and asked for more data."

**I5. Was every report a real bug?**
"Not always. Sometimes it is config, like a wrong labor standard. Then the fix is a config change, not code. For these six, the root cause was in code."

**I6. How did the product owner fit in?**
"For behavior choices, like how to round or which day an overnight shift belongs to, the product owner decided. I wrote the options with examples. They chose, and we made it configurable."

### J. Deadlines and pressure

**J1. How did you handle six critical defects at once?**
"They came in over a few months, so I usually had two or three open. I ranked them: severity, then any hard date, then how many stores. I worked one at a time, and gave Support a daily status. When I was blocked waiting for data, I worked on tests for the next one."

**J2. Tell me about the DST deadline.**
"The fix had to be live before the schedules for the November 7 week were built. We planned backward. Client testing needed about a week. QA needed time before that. So my code had to be reviewed by early October. It went live around October 20, and the forecast for that week was re-run." **[CONFIRM]**

**J3. What about Thanksgiving?**
"The Thanksgiving week forecast runs about three weeks ahead, so around the end of October. The holiday fix went out about a week after the DST fix, before that run. It also had to beat the client's holiday change freeze in mid-November." **[CONFIRM]**

**J4. How did you handle pressure?**
"I kept the steps the same every time: reproduce, test, fix, review. Pressure makes people skip steps. Skipping steps makes more bugs. I also told my lead early when something might slip."

**J5. Did you ever want to ship a quick patch?**
"Yes, the pressure is real. But for time bugs, a quick patch often fixes one store and breaks another zone. So I always added tests for several zones before shipping."

### K. Team

**K1. Who was on the team?**
"An engineering manager, a senior engineer who was my mentor, about six developers, about two QA engineers, and DevOps. The product owner and architects were in North America." **[CONFIRM]**

**K2. How did the senior engineer help?**
"Design and code review. They asked questions like 'what about Arizona?' or 'what about the week edge?'. I started asking myself those questions before review."

**K3. How did you work across time zones?**
"Hyderabad and North America have little overlap. So I wrote clear updates at the end of my day. Questions went out with all the context, so one reply was enough."

**K4. How did you share what you learned?**
"I wrote a short page on time handling in LFSO: use the store zone, inject a clock, test DST and Arizona. And I drafted the review checklist for time zones, holidays and boundaries." **[CONFIRM]**

### L. Behavioral (design decisions first; stories only if true)

**L1. Tell me about a time you dove deep.**
"For the holiday bug, the forecast looked a bit off, not clearly wrong. I traced which past days ToHA used for one store. Thanksgiving 2021 was using November 25, 2020, the day before Thanksgiving. That led me to the date matching."

**L2. Tell me about a trade-off you made.**
"For rounding, the simple fix was to round down. But that would understaff stores. The right fix was to keep fractions and round once at shift building, with a configurable threshold. It took longer, but it fixed the real problem."

**L3. Tell me about a disagreement.**
Safe (design level): "I prefer the root-cause fix over a patch when the bug will come back. For DST, a special case for one date breaks again at the next change, and in other zones."
Story (only if true) **[CONFIRM]**: "For DST, one option was a special case for the change days only. It was easier to ship before the deadline. I showed it would miss next year's dates and other zones. We agreed on fixing the interval builder itself, with tests."

**L4. Tell me about a mistake.**
Safe (habit level): "I learned to test more zones and dates before calling a fix done. Time bugs hide in the cases you don't try."
Story (only if true) **[CONFIRM]**: "Early on, I fixed a symptom too fast. My fix worked for the store in the ticket, but not for a store in another time zone. My senior engineer asked me to test more zones. Since then, I list the edge cases first."

**L5. Tell me about learning fast.**
"I had not worked on time zones before. I read the `java.time` docs on gaps and overlaps. I wrote small tests for the change days. Then I worked on the real code."

**L6. Tell me about ownership.**
"After each fix, I added tests that stay in the build. And I added the edge cases to the review checklist. So the team catches the same kind of bug next time, not just this one."

**L7. Tell me about working with little information.**
"Some tickets only said 'schedules look wrong'. I asked Support for one store, one date and the expected numbers. With a small, clear case, I could reproduce it."

**L8. How did you deal with ambiguity in the rules?**
"For overnight shifts, the right answer was a business choice. I wrote two options with examples and the effect on max-hours checks. The product owner chose. Then I made it config."

### M. Hard follow-ups on the bullet

**M1. "Diagnosed": what exactly did you diagnose?**
"The client saw symptoms, like wrong shifts or over-budget schedules. I found the cause in code. For example, the offset read once at midnight, or the date-based holiday match. That is the diagnosis."

**M2. "Critical": who decided that?**
"Infor Support set the severity with the client. Two were Severity 1 and four were Severity 2. So they were in the client's top two severity levels." Safe: drop the split, keep "top two severity levels".

**M3. Were all six really yours?**
"The root cause, the fix and the tests were mine for all six. Reviews, QA, client contact and releases were other people's work. I want to be clear about that."

**M4. Six defects in about four months. Is that a lot?**
"It is reasonable for critical defects in old code. The median was about six working days each. Most of that time was getting data, reproducing and testing, not coding. I also did coverage work at the same time."

**M5. "30%": points or percent?**
"Points. About 42% to about 72%. A relative 30% would be 42 to about 55. I changed the bullet to say before and after, so it is clear."

**M6. Coverage of what?**
"The LFSO forecast and schedule-rule packages only. Not all of WFM, and not all of LFSO. I didn't work on most of it."

**M7. Did the denominator change?**
"A little. My fixes added some code. But the same packages were measured. The jump came from new tests, not from deleting code. Characterization tests gave most of the line jump. The edge-case tests gave most of the bug value."

**M8. "40%": of what?**
"Regression defects in LFSO per quarterly release. About 10, down to about 6. Two releases before and two after. A regression defect is a change that broke something that worked before."

**M9. Isn't that a small sample?**
"Yes. Two releases on each side, and about 10 a release can move by 3 just by chance. So it is directional. I say 'about' and call it a team number. I would not use it to prove anything alone."

**M10. How much of the 40% is you?**
"I can't split it exactly. My tests were part of it. The review checklist was part of it. I say 'we' for that number."

**M11. "Fortune 500": how do you know?**
"It was a Fortune 500 retailer. I can't name them. I can say they were a large US retailer with stores in many time zones." **[CONFIRM Fortune 500.]**

**M12. Your original bullet said "regression failures". Why change it?**
"'Failures' could mean failed test runs, which change every day. What we counted was regression defects per release. So I used the word for what we measured."

**M13. Why should I believe 140 tests were meaningful?**
"Because many of them check edge cases that caused real bugs: DST days, moving holidays, week edges, overnight shifts and split ranges. I can describe several of them right now."

**M14. Did any of the six come back?**
"Not while I was there, as far as I know. The tests for each one stay in the build." **[CONFIRM]**

### N. Future and improvements

**N1. What would you improve next?**
"Mutation testing with PIT on the rule packages, to check test quality. Branch coverage as well as line coverage. And one shared time and calendar library for all of WFM."

**N2. How would you prevent this kind of bug in new code?**
"Never read a zone offset once and reuse it. Ban `LocalDate.now()` without a clock, with a static analysis rule. Always test DST days, Arizona, holidays and week edges. And keep business-day rules in one place."

**N3. How would ML forecasting change these bugs?**
"The interval and holiday bugs would still matter. A model still needs correct intervals and correct holiday features as input. So the fixes help any forecast method."

**N4. Would you add property-based tests?**
"Yes, for things like 'the sum of interval hours equals the day length' for any zone and any date. That would catch DST bugs I did not think of."

**N5. What about contract tests with the scheduler?**
"Yes. The forecast and the scheduler had to agree on intervals and business days. A shared contract test would catch a mismatch early."

### O. Bar-raiser follow-ups

**O1. What is the length of a day in intervals for a store in New York on Nov 7, 2021?**
"100. Clocks go back at 2 a.m., so the day has 25 hours. 25 times 4 is 100."

**O2. And on March 13, 2022?**
"92. Clocks go forward, so the day has 23 hours."

**O3. What if a store's day starts at 4 a.m., not midnight?**
"Then the business day runs from 4 a.m. to 4 a.m. The 2 a.m. change falls inside the previous business day. The builder takes the day start from config and uses `ZonedDateTime.of(day, dayStart, zone)`. The loop is the same: this day's start to the next day's start. If the day started at 4 a.m., the long day would be Saturday's business day, in the week before, so the deadline would have been a week earlier. For the client's 24-hour stores, the day started at midnight." **[CONFIRM]**

**O4. What if the zone rules change, like a state stops DST?**
"Java reads the time-zone rules from its tz data. You update the JDK or the tz data. Code that uses `ZoneId` follows the new rules without code changes."

**O5. How do you forecast the repeated 1 a.m. hour on the fall day?**
"ToHA averages history by local time of day, because past days have 96 blocks. So both 1 a.m. copies take the 1 a.m. average. That was the product owner's choice; the other option is to split it. On the spring day, the 2 a.m. history is dropped, because those blocks don't exist. Actual volume is stored by instant, so the repeated hour stays as two rows."

**O6. Why not just convert everything to UTC?**
"UTC is right for storing instants. But rules are about local days: 'max 8 hours per day', 'Thanksgiving'. Those need the store's local calendar. So store UTC, and compute rules in local time with the store's zone."

**O7. How did you test something that happens once a year?**
"I didn't wait for it. A fixed `Clock` and dates in the test rows let me run November 7 any day. The tests run on every build."

**O8. What if a rest-rule violation is the employee's own choice?**
"The law treats employee-requested changes differently. That is a business and legal question, so it stayed in config and process, not in my code. My fix only made sure the rule could see the previous week."

**O9. How would you explain the rounding bug to a store manager?**
"Imagine you need 2.4 cashiers every 15 minutes. If you count it as 3 every time, you plan for too many hours. The fix counts the 0.4s together, and rounds once."

**O10. If you had one more week, what would you test?**
"Branch coverage on the rule engine's hard and soft paths. And the interaction of DST with overnight shifts and the rest rule at the same time, with more zones."

### P. Bar-raiser follow-ups (round 1)

**P1. Why didn't the DST bug show up in March 2021?**
"The bug was in a newer interval builder. It came with the client's mid-2021 upgrade, after the March change. So November 7 was the first time change it met." **[CONFIRM]** Safe fallback: "It only breaks on change days, so it can sit unseen until the next one."

**P2. Which stores were hit, and why only 24-hour ones?**
"Stores with a configurable business-day start used the new builder. The client used it for its 24-hour stores, with the day starting at midnight. Other stores used the older builder, which handled the change. So the symptom showed mainly in 24-hour stores." **[CONFIRM]** Fallback if all stores were hit: "Every store open that Sunday was an hour off after 2 a.m."

**P3. What downstream code assumed 96 intervals? Did any report or export break?**
"I searched for 96, times 4, 24 times, fixed arrays and maps keyed by clock time. Two places used fixed arrays, and I changed them to lists. Maps keyed by clock time would lose the repeated hour, so they became keyed by instant. Exports show the repeated hour with its offset, like 1:00 CDT and 1:00 CST." **[CONFIRM]**

**P4. How do you forecast the extra 1 a.m. hour from history that has only one?**
"History is averaged by local time of day. So both 1 a.m. copies get the 1 a.m. average. The product owner chose that over splitting it. On the spring day, the 2 a.m. history is simply not used."

**P5. Your failing test: how did it fail on a dev laptop in India?**
"The test built November 7 for a Chicago store and asked for 100 blocks. The old code always gave 96, whatever the laptop's zone. For the 'now' part, the test used a fixed clock. The build also ran with the default zone set to UTC, so results were the same everywhere." **[CONFIRM the UTC default in the build.]**

**P6. Which version was the client on? Did you backport?**
"The fix went to the client's patch branch and into the mainline release. The release team owned the patch builds. The tests went into both branches." **[CONFIRM versions and backports]** Fallback: "The release team decided which supported versions got it. My part was the fix and the tests."

**P7. How did you prove other clients were unaffected?**
"The tests run in the shared build, for every client. On QA's standard test tenants, a before-and-after diff showed only DST days, holidays and week edges changed. QA ran the full LFSO regression suite. And the change was in the release notes."

**P8. How many lines are in those packages? How did 140 tests add 30 points?**
"I don't remember the line count, and I won't guess. It is in the JaCoCo report. The jump depends on package size. Characterization tests run whole legacy methods, so each one covers many lines. They gave most of the line jump. The edge-case tests gave most of the bug value."

**P9. What was the branch coverage before and after?**
"Lower than line coverage. The gap was mostly in the rule engine's hard and soft paths. I reported line coverage because that was the team's number." **[CONFIRM the numbers]**

**P10. Legacy code often uses static DB calls and singletons. How did you mock them?**
"I added small seams. A repository interface, with the old static call behind it. Then Mockito could mock the interface. Mockito can mock statics with the inline mock maker, but I kept that for cases where a seam was too big." **[CONFIRM]**

**P11. Did any of your six fixes cause a regression?**
"None was reported while I was there, as far as I know. I'd know from a JIRA ticket with the regression label on LFSO." **[CONFIRM]**

**P12. 10 to 6 across two releases. Is that statistically meaningful?**
"No. It is directional. At about 10 a release, a swing of 3 can happen by chance. Release size also matters. So I call it a team number and don't lean on it alone."

**P13. Why Sev 1 if managers could edit the shifts by hand?**
"With about a thousand stores, hand-editing every store each week isn't a real workaround. The posting date was close. And the rest-rule bug carried legal pay risk in Chicago."

**P14. Seattle and Oregon also have 10-hour rest, at 1.5x. Was 10 hours hard-coded?**
"No. The minimum rest and the premium came from rule config per location. The rule can be hard or soft, with a weight. My fix only changed which shifts the rule could see." **[CONFIRM]**

**P15. Your rest check looks back. What about a swap after posting, or a next week already built?**
"The same check runs when a posted schedule is edited. And it looks forward too, if the next week is already built. Rest is between two shifts, so either side can break it."

**P16. An employee can't work 0.4 hours. Doesn't the schedule still need 3 people?**
"Shifts still cover whole people. The bug was in required hours, the number compared to the budget, before any shift was built. With a threshold like 0.3, a small fraction doesn't add a person. The over-budget gap shrank. It didn't disappear."

**P17. Why did a moving-holiday bug survive many Thanksgivings?**
"2021 was the client's first year using the automatic 'same holiday last year' lift. Before that, planners entered holiday overrides by hand." **[CONFIRM]** Fallback: "Fixed-date holidays worked, so it only broke on moving ones."

**P18. Why base 2021 Thanksgiving on 2020, a COVID year?**
"My fix is about which day is matched. How much 2020 counts is a forecast setting. Weights and outlier handling belong to the forecast team and the client."

**P19. The data was masked. How did you debug one student's split availability?**
"The masking was consistent. The same person had the same masked ID in every table. So I could follow one record from the import to the schedule." **[CONFIRM]**

**P20. Did you ever speak to the client? What did you send them?**
"Support owned client contact. I sent Support an RCA note: symptom, cause, fix, tests, how to verify and the UAT steps. Support shared it with the client." **[CONFIRM]**

**P21. How do you know the fix was right in production, not just in UAT?**
"After November 7, the schedules ran with no new reports. Support then closed the ticket." **[CONFIRM]** Fallback: "The client accepted it in UAT, and the ticket was closed after the change day."

**P22. Why `HALF_UP` and scale 2? What if the budget is in quarter hours?**
"The budget compare was at two decimals. Quarter hours fit exactly in two decimals. The rounding mode matters less than rounding once. For sums of money, `HALF_EVEN` is often better, because it doesn't push every tie up."

**P23. Your overnight availability: does a 10 p.m. to 6 a.m. shift fit?**
"Yes. Availability is stored as minutes from the start of the week. So 10 p.m. to 6 a.m. is one range, not two pieces. The shift fits if it is fully inside one merged range. I have a test for that."

**P24. Two tickets arrived the same week. How did you choose?**
"Severity first, then a hard date, then store count. The other one waited, and I told Support when I'd start it. Support got a daily status on both."

**P25. Six defects at a six-day median, in July to October, plus 140 tests. How does it fit?**
"Six times six is about 36 working days. July to October has about 85. So there was room for coverage work, reviews and waiting on data. And six days is a median, not a total."

**P26. Is 42 to 72 really 30%?**
"It is 30 percentage points. A relative 30% would be about 42 to 55. That's why I say before and after. Same two packages, same JaCoCo line counter."

**P27. The fall-back day has 100 intervals. What does that do to a week?**
"That week has 676 blocks: six normal days of 96, plus 100. The spring week has 668. Arizona stays at 672. Anything that sums a week must count blocks per store, not assume 672."

**P28. So did the dashboard and payroll handle that week?**
"Same lesson there. Weekly math counts blocks per store and day. And a 10 p.m. to 6 a.m. shift that night is 9 paid hours, because hours come from instants." **[CONFIRM for the dashboard and payroll parts]**

### R. Fresh-interviewer follow-ups (round 2)

**R1. Your 24-hour stores had a configurable day start. If it was 4 a.m., which business day had 100 intervals, and did your deadline still hold?**
"With a 4 a.m. start, the 2 a.m. change falls in Saturday Nov 6's business day. That day is in the Oct 31 week, so the deadline would have been a week earlier. For the client's 24-hour stores, the day started at midnight. So the long day was Sunday Nov 7, in the Nov 7 week. The same fix handles both, because it walks from this day's start to the next one." **[CONFIRM the midnight start.]** Fallback: "The fix works for any day start. The deadline was set by whichever week held the long day."

**R2. UAT ended Oct 15 and the forecast ran Oct 17. Why ship on Oct 20 and re-run, not before?**
"Patches went to production in the client's weekly maintenance window, on Wednesdays. Oct 13 was too early, because UAT was still running. So Oct 20 was the first window after UAT. We knew the Oct 17 run would use the old code, so we planned the re-run on Oct 21. It was cheap: one week of forecasts, for the affected stores." **[CONFIRM the window.]** Fallback: "It went out in the first release slot after the client's testing, and we re-ran that week's forecast."

**R3. Why would someone cache the offset at the start of the day in the first place?**
"To skip a zone-rules lookup for every interval. It is an old-style speed-up, and it is right on normal days. The lesson is to keep the `ZoneId`, not a `ZoneOffset`. Walking with `ZonedDateTime.plusMinutes` is cheap, because a day has at most 100 steps."

**R4. When you re-ran the forecast on Oct 21, what happened to planners' manual overrides for that week?**
"Overrides were stored apart from the forecast and applied again after the run. Support told the planners before the re-run. And only the 24-hour stores were re-run." **[CONFIRM]** Fallback: "Support coordinated the re-run with the planners, so their changes were kept."

**R5. Show me exactly which shifts your rest check loads.**
"Previous-week shifts that start before the week start and end at or after the week start minus the minimum rest. Then each one is compared with the first shift of the new week. Take a Saturday 6 p.m. to 2 a.m. shift. It starts before the week start and ends after it, so it is loaded. A Sunday 10 a.m. shift gives only 8 hours of rest, so it is flagged. If next week is already built, it also looks forward the same way."

**R6. On the spring day, what if the optimizer or a manager puts a shift start at 2:30 a.m.?**
"That time does not exist that day. `ZonedDateTime.of` moves it to 3:30, so no interval has a 2:xx label, and a test asserts that no shift starts in the gap. For a manager's edit, it is better to show a message than to move the shift silently." **[CONFIRM what the UI did.]**

**R7. Your availability is in local clock minutes. In the fall week, 1:30 a.m. happens twice. Which one is it?**
"Availability is entered on the local clock, so either copy counts as available. Shift edges are turned into instants with the zone, with the earlier offset by default. Paid length comes from instants, so a 10 p.m. to 6 a.m. shift that night is 9 hours."

**R8. Were intervals stored anywhere by index 0 to 95? Did the fix need a data migration?**
"They were stored by start instant plus the store's zone, so no migration was needed." **[CONFIRM]** "If a table had used an index, the fall day would need indexes up to 99, and readers must not assume 96." Fallback: "I'd check the schema for a fixed index first. That is where a migration would hide."

**R9. How did you prove the old builder for normal stores was really fine on Nov 7?**
"I ran the same parameterized table against the old builder. It gave 92, 96 and 100 on the right days. The before-and-after diff on the test tenants also showed no change for stores off the new path." **[CONFIRM]**

**R10. Did the new tests run in every supported release branch, or only mainline?**
"They went with each fix into the patch branch and mainline. Older branches were the release team's call. The tests are plain JUnit with no client data, so they can move to another branch as they are." **[CONFIRM backports.]**

**R11. Your volume API takes 15-minute rows. On Nov 7 the 1 a.m. hour happens twice. How does a 1:30 a.m. row land, and does the forecast see 100 blocks? (bullet 3 → 2)**
"Each row should carry an instant, or a local time with its offset, plus the store's work date. Then the two 1:30s are different rows. A local time with no offset is ambiguous, so the API should reject it or require the offset. The D1 fix builds the day with `ZonedDateTime`, so the forecast sees 100 blocks." **[CONFIRM how the repeated hour was forecast (section 8, item 10).]** Fallback: "The rule is: store instants, and don't accept an ambiguous local time."

**R12. Is the dashboard's 'forecast' series your LFSO staff requirement? After your rounding fix, does it show fractions? (bullet 2 → 4)**
"Yes. It is the per-department, per-interval requirement, for the dashboard's 40 stores and their 8 departments each. The rounding fix keeps fractions and rounds once. So the dashboard can add unrounded hours and compare them with the schedule." **[CONFIRM how the dashboard shows rounding, and that the rounding bug is one of your real six.]** Fallback: "It reads the staff requirement that LFSO produces. How it's rounded on screen I'd have to check."

**R13. You fixed a 96-blocks-a-day bug in LFSO. Did the old dashboard have the same bug? (bullet 2 → 4)**
"I can't say it did. What I made sure of is that the new worker code didn't. Each store gets its own week start and week length: 668, 672 or 676 blocks, padded to 676. I tested an Arizona store and a Texas store in the Nov 7 week. Same lesson as LFSO."

**R14. The rest-between-shifts rule is in LFSO and in compliance-service. Is the same law coded twice? (bullet 2 ↔ 1)**
"They check two moments. LFSO checks rest when the schedule is built, to prevent a short rest. compliance-service records consent and flags premium pay when a billboard change creates a short rest after posting. They should share one rule config per location: 10 hours and 1.25 times in Chicago, other values elsewhere. That is a known gap. I didn't unify them."

---

## 5. Technical notes, decisions and trade-offs

### Components

| Component *(all made up)* | Job | Defect |
|---|---|---|
| `IntervalBuilder` | Store-local business day (with configured day start) → 15-min intervals, by `ZoneId`, on the real time-line | D1 |
| `Clock` bean | One source of "now"; `Clock.systemUTC()` in production, `Clock.fixed(...)` in tests | D1 |
| Instant-keyed interval maps and lists | Replace `double[96]` and `LocalTime`-keyed maps downstream | D1 |
| `HolidayHistoryResolver` | Finds last year's date for a holiday by holiday ID | D2 |
| `RequirementAggregator` | Sums interval needs with `BigDecimal`; rounds once | D3 |
| `ShiftBuilder` threshold config | When a fraction becomes an extra person | D3 |
| `BusinessDayRule` | Which business day a shift belongs to; configurable day start | D4 |
| `MinHoursBetweenShiftsRule` | Rest check using instants; previous week's late shifts in context; runs on edits; values per org unit | D5 |
| `AvailabilityMerger` | Availability as minute-of-week ranges; sort and merge across midnight | D6 |
| `LfsoTestDataBuilder` | Builds stores, departments, weeks, employees for tests | all |
| JaCoCo + SonarQube **[CONFIRM]** | Line coverage on the LFSO packages; new-code coverage in PRs | coverage |

### Decisions and trade-offs

| Decision | Options | Chosen | Why | Cost |
|---|---|---|---|---|
| DST fix scope | Special case for change days; fix the interval builder | Fix the builder with `ZoneId` | Works for every zone and year; no list of dates to keep | Touched more code; more tests needed |
| Offset handling | One `ZoneOffset` per day; zone rules per interval | Zone rules (`ZonedDateTime` walk) | The offset changes inside the day | None that mattered |
| Downstream shape | Keep `double[96]` and pad; lists and instant keys | Lists sized from the builder, instant keys | No silent overwrite of the repeated hour | Touched two arrays and some maps |
| Repeated fall hour in history | Copy the 1:xx average to both; split it | Copy (product owner's choice) | Simple, matches how managers read the day; the repeated hour is a real second hour of trading | If night traffic is lower in the second hour, a small over-forecast. Splitting would halve a real hour. |
| Time source | `LocalDate.now()`; injected `Clock` | Injected `Clock` | Testable; no server-zone dependency | Wiring changes in a few classes |
| Storage of times | Local times; UTC instants + zone ID | UTC instants + store zone ID | One true time-line; local rules computed when needed | Convert for display |
| Holiday match | `MM-dd`; holiday ID per year | Holiday ID | Moving holidays (Thanksgiving, Easter) work; fixed ones still work | Depends on a correct holiday calendar |
| Rounding | Round each interval; round down; round once at shift build | Round once, threshold in config | Matches the real need; no over- or under-staffing | Product owner had to agree on the threshold |
| Number type for budget sums | `double`; `BigDecimal` | `BigDecimal.valueOf` for budget sums, `double` + tolerance elsewhere | Exact comparisons where budget is checked | Slightly more code |
| Overnight shift day | Split across days; start day; end day | Start day, with configurable day start | One rule for every check; common in WFM | Clients with a split-day policy need config |
| Rest rule context | Current week only; last day of the previous week; shifts ending after (week start − min rest) | Previous-week shifts that start before the week start and end at or after (week start − min rest), plus a forward look | Catches the week edge and shifts that end after midnight | One more small read per build |
| Availability model | One range per day; clock-time ranges per day; minute-of-week ranges | Minute-of-week ranges, merged | Overnight availability is one range, so overnight shifts fit | Convert at load time |
| Legacy code safety | Refactor first; characterization tests first | Characterization tests, minimal change, small seams | Low risk in a patch; behavior locked | Some ugly code stays |
| Coverage target | Global % gate; new-code gate; no gate | New-code gate in SonarQube **[CONFIRM]** | A global gate would block every change in old code | Old code stays low until touched |
| Shipping to other clients | Client patch branch only; mainline too | Mainline too, with release notes | They were bugs for everyone | Must prove no other change (tenant diffs) |

### Known gaps (good "what would you improve" answers)

1. Line coverage only; branch coverage on the rule engine was lower **[CONFIRM]**.
2. No mutation testing (PIT) to measure test quality.
3. No property-based tests for "intervals add up to the day length" in every zone.
4. Time and calendar helpers were fixed in LFSO, not shared across all of WFM.
5. The regression number is a small sample (two releases on each side), not normalized by release size.
6. No automatic static-analysis rule against `LocalDate.now()` without a `Clock`, or against reading a `ZoneOffset` once.

---

## 6. Metrics with justification

All numbers are from the overview's numbers model (N0, N10–N14). **[CONFIRM each]**

| # | Metric | Value | How it was measured | How to say it | Confidence |
|---|---|---|---|---|---|
| N0 | Client size | Fortune 500 US retailer, ~1,100 stores, ~8 departments, ~2 volume drivers per store, 96 intervals a day | Client profile | SAFE: "a large US retail client". Store count only if confirmed. | Model |
| N10 | Critical defects resolved | 6 (2 Sev 1, 4 Sev 2) | JIRA tickets assigned to me | SAFE: "six critical defects, in the client's top two severity levels". The 2/4 split is background. | Model (strong once confirmed) |
| N11 | Median time to fix | ~6 working days per defect (assigned → fix merged) | JIRA dates | Background only. "About a week each, mostly reproduce and test." | Model |
| N12 | JaCoCo line coverage, LFSO forecast + schedule-rule packages | ~42% (Jul 2021) → ~72% (Nov 2021), +30 points | JaCoCo reports, same packages, before and after | "from about 42 to about 72 percent" | Model |
| N13 | New JUnit tests | ~140 | Git history | "about 140 tests" | Model |
| N14 | LFSO regression defects per quarterly release | ~10 → ~6 (2 releases before vs 2 after), −40% | JIRA "regression" label, LFSO component | "about 40% fewer, about 10 to about 6 per release, a team number" | Model (weakest) |

Background-only numbers in this file (derived, do not say unless confirmed):

| Number | Arithmetic | Used in |
|---|---|---|
| ~2,200 store-driver forecasts a day | 1,100 × 2 = 2,200 (N0) | 3.1, E2 |
| ~8,800 department staff-requirement sets a day | 1,100 × 8 = 8,800 (N0) | 3.1, E2 |
| ~845K interval requirements a day | 8,800 × 96 = 844,800 | 3.1 |
| 92 / 96 / 100 intervals a day | 23 × 4, 24 × 4, 25 × 4 | D1 |
| 668 / 672 / 676 intervals a week | 6 × 96 + 92, 7 × 96, 6 × 96 + 100 | P27 |
| ~8% inflated hours (rounding) | (30×2 + 26×3) = 138 vs (30×2 + 26×2.6) = 127.6 person-intervals; ×0.25 h = 34.5 h vs 31.9 h; 34.5 / 31.9 = 1.08 | D3 |
| ~20% vs ~2.5% rounding effect | 0.5 / 2.4 ≈ 0.21; 0.5 / 20.4 ≈ 0.025 | B7 |
| 8 h rest | Sat 11 p.m. → Sun 7 a.m.; also Sat 6 p.m.–Sun 2 a.m. shift → Sun 10 a.m. (2 a.m. to 10 a.m.) | D5 |
| Wednesday patch windows | Oct 13, 20, 27, 2021 are Wednesdays (Oct 1 was a Friday) | 3.5 |
| −10,080 shift for last week's availability | 7 × 24 × 60 = 10,080 minutes; Sat 22:00 = 6 × 1,440 + 1,320 = 9,960 → −120; Sun 06:00 = 360 | 3.11 |
| 9 h rest / 9 h shift on the fall DST night | Same clock times on Nov 6–7, 2021; the clock goes back 1 hour | D4, D5 tests |
| ~36 working days of defect work | 6 × ~6 (median; a rough guide only) | M4, P25 |
| ~36 defect tests + ~104 others | ~6 per defect × 6 = 36; 140 − 36 = 104; 36 / 140 ≈ 26% ("roughly a quarter") | T11 |
| ±3 noise on ~10 regressions | √10 ≈ 3.2 | 3.13, M9, P12 |

### Arithmetic checks

- Coverage: 72 − 42 = 30 percentage points. A relative 30% would be 42 × 1.3 = 54.6%, so the bullet means points.
- Regression: (10 − 6) / 10 = 0.40, so −40%.
- Defects: 2 + 4 = 6.
- Timeline: six defects at ~6 working days each ≈ 36 working days. Jul–Oct 2021 has about 85 working days. So the defects fit with time left for coverage work, reviews and waiting on data.
- DST dates: second Sunday of March 2021 = Mar 14 (Mar 1 was a Monday). First Sunday of November 2021 = Nov 7 (Nov 1 was a Monday). Second Sunday of March 2022 = Mar 13 (Mar 1 was a Tuesday).
- Thanksgiving dates: fourth Thursday of November. 2020: Nov 26. 2021: Nov 25. 2022: Nov 24. Nov 25, 2020 was a Wednesday.
- D1 old code on Nov 7 (Chicago): midnight CDT = 05:00Z; 96 × 15 min = 24 h, so the steps end at 05:00Z Nov 8 = 11 p.m. CST. The real day ends at 06:00Z, so the last real hour is missing.
- Business-day start: with midnight starts, Nov 7 (a Sunday) is day 1 of the Nov 7 week, so the 100-interval day is in that week. With a 4 a.m. start it would be the Sat Nov 6 business day, in the Oct 31 week.
- Deadline order (3.5): first Nov 7-week forecast run ~Oct 17 < fix live ~Oct 20 < re-run ~Oct 21 < posting ~Oct 24 (Nov 7 − 14 days) < Chicago 10-day notice ~Oct 28 < DST Nov 7 < freeze ~Nov 15. Thanksgiving week starts Sun Nov 21; forecast ~3 weeks ahead = ~Oct 31; D2 live ~Oct 27, before it.

### Do not claim

- The client's name, or "over a thousand stores", until confirmed.
- The 2 Sev 1 / 4 Sev 2 split in SAFE MODE. Say "top two severity levels".
- "Coverage up 30%" without saying points and before/after.
- "72% coverage of WFM" or "of LFSO". It is the forecast and schedule-rule packages only.
- A line count for those packages.
- That coverage proves quality. Say what the tests check.
- The 40% as your own result. It is a team number.
- "Running tests on every pull request" as a cause of the 40% drop.
- "Zero regressions", "eliminated regressions", "no bugs since".
- That you talked to the client directly, unless you did.
- That you deployed to production. The release team did.
- That the client upgraded in mid-2021, or that D1 hit only 24-hour stores, until confirmed.
- Exact ticket numbers, internal URLs, or exact release dates you don't remember.
- Money saved (premium pay avoided, overtime saved). No measured number.
- The 8% rounding effect or the median 6 days, unless confirmed.

---

## 7. Review log

| Round | Critic | Found | Fixed |
|---|---|---|---|
| 1 | Bar raiser + fact-checker | D1 cause broke every day; no "why now?"; ToHA history mapping wrong for the extra/missing hour; no downstream 96 check; weak "other clients" answer; deadline out of order; overnight availability could not fit overnight shifts; coverage jump not defended; SAFE severity split and incident stories; 16 minor items | D1 = offset read once at midnight on a new 24-hour-store path; 3.2 origins [CONFIRM]; local-time-of-day mapping; 3.6 blast radius; 3.15 + F3 + P7; 3.5 single deadline table with re-run; minute-of-week availability; 3.12 package scope and characterization-test reasoning (no line count); SAFE fixed; minors applied; group P (28 questions) |
| 1 | Cross-file auditor | SAFE 2/4 split; SAFE stories; "tests on every PR" as a cause; 6 × 6 = 35; "department forecasts" wording; long sentences and jargon in SAFE | "Top two severity levels"; stories moved to L3/L4 with [CONFIRM]; cause dropped everywhere; 36 + 104; store-driver vs department sets; rewrites #10 and #14, JaCoCo and parameterized tests explained; cross Q5, Q6, Q7, Q10 answered in P |
| 2 | Fresh interviewer + verifier | Rest query dropped shifts that run past the week start; configurable day start broke the Nov 7 deadline chain; SAFE stated model causes and a [CONFIRM] fact; 10 minor items (D4 'false' warnings, Mar 14 wording, fall-hour cost, UAT-to-prod gap, cross-week availability, untagged [CONFIRM]s, D-question ID clash, Chicago 2020 vs 2021, 'last year' actuals, '363 days'); 10 new questions | Query bounds start < week start and end ≥ week start − min rest, with a test; midnight day start for the 24-hour stores [CONFIRM], old sketch uses `dayStart`, O3 explains a 4 a.m. start; SAFE rewritten at design level; all minors applied (Wednesday window [CONFIRM], −10,080 shift, testing questions renamed T1–T11, rule moved to a new engine [CONFIRM]); group R (R1–R10) |
| 2 | Cross-file auditor | SAFE S1/S2 leaks (model defects, masked-data and regression-suite process facts); 'argued for'; 'described to us'; sentence rewrites #5, #6, #14; cross Q4, Q5, Q6, Q8 | S1/S2 rewrites applied word for word; 96/100 from the 0.3 row; 'So I prefer'; Fortune 500 line rewritten; rewrites applied; R11–R14 |
| 3 | Final verifier | All round-2 SERIOUS items fixed; dates, DST math and D5 query bounds check out; SAFE named the three defect types without the 0.3 [CONFIRM]; SAFE "work with the client" stated note-sharing as fact; D5 sketch mixed a method into statements | [CONFIRM] tag with the 0.4 fallback under the SAFE 60-second; client answer softened; helper-method comment in the D5 sketch |

---

## 8. Things only you can answer [CONFIRM]

1. Your real six defects. If any differ from D1–D6, swap them in and keep the pattern: symptom, root cause, fix, test, proof.
2. The real severity split (2 Sev 1, 4 Sev 2?) and Infor's severity definitions.
3. The client size: Fortune 500? About 1,100 stores? About 8 departments? About 2 drivers per store? (N0)
4. Did the client move to a newer WFM release in mid-2021? Which defects came from new code paths?
5. D1: was the bug in a newer builder for stores with a configurable day start (24-hour stores)? Did those stores start the day at midnight? Or were all stores hit?
6. D2: was 2021 the first year of the automatic "same holiday last year" lift?
7. D5: why did the week-edge bug show in 2021, when Chicago's rule started July 2020? (New rule engine in the upgrade, or the rule turned on for more locations?) Was minimum rest and premium config per org unit?
8. The real order the tickets came in, and the months.
9. The deadline chain: forecast lead time (~3 weeks?), the D1 fix date (~Oct 20?), the weekly maintenance window (Wednesdays?), the forecast re-run and what happened to manual overrides, the posting lead (14 days?), the D2 fix date, and the holiday freeze dates.
10. D1 blast radius: which places assumed 96 (fixed arrays? label-keyed maps? exports?), and how the repeated fall hour was forecast (copy or split).
11. How you proved other clients were unaffected: standard QA tenants, regression suite, mainline merge, release notes, backports.
12. How production was confirmed after Nov 7 (no new reports, ticket closed by Support?).
13. Real coverage numbers (42% → 72%?), which packages, line vs branch, and branch coverage before/after.
14. Real test count (about 140?) and how many were defect tests vs others. How legacy statics and singletons were handled.
15. The real regression numbers (about 10 → about 6 per release?), which releases, whether release size was similar, and whether client testing for the "after" releases closed before May 2022.
16. The build tool (Maven, Gradle or Ant), the test default zone in CI, and whether SonarQube had a new-code coverage gate.
17. How client data reached you: approved snapshot, masking (consistent masked IDs?), where it lived, when it was deleted.
18. Whether you ever spoke to the client directly, or only through Support.
19. The schedule week start (Sunday?) and the business-day start for 24-hour stores.
20. The rounding threshold the product owner chose.
21. Your real mistake story and disagreement story (L3, L4), or keep them as design reasons only.
22. Whether you wrote the time-handling page and the first draft of the review checklist (K4, 3.13).
23. Whether any of the six came back, or caused a regression (M14, P11).

---

## 9. Sources

- Infor solution summary, "Machine learning forecasting and optimized workforce scheduling" (ToHA and regression methods, ML model per store driver, LFSO staff groups, rule library with hard/soft rules and weights): [dam.infor.com PDF](https://dam.infor.com/api/public/content/972a59982e45485b9d5b8264b47a56cd?v=d92ddc75)
- Infor WFM product page: [infor.com](https://www.infor.com/solutions/human-capital-management/workforce-management)
- Infor Customer Support (support hub, Concierge): [infor.com/support](https://www.infor.com/support)
- `ZonedDateTime` Javadoc, Java 11 (gap and overlap handling, earlier offset by default, `plusMinutes` on the instant time-line, `now(Clock)` for testing): [docs.oracle.com](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/time/ZonedDateTime.html)
- `ZoneRules` Javadoc, Java 11 (normal, gap and overlap cases; `getValidOffsets`, `getTransition`): [docs.oracle.com](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/time/zone/ZoneRules.html)
- `Clock` Javadoc, Java 11 (`systemUTC`, `systemDefaultZone` hard-codes the default zone, use for injection): [docs.oracle.com](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/time/Clock.html)
- `BigDecimal` Javadoc, Java 11 (`valueOf(double)` vs the `BigDecimal(double)` constructor): [docs.oracle.com](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/math/BigDecimal.html)
- JUnit 5 User Guide (`@ParameterizedTest`, `@MethodSource`; the same APIs in 5.7 and 5.8; this link is the 5.8.2 guide): [docs.junit.org](https://docs.junit.org/5.8.2/user-guide/)
- JaCoCo coverage counters (instructions, branches, lines, partial line coverage): [jacoco.org](https://www.jacoco.org/jacoco/trunk/doc/counters.html)
- PIT mutation testing (why line coverage does not measure test quality): [pitest.org](https://pitest.org/)
- US Naval Observatory, daylight saving time rules (second Sunday in March, first Sunday in November, at 2 a.m.): [aa.usno.navy.mil](https://aa.usno.navy.mil/faq/daylight_time)
- Thanksgiving is the fourth Thursday in November (CRS fact sheet): [congress.gov PDF](https://www.congress.gov/crs_external_products/R/PDF/R44279/R44279.18.pdf); 2021 date: [calendardate.com](https://www.calendardate.com/thanksgiving_2021.htm)
- Chicago Fair Workweek FAQ (right to rest: 10 hours, 1.25 times pay): [chicago.gov PDF](https://www.chicago.gov/content/dam/city/depts/bacp/OSL/faqfairworkweekv2final.pdf); private actions from January 2021: [Fox Rothschild](https://www.foxrothschild.com/labor-employment/publications/new-year-brings-end-to-moratorium-on-private-actions-for-violations-of-chicagos-fair-workweek-ordinance)

Content from these sources was rephrased for compliance with licensing restrictions.
