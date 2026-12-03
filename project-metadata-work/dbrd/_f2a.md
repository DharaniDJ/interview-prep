### Flow 2. Feature adoption BRD: the full rendering path, from config records to the screen

Trigger: a client opens the feature adoption dashboard for a feature launch. The path has these hops, in order:

| Hop | Job of the hop |
|---|---|
| 0 | Publish: config records become a snapshot inside the service |
| 1 | Start: details page creates the launch and starts the workflow |
| 2 | Dashboard: pick the feature, mount the config provider |
| 3 | Fetch and cache in the browser |
| 3b | Gateway: authorize and route the request |
| 4 | Back end: read the launch, pick the provider, read the config, map to components |
| 5 | Browser state: provider, three-layer seed, wizard |
| 6 | Translate components into form inputs |
| 7 | Draw the inputs |
| 8 | The client edits |
| 9 | Save (validate, build payload, update call, update processor, cache) |
| 10 | Review, confirm, lock |
| 10b | Event to workflow: the confirm message completes the intake task |
| 11 | Edit after submit: clone to a draft |
| 11b | Edit restart: the confirm of a draft starts a new run |

Every table below has the same columns: the part and its job, its input, its output, and the rule or condition it applies. "None" means the part has no condition of its own.

#### Hop 0. Publish: from config records to the snapshot in the service

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 1 | Config-store web editor. Engineers write the form records and the registry record from the feature owners' details | Feature owner details: fields, options, rules, workflow name | A saved config revision in the development stage, then the same in production | A code review must approve every change to both tables. Development first, production after |
| 2 | Config-store automation. Packs each revision into a generated offline-client package, one per table | A config revision | Snapshot files: documents, hierarchical queries, metadata and queries. One commit per revision (for example a revision of the BRD table on November 18, 2026). A development copy sits beside the production one | A lookup is answered only if its key combination was pre-built into the snapshot. The keys are business country code, attribute name, feature id, BRD version and product type |
| 3 | Build system, dependency set. Brings the snapshot package into the launch data service build | The snapshot package version | A Lambda package with the bundled snapshot. The service auto-builds the registry package; the BRD package arrives through the S3 refresher or a dependency-set merge | The production domain reads the production snapshot; every other domain reads the development snapshot |
| 4 | S3 refresher inside the Lambda (config-store Dagger module). Replaces the in-memory snapshot while the Lambda runs | Two role settings (a snapshot role and an access role), both required; the snapshot object that the config-store automation writes to S3 | A new in-memory snapshot, swapped in without a restart | Polls every 60 seconds; Lambda freezes background threads between calls, so the real cadence follows the call rate. If a grant is broken or the refresh fails it keeps the last or the bundled snapshot |
| 5 | Java access wrapper. Returns the offline client and a list client from settings | Settings | The BRD client and the list client used by the config-store source | None |
| 6 | Query-space rule (config store). Limits how many lookups it pre-builds | Query sets for the BRD table (added July 28, 2026) and the pins to country ANY (November 2, 2026, development) | A query space under the 100,000 limit | See Flow 7 |

#### Hop 1. Details page to workflow start (before the form)

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 1 | Get-feature-detail call. Shows the feature on the details page | Feature id, product type, country, business id | Feature text, available configurations, the BRD version pointer, the blocked-onboarding flag | An inactive or missing registry record throws a feature-not-found error |
| 2 | Details page, Continue button. Creates the launch | Operation type feature adoption, feature id, project name, business name, desired launch date, two flags set to true (create a general-ledger partner group, mark the business as launched in the system of record), product type, client business | A PUT create-launch-input call | None |
| 3 | Launch input creator. Picks the workflow | Feature id and product type from the request | A workflow name, for example the free-trial web-subscription workflow | An empty name throws an invalid-input error ("no workflow name for feature and product type") |
| 4 | Launch input creator and workflow start library. Writes the launch record, starts the workflow, records the version | The launch record, a new workflow execution id, feature id, country, feature-flag treatments | A launch-input record; a running workflow; a workflow execution record holding the workflow context and the BRD version | Version rules are in Flow 3 and Flow 4. The launch record is written with a uniqueness key, so a duplicate create fails |
| 5 | Details page. Opens the dashboard | Launch id, launch version, feature id | The dashboard URL | None |

#### Hop 2. Dashboard route and config provider

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 6 | Dashboard page. Finds out which feature this launch is | URL; else the in-memory launch context; else a get-launch-input call | Feature id, product type | First source that has a value wins |
| 7 | Dashboard page. Mounts the config context provider, then the form provider, then the dashboard content | Feature id as the page id; launch version "1.0"; BRD version from a URL parameter, default "1.0" | Providers in place | The launch version is always the fixed "1.0" here, so every launch of one feature shares one cache entry per BRD version |

#### Hop 3. Fetch and cache in the browser

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 8 | Config context provider. Asks the data hook for the component list | Launch id, launch version (default "1.0"), BRD version (default "1.0"), page id | A call, or nothing | The request is enabled only when a page id exists |
| 9 | Query options. Build the cache key and persistence | The four values above | Key = fixed prefix, BRD version, launch id, launch version, page id. Saved in session storage | Stale time 600,000 ms (10 minutes). Initial data comes from storage and fetched data is written back, so a reload in the same tab inside 10 minutes makes no call |
| 10 | Network function. Sends the GET with API metrics and auth-error handling | The four query parameters | A components list and metadata, or an error | 5,000 ms timeout. A null response throws a "could not get page components" error |

#### Hop 3b. Gateway: authorize and route

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 11 | API gateway console route. Receives the GET on the console path and calls the authorizer before the Lambda | Request with the portal's session cookie and the launch id in the query | An allow or deny decision from the authorizer | Every console operation names the same authorizer. The launch id travels in the query (reads) or a launch-id header (update, submit), because the authorizer never sees a request body |
| 12 | Console authorizer (a Lambda in the portal platform). Checks who is calling | The session token (a signed JWT in a cookie) and the launch id | A policy that allows or denies the route | A denied call never reaches the launch data service. The exact deny status codes and the permission checks inside the authorizer are not recorded in the sources available |
| 13 | Console activity for page components. Entry point behind the route | The request fields | Calls the shared handler; emits success, failure and latency metrics | The console and IAM operations call the same handler, so they cannot behave differently. Service callers use the IAM route with AWS IAM auth |

#### Hop 4. Back end

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 14 | Handler, launch read. Loads the launch record | Launch id and launch version | A response with saved answers, task outputs, launch documents, product type, wave id | The record is read by id and version; with no version it reads the active record. A missing record throws an unknown-launch error |
| 15 | Handler, aggregation. Merges the sources into one map | The response above | One map of launch input to string: saved answers, then task outputs, then documents (latest finalized version only), then the wave id | Later sources overwrite earlier ones with the same key. The provider later reads product type from this map |
| 16 | Provider factory. Finds the provider for the page id | Page id | One provider | The map from page id to provider is built at startup from the registered providers; a duplicate page id fails startup. An unknown page id becomes a dependency-failure error (5xx). The feature provider's page ids are every feature id in the BRD table, listed once per Lambda container, so a feature added after a container started has no route until a new container starts; form content changes arrive within about a minute |
| 17 | Feature provider. Reads the form for this launch | Aggregated map, request | The lookup context | Product type comes from the map, country is the fixed ANY key, the BRD version comes from the request. It logs the page id, product type, country and version. Overlaying saved answers as defaults is not done in the back end |
| 18 | Config-store source. Reads the form from the offline client | Feature id, product type, country ANY, BRD version | A list of field records | An empty result throws an illegal-state error ("no BRD config found for feature"), so a missing config fails loud. A null BRD version also misses, because the lookup does not treat null as "latest" |
| 19 | Config-store source, mapping. Converts each field record to a wire UI component | A field record | A UI component | Copies one to one: component type becomes component id (default "text"), header, description, launch input key, label, placeholder, section, dependency, is-conditional, is-disabled, option layout, input options, validation rules; dependent-on turns from a key/value list into a map; props turn into a string map wrapped as a document; children map recursively. Props stay strings, so a toggle default arrives as the text "true" |
| 20 | Handler. Returns the response | Components | Components plus metadata (feature version "default", page id) | None |

#### Hop 5. Provider state, form seed and wizard (browser)

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 21 | Config context provider. Shares the config with every child | The response | The component list; the config version (from the metadata's feature version); a map keyed by launch input key; default values (each component's default-value prop); loading and error flags | The launch BRD metadata names its version key differently, so the config version is undefined for launch BRD pages and nothing reads it; the feature adoption page does not use it either. Using the hook outside the provider throws |
| 22 | Form provider. Creates the form and seeds it once per loaded content | Component list; saved answers from a get-launch-input call | A React Hook Form with values and a reset | Three layers: blank (collection rows and the desired launch date), then config defaults, then saved answers. Saved answers win. The first seed keeps values the client already typed |
| 23 | Seed helpers (form engine). Build and hydrate the values | Components, a base layer, an overlay | Values for every declared field | The blank layer keeps only collection seeds. The overlay turns the text "true" into a boolean for toggles and checkboxes only, so a radio whose options are "true" and "false" keeps its string. Multi-selects and collections are parsed from their stored text. Unknown keys pass through |
| 24 | Dashboard controller and wizard. Show the step the client is on | Declared keys, saved inputs, URL version, a select-systems flag | Wizard props: the feature configuration step first | Steps in order: feature configuration, select systems, review, onboarding. A step counts as complete when any key it declares has a saved answer, so an optional key with no answer does not block it. The start step and the requested-step state after submit are the only other inputs; a general start rule is not recorded |

