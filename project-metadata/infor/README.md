# Infor (June 2021 to May 2022): project metadata

Role: Associate Software Engineer, Infor (India) Pvt. Ltd, Hyderabad, India, on the Workforce Management (WFM) product. Four projects, each explained by one resume bullet. Every file describes the whole system and the whole team's work.

## Projects

1. Spring Cloud services and the Kafka transactional outbox (February to May 2022). Five Spring Boot services pass shift-change events through Kafka (Eureka discovery, Spring Cloud Config, Gateway routing). Three publish events, so three use a transactional outbox: the event is saved in the same database transaction as the change and a relay sends it to Kafka. Consumers skip duplicates. Staging drills: 0 of about 45,000 events lost in a 15-minute Kafka outage.
2. Six critical forecasting and scheduling defects in the LFSO module of WFM for a Fortune 500 US retailer (July to November 2021). Mostly time and calendar edge cases. Fixes plus about 140 JUnit tests raised line coverage from about 42% to about 72% and regression defects fell about 40%.
3. REST APIs linking WFM to the client's ERP and payroll systems, with Jenkins CI (late August to December 2021). Five resources and 12 endpoints on Spring Boot, with about 180 API regression tests on every merge. Manual release work per sprint fell about 50%.
4. Web Workers for the data-heavy labor dashboard (December 2021 to January 2022). Fetch, parse and aggregation of about 650,000 labor values moved into a Web Worker pool. Main-thread blocking fell from about 3 s to about 150 ms.

## Resume bullets (current wording)

1. Engineered a Kafka transactional outbox for a 5-service Spring Boot event flow (Eureka discovery, Spring Cloud Config, Gateway routing), losing 0 of ~45K events in a 15-minute Kafka outage drill.
2. Resolved 6 critical forecasting and scheduling defects in Infor WFM's LFSO module for a Fortune 500 retailer, raising JUnit line coverage from 42% to 72% and cutting regression defects by 40%.
3. Developed Spring Boot REST APIs linking Infor WFM to client ERP and payroll systems, and automated 180 API regression tests on every merge in Jenkins, halving manual release effort per sprint.
4. Overhauled dashboard data loading by moving fetch, parse and aggregation of ~650K labor values into a Web Worker pool, cutting main-thread blocking from ~3 s to ~150 ms.

Earlier wording of bullets 2 to 4:

2. "LFSO Module: Diagnosed and resolved 6 critical scheduling/forecasting defects in the WFM LFSO module for a Fortune 500 client, expanding JUnit test coverage by 30% and reducing regression failures by 40%."
3. "Developed RESTful APIs for ERP system integration with Spring Boot, deployed via Jenkins CI/CD -- reducing manual release effort by 50% per sprint with automated regression on every merge."
4. "Optimized frontend performance by implementing web workers for concurrent API calls, eliminating UI blocking on data-heavy dashboard views."

The "30%" in the earlier bullet 2 means 30 percentage points of line coverage (about 42% to about 72%), not a relative 30% rise. "Regression failures" became "regression defects": the count of defects per quarterly release where a change broke something that worked before.

Earlier wording of bullet 1: "Architected resilient Spring Boot microservices with Eureka service registry, Spring Cloud Config, and API gateway routing; implemented Kafka-based transactional outbox pattern guaranteeing reliable event delivery across 5 distributed services during outages."

## Files

| File | What it holds |
|---|---|
| README.md | This overview |
| 00-context.md | The company, the product, the client, the team, the technology, the timeline and how the four projects fit together |
| 01-spring-cloud-kafka-outbox-part-1.md | Project 1, sections 1 to 8: summary, problem, goals, architecture, data model, interfaces, configuration |
| 01-spring-cloud-kafka-outbox-part-2.md | Project 1, sections 9 to 22: flows, reliability, security, scale, tests, rollout, monitoring, incidents, metrics, decisions, limits, timeline, lessons |
| 02-lfso-defects-part-1.md | Project 2, sections 1 to 9.3: summary, problem, goals, architecture, data model, interfaces, configuration, flows A to C |
| 02-lfso-defects-part-2.md | Project 2, sections 9.4 to 22: flows D to J, reliability, testing, rollout, incidents, results, decisions, timeline, lessons |
| 03-erp-rest-apis-jenkins-part-1.md | Project 3, sections 1 to 9: the ERP and payroll REST APIs, architecture, data, interfaces and flows A to J |
| 03-erp-rest-apis-jenkins-part-2.md | Project 3, sections 10 to 22: reliability, security, scale, tests, the Jenkins pipeline and rollout, results, decisions and limits |
| 04-web-workers-dashboard.md | Project 4: the Web Worker pool for the labor dashboard |
| glossary.md | Terms and public reference links |

Files 02 (part 2), 03 (part 1 and part 2) and 04 each end with their own Glossary section. File 01 uses glossary.md.
