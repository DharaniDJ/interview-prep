# Infor glossary

Shared across all four Infor projects.

## Terms

| Term | Meaning |
|---|---|
| WFM | Workforce management: forecasting work, scheduling staff, tracking time, paying correctly |
| LFSO | Labor Forecasting and Schedule Optimization, the WFM module that forecasts demand and builds schedules |
| Volume driver | The thing that creates work in a store, such as sales, transactions or items scanned |
| Interval | A small block of time, here 15 minutes. A day has 96 of them. |
| Labor standard | A rule that turns volume into staff, such as one cashier for every 25 transactions in 15 minutes |
| Staff requirement | How many people each department needs in each interval |
| ToHA | Trend of historical averages: a forecast from averages of past weeks, adjusted by the recent trend |
| Schedule optimization | Assigning shifts to employees so requirements are covered, rules are kept and cost stays low |
| DST | Daylight saving time. A spring day has 23 hours (92 intervals); a fall day has 25 (100 intervals). |
| Fair Workweek | US city and state laws on schedule notice, rest between shifts and pay for late changes |
| Shift billboard | Where employees see open shifts and pick up or swap them |
| Microservice | A small service that owns one job and its own data, deployed on its own |
| Eureka | A service registry. Services register their address; others look them up by name. |
| Spring Cloud Config | A server that gives each service its settings, usually from a Git repository |
| API gateway | One front door that routes each request to the right service and checks tokens |
| Kafka | A durable, distributed event log. Producers write events to topics; consumers read them. |
| Topic, partition, offset | A topic is a named stream, split into partitions. An offset is a message's position in a partition. Order holds inside one partition. |
| Dual write | Writing to two systems (database and Kafka) separately. If one fails, they disagree. |
| Transactional outbox | Save the business change and the event in the same database transaction. A relay sends the event to Kafka later. |
| Relay | A small background job that sends saved events to Kafka |
| At-least-once | Every event is delivered, but some may arrive twice |
| Idempotent | Doing it twice has the same effect as doing it once |
| Dead-letter topic | A side topic for messages that keep failing, so they do not block the others |
| CDC | Change data capture: reading the database log instead of polling a table |
| Starter | A small shared library that a Spring Boot service adds to get a feature (here, the outbox library) |
| ShedLock | A library that keeps one row per lock name in the database so only one instance runs a scheduled job |
| ACL | Access control list: which identity may read or write which Kafka topic |
| TLS, SASL | TLS encrypts the connection to Kafka. SASL is the way a client proves who it is. |
| JWT | JSON Web Token: a signed token that carries claims such as the tenant, sent with each request |
| p95 | The 95th percentile: 95 of 100 measurements are at or below this value |
| Replication factor, min in-sync replicas | The number of broker copies of each partition, and how many copies must have a write before it counts as confirmed |
| Rebalance | Kafka moves partitions between the consumers of a group, for example when one joins or leaves. Some records may be delivered again. |
| Consumer lag | How far a consumer group is behind the newest record in a partition |
| Circuit breaker | A guard that stops calls to a failing system for a while so it is not hammered and callers fail fast |
| Vacuum, HOT update | PostgreSQL cleans dead row versions with vacuum. A HOT update is a cheap in-place update that is possible only when no indexed column changes. |
| Flyway | A tool that applies versioned database changes (migrations) when a service deploys |
| Testcontainers | A Java library that starts real services (such as PostgreSQL and Kafka) in Docker for tests |
| Toxiproxy | A proxy that adds network faults, such as a cut connection, between an app and a service in tests |
| Micrometer | A metrics library for Java services |
| Resilience4j | A Java library for circuit breakers and retries |
| Debezium | A tool that reads a database log and publishes changes to Kafka |
| Kafka Connect | A Kafka component that runs connectors, such as Debezium, that move data in and out of Kafka |
| FCM, APNs | Google's and Apple's push notification services. Neither lets a sender look up whether a message was delivered. |
| Predictability pay | Extra pay a Fair Workweek law requires when an employer changes a posted schedule late |
| Staff group | A group of employees scheduled under the same rules in LFSO |
| Severity | The urgency level of a support incident. Severity 1 is the highest. |
| Workbrain | The Toronto company whose workforce software became Infor WFM |
| Infor Design System | The open-source component library (IDS Enterprise, once called SoHo) used by Infor web apps |
| JSONB | PostgreSQL's binary JSON column type |
| Aggregate | The thing an event is about, such as a shift change. Its ID is the Kafka key and its version goes up on each change. |
| Idempotency key | A value sent with a request (here the event ID) so the receiver can drop a repeat |
| Outbox library | The shared library that adds an outbox row in the business transaction and runs the relay |
| ION, BOD | Infor's integration layer, and its standard business messages |
| OAuth 2.0 | A standard way to get an access token and send it with each API call |
| Jenkinsfile | The build pipeline, written as code and kept in the repository |
| JaCoCo | A Java tool that measures which lines and branches the tests run |
| REST Assured | A Java library for writing API tests |
| Web Worker | A browser feature that runs JavaScript on a background thread |
| Main thread | The one browser thread that runs page scripts, layout and painting. If it is busy, the page freezes. |
| Long task | Main-thread work that takes 50 ms or more. Chrome flags it. |
| Transferable | Data (such as an array buffer) that moves between threads without being copied |
| Heartbeat and lease (Eureka) | A service sends a heartbeat every 30 s to renew its registration. With no heartbeat for 90 s the registry drops it |
| UUID | A 128-bit random identifier; here it is the event ID, created when the outbox row is written |
| In-sync replica | A broker copy of a partition that is fully caught up with the leader |
| Notice window | The number of days before a shift that a schedule change must be announced, set by each location's law |
| Consent log | The append-only record of every shift swap request and approval, kept for years for audits |
| Parked row | An outbox row a person set aside so the relay skips it until it is fixed |
| Auto-configuration | Spring Boot's way of setting up beans from the libraries on the class path, so little manual setup is needed |
| p99 | The value that 99 of 100 measurements stay under |
| Two-phase commit (XA) | A protocol that commits one change across two systems together. Kafka does not support it |
| Advisory lock | A PostgreSQL lock the application names itself. A session lock belongs to one database connection; a transaction lock ends with the transaction |
| Fencing | A guard that stops a late or old worker from changing a row that has moved on (here, update only where the status is still pending) |
| Probe | Sending the first record alone to learn quickly whether Kafka is reachable |
| Partial index | An index over only the rows that match a condition, such as pending rows |
| Skip locked | A PostgreSQL option that lets parallel workers skip rows another worker holds |
| Acknowledgements (acks) | How many Kafka replicas must hold a write before the producer is told it succeeded |
| Idempotent producer | A Kafka producer setting that drops duplicate and reordered writes caused by its own retries |
| In-flight requests | Unanswered requests a producer has open on one connection |
| Linger | How long a producer waits to fill a batch before sending |
| Consumer group | Consumers that share the partitions of a topic so each record is read by one member |
| State consumer / event consumer | A state consumer needs only the latest state of a change; an event consumer needs every event |
| Multi-tenant, tenant | One system serving many customers, each a tenant, kept apart by a tenant ID |
| Aggregate version | A number that goes up by one on each change of the same shift change |
| Backoff | A growing wait between retries |
| Dead-letter replay | Republishing messages from the dead-letter topic to the main topic after the cause is fixed |
| Row lock | A database lock on one row so only one writer changes it at a time |
| Autovacuum | The PostgreSQL job that cleans dead row versions |
| Spring Cloud LoadBalancer | The client-side load balancer that picks an instance from the registry |
| Spring Cloud Bus | A way to broadcast a refresh event to all instances |
| Actuator refresh | An endpoint that reloads refreshable settings without a restart |
| Resource server | A service that checks the JWT sent with each request |
| Quality gate | A pass-or-fail check on code quality that can stop a build |
| Change request | A formal request to change production, approved before the platform team deploys |
| Fair Workweek record-keeping | The duty of covered employers to keep schedule and consent records for a set period |

## Public references

| Title | Public link |
|---|---|
| Infor WFM product page | https://www.infor.com/solutions/human-capital-management/workforce-management |
| Infor solution summary: machine learning forecasting and optimized workforce scheduling | https://dam.infor.com/api/public/content/972a59982e45485b9d5b8264b47a56cd?v=d92ddc75 |
| Infor docs: WFM summary of releases (LFSO listed as a module) | https://docs.infor.com/wfm/2024/en-us/wfmopolh/summary_of_releases_on-premise/jwn1556811937195.html |
| Infor WFM healthcare brief (shift billboard, shift swapping) | https://dam.infor.com/api/public/content/500170ba7a2947ee8d512412e77e59cb?v=11503bbd |
| Infor acquisition completed (April 2020), Infor news | https://www.infor.com/en-gb/news/koch-industries-completes-infor-acquisition |
| Infor buys Workbrain (2007), CBC News | https://www.cbc.ca/news/business/workbrain-agrees-to-227m-takeover-1.635810 |
| Infor buys Workbrain (2007), InfoWorld | https://www.infoworld.com/article/2204295/infor-buys-workbrain-for-227m.html |
| Infor technology and AWS | https://www.infor.com/en-ca/technology |
| ION API Gateway and calling ION APIs with OAuth 2.0 | https://developer.infor.com/tutorials/enterprise-integration/how-to-call-an-ion-api/ |
| Infor Hyderabad campus news | https://www.infor.com/news/infor-development-campus-hyderabad-india |
| Infor Hyderabad talent plans | https://hr.economictimes.indiatimes.com/news/industry/infor-to-double-its-hyderabad-tech-talent-to-7000-in-3-years/117738446 |
| Infor support | https://www.infor.com/support |
| Infor Design System, Angular wrappers | https://github.com/infor-design/enterprise-ng |
| Chicago Fair Workweek FAQ | https://www.chicago.gov/content/dam/city/depts/bacp/OSL/faqfairworkweekv2final.pdf |
| Chicago notice rule: Fox Rothschild | https://www.foxrothschild.com/labor-employment/publications/new-year-brings-end-to-moratorium-on-private-actions-for-violations-of-chicagos-fair-workweek-ordinance |
| Chicago predictive scheduling: Jackson Lewis | https://www.jacksonlewis.com/insights/final-part-chicagos-predictive-scheduling-law-go-effect-2021 |
| Oregon predictive scheduling | https://www.oregon.gov/boli/employers/Documents/BOLI_Printable_Predictive_Scheduling.pdf |
| New York City retail Fair Workweek | https://home3.nyc.gov/assets/dca/downloads/pdf/workers/FAQs-FairWorkweek-Retail.pdf |
| Transactional outbox pattern | https://microservices.io/patterns/data/transactional-outbox.html |
| Debezium Outbox Event Router | https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html |
| Kafka 3.0 producer configs | https://kafka.apache.org/30/configuration/producer-configs/ |
| Kafka 3.0 upgrade notes | https://kafka.apache.org/30/getting-started/upgrade/ |
| Kafka 2.1 producer configs | https://kafka.apache.org/21/configuration/producer-configs/ |
| Spring for Apache Kafka 2.8 reference | https://docs.spring.io/spring-kafka/docs/2.8.0/reference/html/ |
| Spring Cloud 2020.0 release | https://spring.io/blog/2020/12/22/spring-cloud-2020-0-0-aka-ilford-is-available |
| Spring Cloud Config reference | https://docs.spring.io/spring-cloud-config/docs/current/reference/html/ |
| Spring Cloud Netflix Eureka reference | https://docs.spring.io/spring-cloud-netflix/docs/3.1.x/reference/html/ |
| Spring Cloud Gateway 3.1 reference | https://docs.spring.io/spring-cloud-gateway/docs/3.1.x/reference/html/ |
| ShedLock | https://github.com/lukas-krecan/ShedLock |
| Flyway documentation | https://documentation.red-gate.com/flyway |
| Testcontainers for Java | https://java.testcontainers.org/ |
| Toxiproxy | https://github.com/Shopify/toxiproxy |
| Resilience4j | https://resilience4j.readme.io/ |
| Micrometer | https://micrometer.io/docs |
| Kafka documentation (Kafka Connect, ACLs, consumer groups) | https://kafka.apache.org/documentation/ |
| PostgreSQL partial indexes | https://www.postgresql.org/docs/current/indexes-partial.html |
| PostgreSQL heap-only tuples (HOT) | https://www.postgresql.org/docs/current/storage-hot.html |
| JSON Web Token (RFC 7519) | https://datatracker.ietf.org/doc/html/rfc7519 |
| Firebase Cloud Messaging | https://firebase.google.com/docs/cloud-messaging |
| Apple Push Notification service | https://developer.apple.com/documentation/usernotifications |
| Spring Security resource server | https://docs.spring.io/spring-security/reference/servlet/oauth2/resource-server/index.html |
| Spring Cloud LoadBalancer | https://docs.spring.io/spring-cloud-commons/docs/current/reference/html/#spring-cloud-loadbalancer |
| Spring Cloud Bus | https://docs.spring.io/spring-cloud-bus/docs/current/reference/html/ |
| PostgreSQL advisory locks | https://www.postgresql.org/docs/current/explicit-locking.html#ADVISORY-LOCKS |
| PostgreSQL INSERT ON CONFLICT | https://www.postgresql.org/docs/current/sql-insert.html |
| Kafka broker configs (replica lag, log retention) | https://kafka.apache.org/documentation/#brokerconfigs |
| Spring Retry | https://github.com/spring-projects/spring-retry |
| Kafka 2.8 upgrade notes (idempotent write permission) | https://kafka.apache.org/28/documentation.html#upgrade |
| Chicago Fair Workweek Ordinance, chapter 6-110 | https://codelibrary.amlegal.com/codes/chicago/latest/chicago_il/0-0-0-2639907 |
