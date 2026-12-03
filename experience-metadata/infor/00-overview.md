# Infor (India) Pvt. Ltd: Experience Overview

Folder: experience-metadata/infor. Files: 00-overview, 01-flows, 02-session-facts, 03-sources.

## Legend: how every fact is labeled

| Label | Meaning |
|---|---|
| [you said] | You stated it in a chat (your resume bullets, title, dates, company, the product context you pasted). |
| [prep] | Written in the prep docs in interview-prep/infor/ by the writer and reviewer agents. You have NOT confirmed it. Service names, class names, numbers, dates inside the story, the client, the team and the tool versions are plausible models. The prep docs say so themselves: "All numbers are a model: made up, but they fit together." |
| [public] | Taken from a public doc. The title and link are in 03-sources.md. |

Rule for the room: only the [you said] facts and the "safe" numbers in section 6 below are ready to say. Everything marked [prep] needs your confirmation first.

## 1. Header table

| Field | Value | Label |
|---|---|---|
| Company | Infor (India) Pvt. Ltd | [you said] |
| Location | Hyderabad, India | [you said] |
| Title | Associate Software Engineer | [you said] |
| Dates | Jun 2021 - May 2022 (12 months) | [you said] |
| Team | Workforce Management (WFM) product team, Hyderabad. About 6 developers (Java and Angular), about 2 QA engineers, a senior engineer / tech lead as mentor, an engineering manager. Product owner and architects in North America. | [prep] (roles only, from overview section 4; "[CONFIRM]" in prep) |
| Domain | Workforce management software: forecasting store demand, building staff schedules, time and attendance, labor compliance, payroll hand-off | [you said] (the product description you pasted) + [public] (Infor WFM page) |
| Client in the stories | A Fortune 500 US retailer, modeled as about 1,100 stores, about 8 departments per store. The name is never to be said. "Fortune 500 client" is in your bullet; the retail type, size and store count are modeled. | [you said] ("Fortune 500 client") + [prep] (retail, 1,100 stores) |
| Tech environment | Java 11, Spring Boot 2.5 / 2.6, Spring Cloud (Eureka, Config Server, Gateway), Kafka, PostgreSQL, Docker, Jenkins, Maven, JUnit 5, JaCoCo, SonarQube, REST Assured, Angular 12, TypeScript, Web Workers, Infor Design System | [you said] for: Spring Boot, Eureka, Spring Cloud Config, API gateway, Kafka, JUnit, Jenkins, REST, web workers. [prep] for the versions, PostgreSQL, Maven, SonarQube, REST Assured, Angular 12, JaCoCo and the rest. |
| Team practices | Two-week Scrum sprints, JIRA, Confluence, Git pull requests with code review, Jenkins, SonarQube | [prep] (marked [CONFIRM tools]) |
| Time share by bullet | Bullet 2 about 30% (Jul-Nov 2021), bullet 1 about 30% (Feb-May 2022), bullet 3 about 25% (late Aug-Dec 2021), bullet 4 about 15% (Dec 2021-Jan 2022) | [prep] (effort shares, not calendar months) |

## 2. What Infor and the WFM team do

| Fact | Label |
|---|---|
| Infor is a multinational enterprise software company with cloud and on-premises software for specific industries. | [you said] (your pasted context) |
| Infor WFM is an AI-powered workforce management product: demand-driven scheduling, time and attendance, labor forecasting and planning, compliance management, employee self-service (for example the Infor Go mobile app). | [you said] (your pasted context) + [public] (Infor WFM product page) |
| WFM comes from Workbrain, a Toronto company Infor bought in 2007 for about $227 million. | [public] (CBC News, InfoWorld) |
| Koch Industries finished buying Infor in April 2020, so in 2021 Infor was a Koch subsidiary. | [public] (infor.com news) |
| Infor's cloud runs on AWS. The platform was called Infor OS (now Infor Industry Cloud Platform) and is multi-tenant. | [public] (infor.com/technology) |
| Infor ION is the integration layer. Systems exchange XML business messages called BODs (Business Object Documents). The ION API Gateway puts Infor REST APIs behind one gateway with OAuth 2.0 bearer tokens. | [public] (Infor Developer Portal) |
| LFSO = Labor Forecasting and Schedule Optimization. It forecasts volume drivers per store (methods: linear regression, multiple regression, trend of historical averages "ToHA", and a newer machine-learning model, one model per store driver), turns the forecast into staff requirements per time interval, then schedules with staff groups and a rule library (honor availability, min/max hours per shift, minimum hours between shifts, schedule to budget, min/max weekend shifts). | [public] (Infor solution summary PDF; Infor WFM docs listing) |
| Infor Concierge is the support portal where clients log incidents with a severity. | [public] (infor.com/support) |
| Infor Design System (IDS Enterprise, with Angular wrappers "enterprise-ng") is open source. | [public] (GitHub infor-design/enterprise-ng) |
| "Shift billboard" is Infor's term for letting employees see and pick up open shifts, and for automated shift swapping. | [public] (Infor WFM healthcare brief) |
| Hyderabad is one of Infor's biggest engineering sites. A new 3,500-seat campus opened in Oct 2022, after you left. | [public] (infor.com news, ETHRWorld) |
| US Fair Workweek laws (Chicago, Seattle, Philadelphia, New York City, Oregon) require schedules posted days ahead and pay extra for late employer changes. Chicago: 10 days' notice from July 2020, 14 days from July 1, 2022; 1.25 times pay for a shift that starts under 10 hours after the last one; private lawsuits from Jan 2021. | [public] (Chicago FAQ, law-firm notes, Oregon BOLI, NYC DCA) |
| In the stories, WFM is a product used by retailers; you worked on LFSO fixes, ERP/payroll APIs, a dashboard, and new cloud services. | [prep] |

## 3. The user's role

| Item | Detail | Label |
|---|---|---|
| Level | Associate Software Engineer, first full-time job | [you said] (title) + [prep] ("first full-time job") |
| Scope | Bug fixing in LFSO first, then integration APIs and CI/CD, a short front-end task, then the outbox work on new services | [prep] (timeline in overview section 3; all [CONFIRM]) |
| How to describe ownership | "A senior engineer led the design. I owned ___." Never "I architected it." | [prep] (safe-mode rules, written to protect you; you have not yet confirmed the ownership split) |
| Resume wording you wrote | "Architected resilient Spring Boot microservices..." The prep changed it to "Engineered" because an associate rarely architects. | [you said] original; [prep] rewrite |
| Years math | Infor 12 months of about 44 total months (about 3.7 years across Infor, SuperPe, Rheem, Amazon). Amazon start about Apr 2025 was a guess. | [prep] (2026-11-08 session; the assistant said "I guessed your Amazon start") |

## 4. Projects and resume bullets

| # | Project | What it did | Stack | Key numbers | Basis |
|---|---|---|---|---|---|
| 1 | Spring Cloud microservices + Kafka transactional outbox (Feb-May 2022) | Made events between 5 new cloud services (shift billboard, schedule sync, notifications, compliance, payroll sync) reliable. Event and database change are saved in one transaction; a relay sends to Kafka later; consumers skip duplicates. | Spring Boot, Spring Cloud (Eureka, Config, Gateway), Kafka, PostgreSQL, Flyway, ShedLock, Micrometer, Testcontainers | 5 services (3 publish, 4 consume), 8 event types, 0 of about 45K events lost in a 15-minute Kafka outage drill, about 1.2 s p95 delay | Bullet text [you said]; story, names, numbers [prep] |
| 2 | LFSO defects (Jul-Nov 2021) | Fixed 6 critical forecasting and scheduling defects (daylight saving, moving holiday, rounding, overnight shifts, rest between shifts across the week edge, split availability) for a large retail client; wrote JUnit tests. | Java 11, JUnit 5, Mockito, JaCoCo, SonarQube, Maven (build tool unconfirmed) | 6 defects (2 Sev 1, 4 Sev 2), about 140 new tests, line coverage 42% to 72%, regression defects about 10 to about 6 per release (-40%), about 6 working days per defect | "6 critical", "40%" [you said]; the rest [prep] |
| 3 | ERP and payroll REST APIs + Jenkins (late Aug-Dec 2021) | Replaced nightly CSV/SFTP feeds with REST APIs (employees, org units, volume drivers, timecards, import jobs). Async batch jobs return 202 + job ID. Jenkins runs unit and API tests on every merge. | Spring Boot 2.5, Java 11, OAuth 2.0 / JWT, RFC 7807 errors, Idempotency-Key, springdoc-openapi, Jenkins declarative pipeline, REST Assured, Awaitility, Docker, SonarQube | 5 resources, 12 endpoints, 10,000-row batch cap, about 450 unit + about 180 API tests, about 15 min per run, about 25 merges per sprint, release effort about 16 to about 8 person-hours (-50%) | "50%", "automated regression on every merge" [you said]; 180, 12 endpoints and the split [prep] |
| 4 | Web Workers for the labor dashboard (Dec 2021-Jan 2022) | Moved parse and aggregation of about 650K labor values (forecast, scheduled, actual) off the main thread into a pool of Web Workers. | Angular 12, TypeScript, Web Workers, Float32Array transfer, OnPush, IDS grid, PerformanceObserver (longtask) | about 215K slots, about 645K values, 8 calls, about 430K rows, about 18 MB JSON, blocking about 3 s to about 150 ms, longest task about 1.9 s to about 80 ms, pool = min(cores - 1, 4) | "web workers", "eliminating UI blocking" [you said]; all numbers [prep] |

Important correction made in prep for bullet 4 [prep]: the original said "web workers for concurrent API calls". API calls are already asynchronous and do not block the page. What blocks is parsing big JSON and the math. The new wording says "fetch, parse and aggregation".

## 5. Final resume bullets (from the prep, with numbers)

| # | Bullet | Label |
|---|---|---|
| 1 | Engineered a Kafka transactional outbox for a 5-service Spring Boot event flow (Eureka discovery, Spring Cloud Config, Gateway routing), losing 0 of ~45K events in a 15-minute Kafka outage drill. | [prep] |
| 2 | Resolved 6 critical forecasting and scheduling defects in Infor WFM's LFSO module for a Fortune 500 retailer, raising JUnit line coverage from 42% to 72% and cutting regression defects by 40%. | [prep] |
| 3 | Developed Spring Boot REST APIs linking Infor WFM to client ERP and payroll systems, and automated 180 API regression tests on every merge in Jenkins, halving manual release effort per sprint. | [prep] |
| 4 | Overhauled dashboard data loading by moving fetch, parse and aggregation of ~650K labor values into a Web Worker pool, cutting main-thread blocking from ~3 s to ~150 ms. | [prep] |

No-number fallbacks if you cannot defend a number [prep]:
1. "...adding a Kafka transactional outbox so no events were lost when Kafka went down in our outage tests."
2. "...and expanded JUnit coverage of the forecast and schedule-rule code, which reduced regression defects."
3. "...with Jenkins running API regression tests on every merge, which cut manual release work."
4. "...so data-heavy dashboards no longer froze while loading."

Your original bullets [you said]:
1. "Architected resilient Spring Boot microservices with Eureka service registry, Spring Cloud Config, and API gateway routing; implemented Kafka-based transactional outbox pattern guaranteeing reliable event delivery across 5 distributed services during outages."
2. "LFSO Module: Diagnosed and resolved 6 critical scheduling/forecasting defects in the WFM LFSO module for a Fortune 500 client, expanding JUnit test coverage by 30% and reducing regression failures by 40%."
3. "Developed RESTful APIs for ERP system integration with Spring Boot, deployed via Jenkins CI/CD -- reducing manual release effort by 50% per sprint with automated regression on every merge."
4. "Optimized frontend performance by implementing web workers for concurrent API calls, eliminating UI blocking on data-heavy dashboard views."

Later resume wording: on 2026-11-09 the portfolio session says a one-page resume PDF had "simpler SuperPe/Infor wording and new numbers", and the portfolio site was updated to that wording. The PDF text and the exact Infor bullets used there are not in the session text. Not found.

## 6. Numbers safe to say, and how each was "measured" (all [prep] until you confirm)

| Claim | Say it like | Weakness |
|---|---|---|
| 0 of about 45,000 events lost in a 15-minute Kafka outage drill | "In the drill, we lost zero of about 45,000." Always "in the drill", never "guaranteed". | Strong if the drill is real |
| 5 services, 3 publish | "Five services passed events through Kafka. Three publish." | Strong |
| About a second from save to Kafka | Relay polls every 500 ms; p95 about 1.2 s | Model |
| 6 defects | "Six critical defects from a large US retail client." | Strong (also in your bullet) |
| 42% to about 72% line coverage | JaCoCo, same packages, before and after | Medium |
| -40% regression defects | about 10 to about 6 per release; team number | Weakest |
| 5 resources | employees, org units, volume drivers, timecards, import jobs; 12 endpoints if pushed | Strong |
| About 180 API tests per merge | REST Assured, about 15 minutes; you wrote most, QA the rest | Strong |
| -50% manual release effort | about 16 to about 8 person-hours per sprint; 3 sprints before vs 3 after | Medium, small sample |
| About 650K values | 40 stores x 8 departments x 672 intervals x 3 series | Medium (arithmetic) |
| About 3 s to about 150 ms blocking | Chrome DevTools + Long Tasks API, CPU slowed 4x, median of 5 runs | Strong if measured |

Prep says: any number not in this table is background only. Do not say it until confirmed.

## 7. Open risks before an interview (the "big guesses")

From the final assistant summary [prep]: retail client; shift billboard services; outage drills; payroll in the APIs; the worker made the API calls; Angular front end; timeline. If any is wrong, that story changes. Full per-bullet [CONFIRM] lists are in 02-session-facts.md.
