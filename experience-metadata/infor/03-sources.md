# Infor: Sources

## 1. Prep files used (read in full or in parts)

| Path | What it supplied |
|---|---|
| /Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/00-overview.md | Shared numbers model (N0-N24), safe-mode rules, timeline, team roles, glossary, bullet rewrites, review log, public-source list |
| /Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/01-spring-cloud-kafka-outbox.md | Bullet 1: architecture, outbox table, relay code, consumer helper, error handling, platform parts, drills, decisions, metrics, [CONFIRM] list, tool docs |
| /Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/02-lfso-defects.md | Bullet 2: LFSO flow, defects D1-D6, deadline chain, coverage work, regression numbers, data safety, decisions, [CONFIRM] list |
| /Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/03-erp-rest-apis-jenkins.md | Bullet 3: 12 endpoints, async job and lease design, timecard export, Jenkinsfile, API tests, security, N16 split, decisions, [CONFIRM] list |
| /Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/04-web-workers-dashboard.md | Bullet 4: before/after profile, worker and pool design, buffer layout, DST handling, cancel and failure rules, numbers, decisions, [CONFIRM] list |

How I read them: the overview in full; for each bullet file, the safe-mode and STAR sections, section 0 (does the bullet make sense), section 3 (deep dive), section 5 (decisions and gaps), section 6 (metrics), section 7 (review log), section 8 (open questions) and section 9 (sources). Section 4 (question banks, about 110-150 questions per file) was not copied; it only restates the deep-dive facts as spoken answers.

## 2. Sessions and memory

| File | What it supplied |
|---|---|
| /Users/nvchinta/.kiro/crew/scratch/3e8dccfd/sessions/infor.md | Your original request and bullets (2026-11-05), the assistant's build and review log, final summary, and the 2026-11-08 summary/years answer |
| /Users/nvchinta/.kiro/crew/scratch/3e8dccfd/sessions/portfolio.md | 2026-11-09 portfolio request; Infor bullets updated to the resume PDF wording (text not shown); no Amazon-internal names |
| /Users/nvchinta/.kiro/crew/workspace/memory/history/2026-11-05.md | Dated notes on the Infor prep session and the final summary |
| /Users/nvchinta/.kiro/crew/workspace/memory/projects.md | Checked; no Infor section found |

## 3. Public docs (named in the prep files; I did not re-fetch them, because no tool or API fact looked doubtful)

Links are copied from the prep files. "Content was rephrased" applies to all rows.

### Infor product and company

| Title | Link | Used for |
|---|---|---|
| Infor Workforce Management (WFM) product page | https://www.infor.com/solutions/human-capital-management/workforce-management | WFM features, context |
| Infor solution summary, "Machine learning forecasting and optimized workforce scheduling" (PDF) | https://dam.infor.com/api/public/content/972a59982e45485b9d5b8264b47a56cd?v=d92ddc75 | LFSO forecast methods (ToHA, regression, ML model), staff groups, rule library |
| Infor docs, WFM summary of releases (listing "Labor Forecasting and Schedule Optimization (LFSO)"; page now redirects) | https://docs.infor.com/wfm/2024/en-us/wfmopolh/summary_of_releases_on-premise/jwn1556811937195.html | LFSO full name |
| Infor WFM healthcare brief (PDF) | https://dam.infor.com/api/public/content/500170ba7a2947ee8d512412e77e59cb?v=11503bbd | Shift billboard, shift swapping |
| Workbrain agrees to $227M takeover (CBC News) | https://www.cbc.ca/news/business/workbrain-agrees-to-227m-takeover-1.635810 | Workbrain acquisition, 2007 |
| Infor buys Workbrain for $227M (InfoWorld) | https://www.infoworld.com/article/2204295/infor-buys-workbrain-for-227m.html | Same |
| Koch Industries completes Infor acquisition (infor.com news) | https://www.infor.com/en-gb/news/koch-industries-completes-infor-acquisition | April 2020 |
| Infor technology (infor.com) | https://www.infor.com/en-ca/technology | Platform runs on AWS |
| Infor Developer Portal, how to call an ION API | https://developer.infor.com/tutorials/enterprise-integration/how-to-call-an-ion-api/ | ION API Gateway and OAuth 2.0 |
| Infor Developer Portal, adding APIs in the Infor OS API Gateway | https://developer.infor.com/tutorials/api-gateway/adding-apis-in-the-infor-os-api-gateway | Authorized apps |
| Infor ION API SDK (GitHub) | https://github.com/infor-cloud/ion-api-sdk/blob/master/DotNetWebClientOAuth2/README.md | Inbound calls need OAuth 2.0 tokens |
| Infor docs, BOD messaging | https://docs.infor.com/ln/latest/fr-fr/lnolh/ffog/ffcommoncommon_ff_bod_messaging.html | BOD = XML with a noun and a verb |
| Infor Developer Portal, ION object schemas | https://developer.infor.com/tutorials/enterprise-integration/customize-object-schema-bod-json-any | ION also carries JSON, CSV |
| Infor support | https://www.infor.com/support | Infor Concierge incidents |
| Infor Design System, enterprise-ng (GitHub) | https://github.com/infor-design/enterprise-ng | Angular wrappers |
| IDS data grid and virtual scroll | https://design.infor.com/web-components/data-grid/ ; https://design.infor.com/web-components/virtual-scroll/ | Grid options |
| Infor Hyderabad campus news | https://www.infor.com/news/infor-development-campus-hyderabad-india | Oct 2022 campus |
| ETHRWorld, Infor to double Hyderabad tech talent | https://hr.economictimes.indiatimes.com/news/industry/infor-to-double-its-hyderabad-tech-talent-to-7000-in-3-years/117738446 | Hyderabad share of engineers |

### Laws and standards

| Title | Link | Used for |
|---|---|---|
| Chicago Fair Workweek FAQ (PDF) | https://www.chicago.gov/content/dam/city/depts/bacp/OSL/faqfairworkweekv2final.pdf | Predictability pay, rest 10 hours at 1.25x |
| Fox Rothschild, end of moratorium on private actions (Chicago) | https://www.foxrothschild.com/labor-employment/publications/new-year-brings-end-to-moratorium-on-private-actions-for-violations-of-chicagos-fair-workweek-ordinance | Private lawsuits from Jan 2021; notice rule |
| Jackson Lewis, Chicago predictive scheduling law | https://www.jacksonlewis.com/insights/final-part-chicagos-predictive-scheduling-law-go-effect-2021 | 10 and 14 day notice |
| Oregon BOLI predictive scheduling (PDF) | https://www.oregon.gov/boli/employers/Documents/BOLI_Printable_Predictive_Scheduling.pdf | 14 days, extra pay |
| NYC retail Fair Workweek FAQ (PDF) | https://home3.nyc.gov/assets/dca/downloads/pdf/workers/FAQs-FairWorkweek-Retail.pdf | 72 hours' notice |
| RFC 7807, Problem Details for HTTP APIs | https://www.rfc-editor.org/rfc/rfc7807 | `application/problem+json` |
| IETF draft, The Idempotency-Key HTTP Header Field | https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ | Idempotency-Key behavior (still a draft) |
| US Naval Observatory, daylight saving time | https://aa.usno.navy.mil/faq/daylight_time | DST dates |
| CRS fact sheet (PDF) and calendardate.com | https://www.congress.gov/crs_external_products/R/PDF/R44279/R44279.18.pdf ; https://www.calendardate.com/thanksgiving_2021.htm | Thanksgiving is the fourth Thursday |

### Tool docs (bullet 1)

| Title | Link | Used for |
|---|---|---|
| Transactional outbox (microservices.io) | https://microservices.io/patterns/data/transactional-outbox.html | Dual-write problem, polling vs log tailing, idempotent consumers |
| Debezium Outbox Event Router | https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html | Default outbox columns, aggregateid as key |
| Kafka 3.0 producer configs | https://kafka.apache.org/30/configuration/producer-configs/ | `acks`, idempotence, `delivery.timeout.ms`, `max.block.ms`, `buffer.memory` |
| Kafka 3.0 upgrade notes | https://kafka.apache.org/30/getting-started/upgrade/ | New defaults, 3.0.0/3.1.0 idempotence bug, `IDEMPOTENT_WRITE` |
| Kafka 2.1 producer configs | https://kafka.apache.org/21/configuration/producer-configs/ | `acks=1` default before 3.0 |
| Spring for Apache Kafka 2.8 reference | https://docs.spring.io/spring-kafka/docs/2.8.0/reference/html/ | `DefaultErrorHandler`, `BackOff`, recoverer, manual ack, idempotent receiver |
| Spring Cloud 2020.0 (Ilford) release | https://spring.io/blog/2020/12/22/spring-cloud-2020-0-0-aka-ilford-is-available | Bootstrap off, `spring.config.import`, Netflix modules removed |
| Spring Cloud Config reference | https://docs.spring.io/spring-cloud-config/docs/current/reference/html/ | `configserver:` import, fail-fast, retry |
| Spring Cloud Netflix (Eureka) 3.1.x | https://docs.spring.io/spring-cloud-netflix/docs/3.1.x/reference/html/ | 30 s heartbeat, defaults |
| Spring Cloud Gateway 3.1.x | https://docs.spring.io/spring-cloud-gateway/docs/3.1.x/reference/html/ | Retry filter defaults, StripPrefix |

### Tool docs (bullet 2)

| Title | Link | Used for |
|---|---|---|
| ZonedDateTime Javadoc, Java 11 | https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/time/ZonedDateTime.html | Gap and overlap, `now(Clock)` |
| ZoneRules Javadoc, Java 11 | https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/time/zone/ZoneRules.html | `getTransition`, `getValidOffsets` |
| Clock Javadoc, Java 11 | https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/time/Clock.html | Injectable clock |
| BigDecimal Javadoc, Java 11 | https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/math/BigDecimal.html | `valueOf(double)` vs constructor |
| JUnit 5 User Guide 5.8.2 | https://docs.junit.org/5.8.2/user-guide/ | `@ParameterizedTest`, `@MethodSource` |
| JaCoCo coverage counters | https://www.jacoco.org/jacoco/trunk/doc/counters.html | Line, branch, instruction counters |
| PIT mutation testing | https://pitest.org/ | Why line coverage does not measure test quality |

### Tool docs (bullet 3)

| Title | Link | Used for |
|---|---|---|
| Jenkins Pipeline syntax | https://www.jenkins.io/doc/book/pipeline/syntax/ | Declarative sections, `when`, `input` |
| SonarQube Scanner steps for Jenkins | https://jenkins.io/doc/pipeline/steps/sonar | `waitForQualityGate` |
| SonarQube docs, pipeline pause and webhook | https://docs.sonarsource.com/sonarqube-server/10.7/analyzing-source-code/ci-integration/jenkins-integration/pipeline-pause | Webhook to Jenkins |
| springdoc-openapi | https://springdoc.org/getting-started.html ; https://springdoc.org/features.html | OpenAPI 3 spec, Swagger UI |
| REST Assured usage guide | https://github.com/rest-assured/rest-assured/wiki/Usage | given/when/then |

### Tool docs (bullet 4)

| Title | Link | Used for |
|---|---|---|
| MDN, Using Web Workers | https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Using_web_workers | No DOM, `fetch` in workers, messages copied |
| MDN, Transferable objects | https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Transferable_objects | Zero-copy `ArrayBuffer` |
| MDN, Structured clone algorithm | https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Structured_clone_algorithm | Deep copy |
| MDN, PerformanceLongTaskTiming | https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongTaskTiming | Long task = 50 ms |
| MDN, PerformanceEventTiming | https://developer.mozilla.org/en-US/docs/Web/API/PerformanceEventTiming | Input delay |
| web.dev, Total Blocking Time | https://web.dev/articles/tbt | Blocking time definition |
| Chrome DevTools, Analyze runtime performance | https://developer.chrome.com/docs/devtools/performance | 4x CPU slowdown |
| Chromium issue, CPU throttling not applied to workers | https://issues.chromium.org/issues/383348380 | Throttling caveat |
| Chromium issue, hang dialog timeout | https://issues.chromium.org/issues/41412487 | "Page Unresponsive" claim |
| Angular, Web workers guide | https://angular.dev/ecosystem/web-workers | `ng generate web-worker`, fallback advice |
| Angular v13 announcement | https://blog.angular.io/angular-v13-is-now-available-cce66f7bc296 | IE11 removed |
| MDN, `navigator.hardwareConcurrency` | https://developer.mozilla.org/en-US/docs/Web/API/Navigator/hardwareConcurrency | Pool size |
| MDN, `SharedArrayBuffer` | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer | Cross-origin isolation |
| MDN, CSP `worker-src` | https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy/worker-src | Worker CSP |
| Microsoft, IE11 end of support | https://learn.microsoft.com/en-us/lifecycle/announcements/internet-explorer-11-end-of-support | Browser support |

## 4. Items the prep took from general knowledge (not fetched; treat as unverified)

From the prep's own notes: Testcontainers' new port after stop/start and its pause and Toxiproxy options; Spring Kafka's container commit since 2.3; Postgres HOT updates and `ON CONFLICT`; Eureka's "about twice the lease" note, 90-second lease, 30-second registry fetch and 85% self-preservation threshold; Spring Cloud LoadBalancer's 35-second cache; Kafka's 7-day default retention; Postgres advisory locks being per session; the 30 s broker default of `replica.lag.time.max.ms` since Kafka 2.5; FCM and APNs having no delivery lookup; ShedLock 4.x JDBC lock table and `usingDbTime()`.

## 5. What was not verified

- No fact about your real work at Infor was verified. The only [you said] facts are the bullets, title, dates, company and the context you pasted.
- Service names, class names, table names, topic names, numbers, dates inside the stories, the client, the team and tool versions are models from the prep ("made up" in the prep files).
- I did not re-fetch public docs. Doc links were copied from the prep files; some pages (the Infor docs WFM listing) are noted there as now redirecting.
