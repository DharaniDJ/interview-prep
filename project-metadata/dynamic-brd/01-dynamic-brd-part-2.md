# Dynamic BRD, part 2 (section 9 Flows 3 to 7, then sections 10 to 22)

Part 1 holds sections 1 to 8 and section 9 Flows 1 and 2 (summary, architecture, data, interfaces, the launch BRD flow and the full rendering path). This part starts with the rest of section 9 (Flows 3 to 7). This part covers reliability, security, performance, testing, rollout, monitoring, incidents, metrics, decisions, limits, timeline, lessons and the figures that differ between sources.

## 9. End-to-end flows, continued (Flows 3 to 7)

### Flow 3. BRD versioning (pointer, workflow record, fetch at a version, edit, confirm gate)

Trigger: a feature owner publishes a new form version; a client starts, submits or edits a feature launch.

| # | Part | Action | Data |
|---|---|---|---|
| 1 | Config store | Publish a version: add a new BRD-table record with a new BRD version, then move the BRD version pointer in the registry table. Rule: old versions stay and are never edited. The two tables refresh as separate snapshots, so the order matters: add the record, wait until it is in the production snapshot, then move the pointer | two records |
| 2 | Get-feature-detail activity | Returns the pointer as the feature's BRD version (September 11, 2026) | |
| 3 | Workflow service, start | Resolves the BRD version: the approved version for the workflow (from the approved-version registry, dialed up behind feature-flag treatments) or "1.0" as the fallback; if the input has a feature id, the registry reader's BRD version for that feature and product type replaces it when the config store has a value. Builds metadata (workflow context, BRD version) and writes it to the workflow execution record. The workflow version and the BRD version are resolved by two separate calls so they can be dialed up behind different feature flags | execution record |
| 4 | Workflow service, restart | Reads the old record, reuses the recorded context, and carries forward the workflow version and BRD version to the new record (hop 11b steps 74a to 74d) | |
| 5 | Facades, fetch at a version | The page-components call sends the BRD version from the provider (default "1.0"); the back end passes it into the lookup context. The model says an omitted value means latest, but the code passes null into the lookup, which misses | |
| 6 | Feature adoption website | The dashboard and standalone review read a BRD-version URL parameter and default to "1.0". Nothing writes that parameter. A test states that the dashboard URL omits the version even when the config store returns "2.5", "until a per-feature resolution is added" | |
| 7 | Cache key | Includes the BRD version, so two versions never share a cache entry; the key is rebuilt to evict it on a version mismatch | |
| 8 | Lock | After submit the review is locked behind a controlled Edit action; the confirm gate and the edit lock apply the launch workflow platform's task-criteria rule | |
| 9 | Edit | See Flow 2, hop 11 | |
| 10 | Confirm gate | See Flow 2, hop 10 | |

Intended read path for a second version (not wired today): (1) the launch's workflow execution record holds the BRD version fixed at start; (2) the page reads that version (input: launch id; output: version) and sends it as the BRD version in the page-components call; (3) the back end passes it into the lookup context with the feature id, product type and ANY (output: that version's field records); (4) the cache key already includes the BRD version, so two versions never share an entry. Today the dashboard and the standalone review send "1.0", so step 2 is missing.

Failure paths: a config-store failure makes the registry reader return empty, so a launch silently keeps the static "1.0". A pointer moved to a version with no BRD record makes the lookup throw an illegal-state error, shown as the error alert (not tested, because only version "1.0" exists in the snapshots seen). The old-version read path is therefore not wired end to end: the workflow record stores the version and the API accepts it, but the page asks for "1.0".

Why a version at all: a client answers a form, and workflow tasks are built from those answers. If an owner later changes the form, a client who already submitted must still see what they answered and their workflow must match. Without a version, one config change could break every in-flight launch. When the version locks: at workflow start (when the client clicks Continue on the details page and create-launch-input starts the workflow run), which is also when the workflow graph is fixed, so the two are locked together. The early design said "at submit"; the final design changed it. If the pointer moves while a client is still filling the form, the client keeps the version from start, which matches the workflow graph. The launch workflow platform's design wanted auto-upgrade for safe changes; that was cut.

How breaking changes are detected: they are not detected automatically. Both designs left deep diffing out of scope. The rule is process: a change that would break a submitted form must be a new version. The next step would be a check in the config-change flow that compares old and new trees.

```
Config store: new BRD record (v2) -> move pointer to v2
Start: create-launch-input -> workflow service start -> registry reader BRD version -> record metadata BRD version = v2
Read:  page components (BRD version = v) -> lookup (feature, product type, ANY, v)   [page sends "1.0" today]
Edit:  clone-launch-input -> draft record version; restart carries the BRD version forward
```

### Flow 4. Workflow start and the BRD intake task

Trigger: create-launch-input with operation type feature adoption.

| # | Part | Action | Data |
|---|---|---|---|
| 1 | Registry reader | Gets the workflow name for the feature and product type (no country key since November 3, 2026; the page and detail lookups send ANY); a missing name throws an invalid-input error | for example the free-trial web-subscription workflow |
| 2 | Launch input creator | Writes the launch record to the launch-input table | |
| 3 | Launch input creator | For any workflow not in the legacy list, generates a workflow execution id and starts the workflow with feature-flag treatments, feature id and country. The legacy path (in-app purchase and à la carte workflows not yet migrated) sends an intake notification instead | workflow execution record |
| 4 | Workflow service | Resolves the context from the approved workflow version, falling back to the live version with a warning log; the context label equals the version number | |
| 5 | Workflow definition | Each feature DAG declares a BRD intake node first, and every other node lists it as a dependency. 17 DAG files exist; two were opened and both start at the BRD intake node | The BRD intake task waits for the UI. It is blocking, an event watcher, with a 14-day SLA |
| 6 | Task definitions | A BRD intake entry exists in the beta and production default task definitions; per-workflow files spread it | |
| 7 | Release | Submit publishes the SNS event (Flow 2, hop 10); the workflow engine marks the task done and starts dependants | |

Ship order for a new feature workflow: task definitions first, then the DAG, then the config-store workflow-name row last, because a DAG with no task-definition row stalls. Each feature also needs its own workflow definition and task definitions; that work is separate from the form.

The workflow engine can run many versions of a workflow definition. In June 2026 each run was pinned with a context: start created one and edit reused it, so an edit replays the same graph even if a newer graph was deployed. In August 2026 the start side was replaced by an approved-version registry in which the version number is the context; the edit side still reuses the old run's context and falls back to live (hop 11b steps 74a to 74d).

```
create-launch-input -> launch input creator -> registry reader: workflow name (ANY)
  -> write launch record -> workflow service start: resolve workflow version + BRD version
  -> start run (BRD intake node first) -> write workflow execution record
client Confirm -> submit -> SNS -> queue -> listener -> task success -> run continues
```

### Flow 5. Caching on both sides

| Layer | What is cached | Freshness |
|---|---|---|
| Browser, TanStack Query plus session storage | The page-components response per [BRD version, launch id, launch version, page id] | Stale time 600,000 ms; hydrated from storage on mount |
| Browser, get-launch-input | Saved answers; written through after Save with a refreshed TTL; invalidated after submit and clone | Same persistence layer; TTL restarts on write-through |
| Browser, form memo | The built form, memoized on the config identity | Per render of the step |
| Browser, select-systems step | A local hook with its own 10-minute TTL | 600,000 ms |
| Lambda, config-store snapshot | Offline snapshot in the package; optional S3 refresher polls every 60 seconds; falls back to the bundled snapshot when a grant is broken | 60 s (effective cadence follows invocation rate) |
| Lambda, supported page ids | Memoized per container; the provider factory map is built at startup | Until the container recycles |
| Lambda, launch BRD base JSON | Base components and product overrides loaded in the provider constructor | Until the container recycles |

Stale-form window: a form change reaches a browser within about 10 minutes plus the refresher interval (about 11 minutes); a brand-new feature id needs a new Lambda container. A published version is not edited, so submitted launches are not affected. A version mismatch clears the browser cache.

```
Browser: key [BRD version, launch id, launch version, page id] -> session storage (10 min)
  miss -> GET -> gateway -> Lambda: provider map (per container) -> in-memory snapshot (refresh 60 s)
  Save / submit / clone -> answers cache refreshed or invalidated; version mismatch -> cache evicted
```

Two containers with different snapshots can serve different content for up to a minute. For the same version the content should not change because published versions are not edited, so the risk exists only if that rule is broken.

If the config store is down: reads do not call it at request time; they read the in-memory snapshot. If the S3 refresh fails, the client keeps the last or the bundled snapshot. An outage stops new config changes but forms still load.

### Flow 6. Compliance components path and its latency jump (launch BRD only)

| # | Step | Detail |
|---|---|---|
| 1 | Every launch BRD request calls the compliance-definition fetch | The request carries the digital product type and the marketplace name, both read from the launch inputs; if either is missing or blank the provider skips the call, logs a warning and continues. The response is a compliance definition holding decision entities, each with decision attributes |
| 2 | The compliance-definition activity is called in process | One extra API call per page load; a failure is logged and ignored |
| 3 | The provider maps each compliance decision attribute to one UI component | Each attribute becomes one select component: component id "select", section "business setup", the attribute's launch input key as the answer key, the attribute's title as the label (the decision's title when the attribute has none), the attribute's description likewise, and one option per value in the attribute's data-provider list. An attribute with no values is skipped, so it makes no component and no validation rule. It appends them after the base and override components; they render in the business setup section through the compliance path in the form step, and the save builder folds the captured compliance inputs into the save for that step |
| 4 | Latency effect | The daily p50 was 8 to 11 ms on December 3 to 26, 2025 and 400 to 800 ms from December 27. On December 29 compliance calls rose from 2 to 69 a day to 510, about 1.05 to 1.09 per page-components call on four days, with compliance p50 577 ms against 601 ms for the page call |

Beta split: 7 ms for feature pages (no compliance call) against 1,334 ms for the launch BRD. Feature pages never call compliance because the feature provider does not. How the compliance call was identified as the slow part: by the dates (p50 about 9 ms until December 26, 2025, 400 to 800 ms from December 27, same days the compliance activity jumped) and by the beta split. Server-side rendering was suggested in the launch design review to avoid the extra API call; a reviewer said the cost was not worth it if client rendering stayed around 1 to 1.5 seconds. The thread ended with "let's do the analysis"; the team stayed client-rendered with caching. The server is not the bottleneck, but no browser-side numbers exist, so the question stays open.

```
launch BRD request -> provider reads product type + marketplace name
  -> missing either: skip, log warning
  -> compliance-definition call -> one select component per decision attribute -> appended after base + overrides
```

### Flow 7. Country ANY migration and the config-store query-space incident

Trigger: the config-store team opened a ticket on November 1, 2026: the BRD table's query space was over the 100,000 limit.

| # | Step | Detail |
|---|---|---|
| 1 | Cause | The offline client only answers lookups that were pre-built. Query sets added on July 28, 2026 let country lookups fall back to ANY, so the store pre-built each record for about 251 countries although every record is stored under ANY. The ticket named the BRD table's query space as over the 100,000 limit. In the registry table the snapshot held 5,271 hierarchical query rows on October 30, 2026 (21 records times 251 countries) and 21 rows on November 3, 2026 (one per record), exactly 251 times fewer. The BRD table's own offline snapshot (development stage version 4, October 21, 2026, one record: free trial for the wallet product type, version 1.0) holds 505 hierarchical query rows for that one record, one per business-country value (505 distinct two-letter and three-letter codes), and 1 plain query row (country ANY). So the multiplier was 251 per record in the registry table and 505 per record in that BRD snapshot. 21 records times 505 is 10,605, below 100,000, so the ticket's limit counts more than the rows of that one snapshot; what exactly it counts is stated in no source. The design came from the team's own July design |
| 2 | Code change (November 2) | The feature provider passes the fixed ANY constant; other registry lookups send ANY too. The change was checked with AWS SAM local against beta config that the results did not change |
| 3 | Pins (November 2, 20:57 UTC) | The development query spaces of both tables were pinned to country = ANY, and the ticket, opened November 1, was resolved on November 2 |
| 4 | Missed caller (November 3) | The shared registry reader in the workflow library still sent a real country. It was changed to the ANY constant (every record is stored under ANY and the offline client has no hierarchical fallback) |
| 5 | Production | The production pin comes with the development-to-production sync. Change requests for the production pins were raised on November 5 |
| 6 | Order rule | Code first, pin second, because ANY was already a valid key. Pinning first would make real-country lookups miss and pages fail |

Failure window: after the development pin and before the shared reader fix deployed, any caller that still sent a real country would miss. At least one beta create-launch-input failed in that window: on November 3 at 19:17:42-45 a request for pause-and-resume, a wallet subscription product type and country BR returned "no workflow name in the config store" (an invalid-input error). The fix was still being tested with SAM local at 20:03 the same day. Lesson: search every caller of a lookup before changing its keys, and wait for the deploy before the pin.

```
Nov 1  config-store ticket: query space > 100K
Nov 2  launch data service: send ANY -> pin development query spaces -> ticket resolved
Nov 3  shared registry reader: send ANY
Nov 5  production pin change requests raised
```

## 10. Reliability and error handling

| Area | Behaviour |
|---|---|
| Page-components errors | Any exception becomes a dependency-failure exception with the page id in it. An empty config-store result throws, so a missing config fails loud instead of drawing an empty form |
| Unknown page id | Also a dependency failure (5xx), not an invalid-input error. It makes a client mistake look like an outage, would page the team and hide real dependency failures. Listed as a gap |
| Missing launch BRD base file | Fails the Lambda cold start with an illegal-state exception |
| Missing compliance data | Logged and ignored; the call still succeeds |
| Unknown component id in the browser | The field is dropped silently. A mistyped type in the config makes the field vanish. The back end still checks required inputs on submit, which limits the damage. The fix would reject unknown types in the back end and log a browser warning |
| Config-store outage | Reads use the in-memory snapshot. If the S3 refresh fails the client keeps the last or the bundled snapshot. New config changes stop; forms still load |
| Bad config published | Config goes to development first and is tested in beta before production; every change needs an approved code review. A bad record fails loud. In beta that happened 175 times in 90 days, about 2.3% of feature form loads (175 of 7,466), in five bursts, each a config gap such as a country or product type with no record; none since October 23, 2026. Recovery: revert the record or set the feature inactive. For a code bug, roll back the Lambda alias. As a last resort the feature flag hides feature launches |
| Static fallback form | Rejected. A stale copy would drift from the workflow and could hide bad config. The page shows a clear error instead (a soft-landing error screen) |
| Idempotency | Save is a partial update, safe to repeat. Confirm sends the launch version, so a changed version fails with a version mismatch. Creating a feature launch is rejected as a duplicate (since November 10, 2026) when the same business already has a launch of the same feature id with overlapping country codes. Two confirms on the same version publishing SNS twice was not ruled out |
| Concurrency | Submit checks the launch version. If someone else changed the launch, submit fails with an invalid-input error; the page shows "Configuration was updated elsewhere - please review again" and clears its cache |
| Ordering of config changes | Add the new BRD record, then move the pointer. If the pointer moves to 2.0 before the 2.0 record arrives, the lookup finds nothing and throws, so the page shows an error. The two snapshots refresh on their own, so wait until the new record is in the production snapshot |
| Null BRD version | Misses in the config store (seen in beta on September 2, 2026, before the feature adoption page existed). The model says "latest". The fix would be for the back end to read the pointer when the version is missing |
| Retries and dead-letter queues | Not applicable to the form path. The submit path publishes one SNS message per submit. Each of its two queues keeps a message for 14 days; the workflow queue hides a received message for 180 seconds and sends it to a dead-letter queue (kept 14 days) after 3 failed receives. Processing errors, on the first run and on the edit path, are rethrown so the message retries |

## 11. Security and access control

- Users sign in through corporate single sign-on. Console calls go through the portal's console authorizer on API Gateway; service routes use AWS IAM.
- The requirement is that a business sees only its own launches. The checks that are recorded:

| Layer | Check |
|---|---|
| API gateway | Every console operation names the portal's console authorizer, which validates the signed session token (a JWT in a cookie) before the launch data service runs. The authorizer is a request-type authorizer with cross-account signed-request auth. No identity source is declared on purpose (a declared but missing source makes the gateway answer 401 before the authorizer runs, and the old business-id query source was on few operations and no service-to-service caller). Result caching is off because a decision is per business and per caller; an earlier one-hour cache could replay an allow to another business. A denial returns status 400 with a JSON body (message, error type, request id). Identifiers travel where the authorizer can read them, because it never sees a body: launch id header (update, submit, clone, status update, upload url, add link), wave id header (update, submit, clone), client-business header (create) and a user header on other operations |
| Browser | Get-launch-input is sent with an auth-context header (the business) and a required-permission header; Confirm and edit on the standalone review page call a business-permission check for the edit operation on the client business, and Confirm is disabled without it |
| Service | Update and submit require exactly one of launch id or wave id, and a version. Validators run on changed answers |
- Config-store edits need config-store permissions and an approved code review. The config store is reached across accounts through development and production access roles.
- The BRD data is internal business configuration for the company's teams, not customer data.
- Metrics were pulled with a view-only role; table scans were denied for that role, so launch counts come from logs.
- Accessibility: the design-system controls handle labels and keyboard use and the form focuses the first error. No separate accessibility audit was run on the dynamic form.
- Localization: labels are English strings in the config store. A localization path would store message keys in the config store and translate in the browser; adding locale as a lookup key would grow the query space again.

## 12. Performance, scale and cost

| Topic | Fact |
|---|---|
| Latency target | Under 1.5 seconds on a cache miss. On the server the target is met: feature forms take about 7 ms p50 and 35 ms p90 in beta over 30 days (461 ms p99). The launch BRD in production is about 640 ms p50 and 840 to 920 ms p90, most of it a compliance call |
| Sizes known | Config size: free trial about 1,400 characters with 3 inputs; the largest development config about 13,000 characters with 15 inputs; 21 development BRD configs on November 4, 2026; 23 production forms on November 18, 2026. Snapshot size in bytes, memory use and cold-start time are not measured |
| Browser-side time | Not measured. There is no real-user monitoring on these pages, so the full page time cannot be claimed |
| Why reads are fast | The config-store offline client reads a snapshot bundled in the package, in memory, refreshed from S3 every 60 seconds |
| Scale limits | Not traffic (reads are in memory). The limits are config-store record count and query space (hit once at 100,000), snapshot size (it loads into every Lambda and affects cold start; today 21 records in development, the largest about 13,000 characters; cold start was not measured), and the page-id list, fixed per container. For 500 features: keep keys minimal, add a per-page metric and page the feature list on the server |
| Traffic | Beta, last 90 days: about 7,500 feature form loads and about 540 feature launch creates, all test traffic. Production: the shared page-components API serves about 55,000 to 60,000 calls a month, mostly the launch BRD |
| Cost | Not measured on its own. Reads are in memory in a Lambda that already exists, so compute cost is close to zero. The main cost is engineering time: about 2 days per feature to write the config and 1 day of tests |
| Estimate | One-time front end about 9 days, back end about 10 days; per feature about 2 days of config plus 1 day of tests. Each feature also needs its own workflow definition and task definitions |
| Form size | About 1.2 KB for free trial; the largest development config about 13,000 characters |

Single large launch versus many small ones: from September 10 to 18, 2026 the feature adoption flow shipped as about eight small code reviews, each with one behaviour, which made review on a moving base easy.

## 13. Testing and quality

| Area | What exists |
|---|---|
| Feature adoption website | Jest and React Testing Library tests for the configuration step (rendering from config, payload contract, Save), the confirm gate (289 lines), the confirm hook, the edit hook and the dashboard page. The versioned-fetch change ran 380 tests in 41 suites. The first configuration-step code review had a 296-line test file |
| Form engine | Unit tests for the field translator, the form builder, the field-rule builder, the hydrate step and the dynamic form component |
| Facades | Provider tests check that default versions are "1.0" and that no page id disables the request |
| Back end | Unit tests for the provider and the config-store source. At the ANY change, the launch data service had 948 tests and the workflow library 1,052. A hand check of the free-trial page confirmed the group, yes/no radio, nested days radio and the "other" text box, and that launch BRD callers did not change |
| Local run | The service ran with AWS SAM local on a laptop against beta config; get-feature-detail, get-page-components and create-launch-input were called. That confirmed the ANY change returned the same results; the feature-detail call for free trial returned HTTP 200 |
| Integration tests | The launch data service has integration tests with an approval step in the beta stage. The launch workflow platform has them for Edit BRD and Confirm BRD. As of November 4, 2026 the feature adoption website pipeline ran only a static scan and had none. A production stage was added and deployed on November 20, 2026. Render, save, confirm and edit tests are the plan |
| Testing a config | Manual in development and beta. The plan: a test that loads every snapshot record, maps it and checks types and answer keys, to catch typos before production |
| Gap | A test with two live versions would have caught the lost version in the page request |

## 14. Build, CI/CD, deployment and rollout

| Item | Detail |
|---|---|
| Launch data service | CI/CD pipeline: beta, gamma, production, with integration tests and bake time in beta |
| Workflow definitions | One pipeline with beta, gamma and production accounts; the launch website has its own pipeline |
| Feature adoption website | Beta stage only until a production stage and account were added; production deployed on November 20, 2026 after about 10 minutes of deployment time |
| Config changes | Development to production through the config store, with an approved code review; snapshot packages are written by config-store automation |
| Feature flag | The backend provider was not behind a flag. Routing is data-driven: no config, no page. Feature launches appear in the business launch list only when the flag is on. The 2025 launch BRD rollout had its own flag |
| Change window | A change-control window closed production to the pipelines of the launch data service, workflow, orchestration, launch website and portal from November 12 to November 30, 2026 (first open window December 1 to 7). A change-management draft was prepared for the pending changes (draft, not submitted as of November 19). The feature adoption website's production stage was a new stack that had waited on the change calendar and deployed on November 20, 2026 after about 10 minutes. On November 19, several back-end and workflow changes made since November 10 were still waiting for promotion |
| Production dial-up | Beta testing with test traffic for 90 days, the production config snapshot of November 18, the stack deployed November 20, and the feature flag that gates feature launches in the business launch list. The rollback step is below |
| Rollout order for lookup-key changes | Code first, pin second |
| Ship order for a new feature | Task definitions, then the DAG, then the config-store workflow-name row |
| Rollback | Revert or deactivate the config record; roll back the Lambda alias for code; the flag hides feature launches. Stated, not tested |
| Build issues | The shared form engine is on a non-default branch; a build of a new model value needs the generated TypeScript client republished first |

## 15. Monitoring, alarms and operations

- The service emits time, fault and error metrics per operation. In production the console page-components route alarms on p50 latency (1.5 s warning, 2 s critical) and on fault rate (1%), failure rate (5%) and error rate (5%). Those alarms have not changed state since August 1, 2026.
- Get-features and get-feature-detail have no alarms. Metrics cannot be split by page id, so a per-page metric is needed before production.
- The feature provider logs one line per request ("getting feature adoption page components for page id, product type, country, BRD version") and one for misses ("no BRD config found for feature"). Logs Insights over those lines split traffic by feature in beta and found the 175 misses. The plan is to turn that into a metric with alarms and to alarm the feature APIs.
- The snapshot refresher logs with a fixed marker for its events.
- How to tell feature adoption forms are failing in production today: the console route's fault and latency alarms, which mix all page ids.

Runbook for a failing feature form:

| Step | Detail |
|---|---|
| Symptom | The client sees the alert "We couldn't load this configuration. Please refresh and try again." |
| Where to look | Logs Insights over the launch data service's logs: the provider's one-line request log gives page id, product type, country and BRD version; the miss line "no BRD config found for feature" names the feature |
| Query | Count the miss lines by feature id and product type over the period; compare with the request lines |
| Cause patterns seen | A country, product type or BRD version with no record (section 16) |
| Fix | Add or correct the config record (code review, development, then production), or set the feature inactive in the registry; roll back the Lambda alias for a code bug; the feature flag hides feature launches. |

## 16. Incidents, bugs and fixes

| Date | What broke | Cause | Fix | Result |
|---|---|---|---|---|
| 2025-12-27 | Page-components p50 went from 9 ms to about 600 ms | The launch BRD began fetching compliance fields on every load | Design effect, not a bug fix | Documented in Flow 6 |
| 2026-06 to 2026-07-03 | Production launch starts failed | The workflow-context code called a new workflow-engine control-plane gateway that did not exist in the us-east-1 region yet | Another engineer switched to the legacy client on July 3, 2026 | Launch starts recovered. Lesson: check every new dependency exists in every region before production |
| 2026-07 to 2026-09-22 | Feature page and workflow lookups missed in the config store | The provider read the marketplace id (an Amazon marketplace code) where the store expected a country | Fixed in the workflow lookup on September 21 and the page lookup on September 22, 2026, using the launch's country; later superseded by ANY | Lookups hit. Lesson: test with real launch data, not hand-made inputs |
| 2026-09-02 | First feature-page misses (35, plus 2 on September 9) | BRD version was null; the model says "latest" but the lookup passes null | Not fixed as of November 2026. The same day a change recorded the BRD version at workflow start. The marketplace-id bug (marketplace id read as a country, row above) was first touched in that change and fixed on September 21 and 22 | Open |
| 2026-09-22 | 72 misses for a region code with no query-space entry | Country code not in the query space | Resolved by moving to ANY | None since |
| 2026-09-22 | Old-version read path lost | A URL clean-up cut outbound URL parameters to launch id, version and feature id, to match the launch workflow platform; the write of the BRD version into the URL was removed. The read side still exists | None | The page asks for "1.0"; harmless with one version |
| 2026-10-14 to 15 | 54 misses | Countries with no record | ANY | None since |
| 2026-10-21 | Beta create-launch-input 500 for a pre-order à la carte feature | Missing workflow-name row; the first record used the wrong product type | Records fixed in code reviews | Resolved |
| 2025-12-01 to 12-30 | 248 faults (1.85%) on the shared page-components IAM route | - | - | The next window had 3 faults |
| 2026-06-29 to 07-28 | 231 faults (0.40%) on the same route | - | - | The next window had 75 |
| 2026-08-28 to 09-26 | 197 faults (0.33%) on the same route | - | - | The next window had 0 |
| 2026-10-23 | 12 misses | An à la carte feature requested with a subscription product type | Config gap | None since |
| 2026-11-01 to 11-03 | Config-store ticket: query space over 100,000 | Country lookups multiplied each record (251 times in the registry table, 505 in the BRD snapshot) though all are stored under ANY | The launch data service sends ANY (November 2), development pins (Nov 2), shared reader sends ANY (Nov 3) | Ticket resolved; space about 251 times smaller with the same results |
| 2026-11-03 | Beta create-launch-input 500 for pause-and-resume, country BR | The shared reader still sent a real country after the development pin | Fix on November 3 | At least one failure |

Beta miss causes in total: September 2 null version (35); September 9 null version (2); September 22 region code (72); October 14-15 countries with no record (54); October 23 product type (12). That is 175 misses in 90 days, every one a loud error, which matches the "no static fallback" decision.

## 17. Metrics and results

Pulled read-only from CloudWatch metrics and Logs Insights on November 4, 2026 (read-only queries, repeated in a second pass). The namespace is the launch data service's, split by method name. Times are server-side Lambda time in ms. Metric windows are 30 days from the date shown. Beta is test traffic. Creates include retries, so they are not unique launches. No successful edit log lines were found, so no edit count is claimed.

### 17.1 Feature adoption BRD in beta (launch data service beta, us-west-2)

| Number | Meaning | How measured | Period |
|---|---|---|---|
| 7,466 loads across 13 features | Feature form loads (free trial 3,949; pause and resume 1,576; subscription gifting 562; others) | Count of the provider log line by feature id | 90 days, first on September 1, 2026 |
| About 14% | Share of provider-logged page-components reads that are feature forms (7,466 of 53,097; launch BRD 45,631) | Same query | 90 days |
| 7 ms p50, 35 ms p90, 461 ms p99 (4,053 requests) | Server time for feature pages | Join of request id to the Lambda's page-components console latency metric | 30 days |
| 1,334 ms p50, 2,640 ms p90 (17,970 requests) | Server time for the launch BRD | Same join | 30 days |
| 175 misses (2.3% of feature loads), 5 bursts, none after October 23 | "No BRD config found" errors | Log count | 90 days |
| 542 creates across 15 features (September 223, October 251, November 1-4 68) | Feature-adoption create-launch-input calls | Log line plus the feature-adoption operation type | 90 days |
| 11,139 calls (p50 about 2 ms, p90 about 10 ms) and 2,575 calls (p50 about 3 ms, p90 32 to 41 ms) | Get-features and get-feature-detail | CloudWatch | Since late June 2026 |
| 425 calls | Clone-launch-input on the console (all launch types, not only feature edits) | CloudWatch | Since August 29, 2026 |

### 17.2 Production status by date

| Date | Status |
|---|---|
| 2026-11-04 | Not live: 0 feature form loads, 0 feature launch creates, 1 production BRD config |
| 2026-11-18 | Production snapshot lists 23 forms (3 à la carte, 6 Apple, 5 Google, 9 Amazon wallet) |
| 2026-11-20 | Production stage of the feature adoption website deployed |

Detail:

On November 4, 2026: 0 feature form loads and 0 feature launch creates in 90 days; get-features had 7 calls (August) and get-feature-detail 0; the production config store had 1 BRD config (free trial, web subscription). The production stage deployed on November 20, 2026 and the November 18 production snapshot lists 23 feature and product-type forms (3 à la carte, 6 Apple, 5 Google, 9 Amazon wallet).

### 17.3 The shared page-components API in production (mostly the launch BRD)

It cannot be split by page id from metrics. IAM route, 30-day windows:

| Window from | Calls | p50 | p90 | p99 | Faults |
|---|---|---|---|---|---|
| 2025-12-01 | 13,379 | 9 | 28 | 855 | 248 (1.85%) |
| 2025-12-31 | 20,925 | 614 | 927 | 1,883 | 3 |
| 2026-01-30 | 21,129 | 588 | 937 | 2,217 | 31 |
| 2026-03-01 | 56,683 | 393 | 724 | 1,653 | 15 |
| 2026-03-31 | 36,789 | 370 | 774 | 1,737 | 15 |
| 2026-04-30 | 43,318 | 402 | 777 | 1,586 | 17 |
| 2026-05-30 | 53,242 | 613 | 842 | 1,535 | 8 |
| 2026-06-29 | 57,407 | 601 | 837 | 1,469 | 231 (0.40%) |
| 2026-07-29 | 59,828 | 603 | 842 | 1,485 | 75 |
| 2026-08-28 | 59,377 | 443 | 830 | 1,567 | 197 (0.33%) |
| 2026-09-27 | 1,684 | 407 | 825 | 1,542 | 0 |

Console route (added September 14, 2026; traffic moved here):

| Window from | Calls | p50 | p90 | p99 | Faults |
|---|---|---|---|---|---|
| 2026-08-28 | 1,415 | 668 | 1,043 | 1,859 | 0 |
| 2026-09-27 | 54,149 | 657 | 919 | 1,557 | 13 (0.02%) |
| 2026-10-27 (8 days) | about 19,780 | 640 | 837 | 1,296 | 4 (0.02%) |

Total: about 499K calls (IAM 423,761 plus console 75,344 = 499,105) between December 2, 2025 and November 3, 2026. The shared API serves the launch BRD and the feature pages together; the figure is a platform number, not a feature-page number.

### 17.4 Config and code numbers

| Number | What | Source |
|---|---|---|
| 16 features, 21 configs | BRD forms in the development BRD table (all version 1.0, country ANY) | Development snapshot, November 4, 2026 |
| 8 to 21 | Development BRD config records, September 21 to November 2, 2026 | Snapshot history |
| 1, then 23 | Production BRD configs on November 4 and on November 18, 2026 | Production snapshots |
| 21 and 212 | Development registry records and query rows (rows = records times attributes present), November 3-4, 2026 | Registry snapshot |
| 23 and 272 | The same counts on November 18, 2026 | Registry snapshot |
| 5,271 and 21 | Hierarchical query rows of the registry table on October 30 and on November 3, 2026 (251 times fewer) | Registry snapshot history |
| 17 | Workflow DAGs, all with a BRD intake node | Workflow definitions package |
| 1 | BRD versions in use ("1.0") | Config store and approved-version registry |
| About 251 times and 100,000 | Query-space cut allowed by ANY in the registry table, and the limit the BRD table had passed | The ANY change; the config-store ticket |
| 505 and 1 | Hierarchical and plain query rows for the single record in the development BRD snapshot (stage version 4, October 21, 2026); one hierarchical row per business-country value | BRD snapshot files |
| 17 and 15 | Wire component ids and form input types in the shared engine after November 4, 2026 (16 and 14 before) | Code on the engine branch |
| 10 min and 60 s | Browser cache freshness and config-store refresh | Facades hook and refresher code |
| 2 + 1 days; about 9 and 10 days | Per-feature config plus tests; one-time front end and back end | Design appendix |
| 42, 12 and 7 | Launch default BRD: components, templated fields, sections | Launch design doc |
| 948 and 1,052 | Launch data service and workflow library tests at the ANY change | Code review |

### 17.5 What each headline number measures

| Number | What it measures | What it does not measure |
|---|---|---|
| 16 features, 21 configs in beta | Forms in the development config table, drawn by one page with no per-feature UI code | Not the 28 features that were planned |
| About 7,500 feature form loads across 13 features | Beta test traffic, from provider logs | Not production usage |
| About 7 ms for a feature form load | Server time in the Lambda | Not the page load time in the browser |
| About 540 feature launch creates across 15 features | Beta test launches, including retries | Not unique launches |
| About 499K production calls, p90 about 840 to 920 ms | The shared page-components API, mostly the launch BRD | Not the feature page |
| Query space about 251 times smaller | Effect of sending ANY; development is pinned, production pin requests were raised | Not a measured production cut |
| About 2 days to onboard a feature's form | The design estimate | Not a measured saving |

The launch BRD in beta took 1 to 2 seconds in earlier summaries; that figure was the launch BRD (1,334 ms p50 server time), not the feature page.

## 18. Decisions and trade-offs

| # | Decision | Options | Chosen | Why | Trade-off accepted |
|---|---|---|---|---|---|
| D1 | Form shape source | A React page per feature; a server-driven list | Server-driven UI component list | About 28 planned features and the same few controls; change by config | New input types still need code |
| D2 | Which API | A new API; reuse the page-components API | Reuse, plus an optional BRD-version parameter | One format and one renderer for both apps; backward compatible (optional parameter) | Five providers behind one API; all errors look like dependency failures |
| D3 | Config store | DynamoDB (partition key feature id, sort key product type, 2 global secondary indexes); the config store | The config store | Tens of records, rare changes, web editor, development/production promotion, approved code review, in-memory reads | No indexes, listing is a scan, query-space limits (hit once). A reviewer pushed back on exactly this; at tens of records it is fine |
| D4 | One list or structure plus overrides | A: one config list; B: structure at ANY plus per-marketplace overrides | A, then a separate versioned table | Few overrides; B needs merge logic and can orphan overrides | A marketplace override copies the whole form |
| D5 | Version identifier | A 32-bit hash of sorted features (launch design); a content hash; an explicit version | Explicit BRD version plus pointer | Readable; the owner decides when a change is a new version; a version can be added without moving anyone | No automatic change detection |
| D6 | Where old versions live | A DynamoDB snapshot table; inline on the launch record (a 400 KB item-size risk); a config record per version | A config record per version | One source of truth, no extra read, no new table. A senior engineer's question about two stores led to the change | Published versions must never be edited or deleted |
| D7 | When to lock | At BRD submit; at workflow start | At workflow start, with the workflow version | The graph is fixed at start | A slow client keeps the start-time version |
| D8 | Edit model | Edit in place; clone to draft and re-run | Clone to a draft (feature-adoption edit) and re-run | Same as the launch workflow platform; the old run stays readable | Every task re-runs |
| D9 | Graph pinning on edit | Always live; pin per execution | Pin per execution, reuse on edit; the start side later moved to approved-version contexts | An edit must replay its own graph | The first version needed a cross-service call that did not exist in us-east-1 |
| D10 | Fallback on config failure | Static fallback in the package; fail loud | Fail loud with a clear error | A stale copy breaks the link between a BRD and its workflow | A config outage shows an error |
| D11 | Rendering | Client React; server-side rendering | Client with TanStack Query and session storage | Rebuild cost of SSR; the server is not the bottleneck | One extra API call per page; no browser data. The analysis was left open |
| D12 | Saved-answer overlay | The back end sets default values; the front end seeds | The front end seeds in three layers | The launch input is already cached in the browser | The back end overlay is a TODO; other clients repeat the logic |
| D13 | Feature routing | A feature flag per feature; data-driven | Page ids are the feature ids found in the config store; workflow name from the config store | No code to route | Page-id list fixed per container; typos fail at request time |
| D14 | Country key | A real ISO country; ANY | ANY everywhere | All records are at ANY; real codes blew up the query space about 251 times | No per-country forms until needed |
| D15 | Controls | All types; radio and checkbox first | Radio and checkbox first, layout by option count | Matches mockups; less to test | Layout not configurable |

Other decisions: why a version at all (section 9, Flow 3); why not a hash (a hash is cheap and self-changing but unreadable and does not say what changed; a reviewer asked for something human-readable); a single big BRD page was rejected for one page id per feature (fetch only the form needed, per-feature owners, a single config would grow too large; each feature, product type and country can need a different form, so the lookup key holds all of them); why not JSON Schema and a form library: the form is the easy part, the hard parts are tying answers to a workflow, versioning them with it and edits that re-run it, and the portal already had a wire format, a renderer and design-system controls, so a schema library would still need answer keys, the save model and the workflow link, and the launch workflow platform would have had two renderers.

Requirement changes during the work: the static fallback was dropped; only radio and checkbox first, with layout by option count; standard versus non-standard became a feature-level flag; versioning moved from a hash plus a DynamoDB table to two config-store tables. Where logic lives: the back end decides which fields exist and which workflow runs; the front end decides how to draw them and checks validation; the back end checks required inputs again on submit.

Patterns used: server-driven UI; an adapter step from wire data to typed form inputs; a switch that picks the control for each input type; recursive composition so a group holds groups; and a component factory with collision checks for extensions (the BRD path uses the switch).

How the API picks a provider: each provider registers itself into a set; at startup a factory builds a map from page id to provider; duplicate ids fail startup. The feature provider registers every feature id found in the config-store snapshot.

Config lookup keys: the BRD table uses feature id, product type, country, form version and the fixed attribute name (five keys); the registry uses feature id, product type and country. All records are stored under country ANY.

Why the design works with other platform teams: a shared form engine was developed in parallel with the feature adoption page. It moved the BRD onto one UI-component path in early September 2026 and the page used it a week later. When config defaults and the "tick at least one box" rule were needed, they were added to the shared engine following its patterns, so the launch workflow platform got them too.

## 19. Known limits and future work

1. The old-version read path is not wired: the page sends "1.0" and the URL no longer carries the version. Fix: read the version stored on the launch, not the URL, and add a test with two live versions.
2. No breaking-change check on config edits; published versions are not protected from in-place edits. If version 1.0 were edited, submitted launches would quietly show the new form. Add a check that compares old and new trees.
3. No alarms on get-features, get-feature-detail or the IAM page-components route; no per-page metric.
4. The back end does not overlay saved answers as default values (TODO).
5. Four wire fields are not mapped from config records: visible-when, non-standard marker, collection definition and width. To add one, extend the config schema and the mapping; wire fields are optional so old clients do not break.
6. Unknown component ids are dropped silently; an unknown page id is a 5xx.
7. No browser-side load metric (no real-user monitoring).
8. As of November 4, 2026 the feature adoption pipeline had no integration tests; production stage added November 20, 2026. Add render, save, confirm and edit tests.
9. The page-id list is built once per container. A refresh-aware list would fix it; today a new feature routes after a new container starts. The statement is "no per-feature UI code", not "no restart".
10. Hidden-field delete markers are written only when the form holds a value for that key and no stored values were passed.
11. The registry reader never throws: on any config-store failure the BRD version lookup returns empty and the workflow start keeps the static "1.0".
12. The page-components metadata is a stub (fixed "default").
13. The select-systems step uses a local data hook and sends no BRD version.
14. Whether a launch website branch fetches the launch BRD from the API is not settled (section 22).
14a. A pending change dated December 1, 2026 would log and swallow processor errors on the engine edit path (section 9, hop 11b); until it merges, those errors are rethrown.
15. Future: partial re-runs on edit (needs a dynamic orchestrator), auto-upgrade of in-progress forms, moving the launch BRD onto the config store, localization with message keys, a config test that loads every record.

Two more months of work, in order: wire the old-version read path with a two-version test; add a breaking-change check to config edits; add alarms and a per-page metric for the feature APIs; add integration tests to the feature adoption pipeline; measure page load in the browser.

Cut to ship: the back-end overlay of saved answers, deep diffing, auto-upgrade of in-progress forms and the old-version read path, each safe to defer while there is one version. The deadline for feature adoption was the end of November 2026; the scope was kept tight to protect it.

## 20. Timeline

| Date | Milestone |
|---|---|
| 2025-05 to 06 | First version of the page-components API, for payment inputs |
| 2025-11-14 and 11-24 | Launch BRD design reviews |
| 2025-12-02 | First launch BRD production calls |
| 2025-12-19 | Multi-step à la carte dashboard |
| 2025-12-25 | Review steps with BRD confirmation |
| 2025-12-27 | Compliance call on every launch BRD load; p50 from 9 ms to about 600 ms |
| 2026-06-16 | Workflow-run pinning with contexts |
| 2026-07-03 | Fix for the us-east-1 gateway failure |
| 2026-07-09 | Feature adoption configuration design reviewed |
| 2026-07-23 to 07-28 | Config-store provider and the optional BRD-version parameter; BRD-table query sets |
| 2026-08-20 and 08-21 | Approved-version registry |
| 2026-08-28 to 09-23 | Shared form engine |
| 2026-09-01 and 09-02 | BRD version recorded at workflow start |
| 2026-09-03 and 09-04 | Feature workflow routing from config |
| 2026-09-10 to 09-18 | Render and save, versioned fetch, lock, edit as draft, standalone review, gates |
| 2026-09-11 | BRD version returned by get-feature-detail |
| 2026-09-14 | Console page-components route added |
| 2026-09-16 | Edit clone allowed before onboarding completes |
| 2026-09-21 and 09-22 | Marketplace-id fixes; URL clean-up; feature launches gated in the business launch list |
| 2026-10-08 | Select-systems step |
| 2026-10-14 | Config default values honored in the engine |
| 2026-10-28 | Required-group rule |
| 2026-11-01 to 11-03 | ANY migration |
| 2026-11-03 | Create path's workflow-name lookup drops the country; details page shows registry insight; launch date picker disables the next two months |
| 2026-11-05 | Production pin change requests raised |
| 2026-11-10 | Feature launches get their own launch source and a duplicate-launch rule (same business, same feature id, overlapping countries) |
| 2026-11-06 | The pause-and-resume record split into 5 section cards, every field unchanged |
| 2026-11-18 and 11-19 | Blocked-onboarding config attribute; production config records synced (23 records) |
| 2026-11-20 | Feature adoption production stage deployed |
| 2026-11-30 | Deadline and end of change window |

Smaller dated changes behind the table: the first design had an optional BRD-version parameter added to the model on July 28, 2026; the lock after submit, the edit action and the standalone review were built September 15 to 17; the gate on the launch workflow platform task rules was September 18; the business-launches feature-id field shipped September 22 to 23.

## 21. Lessons learned

1. A version is a contract with the workflow. Lock the form version and the workflow version together, and design the read path and write path at the same time. The version was stored but a later clean-up removed it from the page request, and a test with two live versions would have caught it.
2. Config-driven still needs code for new building blocks. When a feature needed "tick at least one box", a rule had to be added to the shared engine; plan for that. A rule that belongs to forms in general goes in the shared engine.
3. Know the config store's limits. Every lookup key multiplies what the store pre-builds. A real country made the store pre-build each record about 251 times. Send only the keys in use, search every caller before changing a key, and wait for the deploy before the pin.
4. Show a clear error, not an old copy. The static fallback form was dropped because a stale copy could hide bad config and break the link between a BRD and its workflow.
5. Check every new dependency in every region before production.
6. Test with real launch data, not only hand-made inputs.
7. A reviewer's question about why two stores held versions led to a single store: the versioning design was simplified after review to one config record per version.
8. Small changes move fast on a moving base: about eight small code reviews, one behaviour each, shipped the full flow in nine days.
9. Reviewer feedback: some comments were clarity issues (a second config table needed its ruling-out written down); some changed the design (versioning, the fallback, radio and checkbox only). Decisions made in comment threads should also be written into the body of the design.

## 22. Where sources give different figures

| Topic | Figure used above (most direct source) | Other figure |
|---|---|---|
| Wire component ids in the shared engine | 17 ids and 15 input types in the engine code after November 4, 2026 | 16 ids and 14 input types in an earlier summary. Both are true of the same code at two dates: the multi-select id was added on November 4 |
| Feature adoption in production | Production stage deployed November 20, 2026; 23 production forms on November 18, 2026 | No production stage and 1 production config on November 4, 2026 |
| Old-version URL threading | The write was removed; the dashboard and standalone review still read the URL parameter and default to "1.0" | "The threading was removed" |
| Hidden fields saved as delete | Only when the form holds a value for the key and no stored values were passed | "Hidden fields are always saved as delete" |
| Whether the launch website's newest branch fetches the launch BRD from the API | A code search of the newest branch (the newest branch) shows the standard dashboard and review pages mounting the provider without a page id and reading the commons config; only the features page passes a page id | An answer on November 4, 2026 that the newest branch still fetches the launch BRD. Older branches mount the provider with the fixed BRD page id. Reading the production-serving branch's data hook calls would settle it |
| Launch BRD components | The base JSON in the package holds 1,529 characters with 4 sections | 42 components in the launch design doc (12 templated fields, 7 sections) |
| Beta response time of the launch BRD | 1,334 ms p50 (server time, 30 days) | 1 to 2 seconds in earlier summaries |
| Config-store ticket to resolution | Opened November 1, resolved November 2, 2026 | "Resolved the next day" (the same) |
| Total production page-components calls | 423,761 (IAM route) plus 75,344 (console route) = 499,105 | An earlier summary gave 75,333 and 499,094; the three console windows add to 75,344 |
| Compliance call time in December 2025 | p50 577 ms (compliance) against 601 ms (page call), measured on four days | p50 near 580 ms in an earlier summary; the launch BRD in beta "about 1.3 seconds" is the rounded 1,334 ms |
| Page-components calls in production | About 499K across December 2, 2025 to November 3, 2026 | About 55,000 to 60,000 a month in 30-day windows (consistent, different period) |
