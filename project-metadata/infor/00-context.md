# Infor: company, product and team context

This file is the shared background for all four Infor projects. Figures agree across all four Infor files. A figure written with "about" is an estimate or a planning figure for a staging drill or a test tenant, not a production measurement.

## 1. The company

- Infor builds industry-specific business software: ERP, HR, supply chain and related products. It sells mostly as cloud suites, called CloudSuites.
- Headquarters: New York. A large private industrial group finished buying all of Infor in April 2020, so in 2021 Infor was a subsidiary of that group.
- Infor's cloud runs on AWS. Its platform (first called Infor OS, later the Infor Industry Cloud Platform) is multi-tenant: many customers share one deployment, so every message and record carries a tenant identifier.
- Infor ION is the integration layer. Systems exchange standard business messages called BODs (Business Object Documents). The ION API Gateway puts Infor's REST APIs behind one gateway and uses OAuth 2.0 bearer tokens.
- The Infor site in Hyderabad, India, is one of the company's biggest engineering sites. A new 3,500-seat campus opened in Hitec City in October 2022, after the period covered here. Later news put about 35% of Infor's roughly 10,000 engineers in Hyderabad.
- Infor Concierge is the support portal. Clients log incidents there, each with a severity (Severity 1 is the highest).
- The Infor Design System (IDS Enterprise, once called SoHo) is the open-source component library, with Angular wrappers (enterprise-ng).

## 2. The product: Infor Workforce Management (WFM)

- WFM comes from Workbrain, a Toronto company that Infor bought in 2007 for about $227 million.
- WFM covers labor forecasting and scheduling, time and attendance, leave, compliance and employee self-service (for example through the Infor Go mobile app). It is sold alone or with Infor HCM.
- In one sentence: WFM forecasts how busy each store will be, builds staff schedules from that forecast, and sends the hours worked to payroll.

### 2.1 LFSO

LFSO means Labor Forecasting and Schedule Optimization. It is the WFM module that forecasts demand and builds schedules. (One Infor solution brief spells it "labor staffing and schedule optimization"; the release documentation uses the first name.) From Infor's public solution summary:

- LFSO forecasts volume drivers (such as sales or transactions) for each store from history.
- Older forecast methods are linear regression, multiple regression and trend of historical averages (ToHA). A newer machine-learning model, a multilayer perceptron, trains one model per store driver and forecasts one day at a time, usually for 7 days.
- Forecast inputs include the calendar, holidays, events, marketing events, remodels and weather.
- The forecast becomes staff requirements per time interval. A schedule must respect the interval requirements, labor cost, company and union rules, and employee preferences.
- Scheduling uses staff groups and a library of rules: honor availability, minimum and maximum hours per shift, minimum hours between shifts, schedule to budget, and minimum or maximum weekend shifts. Infor's newer Auto Assignment Engine grew out of the LFSO staff groups.

### 2.2 Shift billboard

"Shift billboard" is Infor's term for letting employees see and pick up open shifts, and for automated shift swapping. A manager posts an open shift, employees pick it up or ask to swap with a coworker, and a manager approves.

## 3. Why schedule changes are legal events

US "Fair Workweek" (predictive scheduling) laws exist in Chicago, Seattle, Philadelphia, New York City and the state of Oregon.

| Rule | Detail |
|---|---|
| Notice | Schedules must be posted days ahead, often 10 to 14 days. New York City retail: 72 hours. Chicago: 10 days from July 2020, 14 days from July 1, 2022. |
| Late employer changes | Can cost "predictability pay". |
| Rest between shifts | Chicago pays 1.25 times the base rate for a shift that starts less than 10 hours after the previous day's shift ended. |
| Employee-requested changes | A swap the employee asks for is usually exempt, but written consent should be kept. |
| Enforcement | Chicago's law took effect in July 2020. Private lawsuits became possible from January 2021, shortly before the Infor period. |

So retail clients cared a lot about scheduling rules and about records of every schedule change. This is the reason a lost event in the shift billboard has a real cost (see the project file).

## 4. The client

- A Fortune 500 US retailer.
- About 1,100 stores, about 8 departments per store, about 2 volume drivers per store (sales and transactions).
- Forecasts use 15-minute intervals: 96 a day, 92 on the spring time-change day, 100 on the fall one. A normal week has 672 intervals; the spring daylight-saving week has 668 and the fall one 676 (the week of November 7, 2021). Arizona stores do not change their clocks and stay at 672.
- The client moved to a newer WFM release in mid-2021, so new code paths met real store data for the first time.
- Retailers normally freeze changes from mid-November to early January (the holiday change freeze).

## 5. The team

| Role | What it did |
|---|---|
| Engineering manager (Hyderabad) | Set goals and priorities |
| Senior engineer or tech lead | Design and code reviews |
| Product owner and architects (WFM product team, North America) | Requirements and API contracts |
| Developers (about 6, Java and Angular) | Built the features |
| QA engineers (about 2) | Regression testing and verifying fixes |
| DevOps and platform team | Jenkins, Kafka, Eureka, the config server, environments, production deploys |
| Infor Support | Logged and tracked the client's incidents in the support portal |
| Client IT and store operations | Reported the defects and tested fixes before go-live (user acceptance testing) |

Ways of working: two-week Scrum sprints, a ticket tracker, a wiki for documents, Git with pull requests and code review, Jenkins for builds, SonarQube for code quality.

## 6. Role, dates and work location

- Role: Associate Software Engineer at Infor (India) Pvt. Ltd, Hyderabad, India.
- Dates: June 2021 to May 2022. The first months were remote; after that the work was from the Hyderabad site.
- The period ended in May 2022 because the engineer left to start a graduate degree.

## 7. Technology environment

| Area | Technology |
|---|---|
| Backend | Java, Spring Boot, Spring Cloud (Eureka, Config Server, Gateway, LoadBalancer), Spring Kafka |
| Events | Kafka (3 brokers, replication factor 3) |
| Database | PostgreSQL, Flyway migrations |
| Testing | JUnit 5, Mockito, Testcontainers, JaCoCo, REST Assured, Postman |
| Build and CI | Maven (as used in the project 3 pipeline), Jenkins (pipeline as code), SonarQube |
| Frontend | Angular with the Infor Design System, Web Workers |
| Runtime | Docker containers on EC2 instances in the platform team's AWS environments |
| Auth | OAuth 2.0 and JWT |

## 8. Timeline of the year

| When | Work |
|---|---|
| Jun 2021 | Joined (remote at first). Onboarding: WFM product training, Java and Spring refresh, local setup. First small LFSO bug. |
| Jul to Nov 2021 | Project 2: six critical LFSO defects, with the fixes done by late October and the coverage work running to November. The daylight-saving fix shipped by about Oct 20, before schedules for the week of the Nov 7 time change were built. The holiday fix also had to ship before the client's holiday change freeze. |
| Late Aug to Dec 2021 | Project 3: ERP and payroll REST APIs and the Jenkins pipeline. Late Aug to Sep: first version. Mid-Sep to late Oct: about 3 sprints released by hand (the "before" window). Late Oct: pipeline live. Nov to mid-Dec: 3 sprints measured with the pipeline (the "after" window). The pipeline deployed only to test environments (QA, and staging through a release job), so the holiday freeze did not stop it. The client pilot of the APIs started in January 2022. |
| Dec 2021 to Jan 2022 | Project 4: profiled the labor dashboard and built the Web Worker pool. |
| Feb to May 2022 | Project 1: shift billboard services, the outbox library, relay, duplicate-safe consumers, gateway routes and config. Outage drills in April. Handoff and runbook in May. |
| End of May 2022 | End of the period covered (the role's end date). |


## 9. How the four projects fit together

| Project | File | Problem | What was built |
|---|---|---|---|
| 1 | 01-spring-cloud-kafka-outbox-part-1.md and -part-2.md | In new cloud services, an event could be lost if Kafka was down when the database write succeeded | A transactional outbox library, relay and duplicate-safe consumers |
| 2 | 02-lfso-defects-part-1.md and -part-2.md | For the big retail client, forecasts and schedules were wrong in edge cases: time changes, moving holidays, rounding, rest rules | Fixes for 6 critical defects and about 140 JUnit tests |
| 3 | 03-erp-rest-apis-jenkins-part-1.md and -part-2.md | Data moved by nightly files, and every release was built, deployed and tested by hand | An integration service with 5 resources and 12 endpoints, plus a Jenkins pipeline with API tests on every merge |
| 4 | 04-web-workers-dashboard.md | The district dashboard froze for about 3 seconds after loading | A Web Worker pool that does fetch, parse and math off the main thread |

In time order the work was project 2, then 3, then 4, then 1.

```
ERP / POS sales --(project 3 REST APIs)--> LFSO forecast --(project 2 fixes)--> staff requirements --> schedules
                                                 |                                                         |
                                                 +-------> labor dashboard (project 4 Web Workers) <-------+
(Sales reached the forecast by nightly files in 2021. The project 3 APIs took over for the pilot from Jan 2022.)

schedules --> shift billboard (pick up / swap shifts) --(project 1 outbox + Kafka)--> schedule sync,
              notifications, compliance, payroll sync
payroll sync --> premium-pay line on the WFM timecard (internal API) --(project 3 timecards export)--> payroll
```

In plain words: the forecast needs sales data (project 3). Forecast and schedule bugs were fixed in the LFSO code (project 2). The dashboard shows forecast, scheduled and actual labor (project 4). New cloud services around schedules pass events reliably (project 1).

## 10. Shared numbers

| Number | Meaning |
|---|---|
| About 1,100 stores, 8 departments, 2 drivers | Size of the retail client |
| 96 intervals a day, 672 a week | 24 hours times 4 fifteen-minute blocks; times 7 days |
| 92 / 100 intervals | A spring time-change day has 23 hours; a fall one has 25 |
| 668 / 676 | Intervals in the spring and fall daylight-saving weeks |
| About 50,000 employees, about 1.5 million volume-driver rows a week | Largest test tenant, sized like the client: 1,100 stores times 2 drivers times 96 intervals times 7 days is about 1.48 million |
| About 700,000 timecard-day rows per two-week pay period (an upper bound) | Same test tenant: 50,000 employees times 14 days; not everyone works every day, and some days have more than one pay code |
| 5 resources, 12 endpoints, about 180 API tests | The ERP and payroll API service of project 3 (see that file) |
| 6 defects, about 140 tests, 42% to 72% line coverage | Project 2 (see that file) |
| About 650,000 labor values, about 3 s to about 150 ms | Project 4: values in the district view and main-thread blocking before and after (see that file) |
| 5 services, 8 event types, about 45,000 events, 15-minute drill | Project 1 (this folder's file 01) |

Project-specific numbers are in each project file.

## 11. Glossary

| Term | Meaning |
|---|---|
| WFM | Workforce management: forecasting work, scheduling staff, tracking time, paying correctly |
| LFSO | Labor Forecasting and Schedule Optimization, the WFM module that forecasts demand and builds schedules |
| Volume driver | The thing that creates work in a store, such as sales, transactions or items scanned |
| Interval | A small block of time, here 15 minutes. A day has 96 of them. |
| Labor standard | A rule that turns volume into staff, such as one cashier for every 25 transactions in 15 minutes |
| Staff requirement | How many people each department needs in each interval |
| ToHA | Trend of historical averages: a forecast from averages of past weeks, adjusted by the recent trend |
| DST | Daylight saving time. A spring day has 23 hours (92 intervals); a fall day has 25 (100 intervals). |
| Fair Workweek | US city and state laws on schedule notice, rest between shifts and pay for late changes |
| ION, BOD | Infor's integration layer and its standard business messages |
| Shift billboard | The place where employees see open shifts and pick up or swap them |
