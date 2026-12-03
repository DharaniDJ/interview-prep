# Rheem: glossary

## Terms

| Term | Meaning |
|---|---|
| CI/CD | Build and test every change automatically (CI), then ship it automatically (CD) |
| Jenkins pipeline, Jenkinsfile | The steps of a build, written as code in a file named Jenkinsfile |
| Freestyle job | An older Jenkins job type configured in the web interface, not as code. It cannot call a shared-library step |
| Shared library | Pipeline code kept in one git repository. Many Jenkinsfiles use it, so a fix happens in one place |
| Agent, label | A machine that runs pipeline steps. A label (for example one for the hardware lab) picks the right machine |
| Webhook, callback | One system sends an HTTP message to another when something happens. "Callback" here means the service then calls Jenkins back for details |
| Event-driven | Work starts when an event arrives, not on a timer |
| Polling | Asking again and again on a timer whether something new exists |
| REST | Talking to a service with HTTP methods (GET, POST, PUT, PATCH) and JSON |
| Spring Boot | A Java framework for building small web services quickly |
| JUnit report | The XML test report format that Jenkins stores and shows |
| Jama test case | The written test: steps and expected results |
| Jama test plan | The set of test cases for a release |
| Jama test group | A way to organize test cases inside a plan |
| Jama test cycle | One execution of a plan, for example one release-candidate build. Creating it creates the test runs |
| Jama test run | One test case inside one cycle, with a status: PASSED, FAILED, BLOCKED, NOT_RUN or INPROGRESS |
| Traceability | The link from a requirement to the tests that check it and their results |
| Release candidate | A build proposed for release |
| Merge smoke build | A quick build run on each merge; not sent to Jama |
| Unmapped test | An automated test whose name has no Jama key, or whose key is not in the plan |
| HIL bench | Hardware-in-the-loop: a real control board on a desk, wired to a PC that can power-cycle it, flash it and read its data |
| MQTT | A light messaging protocol for IoT. Devices and apps publish and subscribe to topics |
| Desired and reported state | The app writes what it wants (desired). The device answers with what it is doing (reported) |
| Appium | A tool that drives a real phone app like a robot user |
| Flaky test | A test that passes and fails on the same code |
| False alarm | A red result (FAILED or BLOCKED) that was not a product bug |
| Regression suite | Tests that check that old features still work after a change |
| Idempotent | Doing it twice has the same result as doing it once |
| At-least-once delivery | Every message is delivered one or more times; repeats are made harmless by idempotent handling |
| Lease | A time-limited claim on a queue row; if the worker dies, the claim expires and another worker can take it |
| SKIP LOCKED | A database option that lets a worker skip rows other workers have locked, so workers do not wait on each other |
| Backoff | Waiting longer after each failed try, so a service is not overloaded |
| Rate limit, HTTP 429 | A service saying "too many requests, slow down" |
| HMAC signature | A code made from the message and a shared secret. It proves who sent the message and that nobody changed it |
| OAuth client credentials | A way for a service account to get an expiring bearer token with an id and a secret |
| Median, 90th percentile | The middle value, and the value that 9 in 10 results stay below |
| WireMock | A fake HTTP server used in tests to stand in for Jama and Jenkins, including slow answers and errors |
| Testcontainers | A test library that starts a real database in a container for a test |
| Mockito | A Java library that makes stand-in objects for unit tests |
| Micrometer | A Java metrics library; counters and timers come from it |
| Actuator | The Spring Boot part that adds a health check and metrics endpoints |
| JSON Patch | A list of small operations (such as "replace this field") sent in a PATCH call |
| Triage | Deciding why a test failed: product bug, test problem or environment |
| Evidence bundle | The set of files a test run archives (logs, timeline, steps file) |
| Shard | One slice of a test suite run on its own bench or agent |
| Bench health check | A check that a test bench works before tests run on it |
| Sweeper | A scheduled job that returns events with an expired lease to the queue |
| Dead event | An event that kept failing for 24 hours; it is parked and an alert goes out |
| Unmapped list | The tests of a sync that have no Jama key or whose key is not in the plan |
| Reconcile | The nightly check that lists recent builds and syncs any that have no finished event |
| Dispatcher | The scheduled job that claims waiting events and hands them to worker threads |
| Readiness check | The worker lists a new cycle's runs and compares their count with the number of cases in the included groups, about every 16 seconds, until Jama has built them all |
| Flagged event | An event whose counts do not add up. It is set to failed with a chat alert, and a replay runs it again |
| Named Creator licence | The Jama licence type that is allowed to use the REST API. The service account has one |

## Public references

| Title | Public link |
|---|---|
| Jama REST API Cookbook (Test Center objects, test-run flow, PATCH and PUT examples, valid status values) | https://dev.jamasoftware.com/cookbook/ |
| Jama REST API reference (endpoint list, test runs, attachments, page size cap of 50) | https://rest.jamasoftware.com/ |
| Jama's official Python client (OAuth client credentials, token refresh, 429 handling, test-cycle creation) | https://github.com/jamasoftware-ps/py-jama-rest-client |
| Jama support center: REST API endpoints and functional behavior, including the article on REST API throttle limits (HTTP 429) | https://support.jamasoftware.com/hc/en-us/sections/47014780579213-REST-API-Endpoints-Functional-Behavior |
| Jama help: REST API and extensibility (REST access needs a Named Creator licence) | https://help.jamasoftware.com/ah/en/getting-to-know-jama-connect-features/rest-api-and-extensibility.html |
| Jenkins HTTP Request plugin step | https://www.jenkins.io/doc/pipeline/steps/http_request/ |
| Jenkins Remote Access API (JSON API, tree and depth parameters, API tokens) | https://www.jenkins.io/doc/book/using/remote-access-api/ |
| Jenkins Lockable Resources plugin | https://github.com/jenkinsci/lockable-resources-plugin |
| WireMock documentation | https://wiremock.org/docs/ |
| Testcontainers documentation | https://testcontainers.com/ |
| Micrometer documentation | https://micrometer.io/docs |
| Spring Boot Actuator documentation | https://docs.spring.io/spring-boot/reference/actuator/index.html |
| Rheem EcoNet feature page | https://www.rheem.com/econet/ |
| Open-source EcoNet client (REST, MQTT topics, fields, modes) | https://github.com/w1ll1am23/pyeconet |

Content from these sources was rephrased for licensing compliance.
